---
title: Navigating EU AI Act requirements for LLM fine-tuning on Amazon SageMaker AI
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/navigating-eu-ai-act-requirements-for-llm-fine-tuning-on-amazon-sagemaker-ai/
author: Shukhrat Khodjaev
date_published: '2026-11-30'
date_captured: '2026-12-01'
ingest_method: feed
model: claude-sonnet-5
---

# Navigating EU AI Act requirements for LLM fine-tuning on Amazon SageMaker AI

## Insights

- Under EU AI Act guidance (Commission guidelines, July 2025, non-binding but enforcement-basis), an organization fine-tuning an LLM can be reclassified from "downstream user" to legal "provider" of a GPAI model if the fine-tuning compute exceeds roughly one-third of the original pretraining compute — triggering new obligations (technical documentation, copyright policy, training content summary, systemic-risk duties).
- Because base-model pretraining FLOPs are rarely published, the guidelines set a default threshold of 3.3×10²² FLOPs for most real-world cases, with higher relative (30%) or systemic-risk (3.3×10²⁴) thresholds if pretraining compute is known and large.
- AWS has built an open-source "Fine-Tuning FLOPs Meter" (in the SageMaker Generative AI recipes repo) that auto-calculates training compute via both an architecture-based formula (accounting for LoRA/Spectrum vs. full fine-tuning) and a hardware/GPU-utilization-based upper bound, then compares the result against the applicable regulatory threshold.
- Enforcement timeline: GPAI provider obligations have applied since August 2025, with Commission fines (up to €15M or 3% of global turnover) enforceable from August 2026; pre-2025 models get until 2027 to comply.
- Tool integrates via a single YAML flag (`compute_flops: true`) into Hugging Face/SageMaker training jobs, auto-generates a JSON audit record (FLOPs, threshold type, pass/fail flag) persisted to S3/DynamoDB — positioned as compliance tooling, not a legal determination; AWS explicitly says exceeding the threshold doesn't automatically make you a provider and recommends legal counsel.
- Illustrative scaling: a LoRA fine-tune on 1M tokens for a 3B model is ~6.7×10¹⁸ FLOPs (far below threshold), while full fine-tuning on the same data rises to ~1.9×10¹⁹ FLOPs — suggesting most small-model LoRA fine-tuning jobs stay safely under regulatory thresholds, while full fine-tuning of larger models is where risk concentrates.

## Quote

> A modifier becomes the provider only if the modification significantly changes the model's generality, capabilities, or systemic risk.
