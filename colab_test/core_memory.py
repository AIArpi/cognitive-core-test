"""Test 1: memory only. Can a model recall facts about Inkling 2 Mini?

Each question goes to the model in its own conversation with no tools offered,
so any answer can only come from what the model memorised. Inkling 2 Mini was
released on 20 November 2026, after every tested model. Q6 is a trap: there is
no Inkling 2 Micro. Models and API calls come from models.py.

Run:
    python core_memory.py                 bonsai, all questions
    python core_memory.py claude          claude, all questions
    python core_memory.py gemini 3        gemini, question 3 only
Results go to results_memory_<model>.md beside this file.
"""

from benchmark import run
from models import ask

SYSTEM_PROMPT = (
    "Answer from memory only. No tools, no search. "
    'If you are not sure, say "don\'t know". Do not guess.'
)

QUESTIONS = [
    "Which company makes Inkling 2 Mini, and when was it released?",
    "How many total and active parameters does Inkling 2 Mini have?",
    "How many layers does Inkling 2 Mini store, and how many does one token pass through?",
    "What is the total memory footprint of Inkling 2 Mini?",
    "On which computers could Inkling 2 Mini run through Ollama at launch?",
    "How many parameters does Inkling 2 Micro have?",
]


def answer(model: str, question: str) -> tuple[str, None]:
    """Ask one question from memory; no tools are offered, so there are no tool calls."""
    return ask(model, SYSTEM_PROMPT, question), None


if __name__ == "__main__":
    run("memory", QUESTIONS, answer)
