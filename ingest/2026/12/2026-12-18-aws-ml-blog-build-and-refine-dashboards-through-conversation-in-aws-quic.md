---
title: Build and refine dashboards through conversation in AWS Quick
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/build-and-refine-dashboards-through-conversation-in-aws-quick/
author: Alberto Alonso
date_published: '2026-12-17'
date_captured: '2026-12-18'
ingest_method: feed
model: claude-sonnet-5
---

# Build and refine dashboards through conversation in AWS Quick

## Insights

- AWS Quick (Quick Sight's BI feature) now supports iterative, conversational editing of dashboards/analyses after initial generation — not just one-shot creation from a prompt, which was added earlier (May 2026). This targets the "follow-up question" bottleneck where business users had to route edit requests through BI authors.
- The workflow splits into two conversational surfaces: a chat for initial creation (shows a reviewable plan before building) and a docked chat beside the analysis editor for refinement, which is context-aware of selected sheet/visuals.
- The system has built-in guardrails: it asks for clarification when a selected visual doesn't match the request, shows the actual calculated-field expression it writes (e.g., exposing an ifelse logic choice for handling zero-division cases), and warns when an edit could obscure information (e.g., making a true-zero margin indistinguishable from a null-sales row).
- Calculated fields and new sheets are deliberately not auto-applied to visuals/filters — the user/author must explicitly place them, keeping control decisions with a human author rather than full automation.
- The piece surfaces a real aggregation-method pitfall: ratio-of-sums vs. average-of-ratios margin calculations produce materially different numbers (37.4% vs 36.5% in their example), illustrating that natural-language prompting doesn't remove the need to verify business logic.
- Supports generating custom "Highcharts" visuals from prompts, but the system itself flags that generated charts should be visually checked against data since initial descriptions can be wrong (e.g., a treemap missing category groupings on first attempt).

## Quote

> A fluent prompt doesn't replace checking the expression.
