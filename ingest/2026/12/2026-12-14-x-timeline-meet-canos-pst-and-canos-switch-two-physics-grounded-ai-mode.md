---
title: 'Meet CANOS-PST and CANOS-Switch: two physics-grounded AI models built to ease
  po'
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/GoogleDeepMind/status/2131403865073274908
author: '@GoogleDeepMind'
date_published: '2026-12-11'
date_captured: '2026-12-14'
ingest_method: x
model: claude-sonnet-5
---

# Meet CANOS-PST and CANOS-Switch: two physics-grounded AI models built to ease po

## Insights

- Google DeepMind introduced CANOS-PST and CANOS-Switch, machine learning models that find power-grid congestion fixes in milliseconds, versus the much slower traditional optimization tools grid operators currently use.
- The models pair a graph neural network with an embedded differentiable power-flow solver to predict physically valid control settings (phase-shifting transformer settings, or substation switch states) rather than relying on costly real-time generator output adjustments.
- Grid congestion is framed as a large economic problem: U.S. congestion costs exceeded $17 billion in 2025, and European congestion management cost an estimated €8.9 billion in 2024, with costs passed to consumers via bills or contract premiums.
- In testing on realistic synthetic U.S.-scale transmission networks, CANOS-PST matched traditional optimizers' congestion reduction (31% cut in line overloads) at 2-3 orders of magnitude faster speed; CANOS-Switch outperformed a fast approximate solver and matched a slower precise one.
- Beyond daily operations, faster solve times could let planners rapidly screen proposed solar/wind projects for congestion risk — a use case traditional slow tools can't support — potentially unlocking renewable capacity previously rejected due to congestion limits.
- The models currently control PSTs and switches separately; DeepMind notes real control rooms coordinate multiple equipment types together, and that joint coordination is a next research step before any live deployment, which also requires domain-expert evaluation and offline testing.

## Quote

> Moving solve times down to milliseconds changes what grid tools can do.
