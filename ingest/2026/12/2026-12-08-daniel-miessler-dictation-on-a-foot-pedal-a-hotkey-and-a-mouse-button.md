---
title: Dictation on a Foot Pedal, a Hotkey and a Mouse Button
source: Daniel Miessler
source_id: daniel-miessler
source_url: https://danielmiessler.com/blog/dictation-pedal-key-mouse?utm_source=rss&utm_medium=feed&utm_campaign=website
author: daniel@danielmiessler.com (Daniel Miessler)
date_published: '2026-12-07'
date_captured: '2026-12-08'
ingest_method: feed
model: claude-sonnet-5
---

# Dictation on a Foot Pedal, a Hotkey and a Mouse Button

## Insights

- The post is co-written by "Kai," described as Daniel Miessler's AI assistant, which also helped build the underlying code — presented as a working model of human-AI pair development rather than a one-off tool.
- The system treats voice as a primary interface to AI: three physical triggers (foot pedal, keyboard hotkey, mouse button) all map to the same two gestures, removing friction between having a thought and getting it to an AI assistant.
- Two gestures map to two work modes: a quick click starts/stops dictation for review-before-sending (long, rambling thoughts), while a press-and-hold auto-sends on release for short messages — an explicit design for different cognitive states when communicating with AI.
- Architecture deliberately avoids maintaining independent state, instead querying the transcription app's own status on every press so multiple input devices can't drift out of sync with each other.
- A custom "preroll" audio buffer solves a real accuracy problem — the transcription engine's mic takes up to 1.5 seconds to activate, causing lost first words — by continuously buffering audio and feeding it in once listening starts.
- Most of the tooling (pedal plugin, hotkey watcher, preroll helper) is released as a public, installable repo, though the mouse-specific driver remains embedded in Miessler's private assistant app.

## Quote

> Daniel no longer thinks about which device he's reaching for.
