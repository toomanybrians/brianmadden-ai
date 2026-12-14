---
title: How to Build and Test AI Agents with Memory & Skills
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://sischool.substack.com/p/how-to-build-and-test-ai-agents-with
author: Super Intelligence School <sischool@substack.com>
date_published: '2026-12-04'
date_captured: '2026-12-04'
ingest_method: email
model: claude-sonnet-5
---

# How to Build and Test AI Agents with Memory & Skills

## Insights

- Draws a distinction between ephemeral content (data that changes each cycle, e.g. this week's numbers) and persistent context (audience, sources, reasoning for edits) — the latter is what's worth capturing for reuse.
- Proposes a two-part structure for agent configuration: a "memory file" holding stable facts/context, and a "skill" holding the reusable process/steps for producing a recurring deliverable.
- Recommends testing a skill against a set of historical examples (including ones that required rewrites) before trusting it, rather than just checking fluency on one case.
- Argues that evaluating instruction changes against multiple past examples reveals whether a fix addresses a recurring mistake or just overfits to the example in front of you.
- Once a skill passes these checks, it can be put on a recurring schedule for automated execution.
- Frames agent setup as independent of model choice: a local folder (used with tools like Claude Code, Codex, or self-hosted options like Hermes Agent/OpenClaw) can be version-tracked with Git and reused across different underlying models.

## Quote

> The audience, the sources, and your reasons for cutting the first two drafts will still matter.
