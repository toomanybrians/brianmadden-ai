---
title: The Workspace Is Not the Destination
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://andyjmorgan.substack.com/p/the-workspace-is-not-the-destination
author: Andrew Morgan <andyjmorgan@substack.com>
date_published: '2026-12-16'
date_captured: '2026-12-17'
ingest_method: email
model: claude-sonnet-5
---

# The Workspace Is Not the Destination

## Insights

- The author argues the current model of running AI coding agents (choosing a machine, SSH-ing into remote dev workspaces like GitHub Codespaces or VS Code Remote SSH) is a transitional step borrowed wholesale from pre-agent developer tooling, not an end state.
- Vendors are beginning to decouple agent execution from a specific developer-owned machine: Citrix's SecurSpaces integrates with Claude Code's self-hosted runners so work can be dispatched into managed infrastructure without a direct SSH session, while Coder runs its own agent loop in a control plane and executes commands against a workspace that doesn't need a full agent harness installed.
- The piece draws a sustained analogy to the history of end-user computing (Terminal Services → persistent VDI → VMware's Just-in-Time Management Platform with Instant Clones), arguing that agent infrastructure is repeating the same arc: from shared sessions, to dedicated-but-wasteful persistent environments, to on-demand provisioning from a common image with idle-resource reclamation.
- A key sizing problem is identified: a developer running many concurrent agents (the piece uses twenty as an example) doesn't need capacity for peak simultaneous load nor a permanently dedicated environment per agent — resource allocation should track actual work being done at a given moment, not the number of open sessions.
- Google's donation of Agent Substrate and gVisor to CNCF is described as "VDI for containers": a pool of pre-warmed Kubernetes pods separates stateful "actors" from "workers," allowing execution state to be checkpointed and restored (reported at under 500ms) so idle capacity can be reclaimed without losing in-memory agent state.
- The author distinguishes workloads that need a full filesystem/shell sandbox from lighter-weight ones (MCP calls, API lookups) that don't, citing OpenAI's Agents API as separating the hosted harness from an optional execution environment, and highlights virtual-actor frameworks (Microsoft Orleans, Proto.Actor) as a model for giving agents stable identities independent of any specific machine.
- Several vendors (Citrix, Anthropic's hosted Claude Code, Google's Agent Substrate, Coder) are separately moving to keep developer credentials outside the agent's sandbox via proxies/gateways, so the environment can be discarded or checkpointed without exposing or needing to manage copies of credentials.
- The author flags portable "agent personas" (skills, instructions, MCP configs, tooling preferences) as a current pain point when moving between machines or harnesses, pointing to Databricks' Omnigent as an early example of defining these independently of both harness and machine.
- Predictions for 2027: workspace vendors will serve agent platforms directly rather than only developers; compute will be provisioned per unit of work rather than per session lifetime; portable personas and credential proxies will grow; users will increasingly specify a repo/task rather than choosing a machine.
- The author flags an unresolved problem distinct from the VDI analogy: unlike a human VDI session with one known identity, a single agent may be interacted with by multiple people with differing authority levels during one piece of work, complicating permissions — noted as the subject of a future article.

## Quote

> We’ve taken a model for remotely executing human development workloads and applied it to agents.
