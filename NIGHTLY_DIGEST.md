# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

## 1 Jan 2027 (sweep on v3.10.1968, fixed in v3.10.1969)
- Headline: 2 new failures, 1 fixed (one app bug), 0 need you. (845 tests passed, 4 failed: p278, p545, p547, p850.) Run `bash ~/mh_autoupdate.sh` to get v3.10.1969.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Real app bug (fixed, v3.10.1969): p850. Practice mode seeds the sample today with the sample person's last breakfast so Max has something to add up. It picked that day by comparing dates as text ("21/11/26" sorts after "01/01/27"), so from 1 January it found nothing and the sample today was empty (maxhealth.html, mhPracticeSeed). It now picks any earlier sample day. Re-checked: p850, p848, p172, p667, p716 pass.
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 failed in the long run (1487 s), the known timing artefact.
- Known: p278 (151 px vs 150 limit, BACKLOG).
- Max: Max tests in the sweep: 60 of 60 passed; 1 not in the log. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: backup/pre-v3.10.1969 pushed. Roll back by reverting commit 2c926154.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 31 Dec 2026 (sweep on v3.10.1967, fixed in v3.10.1968)
- Headline: 6 new failures, 4 fixed (one app bug), 0 need you. (848 tests, 7 failed: p64, p278, p451, p545, p547, p582, p848.) Run `bash ~/mh_autoupdate.sh` to get v3.10.1968.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Real app bug (fixed, v3.10.1968): p582. The small position number (such as 3/12) on the Reports "Activity credit" heading was drawn in the heavy heading font. A Reports heading rule added in v3.10.1946 was too wide and caught it; it now only touches the heading's own text (maxhealth.html). Re-checked: p582, p832, p343, p461 pass.
- Fixed (stale test or comments, app right):
  - p64: 11 bare "Pete" in code comments from the 30 Dec releases are now "Pete Spence" (comments only, in v3.10.1968).
  - p451: the new 🎨 card-design button sits before ▲▼👁 on four Today cards; the test now accepts that order (test only).
  - p848: the test was missing the line that finds the test helpers, so it failed in 0 s every time (test only).
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 failed in the long run (1498 s), the known timing artefact.
- Known: p278 (151 px vs 150 limit, BACKLOG).
- Max: Max tests in the sweep: 60 of 60 passed; 1 not in the log. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok. (p848, the Ask Max examples test, was one of the failures above; now passes.)
- Roadmap drift handled: none (check printed "drift: none").
- Backup branch: backup/pre-v3.10.1968 pushed. Roll back by reverting commit dcc6bd43.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 30 Dec 2026 (sweep on v3.10.1936, no app change)
- Headline: 4 new failures, 1 fixed, 0 need you. (810-ish tests, 6 failed: p278, p463, p545, p547, p741, p743.) No app change tonight, so no update needed.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (stale test, the app is right; test only, no version bump):
  - p463 (pop-up buttons in one style): v3.10.1926 added the shopping "swap" panel with its own Cancel button. It is an inline editor next to its Move button, not a pop-up, so it joins the frozen list of compact inline editors in the test (mhShopSwapCancel). Re-checked: p463 passes.
- Flakes (passed alone, nothing changed): p545, p741, p743.
- No change needed: p547 failed in the long run (1526 s), the known timing artefact.
- Known: p278 (151 px vs 150 limit, BACKLOG).
- Max: Max tests in the sweep: 60 of 60 passed; 1 not in the log. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 29 Dec 2026 (sweep on v3.10.1919, no app change)
- Headline: 5 new failures, 3 fixed, 0 need you. (810 tests, 6 failed: p131, p278, p406, p545, p547, p667.) No app change tonight, so no update needed.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (stale test or missing rule, the app is right; tests and tools only, no version bump):
  - p131 (split into free and Premium): OPEN_IDEAS.md was new and unclassified, so the split stopped. Now PRIVATE in tools/split_premium.py.
  - p406 (help wrapping): v3.10.1915 reworded the Reports help (no more "Query Builder"); the test now looks for the new wording. It was listed as a flake last night, but it was this all along.
  - p667 (badges in the demo): v3.10.1914 added a sample estimated day 12 days back in the demo, and estimated days never count toward streaks, so the demo logging streak is 12, not 14+. The test now expects the 7 day badge earned and the 14 day badge 2 away.
  - Re-checked after the fix: p131, p406, p667, plus neighbours p343, p541, p666, p669, p699, all pass.
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 failed in the long run (1411 s), the known timing artefact.
- Known: p278 (151 px vs 150 limit, BACKLOG).
- Max: Max tests in the sweep: 59 of 60 passed; failed: p667 (the demo badge test above, not a Max feature; now fixed); 1 not in the log. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 28 Dec 2026 (sweep on v3.10.1902, fixed in v3.10.1903)
- Headline: 20 new failures, 14 fixed (one app bug), 0 need you. (801 tests, 21 failed incl. known p278.) Run `bash ~/mh_autoupdate.sh` to get v3.10.1903.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Real app bug (fixed, v3.10.1903): the Meal plan card on Today was blank. v3.10.1899 (Occasion and Holiday dates) added a second function called mhPlanRender that replaced the meal plan one, so planned meals, the "Plan a meal" button, planned food on the calorie and macro tiles, fast plans and week plans all disappeared. The new one is now mhDayPlanRender (maxhealth.html), and p801 follows. Fixed tests, all passing alone afterwards: p105, p149, p215, p288, p310, p311, p313, p426, p534, p566, p691, p801.
- Also fixed: p64 (two bare "Pete" in code comments added in v3.10.1899, now "Pete Spence"). Comments only.
- Flakes (passed alone, nothing changed): p114, p133, p173, p406, p408, p545.
- No change needed: p547 failed in the long run (1438 s); alone it ran 22 min and hit the known "Default" Cancel timing artefact (BACKLOG 25 Nov), not an app bug.
- Known: p278 (151 px vs 150 limit, BACKLOG).
- Max: Max tests in the sweep: 60 of 60 passed (one Max test was not in the log). Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: none (check printed "drift: none").
- Backup branch: backup/pre-v3.10.1903 pushed. Roll back by reverting commit 9b73698a.
- Lesson: tests would have caught the name clash at release; the same function name defined twice in maxhealth.html is silent. Worth a lint test (duplicate top-level function names).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 27 Dec 2026 (sweep on v3.10.1896, no app change)
- Headline: 4 new failures, 0 fixed, 0 need you. (801 tests, 6 failed: p03, p114, p278, p406, p545, p547.)
- Needs Pete: nothing from the sweep. No app change tonight, so no update needed. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Flakes (passed alone, nothing changed): p03 (timed out at 240 s in the sweep; alone it took 228 s, so still right at the limit), p114 (AI translate screen, failed in 18 s, passes alone), p406 (help wrapping, passes alone), p545 (failed in 1 s, passes alone).
- No change needed: p547 failed in the long run (1675 s), the known timing artefact.
- Known: p278, already in BACKLOG.
- Changed: nothing in the app or tests.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 26 Dec 2026 (sweep on v3.10.1896, no app change)
- Headline: 2 new failures, 0 fixed, 0 need you. (801 tests, 4 failed: p95, p278, p545, p547.)
- Needs Pete: nothing from the sweep. No app change tonight, so no update needed. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Flakes (passed alone, nothing changed): p95 (AI compare, failed in 7 s in the sweep, passes alone), p545 (failed in 0 s in the sweep, passes alone).
- No change needed: p547 failed in the long run (1245 s), the known timing artefact.
- Known: p278, already in BACKLOG.
- Changed: nothing in the app or tests.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: none (check printed "drift: none"), nothing regenerated.
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 25 Dec 2026 (sweep on v3.10.1895, no app change)
- Headline: 17 new failures, 0 fixed, 0 need you. (801 tests, 18 failed: p03, p09, p104, p133, p150, p278, p364, p406, p408, p409, p545, p729, p730, p732, p740, p741, p757, p759.)
- Needs Pete: nothing from the sweep. No app change tonight, so no update needed. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Flakes (all passed alone, nothing changed): p03 and p09 (timed out at 240 s in the sweep; alone they take 239 s and 195 s, so right at the limit), p104, p133, p150, p364 (1186 s in the long run, passes alone), p406, p408, p409, p545, p729, p730, p732 (contrast, pass alone), p740, p741, p757, p759.
- Known: p278, already in BACKLOG.
- Slow tests: p03 now takes 239 s alone against the 240 s sweep limit; raising its limit (and p09's) would stop the nightly timeouts.
- Changed: nothing in the app or tests.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, Worker read-only allowance check, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.
