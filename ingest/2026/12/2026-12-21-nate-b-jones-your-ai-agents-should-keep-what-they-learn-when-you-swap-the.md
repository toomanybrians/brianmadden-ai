---
title: Your AI Agents Should Keep What They Learn When You Swap The Model
source: Nate B. Jones
source_id: nate-b-jones
source_url: https://www.youtube.com/watch?v=yRsUZweHg8c
author: AI News & Strategy Daily | Nate B Jones
date_published: '2026-12-20'
date_captured: '2026-12-21'
ingest_method: feed
model: claude-sonnet-5
content_basis: transcript
---

# Your AI Agents Should Keep What They Learn When You Swap The Model

## Fit with Brian's work

**Fit: direct.** The conversation is squarely about enterprise agent memory, model portability, token/governance questions, and the employee-vs-customer-facing AI split — all territory Brian is actively developing (bitter lesson, cognitive stack, token/compute-scarcity thread, governance-before-autonomy).

- The core advice — own your memory layer, assume the model underneath will be swapped — is a concrete vendor-side (MongoDB) articulation of Brian's "plan for the invariants, not the bubble" thesis and his data-portability move on the bubble-pop checklist, applied to agent memory specifically rather than second-brain files.
- The claim that ~80% of enterprise AI deployments are employee-facing, not customer-facing, is a hard number that supports Brian's worker-led-adoption thesis and complicates the "autonomous customer-facing agents are imminent" narrative he's skeptical of.
- The bank example — only the top 10% of NOC engineers get write access to agent memory, everyone else gets read access — is a concrete, named instance of the "role structure instead of open access" governance pattern Brian describes in the knowledge factory (input/output owners, SMEs), independently converged on rather than citing him.
- The "memories stored by future utility rather than by collection time" distinction (second-gen memory vs. long/short-term memory) is a mechanism Brian hasn't named explicitly but maps directly onto his Tier 2 canonical-knowledge-block argument — capturing the *why*/reusable judgment, not just logging events.
- The identity-scoped governance example (assistant manager vs. manager, same code/LLM/memory, different dollar authority tied to IAM identity) is a clean, concrete instance of the agent-identity argument Brian has been building (CrowdStrike's Agentic Identity Provider note, restricted-rights non-human accounts) — this is a second vendor independently landing on the same shape.
- The "confident idiots" framing — agents claim to have learned a correction but repeat the same mistake next session — is direct evidence for Brian's cognitive-debt / agent-reliability skepticism ("separating what's real from what isn't") and for why memory engineering, not model quality, is the fix.

## Insights

### Memory and model portability
- Pete Johnson (MongoDB Field CTO for AI) frames three core LLM limitations as problems web development already solved: stateless context windows (fixed via short/long-term memory), frontier training on public data only (fixed via RAG), and knowledge cutoffs (fixed via MCP tools) — he compares this moment to "web before there was the LAMP stack."
- Johnson's recurring IT-leader question: "what's the best model for your agents going to be 18 months from now?" — unanswerable, so the strategic move is to avoid choices that lock in flexibility (on-prem vs. hyperscaler, Anthropic-on-Bedrock vs. OpenAI direct).
- MongoDB's positioning is explicitly "selling choice" — customers want "sovereign memory" they control and a buffet-style architecture that slots into whatever harness/tools they already use.
- Storing agent memory based on *how it will be reused* (second-generation memory), rather than *when it was collected* (long/short-term memory), is presented as the key architectural advance — it lets agents skip the planning loop entirely on repeat tasks or run a leaner loop with a prior plan reused.
- Memory and RAG pipelines, properly built, make the underlying LLM swappable — portability comes from storing the "goodness" (institutional knowledge) outside the model, not in it.

### Employee-facing vs. customer-facing AI
- Johnson estimates up to 80% of Fortune 500 AI deployments are employee-facing, not customer-facing, for two reasons: data-security blast radius (an employee seeing a coworker's salary is bad; a customer seeing another customer's data is "a VP has to get on a plane" bad) and easier ROI attribution (productivity jumps can be tied back to AI and bonus structures).
- Moving to customer-facing agents at scale requires governance first: which agent gets access to which tool under which circumstances, plus sufficient audit trails to reconstruct why a decision was made, tied into existing IAM.
- A named example: a large international bank piloted agentic memory (not just RAG) in its network operations center, because RAG only captures documented runbooks — not the undocumented troubleshooting knowledge engineers discover in the moment.
- In that bank pilot, only the top 10% of NOC engineers were given write access to the shared memory system; all engineers had read access, creating a "group think" effect where lower performers inherit senior engineers' accumulated plans/solutions.
- Identity-scoped governance example: an assistant manager's agent can authorize inventory orders up to $1,000, a manager's agent up to $5,000 — same code, same LLM, same memory, but different authorization ceiling tied to whose identity the agent runs under, with liability following that identity.

### Agent reliability and historical pattern-matching
- Johnson calls agents "confident idiots" — they claim to understand a correction or critique, then repeat the same behavior in the next session because no persistent learning actually occurred.
- He notes the juxtaposition of mainstream "AI will take all jobs in 18 months" headlines against basic reliability failures (an anecdote: Claude failing to state the correct day of the week) as evidence the public narrative outruns deployed reality.
- Johnson's closing argument: today's agentic-AI limitations (statelessness, proprietary-data gaps, knowledge cutoffs, shadow-IT-style ungoverned adoption by business teams) are structurally identical to problems already solved in prior computing eras (HTTP sessions, cloud shadow IT) — he argues for drawing on "50 years of computer science" rather than treating this as unprecedented.

## Pushback and disagreement

No real pushback — the host (Nate B. Jones) largely agrees with and amplifies Johnson's points throughout, adding his own framing ("storing it based on utility," "Chicken Little world") rather than challenging them.

## Quote

> "It's too early to make choices now that will limit your flexibility 18 months from now." — Pete Johnson
> "We've all worked with confident idiots... now agents are also sometimes they have this false confidence." — Pete Johnson
> "We've got 50 years of computer science that we can reliably draw on to understand what is going on here." — Nate B. Jones

## Not captured

Brief biographical/show-intro framing and the closing banter about writing a book and Legos were skipped as non-substantive.
