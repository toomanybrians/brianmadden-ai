---
title: Notes on the AI Forecasting Agenda
source: Forecasting Research Institute
source_id: forecasting-research-institute
source_url: https://forecastingresearch.substack.com/p/notes-on-the-ai-forecasting-agenda
author: Forecasting Research Institute
date_published: '2026-12-08'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# Notes on the AI Forecasting Agenda

## Insights

- Frontier LLMs can handle conditional forecasts well in controlled settings (e.g., weather station pairs), with top models reaching the "noise ceiling" — the best possible score given irreducible uncertainty.
- On real policy questions (AI catastrophe risk), an ensemble of frontier models ranked eight policies almost identically to a panel of human experts (rank correlation 0.95) and differed by only ~0.4 percentage points on average — closer to experts than the general public was.
- In simulated environments with true counterfactuals (a pandemic simulator), the best model tested closed 94% of the gap between an uninformed forecast and the ideal forecast on causal questions; on a real-world RCT-prediction task, the best model closed only ~62% of that gap.
- Models consistently underestimate tail/"regime change" events: in a Civilization-style game simulation and in historical measles outbreak data, outcomes exceeded models' 75th-percentile forecasts 56% of the time instead of the expected 25% — suggesting models underprice rare, discontinuous shifts.
- This tail-risk blind spot is flagged as particularly concerning for forecasting AI progress itself, since the risks policymakers care about (AI-caused catastrophes) are tail events; no evidence of models sandbagging or scheming on AI-progress forecasts was found so far.
- A new benchmark (CruxBench) tests whether models can generate good forecasting "crux" questions by checking how much prediction markets move in response; performance strongly correlates with model capability (r = 0.9) but remains far from saturated even for the best model tested.

## Quote

> AI models underestimate the risk of regime change: they think unlikely events are even less likely than they are.
