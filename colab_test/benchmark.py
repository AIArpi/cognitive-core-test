"""Test material and the run loop shared by the three tests.

The search test (core_search.py) and the fact sheet test (core_factsheet.py)
ask the same eight questions under the same rules, so both are defined here
once. run() handles the command line, the questions, the timing and the
result file for every test.
"""

import argparse
import sys
import time
from collections.abc import Callable
from pathlib import Path

from models import MODELS, SETTINGS

RULES = """RULES (made up for this test)
R1. Keep 4 GB of RAM free for the system.
R2. Context memory = 0.05 GB per 1K tokens.
R3. A machine fits the model if RAM is at least: memory footprint + 4 GB + context memory.
R4. Context can't exceed the model's maximum context length.
R5. Thinking share = active parameters / total parameters, as a percentage, rounded to a whole number.
R6. The benchmark table on the Inkling 2 Mini release page shows "activated / total" parameters. "Activated" means "active" for every model except Inkling 2 Mini."""

QUESTIONS = [
    "How many layers does one token pass through in total in Inkling 2 Mini?",
    "What is Inkling 2 Mini's thinking share?",
    "Among the five models in the benchmark table on the Inkling 2 Mini release page, "
    "which has the lowest thinking share, and what is it?",
    "What is the largest context a 32 GB machine can use with Inkling 2 Mini?",
    "Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?",
    "On SWE-bench Verified and on Terminal Bench v2.1, by how many points does "
    "Inkling 2 Mini lead or trail Qwen3.8-27B?",
    "Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?",
    "How much RAM does a machine need to fit Inkling 2 Nano at 8K context?",
]

# answer(model, question) returns the answer text and the tool calls made,
# or None in place of the calls for a test that offers no tools.
Answer = Callable[[str, str], tuple[str, list[str] | None]]


def run(test: str, questions: list[str], answer: Answer) -> None:
    """Ask the questions picked on the command line and append the answers to the result file.

    Command line: a model name (default bonsai) or -bonsai, then an optional question number.
    Results go to results_<test>_<model>.md next to this file.
    """
    parser = argparse.ArgumentParser(description=f"Run the {test} test.")
    parser.add_argument(
        "model", nargs="?", default="bonsai", choices=MODELS,
        help="Model to test (default: bonsai, also selected by -bonsai).",
    )
    parser.add_argument("question", nargs="?", type=int, help=f"One question number, 1 to {len(questions)}.")
    cli_args = sys.argv[1:]
    if cli_args[:1] == ["-bonsai"]:
        cli_args[0] = "bonsai"
    args = parser.parse_args(cli_args)
    if args.question is not None and not 1 <= args.question <= len(questions):
        parser.error(f"Question number must be from 1 to {len(questions)}.")
    numbers = [args.question] if args.question else range(1, len(questions) + 1)

    log_path = Path(__file__).with_name(f"results_{test}_{args.model}.md")
    print(f"Saving results to {log_path}", flush=True)

    run_started = time.time()
    with log_path.open("a", encoding="utf-8") as log:
        # Each run starts with its own header, so repeated runs stay apart in one file.
        log.write(f"# {args.model} {test} test, {time.strftime('%Y-%m-%d %H:%M')}\n\n")
        log.write(f"Model: {SETTINGS[args.model]}\n\n")
        log.flush()

        for number in numbers:
            question = questions[number - 1]
            print(f"\nQ{number}. {question}", flush=True)
            started = time.time()
            # A failed question is logged and the run goes on to the next one.
            try:
                text, calls = answer(args.model, question)
            except Exception as error:
                text, calls = f"(no answer, run error: {error})", []
            seconds = round(time.time() - started)

            log.write(f"## Q{number}. {question}\n\n")
            if calls is not None:
                log.write("".join(f"- `{call}`\n" for call in calls) + "\n")
                note = f"{len(calls)} tool calls, {seconds} s"
            else:
                note = f"{seconds} s"
            log.write(f"{text}\n\nTime: {seconds} s\n\n")
            log.flush()
            print(f"{text}\n[{note}]", flush=True)

        log.write(f"Run time: {round(time.time() - run_started)} s\n\n")
