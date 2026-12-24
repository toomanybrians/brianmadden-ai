---
title: '🤖 Figure''s 400-robot lab: 288 training loops per day'
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: ''
author: AlphaSignal <briefing@alphasignal.ai>
date_published: '2026-12-23'
date_captured: '2026-12-24'
ingest_method: email
model: claude-sonnet-5
---

# 🤖 Figure's 400-robot lab: 288 training loops per day

## Insights

- Figure's "The Loop" facility runs 400 F.03 humanoid robots autonomously washing dishes, each uploading training results every 5 minutes, yielding 288 fleet-wide training cycles per day.
- The training loop works by collecting successes/failures from all robots, fine-tuning a central model on that data, and pushing updated instructions back to the entire fleet wirelessly — a continuous reinforcement learning cycle rather than periodic retraining.
- Running 400 robots in parallel under similar conditions lets Figure A/B test different learning algorithms across subgroups to distinguish genuine improvement from noise.
- The stated endpoint is to validate a training recipe at single-building scale (400 robots, one location) before deploying it across 400 separate homes — i.e., centralized training infrastructure feeding distributed, heterogeneous real-world deployment.
- Separately, Mistral released open-weight "Flash" and "Nano" models plus a new research unit (Mistral Discovery); Nano reportedly re-solved four unsolved Erdős math problems for under $3 in compute on a laptop, though these cost/performance figures are self-reported and unverified.
- Flash is claimed to lead open-weight models on research-level math/physics benchmarks, including beating Claude Sonnet 5.1 on specific benchmarks (RiemannBench, CritPt).

## Quote

> The stated goal is to find a training recipe that works at 400 robots in one building, then apply it to 400 robots in 400 separate homes.
