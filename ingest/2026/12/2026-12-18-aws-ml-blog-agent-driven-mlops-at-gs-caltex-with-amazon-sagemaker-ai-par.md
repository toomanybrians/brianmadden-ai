---
title: Agent-driven MLOps at GS Caltex with Amazon SageMaker AI, part 2
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/
author: Sangmin Song
date_published: '2026-12-17'
date_captured: '2026-12-18'
ingest_method: feed
model: claude-sonnet-5
---

# Agent-driven MLOps at GS Caltex with Amazon SageMaker AI, part 2

## Insights

- GS Caltex/GS Neotek consolidated scattered MLOps work (manual repo syncing, notebook-to-production refactoring, per-project troubleshooting) into three loci: one standard template + single Jenkins pipeline, a shared GitLab issue board worked by a Claude Code agent, and a short list of human-only decisions.
- The agent (Claude Code calling Claude models via Amazon Bedrock) operates across many model repositories from one shared issue board rather than per-project agents — the board functions as its task list, memory, and control plane; labels (comp/source/type/fix) make its decision scope visible, and a "fix:model-decision" label routes anything touching model logic back to a human owner.
- Permission boundaries are enforced structurally, not via prompt instructions: MCP servers the agent uses expose only read tools (one data-lake server returns row counts/timestamps but never actual values), an AWS-managed MCP server is proxied in read-only mode, and a human must still perform all AWS create/update/delete operations via console/CLI.
- A layered governance scheme separates enforcement strength: CLAUDE.md (low, reference-only), invariants (high — e.g., no AWS writes, production deploys need approval), skills (medium, loaded on demand for recurring procedures), and hooks (highest — mechanically enforced checks like pre-commit verification and production-change confirmation regardless of agent judgment).
- Reported results: onboarding a new model to the pipeline dropped from ~1 week to a median of 4.3 hours (11 projects, range 1.1–9.8 hrs); issue resolution on the board dropped from an estimated ~1 week to a median of ~7 minutes (mean 1.5 hours, skewed by cases needing model-owner sign-off or slow Jenkins builds) — sample sizes explicitly noted as small (11 projects, 7 closed issues).
- Stated design lessons: decide where human approval stops before scaling automation; use the issue board as the agent's persistent memory; let the agent apply judgment to frequently-changing rules while hooks guarantee checks aren't skipped.

## Quote

> The people who know the plant best build the models, and the pipeline and the agent take on the work of running them.
