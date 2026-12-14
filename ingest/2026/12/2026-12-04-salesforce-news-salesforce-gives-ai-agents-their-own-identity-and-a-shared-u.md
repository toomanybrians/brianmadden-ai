---
title: Salesforce Gives AI Agents Their Own Identity and a Shared Understanding of
  the Business
source: Salesforce News
source_id: salesforce-news
source_url: https://www.salesforce.com/news/stories/agent-identity-business-context/
author: Salesforce News
date_published: '2026-12-03'
date_captured: '2026-12-04'
ingest_method: feed
model: claude-sonnet-5
---

# Salesforce Gives AI Agents Their Own Identity and a Shared Understanding of the Business

## Insights

- Salesforce is introducing Agent Identity (with "Scoped Access") so AI agents get distinct logins/permissions separate from the employees they act for, capped at never exceeding that employee's own permission level — addressing the current default where agents reuse human credentials, blurring audit trails.
- Agent Memory, built on Data 360, adds a knowledge graph plus shared governed memory layer so agents can draw on facts/preferences learned by other agents or humans rather than each agent building isolated retrieval pipelines — explicitly framed as fixing siloed, inconsistent agent behavior.
- "Context Assembly" selectively feeds agents only the relevant data/memory needed per task (based on identity/permissions) rather than full context dumps, which Salesforce claims reduces token consumption/cost while improving accuracy.
- Internal (vendor-run) benchmarks cite 32% increase in task success and 22% cost savings from Agent Memory — unverified, self-reported figures.
- Positioning is explicitly platform/infrastructure-level, not Salesforce-app-only: both capabilities are meant to work with third-party agents and assistants (Claude, ChatGPT, Copilot, Gemini) via APIs/SDKs/MCP, and with external data stores (Snowflake, Databricks, AWS, Microsoft) via "zero copy."
- Rollout is staggered: Agent Memory/Context Assembly are GA now; Agent Identity/Scoped Access for third-party agents acting on behalf of an individual employee is GA Dec 8; support for agents acting on behalf of an entire organization isn't expected until early 2027 — signaling the harder org-level identity/governance problem is still unsolved.
- Cited market framing: enterprises reportedly expect agent counts to grow 67% over two years, and Salesforce claims roughly half of current agents operate in silos (unverified, uncited figures from the vendor).

## Quote

> "Enterprises should be able to choose the best agent for every job without having to rebuild the infrastructure behind it." — Rohan Kumar, Chief Platform & Engineering Officer, Salesforce
