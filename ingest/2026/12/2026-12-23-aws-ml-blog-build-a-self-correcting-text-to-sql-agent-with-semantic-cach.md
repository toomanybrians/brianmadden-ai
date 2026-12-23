---
title: Build a self-correcting Text-to-SQL agent with semantic caching on Amazon Bedrock
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/build-a-self-correcting-text-to-sql-agent-with-semantic-caching-on-amazon-bedrock/
author: Gautam Kottur
date_published: '2026-12-22'
date_captured: '2026-12-23'
ingest_method: feed
model: claude-sonnet-5
---

# Build a self-correcting Text-to-SQL agent with semantic caching on Amazon Bedrock

## Insights

- AWS published a full reference implementation (CloudFormation + GitHub repo) for a self-correcting Text-to-SQL agent, explicitly framed as filling a gap: plenty of blog posts describe good Text-to-SQL design, but working deployable examples are rare.
- Key finding: a functioning semantic cache alone didn't produce speedups in an early iteration — the agent still regenerated a full natural-language answer even on a cache hit. The actual latency win (14s → 170ms) only came from an agent-design change: short-circuiting the LLM call entirely on a confirmed cache hit.
- Single-threshold embedding similarity cache matching fails on analytical questions: genuine paraphrases and semantically-opposite "distractor" questions (e.g., "top 10" vs "bottom 10," "active" vs "inactive") occupy overlapping cosine-similarity ranges, so no single cutoff is both safe and effective. Their fix: a two-stage design (loose vector recall + small LLM yes/no verification), which took paraphrase hit rate from 0% (safe) to 77% at 0% false positives.
- Self-correction loop classifies SQL failures into four types (syntax, schema mismatch, invalid filter, timeout) and feeds targeted correction hints back to the model rather than blindly retrying the same query, capped at three attempts.
- Economic framing is notably candid: the always-on vector-cache cluster (MemoryDB) has a fixed monthly cost, so caching only pays off above some query-repetition volume — a real "break-even" caveat rather than a blanket performance claim.
- Architecture supports pluggable database backends (Redshift, RDS Postgres/MySQL, Snowflake) via a factory/connector pattern, and runs on AWS's managed AgentCore runtime with per-request tracing/observability.

## Quote

> A cache the LLM consults but then talks over saves almost nothing end to end.
