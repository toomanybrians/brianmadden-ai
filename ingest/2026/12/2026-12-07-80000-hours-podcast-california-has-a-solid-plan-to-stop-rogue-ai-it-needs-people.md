---
title: California has a solid plan to stop rogue AI. It needs people to fight for
  it. | Rob Wiblin
source: The 80,000 Hours Podcast
source_id: 80000-hours-podcast
source_url: https://80000hours.org/podcast/episodes/california-state-ai-governance-plan/?utm_campaign=podcast__rob-wiblin&utm_source=80000+Hours+Podcast&utm_medium=podcast
author: The 80,000 Hours team
date_published: '2026-12-04'
date_captured: '2026-12-07'
ingest_method: feed
model: claude-sonnet-5
content_basis: transcript
---

# California has a solid plan to stop rogue AI. It needs people to fight for it. | Rob Wiblin

## Fit with Brian's work

**Fit: partial.** The episode is a policy deep-dive into California's AI safety plan; most of its legal/political mechanics don't touch Brian's frameworks, but its treatment of recursive self-improvement timelines, pacing-the-frontier mechanisms, and compute governance is direct raw material for his developing "second-order effects of a frontier slowdown" thread.

- Extends his **September 13 developing-thinking note** ("if the 'race into unmonitorability' fear forces a pause... what happens inside companies?"): this episode describes what an actual pacing regime could look like in practice (compute caps on AI-doing-AI-research, mandatory shutdown plans, independent evaluators), giving concrete shape to a question he's flagged as unresolved.
- Reinforces his **September 25 reading that "pacing the frontier" may be partly a competitive/pricing move rather than pure safety**: the guest notes Anthropic and OpenAI have both publicly called for pacing/shutdown controls while a guest cites "the history is pretty mixed" on whether labs actually back binding versions of what they've requested — consistent with his skepticism that pacing rhetoric and real commitments diverge.
- Connects to the **compute-availability/reserved-capacity thread**: the proposed "Verified Compute Allocation Disclosures" (VCAD) — public reporting of how compute is split, including the fraction going to AI-on-AI research — is a new transparency mechanism relevant to his tracking of who controls compute allocation and how that control gets contested.
- Touches his **unresolved question about agent oversight and legibility** (the September 4 note on chain-of-thought monitoring and the CrowdStrike identity argument): the plan's "kill switches the AI itself can't compromise" and red-teaming shutdown failure modes is a governance mechanism in the same space, though framed at the state-regulatory level rather than the enterprise one he usually writes about.
- The RSI acceleration forecast (progress running "2, 4, 8, even 16 times as fast" within months if unchecked) is a notable data point for his bubble-pop/compute-scarcity frontier, though it points the opposite direction from his "pop" thesis — worth flagging as a competing scenario he hasn't reconciled with his own framing.

## Insights

- The guest (presumably Rob Wiblin) claims evidence suggests full recursive self-improvement — AI doing nearly all work of building AI successors — could be possible as early as next summer absent intervention, after which capability progress could run 2–20x current speed.
- California's proposed plan (from the Government Operations Agency with outside AI experts) includes: emergency shutdown authority, binding minimum safety/security standards, state-licensed independent evaluators with full unredacted access, faster incident reporting (15 days down to 2), and authority to cap compute allocated to AI-on-AI research.
- The burden of proof under the plan would sit with companies to demonstrate compliance, not with evaluators to prove violations — a court could condition further model development on demonstrated compliance.
- Governor-elect Xavier Becerra reportedly named standards, verification, incident reporting, and shutdown authority as priorities but did not mention the recursive-self-improvement compute cap — which the guest considers the piece most at risk of being dropped.
- The guest proposes going further than the plan: public compute-allocation disclosure every two weeks (via "VCAD," Verified Compute Allocation Disclosures) rather than quarterly, arguing a quarter is long enough for significant RSI progress to occur undetected.
- A second guest-proposed extension: California should set a target that AI progress not accelerate beyond its current pace, using the RSI compute cap actively rather than holding it in reserve, echoing a position attributed to the Secure AI Project.
- A proposed pacing mechanism — "internal deployment blocking," restricting companies to using only models at least six months old and already public for their own internal AI R&D — is attributed to Anthropic's alignment lead as his now-preferred pacing method.
- The guest argues current security requirements (RAND Level 3, sufficient against criminal gangs/insiders) are inadequate; superintelligence or autonomous RSI shouldn't proceed until companies reach RAND Level 4, sufficient against state-level hackers.
- On the "what about China" objection: the guest argues that if Chinese actors can steal US model weights and research in real time (which he believes is already happening), racing ahead provides no durable US advantage since stolen IP erases the lead; slowing to harden security instead preserves a meaningful gap, aided by the US's roughly 9x compute advantage.
- Individual safety staff at Anthropic (Jan Leike, Evan Hubinger) and OpenAI (Jason Wolfe, unnamed chief scientist) are cited as supportive of various plan elements, but none of the three major labs (OpenAI, Anthropic, Google) has endorsed the plan as a whole as of recording.
- Google's government-relations team is described as working to oppose most AI regulation regardless of its mildness, separate from Google DeepMind's technical staff.
- A California law passed in the regular 2027 session wouldn't take effect until January 2028 by default; reaching effect sooner requires either a two-thirds "urgency measure" vote or a governor-called special session (simple majority, ~3-month delay after the session ends).
- Polling cited: ~75% of Californians already wanted safety testing mandates before the plan was proposed; ~90% of Americans reportedly support independent safety standards for AI companies; 1,400 frontier-company staff publicly called for pacing the frontier in July (per the guest).

## Pushback and disagreement

- The guest directly criticizes Google's government-relations function as "a particularly bad actor" working behind the scenes against regulation, contrasting it with individual supportive statements from Anthropic and OpenAI staff — while still noting neither company has backed the plan corporately.
- The guest concedes his own preferred provisions (faster/more frequent compute disclosure, active pacing targets, SL4 security requirement) go further than what California's plan currently proposes, acknowledging this is a personal wishlist rather than the state's actual position.

## Quote

> "If the Chinese government can steal the model weights and research secrets of American companies... racing further ahead doesn't actually keep America in front." — guest (Rob Wiblin)

## Not captured

Procedural and legal detail on California's legislative calendar, specific lawsuit dynamics (e.g., the Hugging Face-related OpenAI suit), and the call-to-action/jobs pitch for listeners to work in Sacramento — none of this bears on Brian's enterprise-AI frameworks.
