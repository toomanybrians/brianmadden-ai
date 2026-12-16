---
title: Can you trust Hugging Face downloads as a metric of success?
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://robotic.substack.com/p/can-you-trust-hugging-face-downloads
author: Interconnects by Nathan Lambert <robotic@substack.com>
date_published: '2026-12-15'
date_captured: '2026-12-16'
ingest_method: email
model: claude-sonnet-5
---

# Can you trust Hugging Face downloads as a metric of success?

## Insights

- Hugging Face "download" counts have been an unreliable adoption proxy: they count any HTTP request (GET/HEAD) to trigger files like config.json, meaning automated CI/CD loading of models was historically inflating totals.
- A tooling change (a new `resolve_revision` flag) now checks for locally cached models before counting a download, eliminating repeat-download inflation from systems like CI/CD; this rolled out in vLLM (Aug 10, 2026) and Transformers (Sep 30, 2026), causing a 40-50% drop in measured downloads for top models.
- Diffusers library implemented the same fix by default in v0.41.0, producing a similar visible bend in diffusion-model download curves.
- Hugging Face also added a web traffic cap that throttles individuals/orgs exceeding usage limits, a secondary (smaller) contributor to the decline.
- Many libraries haven't adopted the resolve_revision fix yet and may take 6-12 months to do so due to version pinning for stability, meaning measurement inconsistency will persist across the ecosystem.
- Despite the drop in raw download counts, local model formats (GGUF, MLX, AWQ, GPTQ, ONNX, LiteRT, ModelOpt/NVFP4) are seeing accelerating adoption through 2026, with December expected to be a record month — suggesting real usage growth is being masked by the metric's recalibration rather than reflecting actual decline.

## Quote

> We still see the overall, meaningful usage of open language models to be growing rapidly, and this is a one-time adjustment to how the ecosystem is measured.
