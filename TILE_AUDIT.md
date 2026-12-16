# Tile audit

103 tiles in the search registry. Candidates are ranked by shared label words, then shared keywords. A candidate is a question, not a verdict: merge, show in the same tile, link, or leave (say why).

## Tiles by place

### today
- dash: Badges (Today) (`dash-badges`)
- dash: Calories & macros (Today) (`dash-macros`)
- dash: Dashboard Guides (`dash-guides`)
- dash: Drinks (Today) (`dash-drinks`)
- dash: How Are You Today? (Symptoms) (`dash-symptoms`)
- dash: Macro Advice (`dash-macroadvice`)
- dash: Nutrients (Today) (`dash-fibre`)
- dash: Treatment Sessions Today (`dash-treatment`)
- move: Body Composition (Move) (`move-bodycomp-wrap`)
- move: Daily Steps (Today) (`dash-steps`)
- move: Exercise over time (Move) (`move-exercise-wrap`)
- move: Exercise today (Move) (`dash-activity`)
- move: Resistance (Today) (`dash-strength-list`)
- move: Weather and my exercise (Move) (`dash-weather`)
- move: What if (Move) (`dash-plan`)
- move: Workouts (Move) (`move-workouts-wrap`)
- move: Your Journey (Move) (`move-journey-wrap`)

### log
- foods: What next? Meal idea, Balance macros, Snacks (Log) (`log-treat`)
- library: Ingredients (`lib-ingredients`)
- library: Library A-Z (`lib-az`)
- library: Recipes (`lib-recipes`)
- log: Today's Log (`log-today`)
- shop: Shopping list (`shop-list`)

### insights
- reports: Activity Credit Balance (Reports) (`activitycredit`)
- reports: Ask AI (Reports) (`rpt-askai`)
- reports: Fasting & when you eat (Reports) (`rpt-fasting`)
- reports: Insights & what moves what (Reports) (`rpt-insights-box`)
- reports: Make a report to hand to someone (Export & Share) (`rpt-export`)
- reports: Monthly Summary (Reports) (`rpt-gbm`)
- reports: Nutrient cover (Reports) (`rpt-nutrients`)
- reports: Period Analysis Summary (`rpt-summary`)
- reports: Query Builder (in Ask about this period) (`rpt-askai`)
- reports: Research Digest & Trial Watch (Reports) (`rpt-research`)
- reports: Sleep & Ketosis (`rpt-sleepketo`)
- reports: Treatment Analysis & Sessions (Reports) (`rpt-treatment`)
- reports: Weight vs Protocol (`rpt-weightproto`)
- stats: Statistics: charts from your saved queries (`stats-top`)
- trends: Coach, Premium preview (Trends) (`trends-coach`)
- trends: Compare Metrics (Trends) (`trends-compare-metrics`)
- trends: Compare Two Periods (Trends) (`trends-periodcmp`)
- trends: Patterns & routine (Trends) (`trends-patterns`)
- trends: This week at a glance (Trends) (`trends-digest`)
- trends: Weekly alcohol (Trends) (`trends-alcohol`)
- trends: Weekly workouts (Trends) (`trends-workouts`)
- trends: Wellness Balance (`trends-wellness`)

### settings

## Candidate overlaps (same tab first)

- **Manual Entry Log** (/manage) ↔ **Manual Entry** (/import): same tab, label words 2, similarity 0.39; shared: entry, hrv, manual, sleep, spo2, steps, weight
- **🌙 Rollover Debug Log** (/manage) ↔ **🔍 Log Mutation Debug** (/manage): same tab, label words 2, similarity 0.33; shared: debug, log, troubleshooting
- **Treatment Analysis & Sessions (Reports)** (insights/reports) ↔ **Treatment Sessions Today** (today/dash): ACROSS tabs, label words 2, similarity 0.28; shared: massage, pemf, physio, sessions, treatment
- **Exercise today (Move)** (today/move) ↔ **Exercise over time (Move)** (today/move): same tab, label words 2, similarity 0.26; shared: effort, exercise, move, resistance, time
- **Weather and my exercise (Move)** (today/move) ↔ **Exercise today (Move)** (today/move): same tab, label words 2, similarity 0.24; shared: cycling, exercise, move, running, time, walking
- **Weekly alcohol (Trends)** (insights/trends) ↔ **Weekly workouts (Trends)** (insights/trends): same tab, label words 2, similarity 0.19; shared: bar, card, chart, trend, trends, weekly
- **Weather and my exercise (Move)** (today/move) ↔ **Exercise over time (Move)** (today/move): same tab, label words 2, similarity 0.12; shared: exercise, move, time
- **Compare Metrics (Trends)** (insights/trends) ↔ **Compare Two Periods (Trends)** (insights/trends): same tab, label words 2, similarity 0.1; shared: compare, trends, weight
- **Preview Premium Max (testing) and Hey Max listening** (/manage) ↔ **Coach, Premium preview (Trends)** (insights/trends): ACROSS tabs, label words 2, similarity 0.09; shared: premium, preview
- **Log chips: show or hide What next? and Saved prompts** (/manage) ↔ **What next? Meal idea, Balance macros, Snacks (Log)** (log/foods): ACROSS tabs, label words 2, similarity 0.07; shared: log, next
- **Sync Wearable Data** (/import) ↔ **Add New Device / Data Source** (/import): same tab, label words 1, similarity 0.69; shared: amazfit, android, connect, data, garmin, health, ringconn, withings
- **Treatment Tracking** (/manage) ↔ **Treatment Sessions Today** (today/dash): ACROSS tabs, label words 1, similarity 0.5; shared: massage, pemf, physio, session, treatment
- **Device Precedence (which wearable wins)** (/manage) ↔ **Sync Wearable Data** (/import): same tab, label words 1, similarity 0.4; shared: amazfit, garmin, ringconn, wearable, withings, zepp
- **Device Precedence (which wearable wins)** (/manage) ↔ **Add New Device / Data Source** (/import): same tab, label words 1, similarity 0.4; shared: amazfit, device, garmin, ringconn, withings, zepp
- **This week at a glance (summary on Insights)** (/manage) ↔ **This week at a glance (Trends)** (insights/trends): ACROSS tabs, label words 1, similarity 0.35; shared: changed, details, digest, glance, simple, summary
- **🔍 Log Mutation Debug** (/manage) ↔ **💾 Save Debug Trace** (/manage): same tab, label words 1, similarity 0.33; shared: debug, save, troubleshooting
- **⚖️ Body Comp Debug** (/manage) ↔ **Body Composition (Move)** (today/move): ACROSS tabs, label words 1, similarity 0.31; shared: body, bone, composition, fat, muscle
- **Workouts (Move)** (today/move) ↔ **Weekly workouts (Trends)** (insights/trends): ACROSS tabs, label words 1, similarity 0.3; shared: connect, cycle, health, move, run, sessions, swim, watch
- **💗 Wellness Score Debug** (/manage) ↔ **Wellness Balance** (insights/trends): ACROSS tabs, label words 1, similarity 0.29; shared: activity, score, vitals, wellness
- **🌙 Rollover Debug Log** (/manage) ↔ **💾 Save Debug Trace** (/manage): same tab, label words 1, similarity 0.25; shared: debug, troubleshooting
- **Badges (Today)** (today/dash) ↔ **Badges: switch on or off** (/manage): ACROSS tabs, label words 1, similarity 0.25; shared: achievements, badges, motivation, streak
- **Copy Diagnostics for Claude** (/manage) ↔ **Health Check / Diagnostics** (/manage): same tab, label words 1, similarity 0.23; shared: debug, diagnostics, troubleshooting
- **Fasting** (/manage) ↔ **Fasting & when you eat (Reports)** (insights/reports): ACROSS tabs, label words 1, similarity 0.22; shared: eating, fast, fasting, intermittent, meal, overnight, timing, window
- **Treatment Tracking** (/manage) ↔ **Treatment Analysis & Sessions (Reports)** (insights/reports): ACROSS tabs, label words 1, similarity 0.22; shared: massage, pemf, physio, treatment
- **🌙 Rollover Debug Log** (/manage) ↔ **JS Error Log** (/manage): same tab, label words 1, similarity 0.22; shared: log, troubleshooting
- **🌙 Rollover Debug Log** (/manage) ↔ **Label Read Log** (/manage): same tab, label words 1, similarity 0.22; shared: debug, log
- **Exercise today (Move)** (today/move) ↔ **Resistance (Today)** (today/move): same tab, label words 1, similarity 0.2; shared: exercise, resistance, today
- **Resistance (Today)** (today/move) ↔ **Today's Log** (log/log): ACROSS tabs, label words 1, similarity 0.2; shared: log, today
- **This week at a glance (Trends)** (insights/trends) ↔ **Patterns & routine (Trends)** (insights/trends): same tab, label words 1, similarity 0.2; shared: early, sleep, steps, trends, warning
- **Exercise over time (Move)** (today/move) ↔ **Your Journey (Move)** (today/move): same tab, label words 1, similarity 0.19; shared: move, over, time
- **🔍 Log Mutation Debug** (/manage) ↔ **JS Error Log** (/manage): same tab, label words 1, similarity 0.18; shared: log, troubleshooting
- **🔍 Log Mutation Debug** (/manage) ↔ **Label Read Log** (/manage): same tab, label words 1, similarity 0.18; shared: debug, log
- **Resistance (Today)** (today/move) ↔ **Treatment Sessions Today** (today/dash): same tab, label words 1, similarity 0.18; shared: log, today
- **Symptom Tracking** (/manage) ↔ **How Are You Today? (Symptoms)** (today/dash): ACROSS tabs, label words 0, similarity 0.36; shared: energy, mood, symptom, today
- **Drinks (Today)** (today/dash) ↔ **Weekly alcohol (Trends)** (insights/trends): ACROSS tabs, label words 0, similarity 0.31; shared: alcohol, beer, drink, drinks, lager, spirits, units, wine
- **Copy Diagnostics for Claude** (/manage) ↔ **💾 Save Debug Trace** (/manage): same tab, label words 0, similarity 0.3; shared: debug, trace, troubleshooting
- **Nutrient cover (Reports)** (insights/reports) ↔ **Nutrients (Today)** (today/dash): ACROSS tabs, label words 0, similarity 0.3; shared: fibre, iron, magnesium, micronutrients, minerals, omega, potassium, salt
- **Manual Entry** (/import) ↔ **Wearable History** (/import): same tab, label words 0, similarity 0.28; shared: heart, rate, sleep, steps, weight
- **Manual Entry Log** (/manage) ↔ **Wearable History** (/import): same tab, label words 0, similarity 0.25; shared: history, sleep, steps, weight
- **Missing Data & Coverage** (/import) ↔ **Wearable History** (/import): same tab, label words 0, similarity 0.25; shared: heart, history, rate, sleep, steps
- **Pinch zoom** (/manage) ↔ **Screen check** (/manage): same tab, label words 0, similarity 0.21; shared: fit, screen, size, text, zoom
- **Statistics: charts from your saved queries** (insights/stats) ↔ **Query Builder (in Ask about this period)** (insights/reports): same tab, label words 0, similarity 0.21; shared: above, below, queries, query, saved
- **🌙 Rollover Debug Log** (/manage) ↔ **Copy Diagnostics for Claude** (/manage): same tab, label words 0, similarity 0.18; shared: debug, troubleshooting
- **🌙 Rollover Debug Log** (/manage) ↔ **Health Check / Diagnostics** (/manage): same tab, label words 0, similarity 0.18; shared: debug, troubleshooting
- **💾 Save Debug Trace** (/manage) ↔ **Health Check / Diagnostics** (/manage): same tab, label words 0, similarity 0.18; shared: debug, troubleshooting
- **What if (Move)** (today/move) ↔ **Resistance (Today)** (today/move): same tab, label words 0, similarity 0.18; shared: exercise, log

## On screen but not findable in search

- today/dash: 2 titles; not matched: TODAY'S LOG 0 ENTRIES   👁; GUIDES & DOCS   👁
- today/move: 9 titles; not matched: 🏋️ SESSIONS & ROUTINES; Nothing logged yet. Tap to open.
- today/supplements: 0 titles
- log/log: 0 titles
- log/library: 4 titles; not matched: Library Tools; 📋 Ingredients (188)
- log/shop: 0 titles
- log/hist: 0 titles
- insights/trends: 9 titles; not matched: ACTIVITY & VITALS    👁; MEALS — BY CALORIE CONTRIBUTION    👁; 🧭 Coach (Premium, coming soon)      👁
- insights/stats: 3 titles; not matched: 🍽 FOOD (2); ⚖ BODY & WELLBEING (1)
- insights/reports: 14 titles; not matched: Date Range; Ask about this period ✨ Ask AI · Full Summary      👁; QUESTIONS (BUILD YOUR OWN FROM YOUR DATA)
- settings/customise: 2 titles
- settings/manage: 30 titles; not matched: ⚠ What changing these numbers actually does; 📐 Formulas & Technical Reference      👁; Carer & Clinician      👁; Supplements   Clear all + Add    👁; Symptom Tracking   Clear all + Add    👁; Treatment Tracking   Clear all + Add    👁; 🩸 Lab Results   + Log Panel    👁; ⚠ Advanced — Troubleshooting Tools
- settings/import: 10 titles; not matched: RUN A DEVICE BY HAND (ADVANCED)
