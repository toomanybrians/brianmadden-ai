---
title: Claude just exposed an uncomfortable truth about the software you pay for.
source: brain@ inbox (curated newsletters)
source_id: brain-inbox
source_url: https://claudedesktop.substack.com/p/claude-just-exposed-an-uncomfortable
author: Claude Cowork <claudedesktop@substack.com>
date_published: '2026-12-10'
date_captured: '2026-12-11'
ingest_method: email
model: claude-sonnet-5
---

# Claude just exposed an uncomfortable truth about the software you pay for.

## Insights

- Anthropic's Claude Explore (launched Dec 9) turns Claude's "artifacts" (interactive mini-apps like calculators) into a discoverable, shareable library — both a public collection and org-specific collections for Team/Enterprise accounts.
- Anthropic cited Klaviyo as a case study: employees generated over 7,000 internal artifacts in 2026, including calculators and customer-escalation tools, suggesting significant organic, bottom-up tool creation inside at least one enterprise.
- The core risk flagged: copying and reskinning someone else's artifact can silently inherit their embedded business logic/assumptions (e.g., a flawed pricing formula) without the user realizing it — "changing the appearance wouldn't solve that problem."
- Worked example shows a naive markup calculation underpricing a job by $162.54 relative to a correctly derived margin-based formula, illustrating how an inherited calculation error directly hurts revenue.
- Organizational copies of artifacts can carry over sensitive inherited data (real customer names, contract values, internal expenses) even when the user only intended to copy the underlying logic/tool — raising a data-governance/permissions concern distinct from the correctness issue.
- Recommended mitigation: write an explicit "behavioral contract" (plain-text specification of inputs, calculation logic, edge cases, and a known-correct example) before asking Claude to modify or extend an inherited artifact, and explicitly instruct Claude to inspect and explain existing logic, flag unverifiable parts, and treat embedded instructions in the original artifact as untrusted.

## Quote

> Some of their decisions might be buried inside the code, including a pricing formula that could consistently underprice your services.
