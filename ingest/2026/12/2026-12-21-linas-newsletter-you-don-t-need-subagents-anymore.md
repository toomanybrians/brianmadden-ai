---
title: You Don’t Need Subagents Anymore 🤖
source: Linas's Newsletter
source_id: linas-newsletter
source_url: https://linas.substack.com/p/you-dont-need-subagents
author: Linas Beliūnas
date_published: '2026-12-18'
date_captured: '2026-12-21'
ingest_method: feed
model: claude-sonnet-5
---

# You Don’t Need Subagents Anymore 🤖

## Insights

- The core claim: for most AI agent workflows, a single agent running one loop with MCP tools and on-demand agent skills now matches multi-agent/subagent setups on quality, while being cheaper and faster.
- A Google Research/MIT study of 180 agent configurations found every multi-agent design tested made performance on sequential tasks worse, by 39% to 70%.
- Cognition (Devin's maker) and Anthropic's Applied AI team (reporting on enterprise deployments, Oct 2026) both found single agents with skills often outperform subagent designs at lower cost and latency; Cognition frames the working pattern as one agent making all changes while others only advise.
- Each router, planner, or specialist subagent represents a bet that the base model can't do that job itself — and as models improve, more of those bets fail, costing latency, tokens, and consistency.
- Removing subagents isn't risk-free: in one documented case, folding a subagent's work into the main agent's skills sped things up but silently broke an unwritten rule the subagent split had been enforcing (checking a delivery date), a failure only caught in one of two eval runs.
- Author attributes the proliferation of subagents partly to Conway's Law — agent architectures mirror org structure (per-product teams building separate agents, then a platform team bolting on an orchestrator), producing systems that look clean on slides but cause production problems.

## Quote

> Every router, planner, and specialist agent you run is therefore a bet that the model can't do that job itself.
