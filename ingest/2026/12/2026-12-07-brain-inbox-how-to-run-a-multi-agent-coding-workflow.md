---
title: How to Run a Multi-Agent Coding Workflow
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://sischool.substack.com/p/how-to-run-a-multi-agent-coding-workflow
author: Super Intelligence School <sischool@substack.com>
date_published: '2026-12-06'
date_captured: '2026-12-07'
ingest_method: email
model: claude-sonnet-5
---

# How to Run a Multi-Agent Coding Workflow

## Insights

- A multi-agent coding workflow (Paseo) coordinates Claude Code and Codex working in parallel, with one model (Opus) drafting a plan and another (Astra) challenging its assumptions before implementation starts.
- Agreed acceptance criteria are written into a shared PLAN.md file so implementation agents and reviewers work from the same definition of "done."
- Code review is governed by an explicit scoring rule: each finding gets frequency and severity scores (1-10) that are multiplied; results under 15 get filed as an issue without blocking the merge, while severity ≥8 forces a fix when money, privacy, or sign-in is at stake.
- By the third review round, reviewers are required to name the specific defect blocking merge — a mechanism aimed at stopping open-ended, ever-expanding review cycles.
- The coordinator agent handles task assignment, parallel worktrees, routing PRs through review, running combined changes through tests, and merging — but production approval and final sign-off remain human responsibilities.
- The piece frames the core problem as not lacking defined requirements but lacking a rule for when review itself should conclude, illustrated by a one-line retry fix ballooning to 918 added lines.

## Quote

> What it lacked was a rule for when the review should end.
