---
title: Agent Harnesses, Explained visually
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://opinionai.substack.com/p/agent-harnesses-explained-visually
author: Opinion AI <opinionai@substack.com>
date_published: '2026-12-05'
date_captured: '2026-12-07'
ingest_method: email
model: claude-sonnet-5
---

# Agent Harnesses, Explained visually

## Insights

- An "agent harness" is defined as the software layer that runs an AI session: it controls what information reaches the model, which tools are available, and what happens after each action — distinct from the model itself.
- Illustrates a concrete failure mode: an AI summarizer converted a hedged, unconfirmed statement ("I'll confirm Monday") into an asserted fact ("Delivery is on Monday"), showing how small errors in automated drafts can propagate.
- Proposes a verification pattern: require every action/claim in a draft to carry a source ID and exact quote, mark missing data as "Unconfirmed," and route failures through one automated repair attempt before surfacing an error to a human and blocking the draft from distribution.
- Frames harness design as a diagrammable system: loops (retry arrows) and graphs (branching outcome paths) that let a builder see where the agent can use judgment, where a simple check suffices, and where the process should halt.
- Cites a Microsoft "Freehand" preprint (December) claiming a custom/simple Python harness achieved 49% lower average cost per task than first-party harnesses across 11 tested settings — though the cost advantage reversed when using lower-tier models.
- Recommends testing a given task twice with a lightweight harness before scaling up to more agents or a more expensive model.

## Quote

> An agent harness is the software that runs an AI session.
