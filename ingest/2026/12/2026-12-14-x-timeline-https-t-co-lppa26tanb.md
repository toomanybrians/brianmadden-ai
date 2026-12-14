---
title: https://t.co/lppA26tAnB
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/DanielMiessler/status/2132217546111881593
author: '@DanielMiessler'
date_published: '2026-12-13'
date_captured: '2026-12-14'
ingest_method: x
model: claude-sonnet-5
---

# https://t.co/lppA26tAnB

## Insights

- The "Ideal State Artifact" (ISA) is proposed as a single living document per project that replaces separate specs, plan files, test lists, and status docs — combining the goal state, criteria, decisions, and evidence of progress in one place.
- Core design principle: since AI is now very good at execution, the costly failure mode shifts to building the wrong thing well — so the document front-loads "direction" (a plain-language ideal state at three levels of depth) before any criteria or tests are defined.
- Work is broken into atomic, falsifiable "Ideal State Criteria" (ISCs), each paired with an eval (code assert, judged question, model judge, or human check in escalating order), so the document's criteria double as its test suite.
- Explicit anti-criteria capture things that must *not* happen (e.g., "no user accounts in v1"), addressing the classic goal-misspecification problem where optimizing a narrow goal can produce unwanted side effects.
- Criterion IDs are stable through edits (splitting ISC-7 yields ISC-7.1/7.2), preserving traceability between old commits and current state as the document evolves.
- The same document structure is claimed to scale from a single coding task to an entire life plan (via "TELOS"), and for deployed software doubles as a post-deploy health contract.

## Quote

> AI is already extraordinary at execution, so the expensive failure now is building the wrong thing perfectly and testing it thoroughly.
