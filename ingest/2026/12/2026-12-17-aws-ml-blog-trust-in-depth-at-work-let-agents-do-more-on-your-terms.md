---
title: 'Trust in Depth at work: Let agents do more, on your terms'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/
author: Shawn Bice
date_published: '2026-12-16'
date_captured: '2026-12-17'
ingest_method: feed
model: claude-sonnet-5
---

# Trust in Depth at work: Let agents do more, on your terms

## Insights

- Frames the core problem of agentic AI reliability mathematically: an agent correct 99.9% per step only completes a 1,000-step task successfully ~37% of the time if errors aren't caught — compounding error risk at scale, not single-decision risk.
- Argues neither per-step human approval (slow, becomes rubber-stamping), prompt-based rules (advisory, not enforced), nor single-agent sandboxing (doesn't scale to thousands of interacting agents) solves governance at enterprise scale.
- Proposes "Trust in Depth" framework with four lifecycle control points: Scope (define agent's access/rules upfront), Know (tie every action to a specific agent identity and authorizer), Bound (enforce rules externally, outside the agent's own control), Observe (log/audit actions for learning and compliance).
- Introduces specific new/preview AWS products: AWS Greenlight (automated-reasoning service that drafts and mathematically verifies agent rules before deployment, deny-by-default baseline), AWS IAM for agents (runtime-issued verifiable identity per agent, works across AWS and external services via industry-standard credentials), and ties into existing AWS Assurance (continuous compliance monitoring across 600+ resource types, 15+ frameworks) and CloudTrail/CloudWatch Omni for action tracing.
- Enforcement is separated from rule-writing: Greenlight defines/checks rules but actual blocking happens via Bedrock AgentCore Gateway's policy engine or the open-source "Strands Box" sandbox — rules apply regardless of how the agent is prompted or manipulated by user input.
- Positions the unsolved "next hard part" as multi-agent handoffs (e.g., rebooking agent calling a payments agent calling a loyalty agent), where rule consistency must hold across chains of agents, not just within one.

## Quote

> Trust you must earn, by showing again and again that your agents did what you approved.
