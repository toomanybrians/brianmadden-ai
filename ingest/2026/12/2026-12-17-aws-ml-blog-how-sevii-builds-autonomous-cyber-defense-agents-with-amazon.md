---
title: How Sevii builds autonomous cyber defense agents with Amazon Bedrock
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-sevii-builds-autonomous-cyber-defense-agents-with-amazon-bedrock/
author: Stephen Collins
date_published: '2026-12-16'
date_captured: '2026-12-17'
ingest_method: feed
model: claude-sonnet-5
---

# How Sevii builds autonomous cyber defense agents with Amazon Bedrock

## Insights

- Sevii's "Autonomous Defense and Remediation" (ADR) platform is built on Amazon Bedrock and classified by the company at "Level 6" on its own autonomy scale — meaning it can identify threats, investigate hypotheses, and remediate confirmed threats, with customers specifying which actions require human approval versus which run fully autonomously.
- Architecture detail: Amazon MSK ingests tens of thousands of security/intelligence messages daily, AWS Lambda normalizes events, EC2 hosts workflows connecting to third-party EDR/identity/SIEM tools (e.g., CrowdStrike Falcon), and Bedrock provides model-agnostic reasoning plus an AgentCore Web Search tool for pulling live vulnerability/remediation documentation.
- Governance/safety model relies on customer-defined policy permissions ("Sevii Guards") scoped to asset classes, proprietary prompt-guarding and structured output validation, an audit/case-management system, and human override/rollback via RBAC — autonomous actions outside defined permissions trigger a human approval request.
- Reported production metrics (self-reported by Sevii, running since August 2026): 600,000+ detections and 110,000+ remediations processed in a 30-day period, average "hunt time" ~8 minutes, across customer environments averaging 600,000+ endpoints.
- Specific customer example: a remediation that previously took 3 days per endpoint (manual re-imaging) was completed in 15 minutes via autonomous isolation, process termination, and file removal — with no human approval needed because policy allowed autonomous action for that asset class.
- Business model note: Sevii charges a fixed price per protected asset rather than variable inference-based pricing, explicitly framed as giving security teams cost predictability independent of detection volume.
- Context cited for urgency: CrowdStrike's 2026 Global Threat Report found average breakout time (initial access to lateral movement) fell to 29 minutes in 2025, with the fastest observed at 27 seconds; VulnCheck found 23.43% of Known Exploited Vulnerabilities showed exploitation evidence on/before public disclosure in H1 2026.

## Quote

> "Amazon Bedrock helps us manage capacity as part of the platform, so customers can focus on their security operations and the results they need." — Stephen Collins, CTO and Co-Founder, Sevii
