---
title: 'From pilot to production: What it takes to deploy AWS Quick at enterprise
  scale'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/from-pilot-to-production-what-it-takes-to-deploy-aws-quick-at-enterprise-scale/
author: Gayatri Ohri
date_published: '2026-12-14'
date_captured: '2026-12-15'
ingest_method: feed
model: claude-sonnet-5
---

# From pilot to production: What it takes to deploy AWS Quick at enterprise scale

## Insights

- AWS frames pilot-to-production scaling as a four-part ongoing cycle — Govern, Integrate, Enable, Measure — not sequential steps, revisited for every new team/use case.
- Several Quick account settings (identity method, home AWS Region, KMS key) are irreversible after account creation, making early architectural decisions high-stakes before scaling begins.
- DXC Technology's 115,000-employee, 70-country rollout is cited as the flagship case; DXC's own stated lesson was that scaling was "more a mindset shift than a technology shift," including adding AI advisors to unblock a slow central AI council and giving employees dedicated learning time.
- Pilots often take security shortcuts (shared credentials, no document-level access control) that are explicitly flagged as unsafe once scaled beyond test data — some of these (like access control on knowledge bases) can't be retrofitted and require rebuilding.
- On measurement, the piece distinguishes adoption metrics (usage dashboards) from actual productivity evidence, recommending task-level before/after time and rework tracking, and explicitly cautions against translating "hours saved" into claimed cost or revenue impact.
- Citing an AWS internal case (a 30-engineer/1-year rebuild done by 5 engineers in 70 days with AI) and Paul David's "Dynamo and the Computer" argument, the post argues that speed gains at the task level don't translate to overall process speed unless surrounding steps (review, approval, coordination) are redesigned too.

## Quote

> Scaling Quick was more a mindset shift than a technology shift.
