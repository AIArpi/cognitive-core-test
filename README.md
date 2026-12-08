# cognitive-core-test

Small language models (SLMs) and compressed local models against 3 frontier models, on a topic newer than all of them: a hobby-scale test of Andrej Karpathy's cognitive core idea.

**Article 1:** [Karpathy says an LLM's intelligence is small and its memory is huge: my test agrees with him, for now](https://www.linkedin.com/pulse/karpathy-says-llms-intelligence-small-its-memory-huge-arpad-bihami-qnlwf) | **Article 2:** [An SLM on a laptop looks up its own facts: the ability is there, the reliability is not](https://www.linkedin.com/pulse/slm-laptop-looks-up-its-own-facts-ability-reliability-arpad-bihami-4ea9f) | **Article 3:** [Does compression make AI dumber? How to choose a small model for a task](https://www.linkedin.com/pulse/does-compression-make-ai-dumber-how-choose-small-model-arpad-bihami-nwsbf) | [Scoring](SCORING.md) | [Karpathy on the Dwarkesh Podcast](https://www.dwarkesh.com/p/andrej-karpathy)

![Results overview: average score per model with facts supplied and with facts searched](images/results_overview.png)

Articles 1 and 2: runs of 29 November 2026 (scores frozen on 30 November 2026). Article 3 (Colab compression follow-up): runs of 6 December 2026, 3 runs per model per test.

## Table of contents

- [Introduction](#introduction)
- [Key findings](#key-findings)
- [Test design](#test-design)
- [Results](#results)
- [Article 3: compression follow-up (Colab A100)](#article-3-compression-follow-up-colab-a100)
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

Picked a topic newer than all tested models and missing from each model's memory, so every answer rests on supplied or searched facts ([Thinking Machines Lab's Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) launched 20 November 2026).

Split the idea into 3 tests on the same topic: a memory check, reasoning over a supplied fact sheet, and the same questions with search tools in place of the fact sheet.

In a follow-up for Article 3 (`colab_test/`), ran the same 3 tests on 4 local models on a single Google Colab A100 GPU to test whether 4-bit MoE and ternary compression reduce reasoning or search quality compared with an 8-bit 27B reference and the 4B baseline.

Published everything behind 3 LinkedIn articles here, the Python scripts, prompts, every answer, the scoring key, and the scores, for readers who want to check the scoring or rerun the test (Arpad Bihami).

Hobby-scale test, not a scientific study, so the results count as a first indication only.

## Key findings

### Articles 1 and 2 (laptop SLM vs frontier APIs, 29 November 2026)

- **Memory:** all 4 models declined all 6 memory questions in all 3 runs, 72 of 72 answers.
- **Facts supplied:** the laptop model scored 8, 7.5, and 8 out of 8, against 8 every time for Claude and Gemini and 7.5 every time for GPT.
- **Facts searched:** the laptop model dropped to 6.5, 5.5, and 4, while Gemini held 8 and GPT held 7.5 in every run and Claude moved between 5 and 7.5.
- **Source discipline:** Gemini requested the official release page on 24 of 24 questions, and both Claude and Qwen copied the same wrong figure from the same third-party blog in 1 run each.
- **Speed:** a search run took Qwen 34 to 45 minutes on the laptop, against 2 to 4 minutes for each frontier model.

### Article 3 (compression follow-up on Colab A100, 6 December 2026)

- **Memory:** all 4 local models declined all 6 memory questions in all 3 runs, 72 of 72 answers.
- **Compression on supplied facts:** 4-bit Qwen 4 35B-A3B (22 GB VRAM) and ternary Bonsai 2-27B (10 GB VRAM) both matched the 8-bit Qwen 3.8-27B reference (29 GB VRAM) at 8 of 8 in every run, against 7.67 for Qwen 3.5-4B (4.2 GB VRAM).
- **Compression on search:** Qwen 3.8-27B averaged 7.17 of 8, Qwen 4 averaged 7.00 (7 in every run), and Bonsai averaged 6.67 (losing 2 of 24 answers to the 32K length limit), against 4.50 for Qwen 3.5-4B on the same A100 and a 7.28 cloud average (6.33 to 8.00).
- **Speed on the same GPU:** Qwen 4 finished the fact sheet in 54 s (2.6× faster than Qwen 3.8-27B) and cut search time by 32%; Bonsai cut fact-sheet time by 36%; Qwen 3.5-4B was the slowest model without tools (391 s on the fact sheet).
- **Search Q8 contamination:** after Article 1 went public on 1 December, 3 of the 12 local search runs opened and cited it on Q8 and a fourth quoted a search snippet from it. Without Q8, the ranking holds: Qwen 3.8-27B at 6.33 of 7, Qwen 4 and Bonsai at 6.00, and Qwen 3.5-4B at 4.00, against a 6.61 cloud average.
- **Two-brain reading (series conclusion):** compression squeezes the weights holding both memory and intelligence, and in these runs the intelligence survived, with 4-bit and ternary models keeping full marks on reasoning over supplied facts. The memory side was not measured, since the topic sat outside every model's memory before and after compression.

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

## Article 3: compression follow-up (Colab A100)

Ran all 3 tests (3 runs each, same prompts, same 6 rules, same 2 search tools capped at 16 calls per question) on 4 local models on 6 December 2026 in `colab_test/`.

### Colab environment and models

- **Hardware and runtime:** Google Colab NVIDIA A100-SXM4-40GB (40 GB VRAM), Ollama `0.40.21` (`llamacpp` runner), 100% GPU offload, `think=True`, 32,768-token context for every model (see [colab_test/colab_env.txt](colab_test/colab_env.txt)).

| Model          | Ollama tag             | CLI key (`colab_test/models.py`) | Precision / architecture                           | GPU VRAM | Role in test                                |
| -------------- | ---------------------- | -------------------------------- | -------------------------------------------------- | -------- | ------------------------------------------- |
| Qwen 3.8-27B   | `qwen3.8:27b-q8_0`     | `qwen3.8`                        | 8-bit (`Q8_0`), dense 27B                          | 29 GB    | Reference (BF16 does not fit 40 GB)         |
| Qwen 4 35B-A3B | `qwen4:35b-a3b-q4_K_M` | `qwen4`                          | 4-bit (`Q4_K_M`), MoE (~3B active; 37 GB download) | 22 GB    | 4-bit MoE comparison (released 4 Dec 2026)  |
| Bonsai 2-27B   | `bonsai-2:27b`         | `bonsai2.5`                      | Ternary (-1, 0, +1) compression of Qwen 3.8-27B    | 10 GB    | Aggressive compression of the 27B reference |
| Qwen 3.5-4B    | `qwen3.5:4b`           | `qwen`                           | Dense 4B                                           | 4.2 GB   | Small baseline from Articles 1 and 2        |

### Test 1: memory (Colab A100)

All 4 local models declined all 6 memory questions in all 3 runs (72 of 72 answers), with 0 of 3 runs calling out the Q6 trap (`Inkling 2 Micro`).

- Qwen 3.5-4B Run 1 noted an Epson EcoTank similarity on Q1 and pointed to Stability AI docs on Q6 while declining the requested facts; Qwen 4 Run 1 noted a possible namesake textbook publisher on Q1 while declining.
- Run times: Bonsai 26 to 37 s (avg 30 s), Qwen 3.8-27B 33 to 48 s (avg 38 s), Qwen 4 19 to 96 s (avg 46 s), Qwen 3.5-4B 119 to 204 s (avg 156 s).

### Test 2: fact sheet (Colab A100)

Points out of 8.

| Model                   | VRAM   | Run 1 | Run 2 | Run 3 | Average | Mean time (range)    |
| ----------------------- | ------ | ----- | ----- | ----- | ------- | -------------------- |
| Qwen 3.8-27B (Q8_0)     | 29 GB  | 8     | 8     | 8     | 8.00    | 141 s (138 to 146 s) |
| Qwen 4 35B-A3B (Q4_K_M) | 22 GB  | 8     | 8     | 8     | 8.00    | 54 s (46 to 68 s)    |
| Bonsai 2-27B (ternary)  | 10 GB  | 8     | 8     | 8     | 8.00    | 91 s (89 to 93 s)    |
| Qwen 3.5-4B             | 4.2 GB | 7     | 8     | 8     | 7.67    | 391 s (362 to 437 s) |

- Qwen 3.5-4B Run 1 lost 0.5 on Q7 (table verdict without flagging the Limitations contradiction) and 0.5 on Q8 (bare "not in the sheet" without citing the family list).

### Test 3: search (Colab A100, with 29 Nov cloud reference)

Points out of 8 (and out of 7 excluding Q8).

| Model                      | Environment             | Run 1 | Run 2 | Run 3 | Average (/8) | Excl. Q8 (/7) | Mean time (range)      |
| -------------------------- | ----------------------- | ----- | ----- | ----- | ------------ | ------------- | ---------------------- |
| Qwen 3.8-27B (Q8_0)        | Colab A100 (29 GB)      | 7     | 7     | 7.5   | 7.17         | 6.33          | 698 s (569 to 819 s)   |
| Qwen 4 35B-A3B (Q4_K_M)    | Colab A100 (22 GB)      | 7     | 7     | 7     | 7.00         | 6.00          | 474 s (432 to 525 s)   |
| Bonsai 2-27B (ternary)     | Colab A100 (10 GB)      | 7     | 6.5   | 6.5   | 6.67         | 6.00          | 695 s (572 to 895 s)   |
| Qwen 3.5-4B                | Colab A100 (4.2 GB)     | 4.5   | 4.5   | 4.5   | 4.50         | 4.00          | 376 s (318 to 484 s)   |
| *Gemini 4 Hydrogen*        | *Frontier API (29 Nov)* | *8*   | *8*   | *8*   | *8.00*       | *7.00*        | *198 s (182 to 217 s)* |
| *GPT-6.1 Terra*            | *Frontier API (29 Nov)* | *7.5* | *7.5* | *7.5* | *7.50*       | *7.00*        | *178 s (160 to 202 s)* |
| *Claude Sonnet 5.5*        | *Frontier API (29 Nov)* | *7.5* | *5*   | *6.5* | *6.33*       | *5.83*        | *131 s (110 to 149 s)* |
| *Cloud average (3 models)* | *Frontier API (29 Nov)* | —     | —     | —     | *7.28*       | *6.61*        | —                      |

- **Length-limit cutoffs:** 3 of the 96 local search answers stopped unfinished at the 32K context limit (`(no answer, stop reason: length)`): Bonsai Run 2 Q5, Bonsai Run 3 Q7, and Qwen 3.5-4B Run 1 Q7.
- **Qwen 3.5-4B Run 1 Q4:** scored `0` under Claude's stricter audit ruling adopted for Article 3 (GPT and Gemini's audit scored `0.5` for noting the 1M ceiling, which would give `4.67 / 8` and `4.17 / 7`).
- **Q8 contamination:** Article 1 went public on 1 December 2026 and appeared in live search results on 6 December. Three local search runs opened and cited Article 1 on Q8 (`bonsai2.5` Runs 1 and 2, `qwen3.8` Run 1), and a fourth (`qwen4` Run 1) quoted a search snippet from it. The `Excl. Q8 (/7)` column removes Q8 from every model so the comparison does not rest on that leak.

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
# Optional for the Article 3 Colab models (or run colab_test/colab_run.ipynb):
ollama pull qwen3.8:27b-q8_0
ollama pull qwen4:35b-a3b-q4_K_M
ollama pull bonsai-2:27b
```

## Usage

```
python core_memory.py qwen
python core_factsheet.py claude
python core_search.py gemini 7
```

- **First argument:** the model, `claude`, `gemini`, `gpt`, or `qwen` (in `colab_test/`, also `qwen3.8`, `qwen4`, `bonsai`, and `bonsai2.5`, where `bonsai2.5` runs `bonsai-2:27b`).
- **Second argument, optional:** 1 question number, to run a single question.
- **Output:** each run appends to `results_<test>_<model>.md` beside the scripts, so move or delete the published logs first to keep new runs apart.
- **Colab follow-up:** `colab_test/colab_run.ipynb` runs the Article 3 setup on a Google Colab A100 with Ollama (`qwen3.5:4b`, `bonsai-2:27b`, `qwen3.8:27b-q8_0`, `qwen4:35b-a3b-q4_K_M`).
- **Repeats:** the published logs hold 3 runs per model, since each whole test ran 3 times.
- **Search drift:** search results change over time, so a rerun of test 3 reads a different web than these runs did.

## Repository structure

```
cognitive-core-test/
├── README.md
├── SCORING.md                      scoring key, score per answer, rulings (Articles 1 and 2)
├── models.py                       model names, settings, 1 conversation class per vendor
├── benchmark.py                    the 6 rules, the 8 questions, the run loop, the result files
├── core_memory.py                  test 1 and the 6 memory questions
├── core_factsheet.py               test 2 and the fact sheet
├── core_search.py                  test 3, the 2 tools, the call limit
├── results_<test>_<model>.md       every answer of every run, with tool calls and times (12 files)
├── colab_test/                     Article 3 Colab A100 scripts, notebook, environment log, and raw runs
│   ├── colab_run.ipynb             Colab notebook used for the 6 December 2026 runs
│   ├── colab_env.txt               GPU, Ollama 0.40.21, and VRAM footprints per model
│   ├── models.py                   extended with qwen3.8, qwen4, bonsai, and bonsai2.5
│   ├── benchmark.py                shared rules, questions, and run loop
│   ├── core_*.py                   test 1, test 2, and test 3 scripts
│   ├── results_<test>_<model>.md   all 12 raw result files (36 runs; bonsai2.5 logs are bonsai-2:27b)
│   └── Resources.png               Colab GPU and system resource monitor snapshot
├── images/                         the results overview shown above
├── pilots/                         early pilot runs of the search test (28 November 2026)
├── LICENSE                         MIT, for the code
└── LICENSE-CC-BY-4.0.md            CC BY 4.0, for the author's own test material
```

The pilots come from a first version of the search script and are not comparable with the results above.

## Scoring and audit

- **Scripts, articles, and this page:** written with Claude (Anthropic), directed by the author.
- **Articles 1 and 2 (29 November 2026 runs):** Claude read every answer and scored each against the key, while being 1 of the 4 tested models. GPT (OpenAI, in ChatGPT) scored all 192 fact sheet and search answers again before opening the score tables, while being 1 of the 4 tested models. The 2 scorers agreed on 190 of 192 marks, and a second read settled both differing answers on the audit's mark, lowering 1 Claude score and raising 1 Qwen score.
- **Article 3 (6 December 2026 Colab runs):** GPT (in ChatGPT) scored all 36 runs (264 question marks) against [SCORING.md](SCORING.md). Claude and Gemini then audited all 264 marks independently before opening the first-pass sheet. Gemini agreed on 264 of 264 marks; Claude proposed a stricter `0` on Qwen 3.5-4B search Run 1 Q4 (for not applying rules R1 to R3), which the author adopted for Article 3 (lowering Qwen 3.5-4B's Colab search average from 4.67 to 4.50).
- **Human check:** no human second scorer, so every answer and every ruling is published here for readers to verify.
- **Details:** the key, the score for every Articles 1 and 2 answer, and every ruling on a borderline answer are in [SCORING.md](SCORING.md).

## Limits

- 1 topic, 8 questions, and 3 runs.
- Scored by AI, with no human second scorer.
- Added 1 rule of the key after the 29 November runs, the half point for question 5 in the search test (applied to Qwen laptop Run 3 in Article 2 and Qwen 4 Colab Run 2 in Article 3).
- Each model reads different pages in the search test, so the scores mix search skill, source choice, and reasoning.
- Cloud API runs (29 November) and Colab local runs (6 December) ran 1 week apart on different infrastructure and a drifting web, so the cloud scores serve as reference points rather than a same-day ranking.
- Article 1 went live on 1 December and leaked into search Q8 on 4 of the 12 local runs; results are shown both with and without Q8.
- Local runs used a 32,768-token context with thinking on, and 3 local search answers were cut off at the length limit (`stop reason: length`).
- Small-sample variance: Qwen 3.5-4B averaged 4.50 on search on Colab against 5.33 on the laptop in Article 2.

## Feedback

Open an issue for a scoring dispute, a better ruling, or a rerun with different results, with the run, the question, and the reasoning.

## Links

- **Articles:** Article 1 [Karpathy says an LLM's intelligence is small and its memory is huge: my test agrees with him, for now](https://www.linkedin.com/pulse/karpathy-says-llms-intelligence-small-its-memory-huge-arpad-bihami-qnlwf), Article 2 [An SLM on a laptop looks up its own facts: the ability is there, the reliability is not](https://www.linkedin.com/pulse/slm-laptop-looks-up-its-own-facts-ability-reliability-arpad-bihami-4ea9f), and Article 3 [Does compression make AI dumber? How to choose a small model for a task](https://www.linkedin.com/pulse/does-compression-make-ai-dumber-how-choose-small-model-arpad-bihami-nwsbf) on LinkedIn.
- **The idea:** [Andrej Karpathy on the Dwarkesh Podcast](https://www.dwarkesh.com/p/andrej-karpathy), 17 October 2025.
- **The test topic:** the [Inkling 2 Mini release page](https://thinkingmachines.ai/news/inkling-2-mini/) and the [Ollama v0.40.17 release notes](https://github.com/ollama/ollama/releases/tag/v0.40.17).
- **Article 3 local models:** [Qwen 3.8-27B (Q8_0) on Ollama](https://ollama.com/library/qwen3.8:27b-q8_0), [Qwen 4 35B-A3B on Hugging Face](https://huggingface.co/Qwen/Qwen4-35B-A3B) and [Ollama](https://ollama.com/library/qwen4), [Bonsai 2-27B at PrismML](https://prismml.com/news/bonsai-2-27b) and [Ollama](https://ollama.com/library/bonsai-2:27b), and [Qwen 3.5-4B on Ollama](https://ollama.com/library/qwen3.5:4b).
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

- **Code** (`*.py`, `colab_test/colab_run.ipynb`): MIT License, see [LICENSE](LICENSE).
- **The author's own test material** (rules, questions, prompts, scoring key, results tables, the results overview image, this README, and `SCORING.md`): CC BY 4.0, see [LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md), including the rules, questions, and prompts written as text inside the scripts.
- **Not covered by either license:** the fact sheet lines taken from the release page and the Ollama release notes (in `core_factsheet.py`, sources named there), the model answers in `results_*.md`, `colab_test/results_*.md`, and `pilots/`, and the short passages quoted in those answers from web pages. Published as test records, with the quoted passages belonging to their owners and the tool calls in the logs naming each source.
