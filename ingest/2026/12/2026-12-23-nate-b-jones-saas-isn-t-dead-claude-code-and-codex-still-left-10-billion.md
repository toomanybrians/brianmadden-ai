---
title: 'SaaS Isn''t Dead: Claude Code And Codex Still Left $10 Billion A Year For
  Everybody Else'
source: Nate B. Jones
source_id: nate-b-jones
source_url: https://www.youtube.com/watch?v=70YpX7Tc2Hk
author: AI News & Strategy Daily | Nate B Jones
date_published: '2026-12-22'
date_captured: '2026-12-23'
ingest_method: feed
model: claude-sonnet-5
content_basis: transcript
---

# SaaS Isn't Dead: Claude Code And Codex Still Left $10 Billion A Year For Everybody Else

## Fit with Brian's work

**Fit: direct.** The episode directly engages Brian's post-application-era and SaaSpocalypse thesis with fresh market data, and several of its mechanisms (review-queue overload, merge-style coordination bottlenecks, demo-vs-production gaps) sharpen his cognitive-stack and "separating what's real from what isn't" threads.

- Extends **"The SaaSpocalypse Won't Touch the Enterprise Software Moat"**: the speaker's claim that non-AI SaaS revenue was still up 33% even as a majority of smaller business cohorts shrink complicates the flat "SaaS is dying" narrative Brian's post already argued against — new supporting data rather than a new argument.
- Sharpens the **bitter lesson / bottleneck-shifting argument** (from "What's Left for Humans?"): the claim that better coding models make merge/review coordination *worse*, not better, because someone still has to reconcile five AI-reviewed changes, is a concrete mechanism for "solving one bottleneck reveals the next" that Brian hasn't published with this specific example.
- Connects to the **cognitive stack / verification problem**: CodeRabbit's reported 10M→100M ARR growth is a number Brian's own notes already track (CodeRabbit, 470 PRs, 1.7x logic issues) — this episode adds the business-model angle, that review/verification tooling is where money is actually flowing as code generation commoditizes.
- Bears on the **post-application / cost-collapse thesis**: the claim that a two-person team can now profitably serve 200 customers at $200/month (previously "never affordable to build") is a plain-language version of the software-creation-costs-approaching-zero argument, with a concrete bootstrap-vs-VC framing (Lenny Prass/Amplify Partners) not yet in Brian's files.
- Touches **"separating what's real from what isn't"** (his current frontier question): the "dancing bearware" critique of demo-optimized AI products and the Taja scheduling-permission edge case are exactly the kind of reliability-gap evidence he says he wants to get ahead of before the bubble forces it on people.
- Adds a data point to **"what's left for humans"**-style customer-graduation risk: an agency customer paying $2,400/month churned after building its own system with AI — a small, named instance of the "your best customer starts building their own" pattern relevant to subscribable-brains and consulting-disruption threads.

## Insights

### Market data on the "SaaS is dead" question
- Menlo Ventures data (cited by the speaker): Claude Code and Codex hold roughly 70% of the AI coding tools market, but companies still spend about $10 billion/year on other AI coding tools, and that non-leader share nearly tripled in a year.
- Mack Grenfell's analysis of 48 business cohorts on Stripe billing found businesses with shrinking MRR grew from 1 cohort in September to 39 of 48 by mid-December — a real, worsening slowdown signal for some SaaS segments.
- Stripe's broader non-AI SaaS index was reportedly up 33% over the year ending November 8 — aggregate SaaS spend can rise even as many individual companies get squeezed.
- Cledara data: the typical US buyer spent 74% more on operations and supply-chain software in November than a year prior — still roughly a tenth of engineering-tool spend, but growing fast, evidence of enterprise spend reallocating toward new categories.

### Where AI creates new bottlenecks instead of removing them
- Dialpad's co-founder (per the speaker) won't let AI-written code ship without human-overseen review via CodeRabbit, which reportedly grew from $10M to $100M ARR in just over a year — review/verification tooling is where value is concentrating as generation gets commoditized.
- The speaker's core mechanism: when five teams each pass AI review individually, a human is still needed to merge, test interactions, and resolve conflicts — "a better model makes things worse" for the coordination layer even as it improves the generation layer.
- The same pattern is claimed to generalize outside software: a commercial-equipment bidder who can now bid on every project in town (AI speeds up proposal writing) risks winning multiple jobs that overcommit the same installation crew — a real-world "merge queue" problem created by AI-driven volume increases.
- The speaker argues this argues against building "speed up this pipeline stage" tools and toward building for correctness and capacity-allocation — reasoning back from "what's the right job, right price, right crew" rather than just generating faster.

### Cost collapse and bootstrap economics
- A hypothetical of 200 B2B customers at $200/month ($480K/year) that would have needed 20 developers to serve (killing the business case) is now claimed to be servable by two people — direct evidence for software-creation-cost collapse.
- Lenny Prass (Amplify Partners), cited secondhand, warns that needing another funding round means trusting someone else's willingness to write the next check — the speaker frames this as reason to prefer bootstrapping off a paying customer's revenue instead of chasing VC in categories AI has made cheap to build.
- The speaker frames "vertical" niches (seismic/gas installs, HVAC bids, etc.) as newly viable because AI makes building and customizing narrow software cheap, even without raising capital.

### Demos, guarantees, and verification
- The speaker invokes designer Alan Cooper's term "dancing bearware" to argue the industry is impressed that AI can do anything at all, and is optimizing for viral demos rather than working production software.
- Example: a video-scheduling tool (Taja) faced an edge case where an agency approves a post Tuesday, loses the client Wednesday, and the post is still scheduled to publish Friday — illustrating that demo-level features miss real operational guarantees.
- The speaker predicts buyers in 2027 will increasingly expect "zero vulnerabilities" and formal verification, not just functional demos, for software that incorporates AI — an escalation in what "working" means as AI-generated functionality spreads.
- Quality control is explicitly said to get "orders of magnitude harder" as more AI functionality is added, even as code generation itself improves — generation and production-readiness are presented as separate, diverging problems.

### Customer graduation and reinvestment signals
- An analysis of 37 small software businesses on TrustMRR (social-media/creator tools) found sharply diverging outcomes — one company's revenue more than doubled, another grew 22%, a third fell 28% — used to argue "customer obsession" alone doesn't explain outcomes.
- ChatDash's founder (cited by the speaker) reportedly lost a customer paying $2,400/month after that customer scaled to 170+ accounts and built its own in-house system — framed as the central risk founders should watch for: what will your best customer want to own themselves as they grow?
- The speaker's proposed response: build toward what a growing customer would pay 10x more to never have to build or maintain themselves, rather than just chasing volume.
- Closing claim: the version of SaaS that "coasts on rent for ten years" with no reinvestment is dead, even though SaaS as a category is not.

## Quote

> "So in that world, a better model makes things worse." — the speaker
> "We are so impressed right now that the bear can dance at all." — the speaker, citing Alan Cooper's phrase "dancing bearware"
> "I don't think SaaS is dead." — the speaker

## Not captured

Omitted the closing personal reflections on nostalgia for hands-on engineering craft (via Duarte Carmo's essay) and the direct-to-audience calls to subscribe/comment, as neither bears on Brian's enterprise-AI frameworks.
