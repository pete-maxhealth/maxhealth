# Premium AI showcase: the Coach and full digest, and the extra AI checks (Pete, 6 Dec 2026)
Pete: the full digest should now take in everything, down to what you eat and when, on top of what it already says; definitely Premium; mock-demo it in a persona, link it to a video as the starring feature. Every extra AI call that free does not have should be shown in the app and explained (e.g. the compare check that asks three AIs), so people see what they are missing.

## 1. What AI calls the app makes today (read from maxhealth.html, 6 Dec)
| Call (function) | What it does | Calls |
|---|---|---|
| _parseWithAI_impl | Turns typed text or a photo into food items | 1 |
| doNutritionImport | Reads a label or pasted nutrition into figures | 1 |
| estimateNutritionViaTripleAI / runMultiAICheck | Asks Claude, Gemini and ChatGPT independently about a food and shows where they agree and the portion spread | 3 |
| callHealthAI (Ask AI, report summaries, mhAiExplain "explain this") | Answers questions about a period or explains a card | 1 each |
| triggerDailyInsight | One short insight on Today | 1 |
| inspectDeviceCSV | Works out the columns of an unknown watch/scale export | 1 |
| runAppHealthCheck | Tests the AI worker (a diagnostic, not a feature) | test |
NOT yet checked: which of these are limited to the starter allowance on free versus open with the user's own key. Before anything says "Premium only" for a call, read the worker's limits (the AI allowance endpoint is still outstanding) so the screen never claims something false.

## 2. The Coach and full digest (roadmap id premium-ai-digest, Premium, planned)
Reads, for the chosen period (standard date range, default 7 days):
- Eating: what and when. First and last meal each day, gaps between meals, late-night eating, fasting windows, carbs/protein/fibre/water against targets, repeated foods, the cupboard and shopping state.
- Body and recovery: weight trend, sleep and sleep regularity, steps and workouts, resting heart rate and HRV, and the device ranking (which source it trusted).
- Everything the user tracks: symptoms, supplements, treatments, notes, routine (usual meal and sleep times).
Gives: a short plain-words week (what went well, what drifted, one pattern between two things, one small thing to try), each finding linked to the screen that shows it. Gaps are named, never guessed. Not medical advice; nothing shared unless the user opts in.
Free keeps the rule-based Simple digest. Premium adds this.

## 3. Mock demo (no live AI in demo mode)
Demo mode blocks the AI worker, so the Coach is shown with a pre-written sample for a demo persona, clearly labelled "Sample coach note" on screen, and the video says so. Build plan: a sample note per persona stored with the persona's sample data, shown in an Insights card ("Coach, Premium") with a locked-look "what this reads" list; tapping the card opens the full sample. In the app for a free user the card is the "see what you are missing" preview: the sample, the list of what it reads, Register interest. No fake data presented as the user's own.

## 4. "See what you are missing" for the extra AI calls
A Premium section in Settings (and a small hint at the point of use) listing each extra AI check, one plain line each, what it does, how many calls it uses, and a sample result: Compare check (3 AIs, 3 calls), Coach and full digest, Explain this on every card, bigger daily allowance. Same card style, show/hide and reorder as neighbours, "?" for longer text, Settings search entry, 8 languages.

## 5. Video
Starring feature: a 45 to 60 second Short, "Your week, read for you" (persona sample note, what it read, one suggestion), then a new segment in the flagship film under Coming soon, moved up to lead the Premium side. Voices as the flagship (Charon free, Kore premium). No price, Register interest only.

## 6. Decided 6 Dec (Pete)
- Name: **Coach**. Pitch: a coach for people who cannot afford a human one, and unlike a generic one it uses all of your own data. Wording rule: never say it replaces a clinician, dietitian or doctor, and no money-saved figure unless a sourced price is shown. Premium (AI cost per call), with a free preview card.
- Still to confirm (my default in brackets): which checks are Premium extras (3-AI compare and Coach Premium; Ask AI and Explain-this stay free) and the allowance figures.

## 6b. Original decision list
1. Name: "Coach" or "Full digest" (or "Coach and full digest").
2. Which AI checks are Premium extras: compare (3 AIs) and Coach are the clear ones; Explain-this and Ask AI stay free on the starter allowance? (my suggestion: yes, keep them free).
3. Allowance figures to show (blocked on the worker's limits endpoint).
4. OK to build the sample card and the Settings "what Premium adds" section next (release v3.10.1621+, targeted tests, not the sweep).
