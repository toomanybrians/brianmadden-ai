---
title: Analysis of limiting pre-training perplexity as a pacing proposal
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://aifutures1.substack.com/p/analysis-of-limiting-pre-training
author: The AI Futures Project <aifutures1@substack.com>
date_published: '2026-12-02'
date_captured: '2026-12-03'
ingest_method: email
model: claude-sonnet-5
---

# Analysis of limiting pre-training perplexity as a pacing proposal

## Insights

- OpenAI's chief scientist Jakub Pachocki proposed capping AI development using pre-training perplexity limits (a measure of model quality) until AI monitoring/understanding capabilities reach some threshold — a concrete "pacing" mechanism rather than a vague safety commitment.
- The analysis flags perplexity as gameable: a model could technically avoid using certain tokens to inflate perplexity scores while remaining highly capable, meaning enforcement would require either trust in AI labs' good faith or technical auditors capable of inspecting training code/data and running "elicitation" passes to surface hidden capabilities.
- A key structural problem with any capability pause is "overhang" — if algorithmic progress continues to be discovered but not deployed, that progress can leak, be stolen (e.g., by China), or enable rapid catch-up growth once a cap is lifted or broken.
- The authors argue current pre-training may already be "good enough" that post-training alone could produce a superhuman AI researcher, meaning a perplexity cap wouldn't meaningfully block continued capability advances.
- Despite acknowledging the proposal is incomplete and only partial, the authors land net-positive on it — provided it's paired with limits on unused algorithmic progress, compute reallocation away from R&D, and internal deployment lags ("waiting periods").
- Modeling via the "AI Futures Model" compares six pacing proposals (pre-training run pause, software+run pause, software-only pause, full R&D pause, compute caps, deployment lags), finding the delay effects highly dependent on uncertain assumptions about how much post-training-specific progress exists independent of pre-training.

## Quote

> It is surely possible to build extremely capable models without using the letter "Z."
