---
title: What Comes After Quadrillion?
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: ''
author: Tomasz Tunguz <blog@tomtunguz.com>
date_published: '2026-12-22'
date_captured: '2026-12-23'
ingest_method: email
model: claude-sonnet-5
---

# What Comes After Quadrillion?

## Insights

- Token volume is growing far faster than spend (25x vs 9x) because AI agents run many sequential turns, pushing most input tokens into prompt caching, which costs 20x less than standard input and 30-50x less than output tokens.
- Agentic API usage now reads 93% of input tokens from cache versus 28% for human-driven usage, suggesting agent workloads are structurally different and cheaper per-token than human chat usage.
- Blended price per million tokens fell from $0.88 to $0.17 in under a year, attributed to caching (-33%), a shift toward open-weight models (-28%), and an input-heavy usage mix (-16%).
- As caching gains approach a ceiling, further cost reductions are expected to come from "decision architecture" — small specialized models (e.g., a yes/no decision model, a design-only HTML generator) replacing frontier models for narrow tasks, with one example cutting token spend 30% in internal tests.
- Open-weight models already capture 78% of token volume and are projected to reach 90-95%, with a common pattern of pairing a frontier model as orchestrator/planner with open-weight models as execution workers — "open weight takes the tokens, closed weight takes the spend."
- Model lifespans at the frontier are compressing sharply (85% of November tokens went to models three months old or younger); 2027 is forecast to bring another 25-50x volume increase driven by always-on voice interfaces, agent swarms, and rising security/monitoring traffic, alongside a shift from "token maxing" to ROI-focused governance and observability.

## Quote

> "Open weight takes the tokens, closed weight takes the spend."
