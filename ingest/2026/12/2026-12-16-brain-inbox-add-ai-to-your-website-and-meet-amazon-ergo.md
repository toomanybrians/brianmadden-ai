---
title: Add AI to your website - and meet Amazon Ergo
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://evalsignal.xyz/campaign/0b1de251-2059-4f1e-927f-9f33d8a414c5/ff779425-3a22-47e4-965d-bf0e1f18a567
author: EvalSignal <newsletter@evalsignal.xyz>
date_published: '2026-12-15'
date_captured: '2026-12-16'
ingest_method: email
model: claude-sonnet-5
---

# Add AI to your website - and meet Amazon Ergo

## Insights

- Embedding a conversational assistant directly on a webpage (via a script tag, no visitor install required) lets users ask synthesis questions — e.g., computing total cost for a billing scenario — that a static page can describe but not directly answer.
- Two embed modes exist: a default "reads the current page" mode for answering questions from visible content, and a RAG-based mode that retrieves from an indexed external source (book, manual, support archive) when answers aren't on the page itself.
- Suggested practice: test an on-page assistant against the hardest question the existing page content can already answer, and confirm it correctly says "I don't know" rather than guessing, before investing in a separate knowledge base.
- Amazon's new open-weight coding/agent model (Ergo) achieves roughly comparable benchmark results to a much larger competitor (Kimi K3.1 Pro) while using about 40% of the parameters and checkpoint size — beating it on some tests (internal SWE benchmark, FrontierSWE v2) and losing badly on others (Terminal-Bench, 17-point gap).
- On a cost-per-task basis, Ergo reportedly completes tasks faster (14.3 vs 21.7 minutes) and cheaper (~11% less) than Kimi on one internal benchmark, though both remain far behind a top-tier model (Opus 5.5) on the hardest test cited.
- The broader argument: AI inference cost reduction doesn't require new models to beat top-tier ones outright — a "good enough for routine work" open model can offload most tasks and reserve expensive premium models only for hard cases, which in turn pressures premium API pricing over time.

## Quote

> "You don't need an open-weight model to beat Opus everywhere to save money."
