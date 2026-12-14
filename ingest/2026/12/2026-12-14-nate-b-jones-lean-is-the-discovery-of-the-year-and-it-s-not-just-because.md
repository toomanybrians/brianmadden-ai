---
title: Lean Is The Discovery Of The Year (And It’s Not Just Because Of Security)
source: Nate B. Jones
source_id: nate-b-jones
source_url: https://www.youtube.com/watch?v=AXOGHQcxBY0
author: AI News & Strategy Daily | Nate B Jones
date_published: '2026-12-13'
date_captured: '2026-12-14'
ingest_method: feed
model: claude-sonnet-5
content_basis: transcript
---

# Lean Is The Discovery Of The Year (And It’s Not Just Because Of Security)

## Fit with Brian's work

**Fit: direct.** The whole episode is an extended, independently-derived argument for exactly the problem Brian's knowledge factory and specification-bottleneck threads exist to solve: formalizing code is tractable, formalizing business intent is the hard human work nobody's automating.

- Directly extends **the specification bottleneck** ("What's connecting"): Nate's claim that "the real prize is not verified code... it's verified business intent" and that most companies "don't know that" is the same diagnosis in different language — AI removed the cost of building/proving, but didn't touch the cost of knowing what to build or prove.
- Strongly reinforces **the knowledge factory's Tier 2 rationale**: Brian's claim that hallucinations stem from "conflicting information" or "missing information" (the 25,000 vs. 22,000 vs. 21,000 customer-count example) is mirrored almost exactly by Nate's "what is an order?" example — finance, warehouse, and customer each hold a different working definition, unreconciled.
- Supports **the prerequisite clarity problem**: Nate's point that "you can't formalize a business decision that was never made properly" is a direct instance of "AI can't remove friction from a process whose purpose is undefined" — here applied specifically to proof/verification tooling rather than general AI deployment.
- Reinforces the **cognitive stack's** separation of judgment from mechanical layers: proof checkers handle the lowest, most mechanical layer (does the code satisfy the stated rule); the human-judgment layer (what rule should exist, what counts as an edge case, what a customer actually meant) stays irreducibly human — new evidence for "you still haven't changed the way the thinking happens, which is where all the money is."
- New and not yet in Brian's files: a concrete recommended starting methodology for exactly the kind of cross-departmental whiteboard session Tier 2 ingestion needs — pull domain experts from finance/ops/support together, have them narrate what actually happens vs. what should happen, and treat the resulting disagreements as the map of missing decisions. This is close kin to Brian's "log every question the AI can't answer" canon-building method but arrives from a formal-verification angle rather than a documentation one.

## Insights

### Formal verification's reach
- Shopify sent a job candidate an offer letter translated into Lean, flagging "invariants" (rules that can never break) — cited by Toby Lutke (spelling unverified) as an example of ordinary business agreements becoming machine-checkable.
- A mathematician working with Claude produced a Lean proof of the Riemann hypothesis; the original ran 17 million lines, and independent global compile-checks came back clean the next day with no human reading it line by line.
- Five days later, an Anthropic team used Claude to condense the proof to roughly 300,000 lines (over 50x shorter), proving the same statements.
- Anthropic reportedly proved security properties across 123 open-source libraries in October using a proof system called Rock/ROCQ (spelling unverified), extending formalization beyond Lean specifically.
- AWS's Project C2 pairs AI with automated reasoning (including Lean) and reportedly found more than 800 bugs across 22 open-source projects, generating tests that reproduce each bug; it reads code and documentation to infer intended behavior.
- Lauren Tan (spelling unverified), described as "Potato" at xAI, is pushing to move software expectations into deterministic checks backed by formal verification.

### The business-intent bottleneck
- The checker can verify a proof is logically valid but "cannot decide whether you asked it to prove the thing that actually matters" — the Riemann verification relied on the math library's existing definition of the hypothesis, confirmed by a human reading the statement.
- Core example: departments inside a company routinely disagree on basic definitions like "what is an order" — customer, finance, and warehouse each hold different working definitions and run their processes without ever reconciling them.
- A rule like "never charge a customer twice" is trivially satisfied by a system that charges no one — real specification requires layering in approved-order definitions, deduplication across retries, fraud handling, and proof that money actually moved.
- Formalizing without correcting for faulty intent risks proving software "faithfully obeys the wrong thing" — accidental legacy behavior (e.g., an undocumented manual workaround someone's been doing for three years) can get codified as the formal rule.
- Generative AI adds a further layer of risk: you can prove a payment tool cannot issue an unauthorized refund, but can't prove the model correctly interpreted an ambiguous customer's intent without auditing the full agent trace.
- A team at Lexafina (spelling unverified) pointed Lean at the US tax code and found references to nonexistent provisions, duplicate numbering, unclosed parentheses, and errors in their own tax calculator.
- Evals are grouped with proofs as insufficient on their own: "no individual eval, no individual Lean proof can by itself solve the specification problem" of who decides correct business intent.

### What enterprises should actually do
- Recommended starting point: target expensive, high-stakes, precisely-statable, frequently-reused business rules first — not everything, since full-domain formalization is "ontologically hard."
- Concrete method: bring cross-departmental domain experts (finance, ops, support) together to walk through real failure cases (e.g., a payment timeout) and state what actually happens versus what should happen; the disagreements that surface point to undocumented or never-made business decisions.
- Explicit claim that no AI shortcut exists for this step: "there's not a vibe coded substitute... you can't talk to your Claude in a corner at a real company and get to this."
- Hedge offered for accountability: domain formalization might prove too hard for most enterprise teams given current technical talent, and could end up limited to only the most sophisticated, highest-reliability systems where the cost is justified.

## Quote

> "The real prize is not verified code... it's verified business intent."
> "You can't talk to your Claude in a corner at a real company and get to this."
> "You formalized everything's core, but the accidental behavior of the old system became the default rule and you never even realized it."

## Not captured

Framing material about "Black October/November/December" cyberattack context and the general pitch for why code security matters is left out as scene-setting rather than substantive argument.
