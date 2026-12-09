---
title: The Terminal Renaissance May Be Short-Lived
source: Andrew Morgan
source_id: andrew-morgan
source_url: https://andrewmorgan.ai/p/the-terminal-renaissance-may-be-short
author: Andrew Morgan
date_published: '2026-12-08'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# The Terminal Renaissance May Be Short-Lived

## Insights

- Argues coding agent interfaces are shifting away from terminal UIs (TUIs) toward native desktop/web apps, citing Anthropic's Claude Code desktop app (Nov 2025) and OpenAI's native Codex app (Feb 2026) as evidence, even though both vendors still maintain TUIs in parallel.
- Draws a historical parallel to his career at Dell, where engineers resisted migrating from a character-based terminal app (CEDPS) to a richer web app (DellServ) due to productivity and muscle-memory attachment — suggesting today's terminal loyalty among developers may follow a similar, eventually-reversing pattern.
- Describes an emerging ecosystem of tools (Herdr, cmux, Agent Deck, Warp, Rex, T3 Code, Orca, Zed, Omnigent) built to manage multiple concurrent coding agents — session tracking, persistence, remote access — even as the same problems are being solved natively by harness vendors.
- Notes OpenAI's architectural move to decouple its Codex harness from the terminal entirely (the "App Server," described in a Feb 2026 engineering post), exposing a JSON-RPC-style protocol so any client can interact with the agent loop without rendering a terminal; Anthropic's Claude Agent SDK offers similar structured programmatic access.
- Flags a "protocol paradox": some vendors (e.g., Superlogical, via OSC 7501/7577 extensions) are investing in making the terminal itself more agent-aware (status, resume) at the same time harness vendors are building structured APIs that bypass the terminal — read as two contradictory bets on where agent UX is heading.
- Points out non-engineering use cases driving the same shift: Anthropic's Cowork (Jan 2026, later merged with Chat) brought agent delegation to non-technical users via a GUI, since terminal access was never viable for accountants or marketers.
- Predicts terminal-first and native-app tools will converge in 2027, with the "terminal" becoming one access preference among several (desktop, web, mobile) rather than the dominant interface; also expresses discomfort with one vendor's (T3's) telemetry practices and anticipates commercial pressure as harness vendors absorb third-party functionality.

## Quote

> I'd be quite happy never to open an agent TUI again.
