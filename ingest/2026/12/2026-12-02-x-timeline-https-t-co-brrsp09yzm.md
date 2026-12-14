---
title: https://t.co/brrsp09yzm
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/DanielMiessler/status/2127850355979620554
author: '@DanielMiessler'
date_published: '2026-12-01'
date_captured: '2026-12-02'
ingest_method: x
model: claude-sonnet-5
---

# https://t.co/brrsp09yzm

## Insights

- Deeds is a proposed alternative to pull requests for measuring software work, built on the premise that PRs measure collaboration, not value — a single developer working with AI agents and pushing straight to production often never opens one.
- The tool classifies every commit diff (never commit messages) into zero or more of three categories: "cap" (a new or deepened capability), "fix" (something moved from broken to sound), or "tend" (invisible upkeep like refactors, dependency bumps, tests).
- Pipeline design: deterministic code extracts 37 facts from a diff, an AI model ("Clef") answers up to 44 scoped questions about those facts in two waves, then 112 hand-written rules (first-match-wins) decide the final classification — the model never makes the final call, rules do.
- Explicit design stance: an uncertain or unconfirmed capability gain is never counted ("no deed" rather than guessing), and text within a diff/comment arguing for its own classification is deliberately ignored to prevent gaming the system.
- Demonstrated on 90 days of the Go repo: 1,065 commits with zero GitHub PRs (Go uses Gerrit for review) were classified into 146 caps, 494 fixes, and 887 tends, plus per-author breakdowns — framed as evidence that commit/PR counts "can't say what" happened, only that something did.
- Ships as a local Claude Code plugin requiring only a Cloudflare Workers AI account (no OpenAI/Anthropic key), runs entirely on the user's machine with secret-stripping before diffs are sent to the model, and has no telemetry or deeds-run account.

## Quote

> I don't think the PR is the right unit of measurement anymore.
