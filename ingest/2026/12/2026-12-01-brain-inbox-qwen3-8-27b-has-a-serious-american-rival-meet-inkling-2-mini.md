---
title: Qwen3.8-27B has a serious American rival. Meet Inkling 2 Mini.
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://evalsignal.xyz/campaign/6256c1da-7498-4d2e-b3de-ea15b0fe9e6e/ff779425-3a22-47e4-965d-bf0e1f18a567
author: EvalSignal <newsletter@evalsignal.xyz>
date_published: '2026-12-01'
date_captured: '2026-12-01'
ingest_method: email
model: claude-sonnet-5
---

# Qwen3.8-27B has a serious American rival. Meet Inkling 2 Mini.

## Insights

- Thinking Machines Lab released Inkling 2 Mini, an Apache 2.0-licensed open-weight model positioned as a direct rival to Qwen3.8-27B in the same size class, challenging Qwen's position as the default local model for coding, tool use, and vision tasks.
- Architecturally the two differ: Qwen is a dense 27B model, while Inkling is a 26.4B mixture-of-experts model with 3.4B active parameters per token that runs middle layers three times per token (~5.4B effective weight activations) — less compute than raw parameter count suggests, though full checkpoint memory is still required.
- On vendor-reported launch benchmarks, Inkling leads on coding (DeepSWE, SWE-bench Pro), search (BrowseComp), tool use (MCP Atlas), and screen grounding (ScreenSpot Pro), while Qwen leads on Terminal-Bench and AutomationBench — results aren't from a single fixed harness, so comparisons are approximate.
- An independent test (Agnify) on 300 grounded video questions found the two models effectively tied on accuracy, but Inkling completed a 50-question timed subset notably faster (24.2 vs 30.3 minutes) on the same hardware.
- Separately, OpenFal, a new MIT-licensed local inference server, offers a fal-style API for image/video generation (supporting Qwen-Image 2.1, Wan 2.2, MiniMax H3), trading some speed for substantially lower peak VRAM usage compared to ComfyUI in tested configs.
- The piece frames this as expanding local-model optionality rather than a clear winner: Inkling is worth testing against Qwen for coding/search/agent tasks, but existing workflows shouldn't be swapped without head-to-head testing.

## Quote

> The news isn't that Qwen lost its crown. It's that there is now another model worth testing on your own tasks.
