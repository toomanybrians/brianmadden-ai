---
title: Legacy ETL migration with SnapLogic and Amazon Bedrock AgentCore
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/legacy-etl-migration-with-snaplogic-and-amazon-bedrock-agentcore/
author: Arnab Sinha
date_published: '2026-12-21'
date_captured: '2026-12-22'
ingest_method: feed
model: claude-sonnet-5
---

# Legacy ETL migration with SnapLogic and Amazon Bedrock AgentCore

## Insights

- SnapLogic's SLIM product uses a pipeline of specialized AI agents (built on Claude via Amazon Bedrock) to analyze legacy ETL platforms like Informatica PowerCenter and IBM DataStage and regenerate equivalent cloud-native pipelines — reported to cut migration costs up to 80% and time by ~67% versus manual 12–18 month projects.
- Architecture deliberately separates deterministic orchestration (fixed in code) from model reasoning (inside each agent session) — a design choice aimed at making agentic systems testable, auditable, and cost-predictable at enterprise scale rather than purely emergent/agentic end-to-end.
- The agent pipeline runs in three stages: per-integration analysis (parallelized), generation of a runnable Python reference implementation (to validate behavior before any target code exists), and final conversion to native SnapLogic pipelines with explicit comparison/documentation of divergence from original behavior.
- Security model is narrow by design: the agent only ever touches customer-provided metadata exports, never connects to live legacy systems, runs each migration in an isolated microVM session, and enforces least-privilege tool policies (blocked network/package access, sandboxed shell, credential stripping).
- SnapLogic chose Bedrock AgentCore specifically to avoid building agent runtime infrastructure (session lifecycle, isolation, scaling, observability) in-house, framing that infrastructure layer as a non-differentiating but costly "product in its own right."
- Cost/time data point for one real run: converting a single-integration Apache NiFi flow took ~35 minutes of agent time and ~$16 of Bedrock model usage, with the SnapLogic-pipeline-generation step (17 min) the most expensive phase.

## Quote

> Building agent infrastructure in-house wasn't viable with the timelines and resources involved.
