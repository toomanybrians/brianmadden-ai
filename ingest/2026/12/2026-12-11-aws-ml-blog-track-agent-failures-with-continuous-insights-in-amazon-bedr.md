---
title: Track agent failures with continuous insights in Amazon Bedrock AgentCore
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/track-agent-failures-with-continuous-insights-in-amazon-bedrock-agentcore/
author: Shiyu Yuan
date_published: '2026-12-10'
date_captured: '2026-12-11'
ingest_method: feed
model: claude-sonnet-5
---

# Track agent failures with continuous insights in Amazon Bedrock AgentCore

## Insights

- Amazon Bedrock AgentCore now offers "continuous insights," which persistently tracks agent failure patterns across sessions over time, rather than the prior "batch insights" approach that re-clustered and re-named failure groups independently each run — making longitudinal tracking of a recurring bug unreliable (names/IDs would shift between batches).
- Mechanically, it works by establishing a baseline set of named, ID-tagged failure insights from initial sessions, then matching new failures to existing insights or holding them in an "unassigned pool" until enough recurrence justifies creating a new insight — this preserves stable identity for a given failure type across model/prompt/tool changes.
- Each insight carries root cause analysis, suggested fixes, sample sessions, and a running count of affected sessions, enabling teams to quantitatively verify whether a specific fix reduced a specific failure (demonstrated via a before/after test showing a 74% drop in total failure-affected sessions, 73→19 out of 100 claims).
- The feature is built on top of AgentCore's "Failure Analysis" evaluator and requires enabling an "Agent Insight Store" (encrypted, with optional customer-managed KMS key); insights themselves are free at launch, but the underlying Failure Analysis evaluations are billed as standard AgentCore Evaluations usage.
- Worked example (insurance claims agent) shows failure categories like auto-approving high-value claims, skipping identity verification, and rejecting valid claims due to case-sensitivity bugs — illustrating the kinds of silent, repeatable agentic failures this tool is meant to surface at scale rather than requiring manual trace-by-trace review.
- A customer quote (Nomura Research Institute) frames the value specifically around regulated-industry trust/governance: turning scattered failures into patterns with root causes so teams don't manually read traces, while keeping the whole pipeline inside AWS.

## Quote

> "Amazon Bedrock AgentCore Continuous Insights turns individual failures into clear patterns ... so our teams no longer have to read traces one by one." — Yuki Kitamura, Nomura Research Institute
