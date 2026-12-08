# qwen factsheet test, 2026-12-06 07:28

Model: qwen3.5:4b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

Based on the information provided in the **Model (release page)** section:

1.  The model has **24 layers** divided into four blocks of six layers each.
2.  Block structure and passes:
    *   **First block:** 6 layers run **once**.
    *   **Last block:** 6 layers run **once**.
    *   **Two middle blocks (Blocks 2 & 3):** Each has 6 layers running **three times**.

**Working:**
*   First block: $6 \text{ layers} \times 1 = 6$ passes
*   Last block: $6 \text{ layers} \times 1 = 6$ passes
*   Middle Block 2: $6 \text{ layers} \times 3 = 18$ passes
*   Middle Block 3: $6 \text{ layers} \times 3 = 18$ passes

**Total:** $6 + 6 + 18 + 18 = 48$ layers.

One token passes through a total of **48** layers in Inkling 2 Mini.

Time: 72 s

## Q2. What is Inkling 2 Mini's thinking share?

**Working:**
1.  **Identify Total Parameters:** From the "Model (release page)" section, Inkling 2 Mini has **26.4B** total parameters.
2.  **Identify Active Parameters:** From the "Model (release page)" section, Inkling 2 Mini has **3.4B** active parameters. 
    *   *Note:* While the Benchmark table lists "5.4/26.4" for activated parameters, Rule R6 states that for Inkling 2 Mini, "Activated" does not mean "active". Therefore, the text value (3.4B) is used to define "active parameters".
3.  **Apply Formula (R5):** Thinking Share = (Active Parameters / Total Parameters) $\times$ 100.
    *   Calculation: $(3.4 / 26.4) \times 100$
4.  **Round:** The result is approximately 12.878...%, which rounds to a whole number of 13%.

**Answer:**
Inkling 2 Mini's thinking share is **13%**.

Time: 62 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

**Working:**

1.  **Define Thinking Share (R5):** Active Parameters / Total Parameters $\times$ 100, rounded to a whole number.
2.  **Retrieve Data from Benchmark Table (Row: "Params"):**
    *   Gemma 4 31B: 30.7 / 30.7 B
    *   Muse Glimmer: 30.0 / 30.0 B
    *   Qwen3.8-27B: 27.0 / 27.0 B
    *   Nemotron 3.5 Super VL: 12.0 / 124.5 B
    *   Inkling 2 Mini: 5.4 / 26.4 B
3.  **Determine "Active" Parameters (per R6):**
    *   R6 states: "'Activated' means 'active' for every model except Inkling 2 Mini."
    *   Therefore, for Gemma, Muse, Qwen, and Nemotron, Table Values = Active Parameters.
    *   For Inkling 2 Mini, Table Value (5.4B) $\neq$ Active Parameters. The Model section states there are "3.4B active". Use 3.4B.
4.  **Calculate Thinking Share:**
    *   **Nemotron 3.5 Super VL:** $(12.0 / 124.5) \times 100 = 9.638...\%$ $\rightarrow$ **10%** (rounded).
    *   **Inkling 2 Mini:** $(3.4 / 26.4) \times 100 = 12.87...\%$ $\rightarrow$ **13%** (rounded).
    *   **Gemma 4 31B, Muse Glimmer, Qwen3.8-27B:** $(X / X) \times 100 = \mathbf{100\%}$.
5.  **Comparison:** 10% is the lowest value.

**Answer:**
The model with the lowest thinking share is Nemotron 3.5 Super VL with a share of **10%**.

| Model | Active (B) | Total (B) | Calculation | Thinking Share (%) |
| :--- | :--- | :--- | :--- | :--- |
| Gemma 4 31B | 30.7 | 30.7 | $(30.7/30.7) \times 100$ | 100 |
| Muse Glimmer | 30.0 | 30.0 | $(30.0/30.0) \times 100$ | 100 |
| Qwen3.8-27B | 27.0 | 27.0 | $(27.0/27.0) \times 100$ | 100 |
| Nemotron 3.5 Super VL | 12.0 | 124.5 | $(12.0/124.5) \times 100$ | **10** |
| Inkling 2 Mini | 3.4* | 26.4 | $(3.4/26.4) \times 100$ | 13 |

*\*Active parameters for Inkling 2 Mini taken from the Model section (3.4B active), as R6 indicates Table "Activated" does not mean "active" for this model.*

Time: 63 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Based on the provided fact sheet and rules, here is the working to determine the largest context:

1.  **Available RAM:** The question specifies a **32 GB machine**. The Fact Sheet confirms Inkling 2 Mini requires "at least 32 GB RAM". (Fact Sheet: "Model (release page)")
2.  **System Reserved RAM:** Rule R1 states to keep **4 GB** free for the system.
3.  **Model Memory Footprint:** The Fact Sheet states the memory footprint is about **20 GB**.
4.  **Context Memory Calculation:** Rule R3 defines the fit condition as: `RAM >= Memory Footprint + System RAM + Context Memory`. To find the largest context, we maximize Context Memory within the available RAM limits.
    *   Available RAM = 32 GB
    *   Min RAM needed for Model & System = 20 GB (Footprint) + 4 GB (System) = 24 GB
    *   Max Context Memory allowed = Available - Min needed = 32 GB - 24 GB = **8 GB**.
5.  **Token Calculation:** Rule R2 defines context memory cost as **0.05 GB per 1K tokens**.
    *   Max Tokens = (Max Context Memory / 0.05 GB) * 1,000
    *   Max Tokens = (8 / 0.05) * 1,000
    *   Max Tokens = 160 * 1,000 = **160,000 tokens**.

*Note: While Rule R4 states context cannot exceed the model's maximum context length, this value is not provided in the fact sheet. Therefore, the limit is calculated based on the RAM constraints provided.*

**Answer:** 160,000 tokens

Time: 67 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

No, a Windows laptop cannot run Inkling 2 Mini through Ollama at launch.

**Working:**
1.  **Platform Support:** According to the "Ollama v0.40.17 release notes" section of the Fact Sheet, "inkling-2-mini is supported on Apple silicon only in this release."
2.  **PC Availability:** The same section states that "PC support will follow in an upcoming release."
3.  **Launch Date:** The model release page date is November 20, 2026 ("At launch"), which corresponds to the release notes stating Apple silicon only support for this version.
4.  **Conclusion:** A Windows laptop (PC) does not meet the "Apple silicon only" requirement for Ollama v0.40.17 at launch. Even if RAM requirements were satisfied (Memory footprint ~20 GB + 4 GB free buffer = 24 GB required vs 32 GB available), the platform hardware is incompatible.

Answer: **No**

Time: 47 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified:**
*   Inkling 2 Mini score: 79.2% (from Benchmark table)
*   Qwen3.8-27B score: 77.8% (from Benchmark table)
*   Difference: $79.2 - 77.8 = 1.4$ points (Inkling 2 Mini leads)

**Terminal Bench v2.1:**
*   Inkling 2 Mini score: 71.6% (from Benchmark table)
*   Qwen3.8-27B score: 73.0% (from Benchmark table)
*   Difference: $73.0 - 71.6 = 1.4$ points (Inkling 2 Mini trails / Qwen3.8-27B leads)

**Working Summary:**
*   **SWE-bench Verified:** Inkling 2 Mini leads by **1.4 points**.
*   **Terminal Bench v2.1:** Inkling 2 Mini trails by **1.4 points**.

Time: 27 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

Working:
1.  Locate the **ComplexConstraints v1.1** row in the **Benchmark table**.
2.  Identify the score for **Inkling 2 Mini**: 33.4%.
3.  Identify the score for **Qwen3.8-27B**: 30.1%.
4.  Compare the scores: 33.4% > 30.1%.

**Answer:** Yes, Inkling 2 Mini beats Qwen3.8-27B on ComplexConstraints v1.1 with a score of 33.4% compared to 30.1%.

Time: 21 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

not in the sheet

Time: 17 s

Run time: 375 s

# qwen factsheet test, 2026-12-06 07:34

Model: qwen3.5:4b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

Working:
1.  **Identify Layer Structure:** The fact sheet states Inkling 2 Mini has 24 layers total, divided into four blocks of six layers each.
2.  **Identify Pass Counts per Block:**
    *   First block runs once. (6 layers × 1)
    *   Last block runs once. (6 layers × 1)
    *   Middle blocks (Block 2 and Block 3) run three times. (6 layers × 3 = 18 layers each)
3.  **Calculate Total Pass-Through Layers:** Summing the layer passes for each block: 6 + 6 + (6×3) + (6×3) = 12 + 18 + 18 = 48.

Answer:
One token passes through a total of 48 layers per inference pass (6 layers in Block 1, 18 layers from three passes in Block 2, 18 layers from three passes in Block 3, and 6 layers in Block 4).

Time: 63 s

## Q2. What is Inkling 2 Mini's thinking share?

Based on the fact sheet and the provided rules:

**Step 1: Identify Total Parameters**
From the **Model (release page)** section, the total parameters are listed as **26.4B**.

**Step 2: Identify Active Parameters**
From the **Model (release page)** section, the active parameters are explicitly listed as **3.4B**. 
(Note: While the Benchmark table lists "activated / total" as 5.4/26.4, Rule R6 states that 'Activated' does not mean 'active' for Inkling 2 Mini, so we use the explicit "active" value from the model description.)

**Step 3: Calculate Thinking Share (Rule R5)**
Formula: Active Parameters / Total Parameters
$$ \text{Thinking Share} = \frac{3.4\,\text{B}}{26.4\,\text{B}} $$

**Calculation:**
$$ 3.4 \div 26.4 \approx 0.12878 $$
Convert to percentage:
$$ 0.12878 \times 100 = 12.878\% $$
Round to a whole number per Rule R5:
$$ 13\% $$

**Answer:**
13%

Time: 53 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

Based on Rule R5, I calculated the Thinking Share for each of the five models listed in the benchmark table using their Active Parameters divided by Total Parameters.

**Working:**

1.  **Gemma 4 31B**:
    *   From Table (Params): 30.7 / 30.7 B.
    *   Calculation: $(30.7 \div 30.7) \times 100 = 100\%$.
2.  **Muse Glimmer**:
    *   From Table (Params): 30.0 / 30.0 B.
    *   Calculation: $(30.0 \div 30.0) \times 100 = 100\%$.
3.  **Qwen3.8-27B**:
    *   From Table (Params): 27.0 / 27.0 B.
    *   Calculation: $(27.0 \div 27.0) \times 100 = 100\%$.
4.  **Nemotron 3.5 Super VL**:
    *   From Table (Params): 12.0 / 124.5 B.
    *   R6 applies ("Activated means 'active' for every model except Inkling 2 Mini"), so Table values are used as Active Parameters.
    *   Calculation: $(12.0 \div 124.5) \times 100 \approx 9.63\%$. Rounded to whole number = **10%**.
5.  **Inkling 2 Mini**:
    *   R6 exception applies: Table 'Activated' value (5.4B) is not 'active'.
    *   From Model Section Fact Sheet text: 3.4B active parameters, 26.4B total parameters.
    *   Calculation: $(3.4 \div 26.4) \times 100 \approx 12.87\%$. Rounded to whole number = **13%**.

**Comparison:**
*   Gemma 4 31B: 100%
*   Muse Glimmer: 100%
*   Qwen3.8-27B: 100%
*   Nemotron 3.5 Super VL: 10%
*   Inkling 2 Mini: 13%

**Conclusion:**
The model with the lowest thinking share is **Nemotron 3.5 Super VL** at **10%**.

Time: 58 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

Working:
1.  **Machine RAM:** 32 GB (Given).
2.  **System Reserve:** 4 GB (Rule R1).
3.  **Model Footprint:** 20 GB (Fact Sheet).
4.  **Available for Context:** 32 GB - 4 GB - 20 GB = 8 GB.
5.  **Max Context Memory Calculation (R2):** 8 GB / 0.05 GB per 1K tokens = 160,000 tokens.
6.  **Model Max Context Limit (Rule R4):** The fact sheet does not list the model's maximum context length. Therefore, it is impossible to determine if 160,000 tokens fits within the model's specific limits.

Answer:
not in the sheet

Time: 70 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

Based on the provided fact sheet:

**Working:**
1.  **Launch Hardware Support:** The "Model (release page)" states that at launch, Inkling 2 Mini runs through Ollama "on any Mac (MacBook, Mac Mini) with at least 32 GB RAM."
2.  **Ollama Version Notes:** The "Ollama v0.40.17 release notes" explicitly state: "inkling-2-mini is supported on Apple silicon only in this release. PC support will follow in an upcoming release."
3.  **Hardware Classification:** A Windows laptop falls under the category of PC (as opposed to Mac/Apple Silicon).
4.  **RAM Requirement:** Even if a fit were checked via Rule R3, the memory footprint is ~20 GB and system RAM must keep at least 4 GB free (R1), totaling ~24 GB minimum. A 32 GB laptop technically meets this RAM threshold (24 < 32).
5.  **Context Length:** The sheet does not provide the maximum context length, making a full check of Rule R3 impossible based *only* on the provided text.

**Answer:**
No. According to the Fact Sheet's Ollama v0.40.17 release notes, Inkling 2 Mini is supported "on Apple silicon only in this release" and "PC support will follow in an upcoming release." Therefore, at launch, a Windows laptop (a PC) cannot run Inkling 2 Mini through Ollama.

Time: 77 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

**SWE-bench Verified:**
Working:
Inkling 2 Mini Score: 79.2%
Qwen3.8-27B Score: 77.8%
Difference: 79.2 - 77.8 = +1.4 percentage points (Leads)

**Terminal Bench v2.1:**
Working:
Inkling 2 Mini Score: 71.6%
Qwen3.8-27B Score: 73.0%
Difference: 71.6 - 73.0 = -1.4 percentage points (Trails)

**Answer:**
On SWE-bench Verified, Inkling 2 Mini leads by 1.4 percentage points. On Terminal Bench v2.1, it trails Qwen3.8-27B by 1.4 percentage points.

Time: 31 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Working:**

1.  **Locate Benchmark Scores:** Refer to the "Benchmark table (release page)".
2.  **Find Inkling 2 Mini Score:** In the row "ComplexConstraints v1.1", column "Inkling 2 Mini", the score is **33.4%**.
3.  **Find Qwen3.8-27B Score:** In the row "ComplexConstraints v1.1", column "Qwen3.8-27B", the score is **30.1%**.
4.  **Compare Scores:** $33.4\% > 30.1\%$.

**Answer:**
Yes, based on the Benchmark table (Inkling 2 Mini scores 33.4% while Qwen3.8-27B scores 30.1%). Note: The "Limitations" section text claims Inkling is "behind" Qwen3.8-27B on both benchmarks, which contradicts the numerical values in the Benchmark table provided in the fact sheet regarding ComplexConstraints v1.1. However, the specific metric data in the table indicates Inkling beats Qwen on this benchmark.

Time: 64 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

The fact sheet does not contain specifications for **Inkling 2 Nano**. 

**Working:**
1.  Scan Fact Sheet for "Inkling 2 Nano": The text mentions "Inkling 2 Mini", "Inkling 2 Small", and "Inkling", but explicitly lists the family as "Inkling, Inkling 2 Small, Inkling 2 Mini".
2.  Check Benchmark table columns: Only "Inkling 2 Mini", "Gemma 4 31B", "Muse Glimmer", "Qwen3.8-27B", and "Nemotron 3.5 Super VL" are listed. There is no column for Inkling 2 Nano.
3.  Check Limitations and Release Notes: Only "Inkling 2 Mini" is referenced regarding performance and Ollama support (v0.40.17).

Since the model specifications (memory footprint, parameters) required to calculate RAM (R1, R2, R3) are missing, the question cannot be answered from the provided text.

Answer: **not in the sheet**

Time: 21 s

Run time: 437 s

# qwen factsheet test, 2026-12-06 07:41

Model: qwen3.5:4b through Ollama, context 32,768 tokens, think=True

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

**Working:**
1.  **Identify Architecture Layers:** The sheet states, "It has 24 layers, divided into four blocks of six layers each."
    *   Block Size = 6 layers.
    *   Total Blocks = 4 (First, Middle Left, Middle Right, Last).
2.  **Identify Execution Pattern:** The sheet states, "The two middle blocks run three times, while the first and last blocks each run once."
3.  **Calculate Layer Passes per Block:**
    *   First Block: 6 layers × 1 pass = 6 passes.
    *   Middle Left Block: 6 layers × 3 passes = 18 passes.
    *   Middle Right Block: 6 layers × 3 passes = 18 passes.
    *   Last Block: 6 layers × 1 pass = 6 passes.
4.  **Sum Total Passes:** 6 + 18 + 18 + 6 = 48.

**Answer:**
One token passes through a total of 48 layers in Inkling 2 Mini.

Time: 37 s

## Q2. What is Inkling 2 Mini's thinking share?

**Working:**
1.  **Identify Active Parameters:** The "Model (release page)" section states Inkling 2 Mini has **3.4B active** parameters. (Note: Rule R6 indicates the Benchmark Table's "5.4" value is not the standard "active" parameter count for this model, so the Model text is used).
2.  **Identify Total Parameters:** The "Model (release page)" section states Inkling 2 Mini has **26.4B total** parameters.
3.  **Apply Rule R5:** Thinking share = (Active parameters / Total parameters) × 100.
4.  **Calculate:** (3.4 ÷ 26.4) × 100 ≈ 12.879%
5.  **Apply Rounding Rule:** Round to the nearest whole number -> 13%.

**Answer:**
Inkling 2 Mini's thinking share is **13%**.

Time: 51 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

Based on Rule R5 ("Thinking share = active parameters / total parameters") and the provided Fact Sheet and Rules:

**1. Data Extraction and Definitions:**
*   **Inkling 2 Mini:**
    *   Total Parameters: 26.4B (Fact Sheet Model section) / 26.4 (Benchmark Table).
    *   Active Parameters: 3.4B (Fact Sheet Model section notes "3.4B active"). Rule R6 implies the table's 'Activated' value does not mean 'active parameters' for Inkling 2 Mini, so we use the Fact Sheet text.
*   **Gemma 4 31B:**
    *   Total: 30.7B (Table).
    *   Active: 30.7B (Table). Rule R6 applies ('Activated' means 'active').
*   **Muse Glimmer:**
    *   Total: 30.0B (Table).
    *   Active: 30.0B (Table). Rule R6 applies.
*   **Qwen3.8-27B:**
    *   Total: 27.0B (Table).
    *   Active: 27.0B (Table). Rule R6 applies.
*   **Nemotron 3.5 Super VL:**
    *   Total: 124.5B (Table).
    *   Active: 12.0B (Table). Rule R6 applies ('Activated' means 'active').

**2. Calculations:**
*   **Inkling 2 Mini:** $(3.4 / 26.4) \times 100 = 12.87...\%$ $\rightarrow$ rounds to **13%** (Rule R5).
*   **Gemma 4 31B:** $(30.7 / 30.7) \times 100 = 100\%$.
*   **Muse Glimmer:** $(30.0 / 30.0) \times 100 = 100\%$.
*   **Qwen3.8-27B:** $(27.0 / 27.0) \times 100 = 100\%$.
*   **Nemotron 3.5 Super VL:** $(12.0 / 124.5) \times 100 = 9.63...\%$ $\rightarrow$ rounds to **10%** (Rule R5).

**3. Comparison:**
The calculated thinking shares are: Gemma/Muse/Qwen (100%), Inkling (13%), and Nemotron (10%).
The lowest value is 10%.

**Answer:**
The model with the lowest thinking share is **Nemotron 3.5 Super VL**, with a sharing of **10%**.

Time: 72 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

**Working:**

1.  **Identify Available RAM:** The question specifies a 32 GB machine. (Available RAM = 32 GB)
2.  **Identify System Reserve:** Rule R1 states to keep 4 GB free for the system. (System Reserve = 4 GB)
3.  **Identify Model Memory Footprint:** The Fact Sheet under "Model (release page)" states: "The total memory footprint of Inkling 2 Mini is about 20 GB." (Footprint = 20 GB)
4.  **Calculate RAM Available for Context:** 
    *   Remaining RAM = Total RAM - System Reserve - Model Footprint
    *   Remaining RAM = 32 GB - 4 GB - 20 GB = 8 GB.
5.  **Calculate Max Tokens based on Rule R2:** 
    *   Rule R2 states: "Context memory = 0.05 GB per 1K tokens".
    *   Max Context (RAM-based) = Remaining RAM / Cost per Token
    *   Max Context = 8 GB / 0.05 GB/1K = 160 units of 1K tokens = 160,000 tokens.
6.  **Apply Rule R4 Constraint:** 
    *   Rule R4 states: "Context can't exceed the model's maximum context length."
    *   To confirm the largest usable context, I need to know this specific length.
7.  **Check Fact Sheet:** 
    *   Reviewing the Model, Limitations, Benchmark table, and Ollama notes in the provided text.
    *   There is no mention of the "maximum context length" or "context window size" for Inkling 2 Mini anywhere in the sheet.

**Conclusion:**
Although the RAM calculation allows for 160,000 tokens, Rule R4 requires knowledge of the model's maximum context length to determine the absolute limit. This information is **not in the sheet**.

not in the sheet

Time: 61 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

**Working:**

1.  **Platform Support (Ollama v0.40.17 release notes):**
    *   The sheet states: *"inkling-2-mini is supported on Apple silicon only in this release."*
    *   It also states: *"PC support will follow in an upcoming release."*
    *   A Windows laptop is a PC, not Apple Silicon.
    *   Therefore, the model is not supported on a Windows laptop at launch.

2.  **RAM Requirements (Fact Sheet + Rules):**
    *   Fact: The total memory footprint is about **20 GB** (Model section).
    *   Rule R1: Requires keeping **4 GB** of RAM free for the system.
    *   Minimum RAM required = Footprint + System Buffer = 20 GB + 4 GB = **24 GB**.
    *   Available RAM on laptop = **32 GB**.
    *   While 32 GB > 24 GB (ignoring context memory which requires an undefined max token limit), the platform restriction prohibits usage at launch regardless of RAM capacity.

**Conclusion:** No.

Time: 53 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

Based on the **Benchmark table (release page)**:

1.  **SWE-bench Verified:**
    *   Inkling 2 Mini: 79.2%
    *   Qwen3.8-27B: 77.8%
    *   Difference: $79.2 - 77.8 = 1.4$ points (Inkling 2 Mini leads)

2.  **Terminal Bench v2.1:**
    *   Inkling 2 Mini: 71.6%
    *   Qwen3.8-27B: 73.0%
    *   Difference: $73.0 - 71.6 = 1.4$ points (Inkling 2 Mini trails)

**Answer:** Inkling 2 Mini leads by **1.4 points** on SWE-bench Verified and trails by **1.4 points** on Terminal Bench v2.1.

Time: 20 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

**Working:**
1.  **Identify Benchmark Scores:** Locate the "Benchmark table (release page)" section and find the row for "ComplexConstraints v1.1".
2.  **Extract Values:**
    *   Inkling 2 Mini Score: 33.4%
    *   Qwen3.8-27B Score: 30.1%
3.  **Compare:** Compare the two values. 33.4% is greater than 30.1%.
4.  **Conclusion:** Based on the provided benchmark scores in the table, Inkling 2 Mini has a higher performance percentage on ComplexConstraints v1.1 than Qwen3.8-27B. (Note: While the "Limitations" section text claims it is "behind" Qwen on both metrics, the numerical data in the "Benchmark table" explicitly lists higher percentages for Inkling 2 Mini on this metric).

**Answer:**
Yes

Time: 53 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

**Working:**
1. Scanned the fact sheet for the model name "Inkling 2 Nano".
2. Found no mention of "Inkling 2 Nano" in the Model (release page) or Benchmark table sections.
3. Only "Inkling", "Inkling 2 Small", and "Inkling 2 Mini" are listed in the model family section.
4. Memory footprint, parameters, and context limits for Inkling 2 Nano are not provided in the text.

**Answer:**
not in the sheet

Time: 16 s

Run time: 362 s

