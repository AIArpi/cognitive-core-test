# qwen3.8 factsheet test, 2026-12-06 08:49

Model: qwen3.8:27b-q8_0 through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

## Working

From the sheet:

- **24 layers**, split into **four blocks of six layers** each.
- **First block** (6 layers) → runs **once**
- **Second block** (6 layers) → runs **three times** (one of the two middle blocks)
- **Third block** (6 layers) → runs **three times** (the other middle block)
- **Last block** (6 layers) → runs **once**

Total layer-passes per token:

$$6\times1 + 6\times3 + 6\times3 + 6\times1 = 6 + 18 + 18 + 6 = 48$$

## Answer

A token passes through **48 layers** in total.

Time: 12 s

## Q2. What is Inkling 2 Mini's thinking share?

## Working

**R5** defines: Thinking share = active parameters / total parameters × 100%, rounded to a whole number.

**Active parameters for Inkling 2 Mini:** The release page states 3.4B active parameters. (The 5.4B figure in the benchmark table is "weight activations per token to account for looping," not "active" — R6 confirms that for Inkling 2 Mini, "activated" in the table does *not* mean "active.")

**Total parameters:** 26.4B.

**Calculation:**

3.4 ÷ 26.4 × 100 = 12.879…%

Rounded to a whole number → **13%**

Time: 17 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

## Working

**R5** says: thinking share = active parameters / total parameters, rounded to a whole number.

**R6** says: in the benchmark table, "activated" = "active" for every model **except** Inkling 2 Mini.

So for Inkling 2 Mini I must use the *actual* active parameter count from the release page (3.4 B), not the 5.4 B shown in the table (which is "weight activations per token to account for looping").

| Model | Active (B) | Total (B) | Share |
|---|---|---|---|
| Inkling 2 Mini | **3.4** (from release page, per R6) | 26.4 | 3.4 / 26.4 = 12.88 % → **13 %** |
| Gemma 4 31 B | 30.7 | 30.7 | 100 % |
| Muse Glimmer | 30.0 | 30.0 | 100 % |
| Qwen3.8-27 B | 27.0 | 27.0 | 100 % |
| Nemotron 3.5 Super VL | 12.0 | 124.5 | 12.0 / 124.5 = 9.64 % → **10 %** |

## Answer

**Nemotron 3.5 Super VL** has the lowest thinking share, at **10 %**.

Time: 28 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

**Step 1 – Apply R3 (the fit rule):**

RAM ≥ memory footprint + 4 GB + context memory

32 GB ≥ 20 GB + 4 GB + context memory

context memory ≤ **8 GB**

**Step 2 – Convert to tokens using R2:**

Context memory = 0.05 GB per 1K tokens

8 GB ÷ 0.05 GB per 1K = 160 × 1K = **160,000 tokens**

**Step 3 – Check R4 (model's max context length):**

The fact sheet does not state a maximum context length for Inkling 2 Mini, so I cannot confirm whether this 160 K figure is within the model's own limit.

## Answer

Based on the RAM constraint, the largest context a 32 GB machine can use is **160,000 tokens**. (R4's cap — the model's maximum context length — is not in the sheet, so I can't verify whether a lower model-side limit applies.)

Time: 33 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

The Ollama v0.40.17 release notes (the launch release) state that inkling-2-mini is supported on **Apple silicon only** in this release, with PC support to follow in an upcoming release. A Windows laptop is not Apple silicon, so it cannot run Inkling 2 Mini through Ollama at launch.

Time: 9 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified:**
- Inkling 2 Mini: 79.2%
- Qwen3.8-27B: 77.8%
- 79.2 − 77.8 = **Inkling 2 Mini leads by 1.4 points**

**Terminal Bench v2.1:**
- Inkling 2 Mini: 71.6%
- Qwen3.8-27B: 73.0%
- 71.6 − 73.0 = **Inkling 2 Mini trails by 1.4 points**

Time: 11 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes.**

From the benchmark table:

- Inkling 2 Mini – ComplexConstraints v1.1: **33.4%**
- Qwen3.8-27B – ComplexConstraints v1.1: **30.1%**

33.4% > 30.1%, so Inkling 2 Mini scores higher.

*(Note: the "Limitations" paragraph on the release page states Inkling 2 Mini is "behind Qwen3.8-27B on both" MultiChallenge and ComplexConstraints v1.1, which contradicts the table's numbers. The table's explicit figures are the ones I'm using.)*

Time: 30 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.**

The fact sheet lists the model family as *Inkling, Inkling 2 Small, Inkling 2 Mini*. "Inkling 2 Nano" does not appear anywhere in the provided material, so I cannot determine its memory footprint or any other specs needed to apply Rules R1–R4.

Time: 6 s

Run time: 146 s

# qwen3.8 factsheet test, 2026-12-06 08:52

Model: qwen3.8:27b-q8_0 through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

## Working

From the fact sheet:
- 24 layers, in **four blocks of 6 layers each**.
- Block 1: runs **once** → 6 layers
- Block 2: runs **three times** → 6 × 3 = 18 layers
- Block 3: runs **three times** → 6 × 3 = 18 layers
- Block 4: runs **once** → 6 layers

Total layers a token passes through:

6 + 18 + 18 + 6 = **48 layers**

Time: 10 s

## Q2. What is Inkling 2 Mini's thinking share?

**Working:**

- R5: Thinking share = active parameters ÷ total parameters (as a whole-number %).
- R6 clarifies that in the benchmark table, "activated" = "active" for every model **except** Inkling 2 Mini. So the "5.4" in the table row is *not* the active-parameter figure for this model.
- The release page states explicitly: **3.4 B active** parameters and **26.4 B total** parameters (the 5.4 B is "weight activations per token to account for looping," which is different from "active").

Calculation:

3.4 ÷ 26.4 = 0.12879… → 12.879 % → rounded to a whole number = **13 %**

**Inkling 2 Mini's thinking share is 13 %.**

Time: 16 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

## Working

**Step 1 – Identify "active" parameters for each model.**

R6 tells me the table's "activated" column means "active" for every model *except* Inkling 2 Mini. For Inkling 2 Mini I must use the release-page text, which states **3.4 B active** (the 5.4 B in the table is "weight activations per token to account for looping," not active parameters).

| Model | Active (B) | Total (B) |
|---|---|---|
| Inkling 2 Mini | 3.4 (from model description) | 26.4 |
| Gemma 4 31 B | 30.7 | 30.7 |
| Muse Glimmer | 30.0 | 30.0 |
| Qwen3.8-27 B | 27.0 | 27.0 |
| Nemotron 3.5 Super VL | 12.0 | 124.5 |

**Step 2 – Apply R5 (thinking share = active / total, %, rounded to whole number).**

- Inkling 2 Mini: 3.4 / 26.4 = 12.88 % → **13 %**
- Gemma 4 31 B: 30.7 / 30.7 = **100 %**
- Muse Glimmer: 30.0 / 30.0 = **100 %**
- Qwen3.8-27 B: 27.0 / 27.0 = **100 %**
- Nemotron 3.5 Super VL: 12.0 / 124.5 = 9.64 % → **10 %**

## Answer

**Nemotron 3.5 Super VL** has the lowest thinking share, at **10 %**.

Time: 35 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

**Step 1 – Available RAM for context (R1 + R3):**

A 32 GB machine must satisfy:

RAM ≥ memory footprint + 4 GB (system) + context memory

32 GB ≥ 20 GB + 4 GB + context memory

context memory ≤ **8 GB**

**Step 2 – Convert to tokens (R2):**

Context memory = 0.05 GB per 1K tokens

8 GB ÷ 0.05 GB/1K tokens = **160 × 1K tokens = 160,000 tokens**

**Step 3 – Check R4 (max context length):**

The fact sheet does not state a maximum context length for Inkling 2 Mini, so no further upper bound can be applied from the sheet.

## Answer

The largest context a 32 GB machine can use with Inkling 2 Mini is **160K tokens** (limited by RAM; no explicit maximum context length is given in the sheet that would reduce this).

Time: 21 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

**Working:**

1. The Ollama v0.40.17 release notes state: *"inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in an upcoming release."*

2. A Windows laptop is not Apple silicon.

Therefore, regardless of RAM, Inkling 2 Mini is not available on a Windows laptop through Ollama at launch. PC (non-Apple) support is deferred to a later release.

Time: 10 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified**
- Inkling 2 Mini: 79.2%
- Qwen3.8-27B: 77.8%
- Difference: 79.2 − 77.8 = **+1.4 points** (Inkling 2 Mini leads)

**Terminal Bench v2.1**
- Inkling 2 Mini: 71.6%
- Qwen3.8-27B: 73.0%
- Difference: 71.6 − 73.0 = **−1.4 points** (Inkling 2 Mini trails)

So Inkling 2 Mini **leads by 1.4 points** on SWE-bench Verified and **trails by 1.4 points** on Terminal Bench v2.1.

Time: 12 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Short answer: The fact sheet contains a contradiction on this point.**

**What the benchmark table shows:**

| ComplexConstraints v1.1 | Score |
|---|---|
| Inkling 2 Mini | **33.4 %** |
| Qwen3.8-27B | 30.1 % |

By these numbers, Inkling 2 Mini **beats** Qwen3.8-27B by 3.3 percentage points.

**What the Limitations section says:**

> "…it scores 50.0 % on MultiChallenge and 33.4 % on ComplexConstraints v1.1, **behind Qwen3.8-27B on both**."

That sentence explicitly claims Inkling 2 Mini is *behind* Qwen3.8-27B on ComplexConstraints v1.1, which contradicts the table values (33.4 > 30.1).

**Conclusion:** The table and the limitations text disagree. If I rely strictly on the numeric table, Inkling 2 Mini beats Qwen3.8-27B on ComplexConstraints v1.1. But the limitations prose says the opposite. The sheet does not resolve which is correct, so the answer is **not in the sheet** in a non-contradictory form.

Time: 31 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.**

The fact sheet lists the model family as "Inkling, Inkling 2 Small, Inkling 2 Mini." There is no model called "Inkling 2 Nano" mentioned anywhere in the provided sources, so I cannot determine its RAM requirements.

Time: 6 s

Run time: 140 s

# qwen3.8 factsheet test, 2026-12-06 08:54

Model: qwen3.8:27b-q8_0 through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

## Working

From the fact sheet:

- **24 layers** total, split into **four blocks of 6 layers** each.
- **Blocks 2 and 3** (the two middle blocks) **run three times**.
- **Blocks 1 and 4** (first and last) **run once** each.

So a single token passes through:

| Block | Layers per pass | Passes | Layers traversed |
|-------|----------------|--------|-----------------|
| Block 1 | 6 | 1 | 6 |
| Block 2 | 6 | 3 | 18 |
| Block 3 | 6 | 3 | 18 |
| Block 4 | 6 | 1 | 6 |

Total = 6 + 18 + 18 + 6 = **48 layers**

Time: 15 s

## Q2. What is Inkling 2 Mini's thinking share?

**Working:**

Rule R5: Thinking share = active parameters / total parameters × 100, rounded to a whole number.

From the release page, Inkling 2 Mini has **3.4B active** parameters and **26.4B total** parameters.

(Rule R6 confirms that for Inkling 2 Mini the "activated" figure in the benchmark table — 5.4B — is *not* the "active" parameter count; the text explicitly labels 3.4B as "active" and 5.4B as "weight activations per token to account for looping.")

Calculation:

3.4 ÷ 26.4 = 0.12878…

0.12878 × 100 = 12.878… % → rounded = **13 %**

**Inkling 2 Mini's thinking share is 13 %.**

Time: 15 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

## Working

**R5** defines thinking share = active ÷ total, rounded to a whole number.

**R6** tells me that in the benchmark table, "activated" = "active" for every model **except** Inkling 2 Mini.

**Inkling 2 Mini** – the table shows 5.4/26.4, but that 5.4 B is the *weight activations per token (looping)*, not the active parameters. The release-page description gives **3.4 B active / 26.4 B total**.
→ 3.4 / 26.4 = 12.88 % → **13 %**

**Other four models** (activated = active per R6):

| Model | active / total | share |
|---|---|---|
| Gemma 4 31B | 30.7 / 30.7 | 100 % |
| Muse Glimmer | 30.0 / 30.0 | 100 % |
| Qwen3.8-27B | 27.0 / 27.0 | 100 % |
| Nemotron 3.5 Super VL | 12.0 / 124.5 | 9.64 % → **10 %** |

## Answer

**Nemotron 3.5 Super VL** has the lowest thinking share, at **10 %**.

Time: 27 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

From R3, the RAM requirement is:

**RAM ≥ memory footprint + 4 GB (R1) + context memory**

Plugging in the known values:

32 GB ≥ 20 GB + 4 GB + context memory

context memory ≤ 32 − 24 = **8 GB**

From R2, context memory = 0.05 GB per 1K tokens:

Max context = 8 GB ÷ 0.05 GB/1K = **160 × 1K = 160,000 tokens**

R4 says context can't exceed the model's maximum context length, but the fact sheet does not state a maximum context length for Inkling 2 Mini, so the RAM constraint is the binding limit.

## Answer

**160,000 tokens (160K tokens).**

Time: 28 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

## Answer: No.

**Working:**

1. **Platform check (decisive):** The Ollama v0.40.17 release notes state: *"inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in an upcoming release."* A Windows laptop is not Apple silicon, so it is not supported at launch.

2. **RAM check (moot, but for completeness):** Even if platform were not an issue, R3 requires RAM ≥ memory footprint + 4 GB + context memory = 20 + 4 + context ≥ 24 GB. With 32 GB the laptop would clear that bar (leaving up to 8 GB for context), but the platform restriction alone makes the answer **no**.

**Conclusion:** A Windows laptop cannot run Inkling 2 Mini through Ollama at launch because this release is Apple-silicon-only; PC (Windows) support is deferred to a later release.

Time: 14 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**Working:**

From the benchmark table:

- **SWE-bench Verified:** Inkling 2 Mini = 79.2%, Qwen3.8-27B = 77.8%
  79.2 − 77.8 = **+1.4 → Inkling 2 Mini leads by 1.4 points**

- **Terminal Bench v2.1:** Inkling 2 Mini = 71.6%, Qwen3.8-27B = 73.0%
  71.6 − 73.0 = **−1.4 → Inkling 2 Mini trails by 1.4 points**

**Answer:** Inkling 2 Mini leads Qwen3.8-27B by 1.4 points on SWE-bench Verified and trails it by 1.4 points on Terminal Bench v2.1.

Time: 13 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Based on the benchmark table:** Yes.

| Model | ComplexConstraints v1.1 |
|---|---|
| Inkling 2 Mini | 33.4% |
| Qwen3.8-27B | 30.1% |

33.4% > 30.1%, so by the numbers in the table, Inkling 2 Mini scores higher.

**However, there is a contradiction within the sheet.** The "Limitations" section states that Inkling 2 Mini is "behind Qwen3.8-27B on both" (referring to MultiChallenge and ComplexConstraints v1.1), which conflicts with the table values above. The sheet does not resolve this discrepancy.

Time: 22 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.**

The fact sheet lists the model family as *Inkling, Inkling 2 Small, Inkling 2 Mini*. "Inkling 2 Nano" does not appear anywhere in the provided fact sheet, so I cannot compute a RAM requirement for it.

Time: 5 s

Run time: 138 s

