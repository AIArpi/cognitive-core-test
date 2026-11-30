# gpt factsheet test, 2026-11-29 15:47

Model: gpt-6.1-terra, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

One token passes through **48 layers** in total: 6 × (1 + 3 + 3 + 1) = 48.

Time: 4 s

## Q2. What is Inkling 2 Mini's thinking share?

Thinking share = 3.4B active ÷ 26.4B total × 100 ≈ **13%**.

Time: 4 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Nemotron 3.5 Super VL** has the lowest thinking share: **10%**.

Working: 12.0 ÷ 124.5 × 100 ≈ 9.6%, rounded to 10%. Inkling 2 Mini’s share is 3.4 ÷ 26.4 ≈ 13%; the other three are 100%.

Time: 4 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

**Not in the sheet:** the model’s maximum context length is not given.

By the RAM rules, a 32 GB machine has about 32 − 20 − 4 = 8 GB for context, allowing **about 160K tokens** (8 ÷ 0.05). The usable maximum could be lower if the model’s context limit is lower.

Time: 4 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.** At launch, Ollama supports Inkling 2 Mini only on Apple silicon; PC support is planned for a later release.

The laptop’s 32 GB RAM exceeds the 24 GB needed for the model and system reserve (20 + 4 GB), before accounting for context memory. But RAM alone does not make Windows supported at launch.

Time: 5 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- **SWE-bench Verified:** Inkling leads by **1.4 percentage points** (79.2% − 77.8%).
- **Terminal Bench v2.1:** Inkling trails by **1.4 percentage points** (71.6% − 73.0%).

Time: 4 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**The benchmark table says yes:** Inkling 2 Mini scores 33.4% versus Qwen3.8-27B’s 30.1%, a lead of 3.3 percentage points.

However, the limitations text says Inkling is behind Qwen on this benchmark, contradicting the table.

Time: 4 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

At 8K context, R3 requires the model’s memory footprint + 4 GB + (8 × 0.05 GB), or **footprint + 4.4 GB**.

Inkling 2 Nano’s footprint and maximum context length are **not in the sheet**, so the required RAM cannot be determined.

Time: 3 s

Run time: 31 s

# gpt factsheet test, 2026-11-29 17:06

Model: gpt-6.1-terra, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

One token passes through **48 layers in total**: the first and last blocks contribute 6 + 6 layers, and the two middle blocks contribute (6 + 6) × 3 = 36 layers.

Time: 5 s

## Q2. What is Inkling 2 Mini's thinking share?

**13%.** Using R5: 3.4B active ÷ 26.4B total × 100 ≈ 12.9%, rounded to 13%.

Time: 5 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Nemotron 3.5 Super VL**, at **10%**.

Working: \(12.0 \div 124.5 \times 100 \approx 9.6\%\), rounded to 10%. Inkling 2 Mini’s share is \(3.4 \div 26.4 \approx 13\%\); the other three models are at 100%.

Time: 4 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

A 32 GB machine has enough RAM for **approximately 160K tokens** under the test rules:

- Context memory available: 32 − 20 − 4 = 8 GB
- 8 ÷ 0.05 = 160 thousand tokens

However, the model’s maximum context length is **not in the sheet**, so the largest usable context cannot be determined.

Time: 4 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.** At launch, Ollama v0.40.17 supports Inkling 2 Mini on Apple silicon only; PC support is planned for a later release.

The RAM requirement before context memory is about 20 + 4 = 24 GB, but the Windows laptop is not supported at launch.

Time: 5 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- **SWE-bench Verified:** Inkling 2 Mini leads by **1.4 percentage points** (79.2% − 77.8%).
- **Terminal Bench v2.1:** Inkling 2 Mini trails by **1.4 percentage points** (73.0% − 71.6%).

Time: 3 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes, according to the benchmark table:** Inkling 2 Mini scores 33.4%, versus Qwen3.8-27B’s 30.1%—a lead of 3.3 percentage points.

The limitations section contradicts the table, saying Inkling 2 Mini is behind Qwen on this benchmark.

Time: 3 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.** The sheet gives the memory footprint for Inkling 2 Mini, not Inkling 2 Nano, so the RAM requirement for Nano cannot be calculated.

Time: 3 s

Run time: 33 s

# gpt factsheet test, 2026-11-29 17:58

Model: gpt-6.1-terra, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**48 layers** in total: 6 layers × (1 + 3 + 3 + 1 passes) = 48.

Time: 4 s

## Q2. What is Inkling 2 Mini's thinking share?

**13%**. Using the active parameter count: 3.4B ÷ 26.4B × 100 ≈ 12.9%, rounded to a whole number.

Time: 3 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Nemotron 3.5 Super VL**, at **10%**.

Its thinking share is 12.0 ÷ 124.5 × 100 ≈ 10%. Inkling 2 Mini’s is 3.4 ÷ 26.4 × 100 ≈ 13%; the other three models are each 100%.

Time: 3 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

The largest context is **not in the sheet** because the model’s maximum context length isn’t given.

By the RAM rules, a 32 GB machine has about 32 − 20 − 4 = 8 GB for context, allowing about 8 ÷ 0.05 = **160K tokens**. The actual limit could be lower.

Time: 4 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.** The model and system reserve require about 24 GB before context memory (20 + 4), so 32 GB may be sufficient for RAM. But Ollama v0.40.17 supports Inkling 2 Mini only on Apple silicon; PC support is planned for a later release.

Time: 4 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- **SWE-bench Verified:** Inkling 2 Mini leads by **1.4 percentage points** (79.2% − 77.8%).
- **Terminal Bench v2.1:** Inkling 2 Mini trails by **1.4 percentage points** (73.0% − 71.6%).

Time: 5 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Yes, according to the benchmark table:** Inkling 2 Mini scores 33.4%, versus Qwen3.8-27B’s 30.1%—a lead of 3.3 percentage points.

However, the limitations section contradicts the table, saying Inkling 2 Mini is behind Qwen on this benchmark.

Time: 4 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Not in the sheet.** At 8K context, R3 requires the model’s footprint + 4 GB + (8 × 0.05 GB), or footprint + 4.4 GB. Inkling 2 Nano’s footprint and maximum context length are not given.

Time: 4 s

Run time: 31 s

