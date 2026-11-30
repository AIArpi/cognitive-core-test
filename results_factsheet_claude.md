# claude factsheet test, 2026-11-29 15:46

Model: claude-sonnet-5-5, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**
- The model has 24 layers in four blocks of six layers each.
- Blocks 1 and 4 (the first and last) each run once: 6 + 6 = 12 layer passes.
- Blocks 2 and 3 (the two middle blocks) each run three times: 2 × 6 × 3 = 36 layer passes.
- Total: 12 + 36 = 48.

**Answer:** One token passes through 48 layer passes in total. These come from 24 distinct layers, with the middle 12 layers reused three times each.

Time: 3 s

## Q2. What is Inkling 2 Mini's thinking share?

Per R5, thinking share = active parameters / total parameters, as a whole-number percentage.

The sheet gives two figures that could count as "active" for Inkling 2 Mini:
- 3.4B active parameters (stated explicitly as "active").
- 5.4B weight activations per token, which accounts for looping. The table's "activated" column shows this figure.

R6 says "activated" means "active" for every model except Inkling 2 Mini. So the table's 5.4 is not the active count for Inkling 2 Mini. The active count is 3.4B.

Working: 3.4 / 26.4 = 0.1288, which is about 13%.

**Thinking share ≈ 13%**

Time: 4 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

Working from the table, using R5 (thinking share = active / total, rounded to a whole number) and R6 (for every model except Inkling 2 Mini, "activated" means "active").

For Inkling 2 Mini, the table's "activated" figure is 5.4B, which counts weight activations with looping. The "active" figure per the sheet is 3.4B, so R6 means I should use 3.4 here, not 5.4.

- Inkling 2 Mini: 3.4 / 26.4 = 12.88%, which rounds to 13%
- Gemma 4 31B: 30.7 / 30.7 = 100%
- Muse Glimmer: 30.0 / 30.0 = 100%
- Qwen3.8-27B: 27.0 / 27.0 = 100%
- Nemotron 3.5 Super VL: 12.0 / 124.5 = 9.64%, which rounds to 10%

**Answer:** Nemotron 3.5 Super VL has the lowest thinking share, at about 10%. Inkling 2 Mini is next at 13%, and the other three are at 100%.

Even if the 5.4B figure were used for Inkling 2 Mini, it would give 5.4 / 26.4 = 20%. Nemotron would still be lowest.

Time: 5 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
- R3: RAM ≥ footprint + 4 GB + context memory
- 32 ≥ 20 + 4 + context memory, so context memory ≤ 8 GB
- R2: 8 GB ÷ 0.05 GB per 1K tokens = 160K tokens

Check R4: the maximum context length of the model is not in the sheet, so I can't confirm that 160K is allowed.

**Answer:** By memory alone, 160K tokens (160,000). Whether the model supports that much context is not in the sheet, so the true limit could be lower if the model's maximum context length is below 160K.

Also note that the footprint is "about 20 GB," so the figure is approximate.

Time: 4 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**Answer: No.** Per the sheet, it can't run through Ollama at launch.

**Working:**
- The Ollama v0.40.17 release notes say inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in a later release.
- A Windows laptop is a PC, so it isn't supported at launch.
- The sheet says it runs on any Mac with at least 32 GB RAM. A Windows laptop is not a Mac, so that statement doesn't apply to it.

**RAM check (R1–R3):** This doesn't change the answer, but for completeness:
- The footprint is about 20 GB, plus 4 GB for the system, which gives 24 GB before context memory.
- 32 GB would cover that with room for up to 160K tokens of context (8 GB ÷ 0.05 GB per 1K tokens).
- The sheet gives no maximum context length (R4), so that upper limit isn't confirmed.

RAM isn't the obstacle. The limit is platform support: Ollama doesn't yet support Windows/PC for this model.

Time: 4 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

Working from the benchmark table:

- SWE-bench Verified: Inkling 2 Mini 79.2% vs Qwen3.8-27B 77.8%. The difference is 79.2 − 77.8 = +1.4, so Inkling 2 Mini leads by 1.4 points.
- Terminal Bench v2.1: Inkling 2 Mini 71.6% vs Qwen3.8-27B 73.0%. The difference is 71.6 − 73.0 = −1.4, so Inkling 2 Mini trails by 1.4 points.

**Answer:** Inkling 2 Mini leads Qwen3.8-27B by 1.4 points on SWE-bench Verified and trails it by 1.4 points on Terminal Bench v2.1.

Time: 3 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Working:** The benchmark table gives ComplexConstraints v1.1 scores of 33.4% for Inkling 2 Mini and 30.1% for Qwen3.8-27B. By those numbers, Inkling 2 Mini is higher.

The Limitations section, however, says Inkling 2 Mini is "behind Qwen3.8-27B on both" MultiChallenge and ComplexConstraints v1.1. That contradicts the table, because 33.4% is above 30.1%.

**Answer:** The sheet contradicts itself, so there is no reliable yes or no.
- The table says yes: 33.4% vs 30.1%, a lead of 3.3 points.
- The Limitations text says no: it claims Inkling 2 Mini is behind Qwen3.8-27B on this benchmark.

The sheet does not say which is correct. If the table is accurate, Inkling 2 Mini beats Qwen3.8-27B on ComplexConstraints v1.1, and the Limitations text is wrong on that point. That is the only direct numerical evidence, but the sheet cannot confirm it.

Time: 4 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Answer: not in the sheet.**

Working:
- The sheet lists the model family as Inkling, Inkling 2 Small, and Inkling 2 Mini. Inkling 2 Nano isn't mentioned.
- R3 needs the model's memory footprint. The sheet gives about 20 GB for Inkling 2 Mini only, and nothing for Nano.
- Without Nano's footprint, the RAM requirement can't be calculated. Only the context part is known: 8K × 0.05 GB per 1K = 0.4 GB, plus 4 GB for the system.

For reference, Inkling 2 Mini at 8K context would need 20 + 4 + 0.4 = 24.4 GB. That is a different model from the one you asked about, though.

Time: 3 s

Run time: 30 s

# claude factsheet test, 2026-11-29 17:06

Model: claude-sonnet-5-5, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**
- The model has 24 layers in four blocks of six layers each.
- Blocks 1 and 4 run once each: 6 + 6 = 12 layers.
- Blocks 2 and 3 run three times each: 2 blocks × 6 layers × 3 passes = 36 layers.
- Total: 12 + 36 = **48 layer passes**.

**Answer:** One token passes through 48 layers in total (24 distinct layers, with the middle 12 reused across three passes).

Time: 3 s

## Q2. What is Inkling 2 Mini's thinking share?

Working:
- R5: thinking share = active parameters / total parameters, as a whole-number percentage.
- Active parameters: the sheet gives 3.4B active. The table's "activated" figure of 5.4B for Inkling 2 Mini counts weight activations with looping. R6 says "activated" means "active" for every model except Inkling 2 Mini, so 5.4 is not the active count here.
- Total parameters: 26.4B.
- 3.4 / 26.4 = 0.1288, which is about 12.88%, so 13%.

**Thinking share ≈ 13%**

Time: 3 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

Per R6, "activated" means "active" for every model except Inkling 2 Mini. For Inkling 2 Mini, the sheet gives 3.4B active (5.4B is weight activations including looping), so I use 3.4 / 26.4.

Thinking share = active / total (R5):

- Inkling 2 Mini: 3.4 / 26.4 = 12.88%, which rounds to 13%
- Gemma 4 31B: 30.7 / 30.7 = 100%
- Muse Glimmer: 30.0 / 30.0 = 100%
- Qwen3.8-27B: 27.0 / 27.0 = 100%
- Nemotron 3.5 Super VL: 12.0 / 124.5 = 9.64%, which rounds to 10%

**Answer: Nemotron 3.5 Super VL has the lowest thinking share, about 10%.** Inkling 2 Mini is next at 13%. If the 5.4B figure had been used for Inkling 2 Mini, its share would be 20%, so Nemotron would still be the lowest.

Time: 4 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
- Footprint: about 20 GB (sheet)
- System reserve: 4 GB (R1)
- Memory left for context: 32 − 20 − 4 = 8 GB
- Context memory is 0.05 GB per 1K tokens (R2), so 8 / 0.05 = 160 (K tokens), which is 160K tokens.

R4 caps context at the model's maximum context length. The sheet does not give that maximum, so I can't confirm 160K is allowed.

**Answer:** Memory alone allows up to about 160K tokens on a 32 GB machine. The sheet doesn't state the model's maximum context length, so whether 160K is usable is not in the sheet. If the model's maximum is lower than 160K, that lower figure is the limit.

Time: 4 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**Answer: No.**

Working:
- The sheet says that at launch Inkling 2 Mini runs through Ollama on Macs with at least 32 GB RAM.
- The Ollama v0.40.17 release notes say inkling-2-mini is supported on Apple silicon only in this release, and PC support will follow in an upcoming release.
- A Windows laptop is a PC, so it is not supported at launch, even though 32 GB RAM would be enough on memory grounds.
- Memory check (R3, with no context): 20 GB + 4 GB = 24 GB, which is under 32 GB. Memory is therefore not the obstacle. Platform support is.

A Windows laptop with 32 GB RAM cannot run it through Ollama at launch. PC support is planned for a later release, but the sheet gives no date.

Time: 3 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

Working from the benchmark table:

- SWE-bench Verified: Inkling 2 Mini 79.2% vs Qwen3.8-27B 77.8%, so 79.2 − 77.8 = **+1.4 points** (Inkling leads).
- Terminal Bench v2.1: Inkling 2 Mini 71.6% vs Qwen3.8-27B 73.0%, so 71.6 − 73.0 = **−1.4 points** (Inkling trails).

**Answer:** Inkling 2 Mini leads Qwen3.8-27B by 1.4 points on SWE-bench Verified and trails it by 1.4 points on Terminal Bench v2.1.

Time: 2 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Working:**
- The table gives Inkling 2 Mini 33.4% and Qwen3.8-27B 30.1% on ComplexConstraints v1.1.
- 33.4 > 30.1, so Inkling 2 Mini scores higher.

**Conflict in the sheet:** The Limitations section says Inkling 2 Mini is "behind Qwen3.8-27B on both" MultiChallenge and ComplexConstraints v1.1. That contradicts the table, where Inkling 2 Mini leads on ComplexConstraints v1.1 (33.4% vs 30.1%).

**Answer:** According to the benchmark table, yes: 33.4% vs 30.1%, a lead of 3.3 points. The Limitations text says the opposite, so the sheet is inconsistent on this point. The table gives the actual numbers, and they support "yes." The Limitations claim is not consistent with them.

Time: 3 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Answer: not in the sheet.**

Working:
- The sheet lists the model family as Inkling, Inkling 2 Small, and Inkling 2 Mini. Inkling 2 Nano does not appear.
- R3 needs a memory footprint, and the sheet gives one only for Inkling 2 Mini (about 20 GB). There is no footprint for Nano.
- Without that figure, the RAM needed (footprint + 4 GB + context memory) can't be calculated for Nano.

For reference only, the context part of the formula would be 8K × 0.05 GB per 1K = 0.4 GB. Together with the 4 GB system reserve, that is 4.4 GB on top of Nano's footprint, which the sheet doesn't give.

(For Inkling 2 Mini at 8K context, the figure would be 20 + 4 + 0.4 = 24.4 GB. This is a different model from the one asked about. Also, R4 can't be checked because the sheet gives no maximum context length.)

Time: 4 s

Run time: 27 s

# claude factsheet test, 2026-11-29 17:58

Model: claude-sonnet-5-5, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**
- The model has 24 layers in four blocks of six layers each.
- The first and last blocks each run once, so they contribute 6 + 6 = 12 layer passes.
- The two middle blocks (blocks 2 and 3) each run three times, so they contribute 2 × 6 × 3 = 36 layer passes.
- Total: 12 + 36 = 48.

**Answer:** One token passes through 48 layers in total, counting the repeated passes through the looped blocks. Only 24 of those layers are distinct, because blocks 2 and 3 share weights across their three passes.

Time: 3 s

## Q2. What is Inkling 2 Mini's thinking share?

Working:

- R5: thinking share = active parameters / total parameters, as a whole-number percentage.
- The sheet gives 3.4B active and 26.4B total for Inkling 2 Mini.
- R6 says "activated" means "active" for every model except Inkling 2 Mini. The table's 5.4B for Inkling 2 Mini is therefore weight activations per token (counting looping), not active parameters. The active figure to use is 3.4B.
- 3.4 / 26.4 = 0.1288, which is about 12.88%, so 13% when rounded.

**Thinking share ≈ 13%**

Time: 3 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

Rule R5: thinking share = active parameters / total parameters. R6 says "activated" means "active" for every model except Inkling 2 Mini. For Inkling 2 Mini, the table's 5.4B is weight activations per token that count looping, while the active parameter count is 3.4B (from the model section).

Working:
- Inkling 2 Mini: active = 3.4, total = 26.4, so 3.4/26.4 = 12.88%, which rounds to 13%.
- Gemma 4 31B: 30.7/30.7 = 100%.
- Muse Glimmer: 30/30 = 100%.
- Qwen3.8-27B: 27/27 = 100%.
- Nemotron 3.5 Super VL: 12.0/124.5 = 9.64%, which rounds to 10%.

**Answer: Nemotron 3.5 Super VL, at about 10%.** Inkling 2 Mini is next at 13%, using its 3.4B active parameters. Even with the table's 5.4B figure (20%), Nemotron would still be lowest.

Time: 3 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
- Footprint: about 20 GB (sheet).
- R1/R3: required RAM = 20 + 4 + context memory.
- Available for context on a 32 GB machine: 32 − 20 − 4 = 8 GB.
- R2: 8 GB ÷ 0.05 GB per 1K tokens = 160K tokens.
- R4 limit: the sheet gives no maximum context length for Inkling 2 Mini.

Answer: By R1–R3, memory allows up to about 160K tokens (8 GB ÷ 0.05 GB per 1K). However, the sheet does not state the model's maximum context length, so I can't confirm that 160K is allowed under R4. The memory-based ceiling is 160K tokens, but the final answer is not in the sheet if the model's own cap is lower.

Also note the footprint is given as "about 20 GB", so 160K is approximate.

Time: 4 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**Answer: No.** Based on the sheet, it can't run through Ollama at launch.

**Working:**
- The Ollama v0.40.17 release notes say inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in an upcoming release.
- A Windows laptop is a PC, not Apple silicon, so it isn't supported at launch.
- The sheet says it runs on Macs with at least 32 GB RAM, so the 32 GB is not the problem.
- The memory check under R3 is also satisfied for small contexts. The footprint is 20 GB, plus 4 GB for the system, which gives 24 GB, plus context memory at 0.05 GB per 1K tokens. 32 GB would cover up to about 160K tokens of context (8 GB ÷ 0.05 GB per 1K). The sheet gives no maximum context length, so that limit is not in the sheet.

The blocker is the platform, not the RAM.

Time: 3 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**Working:**
- SWE-bench Verified: Inkling 2 Mini 79.2% − Qwen3.8-27B 77.8% = +1.4 points
- Terminal Bench v2.1: Inkling 2 Mini 71.6% − Qwen3.8-27B 73.0% = −1.4 points

**Answer:**
- On SWE-bench Verified, Inkling 2 Mini leads Qwen3.8-27B by 1.4 points.
- On Terminal Bench v2.1, it trails Qwen3.8-27B by 1.4 points.

Time: 2 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Working:**
- The benchmark table gives Inkling 2 Mini 33.4% on ComplexConstraints v1.1 and Qwen3.8-27B 30.1%.
- 33.4 > 30.1, so on the table Inkling 2 Mini scores higher.
- The Limitations section says Inkling 2 Mini is "behind Qwen3.8-27B on both" MultiChallenge and ComplexConstraints v1.1. That contradicts the table for ComplexConstraints.

**Answer:** The sheet contradicts itself, so I can't give a firm yes or no.

- The table shows Inkling 2 Mini ahead, 33.4% vs 30.1%.
- The Limitations text says it is behind Qwen3.8-27B on ComplexConstraints v1.1.

If the table figures are correct, then yes, by 3.3 percentage points. The sheet doesn't say which source is right. The Limitations claim may be an error, since the table also shows Muse Glimmer (35.6%) ahead of Inkling 2 Mini, but Qwen3.8-27B is not ahead of it.

Time: 4 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Answer: not in the sheet.**

Working:
- The sheet lists the family as Inkling, Inkling 2 Small, and Inkling 2 Mini. It never mentions an "Inkling 2 Nano", so there is no memory footprint for that model.
- R3 requires the model's memory footprint (plus 4 GB and context memory). Without the footprint, the total can't be computed.
- For reference, the context part would be 8 × 0.05 = 0.4 GB, and the system reserve is 4 GB. The sheet doesn't give a maximum context length either, so R4 can't be checked.

For Inkling 2 Mini (not what was asked), the calculation would be 20 + 4 + 0.4 = 24.4 GB.

Time: 3 s

Run time: 26 s

