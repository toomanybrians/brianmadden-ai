---
title: Author Dogwood policies in your coding agent for Amazon Bedrock AgentCore
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/author-dogwood-policies-in-your-coding-agent-for-amazon-bedrock-agentcore/
author: Rui Dong
date_published: '2026-12-22'
date_captured: '2026-12-23'
ingest_method: feed
model: claude-sonnet-5
---

# Author Dogwood policies in your coding agent for Amazon Bedrock AgentCore

## Insights

- AWS introduces a "writing-agentcore-policy" skill that lets developers draft governance policies (in the open-source "Dogwood" language) directly inside a coding agent session, rather than through a separate managed authoring tool — keeping policy files versioned alongside the project's tool code before any gateway/policy engine even exists.
- The skill translates natural-language compliance rules into enforceable policies by reading actual tool schemas (MCP, OpenAPI 3, Smithy JSON AST) and strictly refuses to invent field names or synonyms — e.g., it rejected a rule referencing a "comment" field because the tool schema only had "description," flagging it for human review instead of guessing.
- Specific wording drives specific policy semantics: "attempt" triggers counting of all calls including denied/failed ones, "successfully filed" requires a completed response event, and "only if" generates a hard "forbid" (which overrides any permit) rather than a conditional "permit."
- The system explicitly surfaces its own assumptions (e.g., default detection thresholds, unit conversions like dollars-to-cents, per-session history counting) rather than silently embedding them, and separates "not translatable" rules (like recurring weekly schedules, which the policy language can't express) into a distinct reviewable bucket.
- Validation is multi-stage and conservative: local syntax/schema checks, optional Dogwood CLI checks, and service-limit checks; the agent attempts up to three automated repair rounds but is constrained never to weaken or drop a condition during repair, and nothing is submitted without explicit human approval.
- A structural caveat: a "forbid" policy restricts but doesn't confirm legality — if no corresponding "permit" exists for a tool, AWS's backend service flags the new forbid policy as "Overly Restrictive" at submission time.

## Quote

> "Validation confirms that a policy is well-formed and fits the schema. It does not confirm that the policy says what you meant."
