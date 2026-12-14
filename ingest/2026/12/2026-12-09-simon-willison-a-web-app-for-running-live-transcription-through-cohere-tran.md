---
title: A web app for running live transcription through Cohere Transcribe 2
source: Simon Willison's Newsletter
source_id: simon-willison
source_url: https://simonw.substack.com/p/a-web-app-for-running-live-transcription
author: Simon Willison
date_published: '2026-12-09'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# A web app for running live transcription through Cohere Transcribe 2

## Insights

- Simon Willison built a live transcription web app on top of Cohere's new Transcribe 2 models (full and "nano" variants, Apache 2.0 licensed) by having Claude Opus 5.5 do the engineering work, including devising a pause-detection technique to simulate live transcription for models that don't natively support it.
- The build process itself is notable as a workflow: Willison read about the models on his phone, remotely kicked off a Claude Code session on his laptop via "Claude Code Remote Control," and iterated almost entirely from his phone using Tailscale for preview — illustrating agentic coding done without sitting at a workstation.
- A follow-up collaborator (Robert Wittams) quantized the nano model to ~290MB and got it running fully client-side in a browser via WebAssembly/ONNX, including working live transcription on an iPhone's Mobile Safari — pointing to a trend of shrinking AI models for on-device, no-server execution.
- A curated list of "LLM UI smells" (recurring visual/writing tells in AI-generated interfaces — ALL CAPS "eyebrow" headers, boilerplate privacy disclaimers, colored-border cards, generic "startup landing page" copy) is circulating as a checklist that can itself be fed back into an agent to audit and fix its own outputs.
- Major AI labs (Anthropic, OpenAI, and others alongside Amazon, Apple, Cloudflare, Google, Microsoft, Oracle) issued a joint statement urging urgent migration to post-quantum cryptography, with Cloudflare's CEO describing it as responding to a serious, not-yet-fully-disclosed finding; separately, Anthropic updated its usage policy to explicitly prohibit using Claude to advance cryptanalysis techniques.
- A commentary piece (Lessig) argues that shaming ordinary individuals for using AI to write/prepare work is inconsistent, since powerful people have long relied on staff (ghostwriters, speechwriters) to do equivalent work without stigma.

## Quote

> So why don't ordinary people get the same privilege? [...] let's shame the relatively powerful for using staff.
— Lawrence Lessig, "Against AI-shaming"
