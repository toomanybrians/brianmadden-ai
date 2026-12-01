---
title: Forgotten, or just hidden? Stress testing how AI models unlearn
source: Microsoft Research Blog
source_id: microsoft-research-blog
source_url: https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/
author: Ayush Gupta, Hima Varshini Surisetty Surisetty, Sreevidya Bollineni, Varad
  Ingale, Tuhina Tripathi, Abhishek Lalwani, Somya Chatterjee, Sadid Hasan
date_published: '2026-11-30'
date_captured: '2026-12-01'
ingest_method: feed
model: claude-sonnet-5
---

# Forgotten, or just hidden? Stress testing how AI models unlearn

## Insights

- Standard "unlearning" evaluations for LLMs rely on clean, straightforward questions; models can pass these tests while still revealing supposedly-forgotten information when prompted differently (adversarially, via authority claims, system-style injections, role-play, etc.).
- In a controlled study (TOFU benchmark, Llama-3.2-3B-Instruct, 200 fictitious authors), the four best-performing fine-tuning-based unlearning methods still leaked targeted facts in 72.8%–84.3% of adversarial attempts — only 3.2 to 14.7 percentage points better than a model that never tried to forget at all (87.5% leak rate).
- Prompt-based unlearning methods (as opposed to fine-tuning/weight-modifying ones) looked reasonable on authors' own original scorecards but collapsed under a standardized evaluation harness as the forget-set size grew (e.g., one method's Forget Quality fell from 0.266 to 0.001).
- Attack framing mattered far more than language: authority/injection-style prompts were most effective at extracting "forgotten" facts (~86.6% success), while asking the same questions in seven other languages leaked only ~3% of the time.
- The researchers propose "Attack Success Rate" (ASR) as a complementary metric to existing forget-quality scores, validated against human judgment (matched in 7 of 10 spot-checked cases) — explicitly framed as useful but imperfect.
- Core implication for anyone deploying unlearning for compliance/safety: a high forgetting score on standard benchmarks does not demonstrate that information is actually resistant to recovery, nor that a legal/regulatory erasure requirement has been met.

## Quote

> A high score on today's forgetting benchmarks can create a false sense of security.
