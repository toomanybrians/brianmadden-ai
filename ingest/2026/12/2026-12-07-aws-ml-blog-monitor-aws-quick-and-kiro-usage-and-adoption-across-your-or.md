---
title: Monitor AWS Quick and Kiro usage and adoption across your organization
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/monitor-aws-quick-and-kiro-usage-and-adoption-across-your-organization/
author: Mohit Banka
date_published: '2026-12-04'
date_captured: '2026-12-07'
ingest_method: feed
model: claude-sonnet-5
---

# Monitor AWS Quick and Kiro usage and adoption across your organization

## Insights

- AWS is building out admin-facing observability tooling for its "Quick" AI agent product and Kiro, reflecting a broader enterprise AI adoption pattern: organizations increasingly want granular visibility into who uses AI agents, how much, and at what cost before scaling further.
- The tool tracks "agent hours" as a billable/reportable unit alongside chat messages, feedback ratings, and index usage — suggesting agent hours (not just seat licenses or queries) are becoming a standard metric for internal cost allocation of AI tools.
- A notable tension is surfaced around access and privacy: usage logs contain identifying data (user ARNs/emails), and IAM bucket access is separate from in-tool sharing permissions — meaning admins must deliberately restrict who can see individual-level AI usage activity, and the default setup can expose this data organization-wide unless explicitly locked down.
- The product supports joining AI usage data with organizational data (department, cost center, division) via IAM Identity Center, enabling leadership to see AI adoption broken down by business unit — a sign that enterprise AI governance is moving toward the same granularity as traditional IT cost-center reporting.
- Feedback data (useful/not-useful ratings) is tracked as a first-class metric, with the example showing roughly 23% "Not Useful" ratings — implying real usage data shows meaningful dissatisfaction rates even in vendor-provided examples.
- The infrastructure is explicitly framed around answering leadership's questions about adoption and spend ("who uses it, how much, where agent hours go"), indicating AWS sees enterprise buyers as needing accountability/ROI evidence for agentic AI rollouts, not just the tools themselves.
