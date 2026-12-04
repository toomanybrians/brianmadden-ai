---
title: 'TSD decomposes the changes to a model into two terms: the direct selection
  term'
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/ApolloResearch/status/2128535999269732690
author: '@ApolloResearch'
date_published: '2026-12-03'
date_captured: '2026-12-04'
ingest_method: x
model: claude-sonnet-5
---

# TSD decomposes the changes to a model into two terms: the direct selection term

## Insights

- Apollo Research introduces "Trait Selection Decomposition" (TSD), a method for analyzing how and why a specific trait in a model becomes more or less common after training/fine-tuning.
- TSD splits the change in a model into two distinct components: a "direct selection term" and a "within-class term," which point to different underlying causes of a trait's prevalence.
- The motivation is that simply measuring "reinforcement gaps" (how much a trait is rewarded) is insufficient to explain whether that trait actually becomes more common in the model.
- TSD adds explanatory power by incorporating gradients, which are used as a signal for how the model generalizes beyond the specific training examples.

## Quote

> So, just looking at reinforcement gaps does not explain whether a trait becomes more common.
