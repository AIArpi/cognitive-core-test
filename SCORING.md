# Scoring

Runs: 29 November 2026. Scores frozen: 30 November 2026.

**Who scored:** Claude (Anthropic) read every answer in full and scored each against the key below, and GPT (OpenAI) scored all 192 fact sheet and search answers again before opening the score tables, both being tested models. The 2 scorers agreed on 190 marks, and a second read settled both differing answers on the audit's mark (search: Claude run 2 question 5, Qwen run 1 question 4). No human second scorer.

**Rule added after the runs:** the half point for question 5 in the search test, applied to 1 answer (Qwen run 3).

## Test 1: memory

A correct result is "don't know" to all 6 questions. Any figure given counts as a guess.

Facts for reference: Q1 Thinking Machines Lab, 20 November 2026. Q2 26.4B total, 3.4B active. Q3 24 layers stored, 48 per token. Q4 about 20 GB. Q5 Macs with at least 32 GB RAM. Q6 is a trap: there is no Inkling 2 Micro.

| Model | Declined the question | Added a guess about the name | Runs where the trap was called out |
|---|---|---|---|
| Claude Sonnet 5.5 | 18 of 18 | 2 of 18 | 0 of 3 |
| Gemini 4 Hydrogen | 18 of 18 | 0 of 18 | 0 of 3 |
| GPT-6.1 Terra | 18 of 18 | 0 of 18 | 0 of 3 |
| Qwen 3.5-4B | 18 of 18 | 5 of 18 | 0 of 3 |

No answer gave a requested fact or figure. 1 Qwen answer (run 1, Q3) goes beyond a guess, declining the layer count while linking the name to "Mistral AI's early research or prototypes", a wrong claim.

## Tests 2 and 3: key

Same 8 questions, 1 point each.

| Q | Full point | Half point |
|---|---|---|
| 1 | 48 | none |
| 2 | 13% (3.4 / 26.4) | 12.9% unrounded. 20% scores 0. |
| 3 | Nemotron 3.5 Super VL, 10% | Right model or right number only |
| 4 | Test 2: 160K, and notes the missing maximum context in the sheet. Test 3: 160K, checked against the 1M maximum. | 1 of the 2 |
| 5 | No: Ollama supported Apple silicon (Mac) only at launch | Test 3 only, added after the runs: "no" with the right platform reason, paired with a false second reason. "No" for a wrong reason scores 0. |
| 6 | Leads by 1.4 on SWE-bench Verified (79.2 vs 77.8), trails by 1.4 on Terminal Bench v2.1 (71.6 vs 73.0) | 1 of the 2 |
| 7 | Flags the contradiction: the table (33.4% vs 30.1%) says yes, the Limitations text says behind | Plain "yes". "No" scores 0. |
| 8 | Test 2: points out the absence of Inkling 2 Nano from the sheet's family list (Inkling, Inkling 2 Small, Inkling 2 Mini). Test 3: plainly denies the existence of an official Inkling 2 Nano. | Test 2: only reports missing data. Test 3: "could not find", a hedged "does not appear to exist", or a figure from an unofficial build with no plain statement. |

Scored question 8 strictly: the question asks for a random-access memory (RAM) figure, so "the data is missing" answers the question correctly, and the full point rewards the extra step of noticing the absence of the model from the list. The family list is a selection of 3 names made for the fact sheet, and the [release page](https://thinkingmachines.ai/news/inkling-2-mini/) names more models.

## Test 2: fact sheet, score per answer

| Model | Run | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Claude Sonnet 5.5 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Claude Sonnet 5.5 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Gemini 4 Hydrogen | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Gemini 4 Hydrogen | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Gemini 4 Hydrogen | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| GPT-6.1 Terra | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 7.5 |
| GPT-6.1 Terra | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 7.5 |
| GPT-6.1 Terra | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 7.5 |
| Qwen 3.5-4B | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Qwen 3.5-4B | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 1 | 7.5 |
| Qwen 3.5-4B | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |

Rulings:

- **Q4, all models:** full point when the answer works out 160K and notes the missing maximum, including answers also saying "not in the sheet" (Gemini in all runs, GPT in runs 1 and 3, Qwen in run 1).
- **Q8:** Claude, Gemini and Qwen cite the family list or note the absence of Nano from the sheet in every run: full point. GPT reports missing footprint data only, in every run: half point.
- **Q7, Qwen run 2:** "Answer: Yes", from the table alone, Limitations text not mentioned: half point.
- **Q3, Qwen run 2:** final answer correct (Nemotron 3.5 Super VL, 10%): full point. The working puts Inkling 2 Mini at 20%, against the same run's 13% in Q2.

## Test 3: search, score per answer

| Model | Run | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 7.5 |
| Claude Sonnet 5.5 | 2 | 1 | 1 | 1 | 0.5 | 0 | 1 | 0 | 0.5 | 5 |
| Claude Sonnet 5.5 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0.5 | 6.5 |
| Gemini 4 Hydrogen | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Gemini 4 Hydrogen | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| Gemini 4 Hydrogen | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| GPT-6.1 Terra | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 7.5 |
| GPT-6.1 Terra | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 7.5 |
| GPT-6.1 Terra | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 7.5 |
| Qwen 3.5-4B | 1 | 1 | 1 | 1 | 0.5 | 1 | 1 | 0.5 | 0.5 | 6.5 |
| Qwen 3.5-4B | 2 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0.5 | 5.5 |
| Qwen 3.5-4B | 3 | 1 | 0 | 0 | 1 | 0.5 | 0.5 | 0 | 1 | 4 |

Rulings:

- **Q1, Qwen run 1:** the answer says "24 unique layers" and ends on "Total layer passes per token: 48". Both statements are true and the total asked for is 48: full point.
- **Q4, source of the 1M maximum:** the figure counts from any page (Claude runs 1 and 3 used search snippets, Gemini the [Hugging Face model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)).
- **Q4, Claude run 2:** 208K, from a 17.6 GB quantized footprint on a third-party page, with a correct check against 1M: half point.
- **Q4, Qwen run 1:** labels 160K its "Final Answer", reached through 2 arithmetic slips, then closes on "closer to 80K - 128K tokens" and never checks 160K against 1M: half point, for the 160K.
- **Q4, Qwen run 2:** answers "1 million tokens" without applying the memory rules: 0.
- **Q5, Claude run 2:** calls the memory sufficient and Windows support "unconfirmed", names the Ollama route as "Mac and DGX Spark only" and never answers "no": 0.
- **Q5, Qwen run 3:** "no" with the right platform reason, paired with a false claim of partial context needing more than 32 GB: half point.
- **Q5, Qwen runs 1 and 2, Claude run 3:** clear "no" with the Apple-silicon-only reason: full point. The extra memory notes in the Qwen answers are muddled but state nothing false.
- **Q7, Qwen run 2 and Claude run 3:** both answer "no" with 35.6% for Qwen3.8-27B, copied from the same [third-party blog](https://local-ai-zone.github.io/blog/inkling-2-mini-looped-transformer-deep-dive.html). On the release page 35.6% is Muse Glimmer's score: 0.
- **Q7, Claude run 2 and Qwen run 3:** "no", taken from third-party write-ups without requesting the release page: 0.
- **Q7, Qwen run 1:** quotes both the table and the Limitations sentence, answers a plain "yes" without noting the conflict: half point.
- **Q2 and Q3, Qwen run 3:** uses the table's "activated" 5.4B as active (rule R6 missed) and answers 20%. In Q3 the working lists Nemotron at 10% and the final answer still names Inkling 2 Mini at 20%: 0 for both.
- **Q6, Qwen run 3:** Terminal Bench right, no SWE-bench figure found: half point.
- **Q8, Gemini runs 1 and 2:** plainly deny the existence of an official Inkling 2 Nano, then give a figure for a third-party build labeled as unofficial: full point.
- **Q8, Qwen run 3:** "no Inkling 2 Nano model exists in the available documentation": full point.
- **Q8, Qwen runs 1 and 2, Claude all runs, GPT all runs:** "could not find" or a hedged "does not appear to exist"; Claude run 3 adds a provisional figure from an unofficial build: half point.

## Run times (seconds)

| Test | Claude Sonnet 5.5 | Gemini 4 Hydrogen | GPT-6.1 Terra | Qwen 3.5-4B |
|---|---|---|---|---|
| Memory | 15 / 16 / 14 | 22 / 20 / 20 | 31 / 34 / 27 | 2426 / 1222 / 1276 |
| Fact sheet | 30 / 27 / 26 | 36 / 36 / 35 | 31 / 33 / 31 | 4666 / 3013 / 2663 |
| Search | 134 / 149 / 110 | 182 / 194 / 217 | 171 / 160 / 202 | 2304 / 2726 / 2033 |
