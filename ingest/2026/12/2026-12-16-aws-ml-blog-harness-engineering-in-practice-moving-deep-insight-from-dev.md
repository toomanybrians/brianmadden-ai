---
title: 'Harness engineering in practice: moving Deep Insight from development to production'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/harness-engineering-in-practice-moving-deep-insight-from-development-to-production/
author: Yoonseo Kim
date_published: '2026-12-15'
date_captured: '2026-12-16'
ingest_method: feed
model: claude-sonnet-5
---

# Harness engineering in practice: moving Deep Insight from development to production

## Insights

- Deep Insight (AWS's example multi-agent system, turning CSV uploads into DOCX reports) separates agent orchestration from code execution: reasoning/orchestration stays on Amazon Bedrock AgentCore runtime while generated analysis code runs in AWS Fargate — avoiding resource contention observed when both ran on one EC2 instance (concurrent requests caused failures).
- AgentCore runtime offers microVM-level session isolation, up to 8-hour sessions, billing only for active CPU (not I/O wait, which is 30-70% of agent time per the piece), and VPC-private connectivity — positioning it as purpose-built infra for long-running, multi-tenant agent workloads.
- Intermediate state/artifacts (notes, charts, logs, human feedback) are stored in S3 outside the runtime, serving as shared external memory between agents (e.g., a "Reporter" agent reads prior results) and enabling a polling-based human-in-the-loop feedback mechanism (client writes a feedback file, agent polls S3, 5-min timeout).
- Security model layers private subnets (no internet gateway), VPC endpoints per AWS service, security groups restricting service-to-service traffic, and IAM roles — explicit multi-layer defense-in-depth for handling sensitive uploaded data.
- A traced 22.5-minute session (830 transactions, 9 charts, 79 Fargate executions) showed LLM reasoning time was 61x code execution time, and cost breakdown put ~98% of the ~$4.13 session cost in model token usage, with Fargate/AgentCore infra costs under 2% combined — suggesting compute/infra is cheap relative to model inference at this scale.
- Returning raw execution errors/stderr to the agent (rather than suppressing them) allowed the agent to self-correct — in the traced session it rewrote two failed scripts autonomously.

## Quote

> LLM reasoning time was 61 times the code execution time.
