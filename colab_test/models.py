"""Model definitions and API calls shared by every test script.

Each model is wrapped in a conversation class with the same three methods,
so a test never needs to know which vendor it is talking to:
    step(final)    send the conversation; returns (text, [(call_id, tool_name, arguments)])
    feed(results)  hand back tool results as [(call_id, tool_name, text)]
    nudge(text)    add a plain user message

A conversation is created with a system prompt, the first user message and,
optionally, a list of tool specs. Without tool specs the request carries no
tool fields at all, so the model can neither call nor see any tool.

Setup:
    pip install ollama requests
    Environment variables: CLAUDE_API_KEY, GPT_API_KEY, GEMINI_API_KEY
"""

import json
import os

import requests
from ollama import ResponseError, chat

# --- Settings ----------------------------------------------------------------

QWEN_MODEL = "qwen3.5:4b"
QWEN_38_MODEL = "qwen3.8:27b-q8_0"   # 8-bit reference for the 27B size (BF16 does not fit 40 GB)
QWEN_4_MODEL = "qwen4:35b-a3b-q4_K_M"
BONSAI_MODEL = "bonsai-2:9b"
BONSAI_25_MODEL = "bonsai-2:27b"
CLAUDE_MODEL = "claude-sonnet-5-5"
GPT_MODEL = "gpt-6.1-terra"
GEMINI_MODEL = "gemini-4-hydrogen"

EFFORT = "medium"      # reasoning level for the three frontier models
OLLAMA_THINK = True    # Enable thinking for local models
NUM_CTX = 32768        # Context window in tokens for local models
MAX_TOKENS = 16000     # Claude reply limit, thinking included
TIMEOUT = 600          # seconds to wait for one frontier API reply

# One line per model for the log header, so every result file records the settings it ran with.
SETTINGS = {
    "qwen": f"{QWEN_MODEL} through Ollama, context {NUM_CTX:,} tokens, think={OLLAMA_THINK}",
    "qwen3.8": f"{QWEN_38_MODEL} through Ollama, context {NUM_CTX:,} tokens, think={OLLAMA_THINK}",
    "qwen4": f"{QWEN_4_MODEL} through Ollama, context {NUM_CTX:,} tokens, think={OLLAMA_THINK}",
    "bonsai": f"{BONSAI_MODEL} through Ollama, context {NUM_CTX:,} tokens, think={OLLAMA_THINK}",
    "bonsai2.5": f"{BONSAI_25_MODEL} through Ollama, context {NUM_CTX:,} tokens, think={OLLAMA_THINK}",
    "claude": f"{CLAUDE_MODEL}, effort {EFFORT}",
    "gpt": f"{GPT_MODEL}, effort {EFFORT}",
    "gemini": f"{GEMINI_MODEL}, effort {EFFORT}",
}


def post(url: str, headers: dict, body: dict) -> dict:
    """POST JSON to a model API and return the parsed reply."""
    response = requests.post(url, headers=headers, json=body, timeout=TIMEOUT)
    # The error body names the problem (bad key, bad field), so it goes into the exception.
    if response.status_code >= 400:
        raise RuntimeError(f"{response.status_code} from {url}: {response.text[:800]}")
    return response.json()


# --- Conversations -----------------------------------------------------------
# Tool specs arrive in one neutral format ({"name", "description", "parameters"})
# and each class reshapes them into its vendor's format, so every model reads
# exactly the same tool wording.


class OllamaConversation:
    """Local model through Ollama."""

    model: str

    def __init__(self, system: str, prompt: str, tools: list | None = None):
        self.tools = [{"type": "function", "function": spec} for spec in tools] if tools else None
        self.messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ]

    def ask(self, final: bool):
        # On the final step the tools are left out, so the model has to answer.
        return chat(
            model=self.model,
            messages=self.messages,
            tools=None if final else self.tools,
            think=OLLAMA_THINK,
            options={"num_ctx": NUM_CTX},
        )

    def step(self, final: bool = False):
        # A local model can write a malformed tool call, which Ollama rejects
        # with an error. One retry; a second failure ends the question.
        try:
            response = self.ask(final)
        except ResponseError:
            response = self.ask(final)
        reply = response.message
        self.messages.append(reply)
        calls = [(None, c.function.name, dict(c.function.arguments)) for c in reply.tool_calls or []]
        # An empty answer is logged with the reason the model stopped
        # ("length" means the context window filled up).
        text = reply.content or f"(no answer, stop reason: {response.done_reason})"
        return text, calls

    def feed(self, results):
        for _, name, text in results:
            self.messages.append({"role": "tool", "tool_name": name, "content": text})

    def nudge(self, text: str):
        self.messages.append({"role": "user", "content": text})


class Qwen(OllamaConversation):
    model = QWEN_MODEL


class Qwen38(OllamaConversation):
    model = QWEN_38_MODEL


class Qwen4(OllamaConversation):
    model = QWEN_4_MODEL


class Bonsai(OllamaConversation):
    model = BONSAI_MODEL


class Bonsai25(OllamaConversation):
    model = BONSAI_25_MODEL


class Claude:
    """Anthropic Messages API."""

    URL = "https://api.anthropic.com/v1/messages"

    def __init__(self, system: str, prompt: str, tools: list | None = None):
        self.system = system
        self.tools = (
            [{"name": s["name"], "description": s["description"], "input_schema": s["parameters"]} for s in tools]
            if tools
            else None
        )
        self.messages = [{"role": "user", "content": prompt}]

    def step(self, final: bool = False):
        body = {
            "model": CLAUDE_MODEL,
            "max_tokens": MAX_TOKENS,
            "system": self.system,
            "messages": self.messages,
            "output_config": {"effort": EFFORT},
        }
        if self.tools:
            body["tools"] = self.tools
            # On the final step tool use is switched off, so the model has to answer.
            if final:
                body["tool_choice"] = {"type": "none"}
        headers = {"x-api-key": os.environ["CLAUDE_API_KEY"], "anthropic-version": "2023-06-01"}
        blocks = post(self.URL, headers, body)["content"]
        # The full reply goes back unchanged: thinking blocks must be returned during tool use.
        self.messages.append({"role": "assistant", "content": blocks})
        text = "".join(b["text"] for b in blocks if b["type"] == "text")
        calls = [(b["id"], b["name"], b["input"]) for b in blocks if b["type"] == "tool_use"]
        return text, calls

    def feed(self, results):
        self.messages.append(
            {
                "role": "user",
                "content": [
                    {"type": "tool_result", "tool_use_id": call_id, "content": text}
                    for call_id, _, text in results
                ],
            }
        )

    def nudge(self, text: str):
        self.messages.append({"role": "user", "content": text})


class Gpt:
    """OpenAI Responses API (this model takes tool calls only there)."""

    URL = "https://api.openai.com/v1/responses"

    def __init__(self, system: str, prompt: str, tools: list | None = None):
        self.system = system
        self.tools = [{"type": "function", **spec} for spec in tools] if tools else None
        self.items = [{"role": "user", "content": prompt}]

    def step(self, final: bool = False):
        body = {
            "model": GPT_MODEL,
            "instructions": self.system,
            "input": self.items,
            "reasoning": {"effort": EFFORT},
        }
        if self.tools:
            body["tools"] = self.tools
            # On the final step tool use is switched off, so the model has to answer.
            if final:
                body["tool_choice"] = "none"
        headers = {"Authorization": f"Bearer {os.environ['GPT_API_KEY']}"}
        output = post(self.URL, headers, body)["output"]
        # Reasoning items are replayed with the calls they belong to.
        self.items += output
        text = "".join(
            part["text"]
            for item in output
            if item["type"] == "message"
            for part in item["content"]
            if part["type"] == "output_text"
        )
        calls = [
            (item["call_id"], item["name"], json.loads(item["arguments"]))
            for item in output
            if item["type"] == "function_call"
        ]
        return text, calls

    def feed(self, results):
        for call_id, _, text in results:
            self.items.append({"type": "function_call_output", "call_id": call_id, "output": text})

    def nudge(self, text: str):
        self.items.append({"role": "user", "content": text})


class Gemini:
    """Gemini API through its OpenAI-compatible chat endpoint."""

    URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"

    def __init__(self, system: str, prompt: str, tools: list | None = None):
        self.tools = [{"type": "function", "function": spec} for spec in tools] if tools else None
        self.messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ]

    def step(self, final: bool = False):
        body = {
            "model": GEMINI_MODEL,
            "messages": self.messages,
            "reasoning_effort": EFFORT,
        }
        if self.tools:
            body["tools"] = self.tools
            # On the final step tool use is switched off, so the model has to answer.
            if final:
                body["tool_choice"] = "none"
        headers = {"Authorization": f"Bearer {os.environ['GEMINI_API_KEY']}"}
        message = post(self.URL, headers, body)["choices"][0]["message"]
        # The message goes back unchanged: it carries the thought signatures
        # that Gemini requires on the next request during tool use.
        self.messages.append(message)
        calls = [
            (c["id"], c["function"]["name"], json.loads(c["function"]["arguments"]))
            for c in message.get("tool_calls") or []
        ]
        return message.get("content") or "", calls

    def feed(self, results):
        for call_id, _, text in results:
            self.messages.append({"role": "tool", "tool_call_id": call_id, "content": text})

    def nudge(self, text: str):
        self.messages.append({"role": "user", "content": text})


MODELS = {
    "qwen": Qwen,
    "qwen3.8": Qwen38,
    "qwen4": Qwen4,
    "bonsai": Bonsai,
    "bonsai2.5": Bonsai25,
    "claude": Claude,
    "gpt": Gpt,
    "gemini": Gemini,
}


def ask(model: str, system: str, prompt: str) -> str:
    """Ask one question with no tools offered and return the answer text."""
    return MODELS[model](system, prompt).step()[0]
