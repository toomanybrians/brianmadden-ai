---
title: 're:Invent 2026 recap: control AI costs and govern agent fleets with Amazon
  Bedrock, AgentCore and Strands'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/reinvent-2026-recap-control-ai-costs-and-govern-agent-fleets-with-amazon-bedrock-agentcore-and-strands/
author: Phoebe Do
date_published: '2026-12-14'
date_captured: '2026-12-15'
ingest_method: feed
model: claude-sonnet-5
---

# re:Invent 2026 recap: control AI costs and govern agent fleets with Amazon Bedrock, AgentCore and Strands

## Insights

- AWS framed re:Invent 2026 agent launches around three adoption blockers CEO Matt Garman cited: cost, trust, and security — agents stall before production largely because their runtime cost is unpredictable (they choose their own models/tools/steps per session) and existing controls assume predictable software behavior.
- New governance layer: Bedrock Gateway (gated preview) ties every model request to a user/app identity via SSO (Okta, Entra ID, IAM), lets admins set per-user/group dollar budgets that hard-stop requests once reached, and logs changes to CloudTrail — aimed at orgs where (per cited McKinsey/KPMG stats) 93% exceed AI budgets and only 1 in 4 large companies know their real AI costs.
- Smart routing (gated preview) auto-picks model by task complexity/cost/quality tradeoff; AWS cites 40-50% lower inference cost vs. always using top-tier models, with Monday.com reporting 57% lower cost at comparable quality in internal benchmarks — currently limited to Anthropic and OpenAI models.
- Fleet-level governance stack: AWS Agent Registry gives a continuously updated inventory of all agents across AgentCore runtime, Quick, EKS, and DevOps Agent (including detecting unregistered "shadow" agents on EKS), with one-click quarantine and per-agent cost/ownership/approval-status visibility.
- Layered enforcement architecture introduced: AgentCore policy integrates third-party security guardrail providers (Check Point, Netskope, Rubrik, SentinelOne, Zscaler, CrowdStrike "coming soon") for allow/deny decisions on agent actions, while Strands Box runs each agent session in an isolated microVM checking file/command/HTTP/MCP calls against policy, with tool credentials injected externally so agents never hold them.
- Agents are being extended into transactional/execution territory: AgentCore payments enables in-conversation checkout via Stripe/PayPal/Amazon Pay with locked approval before charge, and a new simplified tool-integration layer lets admins attach pre-approved connectors (GitHub, Atlassian, Stripe, PagerDuty, Linear, Zapier, or custom MCP endpoints) without developers managing credentials.

## Quote

> Agents are spreading across accounts and services faster than anyone can track them.
