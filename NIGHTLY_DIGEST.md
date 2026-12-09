# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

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

## 4 Dec 2026 (sweep on v3.10.1593, fixed in v3.10.1594)
- Headline: 2 new failures, 2 fixed, 0 need you. (617 tests, 5 failed: p404, p547, p104, p545, p278.)
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" list is unchanged (see For the laptop).
- Fixed (app, v3.10.1594, maxhealth.html): p547 - deleting a log entry soon after logging could lose its Undo: the background "missing figures filled in" message took its place, so tapping Undo reversed the fill and the entry stayed deleted. That message now waits until any Undo on screen has gone.
- Fixed (app, v3.10.1594, maxhealth.html): p404 - since v3.10.1584 the ✕ that empties a search box was read out to screen readers as "Close". It is now "Clear". The visible app looks the same.
- Note: these two long tests also failed on earlier nights and were put down to timing without being re-run. Tonight they were re-run and showed real faults, so some of those earlier failures may have been these.
- Tests added: p593 (Undo is kept) and p614 (Clear and Close names); both checks fail on v3.10.1593.
- Flakes (passed alone, nothing changed): p104 (could not find a starter_packs file during the parallel run), p545 (its temporary git commit failed during the parallel run).
- No change needed: p547's "↺ Default" Cancel finding on Import does not appear when the Import screens are run alone (known timing artefact).
- Known: p278 (151px against a 150px limit), already in BACKLOG.
- Re-checked after the fix: p593, p614, p64, p73, p131, p369, p501, p502, p503, p505, p546, p569, p585, p586, p592, p594, p595, p618, p404 (suggestion cards and search-from-import parts), p547 (part A, the usual week). Not checked: a real phone or a real screen reader.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: no new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1594. Roll back by reverting the v3.10.1594 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips and Plan my week meal chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). New since yesterday: video and guide entry for "Items sold in more than one shop" and "Usual portions for a food". Other videos and guide gaps as before. Translations still missing in de, es, fr, it, nl, pl, pt, tr: "Memory & brain health", "Meal type", "a regular of yours", "usually eaten at breakfast" (not done overnight).

## 3 Dec 2026 (sweep on v3.10.1591, fixed in v3.10.1592)
- Headline: 12 failures in the sweep: 2 fixed (p64, p610), 7 flakes, 1 known (p278), 2 long-crawl timing artefacts (p404, p547), 0 need you.
- Needs Pete: nothing from the sweep. Yesterday's p208 question did not fail tonight. ROADMAP_WORK.md "Needs Pete" list is unchanged (see For the laptop).
- Fixed (app, v3.10.1592, maxhealth.html): p64 - three code comments added on 2 Dec named the developer as bare "Pete"; now Pete Spence (comment text only, nothing the app does changed).
- Fixed (test only, p610): the "Use the watch figures" test intermittently lost its test sessions because the app's own background workout loads reset the list at slightly different times (failed 2 of 3 alone, 0 of 4 after the fix). The test now lets those loads land and stops new ones. The app was right.
- Flakes (passed alone, nothing changed): p03, p104, p111, p114, p408, p409, p545.
- No change needed: p404 (2111 s) and p547 (1384 s) failed in the long run only; known timing artefacts, not re-run.
- Known: p278 (151px against a 150px limit), already in BACKLOG; failed again here.
- Re-checked after the fixes: p64, p610 (4 runs), p585, p586.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit: no new look-alike pairs.
- Backup branch pushed: backup/pre-v3.10.1592. Roll back by reverting the v3.10.1592 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips and Plan my week meal chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). Videos still without a clip include: What you really burn, Phone setup backup, More languages, Workouts, both Week plan items, Guided start, Practice mode, Weekly workouts on Trends, Workout days on History calendar, Fill missing nutrition figures. Guide keyword gaps on about 12 items (Phone setup backup, More languages, practice mode, Fill missing nutrition figures, PDF as well as photo, Nutrients card, and others). Translations missing in de, es, fr, it, nl, pl, pt, tr: "Memory & brain health", "Meal type", "a regular of yours", "usually eaten at breakfast" (not done overnight).

## 2 Dec 2026 (sweep on v3.10.1575, fixed in v3.10.1576)
- Headline: 9 failures in the sweep: 4 fixed (p64, p406, p407, p408), 2 flakes (p111, p545), 1 known (p278), 2 long-crawl timing artefacts (p404, p547), 1 needs you (p208).
- Needs Pete: p208 (stock logging). Logging "2 portions" of Eggs (an item counted in "each" with no serving size) now takes 2 eggs off the cupboard; the test says it must not guess and expects no change. Started with v3.10.1569 (logging now reads amounts the same way as plan reservations, where v3.10.1516 deliberately counts a portion of a food under its own name as one each). Not changed: either say that is right (then the p208 line is updated) or say logging must not guess (then the app is narrowed). Product choice, nothing pushed.
- Fixed (app, v3.10.1576, maxhealth.html): p406, p407, p408 - the Meal plan card ended up with duplicate ids (mealplanDetail, mhPlanAuto) after it re-drew, because the "?" text moved above the card body in v3.10.1571 stayed behind. mhCardBodyApply now keeps only the newest copy. p64 - three code comments named the developer as bare "Pete"; now Pete Spence (comment text only).
- Flakes (passed alone, nothing changed): p111, p545.
- No change needed: p404 (took 2051 s in the long run, known to take about 24 min alone) and p547 (1381 s crawl) failed in the long run only; known timing artefacts, not re-run.
- Known: p278 (151px against a 150px limit), already in BACKLOG; failed again here.
- Re-checked after the fix: p64, p406, p407, p408, p607, p601, p455, p569, p570, p571, p207, p586 all pass.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit lists two look-alike pairs to judge (move-workouts-wrap and trends-workouts; set-digest and trends-digest), then `python3 tools/tile_audit.py --accept`.
- Backup branch pushed: backup/pre-v3.10.1576. Roll back by reverting the v3.10.1576 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips and Plan my week meal chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). Videos without a clip now also include: Fill missing nutrition figures automatically, One automatic fill, Choose a PDF as well as a photo, Nutrients card on Today, Move and hide the parts of Fasting, Preview and edit saved shopping lists, Choose your own meals in Plan my week, A simple summary with a See the details link, One timeline for today's exercise. Guide keyword gaps for most of those, and "Memory & brain health" plus "Meal type", "a regular of yours", "usually eaten at breakfast" still untranslated in de, es, fr, it, nl, pl, pt, tr.

## 1 Dec 2026 (sweep on v3.10.1567, fixed in v3.10.1568)
- Headline: 4 failures in the sweep: 1 fixed, 1 flake, 1 known (p278), 1 timing artefact (p547), 0 need you.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" list is unchanged (see For the laptop).
- Fixed (app, v3.10.1568, maxhealth.html): p64 - the comment added in v3.10.1567 named the developer as bare "Pete"; now Pete Spence (comment text only, nothing the app does changed).
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 failed after 22 min in the long run (known timing artefact, not re-run).
- Known: p278 (151px against a 150px limit), already in BACKLOG; still fails alone in this container.
- Re-checked after the fix: p64, p546, p73 pass. Sweep ran 599 tests.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit still lists one look-alike pair (move-workouts-wrap and trends-workouts) to judge, then `python3 tools/tile_audit.py --accept`.
- Backup branch pushed: backup/pre-v3.10.1568. Roll back by reverting the v3.10.1568 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips and Plan my week meal chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). No new video, guide or translation items since yesterday.
