---
title: "EP 7 publishing prep (working draft)"
tier: 3
status: draft
model: claude-sonnet-5-5
---

# EP 7 publishing prep

Recorded December 16, 2026. Working draft; regenerable. Source: Riverside's raw transcript, cleaned by hand-checked script plus manual edits. See `podcast/bible.md` for the workflow.

## Order of operations (Riverside is the canonical page, as of EP7)

Riverside's YouTube integration works now, so publishing is one step:

1. In Riverside, new episode: title, the DESCRIPTION below, thumbnail (`outputs/podcast/ep7-thumbnail.png`, 1280 × 720), publish to YouTube from there. Description limit in the form: 4,500 characters.
2. Check the YouTube page: the description should carry the chapters (YouTube makes chapters from `0:00 Title` lines). If the integration drops them, paste them in YouTube Studio.
3. Send the AI the Riverside episode URL, YouTube URL, and Apple/Spotify links once they appear. It finishes `podcast/ep7.md` and every index surface.
4. Optional: cross-post to Substack for subscribers. `python3 scripts/render_substack_html.py outputs/podcast/ep7-draft.md` renders the paste-ready HTML. Not canonical.

## Riverside form: exact values

| Field | Value |
|---|---|
| Title | EP 7: Knowledge worker agents, 2026 in review, and what AI means for encryption |
| Description | the DESCRIPTION block below (about 3,700 characters once Riverside adds link markup; limit 4,500) |
| Season | leave blank |
| Episode number | 7 |
| Type | Full episode |
| Explicit | No |
| Website link | copy whatever EP6's Riverside page uses; if none, https://brianmadden.ai |
| Thumbnail | `outputs/podcast/ep7-thumbnail.png` (1280 x 720, 406 KB) |

Then publish to YouTube from the same screen. YouTube will carry the Riverside title as is, including "EP 7:". Fine, or trim it in YouTube Studio.

Check after publishing: (1) YouTube kept the line breaks and chapters (chapters need a `0:00` first line, at least three, each 10 seconds or longer); (2) Riverside's page shows the description with line breaks intact. Riverside stores HTML and may flatten pasted newlines. If it did, fix it in the editor and tell the AI.

## Title

Candidates:

1. **EP 7: Knowledge worker agents, 2026 in review, and what AI means for encryption** (recommended; matches the "EP N: ..." pattern)
2. EP 7: An IDE for knowledge work, the year in AI, and the encryption scare
3. EP 7: Right on direction, wrong on speed: 2026 in AI, plus what it means for encryption
4. EP 7: Is AI breaking encryption? Plus Citrix's knowledge worker agent and the year in review

YouTube title (platform titles drop the "EP N:" prefix in past episodes; shorter is better for search): *Knowledge worker agents, 2026 in review, and what AI means for encryption*

Brian's final call: published as "Knowledge worker agents, 2026 in review, and what AI means for encryption" (no "EP 7:" prefix on Riverside or YouTube).

## SHORT (201 chars)

Dave demos Citrix's open source knowledge worker agent, an IDE for knowledge work. Then Brian and Dave look back at 2026 in AI (right on direction, wrong on speed) and ask what AI means for encryption.

## Substack subtitle, if cross-posting (158 chars; limit 200)

Citrix's open source knowledge worker agent as an IDE for knowledge work, how 2026 played out, and what AI means for encryption and post-quantum cryptography.

## DESCRIPTION for Riverside, pushed to YouTube (2983 chars before link markup; limit 4,500)

Plain text on purpose. Riverside auto-links each URL (about 110 characters of markup apiece), so two links fit comfortably. Chapter times come from Whisper run on the final MP3, so they're exact, not estimates.

```
Brian and Dave close out 2026 with three topics: a live demo of Citrix's open source knowledge worker agent, a look back at the year in AI, and an uncomfortable question about what AI means for encryption.

Dave demos Citrix's open source knowledge worker agent (KWA), built on OpenCode and running on SecurSpaces: a GitHub-backed second brain with a search index, projects, chat threads and scheduled agents. Then he connects Brian's public second brain over MCP, live, and asks what Brian would think of it. Brian on why running it on SecurSpaces makes it a managed corporate application, and on stopping 15 people from building 15 slide generators.

Then 2026 in review: right on direction, wrong on speed; why curated knowledge means Sonnet-class models are enough; the SaaSpocalypse revisited; AI slop and PowerPoint karaoke.

Finally, AI and encryption: patch velocity and outages, the post-quantum scare, confidentiality vs. identity, and why cryptography is now an ongoing job for IT. Neither host is a security expert, and they say so.

Next episode, in January: a look ahead at 2027.

Chapters
0:00 Welcome and the plan for the show
0:16 Show and tell: Citrix's knowledge worker agent (KWA)
1:24 Dave: why he stopped building his own agent harness
4:16 SecurSpaces: a managed home for knowledge workers' AI
6:07 Demo: the vault, projects, and a search index
7:31 Open source all the way down: OpenCode and Excalidraw
11:02 "An IDE for knowledge work" and MCP connectors
12:31 Music boxes and modular synths: personas and points of control
13:55 Brian: 15 people, 15 slide generators
17:57 Brian's holiday project: leaving the DOS prompt
18:35 Dave's walkthrough: projects, chat threads, scheduled agents
21:13 Live demo: connecting Brian's public second brain over MCP
22:44 What would Brian think about KWA?
24:20 Why this beats a hosted chatbot: your infrastructure, your policies
26:20 Tracking what workers build, and legacy apps (pure speculation)
29:29 Topic 2: the arc of 2026
31:07 We both discovered second brains this year
33:08 Right on direction, wrong on speed
35:26 Curated knowledge means smaller models (and Haiku, the poem)
37:35 The SaaSpocalypse and systems of record
40:29 AI slop and PowerPoint karaoke
42:48 AI as a partner, and why everything now takes more effort to read
44:54 Launching this podcast, and AI getting disruptive
46:48 Security is on every roadmap: patch velocity and outages
49:08 Topic 3: post-quantum cryptography and the AI encryption scare
50:40 Dave: confidentiality vs. identity
52:10 How certificates and the chain of trust work
53:48 Why the root CAs are the target
55:03 Vendors pull their deadlines in; IT has to manage cryptography
58:35 Y2K, but with no deadline
58:58 Mathematics as the canary in the coal mine
1:00:23 Pluggable encryption
1:01:49 2026 in one sentence, and the 2027 forecast
1:02:38 Wrap-up: next episode in January

Citrix blog on the post-quantum timeline: https://www.citrix.com/blogs/2026-12/the-post-quantum-timeline-just-got-shorter-here-is-how-citrix-can-help-you-prepare-for-the-change
Brian's second brain: https://brianmadden.ai
Dave's second brain: https://davebrear.ai
```

## Thumbnail (1280 × 720)

Concept options. Keep text to 3 to 5 big words; the two faces if you have a clean frame from the recording.

**Rendered:** `outputs/podcast/ep7-thumbnail.png` (1280 × 720): Cobalt background, white Citrix logo, headline "An IDE for knowledge work." with a Mint accent, cut-out heads at the bottom with speech bubbles ("Right on direction, wrong on speed." and "Have you even read this?"). Regenerate with `scripts/podcast_thumbnail.py`. Other concepts:

1. **"AN IDE FOR KNOWLEDGE WORK"**, the one rendered.
2. **"RIGHT ON DIRECTION. WRONG ON SPEED."**, Brian and Dave side by side, year-in-review feel.
3. **"IS AI BREAKING ENCRYPTION?"**, the most clickable of the three, but it overpromises: the hosts say it's an unconfirmed conjecture. If you use it, keep "?" large.



## Links checklist

- [Citrix SecurSpaces](https://www.citrix.com/platform-flex/securspaces.html)
- [Knowledge Worker Agent (Citrix docs; open source, Apache 2.0, unsupported)](https://docs.citrix.com/us/en/securspaces/knowledge-worker-agent.html)
- [OpenCode](https://opencode.ai)
- [Excalidraw](https://excalidraw.com)
- [OpenAI Skydive, streaming video computer use (VentureBeat)](https://venturebeat.com/ai/openai-unveils-skydive-a-persistent-audio-visual-agent-that-controls-your-entire-computer-by-voice-in-near-realtime)
- [NetScaler hybrid post-quantum cryptography docs](https://docs.netscaler.com/en-us/citrix-adc/current-release/ssl/hybrid-pqc.html)
- [The post-quantum timeline just got shorter. Here is how Citrix can help you prepare for the change. (Citrix blog)](https://www.citrix.com/blogs/2026-12/the-post-quantum-timeline-just-got-shorter-here-is-how-citrix-can-help-you-prepare-for-the-change)
- [EP 6: Why AI agents aren't in the enterprise yet](https://www.brianmadden.ai/p/citrix-ai-hotsheet-ep-6-why-enterprises)
- [EP 4: OSWorld 2.0, AI Reconciliation Maps, & the Futurist's Playbook](podcast/ep4.md)
- Brian's second brain: https://brianmadden.ai (MCP: https://mcp.brianmadden.ai)
- Dave's second brain: https://davebrear.ai

Open items: Apple Podcasts, Spotify and Amazon Music episode links once live.

## LinkedIn post (draft; add the Riverside URL, or put it in the first comment)

Dave Brear and I recorded EP 7 of Citrix AI Hotsheet, our last of 2026.

Three things:

1. Dave demos Citrix's open source knowledge worker agent, an IDE for knowledge work, and connects my public second brain to it live.
2. We ask our own second brains how 2026 went. Mine said: right on direction, wrong on speed.
3. Whether AI changes the math on encryption. Neither of us is a security expert and we say so. We'd love an actual one on the show.

Also covered: AI slop, PowerPoint karaoke, and why "have you even read this?" is the question of the year.

Episode: [RIVERSIDE URL]

## What the AI needs back after publishing

1. Riverside episode URL.
2. YouTube URL.
3. Apple Podcasts, Spotify and Amazon Music episode links, once they show up (Apple and Spotify can lag by an hour or more).
4. Your final title, if you changed it.
5. Anything in the by-ear list below you want to fix.

With those, the AI writes `podcast/ep7.md`, updates every index (and the speaking page in the other repo), and renders the optional Substack paste.

## Transcript clean-up: things to check by ear

Checked against Whisper (local, run on the final MP3). It heard the same thing in most places, so these are probably garbled in the speech itself:

1. **~23:15, Dave reading KWA's answer:** "it maps against his name" (Whisper agrees). The word may be wrong.
2. **~23:17, Brian reading the same answer:** Riverside gave "Maxi economist act," Whisper "Maxi Connors Act." Dropped; probably a framework name. The line about "the low percentage of workers who can build a second brain themselves" is reconstructed from both.
3. **~11:21:** "Work IQ connected into Lis" (Whisper: "into list"); written as "into it."
4. **~36:43, Dave's haiku line:** "all tax patients" became "all texts."
5. **~45:5x:** Dave's "Elever was something to say" was dropped as unintelligible.
6. **~1:02:17:** "for time" (Riverside: "for time rise") after "walk in the park" was dropped.
7. **~48:40:** Brian's "etc drinks" is "et cetera" (Whisper); written as "We have people for that."
8. **~14:36:** "partner di[...]" became "partner documents."
9. **Fixed from Whisper:** "I know stack" is "cognitive stack" (~22:43).
10. **Names:** Excalibur → Excalidraw, "open code" → OpenCode, "net scalars" → NetScalers, Daz → DaaS, "Citrakes" → Citrix. Skydive was checked against press coverage (OpenAI launched it December 14, 2026 in the ChatGPT Mac app).
