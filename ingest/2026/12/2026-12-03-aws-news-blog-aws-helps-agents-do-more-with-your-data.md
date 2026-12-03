---
title: AWS helps agents do more with your data
source: AWS News Blog
source_id: aws-news-blog
source_url: https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/
author: Dr. Matt Wood
date_published: '2026-12-02'
date_captured: '2026-12-03'
ingest_method: feed
model: claude-sonnet-5
---

# AWS helps agents do more with your data

## Insights

- AWS frames the core problem as a mismatch: data infrastructure was built for humans asking sequential questions, but agents query at machine speed, in parallel, often generating hundreds of queries to answer one question — making the data layer the bottleneck for agentic systems.
- New Aurora PostgreSQL features (database branching, data groups, cluster groups) target "agents that build" — letting coding agents spin up isolated database copies, pack many tenants/experiments into shared clusters, and scale clusters without rearchitecting, all in preview.
- AWS is integrating Aurora with Apache Iceberg/S3 Tables so operational data replicates into open-format lake storage within minutes, removing custom ETL pipelines and letting Athena, EMR, Redshift, and Spark query the same data without duplicate copies.
- AWS is adopting DuckDB (acquiring/absorbing its creators as "DuckLabs") as the new engine basis for Athena, claiming 2x speed and 50% cost reduction versus current Athena, with a future "DuckDB Scales" distributed mode and plans to embed DuckDB across EMR and Redshift through 2027 — positioned explicitly as what agents "pick" when given a choice of tools.
- AWS Context (GA) is a company-wide knowledge graph meant to give agents shared business semantics (e.g., what "active customer" means at a specific firm), inheriting IAM permissions and tracking which sources/rules produce correct answers, with corrections propagating across all agents.
- BBVA case study: raw-data agents answered loan-default-risk questions correctly only 54% of the time; with AWS Context accuracy rose to 89% in early testing and 97% after incorporating corrections — presented as evidence that semantic/business-context layers materially change agent reliability, though these are AWS/customer-reported preview figures, not independently verified.

## Quote

> "In banking, a confident wrong number is worse than no number at all." — Gregorio Blanco, BBVA
