---
title: Encoding AI-discovered document linkage rules with Amazon Bedrock and Amazon
  Redshift
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/encoding-ai-discovered-document-linkage-rules-with-amazon-bedrock-and-amazon-redshift/
author: Animesh Gupta
date_published: '2026-12-21'
date_captured: '2026-12-22'
ingest_method: feed
model: claude-sonnet-5
---

# Encoding AI-discovered document linkage rules with Amazon Bedrock and Amazon Redshift

## Insights

- Architecture pattern: use generative AI once to *discover* rules from samples (document linkage logic, in this case), then encode the approved rules as deterministic, versioned SQL for all future production runs — avoiding repeated, costly, non-reproducible model calls for a "settled" judgment.
- The system splits work into two distinct cost/reliability profiles: an AI-driven ingestion stage (Amazon Textract + two different Claude model sizes via Bedrock, for classification then field extraction) and a downstream deterministic stage (Redshift SQL) that does the actual record-linking with no model calls at all.
- Human experts ("audit readiness experts") remain in the loop specifically to validate AI-proposed rules against real business logic before they're encoded — explicitly to prevent a merely-correlated field from becoming a production rule without a causal/business justification.
- Benchmarked performance: the hybrid (OCR text + LLM reasoning) pipeline beat a direct vision-language-model baseline on digital PDFs (99.4% vs 95.8% field accuracy, driven by recall) and was roughly comparable on scanned documents; join-key accuracy was mixed (VLM baseline actually edged out hybrid on digital join keys, 98.9% vs 97.9%).
- At scale: the deterministic SQL stage reconciled a full year of 12,000+ documents across 8 document types in ~6 minutes; the costly AI stage only runs once per new document, with throughput bounded by Textract/Bedrock service quotas (benchmarked ~11,000 docs/day per worker, 1,600/hour with 3 parallel workers).
- The design explicitly separates OCR (reading text) from reasoning (interpreting meaning) and treats "normalization" (dates, currency, identifiers) as deterministic code's job, not the model's — narrowing what's asked of the LLM to reduce error and increase auditability.
- Exception-based review model: human review effort scales with the *exception rate*, not with transaction volume, and recurring exception patterns are treated as a signal that document formats have drifted and a new AI-discovery pass is needed.

## Quote

> The model identifies the semantic value. Ordinary deterministic code enforces its representation.
