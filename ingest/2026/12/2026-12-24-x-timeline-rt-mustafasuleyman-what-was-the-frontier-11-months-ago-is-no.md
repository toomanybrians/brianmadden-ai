---
title: 'RT @mustafasuleyman: What was the frontier 11 months ago, is now open-weight
  and'
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/paulroetzer/status/2135755268977766859
author: '@paulroetzer'
date_published: '2026-12-23'
date_captured: '2026-12-24'
ingest_method: x
model: claude-sonnet-5
---

# RT @mustafasuleyman: What was the frontier 11 months ago, is now open-weight and

## Insights

- Epoch AI's Capabilities Index (ECI) shows open-weight models small enough to run on a 48GB laptop have, since January 2024, lagged the closed-model frontier by an average of 11.2 months — but the gap is widening (6.3 months in early 2024 vs. 16.2 months by December 2026) because small open models improve at ~13.5 ECI points/year versus ~17.2 for the frontier.
- The capability gap varies sharply by task type: small open models are close behind on agentic coding and STEM reasoning (roughly 5–7 months lag on Terminal-Bench, FrontierCode, CritPt v2) but lag by ~28 months on offline factual recall (SimpleQA Verified).
- Offline factual recall scales almost entirely with parameter count rather than release date/recency of training — log(parameters) explains 73% of SimpleQA Verified score variance, while release date explains almost none, implying small models structurally can't match frontier recall regardless of training-technique improvements.
- Architectural innovations (multi-token prediction, offloaded n-gram lookup tables, sparse/linear attention, layer looping, mixture-of-experts) are what's making large-context, agentic workloads practical on consumer laptop hardware.
- Practical test: three top under-40B models (Meta's Muse Glimmer 1.5, Thinking Machines' Inkling 2 Mini, Alibaba's Qwen4 35B-A3B) completed a ~1-hour coding-agent task on a $3,299 MacBook Pro with 256K-token context, at throughput ranging 38–157 tokens/sec.
- Quantization to fit laptop memory constraints showed little to no consistent capability penalty in tested cases (e.g., Gemma 4 31B IT: 145.9 full precision vs. 145.4 at 4-bit).
- Projection: if trends hold, a laptop-sized open model could reach current top-frontier-model (Claude Fable 5) performance by roughly mid-2027.

## Quote

> What was the frontier 11 months ago, is now open-weight and runs on a high-end laptop. — @mustafasuleyman
