# gpt, 2026-11-28 15:10

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': '"Inkling 2 Mini" model layers token'})`
- `web_search({'query': '"Inkling 2 Mini" "activated" total parameters model'})`
- `web_search({'query': '"Inkling 2 Mini" model language layers'})`
- `read_page({'url': 'https://huggingface.co/blog/inkling2mini', 'looking_for': '24 decoder layers 12 middle layers three times loop 48 layer visits'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'layers looped three times 24 48 architecture'})`

A token passes through **48 layer applications** in total.

Inkling 2 Mini has 24 distinct layers: the first 6 run once, the middle 12 run three times, and the last 6 run once. So:

**6 + (12 × 3) + 6 = 48**

The repeated passes reuse the same middle-layer weights. [Source: Inkling 2 Mini release page](https://thinkingmachines.ai/news/inkling-2-mini/)

Time: 24 s

