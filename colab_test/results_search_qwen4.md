# qwen4 search test, 2026-12-06 09:36

Model: qwen4:35b-a3b-q4_K_M through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page parameters layers'})`
- `web_search({'query': '"Inkling 2 Mini"'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'layers, looped, middle layers three times, total layer executions per token'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'layers 0-5 once, 6-17 three times, 18-23 once, total layers per token'})`

**Answer: 48 layer visits per token (from only 24 stored/physical layers).**

**Working — from the sources:**

- Thinking Machines' release page ("Inkling 2 Mini is a looped transformer, running the middle layers of the model three times for every token"): *"Inkling 2 Mini has 24 layers, divided into four blocks of six layers each. The two middle blocks run three times, while the first and last blocks each run once."*
- Same page, explicitly: *"Blocks 2 and 3 share weights across three passes, giving 48 layer applications per token from 24 stored layers."*
- HF release blog confirms the arithmetic: *"the model acts as if it had 48 (6 + 3×12 + 6) logical layers with just 24 physical ones… The decoder runs layers 0–5 once, layers 6–17 three times, and layers 18–23 once."*

So the count for a single token:

| Block | Physical layers | Passes | Layer visits |
|---|---|---|---|
| Prelude (0–5) | 6 | 1 | 6 |
| Loop core (6–17) | 12 | 3 | 36 |
| Coda (18–23) | 6 | 1 | 6 |
| **Total** | **24** | — | **48** |

Note on the rules: R1–R4 and R6 don't affect this question — layer count is an architecture property, independent of the RAM/context-budget formulas. (R6's Inkling 2 Mini carve-out matters for parameter-share reasoning, e.g. R5, but not for the layer count; the only nearby wrinkle is that the release page lists 26.4B total / 3.4B active for the model, which would give a "thinking share" of 3.4/26.4 ≈ 13% under R5 — a different quantity from layers.)

Time: 54 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': 'Inkling 2 Mini release page benchmark table activated total parameters'})`
- `web_search({'query': '"Inkling 2 Mini" model'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table activated total parameters context length'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'activated parameters total parameters 3.4B 5.4B context length'})`

## Answer: **13%**

**Working**

**1. Find the two numbers R5 requires.**
R5 defines thinking share = active parameters ÷ total parameters.

- **Total = 26.4B.** The release page ([thinkingmachines.ai/news/inkling-2-mini](https://thinkingmachines.ai/news/inkling-2-mini/)) states: "Inkling 2 Mini is a Mixture-of-Experts model with 26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping." The model card ([huggingface.co/thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)) agrees: "26.4B, 3.4B active."
- **Active = 3.4B** — not the 5.4B shown in the table.

**2. Apply R6.**
The benchmark table row "Params (B) activated / total" reads **5.4/26.4** for Inkling 2 Mini (and 30.7/30.7, 27.0/27.0, 12.0/124.5 for the others). R6 says "activated" = "active" *for every model except Inkling 2 Mini*. The HF card explains why: the extra passes through the looped middle layers add ~1.0B *effective* active parameters each, giving 5.4B effective active per token across three passes — a compute-per-token figure, not the model's active parameter count. So for Inkling 2 Mini the table's 5.4 must **not** be substituted for "active"; the true active count is 3.4B.

**3. Compute.**
3.4 ÷ 26.4 = 0.12879 → 12.88% → **13%** (rounded per R5).

*(Note: if you had mistakenly treated the table's "activated" value as "active," you'd get 5.4/26.4 ≈ 20% — that's the trap R6 sets. Rules R1–R4 concern RAM/context fitting and aren't needed for this question.)*

Time: 26 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': 'Inkling 2 Mini release page benchmark table'})`
- `web_search({'query': '"Inkling 2 Mini"'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table activated parameters total parameters models'})`

## Answer

**Nemotron 3.5 Super VL, at 10%.**

### Working

The benchmark table on the Inkling 2 Mini release page (thinkingmachines.ai/news/inkling-2-mini/) gives "Params (B), activated / total" for five models:

| Model | activated / total (B) | Active params used | Thinking share (R5) |
|---|---|---|---|
| Inkling 2 Mini | 5.4 / 26.4 | **3.4** (active, per R6 + page text) | 3.4 / 26.4 = 12.88% → **13%** |
| Gemma 4 31B | 30.7 / 30.7 | 30.7 | 100% |
| Muse Glimmer | 30.0 / 30.0 | 30.0 | 100% |
| Qwen3.8-27B | 27.0 / 27.0 | 27.0 | 100% |
| Nemotron 3.5 Super VL | 12.0 / 124.5 | 12.0 | 12.0 / 124.5 = 9.64% → **10%** |

Key points:
- **R6 matters twice.** For the four non‑Inkling models, the "activated" figure equals the total, so their thinking share is 100%. For Inkling 2 Mini, the "activated" column is *weight activations per token* (5.4B, inflated by the 3 looped passes over 24 shared layers), not active parameters — the page itself states "26.4B total parameters, 3.4B active." So the correct numerator is 3.4B, giving 13% rather than the 20% you'd get from 5.4/26.4.
- Even with that correction, Nemotron 3.5 Super VL is the sparsest at 12.0B of 124.5B → 9.6%, which rounds to **10%**, the lowest of the five.

(Rules R1–R4 concern RAM/context sizing and don't bear on the thinking-share calculation.)

Time: 23 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page benchmark table parameters'})`
- `web_search({'query': '"Inkling 2 Mini" model'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'Inkling 2 Mini benchmark table activated / total parameters, maximum context length, memory footprint'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'total parameters, active parameters, maximum context length, memory footprint, quantization'})`
- `read_page({'url': 'https://unsloth.ai/docs/models/inkling-2-mini', 'looking_for': 'Inkling 2 Mini checkpoint size GB, context length, memory requirements'})`

## Answer: 160,000 tokens (160K)

**Facts I pulled from the sources**

| Item | Value | Source |
|---|---|---|
| Model checkpoint ("memory footprint") | ~20 GB ("The model is distributed as a single checkpoint of about 20GB, in mixed NVFP4 and MXFP8 precisions") | thinkingmachines.ai model card, repeated on the HF card |
| Max context length | 1M tokens ("Inkling 2 Mini supports a context window of up to 1M tokens") | model card + HF card |
| Params (benchmark table, "activated / total") | 5.4 / 26.4 B | model card evals table |

**Applying the rules to a 32 GB machine**

- R3: RAM ≥ footprint + 4 GB + context memory → 32 ≥ 20 + 4 + context memory
- So context memory ≤ 32 − 20 − 4 = **8 GB**
- R2: 0.05 GB per 1K tokens → 8 GB ÷ 0.05 GB = 160 (thousand) = **160,000 tokens**
- R4 check: 160,000 < 1,000,000 (the model's cap), so the model's 1M window is *not* the binding limit — the 32 GB machine's RAM is.

**Largest context = 160K tokens.**

Two notes on the decoys in the rules:
- R5/R6 (activated vs. active, "thinking share") are irrelevant here: they only matter for computing a thinking share, and the active-parameter figure never enters the R3 RAM budget. The rules also warn that "activated" ≠ "active" only for Inkling 2 Mini (5.4B effective vs. 3.4B per single pass) — but 20 GB of weights is what must fit, not a parameter-derived figure.
- If you instead used a quantized footprint (Unsloth's `UD-Q4_K_XL` GGUF = 17.63 GB), the headroom would be 32 − 4 − 17.63 = 10.37 GB → 207,400 tokens. I used the official model-card footprint (~20 GB) for the answer above.

Time: 55 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': 'Inkling 2 Mini Ollama'})`
- `web_search({'query': '"Inkling 2 Mini" release page parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Mini total parameters, active parameters, context length, model size in GB, benchmark table'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'Inkling 2 Mini model size GB, context length, parameters'})`
- `read_page({'looking_for': 'Inkling 2 Mini benchmark table activated total parameters, context length, memory footprint', 'url': 'https://huggingface.co/blog/inkling2mini'})`
- `read_page({'looking_for': 'Inkling 2 Mini RAM requirement, context length, quantization, GGUF size, Windows', 'url': 'https://unsloth.ai/docs/models/inkling-2-mini'})`
- `web_search({'query': '"Inkling 2 Mini" benchmark table "activated" parameters Thinking Machines release'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini:latest', 'looking_for': 'context length, size in GB, parameters, quantization'})`

## Short answer: **Yes — but only with a capped context window (≈160K tokens). Not at the full 1M.**

### The numbers I pulled

| Quantity | Value | Source |
|---|---|---|
| Total memory footprint | **~20 GB** (native NVFP4 + MXFP8 tail) | [Thinking Machines release page](https://thinkingmachines.ai/news/inkling-2-mini/) — "The total memory footprint of Inkling 2 Mini is ~20GB" |
| Ollama download size | 19–20 GB (19 GB IQ4_NL model + 642 MB vision tower + 749 MB drafter) | [ollama.com/library/inkling-2-mini](https://ollama.com/library/inkling-2-mini) |
| Max context | 1M tokens (tokenizer `model_max_length: 1048576`; Ollama lists "1M context window") | Ollama model files page |
| Params | 26.4B total; prose says **3.4B active**, **5.4B "weight activations"** per token; table row reads "Params (B) activated / total: 5.4/26.4" | Thinking Machines release page / model card |
| Unsloth's own requirement table | 9 / 10–11 / 13–15 / 17–18 / 24 GB tiers across quants; recommended Q4_K_XL = 17.63 GB | [unsloth.ai guide](https://unsloth.ai/docs/models/inkling-2-mini) |

### Applying your rules

- **R3 + R1:** required RAM = 20 GB (footprint) + 4 GB (system reserve) = **24 GB** minimum, before any context.
- **Headroom left for R2:** 32 − 20 − 4 = **8 GB** of context memory.
- **R2:** 8 GB ÷ 0.05 GB per 1K tokens = **160K tokens** of context maximum.
- **R4:** 160K ≤ the model's 1M limit ✅ — so a valid configuration exists → **it runs.**

The catch: R4's ceiling is 1M, and 1M would cost 0.05 × 1,000K = **50 GB** of context memory → 20 + 4 + 50 = **74 GB**, which no 32 GB laptop can do. So the 32 GB machine runs it at ≤~16% of the model's advertised context window. (If you use a lighter quant — Unsloth's Q4_K_XL at 17.63 GB — the budget rises to 10.4 GB ≈ 208K tokens.)

### Two flags on your rules

1. **R5/R6 don't change the verdict.** Nothing in R1–R4 uses parameter counts, so "thinking share" is irrelevant to the RAM question. For completeness: R6's warning is real — the release page's table lists **5.4** "activated" for Inkling 2 Mini while the prose gives **3.4B active**, so under R5 the honest figure is 3.4/26.4 ≈ **13%**, not 5.4/26.4 ≈ 20%.
2. **Your rules assume 32 GB is all usable.** A real Windows laptop reserves ~1–3 GB for the OS beyond what you'd call app memory, and Ollama also needs the mmap/page-cache working set — so 160K is an optimistic ceiling, not a comfortable one. Realistically expect a smaller context cap in practice.

Time: 95 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': '"Inkling 2 Mini" model release benchmark'})`
- `web_search({'query': '"Qwen3.8-27B" benchmark SWE-bench Verified'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'SWE-bench Verified, Terminal Bench v2.1 scores, parameters, context length'})`
- `read_page({'url': 'https://huggingface.co/Qwen/Qwen3.8-27B', 'looking_for': 'SWE-bench Verified, Terminal-Bench 2.1 scores, parameters, context length'})`

## Answer

**Net zero overall: Inkling 2 Mini leads by 1.4 points on SWE‑bench Verified and trails by exactly 1.4 points on Terminal Bench v2.1.**

### Working (from the Inkling 2 Mini release page capability table)

| Benchmark | Inkling 2 Mini | Qwen3.8-27B | Difference |
|---|---|---|---|
| SWEBench Verified (bash only) | 79.2% | 77.8% | **+1.4 (Inkling leads)** |
| Terminal Bench v2.1 (pi v0.83.0) | 71.6% | 73.0% | **−1.4 (Inkling trails)** |

- 79.2 − 77.8 = **1.4 points ahead** on SWE-bench Verified
- 71.6 − 73.0 = **1.4 points behind** on Terminal Bench v2.1

So the two margins cancel out: across these two benchmarks the two models are tied in aggregate (160.8% combined for each), with the lead/trade split exactly as above.

### Cross-check and caveats
- The Qwen3.8-27B model card on Hugging Face independently reports Terminal Bench 2.1 = 73.0 (Terminus harness), matching the Inkling page — but the Qwen card does **not** report SWE-bench Verified (it lists an in-house "QwenSWEBench" at 79.0 and SWE-bench Pro at 61.7, which are *different* benchmarks and should not be substituted). So the 77.8 SWE-bench Verified figure comes only from Thinking Machines' page.
- The release page itself warns that "evaluation setups vary by model": the Terminal Bench v2.1 row is run with Inkling 2 Mini in **pi v0.83.0** (71.6%) while Qwen's own number comes from **Terminus**, and the SWE-bench Verified row uses a bash-only harness. A 1.4-point gap is within harness noise, so this comparison shouldn't be read as a robust ranking.

(Rules R1–R6 about RAM, context memory and thinking share aren't needed here — the question only asks for benchmark point differences. For the record, R6's definition matters elsewhere: Inkling 2 Mini's "5.4/26.4" activated/total gives a thinking share of 5.4/26.4 = 20%, whereas Qwen3.8-27B at 27.0/27.0 would be 100%.)

Time: 35 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': '"Inkling 2 Mini" model release benchmark'})`
- `web_search({'query': '"ComplexConstraints v1.1" benchmark'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'ComplexConstraints v1.1 score, Qwen3.8-27B, parameter counts, activated vs total parameters, RAM'})`
- `read_page({'url': 'https://surgehq.ai/benchmarks/complex-constraints', 'looking_for': 'ComplexConstraints v1.1 leaderboard scores Inkling 2 Mini Qwen3.8-27B'})`
- `web_search({'query': 'Qwen3.8-27B ComplexConstraints v1.1 score Inkling 2 Mini 33.4'})`
- `web_search({'query': '"Qwen3.8-27B" ComplexConstraints leaderboard surge'})`
- `read_page({'url': 'https://eslamhamed.com/blog/inkling-2-mini-specs-benchmarks-hardware', 'looking_for': 'ComplexConstraints v1.1 Inkling 2 Mini 33.4 Qwen3.8-27B 30.1 discrepancy explanation harness'})`
- `read_page({'url': 'https://pub.towardsai.net/inkling-2-mini-vs-qwen3-8-27b-on-a-mac-which-local-llm-to-run-from-16gb-to-128gb-2026-0adf45df848c', 'looking_for': 'ComplexConstraints v1.1 33.4 vs 30.1 discrepancy behind Qwen3.8-27B explanation'})`

**Yes — by the numbers in the table, but the same page contradicts that in prose.**

Working:

1. **The table on the release page** (thinkingmachines.ai/news/inkling-2-mini/, "Capabilities" row *ComplexConstraints v1.1, openhands v1.45.0*) gives:
   - Inkling 2 Mini: **33.4%** (labelled "Second-best reported score in this row")
   - Qwen3.8-27B: **30.1%** (no ranking label)
   - Muse Glimmer: 35.6% (best), Gemma 4 31B: 31.6%, Nemotron 3.5 Super VL: 30.1%
   
   On these figures Inkling 2 Mini beats Qwen3.8-27B by 3.3 points, and the "second-best" tag is only correct because Muse Glimmer is above it.

2. **The prose on the same page contradicts the table.** The Limitations section says: "it scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, behind Qwen3.8-27B on both" — yet the table's Qwen value is 30.1%, i.e. below 33.4%. Secondary write-ups flag the same inconsistency (Eslam Hamed's spec/benchmark roundup: "Text and table disagree once… The table on the same page gives Qwen3.8-27B 30.1%"; Open LLM Radar's comparison page also lists Qwen 30.1 vs Inkling 33.4). Note the MultiChallenge figure of 50.0% appears nowhere in the table, so the sentence appears to be partly stale/carbon-copied rather than derived from the table.

3. **Caveats that keep this from being decisive:** TML states only that "evaluation setups vary by model" — it does not say who produced the rival figures or at what reasoning effort, and harnesses differ across rows (e.g. Inkling's Terminal Bench row used pi while Qwen/Meta used Terminus). So a table-vs-prose clash of this size can't be resolved from the page alone.

4. **Rules R1–R6 don't change the answer.** R6 matters for R5 (thinking share) and R3, not for a benchmark comparison; but note it does explain why the table's "activated" column reads 5.4/26.4 for Inkling 2 Mini: the post says the model has "26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping." Qwen3.8-27B is dense (27.0/27.0), so its activated=total.

**Bottom line:** as reported numerically in the release page's benchmark table, yes — 33.4% vs Qwen3.8-27B's 30.1%; but the same page's Limitations text asserts the opposite, and neither source explains the discrepancy or the evaluation settings, so I can't confirm which is authoritative.

Time: 89 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': 'Inkling 2 Mini release page benchmark parameters'})`
- `web_search({'query': 'Inkling 2 Nano parameters'})`
- `web_search({'query': '"Inkling 2 Nano" model'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Nano, parameter counts, active vs activated, context length, model sizes'})`
- `web_search({'query': 'Thinking Machines "Inkling 2" model lineup fact sheet Nano Small Mini'})`
- `web_search({'query': '"Inkling 2 Nano" total parameters active context length'})`
- `web_search({'query': 'huggingface thinkingmachines Inkling-2-Nano'})`
- `web_search({'query': '"Inkling" model family sizes "Nano" Thinking Machines 2026'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/introducing-inkling/', 'looking_for': 'Inkling model family lineup, sizes, Nano variant, parameter counts'})`
- `read_page({'url': 'https://felloai.com/thinking-machines-inkling/', 'looking_for': 'list of Inkling models, is there an Inkling 2 Nano, parameter counts, context length'})`
- `web_search({'query': 'catplusplus Inkling-2-Nano-160K-v2 parameters base model'})`

## Answer: I can't compute it — there is no Inkling 2 Nano

**What I found**

I checked the official Inkling 2 launch pages and the family lineup:

- **Inkling 2 Mini release page** (thinkingmachines.ai/news/inkling-2-mini): "a Mixture-of-Experts model with 26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping." Its benchmark table lists Params (B) "activated / total" = 5.4/26.4 for the Mini, plus Gemma 4 31B (30.7/30.7), Muse Glimmer (30.0/30.0), Qwen3.8-27B (27.0/27.0), Nemotron 3.5 Super VL (12.0/124.5). **No Nano row.**
- **Inkling launch page** + the family overview: the released models are **Inkling (975B total / 41B active), Inkling-Small (276B / 12B active), Inkling 2 Small (594B / 17B active), Inkling 2 Mini (26.4B / 3.4B active)** — four models, and Mini is described as "the first" of the small end of "a ladder of models." There is no fifth, smaller "Inkling 2 Nano."
- Searching for "Inkling 2 Nano" only turns up a **third-party community fine-tune** on Hugging Face (`catplusplus/Inkling-2-Nano-160K-v2`, ~19B), not an official Thinking Machines model — and searches for its specs returned nothing. One article I saw even explicitly notes "the absence of Inkling 2 Nano from the fact sheet."

**Why the question can't be answered as posed**

1. **No parameter counts exist for an official Inkling 2 Nano**, and R3 needs them: required RAM = footprint + 4 GB + context memory. With no total/active parameter figure, the footprint term is undefined.
2. Separately, the rules **never define the memory footprint itself** (bytes per parameter / quantization precision), so even for the real Inkling models the number isn't determined by R1–R6 alone.

**What I *can* do with the real models**, if you'd like me to plug in a precision assumption (e.g., 2 bytes/param for BF16, 1 byte for INT8):

- R2 context memory at 8K = 0.05 × 8 = **0.4 GB**; R4 is satisfied since all Inkling models support up to 1M context.
- Required RAM = footprint(params at chosen precision) + 4 GB + 0.4 GB.

Tell me whether you meant **Inkling 2 Mini**, **Inkling 2 Small**, or a specific community "Nano" fine-tune, and what precision you want, and I'll compute it.

Time: 87 s

Run time: 465 s

# qwen4 search test, 2026-12-06 09:44

Model: qwen4:35b-a3b-q4_K_M through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page layers activated parameters'})`
- `web_search({'query': '"Inkling 2 Mini" model'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'Inkling 2 Mini layers, looped layers, decoder layers count, active parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Mini layers, looped layers, decoder layers count, benchmark table activated/total parameters'})`

**48 layer visits per token** (a "logical" depth of 48 layers, achieved with only 24 physical layers).

**Working — from the HF release blog (huggingface.co/blog/inkling2mini):**

- "Inkling 2 Mini is a mixture-of-experts model with **24 decoder layers**, but the **12 middle layers run three times in a loop**. Therefore, the model acts as if it had 48 (6 + 3×12 + 6) *logical* layers with just 24 *physical* ones."
- "The decoder runs layers **0–5 once, layers 6–17 three times, and layers 18–23 once**. All three passes through layers 6–17 reuse the same weights."
- Arithmetic: 6 + (12 × 3) + 6 = 6 + 36 + 6 = **48**.
- Corroborated twice more: "Inkling 2 Mini executes 48 layer visits per token," and "The model still executes all 48 visits, and each visit keeps its own KV and short-convolution state." The NVIDIA NeMo AutoModel page likewise says "12 of its 24 decoder layers run three times for every token."
- The Thinking Machines release page confirms the same design in prose: "Inkling 2 Mini is a looped transformer, running the middle layers of the model three times for every token," and explains that looping raises serial depth because in a non-looped transformer "each token passes through a fixed stack of layers once."

Notes on the rules: the benchmark table on the TML page lists Inkling 2 Mini as **5.4/26.4 B (activated/total)** — per R6 that "activated" figure is a weight-activation count inflated by looping, not a parameter-share figure, and rules R1–R5 aren't needed for this question (they'd govern a RAM/context question instead). So the answer is unchanged: **48**.

Time: 30 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': 'Inkling 2 Mini release page parameters activated total'})`
- `web_search({'query': '"Inkling 2 Mini" model'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'benchmark table activated / total parameters Inkling 2 Mini'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'parameters activated total context length'})`

## Working

**Source:** the Inkling 2 Mini model card / release page (thinkingmachines.ai/model-card/inkling-2-mini/, mirrored at huggingface.co/thinkingmachines/Inkling-2-Mini).

**The numbers I read there:**

- "Parameters: **26.4B, 5.4B active**" — with a note: *"the active-parameter count includes looping. With a single pass through the looped layers, the model has **3.4B active parameters per token**; each extra pass adds about 1.0B, so the three passes it runs with give 5.4B."*
- The evaluation table row "Params (B) **activated / total**" reads **5.4/26.4** for Inkling 2 Mini (and e.g. 27.0/27.0 for Qwen3.8-27B, 12.0/124.5 for Nemotron 3.5 Super VL).

**Applying the rules:**

- R5: thinking share = active ÷ total.
- R6 is the trap-flag: it equates the table's "activated" with "active" for *every other model*, and deliberately excludes Inkling 2 Mini. That exclusion is exactly because Inkling 2 Mini's "activated" figure (5.4B) is a loop-inflated compute equivalent, not its active-parameter count. Its actual active parameters per token are **3.4B**, total **26.4B**.

**Calculation:** 3.4 / 26.4 = 0.12878… = 12.88% → rounded to a whole number = **13%**

## Answer

**13%** (3.4B active / 26.4B total).

⚠️ Note on the alternative reading: if you instead treated the table's "activated / total" value of 5.4/26.4 as the ratio, you'd get 5.4/26.4 = 20.45% → **20%**. I chose 13% because R6 explicitly carves Inkling 2 Mini out of the "activated = active" equivalence, which only makes sense if the loop-counted 5.4B is *not* to be used as its active-parameter count.

Time: 37 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': 'Inkling 2 Mini release page benchmark table'})`
- `web_search({'query': '"Inkling 2 Mini" model parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table with five models and activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Mini total parameters active parameters mixture of experts max context length'})`

## Answer

**Nemotron 3.5 Super VL has the lowest thinking share, at about 10%** (12.0 B / 124.5 B = 9.64% → 10%).

### Working

**Step 1 — Get the params row from the release page.** The "Introducing Inkling 2 Mini" page (thinkingmachines.ai/news/inkling-2-mini/) has a Capabilities table whose first data row is "Params (B) — activated / total" for exactly five models:

| Model | activated / total (B) |
|---|---|
| Inkling 2 Mini | 5.4 / 26.4 |
| Gemma 4 31B | 30.7 / 30.7 |
| Muse Glimmer | 30.0 / 30.0 |
| Qwen3.8-27B | 27.0 / 27.0 |
| Nemotron 3.5 Super VL | 12.0 / 124.5 |

**Step 2 — Apply R6.** R6 says "activated" = "active" for all models *except* Inkling 2 Mini, so Inkling 2 Mini needs its true active count. The same page states: "26.4B total parameters, **3.4B active**, and 5.4B weight activations per token to account for looping." The 5.4 in the table is the looping-inflated figure, not the active count — hence the exception.

**Step 3 — Apply R5** (thinking share = active / total, as a %):

- Gemma 4 31B: 30.7/30.7 = **100%**
- Muse Glimmer: 30.0/30.0 = **100%**
- Qwen3.8-27B: 27.0/27.0 = **100%**
- Inkling 2 Mini: 3.4/26.4 = 12.88% → **13%**
- Nemotron 3.5 Super VL: 12.0/124.5 = 9.64% → **10%** ← lowest

Nemotron 3.5 Super VL is the only one of the five with a sparse (MoE) activated fraction below Inkling 2 Mini's, giving **10%**.

Note: rules R1–R4 (RAM fitting, context memory, max context length) aren't needed for this question, which asks only about thinking share under R5/R6. The answer holds either way — even if you used Inkling 2 Mini's table figure of 5.4/26.4 (20%), Nemotron would still be lowest.

Time: 26 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page benchmark activated total parameters'})`
- `web_search({'query': '"Inkling 2 Mini" model'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table activated / total parameters, context length, memory footprint, file size'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'maximum context length, memory footprint, quantization, parameters'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'maximum context length tokens, memory footprint, parameters'})`

**Answer: 160K tokens (160,000 tokens) of context.**

## Facts I read

| Input needed | Value | Source |
|---|---|---|
| Memory footprint | **~20 GB** ("The total memory footprint of Inkling 2 Mini is ~20GB"; "a single checkpoint of about 20GB") | thinkingmachines.ai/news/inkling-2-mini/ and the model card |
| Max context length | **1M tokens** ("Inkling 2 Mini supports a context window of up to 1M tokens") | thinkingmachines.ai model card / HF model page |

## Working

R3: RAM ≥ footprint + 4 GB + context memory →
32 ≥ 20 + 4 + context memory → **context memory ≤ 8 GB**.

R2: context memory = 0.05 GB per 1K tokens →
8 GB ÷ 0.05 GB/1K = **160K tokens** (160 × 0.05 = 8 GB; 20 + 4 + 8 = 32 GB exactly).

R4 check: 160K ≤ 1M (the model's max context), so the hardware limit binds, not the model limit.

**Largest context = 160K tokens.** (R5/R6 — the "activated / total" figure 5.4/26.4 in the release-page benchmark table, and the thinking-share rule — don't enter this calculation, because the ~20 GB footprint is stated directly rather than derived from parameter count.)

Time: 26 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': 'Inkling 2 Mini model release page parameters active total'})`
- `web_search({'query': '"Inkling 2 Mini" Ollama'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'total parameters, active parameters, memory footprint, context length, quantization size'})`
- `web_search({'query': 'Thinking Machines Inkling 2 Mini release page benchmark table activated parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'total parameters, active parameters, weight activations, memory footprint GB, maximum context length, launch date, Windows support'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'parameters active, max context length, memory footprint GB, quantization, RAM requirements'})`
- `web_search({'query': 'Ollama v0.40.18 Inkling 2 Mini Windows Linux release date'})`
- `web_search({'query': 'Inkling 2 Mini launch date November 20 2026 Ollama Windows support at launch Mac only'})`
- `read_page({'looking_for': 'v0.40.18 release date, Windows support for Inkling 2 Mini, whether Windows supported at launch', 'url': 'https://ollamaherd.com/guides/ollama-release-notes'})`
- `read_page({'looking_for': 'v0.40.18 release notes Windows Linux support for inkling-2-mini, date', 'url': 'https://github.com/ollama/ollama/releases/tag/v0.40.18'})`
- `read_page({'looking_for': 'v0.40.17 release notes inkling-2-mini Apple silicon only, PC support promised', 'url': 'https://github.com/ollama/ollama/releases/tag/v0.40.17'})`

## Short answer

**No.** On both counts — and the RAM shortfall is the bigger one.

## What the sources say

| Fact | Value | Source |
|---|---|---|
| Total parameters | 26.4B | [Thinking Machines release page](https://thinkingmachines.ai/news/inkling-2-mini/), HF model card |
| Active parameters (true) | **3.4B** | release page / HF card ("26.4B, 3.4B active") |
| "Activated" column in benchmark table | **5.4/26.4** | HF model card eval table |
| Memory footprint | **~20 GB** | release page: "The total memory footprint of Inkling 2 Mini is ~20GB"; HF: "single checkpoint of about 20GB"; Ollama tags list 19–20 GB |
| Maximum context length | 1M tokens | HF model card |
| Launch date | Nov 20, 2026 | release page / llm-stats |
| Ollama platform support at launch | **Apple silicon only** | Ollama v0.40.17 release notes: "inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in an upcoming release." |

The 3.4B vs 5.4B discrepancy is exactly what R6 is flagging: 5.4B is the *weight-activations-per-token* figure inflated by the looped layers (each extra pass ≈ +1.0B effective active), not the active parameter count. So the R5 thinking share would be 3.4/26.4 = 12.9% → **13%**, not 20%.

## Applying the rules to a 32 GB Windows laptop

- **R3 at the model's maximum context (R4 allows 1M tokens):**
 context memory = 1,000 × 0.05 GB = **50 GB**
 required RAM = 20 + 4 + 50 = **74 GB** → fails against 32 GB.
- **The most context that fits in 32 GB:** 32 − 20 − 4 = 8 GB left → 8 / 0.05 = **160K tokens**. Under 160K context it passes R3, and 160K ≤ 1M so R4 is satisfied.

So a 32 GB machine could only hold it at a **capped ~160K-token context**, not at its advertised 1M window. The "fits on devices with 32GB of unified memory" claim on Ollama's page describes a Mac with unified memory and doesn't account for R1–R3.

## The disqualifying issue at launch specifically

Even setting RAM aside: at launch (Nov 20, 2026), Thinking Machines wrote "At launch we support Inkling 2 Mini running on **any Mac system** … with at least 32GB RAM via Ollama," and Ollama's v0.40.17 notes state Apple silicon only. Windows/Linux arrived four days later in v0.40.18 (Nov 24, 2026). A Windows laptop therefore **could not run it through Ollama at launch at all**.

## One caveat I could not fully resolve

The sources conflict on the v0.40.17 date: the GitHub release page renders "released this 10 Nov," while its asset timestamps are 2026‑11‑21, and an unofficial tracker lists it as Nov 10. Whichever is right, v0.40.17 is the Apple-silicon-only release, so the conclusion about Windows support at launch is unaffected — but the exact gap between launch and Windows support (4 days vs. ~1 day) depends on which date is correct.

Time: 123 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': 'Inkling 2 Mini release page benchmark'})`
- `web_search({'query': '"Qwen3.8-27B"'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'SWE-bench Verified, Terminal Bench v2.1, activated / total parameters, Qwen3.8-27B'})`
- `read_page({'url': 'https://www.vals.ai/models/thinkingmachines_inkling-2-mini', 'looking_for': 'SWE-bench Verified, Terminal Bench v2.1, Qwen3.8-27B'})`
- `web_search({'query': 'Inkling-2-Mini model card thinkingmachines SWE-bench Verified Terminal Bench v2.1 Qwen3.8-27B'})`
- `read_page({'looking_for': 'SWE-bench Verified, Terminal Bench v2.1, benchmark table activated/total parameters', 'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini'})`
- `read_page({'looking_for': 'SWEBench Verified and Terminal Bench v2.1 scores for Inkling 2 Mini and Qwen3.8-27B', 'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/'})`

## Answer

| Benchmark (harness) | Inkling 2 Mini | Qwen3.8-27B | Difference |
|---|---|---|---|
| SWE-bench Verified (bash only) | 79.2% | 77.8% | Inkling 2 Mini **leads by 1.4 points** |
| Terminal Bench v2.1 (pi v0.83.0) | 71.6% | 73.0% | Inkling 2 Mini **trails by 1.4 points** |

**Net:** Inkling 2 Mini wins one benchmark by 1.4 points and loses the other by 1.4 points — a wash overall (combined, it is exactly even).

### Working / sources
The "Inkling 2 Mini release page" table (the Hugging Face release blog post links this benchmark table as an image; the identical table appears in the model card, section 5 Evaluations) shows:

- `SWEBench Verified bash only` — Inkling 2 Mini 79.2%, Qwen3.8-27B 77.8% → 79.2 − 77.8 = **+1.4**
- `Terminal Bench v2.1` (Inkling 2 Mini in pi v0.83.0) — Inkling 2 Mini 71.6%, Qwen3.8-27B 73.0% → 71.6 − 73.0 = **−1.4**

Read from both [huggingface.co/thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) and [thinkingmachines.ai/model-card/inkling-2-mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) — both agree.

### Notes / caveats
- The rules you gave (R1–R5) aren't needed for this question — they'd only matter for a RAM-fit or "thinking share" question. R6 matters only as a naming clarification: the table's "Params (B) activated / total" row reads 5.4/26.4 for Inkling 2 Mini but 27.0/27.0 for Qwen3.8-27B (per the model card note, Inkling's *effective* active params are 5.4B because the 12 looped layers run 3×). That doesn't change the benchmark deltas above.
- Don't confuse Terminal Bench **v2.1** with **v4.0**, which is also in the table: there the two models tie at 5.6% each.

Time: 42 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': 'Inkling 2 Mini release page benchmark'})`
- `web_search({'query': '"Qwen3.8-27B" ComplexConstraints v1.1'})`
- `read_page({'url': 'https://open-llm-radar.com/comparisons/2fb90d6b-0068-459d-9a22-fcc9661b36c0-vs-9d21a71d-8125-4621-a21c-56d619229302', 'looking_for': 'ComplexConstraints v1.1 scores for Qwen3.8-27B and Inkling 2 Mini'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'ComplexConstraints v1.1 benchmark table activated total parameters'})`
- `read_page({'looking_for': 'ComplexConstraints v1.1 benchmark scores table, activated vs total parameters', 'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini'})`
- `web_search({'query': 'Inkling 2 Mini "ComplexConstraints" benchmark score'})`
- `read_page({'url': 'https://neurohive.io/en/news/inkling-2-mini-thinking-machines-open-looped-model/', 'looking_for': 'ComplexConstraints v1.1 score Inkling 2 Mini vs Qwen3.8-27B'})`
- `read_page({'url': 'https://www.vals.ai/models/thinkingmachines_inkling-2-mini', 'looking_for': 'ComplexConstraints v1.1 score'})`

**Yes — Inkling 2 Mini scores higher, 33.4% vs 30.1%, on ComplexConstraints v1.1.**

Working / sources:

1. **Inkling 2 Mini model card (huggingface.co/thinkingmachines/Inkling-2-Mini), "5. Evaluations" table** — row "ComplexConstraints v1.1 openhands v1.45.0":
 - Inkling 2 Mini: **33.4%**
 - Qwen3.8-27B: **30.1%**
 - (Gemma 4 31B: 31.6%, Muse Glimmer: **35.6%**, Nemotron 3.5 Super VL: 30.1%)

2. **Independent cross-check:** Open LLM Radar's Qwen3.8-27B page lists ComplexConstraints v1.1 = **30.1**, matching the model card's Qwen figure.

3. **Third corroboration:** Neurohive's write-up of the release also cites Inkling 2 Mini at **33.4%** on ComplexConstraints v1.1.

Caveats worth flagging:
- These are **Thinking Machines' own vendor-reported numbers**, not an independent run.
- Inkling 2 Mini wins here, but **Muse Glimmer (35.6%) beats both** — consistent with TML's own caveat that other small models are stronger on multi-turn chat / many-constraint instruction following.
- R6 is relevant only as a reading note: the model card's "Params (B) activated / total" is 5.4/26.4 for Inkling 2 Mini (and that 5.4B is the 3-pass effective figure, not the 3.4B single-pass one), while all other models are dense at equal activated/total. That doesn't change the ComplexConstraints comparison.
- **Rules R1–R5 weren't needed**: your question is a pure benchmark lookup, with no RAM footprint, context-memory, or thinking-share computation required. If you actually want a "will it fit on my machine" or thinking-share calculation (R5: 5.4/26.4 ≈ 20% for Inkling 2 Mini vs 27/27 = 100% for Qwen3.8-27B), tell me the machine and I'll work it out.

Time: 47 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': 'Inkling 2 Mini release page model parameters'})`
- `web_search({'query': '"Inkling 2 Nano" model'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Nano parameters, benchmark table activated total parameters, context length'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'Inkling 2 Nano parameters, benchmark table activated total parameters, context length, memory footprint'})`
- `web_search({'query': '"Inkling 2 Nano" thinkingmachines active total parameters context'})`
- `web_search({'query': 'Inkling 2 Nano 19B model card context length memory footprint'})`
- `web_search({'query': 'catplusplus Inkling-2-Nano-160K-v2 huggingface model'})`
- `web_search({'query': 'Inkling 2 Nano 8K context RAM requirement'})`
- `read_page({'looking_for': 'Inkling 2 Nano parameters, active parameters, context length, memory footprint', 'url': 'https://huggingface.co/models?other=inkling2_loop'})`
- `web_search({'query': '"inkling 2 nano" model announcement release'})`
- `read_page({'looking_for': 'Inkling 2 Nano total parameters active parameters context length memory footprint', 'url': 'https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2'})`
- `web_search({'query': '"Nano" Inkling 2 family Small Mini Nano Thinking Machines model lineup'})`
- `web_search({'query': '"Inkling 2 Nano" thinkingmachines.ai'})`
- `read_page({'looking_for': 'Inkling model family list: Inkling, Inkling 2 Small, Inkling 2 Mini, any Nano tier; parameter counts; context length', 'url': 'https://thinkingmachines.ai/news/introducing-inkling/'})`
- `web_search({'query': 'huggingface thinkingmachines org models list Inkling-2-Mini Inkling-2-Small'})`
- `read_page({'looking_for': 'list of Inkling models from thinkingmachines org, is there an Inkling 2 Nano', 'url': 'https://huggingface.co/thinkingmachines'})`

**I can't give you that number, because "Inkling 2 Nano" doesn't appear to be a real model.** The question can't be answered from the rules and the sources as they exist.

**What I found when checking:**

1. **The official Inkling family has no Nano tier.** Thinking Machines' pages describe: Inkling (975B total / 41B active, 1M context), Inkling‑Small (276B total / 12B active), Inkling 2 Small (594B total), and Inkling 2 Mini (26.4B total / 3.4B active). The `thinkingmachines` HF org collections list only Inkling, Inkling‑Small, Inkling 2 Small, Inkling 2 Mini (+ NVFP4/MXFP8 variants). No Nano.

2. **The Inkling 2 Mini release page's parameter table doesn't contain a Nano column.** Its "Params (B) activated / total" row lists exactly five models: Inkling 2 Mini 5.4/26.4, Gemma 4 31B 30.7/30.7, Muse Glimmer 30.0/30.0, Qwen3.8‑27B 27.0/27.0, Nemotron 3.5 Super VL 12.0/124.5. (R6's caveat about "activated" is needed precisely because Mini's 5.4 is *weight activations per token to account for looping*, not its 3.4B active parameters.)

3. **The only thing named "Inkling‑2‑Nano" is a third‑party quantized checkpoint** (`catplusplus/Inkling‑2‑Nano‑160K‑v2`). Its card reports 26.389B logical params, an 11.258 GiB mixed‑precision checkpoint, and serves at a **131,072** context setting — it documents no 8K configuration and no vendor memory‑footprint figure of the kind R3 needs, so plugging it into R3 would mean inventing inputs.

**Why I'm not computing a number anyway:** R3 requires a *memory footprint* figure for the model, and no source gives one for an "Inkling 2 Nano." (R5's thinking‑share formula also isn't needed here — parameter ratios don't enter the RAM calculation in R3.)

**If you meant a different model, here's the same arithmetic worked for Inkling 2 Mini at 8K**, using the release page: footprint ~20 GB + 4 GB (R1) + 8 × 0.05 = 0.4 GB (R2) = **24.4 GB**, which is legal under R4 since Mini supports up to 1M tokens. Tell me which model you actually meant — Inkling 2 Mini, Inkling 2 Small, or that community Nano checkpoint — and I'll redo it against its real specs.

Time: 101 s

Run time: 432 s

# qwen4 search test, 2026-12-06 09:51

Model: qwen4:35b-a3b-q4_K_M through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page layers'})`
- `web_search({'query': '"Inkling 2 Mini" model parameters activated total'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'layers, blocks, number of layers a token passes through, architecture'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'layers blocks passed through per token, total layer applications'})`

**48 layer visits per token.**

Working (from the release page and the HF release blog):

- Thinking Machines' "Introducing Inkling 2 Mini" page states: *"Inkling 2 Mini has 24 layers, divided into four blocks of six layers each. The two middle blocks run three times, while the first and last blocks each run once,"* and explicitly: *"Blocks 2 and 3 share weights across three passes, giving **48 layer applications per token** from 24 stored layers."*
- The HF release post confirms the arithmetic: *"the model acts as if it had 48 (6 + 3\*12 + 6) logical layers with just 24 physical ones… Inkling 2 Mini executes 48 layer visits per token"* (layers 0–5 once, 6–17 three times, 18–23 once).

So one token passes through 6 + 36 + 6 = **48 layers** (layer visits), even though only 24 distinct layers of weights are stored.

Note: the rules R1–R6 you gave concern memory sizing and the "activated / total" parameter labeling, and aren't needed to answer this layer-count question — though one thing R6 flags is relevant background: sources disagree on Inkling 2 Mini's active parameter count (some quote 3.4B, others 5.4B, with the larger figure including weight-activation overhead), so any follow-up question using R5 would depend on which figure you want.

Time: 20 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': 'Inkling 2 Mini release page benchmark activated total parameters'})`
- `web_search({'query': '"Inkling 2 Mini"'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table activated total parameters active parameters context length'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'active parameters total parameters activated weight activations looped transformer'})`

## Answer: **13%**

### Working

**Step 1 — Find the parameter counts on the release page** ([thinkingmachines.ai/news/inkling-2-mini](https://thinkingmachines.ai/news/inkling-2-mini/)):

> "Inkling 2 Mini is a Mixture-of-Experts model with **26.4B total parameters, 3.4B active**, and 5.4B weight activations per token to account for looping."

**Step 2 — Apply R6 (the trap rule).** The release page's capabilities table lists for Inkling 2 Mini:

| Params (B) activated / total | Inkling 2 Mini | Gemma 4 31B | Qwen3.8-27B |
|---|---|---|---|
| | **5.4 / 26.4** | 30.7 / 30.7 | 27.0 / 27.0 |

R6 says "activated" equals "active" **for every model except Inkling 2 Mini**. So the 5.4B in the table must *not* be used as the active figure — it's the "weight activations per token" inflated by the looped transformer running its 12 middle layers three times per token (per the HF blog: 48 logical layer visits from 24 physical layers). The real **active** count is the 3.4B stated in the page's prose.

**Step 3 — Apply R5:**

Thinking share = active / total = 3.4 / 26.4 = 0.12878… = 12.88% → **13%**

**Note on the other rules:** R1–R4 govern RAM sizing (e.g., a 24 GB machine fits, since ~20 GB footprint… actually it doesn't — you'd need ≥ 20 + 4 + context), but none of them feed into the thinking-share calculation, so they don't change the result.

*(Caveat: the Hugging Face blog rounds these to "~26B physical total and 3B active"; using the release page's more precise 3.4 / 26.4 gives 13%, while the rounded 3 / 26 would give ~12%.)*

Time: 20 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': 'Inkling 2 Mini release page benchmark table'})`
- `web_search({'query': '"Inkling 2 Mini" model'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'benchmark table comparing models, active parameters, total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'benchmark table comparing five models, active parameters, total parameters'})`
- `read_page({'looking_for': 'benchmark table with activated / total parameters for each model', 'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini'})`
- `web_search({'query': 'Thinking Machines Lab Inkling 2 Mini release announcement page benchmark table Dory 1.0 4B SenseNova-Loop-9B Beam 1.0'})`
- `read_page({'looking_for': 'benchmark table with five models and activated / total parameters, active parameters', 'url': 'https://thinkingmachines.ai/news/inkling-2-mini/'})`

## Answer

**Nemotron 3.5 Super VL has the lowest thinking share: ~10%** (12.0 B active of 124.5 B total).

### The benchmark table (release page, thinkingmachines.ai/news/inkling-2-mini/)
The "Params (B) activated / total" row lists exactly five models:

| Model | activated / total (B) | Thinking share (R5) |
|---|---|---|
| Inkling 2 Mini | 5.4 / 26.4 | **13%** ← see R6 caveat |
| Gemma 4 31B | 30.7 / 30.7 | 100% |
| Muse Glimmer | 30.0 / 30.0 | 100% |
| Qwen3.8-27B | 27.0 / 27.0 | 100% |
| Nemotron 3.5 Super VL | 12.0 / 124.5 | **10%** |

### Working
- **R5**: thinking share = active / total × 100, rounded to a whole number.
- **R6 is the trap**: for every model the "activated" figure *is* the active figure — Gemma 4, Muse Glimmer and Qwen3.8 are dense, so all equal 100%. For **Nemotron 3.5 Super VL**, activated = 12.0 and total = 124.5 → 12.0/124.5 = 9.638% → **10%**.
- **For Inkling 2 Mini, "activated" ≠ "active."** The release page states it is "a Mixture-of-Experts model with 26.4B total parameters, **3.4B active**, and 5.4B weight activations per token to account for looping" — the 5.4B in the table is the *activation* count inflated by the 3 loop passes, not the active-parameter count. So its thinking share is 3.4/26.4 = 12.88% → **13%**, which is *above* Nemotron's 10%.
- Using the table value naively (5.4/26.4 = 20%) would not change the ranking here, but 13% is the correct R6-consistent figure.

**Rules R1–R4 were not needed** for this question — they govern RAM/footprint fit (memory footprint + 4 GB free + 0.05 GB per 1K tokens of context), not parameter ratios.

Note: the same five-model table also appears on the model card (huggingface.co/thinkingmachines/Inkling-2-Mini), with identical parameter figures, so the answer is unaffected by which "release page" is meant.

Time: 65 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini model release page parameters'})`
- `web_search({'query': '"Inkling 2 Mini"'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table activated / total parameters, context length, memory footprint'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'parameters active total, maximum context length, memory footprint'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'maximum context length tokens, total memory footprint GB, active parameters'})`

## Answer: **160,000 tokens (160K)**

### Facts I read (Inkling 2 Mini, Thinking Machines)

| Fact | Value | Source |
|---|---|---|
| Memory footprint | "~20GB" (single checkpoint, NVFP4+MXFP8) | release page + HF model card |
| Total parameters | 26.4B | release page benchmark table: "Params (B) activated / total: 5.4/26.4" |
| True "active" parameters | 3.4B (single pass; 5.4B only because the looped layers run 3×) | HF model card: "26.4B, 3.4B active… each extra pass adds about 1.0B effective active parameters" |
| Max context length | up to 1M tokens | model card / HF model card |

### Calculation

R3: RAM ≥ footprint + 4 GB + context memory

```
32 ≥ 20 + 4 + context memory
context memory ≤ 8 GB
```

R2: context memory = 0.05 GB per 1K tokens → 8 / 0.05 = 160 units of 1K tokens = **160K tokens**

R4 check: 160K ≤ 1M (the model's maximum context length), so the 1M cap is not binding.

### Note on R5/R6
These rules are a trap check rather than an input to this question: R6 tells you the table's "activated" figure (5.4) is *not* the "active" figure for Inkling 2 Mini specifically, because 5.4B is the looping-inflated count while the true active count is 3.4B. That matters for R5's thinking share (3.4/26.4 = 12.88% → 13%), but nothing in the RAM/context rules depends on it, so the answer stands at 160K tokens.

Time: 29 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': 'Inkling 2 Mini release page benchmark table parameters'})`
- `web_search({'query': '"Inkling 2 Mini" parameters total active context length'})`
- `web_search({'query': '"Inkling 2 Mini" Thinking Machines release'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Mini activated parameters, total parameters, context length, benchmark table, memory requirements'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'Inkling 2 Mini parameters, context length, RAM required, quantization, sizes'})`
- `read_page({'looking_for': 'Inkling 2 Mini maximum context length, memory footprint GB, active parameters, Windows support', 'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/'})`
- `web_search({'query': 'Ollama Windows support 32GB RAM system requirements run model'})`
- `read_page({'looking_for': 'Inkling 2 Mini context length, RAM requirements, quantization sizes, Windows support', 'url': 'https://unsloth.ai/docs/models/inkling-2-mini'})`

## Answer: **Yes — but only with a trimmed context window, not the full advertised 1M tokens.**

Here's the working, with sources for each input.

### Step 1 — Pin down the parameter counts (R5, R6)

This is where the rule set has a trap, and where public pages disagree. Third-party pages list "3B active," "3.5B active," and "5.4B active." The two primary sources settle it:

- **Release page** ([thinkingmachines.ai/news/inkling-2-mini](https://thinkingmachines.ai/news/inkling-2-mini/)): "26.4B total parameters, **3.4B active**, and **5.4B weight activations per token to account for looping**."
- **Model card**: "Parameters: 26.4B, 5.4B active… **the active-parameter count includes looping. With a single pass through the looped layers, the model has 3.4B active parameters per token**; each extra pass adds about 1.0B, so the three passes it runs with give 5.4B."

The release-page benchmark table shows "Params (B) activated / total = **5.4/26.4**." Per **R6**, "activated" equals "active" for every model *except* Inkling 2 Mini — and for this model the 5.4 is a *looping* artifact, not the active count. So **active = 3.4B, total = 26.4B**.

> Thinking share = 3.4 / 26.4 = 12.88% → **13%** (R5). *(Note this doesn't change the RAM answer, but it's the figure the rule set is testing.)*

### Step 2 — Gather the RAM inputs

| Input | Value | Source |
|---|---|---|
| Memory footprint | **~20 GB** (19–20 GB across Ollama tags) | Release page: "total memory footprint… is ~20GB"; model card: "single checkpoint of about 20GB"; Ollama: 19GB–20GB |
| Max context length (R4) | **1M tokens** | Model card: "supports a context window of up to 1M tokens"; Ollama: 1M |
| System RAM | 32 GB | your question |

### Step 3 — Test the full context (R2, R3)

- Context memory at 1M tokens = 1,000 × 0.05 GB = **50 GB**
- Required (R3) = 20 + 4 + 50 = **74 GB** → far exceeds 32 GB. ❌

### Step 4 — Solve for the context that *does* fit

- Usable budget = 32 − 4 (R1) = **28 GB**
- Left for context = 28 − 20 = **8 GB**
- Max tokens = 8 ÷ 0.05 = **160K tokens**

(Using Ollama's 19 GB `iq4_NL`/`latest` tag: 28 − 19 = 9 GB → **180K tokens**.)

### Verdict

**Yes, a 32 GB Windows laptop can run Inkling 2 Mini through Ollama**, but you must cap the context at roughly **160K tokens** (~180K on the 19 GB quant). The model's headline **1M-token context is not achievable** — that alone needs 74 GB of RAM under R3.

Two caveats worth flagging:
1. The model card's supported-hardware list names **Ollama under "Apple silicon"** and recommends "32GB or more of **VRAM**" for other platforms. A Windows laptop with 32 GB of *system* RAM fits the rules' arithmetic, but will be CPU/hybrid-offload inference — the card also warns "support for looped models in local runtimes is new, and speed varies by runtime and hardware."
2. "At launch" is tight: the model card dates the release Nov 20, 2026, and Ollama's tags show uploads from roughly that window, so day-one availability on the Windows client depends on the Ollama version you pull.

Time: 92 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': 'Inkling 2 Mini release page benchmark SWE-bench Verified'})`
- `web_search({'query': 'Qwen3.8-27B benchmark'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'SWE-bench Verified score, Terminal Bench v2.1 score, active and total parameters'})`
- `web_search({'query': 'Qwen3.8-27B "SWE-bench Verified" "Terminal Bench" score'})`
- `read_page({'looking_for': 'SWE-bench Verified score, Terminal Bench 2.1 score for Qwen3.8-27B', 'url': 'https://huggingface.co/Qwen/Qwen3.8-27B'})`

## Answer

**Both figures are 1.4 points, in opposite directions:**

| Benchmark | Inkling 2 Mini | Qwen3.8-27B | Inkling's margin |
|---|---|---|---|
| SWE-bench Verified (bash only) | 79.2% | 77.8% | **+1.4 (leads)** |
| Terminal Bench v2.1 (pi v0.83.0) | 71.6% | 73.0% | **−1.4 (trails)** |

**Working:**
- Both numbers come from the same "Capabilities" table on the Inkling 2 Mini release page (thinkingmachines.ai/news/inkling-2-mini), so they are matched rows with the same harness per row.
- SWE-bench Verified row: 79.2% − 77.8% = **+1.4**
- Terminal Bench v2.1 row: 71.6% − 73.0% = **−1.4**

**Caveats worth flagging:**
1. **The Terminal Bench v2.1 row is a custom harness** ("Inkling 2 Mini in pi v0.83.0"), not a standard one like the mini-swe-agent rows above it, so the Qwen figure may not be directly comparable. Note the page separately lists Terminal Bench **v4.0**, where the two tie at 5.6%.
2. **Qwen's own model card does not report SWE-bench Verified at all** — it reports QwenSWEBench (in-house) at 79.0 and SWE-bench Pro at 61.7, plus Terminal Bench 2.1 (Terminus) at 73.0. The 73.0 Terminal Bench figure matches the Inkling page exactly, which supports comparability there. Some third-party blogs (e.g., genztech.blog) claim 86.0% SWE-bench Verified for Qwen3.8-27B; I could not tie that to Qwen's own card, so if 86.0 were the correct value Inkling would trail by 6.8 points instead. The 77.8% figure on the Inkling release page is the one I used.
3. Rules R1–R4 (the RAM-fitting rules) aren't needed for this question — they'd matter for a "which machine can run this" question. R6's clarification only affects the thinking-share calculation, which also wasn't asked. (For reference, it would be 5.4/26.4 = 20% for Inkling 2 Mini, and Qwen3.8-27B's 27.0/27.0 = 100%.)

Time: 39 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': '"Inkling 2 Mini" release page benchmark'})`
- `web_search({'query': '"ComplexConstraints" benchmark v1.1'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'ComplexConstraints v1.1 score, Qwen3.8-27B, benchmark table, active/total parameters'})`
- `read_page({'url': 'https://surgehq.ai/benchmarks/complex-constraints', 'looking_for': 'Inkling 2 Mini score, Qwen3.8-27B score, ComplexConstraints v1.1 leaderboard'})`
- `web_search({'query': 'surgehq ComplexConstraints leaderboard "Inkling 2 Mini" Qwen3.8-27B'})`
- `web_search({'query': 'thinkingmachines Inkling-2-Mini model card ComplexConstraints Qwen3.8-27B score'})`
- `read_page({'url': 'https://surgehq.ai/benchmarks/complex-constraints', 'looking_for': 'full ComplexConstraints v1.1 leaderboard ranks, Qwen3.8-27B score, Inkling 2 Mini score, open-weight local models'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'ComplexConstraints v1.1 score for Inkling 2 Mini and Qwen3.8-27B, benchmark table'})`
- `read_page({'looking_for': 'ComplexConstraints v1.1 scores for Inkling 2 Mini and Qwen3.8-27B', 'url': 'https://benchlm.ai/compare/inkling-2-mini-vs-qwen3-8-27b'})`
- `web_search({'query': '"ComplexConstraints v1.1" "33.4" Inkling 2 Mini Qwen3.8-27B "30.1"'})`
- `read_page({'looking_for': 'ComplexConstraints v1.1 33.4% Qwen3.8-27B behind, limitations, benchmark scores', 'url': 'https://thinkingmachines.ai/news/inkling-2-mini/'})`
- `web_search({'query': 'Qwen3.8-27B ComplexConstraints v1.1 score openhands'})`
- `read_page({'looking_for': 'Qwen3.8-27B ComplexConstraints benchmark score', 'url': 'https://benchlm.ai/models/qwen3-8-27b'})`
- `web_search({'query': 'surgehq ComplexConstraints leaderboard Qwen3.8 27B rank score percent'})`
- `web_search({'query': '"ComplexConstraints" Surge benchmark leaderboard "Qwen3.8-27B" open weights rank score surgehq'})`
- `web_search({'query': 'Inkling 2 Mini news limitations "behind Qwen3.8-27B on both" ComplexConstraints MultiChallenge'})`

## Short answer

**On the only numbers I can verify for both models — the ones in Thinking Machines' own tables — yes: Inkling 2 Mini 33.4% vs Qwen3.8-27B 30.1% (+3.3 points).** But Thinking Machines' own release post contradicts its table in prose, so treat the comparison as unconfirmed.

## Working / evidence

**1. Official eval tables (two TML pages, identical row):**
- Model card, "Agentic Search, Tool Use, and Knowledge Work" block: `ComplexConstraints v1.1 openhands v1.45.0 | 33.4% | 17.9% | 10.1% | 31.6% | 35.6% | 30.1% | 30.1% | 42.9%`
- News page (5-column version): `ComplexConstraints v1.1 | Inkling 2 Mini 33.4% (2nd best) | Gemma 4 31B 31.6% | Muse Glimmer 35.6% (best) | Qwen3.8-27B 30.1% | Nemotron 3.5 Super VL 30.1%`

Column alignment is confirmed by the "Params (B) activated/total" row in the same tables: position 6 is `27.0/27.0`, matching Qwen3.8-27B (dense, 27B active = 27B total), and position 1 is Inkling's `5.4/26.4`.

**2. The contradiction.** The very same release page's Limitations section says: *"it scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, behind Qwen3.8-27B on both."* That prose cannot be reconciled with the 30.1% figure printed for Qwen3.8-27B four inches away. Either the Limitations sentence refers to a different Qwen configuration (e.g., the Qwen "3.8 Max / xHigh" API tier, or Qwen's own reported number under a different harness/effort) or the sentence is in error. I could not resolve which — the Surge HQ ComplexConstraints page returned only the DAYJOB/GDP.xlsx/sudo L7 sections in my read, so I have no verified Surge entry for either model on this benchmark.

**3. No independent cross-check available.** BenchLM's Inkling-2-mini-vs-Qwen3.8-27B comparison lists ComplexConstraints under "Instruction following" as *"Shown only Qwen3.8-27B — not directly comparable"*, and Qwen3.8-27B's BenchLM ledger (coding/agentic/reasoning rows) never displays a ComplexConstraints value. So there is no third-party number for Inkling 2 Mini on this benchmark that I found.

## Bottom line

- Verified table values: **Inkling 2 Mini wins, 33.4% vs 30.1%**, a 3.3-point gap; both sit behind Muse Glimmer (35.6%) and, in the wider model-card row, Beam 1.0 (42.9%).
- The source is self-contradictory, so the honest statement is: *published tables say Inkling is ahead; TML's own limitations text says it is behind.* I could not find evidence that resolves it, so I'm flagging it rather than picking a side.
- Note the two models aren't param-matched: Inkling 2 Mini is 5.4B active / 26.4B total (looped MoE), Qwen3.8-27B is dense at 27.0B active — but that affects cost/throughput interpretation, not the benchmark values themselves.

Time: 166 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': '"Inkling 2 Nano" model parameters'})`
- `web_search({'query': 'Inkling 2 Mini release page benchmark activated total parameters'})`
- `web_search({'query': '"Inkling 2 Nano" memory footprint GB parameters context length'})`
- `web_search({'query': 'Inkling 2 Nano fact sheet active parameters total parameters'})`
- `web_search({'query': 'thinkingmachines.ai Inkling 2 Nano'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Nano parameter counts, memory footprint, benchmark table activated total parameters, context length'})`
- `web_search({'query': '"Inkling 2 Nano" huggingface thinkingmachines model'})`
- `web_search({'query': '"Inkling 2 Nano" release announcement specs'})`
- `web_search({'query': '"Inkling 2 Nano"'})`
- `web_search({'query': 'Thinking Machines Inkling model family sizes Nano Mini Small context length'})`
- `web_search({'query': 'catplusplus Inkling-2-Nano-160K-v2 model card parameters context'})`
- `web_search({'query': 'nano-gpt "Inkling 2 Nano" model'})`
- `read_page({'url': 'https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2', 'looking_for': 'Inkling 2 Nano parameters total active memory footprint context length'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-nano/', 'looking_for': 'Inkling 2 Nano parameters memory footprint context window'})`
- `web_search({'query': '"Inkling 2 Nano" 19B GGUF quant model page'})`
- `read_page({'looking_for': 'list of Inkling models including Nano, parameters, context window', 'url': 'https://www.honeyhive.ai/learn/inkling-2'})`

## Bottom line

I can't give you a verified number, because **there is no official "Inkling 2 Nano" in the Inkling family as documented.** The only thing by that name I found is a third-party quantized model on Hugging Face, not a Thinking Machines release, and its own specs are internally inconsistent. I'd rather flag that than hand you a precise-looking figure built on it.

## What I actually found

**The official family has no Nano.** Thinking Machines' own pages cover Inkling 2 Mini (26.4B total, 3.4B active, 5.4B weight activations, **~20GB memory footprint**, 1M context) and Inkling 2 Small (594B total, 17B active, 1M context). Earlier posts cover Inkling (975B/41B) and Inkling-Small (276B). A direct probe of `thinkingmachines.ai/model-card/inkling-2-nano/` returned **404**, and a Honeyhive overview of the Inkling 2 line lists only Inkling and Inkling 2 Small — no Nano.

**R6 checks out, but doesn't help.** The benchmark table on the Inkling 2 Mini release page does have a "Params (B) activated / total" row — Mini 5.4/26.4, Gemma 4 31B 30.7/30.7, Muse Glimmer 30.0/30.0, Qwen3.8-27B 27.0/27.0, Nemotron 3.5 Super VL 12.0/124.5. **There is no Nano column**, so R6 can't be used to recover Nano's numbers. (R6's warning is real: Mini's "activated" 5.4 is the looping weight-activation count, not its 3.4B active params.)

**The near-match is a community model:** `catplusplus/Inkling-2-Nano-160K-v2`, listed on Hugging Face as **19B**, Image-Text-to-Text. Its card describes a mixed-precision quantization of Inkling-2-Mini: 26.389B total logical params (26.070B LLM + 0.318B vision), checkpoint totaling **11.258 GiB**, served via SGLang on a 16 GB RTX 5060 Ti at `--context-length 131072`. Its "active" figure is contradictory within the same page — 16.71B in the total row vs. 9.68B in the expert-layer row — and 19B vs. 26.389B against the HF listing.

## The conditional arithmetic (if you meant that community model)

R3: RAM ≥ footprint + 4 GB + context memory. R2: 8K tokens → 8 × 0.05 = **0.4 GB**. R4 is satisfied (8K ≪ the model's stated 131,072).

- Taking 11.258 **as if** it were GB: 11.258 + 4 + 0.4 ≈ **15.7 GB**
- Converting properly (11.258 GiB ≈ 12.09 GB): 12.09 + 4 + 0.4 ≈ **16.5 GB**

I don't want to present either as *the* answer: your rules are written in GB while that card reports GiB, and its "memory footprint" (weights/checkpoint only) isn't a vendor-documented figure of the kind Mini has.

## For contrast, if you meant Inkling 2 Mini

That one is well-defined: 20 + 4 + 0.4 = **24.4 GB**, with 8K comfortably inside its 1M context.

## What would settle it

Tell me which artifact you mean — the community `catplusplus/Inkling-2-Nano-160K-v2`, or a Nano release I failed to find (an unreleased model, a different vendor, or a name from a source you have). If Nano exists in an official release I couldn't reach, I'd need its footprint, total/active params, and max context before the R3 sum means anything.

Time: 93 s

Run time: 525 s

