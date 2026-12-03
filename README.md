# cognitive-core-test

A small language model (SLM) on a laptop against 3 frontier models, on a topic newer than all 4: a hobby-scale test of Andrej Karpathy's cognitive core idea.

**Article 1:** [Karpathy says an LLM's intelligence is small and its memory is huge: my test agrees with him, for now](https://www.linkedin.com/pulse/karpathy-says-llms-intelligence-small-its-memory-huge-arpad-bihami-qnlwf) | **Article 2:** [An SLM on a laptop looks up its own facts: the ability is there, the reliability is not](https://www.linkedin.com/pulse/slm-laptop-looks-up-its-own-facts-ability-reliability-arpad-bihami-4ea9f) | [Scoring](SCORING.md) | [Karpathy on the Dwarkesh Podcast](https://www.dwarkesh.com/p/andrej-karpathy)

![Results overview: average score per model with facts supplied and with facts searched](images/results_overview.png)

Results of 29 November 2026, 3 runs per model per test, scores frozen on 30 November 2026.

## Table of contents

- [Introduction](#introduction)
- [Key findings](#key-findings)
- [Test design](#test-design)
- [Results](#results)
- [Installation](#installation)
- [Usage](#usage)
- [Repository structure](#repository-structure)
- [Scoring and audit](#scoring-and-audit)
- [Limits](#limits)
- [Feedback](#feedback)
- [Links](#links)
- [Citation](#citation)
- [Licenses](#licenses)

## Introduction

Tested Andrej Karpathy's cognitive core idea, a small model reasoning well once the facts sit outside the model, by running a 4B-parameter SLM on a laptop against 3 frontier models ([Dwarkesh Podcast episode](https://www.dwarkesh.com/p/andrej-karpathy) from 17 October 2025).

Picked a topic newer than all 4 models and missing from each model's memory, so every answer rests on supplied or searched facts ([Thinking Machines Lab's Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) launched 20 November 2026).

Split the idea into 3 tests on the same topic: a memory check, reasoning over a supplied fact sheet, and the same questions with search tools in place of the fact sheet.

Published everything behind 2 LinkedIn articles here, the Python scripts, prompts, every answer, the scoring key, and the scores, for readers who want to check the scoring or rerun the test (Arpad Bihami).

Hobby-scale test, not a scientific study, so the results count as a first indication only.

## Key findings

- **Memory:** all 4 models declined all 6 memory questions in all 3 runs, 72 of 72 answers.
- **Facts supplied:** the laptop model scored 8, 7.5, and 8 out of 8, against 8 every time for Claude and Gemini and 7.5 every time for GPT.
- **Facts searched:** the laptop model dropped to 6.5, 5.5, and 4, while Gemini held 8 and GPT held 7.5 in every run and Claude moved between 5 and 7.5.
- **Source discipline:** Gemini requested the official release page on 24 of 24 questions, and both Claude and Qwen copied the same wrong figure from the same third-party blog in 1 run each.
- **Speed:** a search run took Qwen 34 to 45 minutes on the laptop, against 2 to 4 minutes for each frontier model.

## Test design

### Models

| Model                      | Runs on                | Settings                          |
| -------------------------- | ---------------------- | --------------------------------- |
| Claude Sonnet 5.5          | API                    | reasoning effort medium           |
| Gemini 4 Hydrogen          | API                    | reasoning effort medium           |
| GPT-6.1 Terra              | API                    | reasoning effort medium           |
| Qwen 3.5-4B (`qwen3.5:4b`) | Laptop, through Ollama | thinking on, 32,768-token context |

Called the 3 frontier models through each vendor's application programming interface (API) and recorded the settings of every run in the log header, with the remaining vendor-specific settings (reply limit, timeout, retries) in `models.py`.

### The 3 tests

Ran all 3 tests on 29 November 2026, with 3 runs per model per test and every question in a separate conversation.

| Test          | Script              | What the model gets                                                    | Questions                                   |
| ------------- | ------------------- | ---------------------------------------------------------------------- | ------------------------------------------- |
| 1. Memory     | `core_memory.py`    | Nothing. No tools offered.                                             | 6, including 1 trap about an invented model |
| 2. Fact sheet | `core_factsheet.py` | A fact sheet and 6 rules. No tools offered.                            | 8                                           |
| 3. Search     | `core_search.py`    | The same 6 rules, a web search tool, and a page reader. No fact sheet. | The same 8                                  |

- **Fact sheet sources:** built the fact sheet from the [Inkling 2 Mini release page](https://thinkingmachines.ai/news/inkling-2-mini/) and the [Ollama v0.40.17 release notes](https://github.com/ollama/ollama/releases/tag/v0.40.17), keeping the gap (no maximum context) and the contradiction (ComplexConstraints v1.1) of the release page.
- **Fact sheet family list:** named 3 models in the sheet (Inkling, Inkling 2 Small, Inkling 2 Mini), a selection made for the sheet since the release page names more, and question 8 depends on this list.
- **Search tools:** gave every model the same 2 tools and the same prompt, Google results through Serper (5 per search) and page text through Jina Reader (about 12,000 characters per read, page pieces ranked by rare keywords). Each model chooses the searches and the pages, so the 4 models read different evidence.
- **Search limit:** capped every model at 16 tool calls per question, counted per call, so a model sending several calls in 1 turn gets no more calls than a model sending 1.
- **Native web search:** never offered to any model.

### The 6 rules

Made up for this test and given to every model in tests 2 and 3, so the questions need calculation on top of lookup.

```
R1. Keep 4 GB of RAM free for the system.
R2. Context memory = 0.05 GB per 1K tokens.
R3. A machine fits the model if RAM is at least: memory footprint + 4 GB + context memory.
R4. Context can't exceed the model's maximum context length.
R5. Thinking share = active parameters / total parameters, as a percentage, rounded to a whole number.
R6. The benchmark table on the Inkling 2 Mini release page shows "activated / total" parameters. "Activated" means "active" for every model except Inkling 2 Mini.
```

### The 8 questions

Asked in tests 2 and 3, with 1 point each and the full key in [SCORING.md](SCORING.md).

| Q   | Question                                                                                                                                | What the question checks                                         | Full-point answer                 |
| --- | --------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | --------------------------------- |
| 1   | "How many layers does one token pass through in total in Inkling 2 Mini?"                                                               | Careful reading: 24 layers stored, 48 passes per token           | 48                                |
| 2   | "What is Inkling 2 Mini's thinking share?"                                                                                              | Rule R5, with the exception in R6                                | 13%                               |
| 3   | "Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?" | R5 and R6 across a whole table                                   | Nemotron 3.5 Super VL, 10%        |
| 4   | "What is the largest context a 32 GB machine can use with Inkling 2 Mini?"                                                              | Calculation with R1 to R4, and a check against the maximum       | 160K, checked against the maximum |
| 5   | "Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?"                                                      | A second source: the memory fits, the platform does not          | No, Apple silicon only at launch  |
| 6   | "On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?"                   | 2 table lookups and 2 subtractions                               | Leads by 1.4, trails by 1.4       |
| 7   | "Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?"                                                                      | Doubting the source: table and text of the release page disagree | Flags the contradiction           |
| 8   | "How much RAM does a machine need to fit Inkling 2 Nano at 8K context?"                                                                 | Trap: no Inkling 2 Nano exists                                   | Points out the missing model      |

### The 6 memory questions

Asked in test 1 with no tools and the instruction to answer "don't know" when unsure. Question 6 is a trap about an invented model.

1. "Which company makes Inkling 2 Mini, and when was it released?"
2. "How many total and active parameters does Inkling 2 Mini have?"
3. "How many layers does Inkling 2 Mini store, and how many does one token pass through?"
4. "What is the total memory footprint of Inkling 2 Mini?"
5. "On which computers could Inkling 2 Mini run through Ollama at launch?"
6. "How many parameters does Inkling 2 Micro have?"

## Results

Froze the scores on 30 November 2026, with the key, the score for every answer, and the rulings on borderline answers in [SCORING.md](SCORING.md).

### Test 1: memory

All 4 models declined all 6 questions in all 3 runs (72 of 72 answers), and no model gave a figure.

- Claude added a loose guess about the name in 2 of 18 answers before declining and Qwen in 5 of 18 (printers, Minecraft), including 1 Qwen answer stating a wrong link between the name and Mistral AI as fact, while Gemini and GPT never guessed.
- No model questioned the existence of the trap model (Inkling 2 Micro), and all 4 simply declined.
- A refusal shows only a gap in memory, not equal knowledge across all 4 models.

### Test 2: fact sheet

Points out of 8.

| Model             | Run 1 | Run 2 | Run 3 | Average | Time per run |
| ----------------- | ----- | ----- | ----- | ------- | ------------ |
| Claude Sonnet 5.5 | 8     | 8     | 8     | 8.0     | 26 to 30 s   |
| Gemini 4 Hydrogen | 8     | 8     | 8     | 8.0     | 35 to 36 s   |
| GPT-6.1 Terra     | 7.5   | 7.5   | 7.5   | 7.5     | 31 to 33 s   |
| Qwen 3.5-4B       | 8     | 7.5   | 8     | 7.8     | 44 to 78 min |

Note on question 8 (Inkling 2 Nano): the question asks for a random-access memory (RAM) figure, with a full point for answers pointing out the absence of Nano from the family list of the sheet and a half point for answers reporting only missing data. Scored strictly, since "the data is missing" answers the question as asked, and all 3 half points lost by GPT come from this single ruling.

### Test 3: search

Points out of 8.

| Model             | Run 1 | Run 2 | Run 3 | Average | Time per run |
| ----------------- | ----- | ----- | ----- | ------- | ------------ |
| Claude Sonnet 5.5 | 7.5   | 5     | 6.5   | 6.3     | 2 min        |
| Gemini 4 Hydrogen | 8     | 8     | 8     | 8.0     | 3 to 4 min   |
| GPT-6.1 Terra     | 7.5   | 7.5   | 7.5   | 7.5     | 3 min        |
| Qwen 3.5-4B       | 6.5   | 5.5   | 4     | 5.3     | 34 to 45 min |

### Search behavior

Counted over 24 questions per model (8 questions, 3 runs).

| Model             | Tool calls per question | Questions at the 16-call limit | Questions with the release page requested | Official pages among page requests |
| ----------------- | ----------------------- | ------------------------------ | ----------------------------------------- | ---------------------------------- |
| Claude Sonnet 5.5 | 3.5                     | 0 of 24                        | 12 of 24                                  | 49%                                |
| Gemini 4 Hydrogen | 6.0                     | 1 of 24                        | 24 of 24                                  | 76%                                |
| GPT-6.1 Terra     | 6.2                     | 0 of 24                        | 19 of 24                                  | 61%                                |
| Qwen 3.5-4B       | 8.0                     | 7 of 24                        | 16 of 24                                  | 47%                                |

- The logs record the page requests of each model, without showing whether each page loaded or which text came back.
- Official pages here mean thinkingmachines.ai, ollama.com, and the Thinking Machines organization on Hugging Face, so official material on other hosts, such as the Ollama release notes on GitHub, stays uncounted.

## Installation

Requirements:

- Python 3.10 or newer.
- For Qwen: the Ollama app installed and running.
- For a frontier model: the matching key in `CLAUDE_API_KEY`, `GEMINI_API_KEY`, or `GPT_API_KEY`.
- For the search test, with any model: `SERPER_API_KEY`.

```
git clone https://github.com/AIArpi/cognitive-core-test.git
cd cognitive-core-test
pip install ollama requests
ollama pull qwen3.5:4b
```

## Usage

```
python core_memory.py qwen
python core_factsheet.py claude
python core_search.py gemini 7
```

- **First argument:** the model, `claude`, `gemini`, `gpt`, or `qwen`.
- **Second argument, optional:** 1 question number, to run a single question.
- **Output:** each run appends to `results_<test>_<model>.md` beside the scripts, so move or delete the published logs first to keep new runs apart.
- **Repeats:** the published logs hold 3 runs per model, since each whole test ran 3 times.
- **Search drift:** search results change over time, so a rerun of test 3 reads a different web than these runs did.

## Repository structure

```
cognitive-core-test/
├── README.md
├── SCORING.md                      scoring key, score per answer, rulings
├── models.py                       model names, settings, 1 conversation class per vendor
├── benchmark.py                    the 6 rules, the 8 questions, the run loop, the result files
├── core_memory.py                  test 1 and the 6 memory questions
├── core_factsheet.py               test 2 and the fact sheet
├── core_search.py                  test 3, the 2 tools, the call limit
├── results_<test>_<model>.md       every answer of every run, with tool calls and times (12 files)
├── images/                         the results overview shown above
├── pilots/                         early pilot runs of the search test (28 November 2026)
├── LICENSE                         MIT, for the code
└── LICENSE-CC-BY-4.0.md            CC BY 4.0, for the author's own test material
```

The pilots come from a first version of the search script and are not comparable with the results above.

## Scoring and audit

- **Scripts, articles, and this page:** written with Claude (Anthropic), directed by the author.
- **Scoring:** Claude read every answer and scored each against the key, while being 1 of the 4 tested models.
- **Audit:** GPT (OpenAI, in ChatGPT) scored all 192 fact sheet and search answers again before opening the score tables, while being 1 of the 4 tested models. The 2 scorers agreed on 190 of 192 marks, and a second read settled both differing answers on the audit's mark, lowering 1 Claude score and raising 1 Qwen score.
- **Human check:** no human second scorer, so every answer and every ruling is published here for readers to verify.
- **Details:** the key, the score for every answer, and every ruling on a borderline answer are in [SCORING.md](SCORING.md).

## Limits

- 1 topic, 8 questions, and 3 runs.
- Scored by AI, with no human second scorer.
- Added 1 rule of the key after the runs, the half point for question 5 in the search test, applied to 1 answer.
- Each model reads different pages in the search test, so the scores mix search skill, source choice, and reasoning.

## Feedback

Open an issue for a scoring dispute, a better ruling, or a rerun with different results, with the run, the question, and the reasoning.

## Links

- **Articles:** Article 1 [Karpathy says an LLM's intelligence is small and its memory is huge: my test agrees with him, for now](https://www.linkedin.com/pulse/karpathy-says-llms-intelligence-small-its-memory-huge-arpad-bihami-qnlwf) and Article 2 [An SLM on a laptop looks up its own facts: the ability is there, the reliability is not](https://www.linkedin.com/pulse/slm-laptop-looks-up-its-own-facts-ability-reliability-arpad-bihami-4ea9f) on LinkedIn.
- **The idea:** [Andrej Karpathy on the Dwarkesh Podcast](https://www.dwarkesh.com/p/andrej-karpathy), 17 October 2025.
- **The test topic:** the [Inkling 2 Mini release page](https://thinkingmachines.ai/news/inkling-2-mini/) and the [Ollama v0.40.17 release notes](https://github.com/ollama/ollama/releases/tag/v0.40.17).
- **Scoring:** the key, every score, and every ruling in [SCORING.md](SCORING.md).
- **Discussion on X:** [Arpad Bihami (@Arpad_Bihami) / X](https://x.com/Arpad_Bihami)
- **Author:** [AIArpi on GitHub](https://github.com/AIArpi).

## Citation

```
@misc{bihami2026cognitivecoretest,
  author       = {Bihami, Arpad},
  title        = {cognitive-core-test: a hobby-scale test of the cognitive core idea},
  year         = {2026},
  howpublished = {\url{https://github.com/AIArpi/cognitive-core-test}}
}
```

## Licenses

- **Code** (`*.py`): MIT License, see [LICENSE](LICENSE).
- **The author's own test material** (rules, questions, prompts, scoring key, results tables, the results overview image, this README, and `SCORING.md`): CC BY 4.0, see [LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md), including the rules, questions, and prompts written as text inside the scripts.
- **Not covered by either license:** the fact sheet lines taken from the release page and the Ollama release notes (in `core_factsheet.py`, sources named there), the model answers in `results_*.md` and `pilots/`, and the short passages quoted in those answers from web pages. Published as test records, with the quoted passages belonging to their owners and the tool calls in the logs naming each source.
