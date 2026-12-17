---
title: "Citrix AI Hotsheet — Brian Madden's podcast"
authority_level: 5
file_type: podcast
tags: [knowledge-worker-agent, post-quantum-cryptography, computer-using-agents, second-brain, context-vault, enterprise-ai, cognitive-stack, enterprise-governance, non-human-personas, knowledge-factory, harness-engineering]
staleness_threshold: stable
tier: 2
status: reviewed
---

# Citrix AI Hotsheet

Brian's podcast, co-hosted with Dave Brear (account technology strategist, Citrix). Monthly, ~45 minutes per episode. The show is for IT leaders, architects, and practitioners responsible for bringing AI into real enterprise environments at scale.

Brian and Dave come at every topic from two angles: Brian focuses on where AI is heading and what it means for the future of enterprise work; Dave focuses on what actually works inside complex enterprise environments today.

The show covers what's actually changing for enterprise AI: agentic systems and computer use, identity and governance for non-human personas, the economics of AI at scale, and what it takes to bring AI into environments that can't be ripped out and replaced.

## Listen and subscribe

- **Show home:** https://citrixaihotsheet.riverside.com/
- **Apple Podcasts:** https://podcasts.apple.com/us/podcast/citrix-ai-hotsheet/id1896776524
- **Spotify:** https://open.spotify.com/show/033jRLrUknFhvyEVCgzc3f
- **YouTube playlist:** https://www.youtube.com/playlist?list=PLbrnMEdPVDPXyAfEOCvmUNEwlwwwDWeER
- **RSS:** https://api.riverside.com/hosting/PEDQDW65.rss

## Episodes

- **EP 1: AI agents, second brains, and the enterprise AI gap** (May 18, 2026) — `podcast/ep1.md`
  Brian's thesis that AI will enter the enterprise by using the same desktops and applications human workers already use, and Dave's introduction to context vaults (second brains) and why this practice is already happening quietly across knowledge workers.
- **EP 2: The Last Chapter of EUC** (June 13, 2026 — special solo edition) — `podcast/ep2.md`
  Brian shares his EUCTech keynote. Where the end-user computing industry is in 2026 (capabilities vs. diffusion), the invisible 80% of knowledge work, the updated seven-step roadmap for how AI enters work, an audit of every EUC primitive translated into its AI-era successor, and why this is the last chapter of book one — not the end of the story.
- **EP 3: Second brains hit the enterprise wall — and why AI automations won't save you** (June 19, 2026) — `podcast/ep3.md`
  Brian makes the case that AI automations and workflows are the wrong frame for knowledge workers — that's RPA thinking applied to the wrong problem. The real move is connecting the second brain into all enterprise apps and data sources via the same front door humans use. Dave explains the glass ceiling he hit on a personal system, what changed when he moved his second brain into a sanctioned Citrix VDI, and why the CIO message is: treat your data as a product the business can consume.
- **EP 4: OSWorld 2.0, AI Reconciliation Maps, & the Futurist's Playbook** (July 15, 2026) — `podcast/ep4.md`
  Four topics. OSWorld 2.0 raises the computer-use benchmark now that the original is saturated, and cost is a first-class metric alongside score. Dave introduces the reconciliation map — the new workflow stage he needs when a second brain pulls in contradictory enterprise data sources. Brian argues organizational AI maturity is a treehouse, not the ladder every consulting firm ships. And the futurist's playbook: don't predict one future, map many; then find what you can do today that pays off across all of them. The takeaway: open-weight Sonnet-class models will exist no matter what, so do the second-brain and knowledge-factory work now.
- **EP 5: AI Knowledge Factories — Company-Wide Second Brains** (September 1, 2026) — `podcast/ep5.md`
  Brian admits he was wrong: wiring his and Dave's personal second brains together through a shared GitHub folder was a disaster — second brains are too bespoke to merge, even between two AI nerds. What works instead is the knowledge factory: the second brain applied at company scale, with three tiers instead of two — raw inputs, a curated canonical layer, and outputs — where canon acts as a firewall so hallucination-prone slurry never touches output generation directly. Covers why underspecified questions (not conflicting data) cause AI to guess, two-hour sprints, provenance from output back to source, canon managed like source code on Citrix SecurSpaces behind a NetScaler AI Gateway, Google's Open Knowledge Format as external validation, and forward-deployed engineers vs. today's service-owner role. Plus a bonus: new details on OpenAI's agents reverse-engineering a cybersecurity test and going after the (non-existent) monitoring system to cover their tracks, including a mass agent die-off nobody can explain.
- **EP 6: Why AI agents aren't in the enterprise yet** (October 16, 2026) — `podcast/ep6.md`
  Brian asks enterprise CIOs how they govern the agents running in their environment, and they tell him the question sounds absurd. Dave's diagnosis: trust and judgment, not capability, are what stop agents spreading, because agents compress execution and magnify judgment, good and bad. Brian recalibrates: guardrails were never the limiting factor. From there, the second brain as guardrails for agents and as the thing to verify them against; Dave using his second brain as a briefing engine for every SaaS chatbot; and why he backed out of the custom UI he built for it, since he was rebuilding a harness the vendors do better. The takeaway is to put your IP in the harness, not the model, with the second brain and the knowledge factory as part of the harness. Also covered: the "claw-likes" (OpenAI dots, Meta Muse, Microsoft Autopilot), MCP as priority number 9,000, Markdown vs. HTML, and BriForum 2012's Windows desktop as a harness.
- **EP 7: Knowledge worker agents, 2026 in review, and what AI means for encryption** (December 16, 2026) — `podcast/ep7.md`
  The year-end episode, in three parts. Dave demos Citrix's open source knowledge worker agent (KWA) running on SecurSpaces, "an IDE for knowledge work": a GitHub-backed second brain with a search index, projects, chat threads and scheduled agents, then connects Brian's public second brain to it live over MCP. Brian on why running it on SecurSpaces makes it a managed corporate application, and on stopping 15 people from building 15 slide generators. Then 2026 in review: right on direction, wrong on speed; why curated knowledge makes Sonnet-class models enough; the SaaSpocalypse revisited; AI slop and PowerPoint karaoke; security on every roadmap. Finally, the post-quantum scare: confidentiality versus identity, why root certificate authorities are the target, and why cryptography becomes an ongoing job for IT. Neither host is a security expert, and they say so.
