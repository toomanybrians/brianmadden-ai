---
title: AWS builds for more ambitious agents
source: AWS News Blog
source_id: aws-news-blog
source_url: https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/
author: Dr. Matt Wood
date_published: '2026-12-01'
date_captured: '2026-12-02'
ingest_method: feed
model: claude-sonnet-5
---

# AWS builds for more ambitious agents

## Insights

- AWS frames a shift from "asking questions to assigning tasks" — agents now resolve problems end-to-end (e.g., fixing a late order) rather than just answering queries, and each task may require hundreds of agent steps, each with time/cost/failure risk.
- Amazon Ergo (new open-weight frontier model on Bedrock) is positioned on task economics, not just benchmark capability: AWS claims it completed holdback-evaluation tasks 50% faster at 10% lower cost than Kimi K3.1 Pro, and 3.5x faster at one-tenth the cost of Opus 5.5; standard throughput is ~400 output tokens/sec at $1/$3 per million input/output tokens, with a 2,200 tokens/sec "Turbo mode" in limited preview.
- New governance layer (AWS Greenlight) converts customer policies into deterministic rules enforced outside the agent via automated reasoning, explicitly modeled on how businesses grant employees graduated authority (e.g., refund limits) rather than requiring approval for every action.
- Companion infrastructure includes agent-specific IAM identities, CloudWatch Omni for pre-release regression testing and unified observability/cost-per-agent views, and AWS Assurance for continuous compliance evidence mapped to regulatory frameworks.
- Hardware roadmap: Graviton5 for CPU-bound agent work (compiling, testing), new Trainium3SR system paired with Trainium3 to split inference input/output processing, Trainium4 UltraServers targeted for second-half 2027, and plans to deploy 2 million more NVIDIA GPUs in 2027–2028; new Nitro v7 adds bandwidth/packet capacity.
- Cited customer example: Cox Automotive used Bedrock AgentCore to go from first agentic applications to 17 production solutions in under a year, reusing shared infrastructure/context/controls across agents.

## Quote

> Rather than asking why a customer's order is late, we ask it to resolve the issue.
