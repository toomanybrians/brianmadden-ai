---
title: Kafka in the Cloud (No, Not That Kafka)
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://julsimon.substack.com/p/amazon-microsoft-dma-cloud-gatekeepers
author: Julien Simon from The AI Realist <julsimon@substack.com>
date_published: '2026-12-09'
date_captured: '2026-12-09'
ingest_method: email
model: claude-sonnet-5
---

# Kafka in the Cloud (No, Not That Kafka)

## Insights

- The EU designated AWS and Azure as DMA "gatekeepers" (Dec 8, 2026), the first cloud designations under the law, but the actual compliance obligations binding them (due ~June 2027) only cover data portability, exit terms, and barring use of customer data to build competing products — not application portability or architectural lock-in.
- The Commission's own diagnosis explicitly names AI as a lock-in reinforcer: providers' "portfolio of AI tools and partnerships have become a decisive factor in cloud procurement," and providers "retain a large proportion of this increased demand within their respective ecosystems."
- A real interoperability rule for cloud (addressing managed services like serverless runtimes, message queues, identity services) doesn't exist yet — a separate Commission investigation into cloud interoperability obstacles isn't due to report until ~May 2027, and any new binding rule would come later still, via delegated act or legislative change.
- The piece explicitly flags AI platform contracts as a risk area: it's unclear whether hosted AI services (AWS Bedrock, Azure AI Foundry) fall under designated "core platform services" or are exempt, so enterprises signing AI contracts now shouldn't assume any regulatory protection and should negotiate their own exit terms.
- Exit/egress fees are largely already eliminated (AWS and Google waived them in 2024, Data Act bans them from Jan 2027), but the real switching cost — rewriting applications built against provider-specific managed services — remains untouched by any current or near-term rule.
- Separately, Microsoft software licensing terms (e.g., running Windows Server/SQL Server on rival clouds) remain a distinct lock-in mechanism not addressed by the DMA, with the UK regulator pursuing it separately as ordinary competition law.

## Quote

> "proprietary technical features in particular make it difficult for businesses to switch" — European Commission
