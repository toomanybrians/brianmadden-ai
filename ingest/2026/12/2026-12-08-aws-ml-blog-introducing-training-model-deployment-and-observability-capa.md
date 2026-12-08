---
title: Introducing training, model deployment, and observability capabilities for
  SageMaker HyperPod EKS in SageMaker Studio
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/introducing-training-model-deployment-and-observability-capabilities-for-sagemaker-hyperpod-eks-in-sagemaker-studio/
author: Harini Narayanan
date_published: '2026-12-07'
date_captured: '2026-12-08'
ingest_method: feed
model: claude-sonnet-5
---

# Introducing training, model deployment, and observability capabilities for SageMaker HyperPod EKS in SageMaker Studio

## Insights

- AWS has moved SageMaker HyperPod (EKS-orchestrated) workflows into SageMaker Studio's web IDE, eliminating the need to hand-write Kubernetes manifests or run kubectl for training job submission and model deployment — now done via single-page forms with a live YAML preview.
- Observability is consolidated: metrics (via Amazon Managed Service for Prometheus), Kubernetes conditions/events, and CloudWatch logs are now surfaced in one workload detail page, replacing a prior workflow of switching between Grafana and CloudWatch consoles.
- New "compute configurations" let permissioned users define reusable, validated presets (instance type, GPU count, CPU, memory, EFA settings) that can be reused across training jobs and deployments on a cluster.
- A task governance feature exposes the Kueue-powered priority queue directly in Studio, letting users with permissions view pending workloads and reprioritize them (e.g., bump critical jobs ahead of batch runs) without kubectl.
- Model deployment supports multiple source types — SageMaker JumpStart, registered/deployable models, S3, and FSx — with JumpStart models auto-populating container and config fields, reducing manual setup.
- The feature set implies significant underlying complexity in HyperPod's Kubernetes-based infrastructure (requires multiple separate operators/add-ons — training, inference, KubeRay, task governance, observability — to be pre-installed), which this UI work is explicitly designed to abstract away from data scientists.
