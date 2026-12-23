---
title: How SAP post-trained Amazon Nova for ABAP and proprietary enterprise code with
  Amazon Nova Forge
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/how-sap-post-trained-amazon-nova-for-abap-and-proprietary-enterprise-code-with-amazon-nova-forge/
author: Bingchen Liu
date_published: '2026-12-22'
date_captured: '2026-12-23'
ingest_method: feed
model: claude-sonnet-5
---

# How SAP post-trained Amazon Nova for ABAP and proprietary enterprise code with Amazon Nova Forge

## Insights

- AWS and SAP jointly post-trained Amazon Nova 2 Lite on two distinct "low-resource" code problems: ABAP (a 40-year-old proprietary enterprise language largely absent from public training data) and SAP Ariba's internal codebase (a high-resource language — presumably Java/similar — used in a proprietary, undocumented dialect). These are framed as structurally different problems: one lacks grammar and domain knowledge, the other knows the language but not the domain.
- The training recipe used continued pre-training (CPT) on raw domain text/code followed by supervised fine-tuning (SFT) on instruction pairs — CPT imparts domain knowledge, SFT shapes assistant behavior on top of it. Notably, SFT alone (without CPT) produced no measurable domain gains in their tests.
- A key finding: models can acquire genuine domain understanding (correct logic, structure, control flow) while still failing on exact API/symbol recall (function names, class paths) — because internal APIs change faster than training cycles can track. Their conclusion: use CPT for stable domain knowledge, retrieval/context injection for exact current symbols at inference time, not parametric memorization.
- Standard code benchmarks (HumanEval) are argued to be blind to domain-specific gains — a model can absorb an entire proprietary codebase with zero benchmark movement — necessitating a custom four-layer evaluation stack (general regression checks, CodeBLEU similarity, LLM-as-judge rubrics, and live execution-based testing against a real SAP system).
- Reported results: Ariba CodeBLEU rose from 0.362 to 0.643 and LLM-judge pass rate from 10% to 35%; ABAP single-shot pass rate improved ~10x (0.6% to 6.0%) and with compiler feedback ~3.4x (4.9% to 16.5%) on a 164-task execution benchmark — though 83.5% of ABAP tasks remained unsolved even after iterative compiler-feedback repair.
- Error analysis found a code-specialized comparator model underperformed a generalist model of the same family on ABAP, suggesting that general-purpose code specialization doesn't reliably transfer to low-resource proprietary languages and that base-model choice should be validated empirically rather than assumed.

## Quote

> Models that approach saturation on Python benchmarks frequently fail to produce ABAP that compiles.
