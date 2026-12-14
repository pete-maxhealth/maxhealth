# Audit A1: every place the app gives advice, analysis or answers (14 Dec 2026)
Private note (not for the public repo or the app). The "Free allowance" column is inferred (confirmed only for Timing advice, whose code says starter allowance); check each before quoting it. Method: rendered the app at 390 px in the Alex demo and crawled every tab and subtab for tiles, then traced every function that calls the AI (`callHealthAI`). Not checked: the Log tab and Today tiles by eye one by one, and what each AI box actually answers with a live key (AI is stubbed in tests). "Computed" means worked out on the phone from your own logs, no AI.

| # | Where | What it is | Computed or AI | Free or Premium | Overlaps with |
|---|-------|-----------|----------------|-----------------|---------------|
| 1 | Max sheet (round mic) | Phrase router: opens screens, logs, shopping, reads numbers, averages | Computed | Free | 4, 6, 11 (reads the same numbers) |
| 2 | Max sheet, Premium | Conversation with stacked follow-ups (`mhMaxConverse`), saved prompts (`mhMaxSavePromptRun`) | AI | Premium (coming) | 4, 5, 12 |
| 3 | Today: "Get a suggestion" (`attemptSuggest`) | What to eat to hit today's macros | AI | Free allowance | 1 (what do I still need today), Log next-meal ideas |
| 4 | Insights > Reports: "Ask about this period" (`askReportsAI`) incl. Full Summary | Free question or full summary over the chosen dates | AI | Free allowance | 2, 5, 7, 12 |
| 5 | Same box: Query Builder + Run query | Build a question from your data (metric, group, filter) | Computed | Free | 2, 12, Statistics (same numbers) |
| 6 | Insights > Trends: This week at a glance (`renderDigestCard`) | Week summary lines | Computed | Free | 1, 8, Settings tile of the same name |
| 7 | Insights > Trends: Patterns & routine | Your usual, early warnings, what goes with what | Computed | Free | 8, 9 |
| 8 | Insights > Reports: Insights & what moves what | Correlations between food, sleep, weight | Computed | Free | 7, 9 |
| 9 | Insights > Trends: Compare Two Periods + "Ask AI to read this comparison" (`mhPcmpAI`) | Side-by-side periods, optional AI read | Computed + AI | Free allowance | 4, 8, Compare Metrics chart |
| 10 | Insights > Statistics: Explain on each group (`mhAiExplain`) | AI explains the chosen statistics | AI | Free allowance | 4, 9 |
| 11 | Insights > Trends: Coach (`mhCoachRun`) | Longer coaching read over 7 or 28 days | AI | Premium (coming) | 4, 12, Reports "Write it for my coach" |
| 12 | Insights > Reports: Fasting & when you eat, Timing advice (`mhTimingCoach`) | Meal timing advice, with "Write it for my coach" | AI | Free allowance | 11, 4 |
| 13 | Insights > Reports: Monthly Summary (`generateGBMSummary`), "For you: your own AI read" (`generateAIBrief`) | Month summary for a condition, and a personal read | AI | Free allowance | 4, 11 |
| 14 | Insights > Reports: Make a report to hand to someone (`generateOncologyAINarrative`) | Clinician-style narrative | AI | Free allowance | 13 |
| 15 | Insights > Reports: Research Digest | Saved research and trial watch | AI (trial watch) | Free allowance | none (distinct, keep) |
| 16 | Settings: This week at a glance | Settings for #6 | Settings | Free | 6 |
| 17 | Settings: AI Provider | Which AI answers all of the above | Settings | Free | all AI rows |

## What this shows
- **Six different "ask an AI about my data" doors** (2, 4, 9, 10, 11, 12) plus two summaries (13, 14). A user cannot tell which to use. Seven of them end in the same text box and the same AI call.
- **Three "what goes with what" tiles** (7, 8, 9) show overlapping findings from the same logs.
- **Same name twice**: "This week at a glance" is both a Trends card and a Settings card (settings for it); fine, but confusing in search.
- **Free vs Premium is blurred**: the Coach (11) and Premium Max (2) are Premium, but 4, 9, 10, 12, 13 are free allowance and do very similar jobs.

## Proposal (to talk through, nothing built)
1. Keep as separate, computed, free: 6, 7, 8, 5 (they are numbers, not conversations).
2. One door for anything conversational: Ask Max (2 for Premium, 1 for free phrases). Ask AI (4), Explain (10), "read this comparison" (9) become shortcuts that open Ask Max with the question and data already filled in, so the user sees one place and the same history.
3. Reports keep their jobs that produce a document for someone else (13, 14, Make a report), but built from the same prompt library as Ask Max so saved prompts, charts and reports share one list.
4. Coach (11) and Timing advice (12) become named prompts in that library, not separate tiles.
5. Decide free allowance vs Premium once, at the door, not per tile.
Risk: moving things breaks muscle memory and the many "?" video links. Each move needs the shortcut kept for a release and the videos updated.
