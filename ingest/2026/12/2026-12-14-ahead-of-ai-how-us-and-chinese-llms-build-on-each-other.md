---
title: How US and Chinese LLMs Build on Each Other
source: Ahead of AI
source_id: ahead-of-ai
source_url: https://magazine.sebastianraschka.com/p/how-us-and-chinese-llms-build-on
author: Sebastian Raschka, PhD
date_published: '2026-12-12'
date_captured: '2026-12-14'
ingest_method: feed
model: claude-sonnet-5
---

# How US and Chinese LLMs Build on Each Other

## Insights

- The article maps architectural cross-pollination between US and Chinese LLM labs over time, distinguishing solid-line connections (explicit citation/documentation) from dotted-line ones (same idea appearing independently without a traceable link).
- Training techniques are deliberately excluded from the analysis because most labs don't disclose them, making it hard to attribute credit accurately — architecture alone is complex enough for a ~9,000-word piece.
- RoPE (rotary position embeddings), now used in nearly all transformer LLMs, originated in 2021 from RoFormer by a team at Zhuiyi Technology in Shenzhen — making it an early and significant China-to-US architectural transfer, explicitly credited in the original LLaMA paper.
- The piece frames proprietary model quality/cost gains as dependent on open-weight model innovation generally, and argues that US and Chinese open-weight ecosystems have been mutually improving each other rather than developing in isolation.
- European models are also referenced as part of the broader architectural lineage, addressed later in the piece.
- As a specific example of non-adoption, Inkling 2 Small is noted as one of the only current transformer LLMs that does not use RoPE, relying instead on learned relative-position bias.

## Quote

> US open-weight models wouldn't be this good without Chinese open-weight models and vice versa.
