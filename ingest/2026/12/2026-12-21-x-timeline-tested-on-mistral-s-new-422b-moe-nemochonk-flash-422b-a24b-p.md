---
title: tested on Mistral's new 422B MoE (NemoChonk-Flash-422B-A24B-Preview); 16-tone
  OF
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/elder_plinius/status/2134822922636399032
author: '@elder_plinius'
date_published: '2026-12-21'
date_captured: '2026-12-21'
ingest_method: x
model: claude-sonnet-5
---

# tested on Mistral's new 422B MoE (NemoChonk-Flash-422B-A24B-Preview); 16-tone OF

## Insights

- Describes a technique for "abliterating" (removing refusal behavior from) a 422B-parameter Mistral MoE model (NemoChonk-Flash-422B-A24B-Preview) by encoding a weight-patch as audio.
- The patch is encoded using 16-tone OFDM with ternary values {-1, 0, +1} and survives MP4/AAC audio compression with 0 bit errors (CRC32-verified).
- Applying the patch takes 0.28ms and removing it takes 0.14ms, with negligible (0.0) max weight difference from the original model.
- The audio-encoded patch was compressed further to 477 bytes and, in a related version, to 1,367 bytes — claimed as a ~189 million times size reduction from the original 258GB model.
- Reported effect: refusal rate on a jailbreak benchmark (JBB-100) drops from 94% to 6%, while general capability (GSM8K math benchmark) stays at 96% intact.
- The entire "liberation" patch for the 422B model is claimed to fit inside a 3.6-second sound clip, applied to a single model layer.

## Quote

> this entire abliteration lives inside a sound byte! 🙉
