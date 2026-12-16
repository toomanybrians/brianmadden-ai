---
title: Monitor, compare, and improve models with generative AI online model monitoring
  in SageMaker AI optimizer
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/monitor-compare-and-improve-models-with-generative-ai-online-model-monitoring-in-sagemaker-ai-optimizer/
author: Suheel Farooq
date_published: '2026-12-15'
date_captured: '2026-12-16'
ingest_method: feed
model: claude-sonnet-5
---

# Monitor, compare, and improve models with generative AI online model monitoring in SageMaker AI optimizer

## Insights

- AWS launched generative AI online model monitoring in SageMaker AI: a feature that samples live production traffic (as often as every 5 minutes), scores each request/response pair ("trace") against evaluator criteria (built-in LLM judge, custom LLM-as-judge prompt, or a Lambda-based code evaluator), and writes pass/fail results plus reasoning to CloudWatch for alerting.
- Core problem being addressed: generative AI quality can degrade silently in production (e.g., a retrieval bug dropping context) while standard ops metrics like latency and HTTP status stay normal — traditional monitoring misses semantic/quality failures.
- Demonstrated workflow: shadow variants let a cheaper/smaller candidate model (Qwen3-8B vs. production Qwen3-32B) receive a copy of live traffic and be scored against the same criteria without affecting customers, enabling direct quality/cost/latency comparison before promotion.
- Case study showed pass-score strictness matters: a lenient pass threshold (4/6) would have hidden a real regression (helpfulness dropping from 80% to 36%), while a stricter threshold (5/6) surfaced it — illustrating that monitoring design choices determine whether failures are caught at all.
- Fine-tuning loop described: failed shadow traces were exported, turned into synthetic training data (996 rows) plus a held-out test set (234 questions), and two LoRA fine-tuning iterations (13–16 minutes each) closed most of the quality gap with the smaller model, though it still made some date/number comparison errors and wasn't yet promoted.
- The smaller fine-tuned model, deployed on half the instance size, ran faster (~0.8–0.9s median latency vs ~1.1s for production) and matched production on faithfulness/helpfulness/tone checks — framed as a cost-saving candidate still pending full validation.

## Quote

> A generative AI assistant can start giving worse answers the day it reaches production, and your operational dashboards may not show it.
