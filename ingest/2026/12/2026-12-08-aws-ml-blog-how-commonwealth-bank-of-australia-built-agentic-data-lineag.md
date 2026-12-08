---
title: How Commonwealth Bank of Australia built agentic data lineage
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-commonwealth-bank-of-australia-built-agentic-data-lineage/
author: Nivedha Balakrishnan
date_published: '2026-12-07'
date_captured: '2026-12-08'
ingest_method: feed
model: claude-sonnet-5
---

# How Commonwealth Bank of Australia built agentic data lineage

## Insights

- CBA built "CommDataIQ," a conversational data lineage system combining a property graph (Amazon Neptune Analytics) with a single AI agent (Strands Agents SDK on Amazon Bedrock AgentCore) that answers natural-language questions about data lineage across a hybrid legacy/cloud estate.
- Design choice: the agent is restricted to a narrow set of predefined, parameterized tools/queries against the graph rather than open-ended database or MCP access — explicitly to ground answers in actual graph data and reduce hallucination; for novel questions the model can write ad-hoc openCypher queries through a scoped tool.
- The agent exposes five "skills": lineage traceability, pipeline optimization, impact analysis, data hygiene (duplicate/orphan detection), and data freshness checks — each mapped to specific user tasks (e.g., producers, engineers, regulatory reporting teams).
- Context management approach: graph queries return summarized/aggregated results by default (not full graph), with full results cached in S3 and retrievable for follow-up queries; conversation memory persists via AgentCore memory to support multi-turn sessions.
- Reported results: lineage investigations cut from weeks to minutes; impact analysis time reduced >50%; ML model development lifecycle time reduced 40%; system is in production and described as democratizing data knowledge beyond a small group of engineers who previously held it.
- Motivation included regulatory pressure (APRA, AUSTRAC reporting requirements) where lineage delays/errors carry compliance and reputational risk, plus cost reduction from identifying duplicate datasets and redundant pipelines.

## Quote

> Modeling the estate as a graph allowed the agent to answer questions by traversing real dependencies instead of searching a catalog for names.
