---
title: Build conversational voice agents on WebRTC with Amazon IVS
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/build-conversational-voice-agents-on-webrtc-with-amazon-ivs/
author: Charles Duyk
date_published: '2026-12-10'
date_captured: '2026-12-11'
ingest_method: feed
model: claude-sonnet-5
---

# Build conversational voice agents on WebRTC with Amazon IVS

## Insights

- The post argues transport protocol matters as much as model quality for voice agent UX: WebSockets (TCP) cause cascading stalls when packets drop, while WebRTC (UDP) degrades gracefully with brief blips, keeping conversations in real time.
- Amazon IVS Real-Time Streaming is positioned as managed WebRTC infrastructure (claimed ~80ms latency) built on the same global network as Twitch, removing the need for companies to build their own global low-latency media infrastructure.
- A new Linux Broadcast SDK lets a server-side agent join a WebRTC "stage" as a participant just like a browser/mobile client, using the same token-based connection model — architecturally treating the AI agent as a peer rather than a special backend integration.
- The reference architecture pairs Amazon Nova 2.5 Sonic (via Bedrock's bidirectional streaming API) for the AI voice model with IVS for transport — explicitly splitting "stable connection" (server-to-model, ordered stream) from "unstable connection" (user-to-agent, WebRTC).
- Barge-in/interruption handling is addressed at three layers: the model detects user speech over its own, the bridge discards unplayed queued audio, and client-side echo cancellation prevents the agent's own voice from triggering false interruptions.
- Bedrock's bidirectional stream auto-closes after 8 minutes, requiring applications to proactively rotate to a new model stream mid-conversation — a concrete operational constraint for long voice sessions.
- The architecture is framed as extensible without redesign: multi-participant stages could support human agent takeover, supervisor coaching/listening, or multiple simultaneous users talking to one agent.

## Quote

> Users judge a voice agent by how the conversation feels, and that depends as much on the audio transport as on the model.
