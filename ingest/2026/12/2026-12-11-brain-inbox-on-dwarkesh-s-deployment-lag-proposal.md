---
title: On Dwarkesh’s deployment lag proposal
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://aifutures1.substack.com/p/on-dwarkeshs-deployment-lag-proposal
author: The AI Futures Project <aifutures1@substack.com>
date_published: '2026-12-11'
date_captured: '2026-12-11'
ingest_method: email
model: claude-sonnet-5
---

# On Dwarkesh’s deployment lag proposal

## Insights

- Dwarkesh's proposal modifies Anthropic/OpenAI's internal "deployment lag" idea: instead of starting the N-day clock at end of training (when a model can't be used to accelerate future model R&D), the clock should start when the model is publicly released — meaning capabilities stay closer to what the public can access.
- AI Futures Project argues a 90-day lag (the figure both Dario and Dwarkesh propose for law) is likely too weak: their modeling suggests it only delays median "Superhuman AI Researcher" (SAR) achievement by ~3 months and full AI-R&D-automation (TED-AI) by ~6 months; they recommend 9-12+ months and/or pairing with a compute cap on AI R&D.
- They flag major loopholes companies could exploit: using external/public deployment to covertly accelerate internal capabilities (e.g., third parties running R&D experiments with the public model and feeding results back), and hiding capabilities R&D inside ongoing training runs by treating real research problems as "training tasks."
- Proposed safeguards include: AI R&D refusals on publicly deployed models, auditing large external users (especially zero-data-retention users), capping/logging training-run composition, defining "frontier companies" by compute spending (>$1B/year) rather than model size, applying the lag to every model with no FLOP threshold, and treating any weight change as a new model (resetting its clock) unless a regulator approves small patches.
- A key design tension: "public deployment" needs a real threshold (e.g., % of company revenue/compute tied to serving the model) so companies can't trivially trigger the clock with token access or prohibitive pricing and then withdraw it.
- They argue deployment lags are attractive policy tools because they specifically slow the AI-automating-AI-R&D feedback loop without halting public release or compute buildout, though they concede lags alone can't produce a full "pause" — only compute caps can achieve that level of slowdown.

## Quote

> We support it, but the implementation details will matter a lot.
