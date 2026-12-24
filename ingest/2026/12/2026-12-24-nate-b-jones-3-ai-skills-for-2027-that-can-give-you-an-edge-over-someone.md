---
title: 3 AI Skills For 2027 That Can Give You An Edge Over Someone Using The Same
  Model
source: Nate B. Jones
source_id: nate-b-jones
source_url: https://www.youtube.com/watch?v=we5kyHc751I
author: AI News & Strategy Daily | Nate B Jones
date_published: '2026-12-23'
date_captured: '2026-12-24'
ingest_method: feed
model: claude-sonnet-5
content_basis: transcript
---

# 3 AI Skills For 2027 That Can Give You An Edge Over Someone Using The Same Model

## Fit with Brian's work

**Fit: direct.** Nate B. Jones lays out three "installable skills" whose underlying mechanics directly engage Brian's skills framework, the bitter lesson, and the knowledge-factory/second-brain judgment-capture thesis.

- The "Principal Engineer" skill is an explicit application of the bitter lesson (Jones cites Sutton by name): periodically ask the model to do without the scaffolding you've built around it, and see how much of your own workarounds it no longer needs. This is a different application of the lesson than Brian's published framing ("enable what workers already chose" rather than "test what you can drop"), but it's the same named concept turned toward personal workflow rather than enterprise tooling — worth noting as a variant reading.
- "Read for Context" (theory-of-mind gap between what the AI has absorbed and what the audience has seen) is a sharp, concrete instance of the invisible-80%/knowledge-factory problem: an agent reasoning from full context produces outputs that confuse or alarm humans who weren't present for that context. Jones's fix — standing instructions to specify the audience and what they last saw — is a practical micro-pattern Brian's knowledge-factory "coaching as output" and "read for context" scratchpad entries could cite directly.
- "Hill Climb on My Judgment" is close kin to the knowledge factory's core move: separate evidence from decision, capture "what I knew at the time and why I chose this," then have AI optimize a skill against a holdout set of your past calls. This directly parallels Brian's rubrics-as-holdout-sets / adversarial-review concept from the five-levels framework, and sharpens the "SME as investigative journalist capturing intent" idea in the knowledge factory argument.
- The "poisoned data" example (an agent inferring that persistence, not merit, drives sales-engineer allocation) is a near-exact match to Brian's second-brain data-integrity scratchpad note on selection bias — independent confirmation of the same failure mode (a system faithfully reflecting a skewed input set) from a different domain.
- Jones's closing framing — "if I froze my model today, how much better would it be at my job in a year because it worked with me" — is a compact, publishable formulation of exactly the durable-judgment-compounds-across-model-releases argument underlying Brian's "skills appreciate, software depreciates" and second-brain portability theses.

## Insights

### Principal Engineer: the ambition gap
- Jones cites Tobi Lutke (Shopify CEO) describing "insufficiently ambitious prompting": asking a model to speed up code, getting 6x, when a gifted engineer friend said 10x was possible — the capability existed but wasn't surfaced until explicitly demanded.
- Jones's theory: models are trained on human work encoding human effort-to-reward tradeoffs (e.g., not attempting a fix on a Friday afternoon because of the weekend cost), so models under-apply effort relative to what they're actually capable of, and give human-scale time estimates ("six to eight weeks") that don't reflect model time.
- The "Principal Engineer" skill operationalizes this: tell the agent to run the software, measure current performance, find where the time goes, build and test a faster alternative against the same baseline and quality bar, and report the measured improvement — not just accept a vague "faster" answer.
- Jones extends the technique beyond code: 10x faster product validation, 10x faster processing of 10,000 customer anecdotes, 10x clarity on which product feature to change — the skill is "demand a specific order-of-magnitude improvement and make the agent prove it against a measured baseline."

### Read for Context: theory of mind
- Worked example: an agent analyzing chatbot conversation logs recommends delaying a rollout because "engagement is up," when longer conversations actually reflected user confusion, not delight — the model lacked the audience's missing context and produced a conclusion that confused leadership.
- Fix proposed: always tell the agent who the audience is and what they last saw, require the agent to surface its assumptions about the audience, and have it ask rather than guess when unsure.
- Jones predicts this gap — between what a model has absorbed and what any individual human knows — will grow "absolutely enormous" in 2027 as models get access to more work, and says models aren't currently equipped to manage it.

### Hill Climb on My Judgment
- The method: gather dozens of past decisions, separate "what I knew at the time" (evidence) from "what I decided and why" (the answer to check against), then have the agent write a draft decision-rule, run it against the historical evidence, and revise where its calls diverge from the human's actual calls.
- Worked example: a sales-engineer allocation decision. The agent's first hypothesis (place in deal cycle) is wrong; the real signal is "is there a technical blocker," discovered by iterating against disagreements.
- Explicit two-sided cost framing: before hill-climbing, assign relative costs to the two ways of being wrong (wasting someone's time vs. missing a winnable deal), because the optimization needs those weights to know what to prioritize.
- Validation step: hold out a set of untouched past decisions, run the model with and without the skill, hide the labels, and check which recommendations would have been wanted — a human-domain analog to a coding test suite.
- Explicit warning about data poisoning: reviewing the calendar may reveal the model learned "which salesperson is most persistent" rather than genuine prioritization logic, requiring the human to recognize and exclude that corrupted signal.
- Jones frames this as a reusable "meta-skill" — not a skill for one job, but a method for building a skill out of anyone's domain judgment (cites creative directors judging design rounds, teachers spotting where a student's reasoning broke, engineers deciding which bugs block a release).
- Underlying mechanism named explicitly as hill climbing: change a system, check if it improves, keep the change if so, iterate — and the claim that coding agents can now build the harness for this kind of optimization loop for people with no engineering background.

### Framing for 2027
- Core distinction Jones draws: capability that transfers "across model releases" (the skills/judgment you've taught a model) versus capability that resets with each new model (one-off ad hoc prompting) — only the former is durable competitive advantage.
- Two closing questions proposed as a personal audit: (1) with each new model release, how much of your current workaround/scaffolding can you drop; (2) if frozen on today's model for a year, how much better would it get at your job purely from working with you — the second is presented as the real measure of accumulated "edge."

## Quote

> "Where was the six times before Toby asked? What happened? The capability was clearly there in the model." — Nate B. Jones
> "You have to decide what you want exponential. What do you want ten times more of?" — Nate B. Jones
> "The underlying model isn't going to change... all we're doing is improving the system we've built around it." — Nate B. Jones

## Not captured

Skipped the video's framing/promotional material (Substack skill downloads, MCP library plug, chapter-marker housekeeping) and minor illustrative asides (photo-thumbnail app, calendar example mechanics) that don't add beyond what's already extracted.
