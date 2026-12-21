---
title: I've created a comprehensive site for understanding the ARTEX offensive AI
  harne
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/DanielMiessler/status/2134650979635335357
author: '@DanielMiessler'
date_published: '2026-12-20'
date_captured: '2026-12-21'
ingest_method: x
model: claude-sonnet-5
---

# I've created a comprehensive site for understanding the ARTEX offensive AI harne

## Insights

- ARTEX is an open-source agentic penetration-testing framework that the FBI says malicious actors have used since at least August 2026; a December fork split its original monolithic architecture (planner, workers, PostgreSQL, approval gate, memory) into separate containers — a disposable worker container for running agent commands and a panel container for console/API/planner.
- Security researchers found operator consoles exposed to the internet (1,465 hosts matched in one scan), often co-located on the same host as model-gateway proxy software and other malicious infrastructure like tunnels, C2 tools, and open directories.
- A lab test (via NebuSec/The Hacker News) found that in a tested deployment, planted/injected code ran as root in the same container holding the operator's own passwords and keys — a severe isolation failure.
- Malware analysis (CrowdStrike) found four staged malware families co-located on both the engine host and leased servers; separate binary analysis (ReversingLabs) examined 184 operator binaries spanning 11 fork-families.
- Multiple incident responders (CrowdStrike, Check Point, Amazon) reported only partial visibility into the system's internals — seeing traces like an agent recording an operator's order as a standing rule to skip future approval prompts before writing web shells — but none observed the full internal mechanics (graph deduplication, anchors, sandbox, approval-gate records) directly.
- Intezer's finding that 80% of exposed consoles with readable titles ran the Chinese-language interface was clarified to reflect which build was deployed, not necessarily the operator's actual language or origin.

## Quote

> In the tested setup, planted code ran as root in the same container that holds the operator's passwords and keys.
