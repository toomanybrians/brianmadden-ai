---
title: How CentralSquare builds and tests software with AI-driven development
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-centralsquare-builds-and-tests-software-with-ai-driven-development/
author: Bill Screen
date_published: '2026-12-08'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# How CentralSquare builds and tests software with AI-driven development

## Insights

- CentralSquare (government-software ISV) and AWS ran five in-person workshops (March–June 2026) applying an "AI-Driven Development Lifecycle" (AI-DLC) to real work: support tickets, test-coverage gaps, framework upgrades, data migrations, new features.
- Reported before/after results include: test authoring for a payment app (3 weeks → 1 day), removing an unsupported UI component (1.5 weeks → ~1 day), summarizing six support cases (90 min → 5 min), locating a monitoring issue (hours → ~1 min), and ramp-up on pre-screened defects (hours → minutes) — vendor-reported, not independently verified.
- Core practices: connecting AI coding tools (Kiro, Claude Code running Anthropic models via Amazon Bedrock) to DevOps/ticketing/CI-CD systems via Model Context Protocol (MCP); feeding models durable codebase context (CLAUDE.md files, AWS Transform codebase analysis, a semantic index exposed as an MCP server — one engineer reported ~3x more planning artifacts from the index vs. spec-driven workflow alone); packaging recurring workflows as reusable "skills" (e.g., defect resolution, change-impact analysis, parallel resolution, PR review) shared across 100+ engineers.
- A stalled Vue 2→Vue 3 migration (2 months blocked) was unblocked in a 2-day workshop once the team built a Playwright-based side-by-side verification harness, letting an agent confirm identical behavior across versions — framed as showing the real blocker was verification capability, not coding capacity.
- Teams explicitly found limits: one team with a mature process found existing workflows beat the AI-DLC method on small, familiar changes; another team used the methodology to conclude a mapping-library conversion wasn't worth a multi-month retest effort — treated as a positive outcome (avoiding low-value work).
- Developers retain approval gates at requirements, plan, code, test, and review stages; piece frames this as "elevating" developers to direct/multiply AI rather than replacing them, and notes Bedrock's compliance posture (data boundary, no training on customer data, SOC/ISO/FedRAMP Moderate, PrivateLink) as relevant for public-sector use.

## Quote

> Our developers haven't been replaced by AI. They've been elevated above it, directing and multiplying AI rather than the other way around. — Brian Kronengold, CentralSquare Technologies
