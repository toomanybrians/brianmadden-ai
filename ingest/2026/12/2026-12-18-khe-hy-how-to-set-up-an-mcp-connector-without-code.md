---
title: How to set up an MCP Connector (without code)
source: Future-Proof Your Career with AI
source_id: khe-hy
source_url: https://khemaridh.substack.com/p/how-to-keep-up-with-ai-without-trying
author: Khe Hy
date_published: '2026-12-17'
date_captured: '2026-12-18'
ingest_method: feed
model: claude-sonnet-5
---

# How to set up an MCP Connector (without code)

## Insights

- An MCP connector works as a server that an LLM communicates with via "tool calls" — translating a user's natural-language query into a request, retrieving stored data, and returning a result.
- The author built a connector pulling from three sources: his newsletter archive, his Readwise reading/watching/listening list, and a Notion page of curated follows — aiming for dynamic, real-time Q&A rather than static content browsing.
- Architecture detail: Cloudflare Workers hosts the server/database (SQLite) and runs on ~2,300 lines of TypeScript (written by Claude Code); hourly cron jobs ingest new content, run an LLM check for AI-relevance, then chunk and store it in both a SQL database (keyword search) and a vector database (concept search), with a "judge LLM" picking the better result per query.
- Defined tool calls include get_recent, get_favorites, reading_list_for (role/goal-based starter packs), and get_khe_take (retrieving the author's stated opinions from his own writing).
- Setup is positioned as non-technical: users add a connector URL into Claude, ChatGPT, Gemini, or Grok Bot via each platform's connector settings.
- Core argument: content consumption is shifting away from visiting static websites/apps toward agents proactively checking curated sources on a user's behalf, pushing contextualized information to them rather than requiring manual browsing.

## Quote

> We're no longer going to visit static websites and apps. Information will be served to us — curated and contextualized — via agents.
