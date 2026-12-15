---
title: 'AWS Ops Agent for FinOps (preview): Analyze costs across your organization
  in AWS Organizations and ask cost questions from AWS Ops Agent'
source: AWS News Blog
source_id: aws-news-blog
source_url: https://aws.amazon.com/blogs/aws/aws-ops-agent-for-finops-preview-analyze-costs-across-your-organization-in-aws-organizations-and-ask-cost-questions-from-aws-ops-agent/
author: Daniel Abib
date_published: '2026-12-14'
date_captured: '2026-12-15'
ingest_method: feed
model: claude-sonnet-5
---

# AWS Ops Agent for FinOps (preview): Analyze costs across your organization in AWS Organizations and ask cost questions from AWS Ops Agent

## Insights

- AWS Ops Agent for FinOps moves from preview to an organization-wide model: a single agent can now read cost, CloudWatch, and CloudTrail data across every account in an AWS Organizations setup, ideally run from a delegated admin account rather than the management account.
- The agent answers natural-language cost questions using a new managed dataset (AWS Billing and Cost Management Data Hub) holding 13 months of hourly, resource-level cost data — AWS provisions and refreshes this itself rather than reading the customer's own Cost and Usage Report export.
- It now integrates with the broader AWS Ops Agent, letting engineers ask cost questions inside their existing ops chat tool instead of switching to a dedicated FinOps interface; answers are gated by the FinOps agent space's permissions.
- Core workflows: root-cause tracing of cost anomalies (down to IAM principal and API call), scheduled/triggered reporting tailored to audience, surfacing savings/optimization opportunities as Jira tickets, tagging-hygiene cleanup, and invoice reconciliation against Cost Explorer.
- Automation is explicitly agentic but read-only — the agent can create Jira tickets and Slack notifications and run continuously on triggers (e.g., cost anomalies) without per-action approval, but cannot modify infrastructure.
- Adoption metric cited from the June preview: over 15,000 agent spaces created and "hundreds of thousands" of automated tasks run — company-supplied figures, not independently verified.

## Quote

> AWS recommends running the agent from a delegated administrator account, so day-to-day FinOps work stays out of your management account.
