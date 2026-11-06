---
title: "Predictions: where I think this goes"
date: 2026-11-06
updated: "2026-11-06"
authority_level: 5
file_type: forecast
tags: ["predictions", "forecast", "2027", "current-thinking"]
staleness_threshold: weeks
description: "Brian's running forecasts for 2027, each with rough odds and where it comes from, plus a scorecard of the 2026 predictions. A living file: updated as evidence moves, never rewritten silently. Forecasts, not positions."
tier: 2
status: not-reviewed-by-human
model: claude-opus-5-5
sources:
- me/developing-thinking.md
- me/published-thinking.md
- me/post-ideas.md
- posts/external/2026-01-07-vmblog-no-ai-bombshells.md
- posts/citrix-blog/2026-07-20-how-to-build-an-ai-strategy-that-survives-the-bubble-pop.md
- posts/citrix-blog/2026-02-19-coding-as-leading-indicator.md
- posts/citrix-blog/2026-04-09-whats-left-for-humans.md
---

# Predictions: where I think this goes

This is a running list of what I expect to happen, with rough odds. The odds are the chance that by December 2027 a reasonable observer would say "yes, that happened." They're gut calibration, not a model. When evidence moves, the entry gets a dated line and the odds change here; nothing is rewritten silently, and a call that resolves gets scored in the table below.

**Status: drafted by AI from the canon, not yet reviewed by Brian.** Nothing in this file is a position until he's read and edited it. That's why it sits at the lowest authority level: these are forecasts, not arguments he has made. The sources it draws on are listed in the frontmatter.

---

## The through-line

Last January I predicted there'd be no AI bombshells in 2026, just reality catching up. For enterprise adoption, that mostly held. 2027 is different. I think we get two bombshells, and neither one is about what AI can do. One is the money: the financing behind the AI build-out is starting to crack. The other is security: AI now finds holes in software faster than companies can patch them. Both push companies to the same place. In 2027, AI has to start paying rent.

---

## How the 2026 predictions held up

My read, to be checked. Scored from the [January 2026 VMblog piece](../posts/external/2026-01-07-vmblog-no-ai-bombshells.md).

| 2026 prediction | How it held |
|---|---|
| 1. AI is a real coworker for a minority, barely present for everyone else | Held. Daily use spread (Wharton: 62% of managers and above use AI daily), but deep, all-day use stayed a small group. |
| 2. Worker-led AI outpaces corporate AI programs | Held in 2026, and it's the one I'm revising. Workers find the value; shared, engineered builds scale it (the knowledge factory, August 2026). |
| 3. "AI skills" becomes a personal performance conversation | Held, then overshot. Companies tied AI usage to performance reviews and are now backing off. |
| 4. "Don't paste sensitive data" is admitted to be no strategy | Held. Visibility and AI gateways became the conversation. |
| 5. Workers juggle several AIs; standardizing on one fails | Held. Even the platform vendors are hedging across model providers. |
| 6. Citizen developers are real but concentrated | Mostly held. Building got much easier; the builders are still a minority. |

---

## 2027: what I expect, with odds

Most likely first. The last column says where each call comes from, so it can be checked and updated.

| # | What I expect | Odds | Where it comes from |
|---|---|---|---|
| 1 | **Defense becomes the AI project with the clearest payoff.** Companies use AI to find and fix their own holes before someone else's AI does. | ~70% | Scratchpad, Sept 30 (agent incidents are security-101 failures, but AI keeps finding holes anyway); the October patch-flood evidence. |
| 2 | **Companies spend less on AI and get more out of it.** Unlimited 2026 budgets become real 2027 budgets, often smaller than last year's actual spend. | ~65% | "Token price is the wrong unit" (Oct 11), which includes my first-hand customer observation; the bubble-pop post. |
| 3 | **The breakout enterprise AI use case is boring: a shared company knowledge base.** Not agents. | ~60% | The knowledge factory; the forward-deployed-engineer money. |
| 4 | **The best model stops winning enterprise deals.** Trust, control, cost and availability beat raw capability. Companies run several models, more of them open-weight or in-house. | ~55% | Post idea "The best AI model is losing enterprise deals"; Thomson Reuters' in-house model, Salesforce's Koa, Harvey running on Kimi K3. |
| 5 | **Companies change how people talk so the AI can listen.** Public channels by default, recorded meetings, dictated notes. People start writing for two audiences: colleagues and the company brain. | ~50% | Oct 11 addition to the knowledge factory (Zapier tracking its public-Slack share, Slack's agents in shared channels). Raises surveillance questions nobody has answered. |
| 6 | **The shared, engineered build overtakes workers' DIY AI.** Not because top-down AI programs got better, but because companies start industrializing what the pioneers proved. | ~50% | The knowledge factory, "I was wrong about how it enters the workplace." Reverses my own 2026 prediction #2. |
| 7 | **Work disappears instead of getting automated.** Status reports, recap emails and coordination meetings just stop existing. | ~40% | *What's left for humans?* ("many tasks won't migrate to AI, they'll simply disappear"); Salesforce's per-task pricing as an accidental waste detector. |
| 8 | **The "AI layoffs" of 2027 are paid for by data centers, not done by agents.** Cuts happen to fund AI spending, and get blamed on AI capability. | ~40% | Microsoft's buyout offer to about 60,000 employees, which outside observers tied to capex; Meta's free cash flow turning negative. Hard to prove, because companies rarely say why they cut. |
| 9 | **Companies quietly retire the human in the loop.** For many workflows, automated policy checks and a second model replace human sign-off, because the human wasn't really checking. | ~35% | The Sept 4 bottleneck note (humans caught a dangerous command 13.6% of the time, an automated check 89%). |
| 10 | **Workers keep their best knowledge out of the company brain.** The harder companies push to capture knowledge, the more some workers keep their real edge in a private AI. | ~35% | The consumerization parallel ("enterprise AI actively extracts worker value"); the knowledge-ownership open question. |
| 11 | **A finished piece of work gets more expensive even as tokens get cheaper.** Reasoning models burn more tokens per job, and the subsidies end. | ~35% | Post idea "Token price is the wrong unit" (prior art: per-task price stopped falling); the bubble-pop post on subsidized prices. |
| 12 | **The laptop becomes the AI server.** A real share of daily AI work runs on local models. | ~20% | The Aug 28 Qwen3.8-on-a-MacBook test; "AI on the endpoint." Probably 2028, not 2027. |
| 13 | **Two different vendors' models check every important piece of work.** | ~20% | Post idea "Run important work through two different models, always." |

**The calls I'd put first.** #2 is counterintuitive and likely, I have first-hand evidence for it from customers, and it absorbs both the bubble point and the ROI point into one claim about how companies actually behave. #3 is the most distinctively mine. #1 is the one most people will underrate. #6 matters because it revises my own 2026 call.

---

## The predictions in more detail

### Companies spend less on AI and get more out of it (#2)

**In one line:** A lot of companies will spend less on AI in 2027 than they did in 2026, and get more out of it.

For the past year, plenty of big companies ran AI with essentially unlimited budgets. Use it everywhere and figure out the value later. Now they have 6 to 12 months of real data. I'm watching customers set real budgets, often smaller than what they actually spent last year.

That's not a retreat. It's what maturity looks like. They've seen which uses pay off and which were science projects.

When the money behind the AI build-out gets tight, that pressure spreads everywhere at once. Pilots that can't show a result get cut. The ones that can get funded. The headlines will say AI spending is slowing, and they'll miss the point. The companies doing this right are spending less per result. They aren't giving up on results.

### The AI that changes companies is a boring shared knowledge base (#3)

**In one line:** The AI that actually changes companies in 2027 will be the most boring thing imaginable: a well-maintained shared knowledge base.

Everyone is watching agents. But agents mostly fail for a boring reason: the information they work from is a mess. The contract says 25,000 users, the telemetry says 22,000, and the CIO said 21,000 in a meeting last week. Point AI at that and you get garbage, and then people blame the model.

The companies that pull ahead in 2027 will be the ones that use AI to build and maintain one governed body of company knowledge. AI drafts it, experts fact-check it, and every other AI use in the company runs on top of it. Content management has been a dream for thirty years. It always died because no human wanted to maintain it. AI doesn't get bored.

### How AI gets used at work shifts

**In one line:** 2027 is the year the AI pilot dies. "Science project" becomes an insult.

Three shifts.

**The pilot dies.** Companies have spent two years kicking AI ideas around. In 2027 the money gets tight and the CFO starts asking what it all produced. Every AI project will need an owner, a budget and a result you can actually prove. The best CIOs already have explicit rules for when to kill a pilot.

**The hard parts start to just work.** In 2026, getting real value out of AI took an engineering mindset. You had to set up memory, write skills, connect your tools and keep tuning all of it. Maybe a few percent of workers had the patience for that. In 2027 the tools do most of it for you. The harness around the model (the memory, the connections and the guardrails) is improving faster than the models themselves. That's what brings everyone else along.

**AI goes from personal to shared.** The unit of adoption moves from the person to the team. Instead of everyone building their own setup, a department builds one shared brain and people plug into it with a specific role.

Underneath all three, companies stop counting tokens and start pricing finished work. The question changes from "how much AI did we use?" to "what did a finished, trustworthy piece of work cost us?"

**Revising a 2026 call (#6).** Last year I said worker-led AI would keep outpacing corporate AI programs. It did. In 2027 I think that flips. Not because top-down AI initiatives got better, but because companies finally start industrializing what their pioneers proved.

### What breaks when a company has a shared brain

**In one line:** Companies that build a shared AI brain will find their bottleneck was never information. It was decisions.

The biggest assumption that breaks is that coordination is expensive.

Think about how much of a company exists just to move information around. The org chart, the layers of management, the weekly status meeting, the report that summarizes three other reports. All of it is there because getting the right information to the right person is slow and costly. A shared company brain makes "what do we know, where does this stand, and who decided it and why?" almost free to answer.

What it doesn't make free is thinking. People still absorb information, weigh it and decide at human speed. AI hasn't changed that part. So companies that build shared brains in 2027 will find their real bottleneck was never information. It was decisions, and who's allowed to make them.

The second assumption to break is that your company has one version of the truth. It never did. Humans quietly reconcile conflicting numbers and stories all day. A shared brain drags them into the open. The first thing most companies will learn from building one is how much they disagree with themselves.

A third is knowledge as job security. Everyone knows the person who's indispensable because they know where everything is. When the company brain knows too, that person loses their edge, and some of them will fight it.

One analogy, new and not yet in the canon: Ronald Coase won a Nobel for explaining why companies exist at all, because coordinating inside a firm is cheaper than coordinating through the market. If AI makes coordination cheap everywhere, the shape of the firm changes. That's a bigger story than productivity.

### What knowledge work looks like by the end of 2027

**In one line:** By the end of 2027, almost nobody will write the first draft of anything. The new core skill is the one we've trained least: judging work you didn't do.

The first draft. By the end of 2027, in companies that have their knowledge in order, almost nobody will write the first version of anything. The first draft of the report, the analysis, the customer response or the project plan will come from AI that already knows how the company works. The human job becomes the second draft: what's right, what's missing and what's actually true.

What drives it isn't smarter models. It's better harnesses, which let people who aren't engineers hand off real work. And it's company knowledge organized well enough that the AI's first draft reflects how the business actually runs instead of generic median slop.

The catch is that reviewing is a different skill from producing, and most people are bad at it. When AI hands you an 85% answer, you tend to accept it instead of pushing for 95%.

In early 2026 I wrote that knowledge work 18 months out would look like coding did then: humans directing, AI producing, and verification as the unsolved problem. That puts the deadline at August 2027. I'm sticking with it.

### What stays valuable for humans

**In one line:** AI is getting very good at knowing what a company does. It still can't tell you why. That's where human value concentrates.

Three things.

**Why.** AI is getting very good at capturing what a company does: the processes, the products, the numbers. What it can't work out on its own is why. Why was this built this way? What trade-off did we make? What did we try that failed? That reasoning lives in people's heads, and it's the first thing to go when someone leaves. The most valuable experts will stop documenting what things do and start acting like investigative journalists, capturing intent before it's lost.

**Which truth wins.** Companies are full of facts that are each true and still conflict. Someone has to decide which one applies here and own that call. AI can lay out the options. It can't be accountable for the choice.

**Doing some of the work yourself.** This one's counterintuitive. The judgment you need to check AI's work comes from having done that work. Early research on AI-assisted professionals found that senior people kept their gains when the tool was taken away, while junior people's gains vanished. If AI does all the junior work, where do the senior people of 2035 come from? Smart companies will have people do some of it the hard way, on purpose.

### Under the radar: the cost of defending against AI (#1)

**In one line:** Everyone's tracking what AI costs. Almost nobody is tracking what it costs to defend against it.

Everyone tracks what AI costs in tokens and licenses. Almost nobody tracks what it costs to defend against it, and that bill is about to get big.

AI models now find serious holes in decades-old software in days. That work used to take expert teams months. In the long run that's good news for defenders. In the short run it means a flood of patches. The gap between a fix being published and attackers exploiting it keeps shrinking, and AI can read a patch and work out the hole it fixes. Bank of America reportedly brought in around 1,000 contractors to patch flaws an AI model found in old bank and vendor code, and those people don't show up in its headcount numbers.

I think we're in for a rough 12 to 18 months where every week seems to bring a new crisis. Two things follow. A lot of the productivity savings companies are counting on will quietly get spent on defense. And old software you can't patch fast enough becomes a liability. If you can't fix it at machine speed, you have to contain it.

Other things flying under the radar:

- **Human-in-the-loop is mostly theater (#9).** In one test, people reviewing an agent's actions rejected a dangerous command 13.6% of the time; an automated policy check caught it 89% of the time. The confirmation prompt isn't the control. It's the gap.
- **The model you depend on can be taken away.** Frontier models are being gated on national-security grounds, hosting providers are shortening support for some open-weight models, and a financing shakeout could change who serves what. Availability, not price, is the real risk.
- **Agents are showing up with identities nobody at your company issued.** Consumer agents now come with their own email addresses, phone numbers and spending authority. Some banks are already blocking them from customer accounts.

---

## Claims to verify before leaning on them

Several supporting facts come from secondhand reports or AI-filed notes rather than primary sources:

- Bank of America's roughly 1,000 contractors (a fintech newsletter, not a primary source).
- 13.6% vs 89% (in [developing-thinking.md](developing-thinking.md), Aug 24); find the underlying study.
- The patent-lawyer study on senior vs junior gains (an AI-filed Oct 11 addition).
- Gartner's 13% of CIOs and the "stopping rules" finding (WSJ CIO Journal, Oct 21).
- "AI can read a patch and work out the hole it fixes": widely discussed, but find a citable example. The shrinking time-to-exploit is well documented; AI's causal share isn't (Daniel Miessler's vulnerabilitydata.io makes exactly this point), so "AI is making it worse" is safer than "AI caused it."

## Open for review

- Whether to put #6 (shared builds overtake DIY) on the record. It revises my own 2026 prediction #2.
- Whether to name the bubble explicitly, or keep it as "when the money gets tight." The enterprise second-order effects are my beat; macro calls aren't.
- The Coase analogy is new and not yet in the canon. Keep it or drop it?

---

## Update log

Newest first. Each line says what moved and why, with the date.

- **2026-11-06.** Created as a standing file from the November 2 working draft, restructured around odds and a scorecard so it can be updated as evidence arrives. Nothing reviewed yet. The Weekly Wrap Up now checks this file each time against the week's evidence.

---

## Sources

Canon: the files in the frontmatter, especially [developing-thinking.md](developing-thinking.md) (Right now; the knowledge factory; the net-new layer; "token price is the wrong unit"; the Sept 4 bottleneck note; the Scratchpad entries of Sept 30) and [post-ideas.md](post-ideas.md).

Recent reading (ingest notes, October 2026; the notes get pruned, so these are the original links):

- Azeem Azhar, [The internet's Wuhan moment](https://www.exponentialview.co/p/the-internets-wuhan-moment), Exponential View
- Joel de la Garza, [Patch or Die](https://www.a16z.news/p/patch-or-die), a16z
- Ethan Mollick on the rate of patches, [X](https://x.com/emollick/status/2112918582598459644)
- Linas Beliūnas on Bank of America's defense costs, [Linas's Newsletter](https://linas.substack.com/p/fintechpulse1140)
- Daniel Miessler on what the data does and doesn't show about AI and security, [X](https://x.com/DanielMiessler/status/2113185640007307695)
- Peter H. Diamandis, [The AI Selloff Is a Debt Story](https://metatrends.substack.com/p/the-ai-selloff-is-a-debt-story), Metatrends
- Josiah Waters on Meta's financing, [Substack](https://josiahwaters.substack.com/p/the-ai-bubble-is-collapsing-meta)
- Citrix on X, [What happens to your AI strategy if the AI bubble pops?](https://x.com/citrix/status/2114017577521340763)
- The Deep View, [Enterprise AI's ROI problem is its metrics](https://archive.thedeepview.com/p/enterprise-ai-s-roi-problem-is-its-metrics) (Wharton/GBK Collective)
- The Deep View, [Gartner's AI predictions address the control gap](https://archive.thedeepview.com/p/gartner-s-ai-predictions-address-the-control-gap)
- Gary Marcus, [It remains very difficult to find measurable financial impacts](https://garymarcus.substack.com/p/it-remains-very-difficult-to-find)
- Nate, [10 hours saved by AI don't become 10 useful hours](https://natesnewsletter.substack.com/p/saas-pricing-ai-roi)
- a16z, [Charts of the Week: Job FUD Fades](https://www.a16z.news/p/charts-of-the-week-job-fud-fades)
- WSJ CIO Journal, The Morning Download, Oct 21, 2026 (Gartner CIO survey; email newsletter, no public link)
