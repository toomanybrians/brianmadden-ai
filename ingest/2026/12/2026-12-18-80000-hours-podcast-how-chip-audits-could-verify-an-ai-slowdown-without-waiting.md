---
title: How chip audits could verify an AI slowdown without waiting for governments
  to act | Luisa Rodriguez
source: The 80,000 Hours Podcast
source_id: 80000-hours-podcast
source_url: https://80000hours.org/podcast/episodes/verify-ai-slowdown-vcad/
author: The 80,000 Hours team
date_published: '2026-12-17'
date_captured: '2026-12-18'
ingest_method: feed
model: claude-sonnet-5
content_basis: transcript
---

# How chip audits could verify an AI slowdown without waiting for governments to act | Luisa Rodriguez

## Fit with Brian's work

**Fit: adjacent.** This is a compute-governance/AI-safety-verification proposal (chip auditing, VCAD) that touches Brian's compute-scarcity and token-economics territory and his bubble-pop watch, but its actual subject—inter-lab arms-race verification and trust/auditing mechanisms—isn't something he argues or develops; it's background context for his "pop is coming" and "compute availability" threads rather than a direct engagement.

- Connects loosely to **the pop is coming—so what survives it?** and the compute-availability/reserved-capacity thread: if VCAD-style auditing caps the share of compute going toward "making AI smarter," that's a concrete mechanism that could force the kind of slowdown Brian is already trying to plan around, independent of market forces.
- Touches **token economics / compute as scarce resource** tangentially—the claim that frontier labs' internal compute split is dominated by research experiments rather than final training runs (only ~1/10 of OpenAI's research compute went to final training runs in 2024, per the proposal's authors) is a new data point on how compute actually gets allocated inside a lab, which bears on his "control your own destiny" compute-scarcity argument even though it's not framed that way here.
- The **disclosure and trust-but-verify problem** (labs breaking or quietly walking back public safety commitments—OpenAI's Superalignment compute promise, Anthropic's 2023 pause pledge reversed in Feb 2026) is a data point for his "what a real slowdown would do to enterprise AI" open question, but the episode doesn't connect it to enterprise adoption at all—that link is left for Brian to make, not supplied here.

## Insights

- The proposal (from AI Futures Project and Guidelight) is called Verified Compute Allocation Disclosures (VCAD): AI companies would log every compute job, categorize it as making AI smarter / making AI safer / serving customers, and have an independent auditor verify the breakdown.
- Rationale for targeting compute rather than training runs: pausing only large training runs lets research breakthroughs accumulate and then burst out all at once when the pause ends, since research work (not final training) is claimed to be the majority of lab compute spend.
- Cited historical breaches of trust: OpenAI's 2023 promise of 20% of compute to its Superalignment team was reportedly never honored, and this wasn't publicly known for nearly a year; Anthropic's 2023 pledge to pause training if models outpaced its safety measures was walked back in February 2026, citing competitive pressure.
- Recent slowdown claims: OpenAI said in August it had "temporarily slowed the pace of scaling" while strengthening safeguards; Anthropic said in late November it was delaying its next training run by at least six weeks.
- Verification design borrows from Cold War and nuclear-nonproliferation precedent: on-site inspectors (1987 US-Soviet missile treaty), IAEA-style auditing of nuclear material, and proposed chip-level cryptographic identity (NVIDIA chips already have built-in cryptographic identity, per the speaker) to trace what a chip computed.
- Cheating risk is substantial: the proposal's authors reportedly estimate a basic audit could miss 7-8% of compute if a company is bending rules, or 55-65% if leadership is lying outright and tampering with logs; heavier/triggered audits (with independent logging, power-use monitoring, spot-rerun of sampled jobs) reduce that worst case to about 6%, roughly the compute OpenAI used to train every model it released in 2024.
- Advocates argue the auditing and reporting infrastructure should be built now, before any treaty or regulation depends on it, citing the US Vela nuclear-detection satellite program as a precedent for building verification capability ahead of need.
- The pilot described is self-selected and voluntary (asking AI companies and an outside auditor to test the process) rather than government-mandated, and is explicitly positioned as a first step before any international or government-level verification regime.

## Not captured

The framing device (Soviet bioweapons program/Biological Weapons Convention history) and the extended Cold War/nuclear-arms-control analogy are narrative scaffolding for the verification argument and don't carry independent relevance to Brian's enterprise-AI focus.
