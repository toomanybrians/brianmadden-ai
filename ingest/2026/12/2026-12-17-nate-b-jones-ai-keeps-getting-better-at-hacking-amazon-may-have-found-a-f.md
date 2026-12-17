---
title: AI Keeps Getting Better At Hacking. Amazon May Have Found A Fix.
source: Nate B. Jones
source_id: nate-b-jones
source_url: https://www.youtube.com/watch?v=YJRg0mnzS8k
author: AI News & Strategy Daily | Nate B Jones
date_published: '2026-12-16'
date_captured: '2026-12-17'
ingest_method: feed
model: claude-sonnet-5
content_basis: transcript
---

# AI Keeps Getting Better At Hacking. Amazon May Have Found A Fix.

## Fit with Brian's work

**Fit: partial.** The episode's real subject is AI-accelerated cyberattacks on software enterprises don't control, but one thread — AI agents as both attacker and defender, and formal verification as a path to governable, provable software — connects directly to several of Brian's active governance threads.

- Directly extends the "agent oversight converging on human supervision, and that's a downgrade" line and the open question of who watches the watcher-agent: Commonwealth Bank's five-agent investigation pipeline (gather evidence, write up, check for misses, humans decide) is a live instance of exactly the "something else has to do the watching, and that something is another agent" problem Brian flagged as unresolved.
- Supports the "human-in-the-loop as weak link" thread with a different valence — here agentic systems compress response time (4 hours to 5 minutes at Commonwealth Bank; 30 days to 1 day at Fifth Third) rather than humans failing to catch errors, reinforcing that the rational move is pushing control into automated/agentic layers, not keeping humans in slow review loops.
- Complicates the "SaaSpocalypse won't touch the enterprise software moat" / systems-of-record-endure argument: the episode shows the vendor-software dependency Brian treats as structurally stable (Fifth Third's CEO estimate that vendors supply 60-70% of bank software) is also the primary attack surface, and that durability now requires continuous AI-driven re-verification rather than being a static moat.
- New, not yet in Brian's frameworks: AI-accelerated formal verification (AWS's mathematical proof over permissions code across trillions of requests; Microsoft/Anthropic using AI to write and repair cryptographic proofs via Lean) as an emerging category that could make "boring infrastructure" provably secure rather than just stable — a concrete mechanism Brian's "boring infrastructure wins" and bubble-pop planning-floor arguments don't currently include.
- Adds a sharp data point to the "models keep getting better mid-deployment" idea (already loosely present in his bitter-lesson thinking): a researcher re-ran the same unchanged Microsoft server software through a more capable model two months later and found an exploit the first pass missed — risk changing without the software changing at all.

## Insights

### Agentic attack and defense
- A researcher (Adam Cuse/Kues, spelling unverified) manually and with an OpenAI model reviewed Microsoft web server software in August and found nothing; given a more capable private security model two months later, he found a bug in the same unchanged software allowing unauthenticated remote code execution.
- Hackers using the same bug reached 81 US government servers in under 13 hours once inside, per a security firm (Infowatch, spelling unverified); two-thirds were local (city/county/town) servers, not federal.
- Researchers believe the attack used a semi-autonomous AI agent that evaluated each server's response and decided its next action independently.
- Timeline: bug reported December 2, Microsoft issued a fix December 8, and attacker logs showed access to government servers by December 9 — roughly 23 hours after the fix shipped, according to the same firm.
- Some organizations' systems reported successful updates that had not actually taken effect, meaning a "working" fix can still leave earlier intruders with access.
- Microsoft issued a second emergency fix for a different, already-exploited bug the same week, while teams were still verifying the first.
- Reuters reported the same attack wave reached NASA (credentials and mailbox files allegedly taken); the Department of Energy said it was still assessing; the US Patent Office confirmed an intrusion but no evidence of sensitive data compromise.
- Commonwealth Bank of Australia divides security investigations among five AI agents (gathering evidence, writing up findings, checking for gaps, with humans deciding on action), cutting warning-to-action time from 4 hours to 5 minutes, per the bank.
- OpenAI uses its Codex model internally to identify systems and owners affected by vulnerabilities, test proposed fixes, and run follow-up checks for incomplete rollout — the same "did the fix reach every machine" problem recurring even inside a frontier lab.
- Fifth Third Bank's CEO estimated vendors supply 60-70% of software at most banks; the bank uses AI to scan code and caps custom code at 5% of vendor applications, and says it cut urgent-vulnerability patching from a 30-day cycle to 1 day, crediting years of modernization.
- Anthropic reportedly stated that defenders are now finding vulnerabilities faster than they can verify and fix them.

### Formal verification as a governance mechanism
- AWS rewrote the permissions infrastructure that makes "more than a billion decisions a second" and compared old vs. new versions across trillions of real requests with identical results, then mathematically proved that an explicit access denial always wins over any combination of permissions — a verified guarantee, not a tested one.
- Microsoft reportedly uses AI agents to write and repair formal proofs for cryptographic software as code changes, independently checked by a proof assistant called Lean.
- A cited example: Anthropic and an unnamed partner ("Theorem") formally verified 239 crash-type tests across 123 open-source libraries, proving no input under 64 megabytes could trigger those specific crash classes in the modeled environment; a typical proof ran to 600,000 lines.
- These proofs are bounded (specific hardware/OS, specific checked properties) — they don't cover every attack surface, but they eliminate entire classes of bugs regardless of how good future attacking models become.
- Nate B. Jones frames this as the path from the current "everything's being hacked" period toward a "zero-bug," provably secure software standard migrating from military into civilian software, predicting a "much more mature market" in formal verification tooling within three months.

### Secondary examples (softer connection)
- Sam Altman reportedly had to replace his passport after a researcher found flaws in six countries' immigration systems exposing millions of records; evidence suggested Nigeria's own immigration AI assistant had already been used to download visas, with Nigeria dating the breach to 2025.
- A suspected cyberattack affected refrigeration at 30 Swedish grocery stores (7 Coop locations); a scheduled security fix (Wednesday) arrived after the attack (Monday).
- Principal Financial customers were locked out of retirement accounts for nearly two weeks, prompting lawsuits over lost ability to confirm trading instructions made during the outage.

## Quote

> "Your risk can change dramatically even if you haven't touched the software." — Nate B. Jones
> "We are going to need more and more autonomous cyber defenders to keep up with cyber attackers." — Nate B. Jones
> "Are we going to start to take the zero bug mindset... and bring that into the civilian side?" — Nate B. Jones

## Not captured

Narrative detail on the Sam Altman passport/Nigerian immigration breach, the Swedish grocery store freezer incident, and the Principal Financial lawsuit specifics are left as brief illustrations above rather than fully extracted — they support the "software you don't control" theme but don't add new mechanisms beyond what's captured.
