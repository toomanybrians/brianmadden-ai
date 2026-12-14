---
title: Introducing Claude Managed Agents for Amazon Bedrock (preview)
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/introducing-claude-managed-agents-for-amazon-bedrock-preview/
author: Dani Mitchell
date_published: '2026-12-11'
date_captured: '2026-12-14'
ingest_method: feed
model: claude-sonnet-5
---

# Introducing Claude Managed Agents for Amazon Bedrock (preview)

## Insights

- AWS/Anthropic are launching Claude Managed Agents for Bedrock (preview), which externalizes the "agent loop" (model call → tool call → tool result → repeat) as a managed service, removing the need for teams to build and maintain their own orchestration, session state, and sandboxing infrastructure.
- The architecture splits responsibility: AWS/Anthropic run the model-calling loop and session state, while the customer retains control of the actual tool execution environment (via Bedrock AgentCore runtime or self-hosted compute), keeping tool access, credentials, and IAM permissions inside the customer's own AWS account.
- Supports three tool types (built-in shell/file tools, custom tools calling customer code, and MCP tools via AgentCore Gateway) with configurable autonomy levels per tool — Auto (model self-checks before acting), Always ask, Always allow, Always deny — signaling a deliberate design for tunable human-in-the-loop control over agent autonomy.
- Includes multi-agent orchestration (a "coordinator" agent can call up to 20 sub-agents, though those sub-agents can't themselves call further agents) and persistent cross-session memory stores, positioning this beyond single-task agents toward longer-running, composable agent systems.
- Enterprise governance is built into the pitch: all calls run under customer IAM roles (no separate API keys), full CloudTrail/CloudWatch logging, data processor model (not data owner) for stored sessions/memory, and customer-controlled KMS encryption — framed as making autonomous agents auditable and compliant within existing AWS security postures.
- No separate charge for the service itself; billing flows through existing Bedrock model pricing plus underlying AWS resource costs (AgentCore runtime compute, S3, ECR, CloudWatch), meaning cost scales with usage/infrastructure rather than a flat agent-platform fee.

## Quote

> Claude Managed Agents for Amazon Bedrock runs the agent loop for Claude models as a managed service, with tools in your environment and access through AWS IAM.
