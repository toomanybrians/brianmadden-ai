---
title: Build Software with Anthropic | Full Course
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://sischool.substack.com/p/build-software-with-anthropic-full
author: Super Intelligence School <sischool@substack.com>
date_published: '2026-11-27'
date_captured: '2026-11-30'
ingest_method: email
model: claude-sonnet-5
---

# Build Software with Anthropic | Full Course

## Insights

- The course's worked example centers on a failure mode where every individual data point in an AI-generated document is factually genuine (real numbers, real customer wording) yet the assembled output gives a wrong instruction — truth at the token level doesn't guarantee correctness at the document level.
- The proposed system has Claude draft a job ticket from a sequence of emails while keeping each entry traceable to its literal source text, then uses separate Python-side checks to validate each quoted figure against its original email rather than trusting the model's synthesis.
- A key design problem raised: handling supersession across multiple messages — later emails can update some fields (quantity) while earlier ones still hold for others (paper size), so neither "read only the latest message" nor "merge everything blindly" is a safe default rule.
- The course frames five local test cases as the validation method, including one designed to catch a correct-looking value placed in the wrong structured field — a subtler error class than outright hallucination.
- The overall framing positions traceability (showing "where each decision came from") as the actual deliverable, not just task automation — the output is designed to let a human operator audit provenance before acting.

## Quote

> Every word on the ticket can be genuine while the instruction it gives the operator is wrong.
