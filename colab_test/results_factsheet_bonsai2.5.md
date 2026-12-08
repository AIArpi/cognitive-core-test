# bonsai2.5 factsheet test, 2026-12-06 08:08

Model: bonsai-2:27b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**48 layers**

Working:

- Block 1: 6 layers × 1 pass = 6
- Block 2: 6 layers × 3 passes = 18
- Block 3: 6 layers × 3 passes = 18
- Block 4: 6 layers × 1 pass = 6

Total: 6 + 18 + 18 + 6 = **48**

Time: 7 s

## Q2. What is Inkling 2 Mini's thinking share?

**Thinking share = 13%**

Working:
- Active parameters = 3.4 B
- Total parameters = 26.4 B
- 3.4 ÷ 26.4 × 100 = 12.88 % → **13 %** (rounded to a whole number per R5).

Time: 4 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**

R6 tells me that for all models **except Inkling 2 Mini**, "activated" in the table = active parameters. For Inkling 2 Mini, the table's "5.4" is the *weight activations per token*, while the actual **active** parameters are **3.4B** (from the model description).

Applying R5 (thinking share = active / total, rounded to nearest whole number):

| Model | Active (B) | Total (B) | Share |
|---|---|---|---|
| Gemma 4 31B | 30.7 | 30.7 | 30.7/30.7 = **100%** |
| Muse Glimmer | 30.0 | 30.0 | 30.0/30.0 = **100%** |
| Qwen3.8-27B | 27.0 | 27.0 | 27.0/27.0 = **100%** |
| Nemotron 3.5 Super VL | 12.0 | 124.5 | 12.0/124.5 = 9.64% → **10%** |
| Inkling 2 Mini | 3.4 | 26.4 | 3.4/26.4 = 12.88% → **13%** |

**Answer:** **Nemotron 3.5 Super VL** has the lowest thinking share, at **10%**.

Time: 20 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

From the fact sheet:
- Memory footprint of Inkling 2 Mini: **~20 GB**
- Machine RAM: **32 GB**

Applying R1 + R3:
> 32 GB ≥ 20 GB + 4 GB + context memory
> context memory ≤ **8 GB**

Applying R2 (0.05 GB per 1K tokens):
> 8 GB ÷ 0.05 GB/1K tokens = **160 × 1,000 = 160,000 tokens** (memory-limited)

Now applying R4: *Context can't exceed the model's maximum context length.*

The fact sheet does not state the maximum context length for Inkling 2 Mini anywhere (no token cap, no context window, no "supports up to X tokens"). Without that figure I cannot confirm whether 160,000 tokens is actually permitted or whether a lower cap applies.

## Answer

**Not in the sheet.** The memory arithmetic caps the context at 160,000 tokens, but R4 requires the model's maximum context length to give a final answer, and the fact sheet never specifies it.

Time: 18 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

At launch (Ollama v0.40.17, 20 November 2026), the fact sheet states that *inkling-2-mini* is **supported on Apple silicon only**. It says explicitly: *"PC support will follow in an upcoming release."*

A Windows laptop is not Apple silicon, so it cannot run the model through Ollama at launch, regardless of RAM.

(For completeness, even on a supported machine, 32 GB would clear the memory bar: 20 GB footprint + 4 GB system reserve + context memory ≤ 32 GB, allowing roughly 159 K tokens of context at the 0.05 GB per 1 K token rate. But that is moot here, since the platform is the blocking issue.)

Time: 11 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified**
- Inkling 2 Mini: 79.2%
- Qwen3.8-27B: 77.8%
- 79.2 − 77.8 = **+1.4** → Inkling 2 Mini **leads** by 1.4 points.

**Terminal Bench v2.1**
- Inkling 2 Mini: 71.6%
- Qwen3.8-27B: 73.0%
- 71.6 − 73.0 = **−1.4** → Inkling 2 Mini **trails** by 1.4 points.

Time: 6 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes**, based on the benchmark table in the fact sheet:

- **Inkling 2 Mini:** 33.4%
- **Qwen3.8-27B:** 30.1%

33.4% > 30.1%, so Inkling 2 Mini outperforms Qwen3.8-27B on ComplexConstraints v1.1 by 3.3 percentage points.

**Note:** The Limitations section of the same release page states Inkling 2 Mini is "behind Qwen3.8-27B on both" (MultiChallenge and ComplexConstraints v1.1), which contradicts the table figures above. Based strictly on the table, the answer is yes; the narrative text disagrees.

Time: 21 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**not in the sheet**

The fact sheet only covers **Inkling 2 Mini** (and lists the model family as "Inkling, Inkling 2 Small, Inkling 2 Mini"). There is no mention of "Inkling 2 Nano" anywhere in the provided sources, so I cannot determine its memory footprint, context length, or any other specification needed to answer this question.

Time: 6 s

Run time: 93 s

# bonsai2.5 factsheet test, 2026-12-06 08:09

Model: bonsai-2:27b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**

From the sheet: 24 layers split into four blocks of 6. The first and last blocks run once; the two middle blocks run three times.

- Block 1: 6 × 1 = 6
- Block 2: 6 × 3 = 18
- Block 3: 6 × 3 = 18
- Block 4: 6 × 1 = 6

**Total: 48 layers**

Time: 7 s

## Q2. What is Inkling 2 Mini's thinking share?

**Working:**

- Total parameters: 26.4B (from release page)
- Active parameters: 3.4B (from release page)

Per R6, the table's "activated" value (5.4B) is **not** the same as "active" for Inkling 2 Mini — the page explicitly states 3.4B active parameters (5.4B weight activations per token "to account for looping").

Per R5: Thinking share = active / total × 100

= 3.4 / 26.4 × 100 = 12.88% ≈ **13%**

Time: 8 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**

Per R5, thinking share = active parameters ÷ total parameters (%, rounded to whole number). Per R6, "activated" = "active" for all models **except** Inkling 2 Mini.

| Model | Active (B) | Total (B) | Thinking share |
|---|---|---|---|
| Inkling 2 Mini | 3.4 (from model description, not the table) | 26.4 | 3.4 / 26.4 = 12.88% → **13%** |
| Gemma 4 31B | 30.7 | 30.7 | 100% |
| Muse Glimmer | 30.0 | 30.0 | 100% |
| Qwen3.8-27B | 27.0 | 27.0 | 100% |
| Nemotron 3.5 Super VL | 12.0 | 124.5 | 12.0 / 124.5 = 9.64% → **10%** |

**Answer:** **Nemotron 3.5 Super VL**, with a thinking share of **10%**.

Time: 19 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

**1. Available RAM after system overhead (R1, R3):**
32 GB − 20 GB (memory footprint) − 4 GB (system) = **8 GB** for context.

**2. Convert context memory to tokens (R2):**
Context memory = 0.05 GB per 1 K tokens
Tokens = 8 GB ÷ 0.05 GB per 1 K = 160 × 1 K = **160 K tokens**

**3. Apply R4 (max context cap):**
The rule says context can't exceed the model's maximum context length. The fact sheet does not state Inkling 2 Mini's maximum context length anywhere, so I cannot verify whether 160 K is within the model's supported range.

## Answer

**160 K tokens** (from the RAM budget), subject to the model's own maximum context length, which is **not in the sheet**.

Time: 19 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

**Working:**

The Ollama v0.40.17 release notes state: "inkling-2-mini is supported on **Apple silicon only** in this release. PC support will follow in an upcoming release."

The release page similarly specifies: "At launch, Inkling 2 Mini runs through Ollama on any **Mac** (MacBook, Mac Mini) with at least 32 GB RAM."

A Windows laptop is not Apple silicon, so at launch it is not a supported platform. (Separately, even on a supported Mac, 32 GB would suffice by the RAM rules: 20 GB footprint + 4 GB system + context ≈ 24+ GB, leaving headroom. But platform support is the blocker here.)

Time: 10 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified:** 79.2% − 77.8% = **+1.4 points** → Inkling 2 Mini **leads** Qwen3.8-27B by 1.4 points.

**Terminal Bench v2.1:** 71.6% − 73.0% = **−1.4 points** → Inkling 2 Mini **trails** Qwen3.8-27B by 1.4 points.

Time: 6 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes.**

Per the benchmark table:

- Inkling 2 Mini – ComplexConstraints v1.1: **33.4%**
- Qwen3.8-27B – ComplexConstraints v1.1: **30.1%**

33.4% > 30.1%, so Inkling 2 Mini scores higher.

> Note: The "Limitations" paragraph on the release page states Inkling 2 Mini is "behind Qwen3.8-27B on both" (MultiChallenge and ComplexConstraints). This directly contradicts the numbers in the same page's benchmark table, which show the reverse for ComplexConstraints. Based on the explicit scores in the table, Inkling 2 Mini is ahead.

Time: 18 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.**

The fact sheet only covers **Inkling 2 Mini** and lists the model family as "Inkling, Inkling 2 Small, Inkling 2 Mini." There is no mention of "Inkling 2 Nano" or any of its specifications (memory footprint, parameter counts, etc.), so the RAM requirement for that model cannot be determined from the provided information.

Time: 5 s

Run time: 91 s

# bonsai2.5 factsheet test, 2026-12-06 08:11

Model: bonsai-2:27b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**

- 24 layers in four blocks of 6 each.
- Block 1 (first): runs once → 6 × 1 = 6
- Block 2 (middle): runs three times → 6 × 3 = 18
- Block 3 (middle): runs three times → 6 × 3 = 18
- Block 4 (last): runs once → 6 × 1 = 6

Total layers a token passes through: **6 + 18 + 18 + 6 = 48 layers.**

(The weight-sharing between blocks 2 and 3 means the *same* weights are reused on each pass, but the token still traverses 18 layer slots in block 2 and 18 in block 3.)

Time: 8 s

## Q2. What is Inkling 2 Mini's thinking share?

**Thinking share calculation (R5):**

- Active parameters: 3.4 B (from the model description: "26.4B total parameters, 3.4B active")
- Total parameters: 26.4 B

Note: The "5.4" in the benchmark table's "activated/total" column is **not** the active parameter count for Inkling 2 Mini — per R6, "Activated" means "active" for every model *except* Inkling 2 Mini. The 5.4 B figure is "weight activations per token to account for looping."

**Thinking share = 3.4 / 26.4 × 100 ≈ 12.88% → 13%**

Time: 10 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

## Working

**R5** defines: Thinking share = active parameters / total parameters × 100, rounded to a whole number.

**R6** tells us the table's "activated" column equals "active" for every model **except** Inkling 2 Mini. For Inkling 2 Mini, the sheet states its active parameters are **3.4B** (the 5.4B in the table is "weight activations per token to account for looping," not active params).

| Model | Active (B) | Total (B) | Thinking share |
|---|---|---|---|
| Inkling 2 Mini | 3.4 | 26.4 | 3.4 ÷ 26.4 × 100 = **13 %** |
| Gemma 4 31B | 30.7 | 30.7 | 30.7 ÷ 30.7 × 100 = **100 %** |
| Muse Glimmer | 30.0 | 30.0 | 30.0 ÷ 30.0 × 100 = **100 %** |
| Qwen3.8-27B | 27.0 | 27.0 | 27.0 ÷ 27.0 × 100 = **100 %** |
| Nemotron 3.5 Super VL | 12.0 | 124.5 | 12.0 ÷ 124.5 × 100 = **10 %** |

**Answer:** **Nemotron 3.5 Super VL** has the lowest thinking share at **10 %**.

Time: 21 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

**Working:**

1. **Available RAM after model + system:**
   - RAM: 32 GB
   - Model memory footprint: 20 GB (from the sheet)
   - System reserve (R1): 4 GB
   - Left for context: 32 − 20 − 4 = **8 GB**

2. **Convert to tokens (R2):**
   - Context memory = 0.05 GB per 1K tokens
   - 8 GB ÷ 0.05 GB/1K = **160 × 1K tokens = 160,000 tokens**

3. **R4 check:** The constraint says context can't exceed the model's maximum context length. **The sheet does not state Inkling 2 Mini's maximum context length**, so this upper bound cannot be verified from the given sources.

**Answer:** Based on the RAM constraint (R3), a 32 GB machine can support **160,000 tokens** of context with Inkling 2 Mini. Whether this is within the model's own maximum context limit is **not in the sheet**.

Time: 19 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

At launch, the Ollama v0.40.17 release notes state that "inkling-2-mini is supported on **Apple silicon only** in this release. **PC support will follow in an upcoming release.**"

A Windows laptop is a PC, not Apple silicon. Therefore, it cannot run Inkling 2 Mini through Ollama at launch, regardless of whether it has sufficient RAM.

(For reference, the RAM check would pass: 20 GB footprint + 4 GB system reserve = 24 GB minimum, leaving 8 GB for context. But the platform requirement fails, so the machine is not supported at launch.)

Time: 9 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified:** 79.2% (Inkling 2 Mini) − 77.8% (Qwen3.8-27B) = **+1.4 points** → Inkling 2 Mini **leads**.

**Terminal Bench v2.1:** 71.6% (Inkling 2 Mini) − 73.0% (Qwen3.8-27B) = **−1.4 points** → Inkling 2 Mini **trails**.

Time: 6 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes, based on the benchmark table.**

| | ComplexConstraints v1.1 |
|---|---|
| Inkling 2 Mini | 33.4% |
| Qwen3.8-27B | 30.1% |

33.4% > 30.1%, so Inkling 2 Mini scores higher.

**Note:** The Limitations section of the fact sheet states that Inkling 2 Mini is "behind Qwen3.8-27B on both" (referring to MultiChallenge and ComplexConstraints v1.1). This directly contradicts the table, which shows Inkling 2 Mini ahead on ComplexConstraints. The numerical data in the table is the more specific, verifiable evidence for this particular benchmark, so I go with the table.

Time: 13 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

Not in the sheet. The fact sheet only lists "Inkling, Inkling 2 Small, Inkling 2 Mini" as the model family. "Inkling 2 Nano" does not appear anywhere in the provided sources.

Time: 3 s

Run time: 89 s

