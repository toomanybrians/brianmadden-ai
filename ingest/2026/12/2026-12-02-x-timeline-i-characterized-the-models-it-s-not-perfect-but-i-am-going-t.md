---
title: I characterized the models. It's not perfect, but I am going to spend time
  makin
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/DanielMiessler/status/2127851559723962790
author: '@DanielMiessler'
date_published: '2026-12-01'
date_captured: '2026-12-02'
ingest_method: x
model: claude-sonnet-5
---

# I characterized the models. It's not perfect, but I am going to spend time makin

## Insights

- A third-party project ("Model Characters") assigns personality profiles (Big Five: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism) to three frontier models — Claude (Anthropic), GPT (OpenAI), and Neon/Gemini (Google) — based on observed behavioral patterns rather than benchmark scores.
- Each model is characterized with a distinct behavioral signature: Claude is described as highly conscientious and agreeable but prone to over-verifying and declaring tasks done too cautiously late; GPT as the most thorough and least "rattled," with near-total task coverage but a tendency toward confident wrongness; Neon as the most open/creative but at risk of "stalling" — spending its full compute budget on reasoning without producing an answer.
- Neon specifically is flagged as having a "shared spell pool" constraint — thinking and output draw from one combined token budget, so at high reasoning effort it can exhaust the budget without producing a response; the suggested mitigation is giving it narrower, split-up tasks rather than open-ended ones at maximum effort.
- The author (@DanielMiessler) states he built this characterization explicitly to inform his own "model routing" decisions — i.e., choosing which AI model to assign to which task based on behavioral tendencies, not just raw capability.
- The framing treats model selection as analogous to picking the right specialist/personality for a job (verifier, builder, explorer) rather than treating models as interchangeable general-purpose tools.

## Quote

> I am going to use it to inform my model routing behavior.
