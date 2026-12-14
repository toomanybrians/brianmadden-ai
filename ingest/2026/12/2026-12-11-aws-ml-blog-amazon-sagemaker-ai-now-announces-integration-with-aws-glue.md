---
title: Amazon SageMaker AI now announces integration with AWS Glue Data Catalog and
  AWS Context
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-ai-now-announces-integration-with-aws-glue-data-catalog-and-aws-context/
author: Ram Vittal
date_published: '2026-12-10'
date_captured: '2026-12-11'
ingest_method: feed
model: claude-sonnet-5
---

# Amazon SageMaker AI now announces integration with AWS Glue Data Catalog and AWS Context

## Insights

- AWS is positioning AWS Glue Data Catalog as the unified metadata backbone for both data and ML/AI assets, rather than building a separate ML-specific catalog — SageMaker AI now auto-registers models, feature groups, evaluators, and datasets alongside existing data tables.
- The integration adds OpenLineage-compatible lineage tracing from raw source data through features, training, evaluation, and deployment, aimed directly at governance/audit pain points (which data trained a model, how it was evaluated, who approved it).
- AWS Context layers a "governed knowledge graph" over the catalog, enabling natural-language, intent-based search (via MCP endpoints to coding assistants like Claude Code, Kiro) so agents can find assets by business meaning rather than exact naming/schema matches.
- Access control is explicitly unified under existing IAM roles rather than a new permissions system, and lineage/metadata can be replicated to S3 Tables (Iceberg format) for SQL-based audit queries via Athena.
- The piece frames the core problem as fragmentation: teams rebuild datasets/features/evaluations because provenance and business context are scattered across notebooks, wikis, and people's heads — a knowledge-work coordination/governance cost, not just a technical one.
- Supports federation with third-party catalogs (Databricks Unity Catalog, Snowflake Horizon Catalog), suggesting AWS wants this to be a cross-platform governance layer, not just an AWS-native silo.

## Quote

> Teams spend their time building models rather than reconstructing where inputs came from.
