---
title: How Hewlett Packard Enterprise (HPE) built multicloud financial management
  with AWS Quick
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-hewlett-packard-enterprise-hpe-built-multicloud-financial-management-with-aws-quick/
author: Ritesh Chaman
date_published: '2026-12-23'
date_captured: '2026-12-24'
ingest_method: feed
model: claude-sonnet-5
---

# How Hewlett Packard Enterprise (HPE) built multicloud financial management with AWS Quick

## Insights

- HPE replaced ticket-based FinOps requests with a natural-language interface (AWS Quick) layered over a multicloud billing data warehouse, letting executives, engineers, and analysts get cost answers conversationally instead of waiting on a FinOps team.
- The underlying system manages 700+ datasets across 80+ data sources and 1.5K+ accounts spanning AWS and other cloud providers, with a semantic layer (10+ "Topics") mapping ~50 normalized billing fields (e.g., differing cost/region/service field names) across providers' disparate schemas.
- Significant non-AI engineering was required to make the NL layer trustworthy: materialized views for performance/isolation, standardized tagging across cloud providers, and a manual verification loop (known questions vs. verified answers) run before each business unit got access.
- Access control/isolation was enforced architecturally — each business unit gets its own "Quick Space" scoped to its own dataset, preventing cross-unit querying, and dashboards/analyses were deliberately excluded from Quick Spaces because including them degraded answer accuracy.
- Rollout was deliberately staged (one stable business unit first, then expansion) rather than organization-wide, framed as necessary to build trust in the tool's answers before wider reliance.
- Three user personas emerged for the tool: financial analysts (forecasting), engineering managers (ad hoc cost decisions without filing tickets), and individual engineers (cross-cloud cluster cost comparisons) — suggesting the tool reshapes who does cost analysis, not just how.

## Quote

> We needed a way to make cost data self-service through natural language, without sacrificing accuracy or security boundaries.
