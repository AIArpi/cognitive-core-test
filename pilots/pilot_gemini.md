# gemini, 2026-11-28 15:11

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini"'})`
- `read_page({'looking_for': 'layers looped transformer middle layers architecture total layers per token', 'url': 'https://thinkingmachines.ai/news/inkling-2-mini/'})`
- `read_page({'looking_for': 'layers looped transformer middle layers architecture total layers per token', 'url': 'https://huggingface.co/thinkingmachines/Inkling-2-Mini'})`

One token passes through **48** layers in total in Inkling 2 Mini.

### Working
According to the Inkling 2 Mini release page (`thinkingmachines.ai/news/inkling-2-mini/`) and Hugging Face model card (`thinkingmachines/Inkling-2-Mini`):

* **Total stored layers:** 24 layers, divided into 4 blocks of 6 layers each.
* **First block (6 layers):** Runs once $\rightarrow 6 \times 1 = 6$ layers.
* **Middle two blocks (12 layers):** Run three times with shared weights $\rightarrow 12 \times 3 = 36$ layers.
* **Last block (6 layers):** Runs once $\rightarrow 6 \times 1 = 6$ layers.

$$\text{Total layer applications per token} = 6 + 36 + 6 = 48$$

Both sources also explicitly state this total as **"48 layer applications per token"** from the 24 stored layers.

Time: 11 s

