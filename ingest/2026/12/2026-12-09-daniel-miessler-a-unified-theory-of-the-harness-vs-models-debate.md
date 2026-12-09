---
title: A Unified Theory of the Harness vs. Models Debate
source: Daniel Miessler
source_id: daniel-miessler
source_url: https://danielmiessler.com/blog/harness-vs-models-unified-theory?utm_source=rss&utm_medium=feed&utm_campaign=website
author: daniel@danielmiessler.com (Daniel Miessler)
date_published: '2026-12-08'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# A Unified Theory of the Harness vs. Models Debate

## Insights

- Miessler frames the "harness vs. models" debate as a false binary: the issue isn't whether to use a harness at all, but what kind of content the harness contains — "how" instructions versus "what" specifications.
- He applies Sutton's Bitter Lesson to prompt/harness design (his term: "Bitter Lesson Engineering"): as models get smarter, explicit step-by-step instructions on *how* to do a task become counterproductive friction, since general scaled-compute methods outperform hand-coded procedures.
- Even a very capable model still can't infer a user's preferences or "read your mind" — so harnesses must retain and clarify the "what": desired outcomes, quality bar (he calls this "Euphoric Surprise"), and constraints like security policy.
- He predicts harnesses will evolve by 2027 into systems purely for communicating desired outcomes/preferences to AI, rather than prescribing methods.
- Includes a concrete migration prompt instructing an AI assistant to audit an existing harness (skills, hooks, workflows, doctrine), separate prescriptive "how" content from preference/outcome "what" content, and produce a plan to move from a brittle, friction-adding harness to an "anti-fragile" one that improves automatically as models improve.
- Cites an example (Philipp Schmid of Google DeepMind) of someone reportedly deleting 90% of his harness, used as supporting evidence for the shift toward minimal, outcome-focused harnesses.

## Quote

> The problem is not the harness itself; it's the content of the harness.
