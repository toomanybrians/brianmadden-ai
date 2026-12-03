---
title: How Agents Will Work with Salesforce, and What It Will Cost
source: Salesforce News
source_id: salesforce-news
source_url: https://www.salesforce.com/news/stories/agents-pricing-packaging-update/
author: Patrick Stokes, Rohan Kumar
date_published: '2026-12-02'
date_captured: '2026-12-03'
ingest_method: feed
model: claude-sonnet-5
---

# How Agents Will Work with Salesforce, and What It Will Cost

## Insights

- Salesforce is splitting agent access into two categories: "personal agents" (acting as an authenticated individual, included free with existing seat licenses) and "enterprise agents" (acting autonomously on behalf of an org, metered per action via Flex Credits starting at $0.01–$0.10).
- All agent traffic must route through identity registration — no more disguising agents as ordinary API integrations; this is explicitly framed as a governance/trust requirement driven by CISO feedback in beta.
- Pricing distinguishes "agent actions" (actual reads/writes/Flow/Apex execution) from MCP "tool calls" like Discover/Describe, which remain free — agents can explore org structure/schema without consuming allowance, only execution counts.
- Included monthly agent-action allowances vary sharply by edition (200/user on Starter/Pro Suite up to 12,500/user on Max/Agentforce 1), pooled across all licensed users org-wide and reset monthly.
- A design detail with real cost implications: a single record update that triggers a Flow/Apex automation is billed at the higher "Advanced" rate, not the "Standard" rate — so automation-heavy orgs will see higher metered costs than raw action counts suggest.
- Rollout is staged (Dec 8 personal agents/GA, Dec 14 Claude GA, Jan 21 premium security GA, Feb enterprise/partner agents GA), with no metering enforced until 30 days' written notice is given.

## Quote

> We don't meter or charge for agent usage today. Metering starts only after we give you at least 30 days' written notice.
