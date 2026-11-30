# claude, 2026-11-28 15:10

## Q1. How many layers does one token pass through in total in Inkling 2 Mini?

- `web_search({'query': 'Inkling 2 Mini release page layers'})`
- `read_page({'url': 'https://thinkingmachines.ai/news/inkling-2-mini/', 'looking_for': 'layers, blocks, run three times, total layers per token'})`

One token passes through **48 layers** in Inkling 2 Mini. This comes from the Inkling 2 Mini release page (thinkingmachines.ai/news/inkling-2-mini/).

- The model stores 24 layers, split into four blocks of 6 layers.
- The first and last blocks run once each, which is 6 + 6 = 12 layer passes.
- The two middle blocks, 12 layers in all, run three times each, which is 12 × 3 = 36 layer passes.
- The total is 12 + 36 = 48.

The release page states this directly: "48 layer applications per token from 24 stored layers."

Time: 9 s

