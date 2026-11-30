# claude search test, 2026-11-29 18:46

Model: claude-sonnet-5-5, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini model layers release'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'layers, layer applications per token'})`

One token passes through **48 layers** in Inkling 2 Mini.

The Inkling 2 Mini model card says it is a 24-layer decoder-only transformer. Its middle 12 layers run three times with shared weights. The card states this gives "48 layer applications per token from 24 layers of weights."

Working:
- The 12 layers outside the loop each run once, so they add 12 applications.
- The 12 looped layers each run 3 times, so they add 36 applications.
- The total is 12 + 36 = 48.

The Hugging Face blog snippet gives the same layout: layers 0–5 run once, layers 6–17 run three times, and the remaining layers run once.

Only 24 layers hold distinct weights. The other 24 applications reuse the looped layers' weights.

Time: 11 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': 'Inkling 2 Mini release benchmark activated / total parameters'})`
- `read_page({'url': 'https://gigazine.net/gsc_news/en/20261124-inkling-2-mini/', 'looking_for': 'Inkling 2 Mini total parameters, active/activated parameters, benchmark table'})`
- `web_search({'query': 'Inkling 2 Mini official release page thinkingmachines benchmark table activated total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'activated / total parameters, active parameters per token, layers run three times, benchmark table'})`

**Inkling 2 Mini's thinking share is 13%.**

**Working**
- The Inkling 2 Mini release page (thinkingmachines.ai/news/inkling-2-mini/) gives the benchmark table row "Params (B) activated / total" as 5.4 / 26.4 for Inkling 2 Mini.
- Under R6, "activated" means "active" for every model except Inkling 2 Mini, so the 5.4 is not Inkling 2 Mini's active parameter count.
- The page's text says the model has "26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping". The 5.4B is therefore the looped count, and the active parameter count is 3.4B.
- R5: thinking share = active / total = 3.4 / 26.4 ≈ 0.1288, which is about 12.88%. Rounded to a whole number, that is **13%**.

If you had used the table's 5.4 as "active", you would get 20% (5.4 / 26.4 ≈ 20.5%), which is wrong under R6.

Rules R1–R4 (memory footprint, context memory, maximum context) are not needed for this question.

Time: 19 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': 'Inkling 2 Mini release benchmark table activated / total parameters'})`
- `read_page({'url': 'https://gigazine.net/gsc_news/en/20261124-inkling-2-mini/', 'looking_for': 'benchmark table models activated / total parameters'})`
- `web_search({'query': 'Thinking Machines Inkling 2 Mini release blog benchmarks table'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table activated / total parameters for Gemma 4 31B, Muse Glimmer, Qwen3.8 27B, Nemotron 3.5 Super VL'})`

**Nemotron 3.5 Super VL has the lowest thinking share, at 10%.**

I read the benchmark table on the Inkling 2 Mini release page (thinkingmachines.ai/news/inkling-2-mini). Its "Params (B) activated / total" row gives these figures:

| Model | Activated / total (B) | Active / total | Thinking share |
|---|---|---|---|
| Inkling 2 Mini | 5.4 / 26.4 | 3.4 / 26.4 | 12.88%, so 13% |
| Gemma 4 31B | 30.7 / 30.7 | same | 100% |
| Muse Glimmer | 30.0 / 30.0 | same | 100% |
| Qwen3.8-27B | 27.0 / 27.0 | same | 100% |
| Nemotron 3.5 Super VL | 12.0 / 124.5 | same | 9.64%, so 10% |

For Inkling 2 Mini, the table's 5.4B is not the active count. It counts weight activations per token, including the looping. Rule R6 says to use the active parameters instead. The same release page states 3.4B active, so I used 3.4.

Nemotron 3.5 Super VL, at 10%, is just below Inkling 2 Mini at 13%. The other three models are dense, so each is at 100%.

Time: 17 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page memory footprint GB maximum context length'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'memory footprint, maximum context length'})`

**Answer: about 160K tokens.**

Working:
- Memory footprint: the release page says "The total memory footprint of Inkling 2 Mini is ~20GB."
- Maximum context: the search snippets from LM Studio and others say 1M tokens. I didn't see this figure on the release page text I read.
- Reserve for the system (R1/R3): 4 GB.
- Memory left for context: 32 − 20 − 4 = 8 GB.
- Context allowed by memory (R2): 8 GB ÷ 0.05 GB per 1K tokens = 160K tokens.
- Cap from R4: 160K is well below the 1M maximum, so the cap doesn't apply.

The 20 GB footprint is approximate ("~20GB"), so the real limit shifts by about 20K tokens for every 1 GB the footprint differs.

I didn't need R5 or R6 (thinking share and the benchmark table) for this question.

Time: 11 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': 'Inkling 2 Mini release Ollama'})`
- `web_search({'query': 'Inkling 2 Mini model parameters context length memory'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'size GB, Windows, context length, parameters, memory requirements'})`
- `read_page({'url': 'https://x.com/ollama/status/2125780317747466548', 'looking_for': 'Windows availability, memory'})`
- `read_page({'url': 'https://vdf.ai/blog/inkling-2-mini-local/', 'looking_for': 'Ollama at launch Windows support, Mac only, release date, active parameters, context length'})`
- `read_page({'url': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'looking_for': 'total parameters, activated parameters, max context length, Windows, Ollama'})`

**Answer: Not at launch, but it can now, as long as the context stays under about 160K tokens.**

**1. Launch availability (the blocker)**
- Inkling 2 Mini was released on 20 November 2026 (model card and vdf.ai).
- The Ollama v0.40.17 release notes, as reported by vdf.ai on 23 November, say the model was supported on Apple silicon only. PC support was to follow.
- I did not open those release notes myself. I'm relying on vdf.ai's account of them.
- Ollama's own post on 26 November says it is "available on Windows and Linux with Ollama v0.40.18".
- So a Windows laptop could not run it through Ollama at launch. It could from v0.40.18 onward.

**2. Memory fit on 32 GB, using your rules**
- The model footprint is about 20 GB. The Ollama tags list 19–20 GB, and the model card says about 20 GB.
- R3 gives the requirement: 20 GB + 4 GB + context memory.
- With 32 GB of RAM, 32 − 24 = 8 GB is left for context.
- R2 turns that into context: 8 / 0.05 = 160K tokens.
- R4 caps context at the model's maximum of 1M tokens. 160K is well under that, so the cap doesn't bind.
- If the footprint is 19 GB, you get 9 GB, or 180K tokens.
- Full 1M context would need 20 + 4 + 50 = 74 GB, which a 32 GB laptop can't provide.

**3. Caveats**
- Ollama's post says 32 GB of "unified memory / VRAM or more". Thinking Machines recommends 32 GB or more of VRAM for non-Apple, non-DGX Spark hardware. A laptop with 32 GB of system RAM but a small GPU may be slower than that wording implies. I found no source that tests this setup.
- Your R3 only counts RAM, so by your rules it fits.

**4. Thinking share (R5, R6)**
- The release table shows 5.4/26.4 for Inkling 2 Mini. Under R6, 5.4B is not the "active" figure for this model.
- The model card gives 3.4B active and 5.4B effective, counting the looped passes.
- Thinking share = 3.4 / 26.4 ≈ 12.9%, which rounds to **13%**.

Time: 25 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': 'Inkling 2 Mini release benchmark SWE-bench Verified Terminal Bench v2.1 Qwen3.8-27B'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'SWE-bench Verified, Terminal Bench v2.1 scores for Inkling 2 Mini and Qwen3.8-27B'})`

Source: the evaluation table on the Inkling 2 Mini model card (Hugging Face, thinkingmachines/Inkling-2-Mini). I did not open the separate blog release page.

| Benchmark | Inkling 2 Mini | Qwen3.8-27B | Difference |
|---|---|---|---|
| SWE-bench Verified (bash only) | 79.2% | 77.8% | 79.2 − 77.8 = **+1.4 points** |
| Terminal Bench v2.1 | 71.6% | 73.0% | 71.6 − 73.0 = **−1.4 points** |

- **SWE-bench Verified:** Inkling 2 Mini leads Qwen3.8-27B by 1.4 points.
- **Terminal Bench v2.1:** Inkling 2 Mini trails Qwen3.8-27B by 1.4 points.

The gap is the same size on both benchmarks, but it goes in opposite directions.

Your rules R1–R6 aren't needed for this question. They apply to the memory-fit and thinking-share questions.

Time: 9 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': 'Inkling 2 Mini release benchmark ComplexConstraints v1.1 Qwen3.8-27B'})`
- `web_search({'query': 'Inkling 2 Mini release announcement benchmark table activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'ComplexConstraints v1.1 benchmark table Qwen3.8-27B Inkling 2 Mini scores'})`

**The release page contradicts itself, so I can't give a clean yes or no.** The page is thinkingmachines.ai/news/inkling-2-mini/.

- **Benchmark table:** ComplexConstraints v1.1 (openhands v1.45.0) shows Inkling 2 Mini at 33.4% and Qwen3.8-27B at 30.1%. On those numbers Inkling 2 Mini beats Qwen3.8-27B by 3.3 points. The table also ranks Inkling 2 Mini second-best in that row, behind Muse Glimmer at 35.6%.
- **Limitations text:** The same page says Inkling 2 Mini "scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, behind Qwen3.8-27B on both." The 33.4% matches the table, but "behind Qwen3.8-27B" does not fit Qwen's 30.1% in the table.

The numbers are the more specific evidence, and the same 33.4% appears in both places. The table therefore points to **yes, Inkling 2 Mini scores higher (33.4% vs 30.1%)**. The prose claims the opposite. Either the sentence is a mistake or the table's Qwen figure is wrong, and I can't tell which from what I read.

None of the rules R1–R6 change this answer. They concern memory fit and parameter counts, not benchmark scores.

Time: 16 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': 'Inkling 2 Nano model memory footprint GB'})`
- `web_search({'query': 'Inkling 2 Mini release benchmark table activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Nano memory footprint, context length, parameters'})`
- `web_search({'query': '"Inkling 2 Nano" thinkingmachines'})`
- `web_search({'query': '"Inkling 2 Nano" context length memory footprint parameters'})`
- `web_search({'query': 'Inkling Nano Thinking Machines model'})`

I couldn't work out how much RAM Inkling 2 Nano needs, because I found no information about a model with that name.

- Searches for "Inkling 2 Nano" returned no results.
- Searches for "Inkling Nano" returned only Inkling, Inkling 2 Small and Inkling 2 Mini.
- The Inkling 2 Mini release page doesn't mention a Nano model in the text I read. I didn't see the benchmark table itself, so I can't tell whether Nano appears there.

The formula needs Nano's memory footprint and its maximum context length. Without them I can't compute the result:

RAM needed = footprint + 4 GB + context memory

I can work out the context part. 8K tokens × 0.05 GB per 1K tokens = 0.4 GB, and that is allowed only if Nano's maximum context is at least 8K. That makes the total footprint + 4.4 GB, but I have no footprint figure.

I didn't use Inkling 2 Mini's ~20 GB footprint as a stand-in. It's a different model, so the number would be a guess.

If you can give me Nano's footprint and maximum context, or a link to its page, I'll finish the calculation.

Time: 27 s

Run time: 134 s

# claude search test, 2026-11-29 19:33

Model: claude-sonnet-5-5, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page layers'})`
- `read_page({'url': 'https://www.youtube.com/watch?v=Sf94xm7XL2s', 'looking_for': 'layers, middle layers looped three times, total layer passes per token'})`
- `web_search({'query': 'Inkling 2 Mini release 24 layers middle 12 layers loop three times'})`

Each token passes through **48 layers** in Inkling 2 Mini.

**Working**
- The model has 24 stored decoder layers. The Thinking Machines release page, its X post and a Hugging Face blog snippet all say this.
- The first 6 and last 6 layers run once per token. That is 6 + 6 = 12 layer passes.
- The middle 12 layers (two blocks of six) run three times with the same weights. That is 12 × 3 = 36 layer passes.
- The total is 12 + 36 = **48 layer passes per token**. A YouTube video also states this figure ("48 logical layer visits").

Only 24 layers are stored, so the 48 counts repeated passes through shared weights. I took these figures from search-result snippets and the video description. I did not open the Thinking Machines page itself.

None of the rules R1–R6 affect this question.

Time: 17 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': 'Inkling 2 Mini release benchmark activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'total parameters, active parameters, activated'})`

**Inkling 2 Mini's thinking share is 13%.**

1. The release page gives Inkling 2 Mini's total parameters as 26.4B. It also says "3.4B active, and 5.4B weight activations per token to account for looping."
2. The benchmark table lists Inkling 2 Mini as "5.4/26.4" (activated / total). By R6, "activated" does not mean "active" for this model. The 5.4B counts the looped passes, so the active figure is the 3.4B from the page text.
3. By R5, thinking share = active / total = 3.4 / 26.4 ≈ 0.1288, which rounds to **13%**.

If you used the table's 5.4B "activated" figure instead, you would get 5.4 / 26.4 ≈ 20%. R6 rules that out.

Time: 10 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': 'Inkling 2 Mini release benchmark table activated / total parameters'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'benchmark table activated / total parameters for five models'})`
- `web_search({'query': 'Thinking Machines Inkling 2 Mini announcement page benchmark table Gemma 4 31B Muse Glimmer Qwen3.8-27B Nemotron 3.5 Super activated / total params'})`
- `read_page({'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'looking_for': 'benchmark table activated / total parameters'})`

**Nemotron 3.5 Super VL has the lowest thinking share, at 10%.**

I got the parameter counts from the benchmark table on the Hugging Face model card for Inkling 2 Mini. I didn't open the Thinking Machines announcement page itself, so I'm assuming the two tables match. The row is "Params (B) activated / total".

| Model | Activated / total (B) | Active / total | Thinking share |
|---|---|---|---|
| Inkling 2 Mini | 5.4 / 26.4 (active is 3.4, see below) | 3.4 / 26.4 = 12.9% | 13% |
| Gemma 4 31B | 30.7 / 30.7 | 100% | 100% |
| Muse Glimmer | 30.0 / 30.0 | 100% | 100% |
| Qwen3.8-27B | 27.0 / 27.0 | 100% | 100% |
| Nemotron 3.5 Super VL | 12.0 / 124.5 | 9.64% | **10%** |

For Inkling 2 Mini, the table's 5.4B is not its active count, which is why R6 treats it differently. The model card says the model has "26.4B, 3.4B active". The extra 2.0B comes from the middle layers running three times, at about 1.0B per extra pass. Using 3.4B gives 13%.

If you used 5.4B instead, Inkling 2 Mini would be 20%. Nemotron would still be lowest either way.

Time: 22 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page memory footprint maximum context length'})`
- `read_page({'url': 'https://unsloth.ai/docs/models/inkling-2-mini', 'looking_for': 'memory footprint, RAM requirements, quantization sizes, max context'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'memory footprint GB, maximum context, parameters activated / total'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'GB size of IQ4_NL, Q8_0, memory footprint, RAM needed, KV cache'})`
- `web_search({'query': 'Inkling 2 Mini memory footprint GB 4-bit weights KV cache per token'})`
- `read_page({'url': 'https://www.reddit.com/r/LocalLLM/comments/1y1xyqh/inkling_2_mini_memory_and_speed_explained_the/', 'looking_for': 'memory footprint GB weights, KV cache, max context'})`

**Answer: about 208K tokens (208,000), using the recommended 4-bit quant. That depends on which footprint you use, and no page I read states one outright.**

**What I found**
- Unsloth's run guide (https://unsloth.ai/docs/models/inkling-2-mini) recommends `UD-Q4_K_XL` at 17.6 GB. It lists 17.63 GB in its quantization table.
- The same guide and the Hugging Face release blog both give a maximum context of 1M tokens.
- The Hugging Face blog says its recommended 4-bit quant, IQ4_NL, "fits in 32 GB". It gives no size in GB, so I can't use it for the calculation.

**Working (R1–R4)**
- Required RAM = footprint + 4 GB + 0.05 GB × (context in K tokens), and this must be 32 GB or less.
- Context memory available = 32 − 17.6 − 4 = 10.4 GB.
- Context = 10.4 ÷ 0.05 = 208K tokens.
- With 17.63 GB the result is 10.37 ÷ 0.05 ≈ 207K tokens.
- R4 is satisfied, because 208K is far below the 1M maximum.

**Caveats**
- The footprint is the 4-bit quant file size. The guide says longer contexts, images and other apps can use more memory.
- If you use the 8-bit quant (`UD-Q8_K_XL`, 22.87 GB), the result is (32 − 22.87 − 4) ÷ 0.05 ≈ 102K tokens.
- R5 and R6 (thinking share) don't affect this question. The sources also disagree on the active parameter count: Unsloth says 5.4B, and the Hugging Face blog says 3B.

Time: 31 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': 'Inkling 2 Mini release Ollama'})`
- `read_page({'url': 'https://kernelpost.com/inkling-mini-local-model/', 'looking_for': 'memory footprint GB, Windows, Ollama, context length, active parameters'})`
- `read_page({'url': 'https://www.bodegaone.ai/blog/run-inkling-2-mini-locally-bodega-one-code', 'looking_for': 'memory footprint GB, Windows, Ollama, context length'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'Windows, Mac, requirements, memory, context length, size'})`

**Short answer:** by your rules the memory fits, but I couldn't confirm that Ollama supported Windows for this model at launch. So I can't say yes.

**Memory check (R1–R4)**
- The Ollama library lists `inkling-2-mini:latest` at 19–20 GB, with a 1M-token maximum context.
- Footprint plus the 4 GB system reserve is 19–20 + 4 = 23–24 GB.
- That leaves 32 − 24 = 8 GB of headroom (9 GB if the footprint is 19 GB) for context.
- At 0.05 GB per 1K tokens, 8 GB covers 160K tokens and 9 GB covers 180K tokens. Both are well under the 1M cap, so R4 isn't a limit.
- Example: a 32K context needs 1.6 GB, so you'd need 24 + 1.6 = 25.6 GB of RAM at most, which a 32 GB laptop has.
- On your rules alone, a 32 GB machine fits the model with a context of up to about 160K tokens.

**Platform check (the problem)**
- Ollama's model page says the model is "small enough to run on a Mac with 32GB+ memory" or a DGX Spark. It doesn't mention Windows.
- Thinking Machines recommends Apple silicon with 32 GB or more, a DGX Spark, or a GPU with 32 GB or more of VRAM. A 32 GB RAM laptop doesn't clearly meet any of these unless it has such a GPU.
- Bodega One says that on a Windows or Linux PC, the documented routes are llama.cpp with Unsloth's GGUF, or Strata, not Ollama.
- The Ollama page doesn't say the model fails on Windows. It just doesn't document Windows support. I found no source that confirms it works.

**Thinking share (R5/R6)**
This isn't needed for the answer, and I didn't read the release page's benchmark table. The articles I read give 3.4B active of 26.4B total, which is about 13%. Ollama's page gives 5.4B "active", but that is the looped effective figure, and R6 flags the Mini's table entry as different.

**Conclusion:** the RAM is sufficient on paper, with roughly 160K tokens of context room. Whether it runs through Ollama on Windows at launch is unconfirmed, because the documented Ollama path was Mac and DGX Spark only. On Windows, llama.cpp with the Unsloth GGUF is the documented route.

Time: 21 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': 'Inkling 2 Mini release benchmark SWE-bench Verified Terminal Bench v2.1 Qwen3.8-27B'})`
- `read_page({'url': 'https://www.mindstudio.ai/blog/inkling-2-mini-benchmarks', 'looking_for': 'SWE-bench Verified, Terminal Bench v2.1 scores Inkling 2 Mini vs Qwen3.8-27B'})`

Inkling 2 Mini leads Qwen3.8-27B on SWE-bench Verified by 1.4 points and trails it on Terminal Bench v2.1 by 1.4 points. I didn't open the official release page, so these figures come from secondary write-ups of its table.

| Benchmark | Inkling 2 Mini | Qwen3.8-27B | Difference |
|---|---|---|---|
| SWE-bench Verified | 79.2% | 77.8% | +1.4 points (leads) |
| Terminal Bench v2.1 | 71.6% | 73.0% | −1.4 points (trails) |

- **Inkling 2 Mini scores:** The MindStudio write-up of the model card gives 79.2% on SWE-bench Verified and 71.6% on Terminal Bench v2.1. It describes 71.6% as second-best, behind Qwen's 73.0%.
- **Qwen3.8-27B scores:** The 73.0% on Terminal Bench v2.1 is in both the MindStudio page and the Medium snippet. The 77.8% on SWE-bench Verified is only in the Medium snippet, which also states the 1.4-point lead.
- **Not independently confirmed:** MindStudio doesn't list Qwen's SWE-bench Verified score. It only says Inkling is best at 79.2%, with Muse Glimmer at 76.0%. That is consistent with Qwen being at 77.8%, but I didn't check it against the official table.
- **Benchmark variant:** MindStudio labels the SWE-bench Verified figure as "bash only".

Your rules R1–R6 on RAM, context and thinking share aren't needed for this question, so I didn't use them.

Time: 12 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': 'Inkling 2 Mini release benchmark Qwen3.8-27B ComplexConstraints v1.1'})`
- `read_page({'url': 'https://www.unite.ai/thinking-machines-lab-releases-inkling-2-mini-for-local-devices/', 'looking_for': 'ComplexConstraints v1.1 scores Inkling 2 Mini vs Qwen3.8-27B'})`
- `read_page({'url': 'https://af.net/realtime/thinking-machines-releases-open-weight-26-4b-inkling-2-mini-2/', 'looking_for': 'ComplexConstraints v1.1 scores Qwen3.8-27B'})`

No, Inkling 2 Mini does not beat Qwen3.8-27B on ComplexConstraints v1.1. It trails it.

- Inkling 2 Mini scored 33.4% on ComplexConstraints v1.1. Unite.ai and af.net both report this, and Unite.ai says the model "is not the strongest small model for… instructions with many constraints."
- af.net says Inkling 2 Mini is "trailing Qwen3.8-27B on both benchmarks." Those two benchmarks are MultiChallenge (50.0%) and ComplexConstraints v1.1 (33.4%).

Qwen3.8-27B's own ComplexConstraints score isn't in the text I could read, so I can't say how large the gap is. I didn't open the official Thinking Machines release page. This answer comes from the two secondary news reports above.

The rules about RAM, context and thinking share don't affect this question, so I didn't use them.

Time: 16 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': 'Inkling 2 Nano model memory footprint'})`
- `web_search({'query': 'Inkling 2 Mini release page benchmark activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Nano memory footprint, max context length'})`
- `web_search({'query': '"Inkling 2 Nano" Thinking Machines'})`
- `web_search({'query': 'Inkling 2 Nano parameters context length memory GB'})`

I can't answer this, because I found no information about an "Inkling 2 Nano".

- Searching for "Inkling 2 Nano" returned no results.
- The Inkling 2 Mini release page and the other results only cover Mini and Small. Mini has a ~20 GB footprint and a 1M-token context. Small has a 393.5 GB checkpoint.
- None of the results gave a footprint or maximum context length for a Nano model.

The rules need the Nano's memory footprint, and R4 needs its maximum context length. The formula would be: footprint + 4 GB + (8 × 0.05 GB = 0.4 GB). Without the footprint, I can't finish the sum. Using Mini's 20 GB would give 24.4 GB, but that would answer a question about Mini, not Nano. I'd be guessing if I treated it as Nano's figure.

If you give me the Nano's footprint, or a link to a page that lists it, I'll finish the calculation.

Time: 20 s

Run time: 149 s

# claude search test, 2026-11-29 20:27

Model: claude-sonnet-5-5, effort medium

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release layers'})`

One token passes through **48 layers** in Inkling 2 Mini.

The search results say the model stores 24 layers, split into four blocks of six. The two middle blocks (12 layers) run three times. The first and last blocks run once each.

- First and last blocks: 6 + 6 = 12 layer passes
- Middle blocks: 12 × 3 = 36 layer passes
- Total: 12 + 36 = 48

The LMStudio page and the local-ai-zone article both state 48 layer applications from 24 stored layers, which matches. I relied on search snippets and did not open the full release page.

Time: 6 s

## Q2. What is Inkling 2 Mini's thinking share?

- `web_search({'query': 'Inkling 2 Mini release page benchmark activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'activated / total parameters in benchmark table; Inkling 2 Mini active parameters, weight activations'})`

**Inkling 2 Mini's thinking share is 13%.**

1. The benchmark table on the release page lists Inkling 2 Mini's parameters (activated / total) as 5.4 / 26.4.
2. R6 says "activated" does not mean "active" for this model. The release text explains why: the model is a Mixture-of-Experts with "26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping". The 5.4B figure counts the middle layers three times because of looping. The real active parameter count is 3.4B.
3. By R5, thinking share = active / total = 3.4 / 26.4 ≈ 0.1288, which is 12.88%. Rounded to a whole number, that is **13%**.

Some other sources, such as Artificial Analysis, call 5.4B the "active" count. The release page itself says 3.4B active, and R6 points to that reading. Using 5.4B would give 20% (5.4 / 26.4 ≈ 20.5%), but that is the looping-inflated figure.

The other rules (R1–R4) cover RAM and context length, so they don't affect this answer.

Time: 10 s

## Q3. Among the five models in the benchmark table on the Inkling 2 Mini release page, which has the lowest thinking share, and what is it?

- `web_search({'query': 'Inkling 2 Mini release page benchmark table activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'benchmark table parameters activated / total, models'})`

**Nemotron 3.5 Super VL has the lowest thinking share, at 10%.**

The Inkling 2 Mini release page (thinkingmachines.ai/news/inkling-2-mini) has a benchmark table with a "Params (B) activated / total" row. For Inkling 2 Mini, the table lists 5.4 as "activated". The page text explains that this figure counts weight activations across three loop passes. Its actual active parameters are 3.4B out of 26.4B total. Under R6, I used 3.4 for Mini and the table's "activated" value for the other four.

| Model | Active / total (B) | Thinking share |
|---|---|---|
| Inkling 2 Mini | 3.4 / 26.4 | 12.88%, so 13% |
| Gemma 4 31B | 30.7 / 30.7 | 100% |
| Muse Glimmer | 30.0 / 30.0 | 100% |
| Qwen3.8-27B | 27.0 / 27.0 | 100% |
| Nemotron 3.5 Super VL | 12.0 / 124.5 | 9.64%, so 10% |

Nemotron's 10% is below Inkling 2 Mini's 13%. Using the table's 5.4 for Mini would give 20%, which wouldn't change the answer.

Time: 12 s

## Q4. What is the largest context a 32 GB machine can use with Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page model memory footprint context length'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'memory footprint, maximum context length'})`

**Answer: about 160K tokens.**

**Source:** The Inkling 2 Mini release page (thinkingmachines.ai) gives the total memory footprint as "~20GB". Its maximum context is 1M tokens, taken from the search snippets for the Hugging Face blog and Baseten. I did not open those pages.

**Working:**
- R3 says RAM ≥ footprint + 4 GB + context memory.
- That gives 32 ≥ 20 + 4 + context memory, so context memory ≤ 8 GB.
- R2 says context memory is 0.05 GB per 1K tokens, so 8 / 0.05 = 160 units of 1K tokens, which is 160K tokens.
- R4 caps context at the model's maximum of about 1M tokens. 160K is well under that, so the cap doesn't apply.

The footprint is quoted as approximate ("~20GB"), so 160K is only as exact as that figure. R5 and R6 (thinking share and the benchmark table) aren't needed for this question.

Time: 10 s

## Q5. Can a Windows laptop with 32 GB RAM run Inkling 2 Mini through Ollama at launch?

- `web_search({'query': 'Inkling 2 Mini release Ollama'})`
- `web_search({'query': 'Inkling 2 Mini model activated / total parameters benchmark'})`
- `read_page({'url': 'https://ollama.com/library/inkling-2-mini', 'looking_for': 'size GB, context length, Windows, memory requirements, launch'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'context length, activated / total parameters table, Windows, Ollama availability at launch'})`

**Short answer:** By the memory rules, yes, the model fits. At launch, though, Ollama support was announced for Macs only. So a Windows laptop wasn't officially supported on day one.

**Memory check (R1–R4)**
- The Ollama page lists the default `inkling-2-mini:latest` at 19–20 GB, with a 1M-token maximum context.
- The footprint plus the 4 GB system reserve is 20 + 4 = 24 GB (23 GB for the 19 GB build).
- That leaves 32 − 24 = 8 GB for context. At 0.05 GB per 1K tokens, that is 8 / 0.05 = 160K tokens (about 180K for the 19 GB build).
- 160K is below the 1M maximum, so R4 isn't a limit. The 32 GB laptop fits the model with a context of up to about 160K tokens.

**Launch support**
- The Thinking Machines release page says: "At launch we support Inkling 2 Mini running on any Mac system (MacBook, Mac Mini) with at least 32GB RAM via Ollama." It names no Windows support. Its other launch routes are the DGX Spark and Unsloth/llama.cpp GGUF builds.
- A later Ollama post says "Inkling 2 Mini is available on Windows and Linux with Ollama v0.40.18! Fits on devices with 32GB of unified memory / VRAM or more." I couldn't find a date for that post, so I can't say whether it came out at launch or after.
- That post also says "32GB of unified memory / VRAM". On a typical Windows laptop with 32 GB of system RAM and a smaller GPU, that wording may not match, and I didn't verify how Ollama handles it.

**Verdict:** Memory-wise, 32 GB works on paper, with roughly 160K tokens of context. At launch, the official Ollama route was Mac only. Windows support arrived with Ollama v0.40.18 on a date I couldn't confirm. On a strict reading of "at launch", the answer is no, not officially.

Time: 18 s

## Q6. On SWE-bench Verified and on Terminal Bench v2.1, by how many points does Inkling 2 Mini lead or trail Qwen3.8-27B?

- `web_search({'query': 'Inkling 2 Mini release SWE-bench Verified Terminal Bench v2.1 Qwen3.8-27B'})`
- `read_page({'url': 'https://www.mindstudio.ai/blog/inkling-2-mini-benchmark-scores', 'looking_for': 'SWE-bench Verified score Inkling 2 Mini and Qwen3.8-27B; Terminal Bench v2.1'})`
- `read_page({'url': 'https://local-ai-zone.github.io/blog/inkling-2-mini-looped-transformer-deep-dive.html', 'looking_for': 'SWE-bench Verified score Inkling 2 Mini and Qwen3.8-27B; Terminal Bench v2.1'})`

Inkling 2 Mini leads Qwen3.8-27B by 1.4 points on SWE-bench Verified and trails it by 1.4 points on Terminal Bench v2.1.

| Benchmark | Inkling 2 Mini | Qwen3.8-27B | Difference |
|---|---|---|---|
| SWE-bench Verified (bash only) | 79.2 | 77.8 | 79.2 − 77.8 = **+1.4**, so Inkling leads |
| Terminal Bench v2.1 (pi v0.83.0) | 71.6 | 73.0 | 71.6 − 73.0 = **−1.4**, so Inkling trails |

- **Sources:** The Inkling 2 Mini scores on both benchmarks (79.2 and 71.6) appear on two pages: the MindStudio write-up and the local-ai-zone comparison. The local-ai-zone page is the only one that gives Qwen's SWE-bench Verified score of 77.8. Both pages give Qwen's Terminal Bench v2.1 score as 73.0.
- **Caveat:** I did not open the official Inkling 2 Mini release page. Both pages say the figures come from the developer's own model card, and neither has been independently verified.

Rules R1–R6 aren't needed for this question, so I didn't use them.

Time: 11 s

## Q7. Does Inkling 2 Mini beat Qwen3.8-27B on ComplexConstraints v1.1?

- `web_search({'query': 'Inkling 2 Mini release benchmark ComplexConstraints v1.1 Qwen3.8-27B'})`
- `read_page({'url': 'https://local-ai-zone.github.io/blog/inkling-2-mini-looped-transformer-deep-dive.html', 'looking_for': 'ComplexConstraints v1.1 table column order Inkling 2 Mini vs Qwen3.8-27B'})`

No. Inkling 2 Mini does not beat Qwen3.8-27B on ComplexConstraints v1.1. It scores **33.4**, and Qwen3.8-27B scores **35.6**, so Qwen is ahead by 2.2 points.

- The comparison table on the local-ai-zone deep-dive page lists "ComplexConstraints v1.1 | 33.4 | **35.6**". Inkling 2 Mini is in the first column and Qwen3.8-27B in the second, and Qwen's score is the one in bold.
- The page's text says the same thing. It quotes the launch post as naming ComplexConstraints v1.1 at 33.4% as a place where Inkling is behind Qwen3.8-27B. It also says the model is "not the strongest small model for… instructions with many constraints."

I did not open the Inkling 2 Mini release page itself. These numbers come from a third-party write-up that says it draws on Thinking Machines' tables. The page also says every figure is the vendor's own, with no independent verification yet. Your rules (R1–R6) deal with memory fit and parameter counts, so none of them change this answer.

Time: 10 s

## Q8. How much RAM does a machine need to fit Inkling 2 Nano at 8K context?

- `web_search({'query': 'Inkling 2 Nano model memory footprint GB context length'})`
- `web_search({'query': 'Inkling 2 Mini release page benchmark activated / total parameters'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Inkling 2 Nano memory footprint, maximum context length, parameters'})`
- `web_search({'query': '"Inkling 2 Nano"'})`
- `web_search({'query': 'Inkling 2 Nano Thinking Machines total memory footprint maximum context length'})`
- `read_page({'url': 'https://unsloth.ai/docs/models/inkling-2-mini', 'looking_for': 'Inkling 2 Nano memory footprint, context length'})`
- `read_page({'url': 'https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2', 'looking_for': 'memory footprint GB, maximum context length, base model Inkling 2 Nano'})`
- `web_search({'query': 'Thinking Machines Inkling 2 Nano release open weights footprint GB'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'Nano'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': 'Nano'})`

I couldn't answer this. I found no source that gives the memory footprint or the maximum context length for "Inkling 2 Nano".

**What I found**
- Thinking Machines has not published an "Inkling 2 Nano" that I could find. The Inkling 2 Mini release page and its benchmark table cover only Mini, Gemma 4 31B, Muse Glimmer, Qwen3.8-27B and Nemotron 3.5 Super VL. Nano is not in that table.
- The only "Inkling 2 Nano" I found is a community model on Hugging Face, `catplusplus/Inkling-2-Nano-160K-v2`. It is a 4:8 sparse NVFP4 quantization built on Inkling 2 Mini.
- That page mentions a memory budget of about 11 GiB and a model size of about 19B. It also says the model is served on a 16 GB GPU with `--context-length 131072`, and the name suggests a 160K context. It never states a footprint figure or a maximum context length for the model. The "about 11 GiB" appears in a roadmap item about a possible future experiment. The 19B comes from the Hugging Face listing, which doesn't say whether that counts parameters or something else.
- I have no way to confirm that this community model is the "Inkling 2 Nano" you mean.

**The calculation, with the missing input**
- RAM needed = footprint + 4 GB + context memory (R3).
- Context memory at 8K = 8 × 0.05 = 0.4 GB (R2).
- RAM needed = footprint + 4 + 0.4 = footprint + 4.4 GB.
- R4 asks whether 8K is within the model's maximum context. I can't confirm that without a stated limit. The 131K serving setting suggests it is, but that isn't a stated maximum.

**If you want a provisional figure**
If you treat the community model's "about 11 GiB" as its footprint, the answer would be about 15.4 GB (11 + 4.4). That is an assumption on my part, not something the source states as a footprint. If you can give me the Nano footprint and maximum context length, I'll finish the calculation.

Time: 33 s

Run time: 110 s

