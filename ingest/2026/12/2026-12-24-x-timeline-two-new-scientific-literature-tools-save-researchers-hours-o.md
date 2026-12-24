---
title: 'Two new scientific literature tools save researchers hours of manual checking:

  🔘'
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/GoogleDeepMind/status/2135813350227591401
author: '@GoogleDeepMind'
date_published: '2026-12-23'
date_captured: '2026-12-24'
ingest_method: x
model: claude-sonnet-5
---

# Two new scientific literature tools save researchers hours of manual checking:
🔘

## Insights

- Google DeepMind's Antigravity platform adds two agentic tools for scientific research: Dataset Curator (extracts structured data from papers/figures/supplements into spreadsheets with source provenance) and Citation Checker (verifies references exist and that cited text actually supports claims made about it).
- Dataset Curator addresses a specific failure mode of plain LLMs: silent schema assumptions, stopping after abstracts, missing supplementary files (.xlsx, .cif), and dropping rows from tables spanning page breaks — manual curation that took "hundreds of expert hours" is now compressed into hours.
- Benchmarked across 1,036 papers in 12 fields, top model (Gemini 4 Carbon) hit 0.65 F1 at ~$1.05/paper; a cheaper model (Neon) reached 0.63 F1 at ~$0.38/paper — accuracy is good but far from perfect, and costs/accuracy tradeoffs are being made explicit.
- Citation Checker runs a two-tier audit: existence (cross-referencing CrossRef/OpenAlex/web search) and entailment (does the cited paper's text actually support the claim) — targeting both fabricated references and real-but-misattributed claims, a growing risk as AI enters writing workflows.
- Citation existence check scored 90.2% precision / 70.1% recall; claim verification reached 95.1% precision / 76.2% recall — tools catch many errors but still require human review, especially for "inconclusive" claims.
- Multiple researcher testimonials describe using these tools to expand existing scientific databases (plant immune receptors, food species records, shark life-history data) by hundreds to thousands of entries in days rather than months, and to catch citation errors in theses and manuscripts that manual review missed.

## Quote

> Rather than replacing human judgment, our goal is to help researchers work alongside the agent to make these checks for themselves.
