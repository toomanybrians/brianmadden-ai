---
title: "EP 7: Knowledge worker agents, 2026 in review, and what AI means for encryption"
date: "2026-12-16"
show: "Citrix AI Hotsheet"
hosts: [Brian Madden, Dave Brear]
format: Podcast (Brian's own show)
authority_level: 5
file_type: podcast
substack_subtitle: "Citrix's open source knowledge worker agent as an IDE for knowledge work, how 2026 played out, and what AI means for encryption and post-quantum cryptography."
tags: [knowledge-worker-agent, securspaces, second-brain, agent-harness, opencode, mcp, knowledge-factory, enterprise-ai, year-in-review-2026, saaspocalypse, ai-slop, post-quantum-cryptography, encryption, enterprise-security, patch-velocity, computer-use]
staleness_threshold: stable
tier: 2
status: not-reviewed-by-human
model: claude-sonnet-5-5
---

# EP 7: Knowledge worker agents, 2026 in review, and what AI means for encryption

*Citrix AI Hotsheet · Brian Madden & Dave Brear · December 16, 2026*

## Listen

- **Episode page (canonical):** https://citrixaihotsheet.riverside.com/e/knowledge-worker-agents-2026-in-review-and-what-ai-means-for-encryption
- **YouTube:** https://youtu.be/DzjPNi69HLc
- **Show home:** https://citrixaihotsheet.riverside.com/
- **Apple Podcasts (show):** https://podcasts.apple.com/us/podcast/citrix-ai-hotsheet/id1896776524
- **Spotify:** https://open.spotify.com/episode/4RPoRO1OPHuIDrI3DIZqUH
- **Amazon Music:** https://music.amazon.com/podcasts/c527d556-b9a1-42e9-b4f8-88062d81af4f/episodes/1c6972e1-1de5-42b9-b86d-964edd7a0e5e/citrix-ai-hotsheet-knowledge-worker-agents-2026-in-review-and-what-ai-means-for-encryption

## Description

Brian and Dave close out 2026 with three topics: a live demo of Citrix's open source knowledge worker agent, a look back at the year in AI, and an uncomfortable question about what AI means for encryption.

Three topics this episode, recorded December 16, 2026.

**The knowledge worker agent: an IDE for knowledge work**

Last time, Dave explained why he stopped building his own agent harness. Here he shows what he switched to: the knowledge worker agent (KWA), an open source harness built on OpenCode that Citrix developed as an example of why SecurSpaces is a good place to run agents. Dave's second brain is a GitHub repo of notes with a search index in front of it, projects that combine chats and files, scheduled agents that tidy the vault and build profiles of the people in his meetings, and an Excalidraw-based whiteboard for visualizations. Then he connects Brian's public second brain over MCP, live and unrehearsed, and asks what Brian would think of KWA.

Brian's take: because it runs on SecurSpaces, access goes through IT-managed policy, NetScaler, DLP, a token dashboard and the models you choose, so it's managed like a corporate application, not a loose cloud chatbot. He also thinks out loud about a problem AI creates (fifteen people each building their own slide generator) and how a shared knowledge factory could answer "we already have that." Brian, still working in PowerShell windows, decides to fork Dave's setup over the holidays.

**2026 in review**

Both hosts discovered second brains this year, and the year feels longer than a year. Brian's second brain summed up his year as right on direction, wrong on speed: even his updated seven-stage roadmap was behind, since the agent swarms he'd put at 2028 and beyond are real this December. Dave on hitting usage limits, then moving the spend into the corporate walled garden. Why curated knowledge means you don't need the biggest model, with most of Citrix's usage on Sonnet-class models, and a detour into Haiku, the model versus the poem. The SaaSpocalypse revisited: wrappers are toast, systems of record are not. AI slop, PowerPoint karaoke, and why everything now takes more effort to read.

**AI and encryption**

With AI getting good at decompiling software and finding holes, customers tell Brian their roadmap is security, security, security, and hastily applied patches are one suspect behind the string of outages. Then post-quantum cryptography: the recent warnings to migrate sooner, the unconfirmed conjecture that AI is finding mathematical shortcuts, and Dave's distinction between confidentiality (harvest now, decrypt later) and identity (signatures, certificates, root CAs), where a weakness matters today. Brian on why this becomes an ongoing job for IT: know where cryptography lives, make it swappable, hold your vendors accountable. Cloudflare, Anthropic and OpenAI pulling their dates in. Y2K without a deadline. Neither host is a security expert, and they say so. They'll invite one on.

Next episode, in January: a look ahead at 2027, and what you do about all of this.

## Topics covered

- Dave's demo of the knowledge worker agent (KWA), Citrix's open source chat harness built on OpenCode, running on SecurSpaces
- Why Dave stopped building his own agent harness, and the middle ground of open source harnesses
- What SecurSpaces is and why it fits knowledge workers: IT-managed keys, DLP, models and APIs, with NetScaler in the path
- The vault: a GitHub-backed second brain with a search index, projects, chat threads and scheduled agents
- Live demo: adding Brian's public second brain (mcp.brianmadden.ai) as an MCP connector and asking what Brian would think of KWA
- "An IDE for knowledge work": KWA's popularity inside Citrix, and personas from music box to modular synth
- Fragmentation risk when every worker can build their own tools, and a shared knowledge factory as the answer
- Speculation (explicitly not an announcement) about reaching legacy Windows apps through a computer-using agent
- 2026 in review: both hosts discovered second brains this year; right on direction, wrong on speed
- Curated knowledge means Sonnet-class models are enough; Haiku the model vs. haiku the poem
- The SaaSpocalypse revisited: commodity wrappers vs. systems of record
- AI slop, PowerPoint karaoke, and growing skepticism of colleagues' writing
- AI as security disruptor: decompiling, patch velocity and frequent outages
- Post-quantum cryptography and the conjecture that AI is finding mathematical shortcuts
- Confidentiality vs. identity: why signatures, certificates and root CAs raise the urgency
- Cryptography as an ongoing IT management job: pluggable encryption and holding vendors accountable
- Dave's 2027 forecast: 2026 will look like a steady year

## Chapters

*(Timestamps come from Whisper run on the final trimmed MP3, aligned to the transcript; accurate to a few seconds.)*

- 0:00 — Welcome and the plan for the show
- 0:16 — Show and tell: Citrix's knowledge worker agent (KWA)
- 1:24 — Dave: why he stopped building his own agent harness
- 4:16 — SecurSpaces: a managed home for knowledge workers' AI
- 6:07 — Demo: the vault, projects, and a search index
- 7:31 — Open source all the way down: OpenCode and Excalidraw
- 11:02 — "An IDE for knowledge work" and MCP connectors
- 12:31 — Music boxes and modular synths: personas and points of control
- 13:55 — Brian: 15 people, 15 slide generators
- 17:57 — Brian's holiday project: leaving the DOS prompt
- 18:35 — Dave's walkthrough: projects, chat threads, scheduled agents
- 21:13 — Live demo: connecting Brian's public second brain over MCP
- 22:44 — What would Brian think about KWA?
- 24:20 — Why this beats a hosted chatbot: your infrastructure, your policies
- 26:20 — Tracking what workers build, and legacy apps (pure speculation)
- 29:29 — Topic 2: the arc of 2026
- 31:07 — We both discovered second brains this year
- 33:08 — Right on direction, wrong on speed
- 35:26 — Curated knowledge means smaller models (and Haiku, the poem)
- 37:35 — The SaaSpocalypse and systems of record
- 40:29 — AI slop and PowerPoint karaoke
- 42:48 — AI as a partner, and why everything now takes more effort to read
- 44:54 — Launching this podcast, and AI getting disruptive
- 46:48 — Security is on every roadmap: patch velocity and outages
- 49:08 — Topic 3: post-quantum cryptography and the AI encryption scare
- 50:40 — Dave: confidentiality vs. identity
- 52:10 — How certificates and the chain of trust work
- 53:48 — Why the root CAs are the target
- 55:03 — Vendors pull their deadlines in; IT has to manage cryptography
- 58:35 — Y2K, but with no deadline
- 58:58 — Mathematics as the canary in the coal mine
- 1:00:23 — Pluggable encryption
- 1:01:49 — 2026 in one sentence, and the 2027 forecast
- 1:02:38 — Wrap-up: next episode in January

## Links mentioned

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

---

## Transcript

**Brian Madden**
Hello, it's December 16th, 2026, and you're listening to the Citrix AI Hotsheet Podcast. I'm Brian Madden with Citrix, and joining me as always is my Citrix colleague Dave Brear.

**Dave Brear**
Hey Brian, how's it going?

**Brian Madden**
It's going great. I cannot believe it's... I'm not even gonna say it. Anyway, I cannot believe how much progress AI is making, how this year has flown by. As we were preparing for the show, I was struck by how much has happened this year in AI, and how much I think is gonna happen next year. We're gonna dig into all that. I think we can jump right into our opening topic, which is a little bit of show and tell. As we've talked about on past shows, at Citrix internally we are making very heavy use of AI, specifically the sort of company-wide AI second brains.

We call this the knowledge factory at Citrix for our shared company brain. And we now have a bunch of users using something that we call the knowledge worker agent. And you are one of those users, and you have a demo to share. I want to talk through how you're using this knowledge worker agent and how you're using the second brain and how it sort of integrates into your process because I feel like this is something that everyone should do.

**Dave Brear**
Yeah, absolutely. I think it's probably worth starting with a short sort of framing about where I was the last time we spoke, which is that I talked about the fact that I'd been trying to develop my own sort of platform for doing this. And I ran into the realities of designing your own agent harness, and how it was not a very good return on investment. You spend a long time developing basic features that already exist elsewhere.

**Brian Madden**
Sorry to interrupt you. On the agent harness: we talked about this last time, but the quick recap is you have the language model, the LLM, which just takes tokens in and out. That's almost like an API. If you're gonna actually use it, you need like the app. It's the web page where it tracks conversations, and you track your projects and your people and what you're working on, plus memory and skills and all that kind of stuff.

**Dave Brear**
Yeah. What tools it has access to, how it can respond to things. And what I was finding with my agent harness that I was writing was it was very fragile. If I'd thought of something that I needed it to do, I could spell out the steps to get it to do that. But as...

**Brian Madden**
And my harness, by the way, I'm still to this day, and it's December 16th, using Claude Code. I literally use PowerShell and DOS-style text. That's how I talk to mine. I think maybe after the show today I can take a step more into the modern world. But my harness is like PowerShell.

**Dave Brear**
Love it. So I kind of went back to the same thing you're talking about there, just using the command-line tools. And what I ended up doing was realizing that there was a middle ground between doing everything yourself and just using what you get given from the vendors, and that is that there are open source harnesses available. So I started looking at building something from scratch on an open source harness, where it could do all the harness work and I could just focus on what features I wanted to use in my second brain environment.

And as I was having a conversation with my agent about what this harness should look like, it said, Hey, have you considered using Knowledge Worker Agent? And I'm like, I don't know what knowledge worker agent is. And it turns out that this is what you're referring to. It's an in-house Citrix tool that's been developed. It's not a product as such. It's something we developed as an example of how our SecurSpaces product is a great place to run agents. This is the type of workload that runs well on it.

So it was developed as a "hey, this is how we're using SecurSpaces." But it's something that's actually a really solid starting point for anything you want to do. And within Citrix, like you say, we have maybe fifty or sixty people using this today, I think, probably.

**Brian Madden**
And SecurSpaces, that's the product that Citrix acquired a few years ago that was originally built for developers, but we now use it for knowledge workers. And it's a container-based infrastructure and it allows sort of centralized IT management of like your keys and DLP and your models and your APIs and like Git integration and all that kind of stuff. So it's a way to manage the developer environment for teams of developers, and you can have version control and roll forward and backward and fork and have templates and you know all that kind of stuff.

And it just so happened, that's perfect for managing knowledge workers as they're using AI like a second brain. So we're just using SecurSpaces. It's the same product, and we use it internally. That's how everyone within Citrix accesses their development environment and AI. And in this case, within your SecurSpaces environment you've loaded this open source knowledge worker agent harness, and that's how you use it.

**Dave Brear**
Absolutely it is, yeah. So I'm gonna talk you through a demonstration version of my environment and show you what it does. So before this call I asked the agent within this environment to draw a visualization of how it's set up. I've not reviewed this, so we're gonna see in real time what it does.

**Brian Madden**
And this is like a fake environment 'cause your real one has like all sorts of proprietary secrets in it and everything. So this is your demo version.

**Dave Brear**
My secret machinations about taking over the world. Yeah. So hopefully you can see here.

**Brian Madden**
I don't use this yet, so I'm learning this literally for the first time, watching you. I need to get on this later today, I guess.

**Dave Brear**
Okay. So this is a visualization of how the environment works. Let's start off with the fact that my second brain exists as a GitHub repository. It's my vault as such, where all my notes go, where everything goes. So this here on the left hand side is my vault. I have various agents and tools which attend meetings on my behalf, transcribe those meetings openly and transparently, and then put the meeting notes back into that vault there. I then have here in the middle the knowledge worker agent, the KWA agent that is connected to that vault and it can see everything that's in there.

It can organize the notes in there into projects, and projects are a combination of chats and the files that go alongside them. It has a search index in front of that vault as well, so that the agent is able to look through the vault, find related files, find related ideas, and not just load the whole thousand notes into the context window every time it needs to do anything.

**Brian Madden**
I do something like that in my public second brain too. I don't even remember what I did. I just asked AI to build it, and there's some kind of semantic search layer: it runs a process, scans through everything, builds a semantic search index, and then uses that when you're searching. That's kind of what you have here.

**Dave Brear**
Absolutely, yeah. I've done a bit of work on top of what's in the public package available today. It's very extensible, it's open source, and the repo is freely available to use as a starting point. I've also built in like a visualization system so it can create these sort of visualizations and whiteboards that you can use to explain subjects. But fundamentally it's also a fully editable whiteboarding system. It's based on Excalidraw, which is another open source thing. So you can mix and match between all the things that you want.

**Brian Madden**
And nowadays you're just telling your AI, hey, I want a little visual editor, figure it out and add it in, build it, download it, fork it, I don't care. Beep boop bop, here you go. And because this is running in SecurSpaces, you're policy compliant. How it accesses everything is via the APIs, and it's going through our NetScalers on the inside.

**Dave Brear**
That's it. And what's really...

**Brian Madden**
It's IT managed. We have like a dashboard internally of token usage. Ooh, I'm gonna look you up on this dashboard right now. I don't pay for it, fine by me. And SecurSpaces, I think SecurSpaces for Teams is even free. So you can literally...

**Dave Brear**
You will not like what you see for me, by the way. Well, maybe you won't care, but somebody very much cares.

**Brian Madden**
The knowledge worker agent is open source, and SecurSpaces for Teams is free for up to ten people or something like that. So anyone watching this can have all of this today.

**Dave Brear**
Yeah, absolutely. And what makes this work so well for me, it's based on a bunch of open source things. The actual agent harness that underpins it is called OpenCode, so it's just been developed on that. As OpenCode improves and develops, we just slot in the new version of the harness and away it goes. It's extensible.

**Brian Madden**
I've noticed that almost any feature one of the big labs announces in their desktop app, half an hour later the open source harnesses have it too.

**Dave Brear**
That's it, yeah. And that was really important to me: I didn't want to miss out on developments as they come down the wire. And also what's really important is that I can customize it in the way I want and get the value out of it. First of all, it's very extensible, because there's a built-in MCP connection engine. If you're up for it, let's connect this to your public second brain and see what insights we can glean down the...

**Brian Madden**
Obviously, I don't know why you're not already connected to my public second brain, but whatever.

**Dave Brear**
Not in this demo environment! In my real environment I talk to you every day, Brian. Every single day. "What does Brian think about this?" So that's kind of it in a nutshell. You mentioned how development is just talking to an AI agent. What I particularly like about this is that the development is a project within my KWA vault because it's a fully featured coding harness. I have a project in my real vault which is, okay, I need this feature. I need to do this. Can you present this a little bit differently?

So I'm working within the environment that I'm then optimizing for my usage requirements. It's it's it really is giving me everything I want at this stage.

**Brian Madden**
And it is cool. Okay, this is a very power-user kind of thing right now, but truly, within this knowledge worker agent framework, you can add MCP connectors. So, you know, like we use Microsoft Office at Citrix internally. So we have Work IQ connected into it, which gives us access to our Microsoft Graph and Teams and emails and all that kind of stuff. We have various other business-type tools, CRM and project tracking and stuff, which have MCP interfaces. We have the knowledge factory itself, which is our actual corporate second brain that maintains the corpus of like our Citrix products and our go-to markets and competition and you know story arcs and narratives.

And that's all available via an MCP server. So that plugs in here. And BrianMadden.ai, my public second brain, can plug in here too. I was in Miami at our headquarters last week talking to some people who are using this and they love it because everyone can build their own very customized environment, with the tools they need and the workflows they're building. I can plug in this, I can plug in that, I can ask it to build this. So it's kind of vibe coding, but you're vibe coding within the rules.

It's like an IDE for knowledge work. It really is. People are doing a lot with this, and it's crazily popular inside Citrix.

**Dave Brear**
It really is. I think Citrix needs to, and does, accommodate different personas of users of AI. I'm gonna use a music analogy. On one hand, there's the little music box that you just crank and music comes out, maybe a jack-in-the-box pops out afterwards. We need to accommodate those personas. On the other hand, I'm on a big modular synthesizer kick at the moment: people in overalls in front of huge panels with leads going everywhere. I feel this is probably a little more towards that. I think what makes you able to accommodate both of those use cases and everything in between is focusing on the points of control and governance that you need to show.

So this is running in a secure container, this is talking to systems through an approved communication method, using approved protocols that the company can restrict. I'm free to do what I want in my sandbox, but I can't reach out to anything that they don't know about and hasn't been approved. It's kind of the best of both worlds.

**Brian Madden**
It's interesting. We've talked very openly on this podcast about kind of the way we're using AI inside Citrix because we're all figuring this out together. I don't mean you, Dave, and me. I mean we humans in knowledge work in 2026. Everyone kinda learned about the second brain together, and we're figuring all this out together, including how we use our knowledge factory. In addition to having all the product knowledge, it has our like our style guides and our design guides and templates for different, you know, types of documentation and product documentation and presentation formats and partner documents, all these different sorts of things.

What's interesting to me is that even our knowledge factory has different kinds of users, different personas, right? There's someone like me. I don't work in marketing, so I don't produce marketing docs or whatever, but in all the work I do I still need a good repo of canonical knowledge on like here's Citrix's products, here's strategy, here's all these things. So I can consume the knowledge factory truly as an MCP source into my brain. Someone in marketing might be using it to build a product slick, so they need to know more about it.

And different people manage canon and edit content in the knowledge factory. I don't edit any content in it. I'm only a consumer of it. But where I'm going with this, our knowledge factory like has slide templates and generates things. And so individual workers, like you could build your own. I think one of the problems with AI is that it makes it so easy for individual workers to build their own solutions that you end up with fragmentation: 15 different people built some kind of slide generation engine. So now I'm thinking we need a way, and maybe this is more of an overarching thing.

When you use SecurSpaces, and by extension the knowledge worker agent, there are system prompts, well, that's not exactly the right word, but there are other prompts that go through and sanitize what you're doing. We almost need something where, when you say "I want to build this thing so it can generate slides," it says, we already have that, here it is, you can wire it in this way. And now, as our slide designer updates our visual language, you just get it in your system without having to reinvent everything.

I'm sort of thinking out loud as I look at this, but the idea is to wire these things together so you give people creativity and freedom where they need it, but if it's something like what style of arrows to use, you shouldn't have to think about that. It should just be the Citrix style.

**Dave Brear**
That's it, and that's kind of what this is doing. The picture I'm showing on screen here was automatically generated five minutes before the call. It may not be perfect. It looks like a Citrix branded slide. It isn't, it's just something that's been thrown together. Using all those branding templates. But that's it in a nutshell. Any systems we use, we connect in through these connection layers, so all the systems are available for consumption. That information can be thought with and used, and it really is a fantastic way to give everybody the freedom to do what they want and think in the way they want to think, but with really standardised knowledge assets available and presented to them in the environment.

**Brian Madden**
This is great. So between now and the next show I'm taking some time off at the end of the year. Well, in theory I'm taking time off not to work, but this would be a fun little project: spend a day building this environment up and moving my second brain off of DOS prompts. I just have tabs and tabs of different colored command prompt windows, running on VDI. So moving it off of there into this environment, I feel like that's gonna be my end-of-year project. This is very cool.

**Dave Brear**
Sounds good. Let me give you a quick two-minute walkthrough of this vault. I think we've already covered a lot of what it can do. At the end of the day it looks very similar to what you might find from Claude, but it's backed up to my corporate GitHub repository with all the information together. It's like a traditional notes app, I suppose. You can see all the notes that are in this vault, like I say. This is a test vault. We have a note editor that's like a full markdown editor that can do bullet points, it can do tables, it can do images.

We have the notion of projects. So let's have a look at this project here. And in this project there is a chat window here, which you can use to talk about the project at hand. It has different chat threads that you can create. We could create a new thread. And talk about a new topic that we want to cover. It has access to files in this vault as well. If I open up this new note, we have the files that are attached to it. And it has the ability to generate outputs based on the notes we've taken.

I just asked for an output on how KWA works. I also asked for one on how a combustion engine works. So it's putting together information from what exists in the vault. What else can it do? This was probably the starting point for me using KWA: I wanted an automation platform for different agents. There is a scheduled tasks agent capability, so we can go in and create an automation and run a prompt against a skill or against whatever. In this environment I've just got one, an agent prompt that looks through my vault on a daily basis, keeps the projects nice and tidy, indexes them, and finds links between different topics.

It's also organizing things into where there's meeting notes. It's also looking at the meeting notes, figuring out which people are in those meetings, and creating a profile for each of them. This is customized to what I wanted it to do, and it just goes ahead and does that. So in short, it is an environment that can work with your files. It has the ability to connect in to external systems, which we'll finish on, and it has the ability to automate agent actions as well. So let's finish off with a quick look at the connector piece.

There's a bunch that come with OpenCode and KWA which you can just set up, or you can add one manually, so let's go ahead and try this. We've not tried this on the demo environment, so it's a real live demo. Brian Madden... CE, right?

**Brian Madden**
It's mcp.brianmadden.ai.

**Dave Brear**
Great. Now we have a connector that is active in this environment, so on any chat... I have a chat for this show here. What are we gonna ask you?

**Brian Madden**
What would Brian Madden think about the knowledge worker agent? I don't even know.

**Dave Brear**
I didn't specify for it to use your connector, so let's see what it comes up with. I might need to go in and specify.

**Brian Madden**
No, it's got it. Cognitive stack. That's my thing. Get framework: those are tool calls that my MCP server has. Invisible 80 percent, solid.

**Dave Brear**
Okay, so what we've got here: he'd recognize it as exactly the thing he's been arguing for. It maps against his name very much.

**Brian Madden**
Super. Post-application era. Invisible 80 percent. Harness, not models. Where he'd push back: he'd ask whether KWA has a governance story as sharp as the glass ceiling. On your own notes, does the company context flowing through it stay inside infrastructure the enterprise controls? Yes, it does, because it's running on SecurSpaces. So not the knowledge worker agent itself, but being on SecurSpaces. He'd want to know whether it gets past the low percentage of workers who can build a second brain themselves. Yes, again, because with SecurSpaces and the knowledge worker agent, we deliver this.

We have a lot of people in marketing who are not developers using it, and we deliver it to them and say, here's how you use it, here's how you connect things.

**Dave Brear**
Okay. I now have a note in my vault about what you think about this, coming from the external source. I'm asking it to visualize this as well. Let's see what it comes back with.

**Brian Madden**
And what's cool about this: in theory, yeah, you've got Copilot. I don't mean the Copilot sidebar in your applications, but going to Copilot on the web, or Gemini for Google customers, whatever. There are some similarities, but this is in your own infrastructure. SecurSpaces you can run on prem. It's a container, it's a product that you can have. You can then run whatever harness on it. In this case, it's the open source knowledge worker agent. It's going through your own netscalers, going through your own content policies, your own DLP.

You can pick your own models, you can route it to models that you host or models you rent or open weight models or whatever that's gonna be. You've got templating concepts: you have product marketers using this, and you can have a template, so a new marketer gets those features. You're deploying it and managing it like a corporate application, as opposed to some cloud app. And you can really customize the environment. In this case individual users can, but when you're deploying it to users, you control what they see, what the buttons are, what connectors are automatically connected, how to use it.

I feel like we cracked it. KWA retraces almost on schedule the exact arc of Brian's own public thinking in 2026. This is great. Where would he push back? The governance story, scale beyond a few, and open questions: is this the right architecture? I think that's because what we're seeing in here right now isn't including SecurSpaces and the knowledge worker agent in the way this question's been framed.

**Dave Brear**
The window I'm showing isn't quite...

**Brian Madden**
And as for some of the other things: by getting all the workers to use the same thing, we can track what they're building, what tokens, what models, all that sort of thing. I can imagine a task that, in an appropriately anonymized way, finds out that five different workers built their own slide editor, for example. We should make that a shared thing, or make sure they know it exists when they try to add it. Something like that. But this is sweet. I like this. And for customers, we plug it into our applications.

This connects in via MCP or APIs to the back-end applications that we use at Citrix. If customers have like legacy applications that are running on Windows that are only available via Citrix Daz, then a computer-using agent can connect in the back end and actually remotely access those desktops and get data in and out of those applications too. So in my mind, this becomes the interface to knowledge work. I could even envision putting the HDX receiver, they don't call it that anymore, the Citrix Workspace app, thank you, inside here too, if you needed to get to legacy applications or that sort of thing.

**Dave Brear**
And to be clear, that's pure speculation on our part. We're not saying Workspace app is going to be part of this, now, are we?

**Brian Madden**
But why not? This is a thing you can build. There is an HTML5 HDX client, and this is a web app. If you just asked it right now, "please embed this so that I can connect to my back-end desktops," we may have to talk to IT security about

**Dave Brear**
I agree with you entirely, but I'm just being clear that we're not announcing something.

**Brian Madden**
How all that works, and if it's something they have to turn on somewhere. But I like this, dude. This is really, really cool. Legitimately, for the first time... I've gotten demos from other people, and everyone's like, you gotta get on KWA, and I'm like, I know, I know, but you're always too busy. I can probably just fork yours.

**Dave Brear**
You're welcome to.

**Brian Madden**
Nicely done. I want to move on to our next topic. I noticed that when you were asking what Brian Madden would think about the knowledge worker agent, it said that it maps to my 2026 story arc, and I want to talk about the arc of the year as our next podcast topic. Let me back up. I feel like almost this whole podcast series has been about like second brains at work. We're really talking about AI and how AI impacts knowledge workers. And I think there are two big ways that AI impacts knowledge workers.

Number one is that AI agents can use applications and go out and do things and actually manipulate apps and that kind of stuff. That's maybe coming. OpenAI just announced Skydive two days ago, where instead of taking screenshots it's streaming video into the model, and it can really use a computer well. We've talked in the past about how there are various benchmarks, OSWorld, and now there's OSWorld 2.0, which track how good AI is at using computers. And it's getting better and better. The first OSWorld has been saturated.

So there's AI using computers and applications, AI agents doing stuff. That's one aspect. And the second aspect is how AI can empower knowledge workers by having shared corporate brains and all these kinds of things. And what's funny is that in January of this year, 2026, I was not using a second brain. I had never heard of a second brain. That happened in 2026. In my mind, second brains have been my thing. Gosh, you told me about second brains, and it's been your thing even longer. I can't believe that only happened this year.

**Dave Brear**
That only happened this year. And for me as well, I wasn't that far in front of you in this regard. So up until this time last year, going into the Christmas break, also with the intention of doing no work, but then it not working out that way. I had two very distinct workflows that I was working on. I had my notes that I take for stuff, and I had really quite productive conversations with AI and I'm using it for thinking, but those two things were completely unrelated.

And then somehow towards the end of 2025, coding agents just suddenly crossed this threshold where they were suddenly really useful at a whole bunch of things, not just coding, but the knowledge worker stuff. And it was over the Christmas period last year that I started to bring these two things together and play with them, and I had my mind blown. But it feels like a lot longer ago than just a year. A lot's happened over the year, so let's go through some of those things. But

**Brian Madden**
Especially because, and I like this, in my original article where I wrote about the second brain on LinkedIn, I said one of the advantages of having everything in a second brain, because it's using GitHub behind the scenes, so it's very easy for you to do like quarterly wrap-ups or yearly wrap-ups or whatever, because it can just look at the Git history and see how your frontier thinking has changed. So Dave and I, before the show, said let's ask our second brains about the history of this year.

So here we are, using the second brain to tell us how the second brain has been evolving.

**Dave Brear**
Yeah. I don't know whether we'll be showing this on screen, but what I have in front of me right now is unedited: this is what my vault said would be a good timeline for the year to talk about. And funnily enough, the first thing on there is what we started with, which is that a year ago neither of us were having this conversation or working in this way.

**Brian Madden**
It's crazy. A year ago AI was a better autocomplete for code, and now you can one-shot prompt these crazy applications and they just work smashingly well.

My second brain gave me some highlights, and basically the first bullet, my year overall, is: right on direction, wrong on speed. My timelines were off by a crazy amount. In fact, look at my seven-phase roadmap for human-computer interaction, which I wrote last year and then updated again this year. Even my update this year was wrong because if you read that report from Anthropic last week about how they're using agents, like all the workers and having agent swarms and all the agents are talking to each other, that was my 2028-and-beyond.

And it's real in 2026.

**Dave Brear**
Absolutely. And coming to the first month of the year, my personal experience was all of a sudden realizing that these systems had limits. Funnily enough, if you give the tool access to everything that you have, you start hitting those limits pretty soon. So the first part of my 2026 was figuring out ways to optimize the communication paths. So I didn't burn through those limits quite as fast. I did end up spending a lot of personal money and in the end increasing my limits because I didn't find a great way around it.

Thankfully, as the year went on, I've been able to bring that spend back down again through a mixture of further optimization and getting work to pay for some of this stuff by bringing it into the walled garden, which we can talk about a little bit later.

**Brian Madden**
But it is interesting. I know we talked about this before. When you use a structured knowledge repository, whether it's your personal one for your own second brain that's backing the system, or whether it's like the Citrix Knowledge Factory, which is our sort of you know corporate wide second brain, a lot of effort is spent managing all the content that's in there and making sure that there's no duplicates and making sure you've got everything and there's janitorial processes that run overnight and like check all the content and look for holes and look for conflicts and they raise those conflicts to the people who are in charge of owning that area so they can change it and things like that.

But what that means is because you're kind of pre-filtering and pre-curating all the knowledge that's in that system, you do not need a really powerful or smart AI in order to use it. So we're doing like the vast, vast majority, like north of ninety percent, is with sonnet level models. And I just read a thing today about companies even defaulting to Haiku, which I'd actually be interested to try.

**Dave Brear**
I think we should all default to haiku, as in we should all communicate in haiku. That would be great. All emails, all texts, they need to be a haiku. Otherwise you end up paying more.

**Brian Madden**
You mean the Haiku model or actual haiku? Because I would love seventeen syllables maximum for all communications. I'm so down with that.

**Dave Brear**
No, I'm talking actual haiku. It's 2027's productivity thing of the year, I'm telling you. It's gonna be...

**Brian Madden**
That's really funny, though. We should all use haiku. Not the model name, actual haiku. Looking at the year, I almost forgot about the SaaSpocalypse. That was a thing. I wrote about that. I think we talked about this on the show, how there'll be multiple

There are multiple tiers of software vendors. So some software vendors that make fancy tools or modern wrappers around commodity stuff. Those vendors are all basically toast. Remember Miro and these other ones? Like you just showed, there's enough open source stuff that you can just vibe code what you need. But still no one's vibe coding systems of record. And the rumor now is that AI is very good, we've learned, at decompiling software, which I think is driving some of the security issues people have to deal with. The rumor on X right now is that all the AI labs are internally decompiling every piece of software humanity has created over the past 50 years or so, just as a source of more content for their next training runs.

But just because you can decompile Epic or Cerner or Amadeus or these other big systems of record, and sort of write your own, doesn't mean that the company, the organization, and the regulations are going to be able to move to some random new vibe-coded system. So I still stand behind what I wrote back in the spring: even though AI is rip-roaring through decompiling software, I still don't think these old Windows systems, used in governments and factories and so on, are necessarily going away.

**Dave Brear**
Absolutely. And back in February, that mini panic of the SaaSpocalypse was more of a recognition that these platforms were maturing and suddenly producing things of tangible value, not just bodies of text. That was the point where people realized, wow, these are the capabilities we're dealing with. But you're right: take even those great capabilities in amongst the layers of archaeology and systems and compliance and everything that runs an enterprise, and no sane CIO is gonna rip out these long established systems for something that was created over a weekend with a handful of tokens.

**Brian Madden**
Looking through the list of changes, I don't even know how you summarize a year. I guess it doesn't matter exactly what happened in the past year. Look ahead, you know?

**Dave Brear**
I'm not suggesting we go through all of this. I'm reading this for the first time, and I don't necessarily agree with everything I'm seeing. But that's probably a really good segue into the one thing we have seen. As these systems have become more ubiquitous across society, we're seeing a fire hose of rubbish, of slop, in everything: on LinkedIn, in social media, and if we're honest, within the business. The number of documents I receive from people where I think, have you even read this?

**Brian Madden**
I know. There's a party game called PowerPoint karaoke. Have we talked about this? It's a game you can play at corporate parties: it's karaoke, but you go up on stage and give a presentation you've never seen before. If you want to have a little PowerPoint karaoke party, everyone builds a presentation ahead of time. You can grab slides from SlideShare, whatever. Then the person giving the talk is on stage seeing it all for the first time as they go live, and they don't control the slides either. But I have been in multiple meetings where it was very clear the person presenting the slides had never seen them before, because AI created them.

I'm like, dude, just give me the talking points from your AI and go sit down.

**Dave Brear**
And I've made this point multiple times throughout the year: yes, in the wrong hands you can generate lots of rubbish, lots of noise. But in the right hands, I certainly think I've done better work this year, because of the way I've been able to bring everything together, work with it responsibly, and produce stuff that's better than I could have produced alone. It's my ideas, but with additional things brought to the table that I'd even forgotten I'd thought about twelve months ago. I think it elevates when used properly.

And I think that's a distinction that not everybody always makes when talking about AI.

**Brian Madden**
I agree. I believe that's possible both because of the capabilities of the models themselves, and because we're using the second brain. The second brain is so curated: here's what I believe, here's what I believe is BS, here's what's important to me, here's how I think, here's my body of work so it can see what I talk about. So it's really able to ground things in my worldview. And it still makes mistakes. I'm still going back and forth, and I don't mean that in a bad way, or that I even want it to change.

If I have AI write an outline for a document or a presentation, I'm going back and forth, doing everything by voice: okay, here's a rough transition, I don't like that. It's a lot of back and forth, and it really is like a partner helping shape what I'm doing. But the obvious AI slop just sucks. It sucks to read, especially when you have people you've known for a long time, and then you're reading emails from them and you're like, You did not write that. This is clearly AI, and I'm gonna know it because I'm reading, you know, what do they call it?

Delvish or whatever. But AI is also really good at making everything it writes sound plausible. It sounds good at first pass, and when you just glance, it looks good. But when you think more deeply, a lot of times you see concepts break down, or it connected dots that aren't really there. So everything I read now takes more effort, because I'm wondering: does the person really believe this and did they think it through, or did their AI just write this and I need to have my guard up?

It's made me more skeptical of everything, including stuff from coworkers, is my point.

**Dave Brear**
I agree. The next thing on the list, and this was the highlight of the year for everybody, I'm sure: we launched our podcast in May this year. I thought that was quite good to leave in.

**Brian Madden**
Our podcast, which comes out sporadically. I think we want to do the next episode in January, a look ahead at what we think is gonna be important for the year. To that end, we've been talking for forty-five minutes. There's one more topic I want to circle back to, but let's wrap this one up. Any other highlights of what you're seeing for the year?

**Dave Brear**
One thing that segues into the next topic anyway is that towards the end of the year AI has become so effective that it starts to become disruptive. We could look at this in a couple of different ways. Suddenly everybody can decompile everything. Suddenly everybody has an expert hacker to penetration-test and look for weaknesses in deployed code. Suddenly very clever people in fields like mathematics can bring such powerful reasoning to centuries-old problems that they can move the entire field forward at a rate that's going to take decades to catch up with.

The end result of all of that is that this year has left us in a position where dealing with that disruption is front and centre of every CISO in every enterprise today. That's kind of how I would summarise the end of this list, I think.

**Brian Madden**
I don't recall if we talked about this last time. I talk to a fair number of customers in my role at Citrix, and a lot of what I've written about at Citrix was AI agents needing to access existing applications: how do agents access your legacy applications that don't necessarily have APIs or MCP interfaces, and that run on the Citrix platform? I talk to customers about this: is it on your roadmap? You're thinking about this? And they're like, what no? Here's what's on my roadmap. Security. Here's the two things on my roadmap: security and security.

Here are the top three things on my roadmap: security, security, and security. Patch velocity. To your point, maybe because AI can decompile anything, bad actors are decompiling everything. They're finding more holes. I think we're seeing very hastily applied patches, which is causing all these outages like that are just almost nonstop. There's like five or ten kind of major things down. Maybe it's your bank, maybe it's your investment, maybe it's your email platform, it's the airplanes, whatever. Things are just down a lot now, and it's probably gonna be that way for a little while.

Along those lines, everyone's talking about encryption and AI breaking encryption and all that kind of stuff. And I know this has been talked about on a lot of podcasts, but I still had a lot of questions, so I spent some time with one of my AIs, asking it about everything going on, and I've been talking with some friends. I think it's worth covering, but I should say I'm not a security expert at all. We have people for that, and we can invite them on for future conversations.

**Dave Brear**
We shouldn't do that, by the way. They can tell us everything we got wrong in the next ten minutes.

**Brian Madden**
But I do feel like there are two things. Everyone knows there's post-quantum cryptography: most current cryptography, or cryptography from before a few years ago, is what a quantum computer could in theory break. So they're changing out algorithms so that once quantum computers exist in a meaningful way, that hopefully they can't break all the encryption. And there was some talk that there could in theory be weaknesses even in post-quantum encryption, and maybe quantum computers could break that. That's more of a theoretical thing, and I think not the big story.

The other big story is what hit the news maybe last week or two weeks ago, which was like a lot of very important security people and AI companies kind of said, hey, you know that migration to post-quantum cryptography? You should like do that really, really soon. A lot of the standards are looking at the mid-2030s as a deadline for this. Other companies had their own timelines, but basically the idea now, and we don't know if this is true, we don't know exactly what they found, is that AI is famous for doing a lot of math work, and encryption is basically just math.

The conjecture is that maybe AI is finding some new mathematical theories or shortcuts that might make our current encryption not as strong as we thought it was.

**Dave Brear**
And if you think about it, what encryption does for the modern world is two things, isn't it? It's the establishment of identity as in, do I trust this third party that I'm talking to? And then it's the confidentiality of the communications, the encryption between them once that identity has been established. And I think the typical post-quantum cryptography risk analysis has been on that confidentiality layer, because the notion is that it might take a really, really long time to crack that encryption, but ultimately a computer will come along that can do it.

So people, organizations, nation states, whatever can hoover away encrypted traffic and then replay that at a later date once this technology exists to see what's inside those messages. And that's been the focus of a lot of PQC discourse to date. However, I get the impression that where AI impacts things is over on the identity part, the signature part. Whilst the same technologies are involved in verifying identity, it doesn't matter if years down the line somebody can pretend to be somebody they're not. It matters if it can't be trusted today.

Am I right in saying that? Is that what's driving this?

**Brian Madden**
So the first step to any secure interaction is that we have to establish that we are who we say we are. That's done with certificates and certificate authorities, and it's what puts the lock on your URL, I don't know if that's still a thing. You are citrix.com, I'm me, and that's used to know you're on the right website, but it's also used for signing software, for pushing out patches, all sorts of identity verification. Once you've identified that you're talking to the right party, the next step is to generate some shared keys so we can establish an encrypted session.

And then we use those keys to actually encrypt all the traffic. But if I think I'm connecting to citrix.com, and that certificate has been signed in a way that can be copied, then you might think you're talking to Citrix but you're really not. You go ahead and do your key generation, but all the traffic is going to a third party who can view it. If that was broken, it could potentially break modern life. And again, "broken" depends. Is it broken as in there's a one-button push and it doesn't work anymore?

Or is it that it was gonna take

**Dave Brear**
Or is it just weaker than we thought?

**Brian Madden**
People, you needed a twenty billion dollar computer to solve this and now it's a one billion dollar computer, which is still a problem, but it's not an individual teenage hacker.

**Dave Brear**
Although what could make it an individual problem? You're right: say theoretically it cost twenty billion to crack this over a long period of time, and now it's a billion and it's hackable within twelve months. I'm just making these numbers up. You think, well, for somebody to invest that much money it would have to be a very high-profile target. But the way that the chain of trust works is you wouldn't necessarily have to attack Citrix.com in this way. You would look at where Citrix buys its certificates from.

You would look all the way up the chain to maybe there's a handful of root trusted CAs across the internet that you can probably count in the single or double digits at most. Going after any one of those, and spending that year, compromises a large amount of the internet down the chain. I think that's where the risk focus is right now: if the weaknesses at the top of the chain can be cracked with a moderate amount of time and budget, suddenly we need to all move more quickly to close the gap individually because we become individually vulnerable when the top of the chain gets compromised.

**Brian Madden**
Which is why you see companies like Cloudflare, who had previously announced they'd have post-quantum cryptography in place for all their stuff by the end of 2029, pulling that in. Now they're saying the end of 2027. And I think Anthropic and OpenAI are saying mid-2027 for their own critical systems. What is nice is that they can update the certificates. Over time, as technology got better, the algorithms used to build these signing certificates have been improving all along. So if some standard is perceived as weak, new certificates just won't use it anymore.

Even the browsers: Google has announced that they're going to stop trusting certain P-256-based certificates in March or something like that, so that we can move the world along. To me, from the IT standpoint, this is another thing for IT to deal with. And I'm sure people who know much more than me will say I'm naive on this, but as a rank-and-file IT professional, I'd always thought: encryption is a thing, you do it once, make sure your new applications meet certain standards, and set it and forget it.

Now it's like, wow. Companies need to know all the places in the company that use cryptography. It's not just the obvious logins and websites and SSL certificates and routers, but what's built into the applications. Everywhere this encryption runs: is it in old applications? Is it hard-coded? Is it my servers? Is it services? Who holds the keys to these? Can I swap out algorithms that are used? Like, do I have applications that have older algorithms built into them that I cannot change? Do I have industrial hardware that I can't change out?

Companies now have to actually manage the cryptography used across the enterprise, and push back and hold vendors accountable. Citrix too. We did a blog post a week or two ago around this. We have post-quantum cryptography in, I think, the on-prem version of DaaS right now, and I think the cloud version is coming. I think it's mostly in NetScaler. Don't take anything I say right now as where we are. All vendors, including Citrix, are publishing here's all the cryptography we're using, here's our standards, and everyone's moving to post-quantum cryptography as fast as they can.

Go to your vendor. We'll put the link in the show notes as far as like here's our latest, where you are, how to track it, all that sort of thing. It's like the Y two K problem, but this time there's no deadline. Like when I first started working in IT in nineteen ninety four, everything we did was for Y two K, but we knew we had six years. Now it's like, how much time do we have? Go fast. How fast? As fast as you can.

**Dave Brear**
There's no deadline, but I get the feeling that we're accelerating towards a point of no return. And like you say, encryption is a maths problem. And we're seeing huge advances in the field of mathematics. I mean I'm by no means a mathematician either. I'm even less a mathematician than I am a security expert. But I understand there's a bunch of mathematical problems that have kept the entire field of mathematics busy for decades and for centuries in some instances. And we are seeing proofs of some of these unsolvable problems starting to be provided, starting to be proved.

And whilst we can genuinely say that a human being with the capabilities of Frontier Model AI is capable of finding the answer to a problem, we can check and say with 100% certainty that the answer is correct. But understanding why that answer is correct is going to take a long time for the field of mathematics to get to the to the bottom of that. And I guess what I'm saying is that's the canary in the coal mine. We can see that mathematics is being moved forward exponentially by this technology.

It's being applied in ways which pose a risk to the underpinnings of our digital society if we don't get on top.

**Brian Madden**
And I guess because of all that, the good news here is that as mathematical theory evolves, as computing and computational capabilities evolve, so too encryption will also have to evolve. The one takeaway I can envision is that enterprises are going to move to pluggable encryption. Maybe we go through all the processes right now to figure out where all the encryption is and how it's used and how it's managed. Maybe there are old things we have to triage that we can't easily change. But moving forward, companies will know how to check what algorithms and certificates they use and flip things over to new standards.

There'll be new timelines for new standards. So I think this problem gets solved, not because quantum-safe encryption is ever created, but because we're able to manage encryption as a thing in a structured and sane way that allows us to keep on applying the latest techniques to whatever we need at that time. I have so many more questions. We're right at an hour now, so maybe we'll grab one of our actual security experts for a future episode. I think that could be kind of fun.

**Dave Brear**
That would be a good idea. To sum up, then: where are we? I think 2026 has been a year of exponential growth in the capabilities of AI. It's gone from being useful to being indispensable to being a threat that needs to be managed alongside the utility, because that utility introduces risk as well. For me, 2027 is more of the same, only I think it's going to make this last year look like a walk in the park. We're going to see exponentially increasing capabilities coming at a much quicker pace.

As much as 2026 was about transformation, 2027 is gonna make it look like a steady year.

**Brian Madden**
I think we'll end the show there, because I want the next episode to be about, given all that, what do you do about it, and how do you think about it? That will be the topic for the next episode of the Citrix AI Hotsheet Podcast. Thank you all for listening. Hopefully you have some time off to have fun with AI projects and build some fun things at the end of the year. Have a great rest of your year, and we'll see everyone back here in January.
