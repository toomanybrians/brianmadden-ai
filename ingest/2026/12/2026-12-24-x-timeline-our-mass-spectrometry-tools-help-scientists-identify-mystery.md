---
title: Our mass spectrometry tools help scientists identify mystery molecules  - includ
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/GoogleDeepMind/status/2135813354090533096
author: '@GoogleDeepMind'
date_published: '2026-12-23'
date_captured: '2026-12-24'
ingest_method: x
model: claude-sonnet-5
---

# Our mass spectrometry tools help scientists identify mystery molecules  - includ

## Insights

- Google DeepMind's "Mass Spec Skills" pairs Gemini's reasoning with existing specialized chemistry tools (SIRIUS, MAGMa, MetFrag, matchms, RDKit) rather than relying on the model alone, since a language model can't do precise mass calculations or database searches unassisted.
- On a 100-compound benchmark, exact molecule identification jumped from under 4% (no tools/internet) to ~97% once the agent had the dedicated skills — and this held even for a "lightweight" model (Gemini 3.8 Flash), matching frontier-model accuracy.
- Giving the agent raw internet access alone (no packaged skills) was unreliable: models wrote brittle one-off scripts and still missed a quarter to three-quarters of spectra depending on model size.
- Packaged skills also cut compute cost substantially — token usage per attempt dropped by nearly 4x (Flash), half (Argon), and ~20% (Carbon) compared to ad hoc internet-based attempts.
- The workflow mirrors a human analytical chemist's step-by-step process (denoise → library search → formula ID → fragment matching → cross-validation) and produces an auditable report, compressing tasks that previously took days/months into hours.
- Framed as lowering the technical barrier to entry: scientists can describe tasks in plain language without configuring underlying tools or having coding/biochemistry expertise, per an outside researcher's testimonial.

## Quote

> Combining Gemini + the AI Agent + the Mass Spec Skills forms a "golden triad" that feels just like hiring an in silico team.
