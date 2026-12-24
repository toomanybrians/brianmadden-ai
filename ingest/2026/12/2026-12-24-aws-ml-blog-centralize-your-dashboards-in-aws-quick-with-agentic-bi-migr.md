---
title: Centralize your dashboards in AWS Quick with agentic BI migration
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration/
author: Kevin Page
date_published: '2026-12-23'
date_captured: '2026-12-24'
ingest_method: feed
model: claude-sonnet-5
---

# Centralize your dashboards in AWS Quick with agentic BI migration

## Insights

- AWS Quick's new "BI migration" feature uses an agentic workflow to rebuild Tableau and Power BI dashboards as native Quick Sight analyses, converting what was manual chart/calculation/filter recreation into a chat-driven conversation: upload a file, approve a plan, get a working draft plus a report of remaining gaps.
- The agent handles structurally complex elements — Tableau LOD expressions and table calculations, Power BI DAX measures, layout, colors, fonts — but explicitly does not migrate images/logos, row-level/column-level security, or sharing/permissions/schedules; these require manual follow-up.
- The workflow preserves human approval gates: Quick shows a migration plan before building anything, requires an explicit "Execute migration" action, and then self-checks its output against the approved plan and corrects mismatches — positioned as a guardrail against unchecked agentic action.
- Output includes a structured migration report categorizing every dashboard element as Migrated, Approximated (with noted differences), or Not Migrated (with stated reasons) — treated as a to-do list rather than a finished product.
- Framing extends beyond migration: once dashboards live in Quick, the vendor claims users can query underlying data in natural language (e.g., "why did revenue drop") without filing a request with the BI team, positioning this as reducing BI team workload for ad hoc reporting.
- Recommends a pilot approach (10-15 most-viewed dashboards) to size migration effort before full rollout, and notes usage-based billing (Quick agent hours, dataset/SPICE charges) rather than a separate migration fee.

## Quote

> With BI migration, the dashboards your teams rely on every week become AWS Quick Sight analyses without manual rebuilding.
