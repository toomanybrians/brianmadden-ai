---
title: Enable safe agentic payments through your agent with AgentCore payments
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/enable-safe-agentic-payments-through-your-agent-with-agentcore-payments/
author: Madhu Samhitha Vangara
date_published: '2026-12-09'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# Enable safe agentic payments through your agent with AgentCore payments

## Insights

- AWS launched Amazon Bedrock AgentCore payments (now GA) as a provider-agnostic API layer letting shopping agents complete checkout (not just discovery/recommendation) across Stripe, PayPal, and Amazon Pay, in USD/EUR.
- The architecture deliberately keeps the LLM out of the money path: the agent only ever sees a payment intent ID and status, never payment credentials, card details, or the ability to create/modify a signed "mandate" — all money-moving calls run in deterministic backend code, not the model.
- Buyer consent is enforced via a hosted approval widget producing a cryptographically signed mandate (ES256 JWS) binding merchant, amount, and a cart hash; any cart change invalidates the mandate and requires re-approval, explicitly designed to defeat prompt-injection attempts to alter orders.
- Anti-self-approval controls include blocking headless/automated browsers, WAF bot detection, short-lived approval links (5-min open window, 15-min post-approval expiry), and IAM separation between the agent's role and the checkout backend's role.
- Supports three capture strategies (INSTANT, FUTURE, SETUP) including deferred/pre-authorized purchases (e.g., "buy if price drops below $X") where backend can charge later without the buyer present, capped by buyer-approved limits.
- Full observability built in via CloudWatch metrics/logs/spans and CloudTrail audit trails tied to payment intent IDs, positioned as turning a "months-long" custom PSP integration into a days-long one; LangChain/LangGraph already ship middleware for it, and partners (Quantiphi, Zoovu, Algolia, Caylent, PwC Australia) are quoted integrating it into commerce and product-discovery platforms.

## Quote

> A chargeback due to incorrect agent execution of payments carries cost and loss of customer trust.
