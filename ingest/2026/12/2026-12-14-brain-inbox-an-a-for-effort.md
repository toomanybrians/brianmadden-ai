---
title: An A for Effort
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: ''
author: Tomasz Tunguz <blog@tomtunguz.com>
date_published: '2026-12-11'
date_captured: '2026-12-14'
ingest_method: email
model: claude-sonnet-5
---

# An A for Effort

## Insights

- Once local (on-device) model capability catches up to cloud models in raw intelligence, "effort" (i.e., reasoning/thinking time) becomes the key differentiator rather than access to cloud compute.
- Across 17 models tested, model size/architecture beats increased thinking effort: larger models gain much more intelligence from higher effort settings than smaller ones.
- A laptop-scale model (Qwen 4 35B, which activates only ~3B parameters per token) stays flat in performance even at max effort, because it falls below a roughly 7B-active-parameter threshold where longer reasoning starts paying off; cloud models like Gemini and GPT-6 show large gains from the same effort increase.
- Increasing effort from lowest to highest setting raises per-task cost dramatically and unevenly — from 1.4x (Qwen) to nearly 20x (Claude Sonnet 5.5) — with roughly 1.7x cost increase per step on average.
- Vendors convert extra effort into intelligence gains at very different rates: ~5 points per step for Google, ~2.5 for Anthropic, but only ~1.3 for OpenAI on the cited intelligence index.
- Practical implication: running a larger model at low/medium effort often beats maxing out a smaller model's effort, both in the cloud (better score per dollar) and on a laptop (better score per token/RAM budget).

## Quote

> High effort is sold as if it were a fixed amount of thought. It is not.
