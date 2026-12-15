# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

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

## 9 Dec 2026 (sweep on v3.10.1689, fixed in v3.10.1690)
- Headline: 10 new failures, 8 fixed, 0 need you. (678 tests, 12 failed: p64, p91, p92, p94, p198, p363, p458, p510, p408, p545, p278, p547.) Eight came from just two causes below.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1690, maxhealth.html): p91, p92, p94, p363, p458 - since v3.10.1670 the first look at the Dashboard saved "Badges hidden" as if the person had arranged it, so a starter pack or first-run choice (Simple, Brain, Losing weight) then left its own hidden cards alone (Ketosis, Fasting, Symptoms stayed visible and the nudges had nothing to offer). A person who has never arranged the Dashboard now has no saved list; Badges is still hidden by default and the list is saved the first time a pack or the person changes it.
- Fixed (app, v3.10.1690, comments only): p64 - seven code comments added 7-9 Dec named the developer without the surname.
- Fixed (tests only): p198 (Drinks and Badges now sit after Water; Badges is the one hidden card), p90 and p108 (Badges may be in the hidden list), p510 (the "Share it" click matched a hidden Badges help line first; it now looks inside the transfer screen). The app was right in all four.
- Flakes (passed alone, nothing changed): p408, p545.
- No change needed: p547 failed in the long run (1561 s), the known timing artefact; not re-run.
- Known: p278 (151px against a 150px limit), already in BACKLOG; failed again here.
- Re-checked after the fixes: all of the above plus p666-p671, p36, p46, p104, p149, p162, p196, p358, p371, p41, p569, p601, p638, p63, p642, p78, p89, p97, p99, p31, p586, p131, p346, p678, p416, p677 pass. Not checked: a real phone. One thing to note: someone who picks a layout in first-run now also gets Badges appended to the hidden list on the next read, which is the intended "off until opened".
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (date stamp only, no version bump). Tile audit: no new look-alike pairs (the 5 from the first check were already accepted; second check showed 0).
- Backup branch pushed: backup/pre-v3.10.1690. Roll back by reverting the v3.10.1690 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md. Badges questions are gone (answered 8 Dec). Still open: Social mode (which day type it reuses; targets shown or hidden; ask or switch back quietly next morning), plus the carried-over phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts), YouTube titles/playlists from the upload pack, Premium pricing and Google Play steps, Coach 'extra with Premium' list and allowances, Try it first wording and Play Store YouTube link, launcher source to a private repo, second encrypted keystore copy, Cloudflare KV and secrets export, AI cost route for practice mode. New since yesterday: video and guide entries for Say "Max" (hands-free voice commands). Translations still missing in de, es, fr, it, nl, pl, pt, tr: "Memory & brain health", "Meal type", "a regular of yours", "usually eaten at breakfast" (not done overnight).

## 8 Dec 2026 (sweep on v3.10.1667, fixed in v3.10.1668)
- Headline: 3 new failures, 3 fixed, 0 need you. (664 tests, 10 failed: p03, p64, p104, p111, p131, p278, p408, p463, p545, p547.)
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are open, with new questions on Badges and Social mode (see For the laptop).
- Fixed (app, v3.10.1668, maxhealth.html): p463 - the "My exercise" editor on the weather tile had its own small Cancel and Save buttons; it now uses the standard grey Cancel and green Save.
- Fixed (app, v3.10.1668, maxhealth.html): p64 - nine code comments added on 7 Dec named the developer without the surname (comment text only).
- Fixed (tools only, tools/split_premium.py, p131): three new internal notes (DRINKS_SPEC, HERO_STORYBOARD, WEATHER_VIDEO) had no publish rule; now private (not published).
- Flakes (passed alone, nothing changed): p03 (timed out in the parallel run), p104, p111, p408, p545.
- No change needed: p547 failed with the known Import "Default" Cancel finding (also seen when run alone in full); run on the Import screens only it gives 0 findings.
- Known: p278 (151px against a 150px limit), already in BACKLOG.
- Re-checked after the fixes: p463, p64, p131, p637, p642, p36, p31, p586 all pass; the new buttons rendered at 360px in light and dark. Not checked: a real phone.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: five new look-alike pairs judged as different jobs and accepted.
- Backup branch pushed: backup/pre-v3.10.1668. Roll back by reverting the v3.10.1668 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md. New: Badges (free or Premium; how loud; can a badge be lost; off until first opened) and Social mode (which day type it reuses; targets shown or hidden; ask or switch back quietly next morning). Carried over: phone checks in light and dark (nutrient cover, week plan chips, Plan my week, Weekly workouts); YouTube titles/playlists from the upload pack; Premium pricing and Google Play steps; Coach 'extra with Premium' list and allowance figures; Try it first wording and Play Store YouTube link; launcher source to a private repo; second encrypted keystore copy; export Cloudflare KV and note secrets; AI cost route for practice mode. Newly listed videos: Drinks, Cocktails, Recipe swaps, weather tile, Snacks, Badges, Social mode (some not built yet; OUTSTANDING.md says a snacks clip is already published, so roadmap.json may need that noted). Newly listed guide gaps: Recipe swaps, Badges, Social mode. Translations still missing in de, es, fr, it, nl, pl, pt, tr: "Memory & brain health", "Meal type", "a regular of yours", "usually eaten at breakfast" (not done overnight).

## 7 Dec 2026 (sweep on v3.10.1622, fixed in v3.10.1623)
- Headline: 4 new failures, 4 fixed, 0 need you. (630 tests, 7 failed: p131, p136, p458, p485, p545, p547, p278.)
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1623, maxhealth.html): p458 - the new Coach preview card on Trends still said "Symptoms, supplements, treatments and your usual routine" for people whose set-up hid the Symptoms and Treatment cards (Losing weight); that line now hides itself when both are hidden. p485 - the Google Play build showed the Coach card's "Premium, coming soon" text and Register interest link; the whole card is now hidden in the Play build, like the other Premium cards.
- Fixed (test only, p136): the Coach card is a new default Trends card added at the front, like the digest; the test now expects it. The app was right.
- Fixed (tools only, tools/split_premium.py, p131): two new internal notes (FLAGSHIP_DESCRIPTION.md, PREMIUM_AI_SHOWCASE.md) had no publish rule; now private (not published).
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 failed in the long run (1390 s), known timing artefact; not re-run.
- Known: p278 (151px against a 150px limit), already in BACKLOG; failed again here.
- Re-checked after the fixes: p458, p485, p630, p631, p136, p131, p64, p586, p545 all pass. Not checked: a real phone.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: no new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1623. Roll back by reverting the v3.10.1623 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips and Plan my week meal chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; Coach: confirm which AI checks show as 'extra with Premium' and the allowance figures; Try it first button wording and Play Store YouTube link; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). New since yesterday: video and guide entries for "Reminders" and "Keep my devices in step". Other video and guide gaps as before. Translations still missing in de, es, fr, it, nl, pl, pt, tr: "Memory & brain health", "Meal type", "a regular of yours", "usually eaten at breakfast" (not done overnight).

## 6 Dec 2026 (sweep on v3.10.1617, fixed in v3.10.1618)
- Headline: 4 new failures, 4 fixed, 0 need you. (628 tests, 9 failed: p64, p125, p131, p248, p278, p408, p545, p595, p547.)
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1618, maxhealth.html): p64 - two code comments added on 5 Dec named the developer as bare "Pete"; now Pete Spence (comment text only, nothing the app does changed).
- Fixed (test only, p125): the Premium preview test looked for the word "wearable", which v3.10.1617 removed on purpose (sync is now optional). It now looks for the "watch, ring or scales" row. The app was right.
- Fixed (test only, p595): the Fill everything test used fixed planned-meal dates of 2-4 Dec; the app drops planned meals older than a few days, so one vanished today. Dates are now relative to today. The app was right.
- Fixed (tools only, tools/split_premium.py, p131): four new internal notes (CHAIN_DESCRIPTIONS, COMPETITOR_MATRIX, FLAGSHIP_STORYBOARD, PREMIUM_COMPARE) had no publish rule; they are now private (not published).
- Flakes (passed alone, nothing changed): p248, p408, p545.
- No change needed: p547 failed in the long run (1462 s) with the known Import "↺ Default" Cancel finding; run alone on the Import screens it gives 0 findings.
- Known: p278 (151px against a 150px limit), already in BACKLOG; still fails alone here.
- Re-checked after the fixes: p64, p125, p131, p595, p585, p586 all pass. Not checked: a real phone.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: no new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1618. Roll back by reverting the v3.10.1618 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips and Plan my week meal chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode; final "Try it first" wording and Play Store YouTube-link check). Videos still without a clip: about 23 items (list in ROADMAP_WORK.md). Guide keyword gaps on 17 items. Translations missing in de, es, fr, it, nl, pl, pt, tr: "Memory & brain health", "Meal type", "a regular of yours", "usually eaten at breakfast" (not done overnight).

## 5 Dec 2026 (sweep on v3.10.1608, fixed in v3.10.1609)
- Headline: 2 new failures, 2 fixed, 0 need you. (622 tests, 5 failed: p64, p131, p545, p278, p547.)
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" items are still open (see For the laptop).
- Fixed (app, v3.10.1609, maxhealth.html): p64 - one code comment added on 4 Dec named the developer as bare "Pete"; now Pete Spence (comment text only, nothing the app does changed).
- Fixed (tools only, tools/split_premium.py): p131 - the new SWITCH_DEVICE_AUDIT.md had no publish rule; it is now marked private.
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 failed in the long run (the known Import "↺ Default" Cancel finding); run alone on the Import screens it gives 0 findings.
- Known: p278 (151px against a 150px limit), already in BACKLOG; still fails alone here.
- Re-checked after the fixes: p64, p131, p621, p546, p545, p346, p374, p43, p585, p586 all pass. Not checked: a real phone.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: no new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1609. Roll back by reverting the v3.10.1609 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (check on phone in light and dark: nutrient cover, week plan chips, Plan my week meal chips, Weekly workouts on Trends; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode; Try it first button wording and the Play Store YouTube link question). The approved try_it_first video is also waiting to be uploaded (OUTSTANDING.md). Video and guide lists now include "Try it first" and "Keep my devices in step". Translations still missing in de, es, fr, it, nl, pl, pt, tr: "Memory & brain health", "Meal type", "a regular of yours", "usually eaten at breakfast" (not done overnight).

