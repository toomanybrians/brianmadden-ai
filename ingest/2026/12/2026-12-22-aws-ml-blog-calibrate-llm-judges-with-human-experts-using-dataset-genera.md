---
title: Calibrate LLM judges with human experts using dataset generation in Amazon
  Bedrock AgentCore evaluation
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/calibrate-llm-judges-with-human-experts-using-dataset-generation-in-amazon-bedrock-agentcore-evaluation/
author: Aman Arora
date_published: '2026-12-21'
date_captured: '2026-12-22'
ingest_method: feed
model: claude-sonnet-5
---

# Calibrate LLM judges with human experts using dataset generation in Amazon Bedrock AgentCore evaluation

## Insights

- AWS launched dataset generation in Amazon Bedrock AgentCore evaluation (public preview, Nov) to turn stored agent sessions from production traffic into test scenarios, replacing manual trace-hunting in CloudWatch.
- Core problem addressed: LLM-as-a-judge systems can score agent responses as "complete and well written" while missing the actual business outcome — e.g., an insurance agent answering clearly but never resolving the coverage question. Optimizing against a miscalibrated judge can make dev/test scores rise while real task completion stays flat.
- The proposed workflow separates defining ground truth from scoring: SMEs independently write the expected business outcome and rationale first, then score agent behavior blind to judge scores, to avoid anchoring bias. Reviewer agreement (quadratic weighted kappa) is checked before trusting the judge comparison.
- Judges are evaluated against SME scores using multiple metrics together (kappa, Spearman correlation, MAE, severe false-pass rate, repeatability) because a judge can rank cases correctly in aggregate while still giving passing scores to high-impact failures.
- Once a judge is selected, both the judge config and the calibration dataset are versioned/frozen, functioning like a regression test suite for future agent changes (prompt/model/tool updates re-run against the same fixed standard).
- Caveat emphasized in the piece itself: held-out validation sets can be small (e.g., 3 cases), giving wide statistical uncertainty bounds (e.g., 95% upper bound of 0.79 on false-pass rate) — small-sample calibration claims should be treated cautiously.

## Quote

> A general-purpose judge might score the response highly because it gives clear next steps. But the claimant's central coverage question remains unanswered.
