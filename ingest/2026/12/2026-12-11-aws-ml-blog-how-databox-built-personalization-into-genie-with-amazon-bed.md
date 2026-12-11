---
title: How Databox built personalization into Genie with Amazon Bedrock AgentCore
  Memory
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-databox-built-personalization-into-genie-with-amazon-bedrock-agentcore-memory/
author: Aleksej Miloševič
date_published: '2026-12-10'
date_captured: '2026-12-11'
ingest_method: feed
model: claude-sonnet-5
---

# How Databox built personalization into Genie with Amazon Bedrock AgentCore Memory

## Insights

- Databox added long-term memory to its AI analyst "Genie" using Amazon Bedrock AgentCore Memory, storing two memory types per user: durable preferences (metrics tracked, preferred answer format, across five Databox-defined categories) and summaries of recent conversations.
- The system loads memory before the agent starts reasoning (not on-demand lookup), injecting it into every model call during a turn; a 3-second load budget means Genie answers without memory if retrieval is slow, prioritizing responsiveness over completeness.
- Design choices around what's excluded from memory: nothing saved from incognito sessions, errored turns, or guardrail-rejected messages; contradictions are resolved by "most recent statement wins"; retrieved memory is explicitly flagged to the model as non-instructional (a prompt-injection defense).
- Databox chose a managed memory service over self-hosting specifically to avoid building deletion tooling, per-user inspection, and observability from scratch — citing this surrounding governance tooling, not the memory mechanism itself, as the deciding factor for a small AI team.
- Each user's memory is scoped to a namespace tied to one user in one workspace, with backend-enforced checks on every read/delete; used to support SOC 2/GDPR commitments and agency use cases where client data must stay isolated.
- Post-launch metrics (Sept 8–Oct 12, 2026): 98% of active users had at least one saved preference, 99.9% had a conversation summary, median memory load ~0.39s, 99th percentile under 1.8s; rolled out to all users in under three months.

## Quote

> Our customers want an analyst that knows about their business. The first thing they ask about any AI feature is where their data goes.
