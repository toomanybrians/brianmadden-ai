---
title: 'Introducing EFAv5: Nearly a decade of engineering on AWS Nitro'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/introducing-efav5-nearly-a-decade-of-engineering-in-the-making/
author: Brian Barrett
date_published: '2026-12-21'
date_captured: '2026-12-22'
ingest_method: feed
model: claude-sonnet-5
---

# Introducing EFAv5: Nearly a decade of engineering on AWS Nitro

## Insights

- AWS frames EFAv5's design lineage as a continuous trade-off resolution: delivering on-prem-fabric-level performance (low latency, high message rate) while preserving cloud properties (multi-tenancy, elasticity, live updates, no maintenance windows) — a tension it says on-prem HPC fabrics and cloud TCP each failed to solve alone.
- Core architectural bet is SRD (Scalable Reliable Datagram), which deliberately relaxes packet ordering to allow multipath routing; AWS argues this trades strict ordering (handled at a higher layer when needed) for faster failure recovery, more even bandwidth utilization, and reduced "noisy neighbor" effects — a different philosophy than traditional lossless, in-order fabrics.
- The stated workload shift driving this release: dense, rhythmic training collectives are giving way to sparse mixture-of-experts all-to-all traffic and point-to-point transfers for disaggregated inference (separating prefill/decode, moving KV cache) — inference networking patterns are now described as "predominant" over training patterns.
- Quantified generational claims: EFAv5 claims up to 10x message-rate improvement and 4x throughput vs EFAv4, 1.6 Tbps EFA bandwidth per GPU, 115.2 Tbps per P7n UltraServer, and scaling to 900,000+ interfaces in a single flat VPC with SRD functioning across distances up to 800 miles within an Availability Zone.
- Cross-generation interoperability is positioned as a strategic design constraint (every EFA generation can talk to every other), explicitly enabling mixed-instance disaggregated inference deployments — pooling prefill, decode, cache, and general-purpose compute across different hardware generations without rearchitecting the networking stack.
- Software ecosystem integration is emphasized as a go-to-market lever: native EFA support now ships in vLLM, SGLang, TensorRT-LLM, NVIDIA Dynamo/NIXL, and Mooncake, aiming to make high-performance networking transparent to inference-serving frameworks rather than requiring custom integration work.

## Quote

> SRD transparently routes around failures extremely quickly, usually invisibly to the application.
