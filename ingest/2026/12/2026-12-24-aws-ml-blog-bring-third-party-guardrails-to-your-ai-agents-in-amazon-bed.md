---
title: Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/
author: Dhanil Parwani
date_published: '2026-12-24'
date_captured: '2026-12-24'
ingest_method: feed
model: claude-sonnet-5
---

# Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore

## Insights

- AWS launched general availability of third-party guardrail support in Amazon Bedrock AgentCore policy, letting enterprises plug existing security vendors (Check Point, Netskope, Rubrik, SentinelOne, Zscaler, with CrowdStrike pre-announced) directly into agent request pipelines rather than integrating each provider per-agent.
- Architecture centralizes enforcement at the AgentCore gateway/policy engine: providers perform probabilistic detection (prompt injection, jailbreaks, sensitive data, harmful content) but AgentCore's Cedar-based policy layer makes the final deterministic allow/deny decision, keeping that logic out of the agent's own code.
- Enforcement is fail-closed — if a guardrail provider is unreachable, rejects credentials, or errors, the request is automatically denied, which has real implications for availability/latency tradeoffs in production agent systems.
- Design guidance flags meaningful operational costs: synchronous provider calls add latency to every governed request, streamed responses can trigger repeated evaluations (affecting cost/rate limits), and teams should scope checks narrowly and test in log-only mode before enforcing.
- Model is explicitly bring-your-own-license — this is an integration/orchestration layer, not AWS replacing third-party AI security vendors; AWS positions itself as the control point while providers retain their own tuning and licensing.
- Observability is built in: policy decisions, determining policies, and per-provider latency are surfaced in AgentCore Observability/CloudWatch, and denied requests return an HTTP 403 naming the specific policy that blocked them.

## Quote

> Detection can be probabilistic, but enforcement is deterministic.
