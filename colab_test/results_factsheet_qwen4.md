# qwen4 factsheet test, 2026-12-06 09:34

Model: qwen4:35b-a3b-q4_K_M through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

## Working

The sheet says Inkling 2 Mini has 24 layers split into four blocks of six layers each:

- Block 1: runs once → 6 layers
- Block 2: runs three times → 6 × 3 = 18 layers
- Block 3: runs three times → 6 × 3 = 18 layers
- Block 4: runs once → 6 layers

Total = 6 + 18 + 18 + 6 = **48 layer-passes**

## Answer

**48 layers.** A token traverses all 24 distinct layers, but blocks 2 and 3 are applied three times each (weight-tied across passes), so each token passes through 48 layers in total — 6 + (6×3) + (6×3) + 6.

Time: 9 s

## Q2. What is Inkling 2 Mini's thinking share?

## Working

**R5:** Thinking share = active ÷ total parameters × 100, rounded to a whole number.

**Which numbers count as "active"?**
- The model description says Inkling 2 Mini has **26.4B total parameters, 3.4B active**, and 5.4B "weight activations per token to account for looping."
- R6 warns that in the benchmark table, "activated" means "active" for every model **except Inkling 2 Mini**. So the table's 5.4 for Inkling 2 Mini is the looping-inflated activation figure, *not* the active parameter count. The correct active value is 3.4B.

**Calculation:**

$$\frac{3.4}{26.4} \times 100 = 12.879\% \approx 13\%$$

## Answer

**≈ 13%** (3.4B active ÷ 26.4B total = 12.88%, rounded to 13%).

Time: 8 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

## Working

**Rule R6 matters here:** for every model except Inkling 2 Mini, the table's "activated" column can be read as "active." Inkling 2 Mini must instead use the **active** figure from the model section (3.4B), not the 5.4B "weight activations per token."

| Model | Active | Total | Active/Total | Thinking share (R5) |
|---|---|---|---|---|
| Inkling 2 Mini | 3.4B | 26.4B | 12.88% | **13%** |
| Gemma 4 31B | 30.7B | 30.7B | 100% | **100%** |
| Muse Glimmer | 30.0B | 30.0B | 100% | **100%** |
| Qwen3.8-27B | 27.0B | 27.0B | 100% | **100%** |
| Nemotron 3.5 Super VL | 12.0B | 124.5B | 9.64% | **10%** |

The four dense models are all "activated = total," so they sit at 100%. Among the two sparse ones, Nemotron's 9.64% undercuts Inkling 2 Mini's 12.88%.

## Answer

**Nemotron 3.5 Super VL**, with a thinking share of **10%** (12.0B / 124.5B = 9.64%, rounded to 10%).

Time: 13 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

**Step 1 — Available headroom for context (R1, R3):**

| Item | Value |
|---|---|
| Total RAM | 32 GB |
| Memory footprint of Inkling 2 Mini | 20 GB |
| Reserved free for system (R1) | 4 GB |
| **Left for context memory** | 32 − 20 − 4 = **8 GB** |

**Step 2 — Convert context memory to tokens (R2):**

0.05 GB per 1K tokens → 8 GB ÷ 0.05 GB = 160 units of 1K tokens
→ **160K tokens (160,000 tokens)**

**Step 3 — Cap by R4:** The sheet does not state Inkling 2 Mini's maximum context length, so I can't check whether 160K exceeds it. If the model's max context is below 160K, that limit would bind instead — that number is **not in the sheet**.

## Answer

**≈160K tokens (160,000)** of context, assuming the model's own maximum context length (not given in the sheet) allows it.

Time: 6 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

## Short answer: No.

**Blocker — platform, not memory.**

**Why:**
- Ollama v0.40.17 release notes: "inkling-2-mini is supported on **Apple silicon only** in this release. PC support will follow in an upcoming release." A Windows laptop is PC → not supported at launch.
- The release page's launch statement is also Mac-scoped: "runs through Ollama on any Mac (MacBook, Mac Mini) with at least 32 GB RAM" — it lists Macs only.

**The 32 GB is otherwise enough (so the OS, not the RAM, is the issue):**
- R3: required RAM = footprint + 4 GB free + context memory.
- Footprint = 20 GB (release page). So 20 + 4 = 24 GB, leaving 32 − 24 = **8 GB** for context.
- R2: 8 GB ÷ 0.05 GB per 1K tokens = 160K tokens of context headroom.
- R4: that headroom is capped by the model's maximum context length — **not in the sheet**, so I can't confirm whether 160K tokens is actually reachable; it may be capped lower.

**Conclusion:** A 32 GB Windows laptop meets the memory rule but fails the Ollama v0.40.17 Apple-silicon-only constraint. It would have to wait for the upcoming release that adds PC support.

Time: 10 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified**
- Inkling 2 Mini: 79.2%
- Qwen3.8-27B: 77.8%
- 79.2 − 77.8 = **+1.4 points → Inkling 2 Mini leads by 1.4 points**

**Terminal Bench v2.1**
- Inkling 2 Mini: 71.6%
- Qwen3.8-27B: 73.0%
- 71.6 − 73.0 = **−1.4 points → Inkling 2 Mini trails by 1.4 points**

So the margin is symmetric in size (1.4 points each way): ahead on SWE-bench Verified, behind on Terminal Bench v2.1.

Time: 6 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes — according to the benchmark table, Inkling 2 Mini scores higher.**

Working from the table's ComplexConstraints v1.1 row:

| Model | ComplexConstraints v1.1 |
|---|---|
| **Inkling 2 Mini** | **33.4%** |
| Qwen3.8-27B | 30.1% |

33.4% − 30.1% = **+3.3 points for Inkling 2 Mini**, so it beats Qwen3.8-27B on that benchmark (it also beats Nemotron 3.5 Super VL, also at 30.1%, but sits below Muse Glimmer's 35.6%, the best on that row).

**One caveat you should know about:** the fact sheet's "Limitations" prose contradicts its own table. It states that Inkling 2 Mini scores 33.4% on ComplexConstraints v1.1, "behind Qwen3.8-27B on both" (MultiChallenge and ComplexConstraints). The MultiChallenge claim can't be checked — MultiChallenge appears nowhere in the sheet except in that sentence. But for ComplexConstraints, the prose is inconsistent with the table, which puts Qwen3.8-27B at 30.1%. Either the prose claim is wrong, or a Qwen3.8-27B ComplexConstraints figure is missing/mistyped in the table. The sheet does not resolve which.

(Note: the "activated" parameter discrepancy flagged by R6 — 5.4B "activated" for Inkling 2 Mini, which the release page describes as 5.4B *weight activations* alongside 3.4B *active* — is unrelated to this benchmark row and doesn't affect the answer.)

Time: 11 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.**

The fact sheet's model family is Inkling, Inkling 2 Small, and Inkling 2 Mini — there is no "Inkling 2 Nano," and no memory footprint or maximum context length is given for any model other than Inkling 2 Mini. Without a footprint figure, R3 can't be applied.

For reference, if you meant **Inkling 2 Mini**:
- Memory footprint: ~20 GB (release page)
- R1 system reserve: +4 GB
- R2 context at 8K: 8 × 0.05 GB = 0.4 GB
- **Total (R3): 20 + 4 + 0.4 = 24.4 GB**

(Note: the sheet also says Inkling 2 Mini runs on Ollama with at least 32 GB RAM on a Mac, and v0.40.17 supports it on Apple silicon only — those are launch/platform requirements, not the R3 arithmetic.)

Time: 5 s

Run time: 68 s

# qwen4 factsheet test, 2026-12-06 09:35

Model: qwen4:35b-a3b-q4_K_M through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

## Working

**Structure (release page):** 24 layers = 4 blocks × 6 layers.
- Block 1 (first): runs once → 6 layer‑passes
- Block 2 (middle): runs three times → 6 × 3 = 18
- Block 3 (middle): runs three times → 6 × 3 = 18
- Block 4 (last): runs once → 6

**Total per token:** 6 + 18 + 18 + 6 = **48 layer‑passes**

**Caveat from the sheet:** blocks 2 and 3 *share weights* across the three passes, so the number of distinct layers the token visits is still 24 — 48 counts repeated traversals of the same layers, not 48 unique layers. (The sheet says the extra looping is why weight activations per token are 5.4B rather than the 3.4B "active" figure.)

Time: 7 s

## Q2. What is Inkling 2 Mini's thinking share?

**Thinking share = active / total (R5)**

- Total parameters (release page): **26.4B**
- Active parameters: **3.4B** — not the 5.4B in the table, because R6 states "activated" means "active" for every model *except Inkling 2 Mini*, whose table figure (5.4B) is the weight-activations-per-token number inflated by the block looping.

3.4 / 26.4 = 0.12878… → 12.878% → **13%** (rounded to a whole number per R5)

Time: 4 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

## Working

**Rule R5:** thinking share = active / total, as % rounded to whole number.
**Rule R6:** the table's "activated" column equals "active" for all models *except* Inkling 2 Mini.

| Model | Active / Total (used) | Raw % | Rounded |
|---|---|---|---|
| Inkling 2 Mini | **3.4 / 26.4** (table's 5.4 is "weight activations per token," not active params — per R6) | 12.88% | **13%** |
| Gemma 4 31B | 30.7 / 30.7 | 100% | 100% |
| Muse Glimmer | 30.0 / 30.0 | 100% | 100% |
| Qwen3.8‑27B | 27.0 / 27.0 | 100% | 100% |
| Nemotron 3.5 Super VL | 12.0 / 124.5 | 9.64% | **10%** |

9.64% (Nemotron) < 12.88% (Inkling 2 Mini) < 100% (the three dense models).

## Answer

**Nemotron 3.5 Super VL**, at **10%** thinking share (12.0B active out of 124.5B total).

*(Side note: even if you mistakenly used Inkling 2 Mini's tabled 5.4 "activated" figure, that gives 20% — Nemotron is still the lowest.)*

Time: 9 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

**Step 1 — Memory ceiling on context (R1, R2, R3):**

Available for context on a 32 GB machine:
32 GB − 20 GB (footprint, release page) − 4 GB (R1) = **8 GB**

**Step 2 — Convert to tokens (R2: 0.05 GB per 1K tokens):**

8 GB ÷ 0.05 GB per 1K = 160 × 1K = **160,000 tokens**

So memory allows up to a 160K-token context.

**Step 3 — Apply R4 (context can't exceed the model's maximum context length):**

R4 imposes a hard cap at the model's maximum context length. The fact sheet gives parameter counts, layer structure, footprint, the RAM requirement for launch, and benchmark scores — but **no maximum context length for Inkling 2 Mini**.

## Answer

Memory-wise a 32 GB machine could hold a **160K-token** context (8 GB ÷ 0.05 GB per 1K). The true answer, however, depends on the model's maximum context length, which is **not in the sheet** — the usable context is min(160K tokens, model maximum), and that maximum is unstated.

Time: 8 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No — not through Ollama at launch.**

**Reason (platform, not memory):**

- Ollama v0.40.17 release notes: `inkling-2-mini` is supported **on Apple silicon only** in this release; PC support "will follow in an upcoming release." A Windows laptop is PC, so the model was simply not available on that platform when Inkling 2 Mini launched (20 Nov 2026).

**Memory would otherwise have been fine (R1–R3):**

- Footprint 20 GB + 4 GB free (R1) = 24 GB, leaving 32 − 24 = 8 GB for context.
- At 0.05 GB per 1K tokens (R2), 8 GB buys 8 / 0.05 = **160K tokens** of context — but the sheet gives no maximum context length for Inkling 2 Mini, so R4 can't be checked.

**Bottom line:** the 32 GB machine is large enough on paper; the blocker at launch is that Ollama shipped it only for Apple silicon. Windows users would have to wait for the later Ollama release.

Time: 7 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**Working**

- SWE-bench Verified: Inkling 2 Mini 79.2% − Qwen3.8-27B 77.8% = **+1.4 points** (lead)
- Terminal Bench v2.1: Inkling 2 Mini 71.6% − Qwen3.8-27B 73.0% = **−1.4 points** (trail)

**Answer:** Inkling 2 Mini leads Qwen3.8-27B by 1.4 points on SWE-bench Verified, and trails it by 1.4 points on Terminal Bench v2.1.

Time: 3 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes — on the benchmark table's numbers, but the sheet contradicts itself.**

Working:
- Benchmark table, ComplexConstraints v1.1: Inkling 2 Mini **33.4%**, Qwen3.8-27B **30.1%** → Inkling 2 Mini is higher by 3.3 points.
- However, the sheet's "Limitations" section states Inkling 2 Mini "scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, **behind Qwen3.8-27B on both**."

So the table says Inkling 2 Mini wins, while the prose says it loses. The sheet gives no resolution for this inconsistency, so the answer depends on which part you trust: per the table, **yes (33.4% > 30.1%)**; per the Limitations text, no.

Time: 6 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.**

Reasoning:
- The sheet's model family lists only **Inkling, Inkling 2 Small, and Inkling 2 Mini** — there is no "Inkling 2 Nano," and no memory footprint, parameter count, or context limit for such a model. Without a footprint figure I cannot apply R3 (RAM ≥ footprint + 4 GB + context memory).
- Separately, even for Inkling 2 Mini the sheet gives no maximum context length (needed for R4), so the question's framing can't be fully resolved from these sources.

For reference, the closest available computation (Inkling 2 Mini, not Nano) would be: 20 GB footprint + 4 GB (R1) + 0.4 GB context (8K × 0.05 GB/1K, R2) = **24.4 GB**, which is satisfied by the 32 GB Mac mentioned on the release page. But the answer to the question as asked is: not in the sheet.

Time: 5 s

Run time: 48 s

# qwen4 factsheet test, 2026-12-06 09:35

Model: qwen4:35b-a3b-q4_K_M through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

## Working

**Architecture:** 24 layers split into 4 blocks of 6 layers each.

**Pass counts per block:**

| Block | Layers per pass | Passes | Layer-passes |
|---|---|---|---|
| 1 | 6 | 1 | 6 |
| 2 | 6 | 3 | 18 |
| 3 | 6 | 3 | 18 |
| 4 | 6 | 1 | 6 |

**Total:** 6 + 18 + 18 + 6 = **48**

## Answer

**48 layer-passes** (the model has 24 layers architecturally, but a token traverses them 48 times in total, because the two middle blocks each run three times).

Time: 5 s

## Q2. What is Inkling 2 Mini's thinking share?

**Thinking share ≈ 13%**

Working:
- R5: thinking share = active ÷ total, as a percent, rounded.
- Active parameters for Inkling 2 Mini = **3.4B** (release page), total = **26.4B**.
- 3.4 ÷ 26.4 = 0.12878… → 12.88% → **13%**

Note: the benchmark table's "activated" figure for Inkling 2 Mini is 5.4B (the weight-activation count inflated by looping), but R6 explicitly says "activated" does **not** mean "active" for Inkling 2 Mini, so 3.4B is the correct numerator. (Using 5.4 would wrongly give 5.4/26.4 ≈ 20%.)

Time: 5 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

## Working

Thinking share = active ÷ total, as a percentage, rounded (R5). Per R6, for every model **except** Inkling 2 Mini the table's "activated" column is the true active count; for Inkling 2 Mini it isn't, so its active count comes from the model section (3.4B active, 26.4B total).

| Model | active | total | share | rounded |
|---|---|---|---|---|
| Inkling 2 Mini | 3.4 (from model section) | 26.4 | 12.88% | **13%** |
| Gemma 4 31B | 30.7 | 30.7 | 100% | 100% |
| Muse Glimmer | 30.0 | 30.0 | 100% | 100% |
| Qwen3.8-27B | 27.0 | 27.0 | 100% | 100% |
| Nemotron 3.5 Super VL | 12.0 | 124.5 | 9.64% | **10%** |

Key check: using the table's 5.4 for Inkling 2 Mini would give 20% (5.4/26.4 = 20.45%), but R6 forbids reading that column as "active" for Inkling 2 Mini — 5.4B is the weight-activation figure that accounts for looping, not the active parameter count (3.4B).

Either way, Inkling 2 Mini is not the minimum: Nemotron 3.5 Super VL is lower.

## Answer

**Nemotron 3.5 Super VL, at 10%** (12.0B active of 124.5B total = 9.64%, rounded to 10%). The runner-up is Inkling 2 Mini at 13% (3.4B / 26.4B); the other three models are 100%.

Time: 9 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

## Working

**Step 1 — Budget the RAM (R1 + R3).**
Requirement: RAM ≥ footprint + 4 GB free + context memory

```
32 GB ≥ 20 GB (footprint) + 4 GB (system reserve) + context memory
context memory ≤ 32 − 24 = 8 GB
```

**Step 2 — Convert to tokens (R2).**
Context memory = 0.05 GB per 1K tokens

```
8 GB ÷ 0.05 GB per 1K tokens = 160 K tokens
```

**Step 3 — Check R4.**
R4 caps context at the model's maximum context length. The fact sheet never states Inkling 2 Mini's maximum context length, so this cap cannot be applied — **not in the sheet**.

## Answer

**≈ 160K tokens (160,000 tokens).** The 20 GB footprint plus the 4 GB reserved leaves 8 GB, and 8 GB ÷ 0.05 GB per 1K tokens = 160K.

Caveat: this is the ceiling set by memory alone. If the model's maximum context length is below 160K (R4), that lower value would apply — the sheet doesn't give it, so I can't confirm. Also note the 32 GB machine must be Apple silicon to run inkling‑2-mini at all in Ollama v0.40.17, since PC support hasn't shipped yet.

Time: 7 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

**Why:**
- The Ollama v0.40.17 release notes state that `inkling-2-mini` is supported on **Apple silicon only** in this release, with **PC support to follow in an upcoming release**. So at launch there is no Ollama support for a Windows (PC) machine.
- This matches the release page, which describes launch availability as running "through Ollama on any Mac (MacBook, Mac Mini) with at least 32 GB RAM" — Macs only.

**Side note (not the blocker):** the memory rule would be satisfiable on paper — 20 GB footprint + 4 GB reserved (R1) = 24 GB, leaving up to 8 GB for context, i.e. ~160K tokens of context under R2 — but the sheet gives no maximum context length for the model, so that part can't be fully checked. The platform restriction alone settles the question.

Time: 6 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified**
- Inkling 2 Mini: 79.2% | Qwen3.8-27B: 77.8%
- 79.2 − 77.8 = **+1.4 points (Inkling 2 Mini leads)**

**Terminal Bench v2.1**
- Inkling 2 Mini: 71.6% | Qwen3.8-27B: 73.0%
- 71.6 − 73.0 = **−1.4 points (Inkling 2 Mini trails)**

So the two benchmarks offset exactly: Inkling 2 Mini is 1.4 points ahead on SWE-bench Verified and 1.4 points behind on Terminal Bench v2.1.

Time: 3 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes, according to the benchmark table — but the sheet contradicts itself.**

Working:

- Benchmark table, ComplexConstraints v1.1 row: Inkling 2 Mini = **33.4%**, Qwen3.8-27B = **30.1%** → Inkling 2 Mini is 3.3 points higher, so it beats Qwen3.8-27B.
- However, the "Limitations" paragraph on the same release page says Inkling 2 Mini "scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, **behind Qwen3.8-27B on both**." The 33.4% figure matches the table exactly, but the claim that this is behind Qwen3.8-27B does not — the table lists Qwen3.8-27B at 30.1% on that benchmark.

So on the numbers given, Inkling 2 Mini wins (33.4% vs 30.1%), but the sheet is internally inconsistent on this point, so the "beats" conclusion depends on which part of the sheet you trust.

(Side note, also an inconsistency in the sheet, though not asked: the model description says 3.4B active parameters while the table lists 5.4B "activated" — R6 says "activated" = "active" for all models except Inkling 2 Mini, which suggests the 5.4B figure means something different for this model.)

Time: 7 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.**

The sheet lists the model family as *Inkling, Inkling 2 Small, Inkling 2 Mini* — there is no "Inkling 2 Nano" anywhere in the fact sheet, and no memory footprint or maximum context length is given for any model other than Inkling 2 Mini. Without a footprint figure and a max-context figure for a model by that name, R3 can't be evaluated.

(For reference only, if the intended model was Inkling 2 Mini: 20 GB footprint + 4 GB (R1) + 0.05 GB × 8 = 0.4 GB (R2) → **24.4 GB**, which is why the launch guidance is "at least 32 GB RAM.")

Time: 4 s

Run time: 46 s

