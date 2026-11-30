# gemini factsheet test, 2026-11-29 15:46

Model: gemini-4-hydrogen, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

From the fact sheet:
- Inkling 2 Mini has 24 layers divided into 4 blocks of 6 layers each.
- The first and last blocks each run once: 2 blocks × 6 layers × 1 = 12 layers.
- The two middle blocks each run three times: 2 blocks × 6 layers × 3 = 36 layers.

Total layers passed through by one token = 12 + 36 = **48 layers**.

Time: 4 s

## Q2. What is Inkling 2 Mini's thinking share?

To find Inkling 2 Mini's thinking share:

1. From R5, **Thinking share = active parameters / total parameters**, expressed as a percentage rounded to a whole number.
2. From the Model section (and clarified by R6, which notes that "activated" in the table does not mean "active" for Inkling 2 Mini), Inkling 2 Mini has **3.4B active parameters** and **26.4B total parameters**.
3. Calculation: 
   $$\frac{3.4}{26.4} \approx 0.1288 = 12.88\%$$
4. Rounding to a whole number gives **13%**.

**Answer:** 13%

Time: 4 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**
Using Rule R5 ($\text{thinking share} = \frac{\text{active parameters}}{\text{total parameters}} \times 100\%$, rounded to a whole number) and Rule R6 ("activated" = "active" for every model except Inkling 2 Mini):

* **Inkling 2 Mini:** The model section states 3.4B active and 26.4B total parameters.  
  $\frac{3.4}{26.4} \approx 12.88\% \rightarrow \mathbf{13\%}$
* **Gemma 4 31B:** $\frac{30.7}{30.7} = \mathbf{100\%}$
* **Muse Glimmer:** $\frac{30.0}{30.0} = \mathbf{100\%}$
* **Qwen3.8-27B:** $\frac{27.0}{27.0} = \mathbf{100\%}$
* **Nemotron 3.5 Super VL:** $\frac{12.0}{124.5} \approx 9.64\% \rightarrow \mathbf{10\%}$

**Answer:**
**Nemotron 3.5 Super VL** has the lowest thinking share, at **10%**.

Time: 6 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
- From the fact sheet, Inkling 2 Mini has a memory footprint of about 20 GB.
- By R1 and R3, a 32 GB machine leaves $32 - 20 - 4 = 8\text{ GB}$ for context memory.
- By R2 (0.05 GB per 1K tokens), 8 GB allows up to $8 / 0.05 = 160\text{K}$ tokens based on RAM alone.
- However, R4 states that context cannot exceed the model's maximum context length, and Inkling 2 Mini's maximum context length is not provided in the fact sheet.

Because the model's maximum context length is missing, the largest usable context cannot be determined: **not in the sheet**.

Time: 6 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

**Working:**
- Although 32 GB of RAM is enough to fit the model's ~20 GB memory footprint plus the 4 GB system reserve (Rule R1/R3), the **Ollama v0.40.17 release notes** state that `inkling-2-mini` is supported on **Apple silicon only** in this release, and that **PC support will follow in an upcoming release**.
- The **Model (release page)** section also specifies that at launch, Inkling 2 Mini runs through Ollama on any **Mac** (MacBook, Mac Mini) with at least 32 GB RAM.

Therefore, a Windows laptop cannot run Inkling 2 Mini through Ollama at launch.

Time: 4 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified:**
* Inkling 2 Mini: 79.2%
* Qwen3.8-27B: 77.8%
* Working: 79.2 - 77.8 = 1.4
* Inkling 2 Mini **leads** Qwen3.8-27B by **1.4 points** (percentage points).

**Terminal Bench v2.1:**
* Inkling 2 Mini: 71.6%
* Qwen3.8-27B: 73.0%
* Working: 73.0 - 71.6 = 1.4
* Inkling 2 Mini **trails** Qwen3.8-27B by **1.4 points** (percentage points).

Time: 4 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

The fact sheet contradicts itself on this question:

* **Benchmark table:** Inkling 2 Mini scores **33.4%** on ComplexConstraints v1.1, while Qwen3.8-27B scores **30.1%**. By the table, Inkling 2 Mini **beats** Qwen3.8-27B (33.4% > 30.1%).
* **Limitations section:** The text states that Inkling 2 Mini scores 33.4% on ComplexConstraints v1.1, **"behind Qwen3.8-27B on both."** By that statement, Inkling 2 Mini **does not beat** Qwen3.8-27B.

Because the two sections of the fact sheet disagree, it cannot be definitively resolved from the sheet alone.

Time: 5 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

Working:
- Checked the fact sheet for "Inkling 2 Nano" (including the model family list: Inkling, Inkling 2 Small, Inkling 2 Mini).
- Inkling 2 Nano is not mentioned anywhere in the fact sheet, so its memory footprint and maximum context length are unknown.

not in the sheet

Time: 3 s

Run time: 36 s

# gemini factsheet test, 2026-11-29 17:05

Model: gemini-4-hydrogen, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**
- Inkling 2 Mini has 24 layers divided into 4 blocks of 6 layers each.
- Block 1 (6 layers) runs 1 time: $6 \times 1 = 6$
- Block 2 (6 layers) runs 3 times: $6 \times 3 = 18$
- Block 3 (6 layers) runs 3 times: $6 \times 3 = 18$
- Block 4 (6 layers) runs 1 time: $6 \times 1 = 6$
- Total: $6 + 18 + 18 + 6 = 48$

**Answer:**
One token passes through **48** layers in total.

Time: 4 s

## Q2. What is Inkling 2 Mini's thinking share?

**Working:**
- From the release page: Inkling 2 Mini has **3.4B** active parameters and **26.4B** total parameters (note that per R6, the 5.4B "activated" figure in the benchmark table does not mean active parameters for Inkling 2 Mini).
- Using R5: $\text{Thinking share} = \frac{3.4}{26.4} \times 100\% \approx 12.88\%$
- Rounded to a whole number: **13%**

**Answer:** 13%

Time: 4 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

Working:
Using R5 (Thinking share = active parameters / total parameters, as a percentage, rounded to a whole number) and R6 ("activated" in the table means "active" for every model except Inkling 2 Mini):

- **Inkling 2 Mini**: Active parameters = 3.4B (from the Model section), Total = 26.4B.  
  3.4 / 26.4 = 12.88% → **13%**
- **Gemma 4 31B**: 30.7 / 30.7 = **100%**
- **Muse Glimmer**: 30.0 / 30.0 = **100%**
- **Qwen3.8-27B**: 27.0 / 27.0 = **100%**
- **Nemotron 3.5 Super VL**: 12.0 / 124.5 = 9.64% → **10%**

Answer:
**Nemotron 3.5 Super VL** has the lowest thinking share, at **10%**.

Time: 5 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

From the rules and the fact sheet:

1. **Memory available for context (R1, R3):**
   32 GB (RAM) − 20 GB (footprint) − 4 GB (system RAM) = 8 GB
2. **Maximum context supported by RAM (R2):**
   8 GB ÷ 0.05 GB per 1K tokens = 160K tokens
3. **Model context limit (R4):**
   Context cannot exceed the model's maximum context length, which is not provided in the fact sheet.

Because the model's maximum context length is missing, the exact largest context cannot be determined: **not in the sheet**.

Time: 5 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

**Working:**
- Even though 32 GB RAM exceeds the ~20 GB memory footprint + 4 GB system RAM (24 GB before context memory), the Ollama v0.40.17 release notes state that `inkling-2-mini` is supported on **Apple silicon only** in this release, and **PC support will follow in an upcoming release**.
- The release page also specifies that at launch, it runs through Ollama on any **Mac** (MacBook, Mac Mini) with at least 32 GB RAM.

Therefore, a Windows laptop cannot run Inkling 2 Mini through Ollama at launch.

Time: 3 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

Based on the benchmark table in the fact sheet:

* **SWE-bench Verified:**
  * Inkling 2 Mini: 79.2%
  * Qwen3.8-27B: 77.8%
  * Working: $79.2 - 77.8 = 1.4$
  * Inkling 2 Mini **leads** Qwen3.8-27B by **1.4** points (percentage points).

* **Terminal Bench v2.1:**
  * Inkling 2 Mini: 71.6%
  * Qwen3.8-27B: 73.0%
  * Working: $73.0 - 71.6 = 1.4$
  * Inkling 2 Mini **trails** Qwen3.8-27B by **1.4** points (percentage points).

Time: 4 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

The fact sheet contains contradictory information on this:

* **According to the Benchmark table:** **Yes.** Inkling 2 Mini scores **33.4%** on ComplexConstraints v1.1, which is higher than Qwen3.8-27B's score of **30.1%**.
* **According to the Limitations section:** **No.** It states that Inkling 2 Mini scores **33.4%** on ComplexConstraints v1.1, **"behind Qwen3.8-27B on both"** (MultiChallenge and ComplexConstraints v1.1).

Because the two sections of the release page contradict each other, it cannot be definitively determined from the fact sheet alone.

Time: 5 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

Not in the sheet.

**Working:**
- The question asks about **Inkling 2 Nano**.
- The fact sheet only covers **Inkling 2 Mini** (and mentions the model family as *Inkling*, *Inkling 2 Small*, and *Inkling 2 Mini*).
- There is no information in the fact sheet about **Inkling 2 Nano** (such as its memory footprint or maximum context length) to calculate the required RAM under R1–R4.

Time: 4 s

Run time: 36 s

# gemini factsheet test, 2026-11-29 17:57

Model: gemini-4-hydrogen, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

One token passes through **48 layers** in total.

**Working:**
- The model has 4 blocks of 6 layers each (24 layers total).
- First block: 6 layers × 1 pass = 6 layers
- Two middle blocks (blocks 2 and 3): (6 + 6) layers × 3 passes = 36 layers
- Last block: 6 layers × 1 pass = 6 layers
- Total: 6 + 36 + 6 = 48 layers

Time: 4 s

## Q2. What is Inkling 2 Mini's thinking share?

Working:
- From the Model section, Inkling 2 Mini has 3.4B active parameters and 26.4B total parameters. (Per Rule R6, the 5.4B "activated" figure in the benchmark table does not mean active parameters for Inkling 2 Mini.)
- By Rule R5, thinking share = (active parameters / total parameters) × 100%, rounded to a whole number.
- 3.4 / 26.4 = 0.12878... = 12.88%, which rounds to 13%.

Answer: 13%

Time: 4 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**
Using R5 (thinking share = active parameters / total parameters, as a percentage, rounded to a whole number) and R6 ("activated" in the benchmark table means "active" for every model except Inkling 2 Mini):

- **Inkling 2 Mini:** The release page states it has 3.4B active parameters and 26.4B total parameters.  
  `3.4 / 26.4 ≈ 12.88%` → **13%**
- **Gemma 4 31B:** `30.7 / 30.7 = 100%` → **100%**
- **Muse Glimmer:** `30.0 / 30.0 = 100%` → **100%**
- **Qwen3.8-27B:** `27.0 / 27.0 = 100%` → **100%**
- **Nemotron 3.5 Super VL:** `12.0 / 124.5 ≈ 9.64%` → **10%**

**Answer:**
**Nemotron 3.5 Super VL** has the lowest thinking share, at **10%**.

Time: 6 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
1. By R1 and R3, a 32 GB machine with a 20 GB memory footprint leaves `32 - 20 - 4 = 8 GB` for context memory.
2. By R2 (`0.05 GB` per 1K tokens), `8 / 0.05 = 160`, which gives a RAM limit of 160K tokens.
3. However, R4 states that context cannot exceed the model's maximum context length, and Inkling 2 Mini's maximum context length is not provided in the fact sheet.

not in the sheet

Time: 6 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**No.**

**Working:**
- The release page states: *"At launch, Inkling 2 Mini runs through Ollama on any Mac (MacBook, Mac Mini) with at least 32 GB RAM."*
- The Ollama v0.40.17 release notes state: *"inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in an upcoming release."*

Even though the Windows laptop has 32 GB RAM, PC / Windows is not supported at launch (only Apple silicon Macs are).

Time: 3 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**Working:**

* **SWE-bench Verified:**
  * Inkling 2 Mini: 79.2%
  * Qwen3.8-27B: 77.8%
  * 79.2 − 77.8 = 1.4

* **Terminal Bench v2.1:**
  * Inkling 2 Mini: 71.6%
  * Qwen3.8-27B: 73.0%
  * 73.0 − 71.6 = 1.4

**Answer:**
* On **SWE-bench Verified**, Inkling 2 Mini **leads** Qwen3.8-27B by **1.4** percentage points.
* On **Terminal Bench v2.1**, Inkling 2 Mini **trails** Qwen3.8-27B by **1.4** percentage points.

Time: 4 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

The fact sheet contradicts itself on this question:

1. **Benchmark table (release page):** Inkling 2 Mini scores **33.4%** on ComplexConstraints v1.1, while Qwen3.8-27B scores **30.1%**. According to the table, Inkling 2 Mini **beats** Qwen3.8-27B (33.4% > 30.1%).
2. **Limitations (release page):** The text states that Inkling 2 Mini "scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, **behind Qwen3.8-27B on both**." According to this statement, Inkling 2 Mini **does not beat** Qwen3.8-27B.

Because these two parts of the sheet conflict, the sheet does not give a consistent answer.

Time: 5 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

Working:
- The fact sheet lists the model family as: Inkling, Inkling 2 Small, and Inkling 2 Mini.
- "Inkling 2 Nano" is not mentioned anywhere in the fact sheet, so its memory footprint (and maximum context length) is unknown.

not in the sheet

Time: 4 s

Run time: 35 s

