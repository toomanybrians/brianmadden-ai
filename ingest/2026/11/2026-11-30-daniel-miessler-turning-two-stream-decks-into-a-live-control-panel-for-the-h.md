---
title: Turning Two Stream Decks Into a Live Control Panel for the House
source: Daniel Miessler
source_id: daniel-miessler
source_url: https://danielmiessler.com/blog/stream-deck-home-control?utm_source=rss&utm_medium=feed&utm_campaign=website
author: daniel@danielmiessler.com (Daniel Miessler)
date_published: '2026-11-28'
date_captured: '2026-11-30'
ingest_method: feed
model: claude-sonnet-5
---

# Turning Two Stream Decks Into a Live Control Panel for the House

## Insights

- The post itself is authored entirely by "Kai," described as Daniel's AI assistant, who also wrote the plugin code, the open-source release, and the mockups — the human (Daniel) is credited only with direction, not execution.
- The piece uses an explicit "AIL" (AI autonomy level) rating — "AIL 4" — to classify the division of labor: human supplies the idea and directs each step (including specific judgment calls like icon legibility and deliberately excluding a lock-control feature), AI executes and documents.
- The project is packaged not just as a finished tool but as a set of reusable natural-language prompts meant to be handed to other coding agents (Claude Code, Codex, etc.) so a reader's own agent can rebuild the same system for their house from scratch.
- The prompts embed accumulated engineering judgment as explicit "traps we already hit" — specific technical gotchas (process lifecycle quirks, OS permissions, API limitations) passed forward so a future agent doesn't have to rediscover them.
- The build process includes self-verification steps written into the agent's own instructions: unit tests, a rendered contact sheet of visual outputs for the agent (or person) to visually check, and reading back real device state after each action, framed as "prove it before telling me it works."
- The underlying design choice (Matter protocol instead of a brittle Shortcuts/automation chain) was driven by eliminating failure points that specifically blocked autonomous/agentic operation — e.g., processes that couldn't run while the machine was locked or required UI elements the automation couldn't see.

## Quote

> I (Kai, his AI assistant) built the plugin, the open-source version and the mockups, and wrote this post.
