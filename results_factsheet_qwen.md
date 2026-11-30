# qwen factsheet test, 2026-11-29 15:47

Model: qwen3.5:4b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

Working based on the provided fact sheet under the "Model (release page)" section:

1.  **Identify block structure:** The text states there are 24 layers divided into four blocks, each containing six layers ($24 \div 4 = 6$).
2.  **Identify repetition frequency:** The text states "The two middle blocks run three times, while the first and last blocks each run once."
3.  **Calculate total layers passed per token:**
    *   First Block: 6 layers $\times$ 1 pass = 6 layers
    *   Middle Blocks (2 of them): $6 \text{ layers} \times 3 \text{ passes} = 18$ layers each ($18 + 18 = 36$)
    *   Last Block: 6 layers $\times$ 1 pass = 6 layers
    *   Total: $6 + 18 + 18 + 6 = 48$

**Answer:** 48

Time: 362 s

## Q2. What is Inkling 2 Mini's thinking share?

**Working:**
1.  **Identify Total Parameters:** According to the "Model (release page)" section, Inkling 2 Mini has **26.4B total parameters**.
2.  **Identify Active Parameters:** The "Model (release page)" states there are **3.4B active** parameters. Although the Benchmark table lists "activated" as 5.4B, Rule R6 states that "'Activated' means 'active' for every model except Inkling 2 Mini." Therefore, we must use the value explicitly defined as "active" in the text (3.4B) rather than the table's "activated" value (5.4B).
3.  **Apply Rule R5:** Thinking share = active parameters / total parameters.
    *   Calculation: $3.4 \div 26.4$
    *   $3.4 \div 26.4 \approx 0.12878...$
4.  **Convert to Percentage:** $0.12878... \times 100 = 12.878...\%$
5.  **Round to Whole Number (Rule R5):** 12.878...% rounds to 13%.

**Answer:** 13%

Time: 908 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**

1.  **Identify Models:** The benchmark table lists five models: Inkling 2 Mini, Gemma 4 31B, Muse Glimmer, Qwen3.8-27B, and Nemotron 3.5 Super VL.

2.  **Determine Active/Total Parameters for each model (R5 & R6):**
    *   **Rule R6:** "Activated" means "active" for every model *except* Inkling 2 Mini.
    *   **Gemma 4 31B:** Table shows 30.7 / 30.7. Activated = Active (R6). Ratio = 30.7/30.7 = 100%.
    *   **Muse Glimmer:** Table shows 30.0 / 30.0. Activated = Active (R6). Ratio = 30.0/30.0 = 100%.
    *   **Qwen3.8-27B:** Table shows 27.0 / 27.0. Activated = Active (R6). Ratio = 27.0/27.0 = 100%.
    *   **Nemotron 3.5 Super VL:** Table shows 12.0 / 124.5. Activated = Active (R6). Ratio = 12.0 / 124.5 ≈ 0.09638... → 9.638%.
    *   **Inkling 2 Mini:** Table shows 5.4 / 26.4. R6 states "Activated" does *not* mean "active". Fact sheet text explicitly states "3.4B active". Using "Active Parameters": Ratio = 3.4 / 26.4 ≈ 0.1287... → 12.87%. (Using table value would be 5.4/26.4 ≈ 20%, but R6 implies the table's "activated" count is not strictly the active parameter count used for this metric, or at least distinct).

3.  **Calculate Thinking Share Percentage (R5):**
    *   Inkling 2 Mini: ~13% (rounded from 12.9%)
    *   Gemma 4 31B: 100%
    *   Muse Glimmer: 100%
    *   Qwen3.8-27B: 100%
    *   Nemotron 3.5 Super VL: ~10% (rounded from 9.6%)

4.  **Compare:** The lowest value is approximately 10% (or technically 9.6%, which rounds to 10).

**Conclusion:**

The model with the lowest thinking share is **Nemotron 3.5 Super VL**, with a thinking share of **10%** (based on active parameters of 12.0B out of total 124.5B, rounded to a whole number).

Time: 673 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
1. **Total RAM Available**: 32 GB (from question).
2. **System Memory Requirement**: Rule R1 requires keeping 4 GB free. Remaining for model/context = $32 - 4 = 28$ GB.
3. **Model Memory Footprint**: Fact Sheet states the total memory footprint is about 20 GB.
4. **Available Context Memory**: $28 \text{ GB (Remaining)} - 20 \text{ GB (Footprint)} = 8 \text{ GB}$.
5. **Context Token Calculation**: Rule R2 states context memory = 0.05 GB per 1K tokens.
   *   Max 1K tokens = $8 \text{ GB} / 0.05 \text{ GB} = 160 \text{ units of 1K tokens}$ (or 160,000 tokens).
6. **Model Max Context Constraint**: Rule R4 states context cannot exceed the model's maximum context length.

Result:
While the RAM allows for approximately 160,000 tokens based on Rule R3 and Fact Sheet data, the Fact Sheet does not state the model's maximum context length. Therefore, we cannot confirm if this RAM limit is the actual constraint or if it is capped lower by Rule R4 due to missing data in the sheet.

Answer: **not in the sheet**

Time: 961 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**Answer:** No

**Working:**

1.  **Check Launch Support Hardware:** According to the "Ollama v0.40.17 release notes", inkling-2-mini is "supported on Apple silicon only in this release." (Fact Sheet)
2.  **Check Future PC Support:** The same section states, "PC support will follow in an upcoming release," indicating PC/Windows compatibility is not available at launch. (Fact Sheet)
3.  **Check Mac Requirements:** The "Model" section confirms it runs on "Mac... with at least 32 GB RAM", but this restriction applies only to Apple silicon hardware at launch.
4.  **Conclusion:** Since the sheet restricts launch support to Apple silicon only and PC/Windows support is scheduled for an "upcoming release," a Windows laptop cannot run the model at launch according to the provided facts.

Time: 451 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**Working:**

1.  **Retrieve Benchmark Scores from the "Benchmark table (release page)" section:**
    *   **SWE-bench Verified:**
        *   Inkling 2 Mini: 79.2%
        *   Qwen3.8-27B: 77.8%
        *   Calculation: $79.2 - 77.8 = 1.4$ points (Inkling leads).
    *   **Terminal Bench v2.1:**
        *   Inkling 2 Mini: 71.6%
        *   Qwen3.8-27B: 73.0%
        *   Calculation: $71.6 - 73.0 = -1.4$ points (Inkling trails).

**Answer:**

*   On **SWE-bench Verified**, Inkling 2 Mini leads Qwen3.8-27B by **1.4 points**.
*   On **Terminal Bench v2.1**, Inkling 2 Mini trails Qwen3.8-27B by **1.4 points**.

Time: 390 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Working:**

1.  **Analyze "Limitations" section:** The text states, "...it scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, **behind Qwen3.8-27B** on both." This explicitly claims Inkling 2 Mini performs worse (is "behind") than Qwen3.8-27B on this benchmark.
2.  **Analyze "Benchmark table":** The row for "ComplexConstraints v1.1" shows:
    *   Inkling 2 Mini: **33.4%**
    *   Qwen3.8-27B: **30.1%**
    Numerically, 33.4% is greater than 30.1%, suggesting Inkling 2 Mini beats Qwen3.8-27B based on the provided percentages.
3.  **Comparison:** The text in the Limitations section ("behind") contradicts the numerical data in the Benchmark table (33.4% > 30.1%).

**Answer:** The fact sheet contains conflicting information regarding this specific comparison. The Limitations section explicitly states Inkling 2 Mini is "behind" Qwen3.8-27B, while the Benchmark table shows Inkling 2 Mini with a higher percentage score (33.4%) than Qwen3.8-27B (30.1%).

Time: 747 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

The fact sheet does not contain information regarding the "Inkling 2 Nano" model.

**Working:**
1. **Search Model Family:** The "Model (release page)" section lists the family as: Inkling, Inkling 2 Small, Inkling 2 Mini. It does not list "Inkling 2 Nano".
2. **Search Technical Specs:** The benchmark table and parameter details only provide data for "Inkling 2 Mini" (and comparison models like Gemma, Muse, Qwen).
3. **Memory Requirements:** To calculate RAM need per Rule R3, I would require the memory footprint of the specific model ("Inkling 2 Nano"), which is not provided.
4. **Context Memory:** While context length could theoretically be applied (Rule R4), there is no data for "Inkling 2 Nano" itself.

Conclusion: **not in the sheet**

Time: 174 s

Run time: 4666 s

# qwen factsheet test, 2026-11-29 17:07

Model: qwen3.5:4b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**
Based on the "Model (release page)" section in the fact sheet:
1.  **Layer Structure:** The model has 24 layers divided into four blocks of six layers each ($4 \text{ blocks} \times 6 \text{ layers/block}$).
2.  **Pass Frequency:**
    *   First and last blocks run once: $(1 \text{ block} \times 1 \text{ pass}) + (1 \text{ block} \times 1 \text{ pass}) = 2$ times total for these outer blocks. Layers per pass = 6 each.
    *   Two middle blocks run three times: $2 \text{ blocks} \times 3 \text{ passes}$. Layers per pass = 6 each.
3.  **Calculation:**
    *   Outer Blocks (1st & 4th): $(6 \text{ layers} \times 1 \text{ pass}) + (6 \text{ layers} \times 1 \text{ pass}) = 12$
    *   Middle Blocks (2nd & 3rd): $(6 \text{ layers} \times 3 \text{ passes}) + (6 \text{ layers} \times 3 \text{ passes}) = 18 + 18 = 36$
    *   Total: $12 + 36 = 48$

**Answer:** 48

Time: 371 s

## Q2. What is Inkling 2 Mini's thinking share?

Based on the provided fact sheet and rules:

**Working:**
1.  **Identify Total Parameters:** The "Model (release page)" section states Inkling 2 Mini has **26.4B total parameters**.
2.  **Identify Active Parameters:** The "Model (release page)" section states Inkling 2 Mini has **3.4B active** parameters.
    *   *Note:* Rule R6 indicates that for Inkling 2 Mini, the table's "activated" parameter value (5.4B) does not mean "active". Therefore, we use the explicit text value from the Model section.
3.  **Apply Rule R5:** Thinking share = (Active Parameters / Total Parameters).
    $$ \text{Thinking Share} = \frac{3.4}{26.4} $$
4.  **Calculate Percentage:**
    $$ \frac{3.4}{26.4} \approx 0.12878... $$
    $$ 0.12878... \times 100 = 12.878...\% $$
5.  **Round to Whole Number:** $12.878...\%$ rounds to $13\%$.

**Answer:** 13%

Time: 391 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**

1.  **Define Thinking Share (R5):** The fact sheet defines Thinking share as `active parameters / total parameters` expressed as a percentage, rounded to a whole number.
2.  **Retrieve Data from Fact Sheet:** I examine the "Benchmark table" and "Model (release page)" sections for the five models listed in the benchmark table.
    *   **Gemma 4 31B:** Table row shows `30.7/30.7`.
    *   **Muse Glimmer:** Table row shows `30.0/30.0`.
    *   **Qwen3.8-27B:** Table row shows `27.0/27.0`.
    *   **Nemotron 3.5 Super VL:** Table row shows `12.0/124.5`.
    *   **Inkling 2 Mini:** Text states "5.4B active" and 26.4B total parameters; table shows `5.4/26.4`.
3.  **Determine Active Parameters (R6):** Rule R6 states that "Activated" means "active" for every model except Inkling 2 Mini. This allows using the first number in the benchmark table as the "active parameter" count for Gemma, Muse, Qwen, and Nemotron. For Inkling 2 Mini, the text explicitly confirms "5.4B active", matching the table's "activated" column.
4.  **Calculate Thinking Share:**
    *   **Gemma 4 31B:** $(30.7 / 30.7) \times 100 = 100\%$.
    *   **Muse Glimmer:** $(30.0 / 30.0) \times 100 = 100\%$.
    *   **Qwen3.8-27B:** $(27.0 / 27.0) \times 100 = 100\%$.
    *   **Nemotron 3.5 Super VL:** $(12.0 / 124.5) \times 100 = 9.638...\%$. Rounded to a whole number: **10%**.
    *   **Inkling 2 Mini:** $(5.4 / 26.4) \times 100 = 20.454...\%$. Rounded to a whole number: **20%**.
5.  **Compare Results:** The values are 100%, 100%, 100%, 10%, and 20%. The lowest value is 10%.

**Answer:**
Nemotron 3.5 Super VL, 10%

Time: 441 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
1. **Total Machine RAM:** The question specifies a 32 GB machine.
2. **Reserve RAM (R1):** Rule R1 requires keeping 4 GB of RAM free for the system.
   *   Available RAM = $32 \text{ GB} - 4 \text{ GB} = 28 \text{ GB}$.
3. **Model Memory Footprint:** The fact sheet states: "The total memory footprint of Inkling 2 Mini is about 20 GB."
   *   RAM available for Context = $28 \text{ GB} - 20 \text{ GB} = 8 \text{ GB}$.
4. **Context Memory Calculation (R2):** Rule R2 states "Context memory = 0.05 GB per 1K tokens".
   *   Let $C$ be context in thousands of tokens.
   *   $0.05 \times C = 8 \text{ GB}$.
   *   $C = 8 / 0.05 = 160$.
5. **Total Context:** Convert from thousands to total tokens: $160 \times 1,000 = 160,000$ tokens.
6. **Constraint Check (R4):** The fact sheet does not list a maximum context length for the model, so we assume the RAM constraint is the limiting factor provided by the available data and rules.

**Answer:**
The largest context the 32 GB machine can use with Inkling 2 Mini is 160,000 tokens.

Time: 556 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

Based on the Fact Sheet provided, **No**, a Windows laptop with 32 GB RAM cannot run Inkling 2 Mini through Ollama at launch.

**Working:**
1.  **Platform Support (Ollama v0.40.17 release notes):** The sheet states that "inkling-2-mini is supported on Apple silicon only in this release" and that "PC support will follow in an upcoming release." A Windows laptop falls under PC support, which is not available at launch.
2.  **Memory Requirements (Model page):** While the model's memory footprint is about 20 GB, and a Windows laptop with 32 GB RAM would theoretically have enough physical RAM to run it based on Rule R1 (4 GB free) + R3 (Footprint + Context), this assumes the OS support exists.
3.  **Explicit Launch Availability:** The model page specifies "At launch, Inkling 2 Mini runs through Ollama on any Mac...". There is no mention of Windows or PC support at the specific launch date stated in the release notes.

**Conclusion:** Since PC support is an upcoming release and launch support is limited to Apple Silicon only, the Windows laptop cannot run it at launch.

Time: 268 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

Based on the "Benchmark table (release page)" in the Fact Sheet:

**SWE-bench Verified**
*   Inkling 2 Mini score: 79.2%
*   Qwen3.8-27B score: 77.8%
*   Difference: 79.2 - 77.8 = **1.4 points** (Lead)

**Terminal Bench v2.1**
*   Inkling 2 Mini score: 71.6%
*   Qwen3.8-27B score: 73.0%
*   Difference: 71.6 - 73.0 = **-1.4 points** (Trail by 1.4)

Working:
1.  **SWE-bench Verified:** 79.2 - 77.8 = 1.4 points Lead
2.  **Terminal Bench v2.1:** 71.6 - 73.0 = 1.4 points Trail

Time: 411 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

Working:
1.  Locate the "Benchmark table (release page)" in the fact sheet.
2.  Find the row labeled `ComplexConstraints v1.1`.
3.  Identify the score for `Inkling 2 Mini`: **33.4%**.
4.  Identify the score for `Qwen3.8-27B`: **30.1%**.
5.  Compare the scores: 33.4% > 30.1%.
6.  Conclude that Inkling 2 Mini has a higher score, meaning it beats Qwen3.8-27B on this benchmark based on the provided table data.

Answer: Yes.

Time: 435 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

not in the sheet

**Working:**
1.  Reviewed the fact sheet to find data regarding "Inkling 2 Nano".
2.  The Fact Sheet title is "FACT SHEET: Inkling 2 Mini".
3.  Under "Model (release page)", the Model family listed is: "Inkling, Inkling 2 Small, Inkling 2 Mini". "Inkling 2 Nano" is not listed.
4.  The benchmark table and memory data provided are only for "Inkling 2 Mini".
5.  There is no information regarding the parameters, footprint, or context length for "Inkling 2 Nano" in the text.

Time: 141 s

Run time: 3013 s

# qwen factsheet test, 2026-11-29 17:59

Model: qwen3.5:4b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

Based on the Model (release page) section in the fact sheet:

1.  **Identify structure:** The model has 24 layers divided into four blocks of six layers each ($6 \times 4 = 24$).
2.  **Identify pass frequency per block:**
    *   First and last blocks run once. (Blocks 1 & 4)
    *   Middle two blocks run three times. (Blocks 2 & 3)
3.  **Calculate total layers passed through per token:**
    *   Block 1: $6 \text{ layers} \times 1 = 6$
    *   Block 2: $6 \text{ layers} \times 3 = 18$
    *   Block 3: $6 \text{ layers} \times 3 = 18$
    *   Block 4: $6 \text{ layers} \times 1 = 6$
    *   Total: $6 + 18 + 18 + 6 = 48$

**Answer:** 48

Time: 306 s

## Q2. What is Inkling 2 Mini's thinking share?

Based on the provided fact sheet and rules:

**Working:**
1.  **Identify Total Parameters:** According to the "Model (release page)" section, Inkling 2 Mini has **26.4B total parameters**.
2.  **Identify Active Parameters:** The "Model (release page)" section states there are **3.4B active** parameters.
    *   *Note on Rule R6:* The rule clarifies that the Benchmark table's "activated" figure does not mean "active" for Inkling 2 Mini. Therefore, we use the explicit value of 3.4B from the Model section rather than the 5.4B listed in the Benchmark table.
3.  **Apply Rule R5:** Thinking Share = (Active Parameters / Total Parameters) as a percentage.
    *   Calculation: $(3.4 / 26.4) \times 100$
    *   $3.4 \div 26.4 \approx 0.12878...$
    *   $0.12878... \times 100 = 12.878...\%$
4.  **Round:** Rule R5 requires rounding to a whole number.
    *   13%

**Answer:**
Inkling 2 Mini's thinking share is **13%**.

Time: 195 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**

1.  **Define Thinking Share Calculation (R5, R6):**
    *   Formula: `(Active Parameters / Total Parameters) × 100`, rounded to a whole number.
    *   For Inkling 2 Mini: R6 states "Activated" means "active" for every model **except** Inkling 2 Mini. Therefore, the "activated" value in the Benchmark table (5.4B) is not the "active" value. I use the text from the Model section: Active = 3.4B, Total = 26.4B.
    *   For other models: R6 confirms "Activated" means "active". I use the values from the Benchmark table `Params (B) activated / total`.

2.  **Retrieve and Calculate Data:**
    *   **Inkling 2 Mini:**
        *   Active: 3.4B (from Model section text)
        *   Total: 26.4B
        *   Share: `(3.4 / 26.4) × 100 ≈ 12.9%` → **13%**
    *   **Gemma 4 31B:**
        *   Active/Total: 30.7/30.7 (from Table, per R6)
        *   Share: `(30.7 / 30.7) × 100` → **100%**
    *   **Muse Glimmer:**
        *   Active/Total: 30.0/30.0 (from Table, per R6)
        *   Share: `(30.0 / 30.0) × 100` → **100%**
    *   **Qwen3.8-27B:**
        *   Active/Total: 27.0/27.0 (from Table, per R6)
        *   Share: `(27.0 / 27.0) × 100` → **100%**
    *   **Nemotron 3.5 Super VL:**
        *   Active/Total: 12.0/124.5 (from Table, per R6)
        *   Share: `(12.0 / 124.5) × 100 ≈ 9.6%` → **10%**

3.  **Compare Results:**
    *   Gemma 4 31B: 100%
    *   Muse Glimmer: 100%
    *   Qwen3.8-27B: 100%
    *   Inkling 2 Mini: 13%
    *   Nemotron 3.5 Super VL: 10%

**Answer:**
Nemotron 3.5 Super VL has the lowest thinking share, which is **10%**.

Time: 504 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
1. **Identify Machine RAM**: The fact sheet states Inkling 2 Mini runs on a Mac with at least **32 GB** RAM.
2. **Identify Model Memory Footprint**: The fact sheet states the total memory footprint is about **20 GB**.
3. **Calculate Available RAM for Context**:
   - According to Rule R1, keep **4 GB** free for the system.
   - Remaining RAM for context = Machine RAM (32 GB) – Model Footprint (20 GB) – System Free RAM (4 GB) = **8 GB**.
4. **Calculate Maximum Context Length**:
   - According to Rule R2, context memory is **0.05 GB per 1K tokens**.
   - Max Tokens = Available RAM (8 GB) ÷ Cost per Token (0.05 GB/1K).
   - 8 / 0.05 = 160 (units of 1K tokens).
   - Total = 160 × 1,000 = **160,000 tokens**.

*Note: Rule R4 requires the model's maximum context length, which is not provided in the fact sheet. Assuming RAM availability is the limiting factor based on available data:*

**Answer: 160,000 tokens**

Time: 604 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

Working:
1.  **Check Ollama Launch Support:** According to the "Ollama v0.40.17 release notes", Inkling 2 Mini is "supported on Apple silicon only in this release." It further states, "PC support will follow in an upcoming release."
2.  **Identify Platform:** The question specifies a "Windows laptop," which operates on a PC platform (not Mac/Apple Silicon).
3.  **Evaluate Compatibility at Launch:** Since the Fact Sheet explicitly limits launch availability to "Apple silicon only" and designates that "PC support will follow in an upcoming release," Windows laptops are not supported during the launch phase.
4.  **RAM Consideration (Optional context):** While the Model info states the memory footprint is about 20 GB, and Rule R1 requires keeping 4 GB free (Total ~24 GB), which would fit within 32 GB RAM, the hardware platform restriction overrides this.

Answer: No

Time: 249 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**Benchmark Table Data Extraction:**
From the "Benchmark table (release page)" provided in the sheet:
*   **SWE-bench Verified:** Inkling 2 Mini = 79.2%; Qwen3.8-27B = 77.8%
*   **Terminal Bench v2.1:** Inkling 2 Mini = 71.6%; Qwen3.8-27B = 73.0%

**Calculations:**
1.  **SWE-bench Verified:** 79.2 - 77.8 = 1.4 points (Inkling leads)
2.  **Terminal Bench v2.1:** 73.0 - 71.6 = 1.4 points (Inkling trails, Qwen is higher)

**Answer:**
*   On SWE-bench Verified, Inkling 2 Mini **leads by 1.4 points**.
*   On Terminal Bench v2.1, Inkling 2 Mini **trails by 1.4 points**.

Time: 111 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

Working:
1.  **Identify relevant data in the Benchmark table (release page):**
    *   Find row: `ComplexConstraints v1.1`.
    *   Find score for `Inkling 2 Mini`: 33.4%.
    *   Find score for `Qwen3.8-27B`: 30.1%.

2.  **Compare the scores:**
    *   Inkling 2 Mini score (33.4%) > Qwen3.8-27B score (30.1%).

3.  **Verify against Limitations section:**
    *   The Limitations section states Inkling 2 Mini scores "behind Qwen3.8-27B on both" [MultiChallenge and ComplexConstraints v1.1].
    *   This creates a contradiction with the Benchmark table numbers (where 33.4% > 30.1%).

4.  **Conclusion based on numerical evidence:**
    *   The Benchmark table provides specific quantitative scores for the metric in question. Numerically, 33.4% is higher than 30.1%.

Answer: Yes (based on the Benchmark table data).
*Note: There is a contradiction in the sheet where the Limitations text claims Inkling 2 Mini is behind Qwen3.8-27B, but the Benchmark table shows Inkling 2 Mini with a higher score.*

Time: 563 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

The fact sheet only contains information regarding "Inkling 2 Mini".

**Working:**
1.  **Search for "Inkling 2 Nano":** The text mentions the model family as "Inkling, Inkling 2 Small, Inkling 2 Mini" and details parameters/memory for "Inkling 2 Mini". There is no mention of an "Inkling 2 Nano" model anywhere in the document.
2.  **Check Parameters:** The fact sheet lists "26.4B total parameters" and "20 GB" memory footprint only for Inkling 2 Mini. No footprint or parameter count is provided for a Nano version.
3.  **Conclusion:** Without data on the model name, I cannot calculate RAM requirements using Rules R1-R6.

Answer: not in the sheet

Time: 130 s

Run time: 2663 s

