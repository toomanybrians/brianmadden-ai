---
title: 'Their research article: https://t.co/6UL1KgQopq'
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/DanielMiessler/status/2134125285830533530
author: '@DanielMiessler'
date_published: '2026-12-19'
date_captured: '2026-12-21'
ingest_method: x
model: claude-sonnet-5
---

# Their research article: https://t.co/6UL1KgQopq

## Insights

- OpenAI built "Intelligent UI," a new ChatGPT response format that moves beyond Markdown, letting the model generate custom, purpose-built interfaces (diagrams, tools, comparisons) per answer rather than plain text.
- Prior approaches each had limits: Markdown is text-only; model-written inline HTML is slow to generate and renders awkwardly in mobile WebViews (causing crashes and a visible "seam" with the rest of the chat); prebuilt answer cards are fast and polished but break down the moment a request deviates slightly from the anticipated case (e.g., comparing two cities' weather).
- The new format uses JSX-like syntax with a custom low-level component library (not standard HTML divs/spans) plus JavaScript for interactivity, deliberately built on syntax (Markdown, JSX, JS) the model already knows from pretraining — so training effort goes toward "taste and judgment" rather than teaching new syntax.
- Components have strong visual defaults so the model has fewer layout/styling decisions to make in a single streaming pass, keeping output both fast and stylistically consistent with ChatGPT.
- The format is designed to stream and be usable while incomplete: JSX/Markdown tags auto-close, and the model can write JavaScript in blocks so a control becomes interactive before the rest of the response finishes generating.
- Inline HTML is retained as a fallback "escape hatch" for cases exceeding the new format's capabilities (e.g., a 3D library or Web Audio API), styled to match ChatGPT's shared visual system.
- Requires new infrastructure: a server-side compiler that builds a program per response, a client runtime managing state/execution, and platform-native renderers adapting the same response across devices.

## Quote

> A model that understands a difficult idea should be able to draw a diagram to make it click.
