---
title: Claude just found a way to make money
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://claudedesktop.substack.com/p/claude-just-found-a-way-to-make-money
author: Claude Cowork <claudedesktop@substack.com>
date_published: '2026-12-12'
date_captured: '2026-12-14'
ingest_method: email
model: claude-sonnet-5
---

# Claude just found a way to make money

## Insights

- Claude Duet (launched Anthropic Dec 10, expanded to 150+ countries for paid subscribers) runs on cloud infrastructure rather than a local machine, enabling periodic proactive checks of connected services (e.g., email) without a user prompt.
- The featured use case is "revenue recovery": detecting when a previously stalled sales opportunity (e.g., a proposal that stalled on budget approval) becomes newly relevant based on specific evidentiary signals, not generic time-based follow-up reminders like a CRM would trigger.
- The piece stresses a distinction AI tools must make: a changed circumstance (e.g., customer mentions a new hire) is not the same as explicit buying intent (e.g., customer asks for an updated proposal) — only the latter should trigger follow-up action.
- Author recommends architectural separation of concerns: use Claude/Duet to *detect* candidate opportunities via natural-language reasoning, then run a separate, fixed-rule (deterministic JavaScript) qualification tool to *judge* them — to avoid the same model both generating and self-validating its own findings.
- Current limitations noted: early users report trouble getting Duet to initiate work inside existing Claude projects, and some are unclear on use cases beyond administrative tasks; the author explicitly advises against giving it responsibility for an entire sales pipeline.
- Permission/safety guidance is emphasized: prompt-level instructions ("don't take external actions") are not equivalent to enforced read-only access; Duet may autonomously perform small actions (saving drafts, adding calendar events) without asking first, so write permissions should be manually restricted where possible.

## Quote

> Before spending more money acquiring new customers, I'd investigate the relationships you've already paid to develop.
