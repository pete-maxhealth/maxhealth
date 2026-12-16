# Video coverage audit (2 Dec 2026)

Why: Pete (2 Dec) says the full tour "is nowhere near full", the "what's new" video repeats it, and the tour's tune is too loud. His examples (paste from history, send by QR vs by code, voice, several items at once, recipes actually cooked, shopping, My cupboards, Settings, starter packs, AI full report, prompt and query library) were "only examples, there's loads more".

How this was made: tour chapters come from the live description of tour4 (24 chapters); clips come from tools/video/c_*.py (50 scripts); app areas come from TILE_AUDIT.md (87 tiles) and the user guide. It is a paper audit of scripts and chapter lists. No video was watched or listened to.

## A. Clips that already exist but are NOT in the full tour (27)
Logging: copy_meal (copy from History, paste into Today), photo_words, swap_ingredient, receipts, fill_gaps
Kitchen: cupboards, shopping_list, use_up, stock_move (cupboards and list to a new phone), tableware
Recipes and plan: build_recipe, recipe_ideas, meal_plan
Checks and coach: ketosis_carbs, verify_foods (three AIs), coach_summary (Full Summary, coach, saved prompts), daily_habits (water, fasting, supplements)
Insights: insights_tour, reports_share
Setup and settings: health_setup (starter packs, health check), settings_topics, make_it_yours, data_tour
People: day_alex, day_doris, day_john, day_raj

## B. App areas with no clip at all
Today: How are you today (symptoms), Macro advice, Dashboard guides, Treatment sessions
Move: Body composition, Your Journey, Exercise over time
Insights/Reports: Activity credit balance, Monthly summary, Period analysis summary, Research digest and Trial watch, Weight vs protocol, Treatment analysis, Make a report to hand to someone (report profiles)
Trends: This week at a glance, Weekly workouts, Wellness balance
Log and Library: logging several items at once, Library browsing (A-Z, categories, Ingredients, Recipes), the add-food routes as a set (barcode, label, online search, AI: only named in other clips), undo and delete
Data: wearable sync and add a device, which device wins, manual entry, backup and restore, encrypted file
Other: read aloud, offline logging, water target and weather, timing suggestions, nine languages, the Premium teaser, install on a phone

## C. Pete's named gaps, mapped
- Paste from History: clip exists (copy_meal), not in the tour.
- Send by QR, compared with send by code: code_transfer covers code only. No QR clip. NEW clip needed that shows both side by side.
- Voice: clip exists and is in the tour; the "what's new" video lacks it.
- Several items in one go: no dedicated clip (only day_raj's chat box). NEW.
- Recipes actually being cooked (and stock counting down): build_recipe and recipe_steps stop short of cooking it. NEW or extend.
- Shopping, My cupboards: four clips exist (A above), none in the tour.
- Settings, starter packs: settings_topics, make_it_yours, tableware, health_setup exist, none in the tour. Depth of individual Settings sections (AI keys, units, alerts, reminders) is thin.
- AI full report, prompt and query library: coach_summary and statistics exist, not in the tour.

## Proposed shape (for Pete's yes)
1. Stop patching music on the two long videos. Rebuild the full tour from every wanted clip, grouped in chapters: Start, Log, Kitchen, Recipes and plan, Checks and coach, Move, Insights, Share and data, Setup and settings.
2. New quieter tune from Pete's Pixabay set, mixed well under the voice (the Audio Library tunes were only a legal fallback).
3. Set "what's new" Private (reversible).
4. Record the NEW clips from section C first, then section B in order of how often people use the feature.
5. Section A needs no recording, only assembling.

## Pete's addition (2 Dec, 14:04): "simple v full" pair
Two videos, same persona: someone who just wants to lose weight, track exercise and sleep. Video 1 shows the simple view (what that person actually needs). Video 2 shows the same person with the full system switched on, so viewers see how much more there is and that they choose how much to see.
App support already there: starter pack "Losing weight" (starter_packs/losing_weight_start.json: food, weight, water and plan; symptoms, treatments and advanced cards tucked away) and "Keep it simple"; every card has show/hide, so the full view is the same install with cards switched on. Persona to be picked or added (a weight-loss demo person with exercise and sleep data).
Open: which persona; whether the full video is the rebuilt full tour or a shorter "everything on" run-through.

## Pete's correction (2 Dec, 14:12): this is a Shorts library first, not just a tour
Principle: each Short shows a DIFFERENT way to use the same tiles and data, depending on goal and circumstances, including extremes as well as run-of-the-mill people (conditions, diets, exercise, logged workouts). Related snippets get stitched into longer themed videos. The channel must also advertise the things people expect from an app like this, not only the clever extras.

### 1. Tile x circumstance matrix (to build next)
Rows: the tiles (Log, Library, Shopping, Cupboards, Plan, Move, Workouts, Sleep, Trends, Compare, Statistics, Reports, Share).
Columns: goal and circumstance (lose weight, build muscle, strict low carb, type 2 diabetes, type 1, older person with a carer, endurance athlete, shift worker, vegetarian, budget family shop, heavy-lifting extreme, long-distance extreme, very low intake extreme...). Each cell is either an existing clip, a new clip, or "same as another cell, skip" (Pete's repeat rule). Existing demo people (Doris, Alex, John, Raj, Sam, Maria, Harold, Carol, Bill) cover some columns; extremes need new demo data. No personal health details in any clip.

### 2. Stitched videos from existing snippets (no new recording)
Examples: "Logging, six ways" (library, voice, photo, chat box, recipe, copy from History); "The kitchen that counts itself" (cupboards, shopping, use up, receipts, move to a new phone); "Know your numbers" (Trends, Compare, Statistics, Nutrient cover); "Setup and settings"; "Share and protect your data". Plus the simple v full pair.

### 3. Expected baseline videos (missing, all new)
- Import a workout FIT file (app already reads Zepp, TCX and FIT files; also Health Connect, Garmin, Withings, RingConn) and see it merge into Workouts
- Back up your data, then restore it on a new phone (backup and restore exist and are tested, p25)
- Share: carer, coach and clinician view; PDF report; send by QR and by code (compare the two)
- Bring data in: CSV, receipts, wearables; take data out: your file, your data
- Install on a phone; languages; works offline

### 4. Premium teaser (new, one video)
List from roadmap.json (public wording only): ring, watch and iPhone sync; automatic encrypted backup, same data on every phone; a live carer or clinician link; AI plans your week; AI reads your week; an AI safety net; monthly report for your care team. Close with "and more is being added all the time".
Rules (CLAUDE.md): say "coming soon"; point only to the Tally register-interest link in the description; NO link to the Premium page until it is live.

### Premium teaser: list was UNDER-SELLING (Pete, 2 Dec 14:16)
Add to the teaser: shared shopping list and cupboards across a household (decided 23 Nov: merge for shared household things only; personal data never shared unless ticked); one licence for the whole family (up to 5 devices, decided 19 Nov); a much bigger AI allowance, no key of your own needed; support that answers you first. Drafted in roadmap.json on this branch (premium-household, premium-family, premium-ai-allowance, premium-support), coming-soon page rebuilt on this branch only. Wording awaits Pete's OK; "support" is a promise he must be happy to keep. No prices in the teaser.

## Pete's notes, 2 Dec 14:34 (more gaps and rules)
Rules for every clip from now on:
- VARIETY OF FOODS: eggs appear in 7 clips (21 mentions: cupboards, day_raj, flagship, ketosis_carbs, overview, stock_move, voice_logging). Use a different food per clip across cuisines, diets and budgets; no repeats.
- Show-off examples only: no "adding peppers as a meal" (peppers are in on_your_pc and pep_logging; replace with something with a visible payoff, e.g. a real dinner, a recipe, a big shop, a stress-test day).
New videos and clips needed:
1. Sold at / more than one shop (v3.10.1580-1583): the Library "Sold at" chips, and what happens when the same food is wanted on two active shops of one outing (asks Keep it at / Move it to / Open the ingredient; a hidden shop is never asked). Missing from my "what's new" summary; must be in the next What's new edition and a Short.
2. Settings: a separate, LONG video for serious users, one chapter per Settings group, what every setting does (Me and targets, AI and alerts, Health tracking, About and setup, Advanced, Data, Tableware, Carer and clinician, Premium...). Not a Short.
3. Encryption on transfers (verified in maxhealth.html: send by code seals the data with AES-GCM under a key made from the 8 code characters via PBKDF2, so the server only holds ciphertext; a wrong key or altered data is refused). Show it inside the QR-v-code compare clip. Wording must match the code exactly; no stronger claims.
4. Tags: what the tag system is and what it is used for (guide: "Tags are data too": treatment, exercise, occasion tags feed Reports, Treatment Analysis and Compare). One clip plus a place in Reports.
5. Near-live use: why you enter steps, exercise and everything else, and how daily macros recalculate on the fly. Two ways to use the app: enter once a day, or bring in third-party data intermittently (watch, ring, files). Show the macros changing when a workout lands. One clip.

## Master list of missing clips (2 Dec 14:45; Pete: "you should know what I've missed off")
Pete's new items, checked against the app:
- Planned meal reaching its time: "Did you eat this?" exists (meal_plan clip); a time-based reminder is NOT found in the code (no plan-reminder function), so VERIFY before scripting; show what actually happens.
- Cook mode (exists, ~126 code references, NO clip): read aloud, voice commands next / repeat / "read step N" / go to step N, substitute an ingredient mid-cook (_substitutedFrom), live macro change. One new clip, plus one for cooking from a draft before saving.
- Breakfast / meal-type category for the weekly planner, automatic categorisation (fill-consolidation, 1553-1560), and snacks and the part they play: one clip.
- Add a new ingredient to the library (all routes: barcode, label, photos, online search, AI), then a shopping list actually going in (Shopping complete adds what you bought), then the tasks afterwards (cupboards, use-by, categories): one story clip.
- Saved shopping lists that you can share: one clip.
- Recipe + ingredient set exported by one person and imported by another (two personas, two phones): one clip. Needs the real export/import route (Settings > Data: Move files out / Bring files in).
Found by me in the app, no clip yet:
- Voice logging several items in one go ("say the next item, or done"): the existing voice clip shows one meal; add the multi-item case.
- Lab Results, Report Profiles, Notifications, Idle timeout, Organisation branding, Settings change log, Redo setup wizard, Missing data and coverage, Wearable history, Restore from backup, Health Connect settings, Keep it running, Screen check, Language packs: all belong in the long Settings video.
- (3 Dec 2026, overnight batch: scripts written and rendered with the Alba placeholder voice, NOT yet voiced, uploaded or filed.)
  - Done as scripts: usual_portions; move_insights (What if, Exercise over time, Your Journey); insights_more (Weekly workouts, Patterns and routine, Weight vs protocol, Activity credit balance); help_and_macros (Dashboard guides, Something confused me, Macro advice); settings_records (Lab results, Report profiles, Settings change log, Missing data and coverage, Wearable history); settings_setup (Notifications, Idle timeout, Organisation branding, Keep running, Screen check, Redo setup wizard).
  - Still to build: Restore from backup, Health Connect settings, Language packs (Settings); multi-shop Sold at with Keep/Move; saved lists shared to another phone; two-person recipe export/import; breakfast/snack categories; voice multi-item logging; planned-meal reminder; chains 1-8; FIT import; the cook-for-4 beat (needs Pete to say what it means).
  - Next steps for the six: Gemini voices, an unused music track each (4_explainer_buzz, 5_technology_news, 6_corporate_marimba_explainer; avoid 3_tech and 7_tech_circuit), copyright check at upload, then playlists.
Rule for all of them: different food each time (no eggs, no peppers), a visible payoff, real UI only.

## Cross-section chains (Pete, 2 Dec 14:50 and 14:54): sections feeding each other, one persona per chain
Principle: a clip where one section's output lands in another is worth more than a single-tile clip. Different persona and a different feature mix each time, so the set shows every side of the app. Statistics, Trends and Reports must each feed Compare Metrics (the multi-metric output) and the clinician report.
Real links in the app (from CHANGELOG, not yet re-walked on screen): Trends has a Compare Metrics button; Compare Metrics and Compare Two Periods point to each other (1480); Statistics and the Query Builder link both ways (1488); a saved Reports query becomes a Statistic with "Only days when..." and a Chart button (1440); Nutrient cover rows chart in Compare Metrics; Reports has "Chart these over time" and Report Profiles for the clinician page. Each chain needs one test run of the clip script on the real UI to prove every hop before it is voiced.
Demo people (31 exist). Picks below use ones with a known story; check each persona has the data the chain needs:
1. Question to clinician report (Bill, back pain and PEMF sessions): saved query for the days after a session, statistic with every box (period, colour, group, pin, share, Explain), chart, Compare Metrics, Treatment Analysis, Report Profile, printable page, backup shows it.
2. Training and sleep (Alex, building muscle): workout file into Workouts, Weekly workouts trend, statistic "days trained", Compare Metrics of protein against weight, Nutrient cover.
3. Is the diet working (John, type 2, losing weight): This week at a glance, Compare Two Periods (30 against the 30 before), Compare Metrics (weight, carbs, steps), Monthly Summary, share with the GP.
4. What moves ketosis (Sam or Tom): ketosis badge, Insights and what moves what, Compare Metrics, saved query "days in ketosis", statistic.
5. Migraine detective (Priya): symptoms and tags, Patterns and routine, tag query, statistic, Treatment Analysis, report.
6. Month for a carer (Harold): Memory and brain health habits, carer link, monthly report.
7. Needs coaching (Karen): Coach full summary, Plan my week, week at a glance, Timing suggestions, a consistency statistic.
8. Carb counting (Grace, type 1): foods in Compare Metrics, per-meal carb statistic, sanity checks, report.
Recommended first five: 1, 3, 4, 2, 5 (widest tile coverage, least overlap). Different food in every chain; no eggs, no peppers.

## Walk log (2 Dec 2026)
### Chain 1 first leg: build a statistic then the clinician report (built as `c_build_statistic.py`, Alex demo, 58 s, Alba placeholder voice)
Walked in the real app. The Create form has, in order: ready-made starters, Name, Show me (8: foods, individual days, weeks, months, days of the week, exercises, kinds of exercise, resistance lifts), Measured by (11), Counted as (total or average each time), Order, Group (Food, Over time, Body and wellbeing, Exercise, My own), How many (5 to all), Over (7 days to all time, custom dates), Compare with the period before, Display as (list, bars, table, donut), Include in summaries/clinician view/AI, Colour, Save. After Save the card sits at the top of its group with reorder, hide, colour, Edit, Explain, Copy, CSV, Share, Put back in Library, Delete. The Clinical report (Reports, Make a report) then carries it under SAVED STATISTICS. Verified.
Not yet in the clip: Explain (AI, needs a key), Compare Metrics, Treatment Analysis, saved-query "days after a session" (that one is Bill-only: needs the PEMF treatment).
Flags for Pete: (a) the `bill` demo wears the PEMFit brand on screen, so chain 1 proper needs your call on showing a partner brand in a public video; I used Alex for this leg. (b) The Clinical report blurb in the app says "hand this to your oncologist", which shows in the clip; reword to "your clinician" if you don't want it in public videos.

## Chain 3 walk (John, 2 Dec 2026, real app, demo=john, 540x960)
- Trends order: Premium "ring vs watch" example card, then This week at a glance (1/4), Patterns & routine (2/4), Compare Two Periods (3/4). Compare Metrics is a button at the top that opens an overlay (multiMetricOverlay), not a card.
- This week at a glance for John says only "Nothing has changed or needs a look this week" plus the "New:" intro banner. Weak opener: dismiss the banner ("Got it") and use it briefly, or lead with Compare Two Periods.
- Compare Two Periods (Last 30 days vs the 30 before): logged days 14 v 21, kcal 1,446 v 1,424, carbs 168 v 161 g, weight trend -0.5 v -0.6 kg/wk, avg weight 98.5 v 99.9 kg, sleep 7.0 v 6.9 h, "No detectable bias in the logged intake". Good story: weight falling, carbs flat. Avg steps shows "-" for John, so do not mention steps unless John gets step data.
- Note: baseline window has 21 logged days against 14, so the 30 v 30 preset reads as "fewer logged days"; say so rather than hide it.
- Reports has GENERATE MONTHLY SUMMARY (written for the chosen condition) and the clinical report generator: both present for John. Monthly Summary needs an AI call, so film the button and the copy/share row, not the generated text (check it has demo text first).
- Still to walk: the Compare Metrics overlay picks (weight, carbs, steps) and what the Monthly Summary shows in demo mode.

## Coverage by the two story clips (2 Dec 2026, 17:45; tiramisu is a plan only, not yet walked)
Covered: cook mode (tiramisu, planned); variety of foods (rule, no eggs or peppers in either).
Partial: multi-shop (shop chips and split list in c_shopping_trip, but not Library "Sold at" or the Keep/Move prompt); new ingredient + shopping list (list and Shopping complete yes, ingredient routes no); saved lists (saved, not shared); near-live (macros on adding an ingredient, no workout landing); planned meal at its time (plan shown, reminder unverified); recipes actually cooked with stock counting down (tiramisu plan).
Open: long Settings video; encryption on transfers (QR v code); tags; two-person recipe export/import; breakfast and snack categories; voice several items; most of section B.
Cheap closers: Sold at + Keep/Move in the shopping trip; Other phone to share the saved list; new ingredient by AI or barcode and a landing workout in the tiramisu.

## Shorts duplication review (2 Dec 2026, from Studio: 49 titles read, all Public)
Overlap clusters (no change made in Studio; proposals only):
1. Shopping and stock (5): Use up food; Move your cupboards and list; Shopping list per shop; Cupboards count themselves; Photograph a receipt. The shopping-trip story reuses use-by, list, receipt and stock; keep these as Shorts, link them in the trip's description, and cut the trip scenes that only repeat one Short (receipt) if length needs it.
2. Photo logging (2): "Two photos, no typing" and "A meal photo plus a few words": near-twins. Keep one (the one with the better payoff), set the other Private.
3. Move, Workouts and One walk three answers: Move overview and Workouts list overlap; keep "One walk, three answers" (distinct) and merge Move + Workouts into one if watch time shows no difference.
4. Recipes (3): Build a recipe; Recipe steps that follow your ingredients; Recipe ideas. The tiramisu story contains the first two end to end; keep Ideas, retire or link the other two.
5. Settings (3): Find anything by topic; Make it yours; Health setup. The long Settings video will supersede the first two as a chapter list.
6. Insights (3): Statistics; Insights tour; Reports and sharing; plus the new build-a-statistic clip. Statistics Short is the shallow version of build-a-statistic; keep both but retitle ("Statistics: ask your own question" for the new).
7. Brain health x2: habits and prevention; probably fine, check the two do not repeat a middle section.
8. Carer view and Reports and sharing share the clinician-view scene; fine as long as each opens differently.
Page 1 order shows the overview at the top and "Use up food" second; the playlists look right.

## Tiramisu walk, part 1 (2 Dec 2026, Sam demo, real app)
- No tiramisu recipe exists in the app. Sam's keto pool has Cream cheese, Double cream, Greek yoghurt, Almonds, Dark chocolate 70%, Butter, Almond milk, Whey protein; NO mascarpone, coffee or sweetener (those become the new-ingredient / voice-add moments).
- Recipe builder "Voice add" works with a stand-in microphone (window.__say), but the demo's on-device AI answer is weak: every amount comes back as 30 g or the food's default (said "150 grams of cream cheese" -> 30 g), "almonds" matched Almond milk, "mascarpone" came back as "Sample grilled chicken". Filming it as-is would look broken. Decision: the clip stages the AI reply for the one voice-added ingredient (as the stock is staged), says so in the notes, and the narration never claims the demo AI is real. Real AI behaviour is unverified here (no key in the sandbox).
- Candidate app fix (not made): the demo AI path ignores spoken amounts. Low priority, demo only.

## Tiramisu walk, part 2 and first takes (2 Dec 2026, 18:00)
- c_keto_tiramisu.py and c_shopping_trip.py recorded end to end (108 s and 84 s), placeholder voice (Alba), music mixed. Gemini narration not made yet: finalise the lines first (the audio file is keyed on the text), then Pete's phone.
- Real behaviour found: cook mode voice commands all work (start, next, back, repeat, read step N, go to step N, ingredients, how many servings, make it for N, timer for X, pause, help, end cooking). Help text says "resume only works by tap" while the mic is paused; the clip taps resume to match. A 4 hour timer shows as 239:56 (minutes:seconds, no hours), a display nit worth a later fix.
- "Cooked a batch" leaves an ingredient alone when the stock is counted in ml but the recipe amount is in grams (it never guesses a density). Double cream is counted in grams in the clip for that reason.
- Voice add only matches foods that are in the library (raspberries, ricotta, strawberries matched; mascarpone came back as "Sample grilled chicken"; spoken amounts are ignored by the demo AI, default 30 g or the food's portion).
- Quick list is empty for the demo people until meals are logged; the shopping clip logs three foods first.
- Recipe card stock note reads "Stock covers 2 batches (limited by Double cream)".
- Still not in either clip: Sold at prompt, Other phone for the saved list, adding a new ingredient by AI/barcode, a workout landing (near-live). Simple v full pair is recorded (c_simple_doris.py and c_full_doris.py, Doris, silent-cut check done; voices to be made on the phone, then upload).

## 3 Dec 2026 (night): clips recorded, waiting for Gemini voices
c_simple_doris, c_full_doris (simple v full, Doris), c_qr_or_code (QR v code, Sam), c_your_data (Data tab: bring in, move or back up, check), c_premium_teaser (HOLD until Pete approves the Premium wording). All recorded with the Alba draft voice; the first Gemini zip Pete sent held other clips' lines, not these five, so the phone fetch was probably stale (use the explicit refspec in the command). FIT import is NOT recorded: FIT parsing needs `fitdecode (already shipped in lib/py, not needed)`, which the demo does not have, so a truthful clip is not possible yet.
Recorded 3 Dec (morning): c_tags (Priya), c_settings_tour (Tom, the long Settings video), voices pending. Still open: Sold at, Other phone, two-person recipe export, breakfast/snack categories, voice several items, chains 3 to 5, FIT import (needs fitdecode (already shipped in lib/py, not needed)), most of section B.

- 3 Dec 2026 (afternoon): tags and settings_tour voiced (Iapetus etc.), music 8_tech_explainer_background_loop / c2_rain_over_kyoto_station, published public. simple_doris re-uploaded with b_corporate_music (old copy with 3_tech claim still public, to go Private).

- 3 Dec 2026 (late): c_gpx_import.py recorded (Alex; invented GPX imported via the real helper; route coloured by heart rate and per-km splits). Narration still Piper until Gemini lines are made on the phone. Note: imported GPX shows "From Zepp" on the numbers card, check why.

## Published 4 Dec 2026 (YouTube Shorts, all public)
- usual_portions: eh8Qe9i0qr8 (Logging your food)
- move_insights: qZ626fXBh2U (Move and body)
- insights_more: XPy3YoIti1c (Insights)
- help_and_macros: OYXKpxvZv10 (Start here)
- settings_records: 5Tj_ww9ZSH8 (Your data)
- settings_setup: X9vQZWC4YYo (Make it yours); remixed with track 5 because the marimba tune drew a Content ID claim. A private draft with the same title (claimed marimba version) is left for Pete to delete.

## Built 4 Dec 2026, awaiting voices (placeholder Alba, nothing published)
- restore_backup (c_restore_backup.py): Data tab search, Move files out / Bring files in, Restore from backup card (Check the daily backups, restore from a file).
- health_connect (c_health_connect.py): Sync Wearable Data, Pipeline and Health Connect log buttons, About > Keep it running help and the Health Connect settings Open button.

## Published 4 Dec 2026 (second batch, public, copyright check clear at upload)
- restore_backup: OZ4h1ajW7no (Your data); tune 9_app_explainer_tech_minimal
- health_connect: FuIRddFKg3U (Start here); tune a_encouraging_motivational_corporate

## Built 4 Dec 2026, awaiting voices (placeholder Alba, nothing published)
- language_packs (c_language_packs.py): Settings Language card, switch to Spanish (demo resumes), Today in Spanish, back to English.
- recipe_variation (c_recipe_variation.py, built 4 Dec, awaiting voice): Library recipe, Log 1 serving review, change an amount, leave one ingredient out, log; saved recipe untouched; Edit for a permanent change.
