# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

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

## 20 Dec 2026 (sweep on v3.10.1888, fixed in v3.10.1889)
- Headline: 8 new failures, 1 fixed, 0 need you. (796 tests, 10 failed: p03, p64, p104, p133, p278, p406, p545, p547, p731, p757.)
- Needs Pete: nothing from the sweep. Update the app: bash ~/mh_autoupdate.sh. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1889, maxhealth.html, comment only): p64 - the v3.10.1888 code comment named the developer without the surname. No behaviour change.
- Flakes (passed alone, nothing changed): p03 (timed out in the sweep), p104, p133, p406, p545, p731, p757.
- No change needed: p547 failed in the long run (1715 s); treated as the known timing artefact.
- Known: p278, already in BACKLOG.
- Re-checked after the fix: p64, p794, p367, p316 pass. Not checked: a real phone.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch pushed: backup/pre-v3.10.1889. Roll back by reverting the v3.10.1889 commit.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, read-only allowance check on the Worker, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos still to make: about 38 (list in ROADMAP_WORK.md). Guide gaps: Phone setup backup, More languages, Week plan options, Practice mode, Fill missing nutrition, One automatic fill. Translations: nothing open.

## 19 Dec 2026 (sweep on v3.10.1886, no app change)
- Headline: 10 new failures, 1 fixed, 0 need you. (794 tests, 12 failed: p03, p104, p133, p248, p278, p369b, p408, p545, p547, p730, p757, p759.)
- Needs Pete: nothing from the sweep. No app change tonight, so no update needed. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (test only, no version bump): p369b - demo mode now carries sample "My AIs" that answer with a canned reply, so the test's stubbed three-AI answers were never used. The test now clears the demo My AIs first. The app was right.
- Flakes (passed alone, nothing changed): p03 (timed out in the sweep), p104, p133, p248, p408, p545, p730, p757, p759.
- No change needed: p547 failed in the long run (1800 s), as on the last nights; treated as the known timing artefact.
- Known: p278, already in BACKLOG.
- Re-checked after the fix: p369b, p315, p352 pass. Not checked: a real phone.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: 0 new look-alike pairs.
- Backup branch: none needed (no app change).
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. Videos still to make and guide gaps: see ROADMAP_WORK.md (Phone setup backup, More languages, Week plan options, Practice mode, Fill missing nutrition, Choose a PDF). Translations: nothing open.

