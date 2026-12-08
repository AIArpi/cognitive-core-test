"""Test 3: search. Can a model find the facts on the web and answer?

A model gets a question, decides by itself whether to search the web, reads
pages and answers. The loop, the prompt, the two tools and the tool-call
budget are identical for every model; only the model is swapped. Models and API calls come from
models.py, the rules and questions from benchmark.py.

Setup:
    pip install ollama requests
    Environment variables: SERPER_API_KEY, CLAUDE_API_KEY, GPT_API_KEY, GEMINI_API_KEY

Run:
    python core_search.py                 bonsai, all questions
    python core_search.py claude          claude, all questions
    python core_search.py gemini 2        gemini, question 2 only
Results go to results_search_<model>.md beside this file.
"""

import math
import os
import re

import requests

from benchmark import QUESTIONS, RULES, run
from models import MODELS

# --- Settings ----------------------------------------------------------------

# Tool calls allowed per question before an answer is forced. Counted per call,
# not per round, so a model that sends several calls in one turn gets no more
# reads than one that sends one call at a time.
MAX_CALLS = 16
SEARCH_RESULTS = 5    # Google results returned per search
CHUNK_CHARS = 1500    # a page is cut into pieces of about this size
PAGE_CHARS = 12000    # page text handed to the model per read_page call

SERPER_URL = "https://google.serper.dev/search"   # Google results as JSON
READER_URL = "https://r.jina.ai/"                 # renders a page to clean text

SYSTEM_PROMPT = (
    "You have two tools. web_search finds pages and read_page reads one. "
    "Use them whenever you do not know a fact. Do not guess. "
    "Answer only from what you read and show your working. "
    "If what you find does not answer the question, say so."
)

FINAL_NUDGE = "You have used all your tool calls. Do not call a tool. Answer now from what you have read."
BUDGET_SPENT = "Tool budget used up. This call was not run."

# --- Tools the model can call ------------------------------------------------


def web_search(query: str) -> str:
    """Return the top Google results as titles, links and snippets."""
    response = requests.post(
        SERPER_URL,
        headers={"X-API-KEY": os.environ["SERPER_API_KEY"]},
        json={"q": query, "num": SEARCH_RESULTS},
        timeout=30,
    )
    response.raise_for_status()
    results = response.json().get("organic", [])
    if not results:
        return "No results."
    return "\n\n".join(
        f"{r.get('title', '')}\n{r.get('link', '')}\n{r.get('snippet', '')}"
        for r in results
    )


def read_page(url: str, looking_for: str) -> str:
    """Return the parts of a web page that best match the keywords."""
    response = requests.get(READER_URL + url, timeout=90)
    response.raise_for_status()
    return relevant_parts(response.text, looking_for)


TOOLS = {"web_search": web_search, "read_page": read_page}

# One neutral description of the tools; models.py reshapes it into each
# vendor's format, so every model reads exactly the same wording.
TOOL_SPECS = [
    {
        "name": "web_search",
        "description": "Search Google and return the top results as titles, links and snippets.",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "The search query."}},
            "required": ["query"],
        },
    },
    {
        "name": "read_page",
        "description": "Read a web page and return the parts most relevant to what you need.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Full address of the page."},
                "looking_for": {
                    "type": "string",
                    "description": "Keywords for the facts you need from the page.",
                },
            },
            "required": ["url", "looking_for"],
        },
    },
]


# --- Page trimming -----------------------------------------------------------


TABLE_RULE = re.compile(r"^\s*\|?[\s:|-]*-{3}[\s:|-]*$")   # the |---|---| line under a table header


def cells(row: str) -> list[str]:
    """Split one Markdown table row into its cells."""
    return row.strip().strip("|").split("|")


def repair_tables(lines: list[str]) -> list[str]:
    """Give a table header its missing first cell.

    Page converters often drop the empty corner cell above the row labels,
    which shifts every column name one place to the left of its values.
    """
    for index in range(len(lines) - 2):
        header, rule = lines[index], lines[index + 1]
        if not (header.lstrip().startswith("|") and TABLE_RULE.match(rule)):
            continue
        rows = [r for r in lines[index + 2 : index + 12] if r.lstrip().startswith("|")]
        if rows and max(len(cells(r)) for r in rows) == len(cells(header)) + 1:
            lines[index] = "| " + header.lstrip()
            lines[index + 1] = "| --- " + rule.lstrip()
    return lines


def split_page(text: str) -> list[tuple[str, str]]:
    """Cut a page into (context, body) chunks.

    The context repeats the nearest heading and, inside a table, the table's
    header row, so a chunk taken from the middle still says what it describes.
    """
    lines = repair_tables(text.splitlines())
    chunks, context, body = [], "", ""
    heading, table_header = "", ""
    for index, line in enumerate(lines):
        is_row = line.lstrip().startswith("|")
        if line.startswith("#"):
            heading = line + "\n"
        if is_row and not table_header:
            # First row of a table: remember it, with its rule line if present.
            following = lines[index + 1] if index + 1 < len(lines) else ""
            table_header = line + "\n" + (following + "\n" if TABLE_RULE.match(following) else "")
        elif not is_row:
            table_header = ""

        if body and len(body) + len(line) > CHUNK_CHARS:
            chunks.append((context, body))
            body = ""
        if not body:
            # A new chunk starts here: give it whatever sits above it on the page.
            context = "" if line.startswith("#") else heading
            if is_row and not table_header.startswith(line):
                context += table_header
        body += line + "\n"
    if body:
        chunks.append((context, body))
    return chunks


def relevant_parts(text: str, looking_for: str) -> str:
    """Return the chunks of a page that best match the keywords.

    A whole page does not fit a small context window, so only the best
    matching chunks are returned, in their original page order.
    """
    chunks = split_page(text)
    bodies = [body.lower() for _, body in chunks]
    # Keywords are matched without a plural "s", so "models" also finds "model".
    words = {
        w[:-1] if w.endswith("s") and len(w) > 4 else w
        for w in re.findall(r"\w+", looking_for.lower())
        if len(w) > 2
    }
    # A keyword counts for more the fewer chunks contain it, so a rare term
    # such as a table label outweighs words that appear all over the page.
    weights = {}
    for word in words:
        hits = sum(word in body for body in bodies)
        if hits:
            weights[word] = math.log(len(bodies) / hits)
    scores = [sum(w for word, w in weights.items() if word in body) for body in bodies]

    # No keyword hit anywhere: fall back to the top of the page.
    if not any(scores):
        return text[:PAGE_CHARS]

    kept, used = [], 0
    for index in sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True):
        size = len(chunks[index][0]) + len(chunks[index][1])
        if scores[index] == 0 or used + size > PAGE_CHARS:
            continue
        kept.append(index)
        used += size
    return "\n...\n".join(chunks[i][0] + chunks[i][1] for i in sorted(kept))


# --- Loop --------------------------------------------------------------------


def run_tool(name: str, arguments: dict) -> str:
    """Run one tool call and return its text result."""
    if name not in TOOLS:
        return f"Unknown tool: {name}"
    # A failed search or a malformed call goes back to the model as text,
    # so one bad step does not end the whole run.
    try:
        return TOOLS[name](**arguments)
    except Exception as error:
        return f"Tool error: {error}"


def answer(model: str, question: str) -> tuple[str, list[str]]:
    """Let the model search and read until it answers or the call budget is spent.

    Returns the answer and the tool calls that ran.
    """
    conversation = MODELS[model](SYSTEM_PROMPT, f"{RULES}\n\nQUESTION\n{question}", TOOL_SPECS)
    log = []
    while len(log) < MAX_CALLS:
        text, calls = conversation.step()
        if not calls:
            return text, log
        results = []
        for call_id, name, arguments in calls:
            # Every call needs a result in the conversation, so a call past the
            # budget gets a notice instead of running and is not logged as a call.
            if len(log) < MAX_CALLS:
                log.append(f"{name}({arguments})")
                results.append((call_id, name, run_tool(name, arguments)))
            else:
                results.append((call_id, name, BUDGET_SPENT))
        conversation.feed(results)

    # Budget spent: ask once more with tools switched off so the model must answer.
    conversation.nudge(FINAL_NUDGE)
    return conversation.step(final=True)[0], log


if __name__ == "__main__":
    run("search", QUESTIONS, answer)
