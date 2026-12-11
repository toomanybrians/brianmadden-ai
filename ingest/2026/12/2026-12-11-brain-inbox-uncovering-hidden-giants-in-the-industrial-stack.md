---
title: Uncovering Hidden Giants in the Industrial Stack
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://a16z.substack.com/p/uncovering-hidden-giants-in-the-industrial
author: a16z <a16z@substack.com>
date_published: '2026-12-10'
date_captured: '2026-12-11'
ingest_method: email
model: claude-sonnet-5
---

# Uncovering Hidden Giants in the Industrial Stack

## Insights

- The piece frames industrial process control software as an underexplored stack where "control" (automated setpoint maintenance via sensors, DCS, APC) has long been commoditized, but "reasoning" (diagnosing why something is drifting and what to do about it) has remained a purely human function — the gap AI agents could now fill.
- An aging workforce is cited as a forcing function: ~3.8M US manufacturing workers are 55+, with 500k+ open roles (Oct 2026), meaning the tacit pattern-recognition expertise of veteran operators is disappearing faster than it can be replaced.
- Incumbent "hidden giants" (Emerson, ABB, AspenTech/PI System owned via Schneider/AVEVA) dominate via decades of M&A and high switching costs (PI System churn ~1.3%/year), giving them distribution advantage for retrofitted AI tools (e.g., Aspen Virtual Advisor) but little incentive to make rival vendors' systems interoperate.
- Proposed agentic design pattern: an orchestrator agent continuously observes plant data, forms hypotheses on anomalies, delegates verification to sub-agents, and packages findings into human-reviewable recommendations — grounded in physics via tools like process simulators (HYSYS) rather than free-form LLM reasoning.
- Adoption strategy for AI-native challengers emphasizes trust-building over automation ambition: stay "open-loop" (recommend, don't act), make reasoning fully auditable/explainable, and automate the costly data/ontology integration work (e.g., mapping P&IDs to equipment) that otherwise stalls deployment for months.
- Notes this market is reasoning-constrained rather than data-constrained: the systems and sensors already exist, but synthesizing cross-source signals into causal explanations has been a bottleneck that only human engineers historically filled.

## Quote

> With AI, the stack can finally move beyond control and towards reasoning.
