---
title: How Jamf built an agentic AI assistant with Amazon Bedrock AgentCore
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-jamf-built-an-agentic-ai-assistant-with-amazon-bedrock-agentcore/
author: Ty Borrell
date_published: '2026-12-10'
date_captured: '2026-12-11'
ingest_method: feed
model: claude-sonnet-5
---

# How Jamf built an agentic AI assistant with Amazon Bedrock AgentCore

## Insights

- Jamf built a natural language AI assistant for IT admins managing Apple device fleets, now GA, with weekly usage up ~3x and weekly active organizations up ~65% since launch — concrete adoption signals for an enterprise AI copilot, not just a pilot.
- Architecture evolved in stages: custom orchestration on Lambda (2024, when agent frameworks were "nascent") → Strands Agents SDK (open-source AWS agent framework) for orchestration → Amazon Bedrock AgentCore for multi-tenant runtime hosting — illustrating a build-then-migrate-to-managed-platform pattern as the agent tooling ecosystem matured.
- Security/trust design is treated as the core value proposition, not an afterthought: every tool is read-only, runs under the end user's own permissions (not a service credential), data stays in-region with no cross-region replication, and tool access is gated per-product until customers opt in — suggests enterprise AI adoption is bottlenecked on permissioning/data-isolation guarantees, not just model capability.
- The assistant uses sub-agents (query translators for GraphQL/RSQL, a summarizer) plus a RAG pipeline over product documentation (pgvector/Postgres) for grounding — a multi-agent decomposition rather than a single monolithic prompt-response loop.
- A customer success anecdote (recovering a lost device via a few natural-language queries) is used as evidence that conversational querying beats navigating a traditional console/API — administrators quoted saying "asking questions is easier than navigating the tool."
- Business signal: customers who used the assistant during onboarding trials converted at ~3x the rate of those who didn't, and fleet-data tool calls per answer roughly tripled in two months — framed as evidence the assistant is becoming core to product usage/sales, not a side feature.

## Quote

> "Asking questions is easier than navigating the tool." — Jamf administrator managing ~50,000 devices
