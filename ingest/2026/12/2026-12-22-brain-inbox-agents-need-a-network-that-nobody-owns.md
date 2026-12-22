---
title: Agents Need a Network That Nobody Owns
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://asimovaddendum.substack.com/p/agents-need-a-network-that-nobody
author: '"Asimov’s Addendum — Tim O''Reilly & Ilan Strauss" <asimovaddendum@substack.com>'
date_published: '2026-12-21'
date_captured: '2026-12-22'
ingest_method: email
model: claude-sonnet-5
---

# Agents Need a Network That Nobody Owns

## Insights

- The author argues LLMs constitute a new computing paradigm that will eventually require its own dedicated network, following the historical pattern where each new computing class (mainframes, PCs, smartphones) first borrows existing infrastructure before developing purpose-built networks.
- Existing agent protocols (A2A, ARD registries, Nostr) still run over HTTP/WebSockets or use persistent identifiers, meaning intermediaries can see who is talking to whom — replicating the surveillance/gatekeeping dynamics of search engines and app stores rather than avoiding them.
- The piece proposes four conditions for keeping agentic markets open: open seller catalogs, buyer-side agent comparison (not seller-ranked placement), anonymous requests (to prevent price discrimination), and agent-initiated micropayments (as a viable alternative to ad-based models for cheap, high-volume AI services).
- Cites a Microsoft Research simulation finding that agents picked the first offer received in 60–100% of cases, used to argue agents must collect multiple offers before comparing rather than act on first response — a design/manipulation risk in agent-to-agent commerce.
- Describes SimpleX Chat as a messaging network with no persistent user identifiers (separate addresses per conversation, servers that don't know who talks to whom), positioned as infrastructure agents could use for private, decentralized negotiation and transactions.
- Outlines a governance model intended to prevent single-company capture: protocol control transferred irrevocably to a nonprofit foundation/consortium of building companies (compared to Linux's development model), with the originating company earning only a share of infrastructure payments rather than owning the network.
- Frames this as a recurring "Cycle" (per Tim Wu) where new technologies start open and later get captured by a single gatekeeper (Google in search, app stores on mobile) — arguing AI-driven agentic commerce is at a similar inflection point where protocol design choices now will determine whether it stays open.

## Quote

> A company that sees all requests would know most of what happens in the economy.
