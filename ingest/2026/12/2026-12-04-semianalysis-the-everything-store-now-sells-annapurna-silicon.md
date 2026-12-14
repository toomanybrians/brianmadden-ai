---
title: The Everything Store Now Sells Annapurna Silicon
source: SemiAnalysis
source_id: semianalysis
source_url: https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna
author: Myron Xie
date_published: '2026-12-04'
date_captured: '2026-12-04'
ingest_method: feed
model: claude-sonnet-5
---

# The Everything Store Now Sells Annapurna Silicon

## Insights

- Amazon is shifting Annapurna (its silicon group) toward selling chips externally on a merchant basis rather than only renting them via AWS; Trainium3 external sales are planned for next year, following a December 2025 reorg that put Annapurna under its own P&L reporting directly to CEO Andy Jassy rather than AWS's CEO.
- Amazon released Ergo, a 1.1T-parameter MoE open-weights model (55B active), described as architecturally conservative — it skips recent innovations (attention sink, hyper-connections) but uses ReLU² FFNs (unusual for frontier models) and a variance-preserving residual gate, prioritizing clean data pipelines over novel architecture.
- Trainium3SR, a new SRAM-based low-latency decode chip, gives Amazon an in-house alternative to Cerebras wafer-scale systems and Nvidia's Groq LPX; it packs 4GB SRAM per chip (far more than Groq's 500MB) via a 4-die MCM package, trading compute density for massive SRAM capacity suited to decode-only workloads.
- The Trn3SR system uses a DDR5 DRAM pool (not just SRAM) to decouple prefill timing from decode, enable millisecond-scale user swapping, and handle KVCache via a "push" model from prefill workers — a different design philosophy than Groq (KVCache stays on GPU) or Cerebras (everything on-wafer).
- Amazon's economics argument: since AWS only pays BOM cost for its own chips versus ~70%+ gross margins customers pay for Nvidia/Groq systems, Amazon has significant room to undercut merchant silicon competitors on price while still profiting.
- Trainium4 (not yet taped out) is specced at 10x the FP4 compute of Trainium3, partly from AI-assisted chip design (using "Opus" to find 30% better energy efficiency) — cited as part of a broader trend of AI tools being used in semiconductor design.
- Graviton5's new X9gdz instance line targets commercial EDA workloads (chip simulation, place-and-route) by disabling half its cores to boost single-thread frequency, claiming meaningful speed gains over AMD's previous-gen EPYC chip — though the comparison predates AMD's newer Zen 6 release.

## Quote

> Your margin is my opportunity.
