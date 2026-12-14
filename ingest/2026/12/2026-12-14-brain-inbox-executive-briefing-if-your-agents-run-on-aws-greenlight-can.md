---
title: 'Executive briefing: If your agents run on AWS, Greenlight can now draft rules
  for what they''re allowed to do. What…'
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://natesnewsletter.substack.com/p/ai-formal-verification
author: '"Nate from Nate’s Substack" <natesnewsletter@substack.com>'
date_published: '2026-12-13'
date_captured: '2026-12-14'
ingest_method: email
model: claude-sonnet-5
---

# Executive briefing: If your agents run on AWS, Greenlight can now draft rules for what they're allowed to do. What…

## Insights

- In roughly six weeks (Oct–Dec 2026), multiple players advanced formal verification for software: Anthropic and Theorem proved security properties across 123 open-source libraries, Google DeepMind verified a compiled build of Signal's protocol library, Harmonic extended verification tooling to Rust, and AWS launched Greenlight (Dec 1) to draft and check rules for what AI agents are permitted to do.
- The author frames this as enabling a shift: work currently requiring a human who knows all the rules and checks every step (e.g., payment systems, customer contracts, legacy software nobody fully understands) could be handed to agents once rules can be formally verified.
- Lean (a proof assistant originally known for formalizing math) is highlighted as significant not for math but for its potential to formalize "business intent" — encoding business rules in a way that can be proven against code. Other proof systems are also noted as relevant; the opportunity isn't limited to one language.
- The real work has three parts: determining what a rule actually means, proving the software follows it, and keeping that proof valid as the business changes over time — this upkeep burden is called out as nontrivial.
- Different players have different advantages: frontier AI labs can generate large volumes of proofs, AWS can embed controls directly into widely-used infrastructure, and startups are positioned to make the process usable for specific software types and industries.
- The piece argues a gap exists between a model producing a proof and a company being able to actually use/operationalize it — this gap is framed as the competitive opening, particularly for people with deep domain understanding of messy business problems.

## Quote

> As these capabilities come together, we can start to hand agents work that currently needs somebody who knows all the rules checking every step.
