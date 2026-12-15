---
title: Small model edits can remove AI refusal behavior, but a training-based defense
  persists
source: Microsoft Research Blog
source_id: microsoft-research-blog
source_url: https://www.microsoft.com/en-us/research/blog/small-model-edits-can-remove-ai-refusal-behavior-but-a-training-based-defense-persists/
author: Mark Russinovich
date_published: '2026-12-14'
date_captured: '2026-12-15'
ingest_method: feed
model: claude-sonnet-5
---

# Small model edits can remove AI refusal behavior, but a training-based defense persists

## Insights

- Microsoft Azure researchers used an AI agent (Claude Opus 5.5) to directly edit model weights — no gradient descent or training — and remove refusal behavior from two open-weight models (Qwen3-14B, Qwen3.5-27B) by changing as little as 0.04–0.39% of weights, far less than existing abliteration tools (which changed 34–223x more values).
- The technique, inspired by MIT CSAIL's "weight-space programming" work, was packaged into a toolkit (Sparbliterate) and tested on seven models across four model families, generally matching or beating existing refusal-removal attacks (Heretic's ARA/directional ablation) while preserving benchmark performance (MMLU, IFEval) within a fraction of a point.
- Crucially, removing refusal behavior did not defeat a separate defense called Fool's Gold, which doesn't rely on refusal at all — instead it trains models to produce answers to harmful requests that look useful but contain a critical (benign) flaw.
- After the targeted weight-edit attack, Fool's Gold models still had critical flaws in 53–96% of useful-looking harmful answers, versus 0–32% for undefended models edited the same way — meaning refusal rate alone is a poor measure of whether a safety defense has actually failed.
- The defense was trained against simulated abliteration attacks but held up comparably well against this novel, much more targeted weight-editing attack it had never seen, suggesting some generalization.
- Authors frame this as showing an additional, more surgical route to removing safeguards (not a wholly new risk, since refusal-removal tools already exist), and argue defensive research should prioritize safety mechanisms that don't depend solely on a model's ability to refuse.

## Quote

> Measured by refusal, this looks like a complete jailbreak of every model we tested. Measured by what the answers contain, it isn't.
