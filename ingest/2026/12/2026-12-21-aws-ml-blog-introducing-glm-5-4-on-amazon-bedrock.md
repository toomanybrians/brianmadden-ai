---
title: Introducing GLM 5.4 on Amazon Bedrock
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/introducing-glm-5-4-on-amazon-bedrock/
author: Alex Thewsey
date_published: '2026-12-18'
date_captured: '2026-12-21'
ingest_method: feed
model: claude-sonnet-5
---

# Introducing GLM 5.4 on Amazon Bedrock

## Insights

- GLM 5.4 (Z.ai) is now available on Amazon Bedrock as a managed, pay-per-token model, removing the need to operate model-serving infrastructure directly.
- Z.ai describes GLM 5.4 as its first flagship built on a "loop transformer architecture" — a shared 28-layer block run twice, letting a second pass refine the first without duplicating weights.
- Z.ai frames a "generalized coding" concept: extending code-generation techniques beyond software to produce designs, games, and videos, with a coding agent that plans, uses tools, and revises output based on test results.
- GLM 5.4 adds image and video input support, which the prior GLM 5.3 lacked.
- Bedrock's hosting uses a "zero operator access" data model — Z.ai has no access to customer prompts, completions, or logs, and data isn't used for training, per AWS's stated data boundary.
- The post demonstrates integration with OpenCode (an open-source, model-agnostic coding agent) via Bedrock's inference profiles, including a demo where the model built a browser game prototype without manual coding.

## Quote

> Z.ai describes GLM 5.4 as its first flagship model built on a loop transformer architecture.
