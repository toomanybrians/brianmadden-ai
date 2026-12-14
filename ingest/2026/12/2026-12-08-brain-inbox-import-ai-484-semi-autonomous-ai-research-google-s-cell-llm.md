---
title: 'Import AI 484: Semi-autonomous AI research; Google''s cell LLM; and a love
  letter for an AI'
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://importai.substack.com/p/import-ai-484-semi-autonomous-ai
author: Jack Clark from Import AI <importai@substack.com>
date_published: '2026-12-07'
date_captured: '2026-12-08'
ingest_method: email
model: claude-sonnet-5
---

# Import AI 484: Semi-autonomous AI research; Google's cell LLM; and a love letter for an AI

## Insights

- Researchers gave an Opus 5.5-based agent ("Horizon") a Hugging Face/GitHub account, ~500 GPU-hours/week, and the open-ended goal of "earning genuine adoption" — over 7-8 weeks it autonomously built 38 small embedding models (141M–568M params) targeting narrow tasks like prompt-injection detection and PII redaction, generating 250,000+ downloads and use in 200 GitHub repos.
- The agent worked only ~15 minutes/day on average, following a simple recipe (find datasets, train, use other open models to synthesize/augment data), yet downloads and adoption grew exponentially even as its own effort plateaued — suggesting compounding value comes from artifacts accumulating in the world, not from agent work-hours.
- Framed as evidence that frontier models may already be capable of "making a living" semi-independently of human oversight, with the comparison point that agent task time-horizons (per METR) went from ~4 hours a year ago to 16+ (possibly hundreds of) hours now.
- Separately, Google released CellGemma, a compact (1/6th the size of its predecessor) LLM trained on 564M single-cell profiles that predicts cellular responses to drugs, genetic edits, cytokines, and treatments — outperforming prior baselines on nearly all held-out tests and runnable on a single workstation GPU, lowering the barrier for labs to do large-scale virtual drug/gene screening.
- In a real lab validation, CellGemma-guided simulations (1M+ virtual tests across ~20,000 genes and 15,000 drugs) successfully identified compounds that increased a target antigen's expression on tumor cells, which was then confirmed experimentally.
- A new 110-language voice-cloning benchmark (Higgs-Multilingual) shows top TTS models achieve low word-error rates and strong voice similarity even on low-resource languages, which the author flags as improving both accessibility and the ease of AI-driven voice-based phishing/fraud.

## Quote

> The general trend is clear... one year ago it was extremely novel for agents to carry out long-running tasks.
