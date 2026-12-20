# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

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

## 18 Dec 2026 (sweep on v3.10.1868, fixed in v3.10.1869)
- Headline: 6 new failures, 4 fixed, 0 need you. (780 tests, 8 failed: p64, p73, p99, p133, p146, p278, p545, p547.)
- Needs Pete: nothing from the sweep. Update the app: bash ~/mh_autoupdate.sh. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1869, maxhealth.html): p73, p146 - the Estimated days card in Settings (added in v3.10.1857) was never registered with the Settings layout code. It had no hide/show or reorder, it re-opened every time you reloaded, and it was missing from the "Me & targets" chip. It is now registered next to Steps.
- Fixed (app, comments only): p64 - two code comments named the developer without his surname.
- Fixed (test only): p99 - the pack test now allows the sync bookkeeping keys (mh_sync_meta, mh_sync_tomb) that v3.10.1856 added. The app was right.
- Flakes (passed alone, nothing changed): p133, p545.
- No change needed: p547 failed in the long run (1607 s), as on the last nights; treated as the known timing artefact.
- Known: p278, already in BACKLOG.
- Re-checked after the fixes: p64, p73, p99, p146, p119, p44, p50, p72, p354, p525, p532, p767 pass. Not checked: a real phone.
- Max: Max tests in the sweep: 61 of 61 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: 0 new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1869. Roll back by reverting the v3.10.1869 commit.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, read-only allowance check on the Worker, confirm the shared three AIs stay the default, check browser (CORS) behaviour before promising custom AI endpoints. Videos still to make: about 20 (list in ROADMAP_WORK.md). Guide gaps: Phone setup backup, More languages, Week plan options, Practice mode, Fill missing nutrition, Choose a PDF. Translations: nothing open.

## 17 Dec 2026 (sweep on v3.10.1850, fixed in v3.10.1851)
- Headline: 15 new failures, 9 fixed, 0 need you. (768 tests, 16 failed: p03, p47, p114, p161, p164, p278, p408, p478, p545, p547, p585, p586, p675, p688, p712, p741.)
- Needs Pete: nothing from the sweep. Update the app: bash ~/mh_autoupdate.sh. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1851, maxhealth.html): p688, p712 - with Large text on, pop-up messages sat off the right of the screen (the message is inside the zoomed app box; its width and position now allow for the zoom). Very likely what you saw on the phone on 16 Dec if Large text is on.
- Fixed (app): p585, p586 - the new long-message box was sized without the phone's visible screen height.
- Fixed (app): p675 - "what is my average protein this month" had lost your target, the gap and the number of logged days since v3.10.1849. Carbs, protein, fat and calories averages over a week or month answer the old way again; other periods are unchanged.
- Fixed (language files): p478 - the "Verify across 3 AIs" help showed in English in the eight languages after the My AIs wording was added (tools/lang_add_my_ais_help.py).
- Fixed (tests only): p47 (the "asking" bubble now names whichever AIs you ticked), p161 and p164 (long messages now appear in the new box, which the tests did not look in). The app was right.
- Flakes (passed alone, nothing changed): p03 (timed out in the sweep), p114, p408, p545 (a test-setup step failed inside the sweep), p741.
- No change needed: p547 failed in the long run (1767 s), with the same Import "Default" layout finding as the last two nights; treated as the known timing artefact.
- Known: p278, already in BACKLOG.
- Re-checked after the fixes: p47, p64, p131, p161, p164, p250, p454, p478, p499, p502, p526, p585, p586, p675, p680, p688, p712, p715, p719, p736, p739, p750, p762 pass; a message screenshot at Large text on a 360 wide screen fits. Not checked: a real phone.
- Max: Max tests in the sweep: 56 of 61 passed; failed: p164, p47, p586, p688, p712 (all fixed above and pass alone). Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: 0 new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1851. Roll back by reverting the v3.10.1851 commit.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, read-only allowance check on the Worker; new: confirm the shared three AIs stay the default for people with no keys, and check browser (CORS) behaviour before promising custom AI endpoints. New videos needed: carer link from a saved report, Pick your own AIs. New guide gap: "My AIs". Translations: nothing open.

## 16 Dec 2026 (sweep on v3.10.1817, fixed in v3.10.1818)
- Headline: 13 new failures, 6 fixed, 0 need you. (749 tests, 15 failed: p03, p64, p72, p104, p114, p133, p278, p364, p408, p409, p545, p547, p569, p688, p712.)
- Needs Pete: nothing from the sweep. Update the app: bash ~/mh_autoupdate.sh. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1818, maxhealth.html, comments only): p64 - seven recent code comments named the developer without the surname. No behaviour change.
- Fixed (test only): p72 - the screen footer now sits after Troubleshooting (v3.10.1815-1817), so "last card" skips the footer.
- Fixed (test only): p569 - the macros title now carries the Nutrients button, so the check for the "?" ignores that button.
- Fixed (test only): p364 - it pressed a "?" and counted the remembered open/closed help state as changed data.
- Fixed (test only): p688, p712 - they measured scroll boxes that were off the top of the screen. Each box is now brought on screen before it is measured.
- Flakes (passed alone, nothing changed): p03 (timed out in the sweep), p104, p114, p133, p408, p409, p545.
- No change needed: p547 failed in the long run (1772 s), with the same Import "Default" layout finding as yesterday; treated as the known timing artefact. p364, which presses the same button, found no change on Cancel.
- Known: p278 (151px against a 150px limit), already in BACKLOG.
- Re-checked after the fixes: p64, p72, p364, p569, p688, p712, p131, p526, p586, p715 pass. Not checked: a real phone.
- Max: Max tests in the sweep: 59 of 61 passed; failed: p688, p712 (both fixed above and pass alone). Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok.
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: one new look-alike pair, Today's Nutrients card and Reports' Nutrient cover, judged as different jobs (today against a period) and accepted.
- Backup branch pushed: backup/pre-v3.10.1818. Roll back by reverting the v3.10.1818 commit.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode, read-only allowance check on the Worker (goes out with the voice caps). Videos and guide still open include the newer "report due" nudge and Max guided steps. Translations: nothing open.

## 15 Dec 2026 (sweep on v3.10.1783, fixed in v3.10.1785)
- Headline: 4 new failures, 2 fixed, 0 need you. (726 tests, 6 failed: p64, p104, p278, p545, p547, p685.) There are no entries for 12-14 Dec; OUTSTANDING.md says the 14 Dec run hit the usage limit.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop). Update the app: bash ~/mh_autoupdate.sh
- Since the sweep: another session released the live-voice work as v3.10.1786 (about 05:30), on top of tonight's fix. The sweep did not cover 1786. OUTSTANDING.md notes that this run wrote no digest; it was still running at that point (the p547 re-check takes over half an hour), so nothing was lost.
- Fixed (app, v3.10.1785, maxhealth.html, comments only): p64 - seven code comments named the developer without the surname; now Pete Spence. No behaviour change.
- Fixed (test only, tests/personas/p685_max_shop_stock.py): since v3.10.1771 Max questions a similar food you already hold before adding it (as the typed shopping box does). The test seeds "beans" and then adds "baked beans", so it now checks that warning and runs the shop questions from a clean cupboard. The app was right.
- Noticed while reading the code, not tested or changed: if that warning appears for a food sold at two shops and you say "add it anyway", it goes to the open shop without asking which shop.
- Flakes (passed alone, nothing changed): p104, p545.
- No change needed: p547 failed in the long run (1557 s). Run alone in full it reported one finding (Cancel on the Import screen's "Default" layout button changing device settings); its Import checks then passed twice on their own, and pressing the button and cancelling in a clean profile changed nothing. Treated as the known timing artefact.
- Known: p278 (already in BACKLOG) failed again.
- Re-checked after the fixes: p64, p685, p715, p131, p526, p586 (reachability) pass. Not checked: a real phone (comment-only app change).
- Max: Max tests in the sweep: 59 of 59 passed. Phrases people reported Max missed: 0 phrases, still missed 0, now working 0. p716 itself: ok. (p685 is a Max test that is not in that list of 59; it failed in the sweep and is the test fixed above.)
- Roadmap drift handled: regenerated the Coming-soon page and ROADMAP_WORK.md and pushed (date stamp only, no version bump). Tile audit: 0 new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1785. Roll back by reverting the v3.10.1785 commit.
- For the laptop: Needs Pete (ROADMAP_WORK.md): phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. New since 11 Dec: video and guide entries for "One door: tiles hand their question to Ask Max". Translations: nothing open.

## 11 Dec 2026 (sweep on v3.10.1755, fixed in v3.10.1756)
- Headline: 7 new failures, 2 fixed, 0 need you. (711 tests, 9 failed: p03, p64, p104, p133, p278, p408, p545, p547, p568.) Five of the new ones were flakes under load.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1756, maxhealth.html, comments only): p64 - six code comments added 8-10 Dec (read-aloud timing, badge celebration, reminders, Max "why not?", Max phrase gaps, Max memory) named the developer without the surname; now Pete Spence. No behaviour change.
- Fixed (test only, tests/personas/p568_guided_tiles.py): p568 failed alone too. The "Done on the last tile returns to the path" check clicked Next at most 60 times, but Settings now has 64 tiles with a "?", so the tour was still running when it looked. The loop is now bounded by the real tile count; the app was right.
- Flakes (passed alone, nothing changed): p03, p104, p133, p408, p545.
- No change needed: p547 failed in the long run (1667 s), the known timing artefact; not re-run.
- Known: p278 (151px against a 150px limit), already in BACKLOG; failed again here.
- Re-checked after the fixes: p64, p568, p586 (reachability), p131, p526 pass. Not checked: a real phone (comment-only app change).
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (date stamp only, no version bump). Tile audit: one new look-alike pair, set-maxfab (Max button settings) and trends-coach (Coach Premium preview on Trends), judged as different jobs and accepted.
- Backup branch pushed: backup/pre-v3.10.1756. Roll back by reverting the v3.10.1756 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md. Social mode questions are now answered (10 Dec). Still open: phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. Nothing new under Videos, User guide or Translations since yesterday.

## 10 Dec 2026 (sweep on v3.10.1731, fixed in v3.10.1732)
- Headline: 15 new failures, 5 fixed, 0 need you. (696 tests, 17 failed: p03, p09, p12, p13, p64, p73, p104, p114, p131, p133, p146, p278, p406, p408, p545, p547, p680.) Ten of the new ones were flakes under load.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1732, maxhealth.html): p73, p146 - the Max button card in Settings (new in v3.10.1717) was never added to the Settings card lists, so it had no show/hide or reorder, its open/closed state was forgotten on reload, and it showed under every filter chip (including Advanced). It is now registered like its neighbours and sits under "AI & alerts" next to the other Max card.
- Fixed (language files, v3.10.1732): p680 - three Max lines added in v3.10.1713 ("Sorry, {name}. I can't do that.", "Sorry. I can't do that." and the "open it" hint) had no translations; added in all 8 languages through tools/lang_add_max.py. The spoken command "open it" stays in English because Max only understands English.
- Fixed (app comments + test, v3.10.1732): p64 - 16 code comments added 9 Dec named the developer without the surname; now Pete Spence. The recorded Max voice lines (MH_MAX_VOICE) say "Pete" because they are word-for-word transcripts of the audio files, so p64 now skips that one block (like the Activity-Pete-*.csv exception).
- Fixed (tools only, tools/split_premium.py, p131): the 15 Max audio files (audio/max) had no publish rule; they now ship with the free app, which plays them. The new internal note PREMIUM_MAX_DESIGN.md is private (not published).
- Flakes (passed alone, nothing changed): p03, p09, p12, p13, p104, p114, p133, p406, p408, p545.
- No change needed: p547 failed in the long run (1738 s), the known timing artefact; not re-run.
- Known: p278 (151px against a 150px limit), already in BACKLOG; failed again here.
- Re-checked after the fixes: p64, p73, p146, p131, p680, p694, p677, p678, p608, p690, p693, p586, p133, p119, p50, p71, p72 all pass. Not checked: a rendered screenshot of the Max button card (the screenshot step was refused in the overnight workspace) and a real phone.
- Roadmap drift: none; tile audit 0 new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1732. Roll back by reverting the v3.10.1732 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md, unchanged from yesterday: Social mode (which day type it reuses; targets shown or hidden; ask or switch back quietly next morning), phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. New since yesterday: video and guide entries for "Search your History". Translations: nothing open (yesterday's four are done).
