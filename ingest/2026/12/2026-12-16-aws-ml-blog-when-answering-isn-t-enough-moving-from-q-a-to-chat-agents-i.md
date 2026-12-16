---
title: 'When answering isn’t enough: Moving from Q&A to chat agents in AWS Quick'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/when-answering-isnt-enough-moving-from-qa-to-chat-agents-in-aws-quick/
author: Pallavi shirude
date_published: '2026-12-15'
date_captured: '2026-12-16'
ingest_method: feed
model: claude-sonnet-5
---

# When answering isn’t enough: Moving from Q&A to chat agents in AWS Quick

## Insights

- AWS Quick's chat agents differ from Q&A bots in three concrete ways: they retain conversational state across turns, query multiple systems (knowledge base, CRM, live databases) in one turn, and can execute registered actions via API/Lambda rather than just returning text.
- Actions follow a defined server-side loop — intent match and parameter extraction, authorization under the caller's identity/token (not prompt-based), then execution with a structured response turned into natural language — with explicit guidance to require confirmation steps before any write/spend action.
- Agent building is positioned as no-code (console configuration of data sources, guardrails, actions) with custom code only needed for backend action handlers (e.g., a Lambda for processing a refund), which existing integrations would require anyway.
- Existing Q&A infrastructure carries over unchanged: indexes/content, IAM/Cognito/SSO identity, document-level ACLs enforced at query time, CloudTrail audit logs, and dataset metadata — framed as an upgrade rather than a rebuild.
- Two orchestration layers sit above single actions: Quick Flows for simple repeatable multi-step tasks, and Quick Automate for multi-system, multi-approval workflows (e.g., customer onboarding, incident response) — the agent triggers these and reports back in-chat.
- Pricing changed as of Oct 30, 2026: the former Reader tier ($3/user/month, renamed "Essentials") now gets full agentic chat capabilities previously requiring a $20 Professional seat; usage-based overages apply beyond included agent hours/storage, with admin-controlled limit policies.

## Quote

> The moment users start asking it to 'do rather than tell,' you've outgrown a search box.
