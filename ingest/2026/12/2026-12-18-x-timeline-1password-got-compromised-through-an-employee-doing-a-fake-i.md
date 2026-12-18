---
title: '1Password got compromised through an employee doing a fake interview.


  https://t'
source: X (brianmaddenai home timeline)
source_id: x-timeline
source_url: https://x.com/DanielMiessler/status/2133669649023975443
author: '@DanielMiessler'
date_published: '2026-12-17'
date_captured: '2026-12-18'
ingest_method: x
model: claude-sonnet-5
---

# 1Password got compromised through an employee doing a fake interview.

https://t

## Insights

- 1Password's November breach began with a developer completing a "live coding challenge" from a fake recruiter on a personal computer, which carried attacker code — within 5 days this became a stolen GitHub token, attacker code in production, and downloaded customer records.
- Three internal gaps enabled the escalation: a personal-device remote connection could reach a corporate Linux device lacking full security tooling, code could be tagged for deployment without PR review/approval, and unreviewed branch workflows could read repository-level secrets.
- The same lure (fake recruiter → interview → malicious "assignment"/coding test) was one stage of Binance's October incident, which impacted roughly $6.34B in assets.
- Multiple government and security-vendor sources (FBI, GitHub, Microsoft, Unit 42, Elastic, a Japan/US/Australia/Germany joint advisory, QiAnXin) have tracked this "fake job interview" technique since 2022, generally attributing it to North Korea-linked threat actors targeting developers specifically because their machines have privileged reach into source code, build pipelines, and production.
- Standard advice emerging from these sources: treat any recruiter-provided coding test as untrusted code, run it only in a sandbox/VM, and use a device with no connection to company systems.
- 1Password's remediation directly targeted the three named gaps: blocking inbound remote access to corporate devices, phasing out Linux corporate devices, and requiring maintainer-approved release tags with per-job scoped publishing credentials.

## Quote

> This incident began with a fraudulent job interview targeting one of our developers.
