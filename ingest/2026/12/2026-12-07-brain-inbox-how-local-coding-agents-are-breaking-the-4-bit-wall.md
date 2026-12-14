---
title: 🛠️ How local coding agents are breaking the 4-bit wall
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: ''
author: AlphaSignal <briefing@alphasignal.ai>
date_published: '2026-12-06'
date_captured: '2026-12-07'
ingest_method: email
model: claude-sonnet-5
---

# 🛠️ How local coding agents are breaking the 4-bit wall

## Insights

- Compressing local LLMs below 4 bits historically broke multi-turn agentic use (e.g., coding agents making ~150 tool calls over 50 minutes with ~92K token context), even though such models still performed fine on single-turn tasks like math — small per-token errors compound across long tool-use sequences into loops and derailed fixes.
- Three new Qwen3.8-27B-based approaches address this differently: NariQ uses agent-trace calibration plus sensitivity-based bit allocation to hit near-BF16 accuracy at 2.5–3.0 bits per weight; Ternary Bonsai 2.5 compresses to 1.76-bit ternary weights (53.8GB → 5.93GB) via a weight-optimization pipeline that recovers multi-step tool execution lost in its predecessor; Edge0-145B restructures a sparse MoE model with "latent MoE" (512 small experts per layer, ~10B active params) and tiered GPU/RAM/NVMe memory streaming.
- Decode speed in these models is bottlenecked by memory bandwidth (active bytes streamed per token), not total parameter count — which is why Edge0 can hold 5x the parameter capacity of Bonsai 2.5 while streaming a comparable 4-5GB per token, though its offloading scheme runs at roughly half the raw speed.
- Practical hardware guidance suggested: ternary models like Bonsai 2.5 for 8-12GB memory budgets, NariQ for 12-16GB cards, and sparse tiered models like Edge0 for high-end workstations needing coding accuracy.
- Vendor-reported benchmarks vary significantly by evaluation harness, so teams are advised to test compressed models directly against their own repos and tool-calling loops rather than trusting published scores.
- Quantizing model weights only solves part of the memory problem for long-horizon agents — once context passes ~100K tokens, KV cache size becomes the next major VRAM constraint, suggesting KV-cache/activation quantization as the next efficiency frontier.

## Quote

> Shrinking weights also solves only half the memory equation for long-horizon agents.
