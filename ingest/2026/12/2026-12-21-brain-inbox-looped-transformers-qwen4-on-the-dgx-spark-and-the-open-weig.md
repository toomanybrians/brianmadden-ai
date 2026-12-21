---
title: Looped Transformers, Qwen4 on the DGX Spark, and the Open-Weight Gap
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://sebastianraschka.substack.com/p/roundup-looped-transformers-qwen4
author: '"Sebastian Raschka, PhD from Ahead of AI" <sebastianraschka@substack.com>'
date_published: '2026-12-19'
date_captured: '2026-12-21'
ingest_method: email
model: claude-sonnet-5
---

# Looped Transformers, Qwen4 on the DGX Spark, and the Open-Weight Gap

## Insights

- Open-weight LLMs now trail the proprietary frontier by roughly 2-6 months depending on measurement date, with the gap fluctuating (e.g., ~93-106 days for Kimi K3.1 Pro as of early-mid December), rather than closing or widening consistently.
- Model benchmark comparisons are highly sensitive to the evaluation harness used: DeepSeek V4.1 Flash scored notably lower on Artificial Analysis's generic harness than on its own native harness, partly because the generic setup lacked context compaction and caused ~41% of attempts on one benchmark to fail by hitting token limits.
- Industry architecture trends show a clear shift away from full attention in every layer toward hybrid or fully sparse/recurrent attention designs (e.g., Gated DeltaNet, Mamba-2, sliding-window, sparse attention), aimed at making long-context use (long documents, large codebases, agentic tool-calling) computationally and memory cheaper.
- "Looped transformers" (reusing a subset of layers multiple times per token) are emerging as a distinct architecture trend — they don't inherently add more reasoning capacity than equivalent added layers, but experiments show looped models can trade worse raw perplexity for better performance on tasks like math word problems.
- A debate is surfacing around open research norms: contributors note that major labs (US and Chinese) have historically built directly on each other's published techniques (RoPE, GRPO, MLA, RMSNorm, DeltaNet), raising tension when a leading lab calls for protecting "algorithmic secrets" after benefiting from open publication itself.
- Pre-training improvements (measured via log-perplexity/loss) still appear to meaningfully underpin downstream benchmark gains even as public attention has shifted to post-training methods like reinforcement learning with verifiable rewards and agent harness engineering.

## Quote

> Anthropic has benefited enormously from publicly available research, including the original Transformer architecture, scaling laws...
