---
title: Don’t vibe code your CRM — vibe code with it
source: Salesforce News
source_id: salesforce-news
source_url: https://www.salesforce.com/news/stories/vibe-code-with-your-crm/
author: Salesforce News
date_published: '2026-12-04'
date_captured: '2026-12-07'
ingest_method: feed
model: claude-sonnet-5
---

# Don’t vibe code your CRM — vibe code with it

## Insights

- Salesforce frames "vibe coding" a full CRM as a false economy: AI lowers the cost of writing code but the ongoing burden — maintenance, security, compliance, account/role governance, lifecycle management — never goes away and effectively turns an IT department into an in-house software vendor.
- Real example cited: Ohalo CEO David Friedberg vibe-coded a CRM in a weekend, then abandoned it for Salesforce Sales Cloud after realizing the scale of ongoing maintenance/security/account work; a Salesforce partner's vibe-coded CRM similarly failed a security review (weak login protection, unencrypted data, no audit trail).
- a16z's Anish Acharya is quoted making a risk/reward case against vibe-coding core enterprise systems (CRM, ERP, payroll): low upside since these are only 8–12% of large-company spend, but essentially unlimited downside if something breaks.
- Salesforce's strategic pitch: a "headless" architecture where governed data, permissions, and business logic stay on the platform while customers/partners vibe-code custom front-ends, interfaces, and agents on top via API — positioned as the right place to apply AI engineering effort.
- Salesforce exec framing (Rohan Kumar): as AI agents increasingly access enterprise software only through APIs, the platform's governance layer becomes the key value — "the agent should not have to carry a copy of the enterprise's data, security model, or business logic."
- Case study: Aledade (value-based care company) shifted from building CRM/AI infrastructure in-house to a Salesforce headless setup (Data 360, MuleSoft, Agentforce) underneath its own proprietary front-end, freeing engineers to focus on clinical-outcome tech instead of plumbing.
- Salesforce in Claude is presented as an example of this pattern in practice — conversational interface in Claude, data/logic sourced from Salesforce — pitched by Salesforce's Patrick Stokes as doing for knowledge workers what Claude Code does for developers.

## Quote

> "The upside to vibe-code your own payroll or CRM is not particularly high... the downside is essentially unlimited." — Anish Acharya, a16z
