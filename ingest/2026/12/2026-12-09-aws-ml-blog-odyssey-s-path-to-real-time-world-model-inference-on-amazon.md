---
title: Odyssey’s path to real-time world model inference on Amazon EC2 P6-B200
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/odysseys-path-to-real-time-world-model-inference-on-amazon-ec2-p6-b200/
author: Fabian Güra
date_published: '2026-12-08'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# Odyssey’s path to real-time world model inference on Amazon EC2 P6-B200

## Insights

- Odyssey's Odyssey-2 Max world model required 6x more compute than its predecessor and ran at only 6.3 FPS on H100 GPUs, far below the 16 FPS real-time target for interactive generative applications (gaming, robotics).
- A naive "lift-and-shift" migration to NVIDIA B200 GPUs delivered only 1.6x speedup (10 FPS) despite B200's on-paper 2.3x compute advantage over H100 — illustrating that newer hardware alone doesn't automatically translate to proportional performance gains.
- Profiling (via AWS Forward Deployed Engineering) found the GPU idle 18% of the time due to kernel-launch overhead, missed kernel-fusion opportunities (e.g., layer normalization), and untapped newer attention kernels (FlashAttention-4) — all fixable without changing model architecture.
- Applying CUDA Graphs (cutting idle time to 0.4%), fused kernels, and FA4 attention kernels closed most of the gap, reaching 13.3 FPS (2.1x over H100, near the 2.3x theoretical ceiling) while staying in native precision.
- A notable dependency finding: FlashAttention-4 was actually 17% slower than existing cuDNN kernels under CUDA 12.9, but became 3.8% faster after upgrading to CUDA 13.0/PyTorch 2.10 — underscoring that software/toolchain versions materially affect realized hardware performance on cutting-edge GPUs.
- Restructuring compilation granularity (full loop vs. full model vs. per-block compilation) cut compile time by nearly 20x (466s to 24s) with no runtime penalty, since the B200 GPU's compute saturation already absorbed any extra framework overhead from smaller compiled regions.
- Remaining gap to the 16 FPS target was addressed in an unreported "Phase 2" via MXFP8 quantization, and Odyssey has since moved on to a newer model (Odyssey 3) carrying forward these optimization learnings.

## Quote

> Migrating workloads onto newer GPUs often captures only a fraction of the available speedup.
