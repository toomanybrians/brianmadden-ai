---
title: 'Where to split large models across GPU nodes, Part 1: Training'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-1-training/
author: Andrew Smith
date_published: '2026-12-17'
date_captured: '2026-12-18'
ingest_method: feed
model: claude-sonnet-5
---

# Where to split large models across GPU nodes, Part 1: Training

## Insights

- Benchmarks on two p5en.48xlarge nodes (16 H200 GPUs) show model "layout" (how parallelism is split across GPUs) dominates multi-node training performance — one configuration choice cost 47% of throughput, while physical node placement cost well under 1%.
- A silent failure mode exists: if NCCL falls back from EFA (AWS's high-speed networking) to plain TCP sockets, a job still completes but runs up to 64% slower, with no error raised — teams can be leaving massive performance on the table without knowing it.
- The core technical recommendation: keep tensor parallelism (which communicates every layer) confined within a single node's fast NVLink/NVSwitch fabric, and only let data/pipeline parallelism cross the slower inter-node network (EFA), which has roughly 1/9th the bandwidth of intra-node links.
- Most of the cost of "wrong" layout isn't actually network latency — it's inefficiency from splitting matrix multiplications too finely across more GPUs, which carries a fixed per-operation cost regardless of whether communication crosses nodes or not.
- Where nodes physically sit in the network ("topology") barely matters for training workloads in these tests (a 27% latency gap between near/far node pairs produced statistically insignificant throughput differences), contrasting with the article's claim that placement will matter more for inference (covered in a planned Part 2).
- Provides concrete operational workflow/tooling (AWS sample repos, Kubernetes/Slurm configs, monitoring via CloudWatch/Prometheus) for diagnosing and enforcing correct GPU-cluster configuration — positioned as a reusable checklist rather than one-off tuning.

## Quote

> As a cluster grows, some of its nodes also sit closer together in the network than others.
