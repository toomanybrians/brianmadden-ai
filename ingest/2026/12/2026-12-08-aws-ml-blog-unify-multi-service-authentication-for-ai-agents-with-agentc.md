---
title: Unify multi-service authentication for AI agents with AgentCore Gateway
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway/
author: Balu Nair
date_published: '2026-12-07'
date_captured: '2026-12-08'
ingest_method: feed
model: claude-sonnet-5
---

# Unify multi-service authentication for AI agents with AgentCore Gateway

## Insights

- AWS's AgentCore Gateway centralizes credential management for AI agents that must call multiple backend services, letting agents work against a single MCP endpoint instead of juggling separate auth flows and token expirations per service.
- The gateway supports three distinct auth models — user OAuth (3LO/authorization code, used for per-user identity like GitHub), machine-to-machine OAuth (2LO/client credentials, for service-level actions like CI/CD), and IAM role-based SigV4 signing (for internal AWS services) — chosen based on whether an action needs to be attributed to a specific person.
- A notable gap: the gateway attaches credentials but does not enforce scope boundaries — in AWS's own testing, a token scoped for one action (trigger a build) was also accepted for a different, unintended action (checking build status) because the receiving resource server didn't validate scope, meaning real security depends on backend-side enforcement, not just the gateway.
- Human-in-the-loop varies by auth type: 3LO (user OAuth) pauses for explicit browser consent on first use, while 2LO and IAM run fully autonomously; auditing/revocation via AWS CloudTrail is positioned as the "on-the-loop" compensating control for the autonomous paths.
- Revoking access stops new backend calls but does not clear already-fetched data from an agent's active context window — a distinct residual-risk category the post explicitly flags for incident-response planning.
- Adding a new backend to an agent requires only registering a new target/credential provider on the gateway — no changes to agent code — which is positioned as the scalability benefit (default quota of 100 targets per gateway).

## Quote

> The authentication model you choose determines how much damage a misused credential can do.
