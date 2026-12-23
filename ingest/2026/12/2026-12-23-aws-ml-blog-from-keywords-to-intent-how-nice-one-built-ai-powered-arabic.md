---
title: 'From keywords to intent: How Nice One built AI-powered Arabic product search
  on Amazon Bedrock'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/from-keywords-to-intent-how-nice-one-built-ai-powered-arabic-product-search-on-amazon-bedrock/
author: Leen Alattas
date_published: '2026-12-22'
date_captured: '2026-12-23'
ingest_method: feed
model: claude-sonnet-5
---

# From keywords to intent: How Nice One built AI-powered Arabic product search on Amazon Bedrock

## Insights

- Nice One (Saudi Arabia ecommerce, 20,000+ products, 1M+ daily visitors) replaced keyword search with a semantic pipeline built entirely from managed AWS services — no custom ML infrastructure or model hosting required.
- Architecture chains three Bedrock models for distinct roles: Anthropic Claude Haiku rewrites/interprets query intent and normalizes Arabic misspellings/dialect, Amazon Titan Text Embeddings V2 generates vectors for OpenSearch hybrid (keyword + semantic) retrieval, and Cohere Rerank reorders final results — illustrating a multi-vendor-model-via-single-API pattern rather than one model doing everything.
- Reported outcomes: 10% increase in customer engagement (clicks/cart/purchase) vs. prior keyword search, over 1 million searches/day handled, production reached in "weeks" rather than months, and no additional operations headcount needed to run the system.
- Team explicitly chose pragmatism: once semantic search quality was validated against a golden dataset and human evaluation, they stopped iterating on the AI model and redirected effort to catalog content quality, ranking tuning, and caching performance — treating the AI layer as "good enough" and shifting investment elsewhere.
- Framed as a small team (no dedicated ML engineering department) achieving a production AI system by relying on fully managed services (Bedrock, OpenSearch, ElastiCache/Valkey, ECS) to avoid "undifferentiated heavy lifting."
- Business motivation stated plainly: Arabic-language search is especially hard for keyword matching due to dialects, slang, and misspellings, and poor search was directly costing sales because customers who can't find products leave.

## Quote

> On Arabic-first platforms, semantic search means customers can search the way they speak, so they don't need to think like a search engine.
