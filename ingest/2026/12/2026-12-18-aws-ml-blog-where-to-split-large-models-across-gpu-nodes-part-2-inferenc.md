---
title: 'Where to split large models across GPU nodes, Part 2: Inference'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-2-inference/
author: Andrew Smith
date_published: '2026-12-17'
date_captured: '2026-12-18'
ingest_method: feed
model: claude-sonnet-5
---

# Where to split large models across GPU nodes, Part 2: Inference

## Insights

- AWS frames LLM inference infrastructure as a decision tree rather than a single best practice: replicate on one node if the model fits, use pipeline parallelism across nodes only when it doesn't, keep expert parallelism node-local unless forced wide, and disaggregate prefill/decode only for latency-sensitive, prompt-heavy traffic (e.g., long agent contexts).
- Splitting a model across nodes when it doesn't need to be split actively hurts performance — one node running DeepSeek-V3 matched or beat two-node layouts on throughput per GPU, undercutting a naive "more GPUs/nodes is better" assumption.
- For genuinely oversized models (e.g., Kimi K2 at ~1TB of weights), the configuration choice is consequential: pipeline parallelism across two nodes delivered up to ~39% lower time-per-token than tensor-parallel-16, and multi-node capacity mainly buys throughput, not speed, at higher concurrency.
- Disaggregating prefill and decode phases trades throughput for stability: it held a flat ~13ms time-per-token even under bursty 100k-token prompts, while standard replicas saw per-token latency balloon up to 5x under the same load — directly relevant to agentic workloads with long, variable prompts.
- Physical network placement still matters at small scale: replicas split across distant network nodes (vs. co-located ones) added 4–5% latency per token when using cross-node tensor parallelism, a cost largely absent when using pipeline parallelism instead.
- The piece is explicit that this inference-layer problem is structurally different from training (covered in Part 1), where placement "barely mattered" — serving workloads are far more sensitive to network topology and layout choices.

## Quote

> Layout shows up in time per token, and in some layouts placement does too.
