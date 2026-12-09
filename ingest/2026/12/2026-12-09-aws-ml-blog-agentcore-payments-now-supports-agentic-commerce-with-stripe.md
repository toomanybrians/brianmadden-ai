---
title: AgentCore payments now supports agentic commerce, with Stripe, PayPal and Amazon
  Pay
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/
author: Preethi C N
date_published: '2026-12-09'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# AgentCore payments now supports agentic commerce, with Stripe, PayPal and Amazon Pay

## Insights

- Amazon Bedrock AgentCore now lets shopping agents complete checkout inside a chat conversation via Stripe, PayPal, and Amazon Pay, rather than handing buyers off to a separate payment page — AWS frames this handoff as a major cause of cart abandonment (cites Baymard's ~70% figure).
- The architecture separates "agent recommends/builds cart" from "human approves charge": card/payment details are entered directly into the provider's hosted form and never pass through the agent, merchant credentials are stored in AgentCore identity (backed by AWS Secrets Manager), and a signed record captures exactly what the buyer approved.
- Three charge timing models are supported: charge at approval, charge at fulfillment/shipment (for pre-orders, split shipments, backorders, tickets), and pre-approved recurring charges up to a set cap (Stripe-only at launch, e.g. for price-drop purchases).
- Merchants can set spend limits and policy rules (e.g., blocking checkout above a dollar threshold) enforced via AgentCore policy/gateway before any payment call executes, plus full observability/tracing of purchase flows and drop-off points.
- Positioned as infrastructure for third parties (commerce platforms, software vendors, consultancies) to resell agentic checkout rather than each building their own payment/compliance stack; AWS cites a Forrester forecast that one in three commerce service providers will launch agentic commerce platforms by 2027.
- Partner customer claims include a 42% token-consumption reduction from Stripe's checkout optimization and a partner (Elevate/Quantiphi) estimating 30–40% reduction in payment integration/operational effort — both vendor-supplied figures, not independently verified.
- Available now only in five AWS regions (N. Virginia, Ohio, Oregon, Ireland, Paris); AWS states more payment providers and regions are planned next.

## Quote

> The buyer approves every charge, and AgentCore payments makes sure the agent can't change it.
