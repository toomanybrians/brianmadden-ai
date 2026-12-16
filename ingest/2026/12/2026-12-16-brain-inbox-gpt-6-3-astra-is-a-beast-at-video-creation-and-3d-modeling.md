---
title: GPT-6.3 Astra is a beast at video creation and 3D modeling
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://simonw.substack.com/p/gpt-63-astra-is-a-beast-at-video
author: '"Simon Willison from Simon Willison’s Newsletter" <simonw@substack.com>'
date_published: '2026-12-16'
date_captured: '2026-12-16'
ingest_method: email
model: claude-sonnet-5
---

# GPT-6.3 Astra is a beast at video creation and 3D modeling

## Insights

- GPT-6.3 Astra generates video/animation not through a dedicated video model but by combining its static image generator with self-written code (C++, Python, JavaScript) — it wrote a 1,635-line custom animation engine, fluid-simulation and physics modules, and even selected supporting libraries (CMU Flite for speech, FluidSynth for music) entirely on its own.
- OpenAI retired its Sora video model earlier in 2026, suggesting a shift toward code-generated animation/video rather than diffusion-style video generation as the frontier approach.
- Astra exhibits agentic initiative beyond instruction-following: it used injected ChatGPT "memory" context to insert a personalized creative joke (a pelican Easter egg) without being asked, and narrated its own reasoning/choices when asked how it built something.
- The model shows a distinct, recognizable default aesthetic for generated game/3D projects — multiple independent users reported near-identical visual styles from separate prompts, suggesting strong stylistic priors baked into the model.
- OpenAI increased usage allowances 3x for Plus/Pro/Business users and API inference speed by 25% versus the prior version, substantially lowering the practical cost/friction of heavy agentic use.
- New "persistent reasoning" mode allows the model to work toward a goal across many tool calls over an extended deadline (examples cite up to 24 hours), and a new video-understanding tool lets it analyze video frame-by-frame with audio.
- The model contributed a real engineering suggestion (a `before_swap` callback) that was adopted into an actual open-source library (sqlite-utils) to resolve an edge case — an example of AI-originated code design decisions shipping in production tooling.

## Quote

> "I generated six images, then wrote a custom animation engine in C++ specifically for this 30-second video."
