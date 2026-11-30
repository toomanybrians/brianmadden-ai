---
title: 'AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive'
source: SemiAnalysis
source_id: semianalysis
source_url: https://newsletter.semianalysis.com/p/trainium3-inferencex
author: Kimbo Chen
date_published: '2026-11-27'
date_captured: '2026-11-30'
ingest_method: feed
model: claude-sonnet-5
---

# AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive

## Insights

- Trainium3 (AWS's custom AI chip) now matches or beats Nvidia's GB300 on cost-to-generate-tokens in production benchmarks, and SemiAnalysis attributes this to microarchitectural design choices, not just AWS's cheaper supply chain.
- On a real-world agentic coding workload benchmark, Trainium3 (paired with vLLM) delivered the best performance-per-dollar of any chip tested except Nvidia's next-gen Vera Rubin, and at a common interactivity target it produced 73.5% profit margins vs. 53% for the best GB300 configuration.
- Trainium3 achieves this despite having far less raw compute (17% of Blackwell Ultra's FP4 flops) and less memory bandwidth/capacity, suggesting architecture and software efficiency can compensate for being behind on raw spec sheets.
- The piece argues Trainium was designed "ground-up" around tile-based computation for ML workloads, in contrast to Nvidia GPUs, which evolved by bolting AI-specific hardware onto a graphics-rendering foundation.
- Anthropic's performance engineers are cited praising Trainium's profiling/debugging tools as superior to Nvidia's, a software/tooling advantage layered on top of the hardware economics.
- The analysis frames chip-level cost efficiency as directly shaping inference gross margins — a lens relevant to how AI providers price and profit from deployed models at scale.

## Quote

> Trainium3 behaves the way the physics says it should.
