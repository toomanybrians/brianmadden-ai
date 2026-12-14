---
title: Microsoft Freehand 🛠️, SGLang Paged Experts ⚡, IBM Granite Docling V2
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: ''
author: AlphaSignal <briefing@alphasignal.ai>
date_published: '2026-12-04'
date_captured: '2026-12-04'
ingest_method: email
model: claude-sonnet-5
---

# Microsoft Freehand 🛠️, SGLang Paged Experts ⚡, IBM Granite Docling V2

## Insights

- Microsoft Research's "Freehand" coding agent strips away the heavy scaffolding of tools like Codex/Claude Code/Gemini CLI — just one bash shell, a ~200-word prompt, and self-managed memory via an editable transcript file — and outperforms them by 5.1 percentage points while cutting cost 49% and input tokens 44-91% across five benchmarks on frontier models.
- The Freehand approach has a limit: weaker/smaller models still need pre-built guardrails and tools, trailing first-party harnesses by 5-7 points without them — the "less structure" advantage only holds for frontier-level models.
- SGLang's new "Paged Experts" feature treats GPU memory as a smart cache for mixture-of-experts models, keeping only actively-used expert sub-networks on-GPU and paging the rest from RAM or NVMe — enabling a 167GB DeepSeek model to run on a 16GB consumer GPU (13 tok/s) with no accuracy loss and bit-identical outputs.
- This works because MoE models activate only a small slice of experts per token, and consecutive tokens tend to reuse the same experts, making small-cache coverage highly effective.
- IBM's Granite Docling V2 collapses the traditional three-tool document-parsing pipeline (OCR, layout detection, table extraction) into a single model pass, outputting structured markup, tables, formulas, and bounding boxes together — hitting 95.8% accuracy at 10 pages/sec on one H100, with a lighter 500M variant trading 1.8 points of accuracy for nearly 2x speed.
- Granite Docling V2 is Apache 2.0 licensed, runs locally on Apple Silicon in ~4GB with 8-bit quantization, and integrates with Transformers/vLLM/SGLang/MLX — but it's restricted to document-extraction prompts only, requiring a separate model for open-ended Q&A.

## Quote

> The industry keeps adding complexity. The breakthroughs keep coming from subtraction.
