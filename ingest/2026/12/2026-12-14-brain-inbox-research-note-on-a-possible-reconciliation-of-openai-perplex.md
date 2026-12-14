---
title: Research note on a possible reconciliation of OpenAI perplexity data and agentic
  capability measures
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://metr.substack.com/p/2026-12-05-possible-explanation-for-trend-break-discrepancies
author: METR <metr@substack.com>
date_published: '2026-12-11'
date_captured: '2026-12-14'
ingest_method: email
model: claude-sonnet-5
---

# Research note on a possible reconciliation of OpenAI perplexity data and agentic capability measures

## Insights

- METR researchers propose that AI model capability has two separable components: "within-token" strength (quality of computation per token, proxied by base-model log-perplexity) and "across-token" strength (ability to use multiple tokens via reasoning, proxied by typical output tokens used on agentic benchmarks).
- This split may explain why OpenAI's recent sharp drop in base-model perplexity hasn't produced a matching jump in aggregate capability scores (ECI, MCI): gains in raw "model IQ" and gains in reasoning/agentic token-use efficiency appear to be trading off rather than compounding right now.
- A fitted model suggests concrete exchange rates: roughly a 0.05 drop in log-perplexity or a 4.2x increase in typical output tokens each correspond to ~10 ECI points — implying perplexity and reasoning-token scaling are currently substitutable paths to capability gains.
- The same analysis applied to Anthropic models shows a much smoother, less bifurcated trend — Anthropic hasn't shown the same perplexity trend-break, nor the sharp pivot between the two capability components seen in OpenAI's model history.
- Researchers explicitly flag that "typical output tokens used" is a weak proxy for reasoning quality since token-efficient models would look stagnant even while improving — the measurement may systematically undercount gains in newer, more efficient models.
- The authors note the absence of a trend break in current agentic benchmarks doesn't rule out one occurring later; it's possible both components (raw perplexity gains and reasoning-scaling gains) could accelerate simultaneously, producing a future capability jump.
- A reader comment flags that the output-token proxy conflates willingness to use tokens with ability to use them — a model's token spending is partly a policy choice, not just a capability signal, since it's constrained by budgets the model itself can set.

## Quote

> We would like to be able to measure and notice sudden AI R&D acceleration.
