---
title: 'Amazon Ergo: The Bedrock Clause'
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://julsimon.substack.com/p/amazon-ergo-license-bedrock-clause
author: Julien Simon from The AI Realist <julsimon@substack.com>
date_published: '2026-12-03'
date_captured: '2026-12-04'
ingest_method: email
model: claude-sonnet-5
---

# Amazon Ergo: The Bedrock Clause

## Insights

- Amazon released a 1.1-trillion-parameter model (Ergo) marketed as "free" and "open-weights," but its license (the "Bedrock Clause") requires any API host with combined gross revenue over $20 million/year to sign a separate agreement with Amazon before offering it — a clause not disclosed in the launch post or model card, and added to AWS's own FAQ only after press coverage.
- This reflects a broader pattern: Moonshot (Kimi) and Meta (Muse Spark Open) use nearly identical $20M revenue-threshold clauses in their "open" model licenses, suggesting "open-weights" is increasingly a marketing term that coexists with commercial gating aimed at large hosting competitors, not individual users or small businesses.
- The strategic logic resembles Nvidia's playbook (give away free models to drive demand for proprietary infrastructure) but inverted: Amazon sells the cloud infrastructure the model runs on, so the licensing clause functions to steer large-scale commercial hosting back onto Amazon's own platform (Bedrock) rather than competitors.
- Despite "open" licensing, actual usability has real-world constraints that look like lock-in: no in-region EU inference (EU users are routed through a "Global" profile), and the fastest serving tier ("Turbo," ~2,200 tokens/sec) runs only on Amazon's own unreleased Trainium3SR chips, unavailable elsewhere until at least 2027.
- Technically, Ergo is assessed as a "catch-up" model — it reuses DeepSeek-V3's expert/routing architecture with no novel attention or routing mechanism, and underperforms rival model Kimi K3.1 Pro on most public coding, science, and professional-work benchmarks; its efficiency claims only hold against an older Kimi model.
- Amazon's own prior closed models (Titan, Nova) failed to gain significant enterprise market share (Nova reportedly under 5% per a mid-2025 survey), and the piece frames Ergo's open release, paired with proprietary fast-tier hardware, as a second attempt by Amazon to compete primarily on infrastructure/price rather than model quality.

## Quote

> Old chassis, new engine. A model that trails on quality and adds no new mechanism has to win somewhere else.
