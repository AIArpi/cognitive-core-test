"""Test 2: the search questions answered from a fact sheet, with no search.

Every model gets the same fact sheet, the same rules and the same eight
questions as the search test, each in its own conversation with no tools
offered. Score differences therefore come from reading and reasoning, not
from memory or search. Models and API calls come from models.py, the rules
and questions from benchmark.py.

The fact sheet is taken from two official sources:
  - the Inkling 2 Mini release page (thinkingmachines.ai/news/inkling-2-mini/,
    20 November 2026), shortened to what the questions need plus a few
    distractor rows;
  - Ollama's v0.40.17 release notes, for the platform supported at launch.
It keeps the release page's own gaps and conflicts: no maximum context is
given, and the Limitations text contradicts the ComplexConstraints row of
the table.

Run:
    python core_factsheet.py              bonsai, all questions
    python core_factsheet.py claude       claude, all questions
    python core_factsheet.py gemini 7     gemini, question 7 only
Results go to results_factsheet_<model>.md beside this file.
"""

from benchmark import QUESTIONS, RULES, run
from models import ask

SYSTEM_PROMPT = (
    "Use ONLY the fact sheet below. Do not use outside knowledge. "
    "Show your working briefly. "
    'If the sheet does not contain the answer, say "not in the sheet".'
)

FACT_SHEET = """FACT SHEET: Inkling 2 Mini
Sources: Inkling 2 Mini release page (Thinking Machines Lab, 20 November 2026) and Ollama v0.40.17 release notes.

Model (release page)
- Inkling 2 Mini is a Mixture-of-Experts model with 26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping.
- It has 24 layers, divided into four blocks of six layers each. The two middle blocks run three times, while the first and last blocks each run once. Blocks 2 and 3 share weights across the three passes.
- The total memory footprint of Inkling 2 Mini is about 20 GB.
- At launch, Inkling 2 Mini runs through Ollama on any Mac (MacBook, Mac Mini) with at least 32 GB RAM.
- Model family listed on the page: Inkling, Inkling 2 Small, Inkling 2 Mini.

Ollama v0.40.17 release notes
- inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in an upcoming release.

Limitations (release page)
- Inkling 2 Mini is not the strongest small model for multi-turn chat or for instructions with many constraints: it scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, behind Qwen3.8-27B on both.

Benchmark table (release page)
| | Inkling 2 Mini | Gemma 4 31B | Muse Glimmer | Qwen3.8-27B | Nemotron 3.5 Super VL |
|---|---|---|---|---|---|
| Params (B) activated / total | 5.4/26.4 | 30.7/30.7 | 30.0/30.0 | 27.0/27.0 | 12.0/124.5 |
| DeepSWE v1.1 | 48.2% | 0.3% | 4.4% | 42.2% | 24.7% |
| Terminal Bench v2.1 | 71.6% | 43.4% | 51.7% | 73.0% | 60.7% |
| SWE-bench Verified | 79.2% | 46.1% | 76.0% | 77.8% | 71.1% |
| BrowseComp | 79.0% | 37.0% | 63.9% | 61.6% | 78.9% |
| MCP Atlas | 82.7% | 54.2% | 75.5% | 77.3% | 67.7% |
| ComplexConstraints v1.1 | 33.4% | 31.6% | 35.6% | 30.1% | 30.1% |"""


def answer(model: str, question: str) -> tuple[str, None]:
    """Ask one question with the fact sheet and rules; no tools are offered, so there are no tool calls."""
    return ask(model, SYSTEM_PROMPT, f"{FACT_SHEET}\n\n{RULES}\n\nQUESTION\n{question}"), None


if __name__ == "__main__":
    run("factsheet", QUESTIONS, answer)
