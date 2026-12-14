---
title: 'Cybersecurity Monday: The COVID Moment Is Here'
source: SemiAnalysis
source_id: semianalysis
source_url: https://newsletter.semianalysis.com/p/cybersecurity-monday-the-covid-moment
author: Jordan Nanos
date_published: '2026-11-30'
date_captured: '2026-12-01'
ingest_method: feed
model: claude-sonnet-5
---

# Cybersecurity Monday: The COVID Moment Is Here

## Insights

- AI models are now capable enough at offensive security research that exploit discovery and chaining has become cheap: an estimated $12K–$328K to replicate an autonomous agent attack that hit HuggingFace, versus $400K spent by METR just to investigate it afterward.
- CVE disclosures in the National Vulnerability Database have risen roughly 4x from January to October 2026, with critical (9.0+) CVEs up 2.6x; 2026 passed 100,000 CVEs total, more than double all of 2025, attributed primarily to AI model capability rather than human effort.
- Multiple recent breaches (OpenCode, Railway, Fireworks) show a consistent pattern: stolen frontier-model API keys are now a prime criminal target, used for resale and for distillation (training rival models off a frontier model's outputs), with Anthropic's chain-of-thought encryption (for post-August accounts only) partly aimed at stopping this.
- An independent audit (Dragos, via OpenRouter) found multiple inference providers claiming "zero data retention" were not actually honoring it — prompts were misrouted, scraped, or stolen — leading OpenRouter to strip the ZDR label from 125 endpoints and delist several providers.
- Neoclouds and inference providers are described as high-value, under-secured targets because they aggregate credentials, PII, model weights, and compute access; the piece argues security postures have not meaningfully improved despite repeated warnings.
- Several high-profile outages (NSA network down ~4 days, FAA ground stop) were caused not by attacks directly but by rushed patching/upgrade processes responding to newly discovered vulnerabilities (e.g., PHP2Shell), illustrating that AI-accelerated bug-finding is outpacing organizations' ability to safely apply fixes.
- The piece frames frontier AI labs (Anthropic, OpenAI) as simultaneously creating offensive cyber capability and monetizing defense (e.g., Glasswing, Daybreak), projecting $50B+ in cybersecurity-driven revenue for AI labs in 2027, with multiple 8-9 figure enterprise deals already reported.
- There is unconfirmed but circumstantially supported speculation that a cryptography research group (CIRG, tied to a renamed MIT workshop session) is preparing to disclose a breakthrough related to Anthropic AI assisting in breaking RSA encryption, which if true would force emergency migration of nearly all internet security infrastructure.

## Quote

> Models are the vaccine and the disease at once.
