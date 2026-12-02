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
