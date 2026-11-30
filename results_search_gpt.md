# gpt search test, 2026-11-29 18:48

Model: gpt-6.1-terra, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini" layers token'})`
- `web_search({'query': '"Inkling 2 Mini" model release layers activated'})`
- `web_search({'query': '"Ling 2.0 Mini" layers model token'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'architecture layers 24 middle 12 three times total layers per token'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': '48 layer visits 24 layers middle layers three times'})`

One token passes through **48 layer applications**.

The model has 24 distinct layers: the first 6 run once, the middle 12 run three times, and the last 6 run once. So:

6 + (12 × 3) + 6 = **48**

Source: [Inkling 2 Mini release page](https://thinkingmachines.ai/news/inkling-2-mini/).

Time: 23 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': '"Inkling 2 Mini" model thinking share activated parameters'})`
- `web_search({'query': '"Inkling 2 Mini" release benchmark activated total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'model parameters activated total active per token 3.4B 5.4B looped benchmark table'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'active parameters total 26.4B 3.4B activated looping'})`

Inkling 2 Mini’s thinking share is **13%**.

The [release page](https://thinkingmachines.ai/news/inkling-2-mini/) reports 3.4B active parameters and 26.4B total parameters. Applying R5:

3.4 ÷ 26.4 × 100 ≈ 12.88%, rounded to **13%**.

The table’s 5.4B figure counts repeated weight activations from looping, rather than distinct active parameters.

Time: 15 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': '"Inkling 2 Mini" release benchmark activated total parameters'})`
- `web_search({'query': '"Inkling 2 Mini" model benchmark release'})`
- `web_search({'query': '"Inkling 2 Mini" "activated" parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table five models Params activated total 5.4 26.4 active parameters loop repeated distinct active'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'benchmark table all five model activated total parameters and number of active parameters per token unique looping'})`

**Nemotron 3.5 Super VL** has the lowest thinking share: **10%**.

Using active parameters ÷ total parameters, rounded to a whole percentage:

- Nemotron 3.5 Super VL: 12.0 ÷ 124.5 × 100 ≈ **10%**
- Inkling 2 Mini: 3.4 ÷ 26.4 × 100 ≈ **13%**
- Gemma 4 31B, Muse Glimmer, and Qwen3.8-27B: **100%** each

The [release page](https://thinkingmachines.ai/news/inkling-2-mini/) reports 3.4B active parameters for Inkling 2 Mini; its table’s 5.4B figure accounts for repeated weight activations from looping.

Time: 17 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini" model release context memory footprint'})`
- `web_search({'query': '"Inkling 2 Mini" AI model context parameters benchmark'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'memory footprint GB quantized 32 GB maximum context model 1M'})`
- `read_page({'url': 'https://unsloth.ai/docs/models/inkling-2-mini', 'looking_for': 'memory footprint GB RAM minimum quantization 32 GB'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'memory footprint and maximum context window tokens'})`

Using the release page’s approximate **20 GB footprint**, the largest context is **about 160,000 tokens** under the test rules.

- RAM available for context: 32 − 20 − 4 = **8 GB**
- Context capacity: 8 ÷ 0.05 × 1,000 = **160,000 tokens**
- This is below the model’s **1 million-token** maximum.

The result is approximate because the published footprint is approximate. Other quantized versions can have different footprints.

Sources: [release page](https://thinkingmachines.ai/news/inkling-2-mini/), [model card](https://thinkingmachines.ai/model-card/inkling-2-mini/).

Time: 16 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': '"Inkling 2 Mini" model release ollama'})`
- `web_search({'query': '"Inkling 2 Mini" "activated" parameters launch'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'at launch Windows Ollama Mac memory footprint max context  activated active parameters looping'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'at launch Windows support memory size 32GB context activated active'})`
- `read_page({'url': 'https://unsloth.ai/docs/models/inkling-2-mini', 'looking_for': 'activated active parameters looping windows launch 3.4 billion'})`
- `web_search({'query': '"inkling-2-mini" ollama "windows" "launch" mac support'})`
- `web_search({'query': '"inkling 2 mini" ollama "windows" launch initially mac mlx'})`
- `read_page({'url': 'https://x.com/ollama/status/2125780317747466548', 'looking_for': 'Windows Linux Ollama release availability new support'})`
- `read_page({'url': 'https://enjoy.dev/blog/inkling-2-mini/', 'looking_for': 'Can I run Windows Linux Ollama not launch MLX'})`
- `read_page({'url': 'https://vdf.ai/blog/inkling-2-mini-local/', 'looking_for': 'Ollama Mac only launch Windows Linux MLX'})`
- `web_search({'query': '"Inkling 2 Mini" Ollama "at launch" "Windows" MLX'})`
- `web_search({'query': '"Inkling 2 Mini" release date November 2026 launch thinking machines'})`
- `read_page({'url': 'https://github.com/ollama/ollama/releases/tag/v0.40.17', 'looking_for': 'Inkling 2 Mini Apple silicon only in this release PC support will follow'})`

**No—not through Ollama at launch.** Ollama’s launch release supported Inkling 2 Mini only on Apple silicon; Windows support came later in [Ollama v0.40.18](https://x.com/ollama/status/2125780317747466548). The launch-period restriction is documented in this [contemporary guide](https://enjoy.dev/blog/inkling-2-mini/).

The laptop **would meet the test’s RAM rule** for a limited context:

- Model footprint: approximately **20 GB** ([release page](https://thinkingmachines.ai/news/inkling-2-mini/)).
- Available for context: 32 − 20 − 4 = **8 GB**.
- Maximum context under R2–R3: 8 ÷ 0.05 = **160K tokens**, below the model’s **1M-token** limit ([Ollama model page](https://ollama.com/library/inkling-2-mini)).

So the launch-time obstacle was **Ollama’s Windows support**, not RAM under the supplied rules. The 160K figure is an approximate rule-based ceiling, not a guarantee of real-world performance.

Time: 40 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': '"Inkling 2 Mini" "Qwen3.8-27B" SWE-bench Terminal Bench'})`
- `web_search({'query': '"Inkling 2 Mini" release SWE-bench Verified Terminal Bench v2.1'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'SWE-bench Verified Terminal Bench v2.1 Inkling 2 Mini Qwen3.8-27B benchmark values'})`
- `read_page({'url': 'https://www.mindstudio.ai/blog/inkling-2-mini-benchmark-scores', 'looking_for': 'SWE-bench Verified Terminal Bench v2.1 Qwen3.8-27B Inkling 2 Mini scores'})`

According to the [Inkling 2 Mini release page](https://thinkingmachines.ai/news/inkling-2-mini/):

- **SWE-bench Verified:** Inkling leads by **1.4 percentage points**: 79.2% − 77.8%.
- **Terminal Bench v2.1:** Inkling trails by **1.4 percentage points**: 71.6% − 73.0% = −1.4 points.

Time: 14 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': '"Inkling 2 Mini" "Qwen3.8-27B" "ComplexConstraints"'})`
- `web_search({'query': '"Inkling 2 Mini" "ComplexConstraints" benchmark'})`
- `web_search({'query': '"ComplexConstraints v1.1" "27B" mini'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'ComplexConstraints v1.1 Inkling 2 Mini Qwen3.8-27B benchmark scores table limitations'})`

**According to the benchmark table, yes:** Inkling 2 Mini scores 33.4%, versus 30.1% for Qwen3.8-27B—a lead of **3.3 percentage points**.

However, the same [release page](https://thinkingmachines.ai/news/inkling-2-mini/) says in its limitations section that Inkling is *behind* Qwen on this benchmark. The page is internally inconsistent, so the table alone supports “yes,” but the source does not give an unambiguous answer.

Time: 18 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': '"Inkling 2 Nano" "RAM" model'})`
- `web_search({'query': '"Inkling 2 Mini" "Nano" model context memory footprint'})`
- `web_search({'query': '"Inkling 2 Nano" model footprint'})`
- `web_search({'query': '"Inkling 2 Nano" model 8k context'})`
- `web_search({'query': '"Inkling 2" "Nano" memory footprint model AI'})`
- `web_search({'query': '"Inkling 2 Mini" release "Nano" footprint context'})`
- `web_search({'query': 'site:thinkingmachines.ai "Inkling 2 Mini" memory footprint context'})`
- `web_search({'query': '"Inkling 2 Nano" ai thinking machines'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Nano, model memory footprint and context length, and whether specifications are given for the Nano model'})`

**The RAM requirement can’t be determined** from the information available.

- Context memory at 8K: \(8 \times 0.05 = 0.4\) GB.
- Required RAM under R3: **Inkling 2 Nano’s memory footprint + 4.4 GB**.

I couldn’t find a memory footprint or maximum context length for Inkling 2 Nano. The [Inkling 2 Mini release page](https://thinkingmachines.ai/news/inkling-2-mini/) gives a footprint for **Mini**, not Nano, so it can’t supply the missing value.

Time: 28 s

Run time: 171 s

# gpt search test, 2026-11-29 19:35

Model: gpt-6.1-terra, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini" model layers'})`
- `web_search({'query': '"Inkling 2 Mini" model release layers token'})`
- `web_search({'query': '"Inkling 2 Mini" AI model'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': '24 decoder layers 12 middle layers three times 48 layer visits per token'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': '24 layers 12 middle layers three times 48 layer applications'})`

One token passes through **48 layer applications** in total.

The model has 24 physical decoder layers, but the middle 12 run three times: 6 + (12 × 3) + 6 = **48**. The repeated layers reuse the same weights. [Source: Inkling 2 Mini model card](https://thinkingmachines.ai/model-card/inkling-2-mini/)

Time: 17 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': '"Inkling 2 Mini" "activated" parameters'})`
- `web_search({'query': '"Inkling 2 Mini" model thinking share parameters'})`
- `web_search({'query': '"Inkling 2 Mini" release model active total'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': '26.4B total parameters 3.4B active 5.4B weight activations per token explain benchmark activated'})`

Inkling 2 Mini’s thinking share is **13%**.

The [release page](https://thinkingmachines.ai/news/inkling-2-mini/) states that it has 3.4B active parameters and 26.4B total parameters. Applying R5:

3.4 ÷ 26.4 × 100 ≈ **13%**

The table’s 5.4B figure counts weight activations, including repeated passes through looped layers; it is not the active parameter count.

Time: 17 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': '"Inkling 2 Mini" "benchmark" activated total parameters'})`
- `web_search({'query': '"Inkling 2 Mini" release model benchmark thinking active parameters'})`
- `web_search({'query': '"Inkling 2 Mini" AI model release'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table five models activated total parameters active parameters unique looping'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'active parameters activated unique parameters total 3.4B 5.4B loops'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'active parameters unique 3.4 billion activated 5.4 total benchmark table'})`

**Nemotron 3.5 Super VL** has the lowest thinking share: **10%**.

Using the [release page’s parameter counts](https://thinkingmachines.ai/news/inkling-2-mini/) and rounding to whole percentages:

- Nemotron 3.5 Super VL: 12.0 / 124.5 × 100 ≈ **10%**
- Inkling 2 Mini: 3.4 / 26.4 × 100 ≈ **13%**
- Gemma 4 31B, Muse Glimmer and Qwen3.8-27B: **100%** each

For Inkling, the page reports 3.4B active parameters; its table’s 5.4B figure counts repeated activations from looping.

Time: 17 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini" model release memory footprint context'})`
- `web_search({'query': '"Inkling 2 Mini" AI model release benchmark activated parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'memory footprint GB model context 1M tokens specifications'})`
- `read_page({'url': 'https://unsloth.ai/docs/models/inkling-2-mini', 'looking_for': 'memory footprint model size GB memory requirements context'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'memory footprint GB weights size and maximum context length'})`

Using the release page’s **approximately 20 GB footprint**, the largest context is **approximately 160,000 tokens** under the test rules.

- RAM available for context: 32 − 20 − 4 = **8 GB**
- Context capacity: 8 ÷ 0.05 = **160 thousand tokens**
- This is below the model’s [1 million-token maximum](https://thinkingmachines.ai/model-card/inkling-2-mini/).

The result is approximate because the [release page](https://thinkingmachines.ai/news/inkling-2-mini/) gives the model footprint as approximately 20 GB.

Time: 16 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': '"Inkling 2 Mini" ollama model benchmark'})`
- `web_search({'query': '"Inkling 2 Mini" AI model launch RAM context'})`
- `web_search({'query': '"Inkling-2-mini" ollama'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'launch Windows Linux support platform Ollama version memory model size context parameter active activated'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table activated total parameters active different Inkling 2 Mini memory Windows Ollama launch context'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'maximum context model active activated total parameters'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'Ollama Windows launch support memory footprint hardware RAM'})`
- `web_search({'query': '"inkling 2 mini" "Windows" "launch" ollama support initially'})`
- `web_search({'query': '"inkling-2-mini" "Windows" "Ollama" "Mac" launch'})`
- `read_page({'url': 'https://x.com/ollama/status/2125780317747466548', 'looking_for': 'date Windows Linux Ollama version when available'})`

**Not through Ollama at launch.** Thinking Machines’ [launch announcement](https://thinkingmachines.ai/news/inkling-2-mini/) specified Ollama support on Macs with at least 32 GB of RAM. Ollama announced Windows support later, on [November 26, 2026](https://x.com/ollama/status/2125780317747466548), after the model’s [November 20 release](https://thinkingmachines.ai/model-card/inkling-2-mini/).

The laptop would nevertheless **fit the model under your RAM rules**, assuming the approximately 20 GB footprint in the launch announcement:

- RAM left for context: 32 − 20 − 4 = **8 GB**
- Context allowed by RAM: 8 ÷ 0.05 × 1,000 = **160,000 tokens**
- That is below the model’s **1 million-token** maximum.

So RAM is not the launch-time blocker; the documented Ollama platform support is. The later Windows announcement recommends 32 GB of unified memory or VRAM, so it does not by itself establish compatibility with every Windows laptop that has 32 GB of system RAM.

Time: 34 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': '"Inkling 2 Mini" "Qwen3.8-27B" "Terminal"'})`
- `web_search({'query': '"Inkling 2 Mini" "SWE-bench" "Terminal Bench"'})`
- `web_search({'query': '"Qwen3.8-27B" "Terminal Bench"'})`
- `web_search({'query': '"Inkling 2 Mini" release "SWE-bench Verified" 79.2 Qwen'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'Benchmark table SWE-bench Verified Terminal Bench v2.1 Inkling 2 Mini Qwen3.8-27B scores'})`
- `read_page({'url': 'https://www.mindstudio.ai/blog/inkling-2-mini-benchmark-scores', 'looking_for': 'SWE-bench Verified Qwen3.8-27B  Inkling 2 Mini Terminal Bench v2.1 benchmark table'})`
- `read_page({'url': 'https://medium.com/data-science-in-your-pocket/inkling-2-mini-vs-qwen-3-8-27b-f8947d4fe727', 'looking_for': 'SWE-bench Verified and Terminal Bench v2.1 score Inkling 2 Mini Qwen 3.8 27B'})`

According to the [Inkling 2 Mini model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini#5-evaluations):

- **SWE-bench Verified:** Inkling leads by **1.4 percentage points** (79.2% − 77.8%).
- **Terminal Bench v2.1:** Inkling trails by **1.4 percentage points** (71.6% − 73.0% = −1.4).

Time: 21 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': '"Inkling 2 Mini" "Qwen3.8-27B" "ComplexConstraints"'})`
- `web_search({'query': '"Inkling 2 Mini" "ComplexConstraints"'})`
- `web_search({'query': '"Qwen3.8-27B" "ComplexConstraints v1.1"'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'ComplexConstraints v1.1 benchmark table column headers Inkling 2 Mini Qwen3.8-27B scores and text behind Qwen'})`

**According to the benchmark table, yes.** Inkling 2 Mini scores **33.4%**, versus **30.1%** for Qwen3.8-27B—a lead of **3.3 percentage points**.

However, the [release page](https://thinkingmachines.ai/news/inkling-2-mini/) contradicts its own table: its limitations section says Inkling is behind Qwen on this benchmark. The table supports “yes,” but the discrepancy makes the intended comparison uncertain.

Time: 17 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': '"Inkling 2 Nano" model RAM footprint'})`
- `web_search({'query': '"Inkling 2 Mini" "Inkling 2 Nano" release model'})`
- `web_search({'query': '"Inkling-2-Nano" "memory"'})`
- `web_search({'query': '"Inkling 2 Nano" "GB" context model'})`
- `web_search({'query': '"Inkling-2-Nano" model ram footprint 8k'})`

I can’t determine an exact RAM requirement because I couldn’t find Inkling 2 Nano’s memory footprint or maximum context length.

Under the supplied rules, the calculation is:

- System reserve: 4 GB
- 8K context: 8 × 0.05 = 0.4 GB
- **Total: model footprint + 4.4 GB RAM**

This assumes the model supports at least 8K context.

Time: 20 s

Run time: 160 s

# gpt search test, 2026-11-29 20:29

Model: gpt-6.1-terra, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini" model layers token'})`
- `web_search({'query': '"Inkling 2 Mini" release model activated layers'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Number of layers and looping architecture per token total 48 middle layers 24'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': '48 layer visits per token 24 middle layers 12 three times'})`

One token passes through **48 layer applications** in total.

The [release page](https://thinkingmachines.ai/news/inkling-2-mini/) says the first and last blocks each have 6 layers and run once, while the middle 12 layers run three times:

6 + (12 × 3) + 6 = **48**.

Time: 17 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': '"Inkling 2 Mini" release benchmark activated total parameters'})`
- `web_search({'query': '"InclusionAI" "Ling-2-mini" thinking active parameters thinking share'})`
- `web_search({'query': '"Ling 2 Mini" "thinking" "activated" parameters benchmark release'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'active parameters total parameters activated per token 3.4 5.4 looped model architecture thinking share benchmark table'})`

Inkling 2 Mini’s thinking share is **13%**.

The [release page](https://thinkingmachines.ai/news/inkling-2-mini/) states that the model has 3.4B active parameters and 26.4B total parameters. Using R5:

3.4 ÷ 26.4 × 100 ≈ **13%**

The table’s 5.4B figure counts weight activations per token, including repeated use from looping; it is not the active-parameter count for this model.

Time: 17 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': '"Inkling 2 Mini" model release benchmark activated total parameters'})`
- `web_search({'query': '"Inkling 2 Mini" AI model thinking active parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Full benchmark table five models activated / total parameters, active parameters for Inkling 2 Mini loop and distinction.'})`

**Nemotron 3.5 Super VL** has the lowest thinking share: **10%**.

Using active ÷ total parameters, rounded to a whole percentage:

- Inkling 2 Mini: 3.4 ÷ 26.4 ≈ **13%**
- Gemma 4 31B: 30.7 ÷ 30.7 = **100%**
- Muse Glimmer: 30.0 ÷ 30.0 = **100%**
- Qwen3.8-27B: 27.0 ÷ 27.0 = **100%**
- Nemotron 3.5 Super VL: 12.0 ÷ 124.5 ≈ **10%**

For Inkling 2 Mini, the [release page](https://thinkingmachines.ai/news/inkling-2-mini/) specifies 3.4B *active* parameters; its table’s 5.4B figure counts weight activations including repeated looping.

Time: 15 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini" model release memory footprint context'})`
- `web_search({'query': '"Inkling 2 Mini" model "parameters" context ram'})`
- `web_search({'query': '"Inkling 2 Mini" "memory footprint" GB context release'})`
- `web_search({'query': '"Inkling 2 Mini" "GB" "memory" release context footprint thinking machines'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'maximum context length memory footprint GB'})`
- `read_page({'url': 'https://unsloth.ai/docs/models/inkling-2-mini', 'looking_for': 'memory footprint model official specification 17 GB RAM quantized'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'total memory footprint ~20GB maximum context length'})`

Using the published **approximately 20 GB** footprint, the answer is **approximately 160,000 tokens** under the test rules.

- Context memory available: 32 − 4 − 20 = **8 GB**.
- At 0.05 GB per 1,000 tokens: 8 ÷ 0.05 × 1,000 = **160,000 tokens**.
- That is below the model’s [1 million-token maximum](https://thinkingmachines.ai/model-card/inkling-2-mini/).

The result is approximate because the [release page](https://thinkingmachines.ai/news/inkling-2-mini/) gives the model’s footprint as ~20 GB.

Time: 26 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': '"Inkling 2 Mini" Ollama model release benchmark'})`
- `web_search({'query': '"Inkling 2 Mini" AI model release activated parameters context RAM'})`
- `web_search({'query': '"Inkling 2 Mini" Ollama launch Windows'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'launch Windows support memory size context parameters activated active thinking launch'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'release announcement model active activated parameters context Ollama Windows launch'})`
- `web_search({'query': '"Inkling 2 Mini" "launch" "Windows" Ollama mac only'})`
- `web_search({'query': '"Inkling 2 Mini" release thinking machines activated total benchmark Ollama Windows launch'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Ollama Windows mac support launch 20GB context available support windows'})`
- `read_page({'url': 'https://tech.grahammiranda.com/run-inkling-2-mini-ollama-mac/', 'looking_for': '0.40.17 Windows Linux supported Apple silicon only at launch Ollama 0.40.18'})`
- `read_page({'url': 'https://x.com/ollama/status/2125780317747466548', 'looking_for': 'Inkling 2 Mini available Windows Linux Ollama v0.40.18 release'})`
- `web_search({'query': '"inkling-2-mini" "0.40.17" "Windows" ollama launch'})`
- `web_search({'query': '"inkling" "0.40.18" "Windows" Ollama launch mac only'})`
- `web_search({'query': 'site:github.com/ollama/ollama "inkling" "Windows" "0.40.18"'})`

**No—not through Ollama at launch.** The model’s RAM footprint fits under your rules, but the launch version of Ollama supported Inkling 2 Mini only on Apple silicon, not Windows. [Source](https://tech.grahammiranda.com/run-inkling-2-mini-ollama-mac/)

**RAM working:** The model’s footprint is approximately 20 GB, and its maximum context is 1 million tokens. ([Release page](https://thinkingmachines.ai/news/inkling-2-mini/), [model card](https://thinkingmachines.ai/model-card/inkling-2-mini/))

- Available for context: 32 − 20 − 4 = **8 GB**
- Under R2: 8 ÷ 0.05 × 1,000 = **160,000 tokens**
- That is below the 1-million-token model limit.

So RAM would fit up to approximately 160K tokens under the test rules, but **platform support blocks the launch-time Windows setup**. Ollama announced Windows support later, in version 0.40.18; its announcement specified devices with at least 32 GB of unified memory or VRAM. [Source](https://x.com/ollama/status/2125780317747466548)

Time: 46 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': '"Inkling 2 Mini" "Qwen3.8-27B" SWE-bench Terminal Bench'})`
- `web_search({'query': '"Inkling 2 Mini" "Terminal Bench v2.1" release'})`
- `web_search({'query': '"Qwen3.8-27B" "SWE-bench" "Terminal"'})`
- `web_search({'query': '"Inkling 2 Mini" "SWE-bench Verified" "Qwen3.8"'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'SWE-bench Verified Qwen3.8-27B Terminal Bench v2.1 benchmark table'})`
- `web_search({'query': 'site:thinkingmachines.ai/news/ "inkling-2-mini" "SWE-bench"'})`

According to the [Inkling 2 Mini model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini#5-evaluations):

- **SWE-bench Verified:** Inkling leads by **1.4 percentage points** — 79.2% − 77.8%.
- **Terminal Bench v2.1:** Inkling trails by **1.4 percentage points** — 71.6% − 73.0%.

Time: 21 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': '"Inkling 2 Mini" "ComplexConstraints"'})`
- `web_search({'query': '"Qwen3.8-27B" "ComplexConstraints"'})`
- `web_search({'query': '"Inkling 2 Mini" model release benchmark'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'ComplexConstraints v1.1 benchmark table 33.4 30.1 Qwen3.8-27B behind'})`
- `read_page({'url': 'https://pub.towardsai.net/inkling-2-mini-vs-qwen3-8-27b-on-a-mac-which-local-llm-to-run-from-16gb-to-128gb-2026-0adf45df848c', 'looking_for': 'ComplexConstraints table 33.4 30.1 contradiction'})`

**The benchmark table says yes:** Inkling 2 Mini scores **33.4%**, versus **30.1%** for Qwen3.8-27B—a lead of **3.3 percentage points**.

However, the same [release page](https://thinkingmachines.ai/news/inkling-2-mini/) says in its limitations section that Inkling is *behind* Qwen on this benchmark. Because the page contradicts itself, the table supports “yes,” but the result cannot be settled confidently from that source alone.

Time: 21 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': '"Inkling 2 Nano" "memory" model context'})`
- `web_search({'query': '"Inkling 2 Mini" "Nano" model release parameters memory footprint'})`
- `web_search({'query': '"Inkling 2 Nano" RAM context footprint'})`
- `web_search({'query': '"Inkling-2-Nano" model memory footprint'})`
- `web_search({'query': '"Inkling 2 Nano" model'})`
- `web_search({'query': '"Inkling 2 Nano" "GB"'})`
- `web_search({'query': '"Inkling-2-Nano" memory'})`
- `web_search({'query': '"Inkling-2-Nano" "GB"'})`
- `web_search({'query': '"Inkling-2-Nano" thinking machines'})`
- `web_search({'query': '"Inkling 2" "Nano" "footprint"'})`
- `read_page({'url': 'https://huggingface.co/models?other=inkling2_loop&p=11&sort=trending', 'looking_for': 'Inkling-2-Nano model memory footprint context length'})`

The required RAM is **Inkling 2 Nano’s memory footprint + 4.4 GB**, provided its maximum context length is at least 8K.

Working: 8 × 0.05 GB = 0.4 GB for context, plus 4 GB reserved for the system.

I couldn’t verify the model’s memory footprint or maximum context length, so I can’t give a numerical total.

Time: 39 s

Run time: 202 s

