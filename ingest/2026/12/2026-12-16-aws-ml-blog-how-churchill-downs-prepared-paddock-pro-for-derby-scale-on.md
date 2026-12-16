---
title: How Churchill Downs prepared Paddock PRO for Derby scale on Amazon Bedrock
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-churchill-downs-prepared-paddock-pro-for-derby-scale-on-amazon-bedrock/
author: Mariah Miller
date_published: '2026-12-15'
date_captured: '2026-12-16'
ingest_method: feed
model: claude-sonnet-5
---

# How Churchill Downs prepared Paddock PRO for Derby scale on Amazon Bedrock

## Insights

- A pre-launch beta with VIP players revealed that 95% of the AI agent's answers came from live tool/API calls rather than the knowledge base — reframing the scaling problem as a tool-calling performance issue, not a RAG/retrieval issue.
- Engineering team found that verbose, repetitive JSON from internal APIs was wasting tokens; switching to a compact format (TOON) plus using a smaller "distillation" model to pre-extract relevant facts from large API responses meaningfully cut context size and cost per interaction.
- Model selection was treated as a cost/latency lever, not just a capability choice: the team deliberately chose a smaller, cheaper, faster model (Claude Haiku 4.5) as the default, with routing to a larger model reserved for harder queries — enabled by both models sharing the same API.
- Load testing against actual production rate/quota limits (not a separate test environment) surfaced the real bottleneck (input tokens per minute) before launch — a scaling lesson that generalizes to any agent pulling large amounts of external data per query.
- Vague tool/function descriptions caused the model to pick wrong tools and incur costly recovery steps; rewriting descriptions to clarify purpose and enabling parallel (vs. sequential) tool calls were cited as some of the cheapest, highest-impact latency fixes.
- The team layered multiple distinct safety/control mechanisms (content guardrails, tool-permission interceptors, and business-rule policy enforcement) rather than relying on one, treating each as covering a different risk category in a regulated wagering context.
- Evaluation combined a ground-truth dataset from real sessions with LLM-simulated "player" personas (first-timer, experienced handicapper) in multi-turn conversations to catch context-loss and jargon failures that single-question tests wouldn't reveal.

## Quote

> A vague description costs you twice: once for the wrong tool, and again for the recovery.
