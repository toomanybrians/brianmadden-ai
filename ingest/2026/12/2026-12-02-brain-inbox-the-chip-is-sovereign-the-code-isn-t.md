---
title: The Chip Is Sovereign. The Code Isn't.
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://julsimon.substack.com/p/the-ai-chips-are-sovereign-the-code-isnt
author: Julien Simon from The AI Realist <julsimon@substack.com>
date_published: '2026-12-01'
date_captured: '2026-12-02'
ingest_method: email
model: claude-sonnet-5
---

# The Chip Is Sovereign. The Code Isn't.

## Insights

- China Telecom's Xing4.1 model paper claims "domestic chips and frameworks," but only the chip half holds up: training ran on 8,192 Huawei Ascend 910C cards with no NVIDIA mentions found, while the software stack underneath (HyperParallel, MindSpore, CANN) is built directly on American-origin code.
- HyperParallel, the training framework used, explicitly reuses Hugging Face's Transformers library and model definitions rather than replacing them — the "domestic framework" is architected to plug into US-built infrastructure by design.
- CANN, Huawei's compiler/kernel layer for Ascend chips, restricts usage to Huawei processors by license (not open in the conventional sense) while simultaneously shipping PyTorch and TensorFlow frontends as a marketed feature — and Huawei's own torch_npu project is a literal fork of PyTorch's license and codebase with a Huawei copyright line added.
- A separate case study (Zhipu AI's GLM-5) shows the same pattern: the model's reinforcement-learning/post-training pipeline runs on "slime," which is explicitly built on Megatron-LM (NVIDIA's framework) and SGLang, even though inference/serving runs on Ascend chips — meaning the actual model-improvement step still runs on Western-origin training tooling.
- The paper's claimed 4.68x throughput gain is explicitly labeled by its own authors as a simulation (via Huawei's Zhanlu framework) with a caveat that real-world results may be worse, yet the abstract presents it as "Measurements" — an inflation from simulated to empirical framing with no independent verification found.
- What is genuinely domestic: the Ascend 910C chip's design/fabrication, and the Multi-Latent Attention/Sparse Attention architecture techniques (which trace to DeepSeek's own research) — the author's distinction is that hardware sovereignty and software/framework sovereignty are separate, often conflated claims, and in every documented case checked, the latter doesn't hold.

## Quote

> The chip is sovereign. The software underneath it, even in the one release built to prove the opposite, is not.
