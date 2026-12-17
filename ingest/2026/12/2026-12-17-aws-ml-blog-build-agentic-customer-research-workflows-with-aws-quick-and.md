---
title: Build agentic customer research workflows with AWS Quick and Listen Labs
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/build-agentic-customer-research-workflows-with-aws-quick-and-listen-labs/
author: Allie Rawson
date_published: '2026-12-16'
date_captured: '2026-12-17'
ingest_method: feed
model: claude-sonnet-5
---

# Build agentic customer research workflows with AWS Quick and Listen Labs

## Insights

- Demonstrates an "agentic research workflow" pattern: AWS Quick (agent workspace) connects to Listen Labs (AI-moderated interview platform) via MCP (Model Context Protocol), letting an agent plan, draft, launch, and analyze customer research studies from a single conversational interface.
- The workflow replaces a traditionally multi-handoff research process (goal-setting, study design, screener drafting, recruitment, transcript analysis, deck-building) with one continuous agent-mediated loop, with human approval gates built in before recruitment/launch.
- Findings stay traceable to source: every theme the agent surfaces links back to a verbatim respondent quote and the underlying interview, positioned as a trust/verification mechanism rather than opaque AI summarization.
- "Skills" in AWS Quick let a team codify a repeatable workflow (e.g., a "Concept Test Skill") with fixed review checkpoints, so other teammates can run the same standardized process without redefining steps each time.
- Agent permissions are scoped to mirror each user's existing Listen Labs access (via personal API key or OAuth) — the agent can only see/edit/launch studies the human user is already authorized for, and launching real studies triggers actual recruitment costs.
- Framed as enabling research earlier in the product cycle (testing messaging directions before copy is finalized) rather than only post-launch A/B testing, and as merging qualitative interview findings with existing business dashboards/metrics in one brief.

## Quote

> Quick plans the work, keeps context, and saves the process as a Skill.
