---
title: 'Zuora closes the agent optimization loop: Turning production traces for agentic
  RL with Amazon Bedrock AgentCore and Amazon SageMaker AI'
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/
author: Youzhi Luo
date_published: '2026-12-22'
date_captured: '2026-12-23'
ingest_method: feed
model: claude-sonnet-5
---

# Zuora closes the agent optimization loop: Turning production traces for agentic RL with Amazon Bedrock AgentCore and Amazon SageMaker AI

## Insights

- Zuora replaced Claude Sonnet 4.5 with an open-weight model (Qwen3.6-27B) for a production on-call incident-triage agent, motivated by a need for model customization rather than performance alone — then had to close the resulting capability gap via prompt optimization and RL rather than just prompting.
- The optimization pipeline is built entirely from production traces, with no human-labeled data: a replayable mock environment (frozen DB snapshot + real SQL engine) reconstructed from traces preserved ~85% of the production agent's incident patterns, enabling safe offline testing against a live system that changes every minute.
- Two distinct optimization levers were tested separately and combined: automated system-prompt optimization (AgentCore recommendations, evaluator-driven, no retraining) and multi-turn reinforcement learning (SageMaker AI) using the original "expert" model's verdicts as the reward/reference signal in place of human labels.
- Reported results: P2 incident recall rose from 45.3% (base model, online) to 60.0% (prompt-only), 89.7% (RL-only), and 93.3% (combined) — prompt optimization and RL are framed as complementary, not substitutes, with RL contributing roughly 2x the gain of prompting alone.
- Trace analysis showed *why* RL improved behavior: the base model often detected anomalies but didn't act on them, whereas RL-trained model escalated them; it also made more evidence-based queries while generating ~36% less reasoning text — suggesting RL shifted the agent from passive observation to decisive action.
- Framed as a replicable pattern for "closing the loop": production traces → replayable sandbox → reference-model-as-reward-signal → RL fine-tuning, presented as removing the need for hand-built RL datasets when an existing production agent already generates trustworthy verdicts.

## Quote

> Many teams assume that RL requires a hand-built dataset. Zuora's production traces supplied the training tasks.
