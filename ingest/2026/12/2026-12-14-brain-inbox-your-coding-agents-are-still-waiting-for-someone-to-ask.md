---
title: ⚙️ Your coding agents are still waiting for someone to ask
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://archive.thedeepview.com/p/your-coding-agents-are-still-waiting-for-someone-to-ask
author: The Deep View <newsletter@thedeepview.co>
date_published: '2026-12-12'
date_captured: '2026-12-14'
ingest_method: email
model: claude-sonnet-5
---

# ⚙️ Your coding agents are still waiting for someone to ask

## Insights

- Most coding agent use today is still "human-prompted": a developer opens the agent, describes a task, and watches it work — meaning agent throughput is capped by how many people remember to ask, not by agent capability.
- "Headless jobs" are proposed as the next step: agents triggered by events (PR opened, issue labeled, scheduled time) rather than by a person typing a prompt, with instructions stored in the repo so updating a written standard changes future runs automatically.
- The work that tends to fall through the cracks under prompt-only usage is exactly the low-glamour, recurring stuff — docs checks, standards enforcement, issue triage — because nobody thinks to explicitly ask for it, and its absence shows up later as drift (stale docs, inconsistent code, unexamined issues).
- The barrier to automating this isn't agent intelligence but governance: unmonitored overnight jobs need predefined boundaries on where they run, what they can access, and what they can change — unlike laptop-based agent use, which inherits whatever credentials/network access a developer happens to have, with no visibility into what the agent did.
- Described practices from one engineering team's internal use: docs checks on every PR, a weekly rubric-based "scorecard" grading modules in a registry, first-pass triage on labeled issues, and multi-agent review panels on PRs — all non-blocking (advisory) with a human still required to approve merges.
- Stated adoption pattern: start with low-risk recurring chores, codify the standard as a reviewable artifact (not reviewer tribal knowledge), keep humans in the merge-approval loop, and introduce advisory-only automation before adding hard gates — framed as how trust in agent automation gets built incrementally.

## Quote

> The work that slips is the work nobody thinks to ask for.
