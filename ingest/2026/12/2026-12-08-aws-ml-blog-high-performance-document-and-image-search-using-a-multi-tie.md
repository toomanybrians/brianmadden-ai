---
title: High-performance document and image search using a multi-tiered cache with
  Amazon Bedrock AgentCore and Amazon ElastiCache
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/high-performance-document-and-image-search-using-a-multi-tiered-cache-with-amazon-bedrock-agentcore-and-amazon-elasticache/
author: Mahesh Kotha
date_published: '2026-12-07'
date_captured: '2026-12-08'
ingest_method: feed
model: claude-sonnet-5
---

# High-performance document and image search using a multi-tiered cache with Amazon Bedrock AgentCore and Amazon ElastiCache

## Insights

- A conventional multimodal document agent redoes the same expensive work on every conversational turn (re-download, re-OCR, re-rasterize, re-run vision model), adding roughly 5–12 seconds of pure overhead per follow-up question even when the document hasn't changed.
- The proposed fix is a four-tier, content-addressed cache (full text → summary → page image encodings → vision model answers) built on Amazon Bedrock AgentCore and ElastiCache, where each layer is computed once and reused across turns, sessions, and users.
- A key design move is using a cheap text-based "image inventory" (generated once from the document) as an index, so the agent sends the vision model only the 1–2 specific pages relevant to a question instead of all pages — reported as ~88% reduction in image payload in testing.
- Reported internal benchmarks: cache hits bring operations that cost 800ms–12,000ms down to sub-millisecond reads, with vision-model calls (the costliest step) turning into ~2–8 microsecond cache lookups on repeat.
- The architecture externalizes state (ElastiCache) from the compute layer (AgentCore microVMs), so cached document processing persists across instance recycles and is shared across different users opening the same file — framed as solving both cost and cross-session statelessness problems.
- Framed use cases are recurring multi-question sessions over static documents: engineering manuals, compliance docs, financial reports, field service and technical support documents.

## Quote

> The system gets faster and cheaper with every question. That is the opposite of what conventional approaches deliver.
