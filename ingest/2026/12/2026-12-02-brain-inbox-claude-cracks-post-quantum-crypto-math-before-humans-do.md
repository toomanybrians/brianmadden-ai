---
title: 🔐 Claude cracks post-quantum crypto math before humans do
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: ''
author: AlphaSignal <news@alphasignal.ai>
date_published: '2026-12-01'
date_captured: '2026-12-02'
ingest_method: email
model: claude-sonnet-5
---

# 🔐 Claude cracks post-quantum crypto math before humans do

## Insights

- Anthropic published four cryptography papers reporting that an unreleased Claude model discovered a quantum algorithm with a theoretical weakness in ML-KEM and ML-DSA, the two post-quantum encryption standards currently being adopted as replacements for RSA/elliptic-curve crypto.
- The vulnerability only applies at astronomically large key sizes that no real-world system uses; an independent review group called the attack cost "galactic," and even 2^1000 quantum operations wouldn't break the smallest real-world parameter set.
- Despite the impracticality, the newsletter frames the significance as categorical: an AI model identified a genuine theoretical cryptographic weakness before any human researcher did, suggesting a shift from AI assisting security research to conducting original security research.
- Independent cryptographers are still reviewing the proofs; recommended practical response is continuing post-quantum migration, building "crypto agility" (ability to swap algorithms quickly), and considering hash-based alternatives like SLH-DSA for long-lived systems.
- Separately, Anthropic released a Claude Security plugin integrated into CI pipelines that uses multiple AI agents to scan pull requests, triage vulnerability reports (CodeQL/Semgrep/Snyk), analyze attack surfaces, and write (but not auto-apply) patches — it can block merges on serious findings.
- A cited survey (Sonar, 1,026 devs/managers) found 76% say AI code generation outpaces verification capacity, and 53% report spending more time reviewing AI-generated code than writing it themselves; AI generates or significantly assists ~65% of code on average among surveyed coders.

## Quote

> We're entering an era where your best security engineer might not be human.
