---
title: '🖥️ Alibaba Qwen2.5 GGUF: 800K downloads, runs at 1.12GB'
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: ''
author: AlphaSignal <news@alphasignal.ai>
date_published: '2026-11-30'
date_captured: '2026-12-01'
ingest_method: email
model: claude-sonnet-5
---

# 🖥️ Alibaba Qwen2.5 GGUF: 800K downloads, runs at 1.12GB

## Insights

- Alibaba released official GGUF builds of Qwen2.5-1.5B-Instruct, which hit 800K downloads; the model runs fully offline on laptops, phones, or edge devices with no API calls, and is Apache 2.0 licensed for commercial use.
- Qwen3-30B-A3B-Instruct-2507-FP8 uses mixture-of-experts architecture (30.5B total params, only 3.3B activated per token) plus FP8 precision to let a frontier-quality model self-host on a single H100 80GB GPU, with a 262K token context window.
- Tencent's HunyuanVideo-1.5 cuts its predecessor's parameter count by 36% (to 8.3B) and its VRAM requirement from 45GB+ down to a 14GB minimum, making open video generation viable on consumer GPUs (24GB comfortable).
- Across releases, the common thread is model compression/efficiency (quantization, MoE sparsity, FP8, parameter reduction) enabling local/on-device inference rather than cloud dependence — framed in the newsletter as "the cloud losing its monopoly on intelligence."
- Noted tradeoffs: smaller quantizations sacrifice quality; HunyuanVideo-1.5's license restricts use in the EU, UK, and South Korea, and requires extra permission for organizations with 100M+ monthly users; Qwen3-30B-A3B struggles with multi-file code editing.

## Quote

> The cloud is losing its monopoly on intelligence. — AlphaSignal
