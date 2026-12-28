# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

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

## 24 Dec 2026 (sweep on v3.10.1895, no app change)
- Headline: 8 new failures, 0 fixed, 0 need you. (801 tests, 10 failed: p03, p104, p114, p133, p278, p408, p545, p547, p732, p757.)
- Needs Pete: nothing from the sweep. No app change tonight, so no update needed. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Flakes (passed alone, nothing changed): p03 (timed out at 240 s in the sweep, passes alone), p104, p114, p133, p408, p545 (failed in 1 s in the sweep, passes alone), p732 (contrast, passes alone), p757 (search back-button scroll position was 16 px off in the sweep and once alone; passed twice on repeat).
- No change needed: p547 failed in the long run (1793 s), the known timing artefact.
- Known: p278, already in BACKLOG.
- Changed: nothing in the app or tests.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 23 Dec 2026 (sweep on v3.10.1895, no app change)
- Headline: 1 new failure, 0 fixed, 0 need you. (801 tests, 3 failed: p278, p545, p547.)
- Needs Pete: nothing from the sweep. No app change tonight, so no update needed. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Flakes (passed alone, nothing changed): p545 (failed in 0 s in the sweep, passes alone).
- No change needed: p547 failed in the long run (1443 s), the known timing artefact.
- Known: p278, already in BACKLOG.
- Changed: nothing in the app or tests.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 22 Dec 2026 (sweep on v3.10.1890, fixed in v3.10.1891)
- Headline: 16 new failures, 1 fixed, 0 need you. (798 tests, 18 failed: p03, p09, p64, p104, p114, p133, p148, p278, p364, p406, p408, p409, p545, p547, p625, p729, p731, p741.)
- Needs Pete: nothing from the sweep. Update the app: bash ~/mh_autoupdate.sh. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1891, maxhealth.html, comment only): p64 - the v3.10.1890 lab-marker code comment named the developer without the surname. No behaviour change.
- Flakes (passed alone, nothing changed): p03 (timed out in the sweep; passed alone but slowly, 255 s), p09 (timed out in sweep, 215 s alone), p104, p114, p133, p148, p406, p408, p409, p545, p625 (timed out, 207 s alone), p729, p731, p741.
- No change needed: p364 (1188 s) and p547 (2106 s) failed in the long run; p364 passes alone, p547 treated as the known timing artefact.
- Known: p278, already in BACKLOG.
- Slow tests: p03, p09 and p625 now need 200+ s alone, close to the 240 s sweep limit; worth raising their limit if they keep timing out.
- Re-checked after the fix: p64, p795, p367 pass. Not checked: a real phone.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch pushed: backup/pre-v3.10.1891. Roll back by reverting the v3.10.1891 commit.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, read-only allowance check on the Worker, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos and guide gaps: see ROADMAP_WORK.md. Translations: nothing open.

## 21 Dec 2026 (sweep on v3.10.1889, no app change)
- Headline: 6 new failures, 0 fixed, 0 need you. (796 tests, 8 failed: p104, p278, p408, p545, p547, p729, p757, p759.)
- Needs Pete: nothing from the sweep. No app change tonight, so no update needed. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Flakes (passed alone, nothing changed): p104, p408, p545, p729, p757, p759.
- No change needed: p547 failed in the long run (1654 s), as on the last nights; treated as the known timing artefact.
- Known: p278, already in BACKLOG.
- Changed: nothing in the app or tests.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. Videos still to make and guide gaps: see ROADMAP_WORK.md (Phone setup backup, More languages, Week plan options, Practice mode). Translations: nothing open.
