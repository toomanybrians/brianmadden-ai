---
title: Introducing Claude Opus 5.6 and Claude Sonnet 5.6 on AWS
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/introducing-claude-opus-5-6-and-claude-sonnet-5-6-on-aws/
author: Dani Mitchell
date_published: '2026-12-21'
date_captured: '2026-12-22'
ingest_method: feed
model: claude-sonnet-5
---

# Introducing Claude Opus 5.6 and Claude Sonnet 5.6 on AWS

## Insights

- Claude Opus 5.6 is positioned for long-horizon, low-supervision work (auditing large codebases, tracing outages) and for deeper reading of long source documents in finance/law contexts.
- Opus 5.6's upgraded vision/spatial reasoning extends it into physical simulation, engineering, 3D prototyping, and code-generated video/animation — framed as new use cases beyond text/code work.
- Claude Sonnet 5.6 is pitched as the everyday workhorse: coding within existing project conventions, self-checking/explaining its changes, and sustaining "Chief of Staff"-style assistant tasks (email, scheduling, follow-ups) across a full workday.
- A multi-model orchestration pattern is introduced: Opus (or "Claude Fable 5.2," mentioned without explanation) acts as lead/orchestrator, delegating well-defined subtasks to parallel Sonnet instances to control cost and reserve the stronger model for harder problems.
- Governance/compliance framing is prominent: Opus 5.6 is a "Covered Model" requiring default 30-day prompt/completion retention and human safety review (performed by AWS within the AWS boundary), with an opt-in Enterprise Frontier Safeguards (EFS) mode offering zero data retention for eligible customers.
- Both models support Bedrock batch inference at 50% discount for asynchronous workloads, and Sonnet 5.6 adds expanded safety safeguards specifically for biology and cryptanalysis misuse categories, with configurable fallback routing to other models when flagged.

## Quote

> Claude Sonnet 5.6 can handle the routine steps in a larger agent workflow, keeping costs down and saving Claude Opus and Claude Fable for the hardest problems.
