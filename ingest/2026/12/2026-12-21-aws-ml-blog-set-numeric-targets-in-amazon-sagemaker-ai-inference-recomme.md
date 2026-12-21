---
title: Set numeric targets in Amazon SageMaker AI inference recommendations
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/set-numeric-targets-in-amazon-sagemaker-ai-inference-recommendations/
author: Mona Mona
date_published: '2026-12-18'
date_captured: '2026-12-21'
ingest_method: feed
model: claude-sonnet-5
---

# Set numeric targets in Amazon SageMaker AI inference recommendations

## Insights

- AWS SageMaker AI inference recommendations now accept numeric performance targets (a specific latency ceiling, throughput floor, or cost ceiling) rather than only a directional optimization goal (lowest cost/latency, highest throughput) — previously the tool couldn't identify which configuration meets a hard requirement at minimum cost.
- The system benchmarks candidate deployment configurations (instance type + tensor-parallel layout) on real GPU instances, judges each MET/NOT_MET against the stated target, and ranks MET options by cost (or ranks by closeness if nothing meets the target).
- Four target types are supported: time-to-first-token latency, end-to-end request latency (p50/p90), requests-per-second floor, and cost-per-million-output-tokens ceiling — covering the most common production SLOs for generative AI serving.
- An optional "OptimizeModel" step can tune GPU kernels or apply speculative decoding (via a trained draft model or the model's native multi-token-prediction head) before benchmarking, which can let a configuration meet a target with fewer GPU copies at the same hourly price.
- The tool explicitly surfaces *why* a configuration failed to meet a target (e.g., GPU budget too low for required concurrency) and suggests what to change, rather than just returning a pass/fail score.
- Worked example: a ~120B-parameter MoE model needed 6 GPUs (3 instances) rather than 2 to meet an 8.5-second p90 latency SLO at 48 concurrent requests, costing about $31/hour — illustrating that capacity-right-sizing against a real SLO can differ substantially from naive cost- or latency-optimized picks (one path was ~4x pricier for no requirement-driven reason).

## Quote

> Optimizing for lowest latency returns the fastest option, at about four times the price of the option you need.
