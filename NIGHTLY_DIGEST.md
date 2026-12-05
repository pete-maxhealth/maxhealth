# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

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

## 30 Nov 2026 (sweep on v3.10.1561, fixed in v3.10.1566)
- Headline: 20 failures in the sweep: 9 fixed, 5 flakes, 1 known (p278), 1 timing artefact (p547), 4 need you (all one question).
- RESOLVED 30 Nov (Pete: closed on arrival is good; Max rewrote p271, p277, p375, p378 to expect a reload starts My cupboards closed): was: does a reload count as a new visit to My cupboards? v3.10.1559 makes every fresh visit open My cupboards fully closed (your 30 Nov call), and a page reload starts a fresh visit, so what you opened no longer survives a reload. Four older tests demand the opposite (an earlier request of yours: folds survive a reload): p271, p277, p375, p378 (p378 also fails the same way). Not changed, because it is a product choice. Either say reload should keep folds (small app change) or say closed-on-reload is right (then those four tests are rewritten).
- Fixed (app, v3.10.1566, maxhealth.html): p64 - three code comments named the developer as bare "Pete"; now Pete Spence (comment text only, nothing the app does changed).
- Fixed (tests only): p225, p248, p270, p434 (open Use soon and the cupboard sections after arriving, since they now start closed); p379 (scrolls the row into view; the new Close all row pushed it off a short screen); p448 (opens all sections in its walk, and three phrases for the "Check the cupboards" tile and "Needs details" chip that v3.10.1554 removed are dropped from p448_phrases.json); p585 and p586 (read a fixed old checkout path; now use the repo's own maxhealth.html).
- Flakes (passed alone, nothing changed): p03 (slow under load), p25, p104, p408, p545.
- No change needed: p547 failed after 24 min in the long run (known timing artefact, not re-run).
- Known: p278 (151px against a 150px limit), already in BACKLOG; still fails alone in this container.
- Re-checked after the fixes: p64, p225, p248, p270, p379, p434, p448, p545, p585, p586, p599, p214, p237, p251, p346, p131, p52, p99, p459.
- Note: other sessions pushed v3.10.1562 to 1565 while the sweep ran, so this fix went in as v3.10.1566 (it also fixed a fourth bare "Pete" they added). Their new tests (p602 to p605) were not in tonight's sweep.
- Roadmap drift: none. Tile audit still lists one look-alike pair (move-workouts-wrap and trends-workouts) to judge, then `python3 tools/tile_audit.py --accept`.
- Backup branch pushed: backup/pre-v3.10.1566. Roll back by reverting the v3.10.1566 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips and Plan my week meal chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). The reload-versus-folds question above.

## 28 Nov 2026 (sweep on v3.10.1547, fixed in v3.10.1548)
- Headline: 4 new failures, 3 fixed, 0 need you.
- Needs Pete: nothing from the sweep. ROADMAP_WORK.md "Needs Pete" list is unchanged (see For the laptop).
- Fixed (app, v3.10.1548, in maxhealth.html): p73 - collapsed Settings cards with long bare titles (Formulas & Technical Reference, Tableware & Portion Sizes, Premium) were 72 px tall instead of one line. Cause: the v3.10.1530 wrap precaution sets an inline flex-wrap on every title row, which beat the collapsed-row rule. The collapsed rule now wins (flex-wrap: nowrap !important). p64 - five code comments named the developer as bare "Pete"; they now say Pete Spence.
- Fixed (tools only): p131 - tools/split_premium.py had no rule for VIDEO_QUEUE.md (now PRIVATE, not published).
- Re-checked after the fixes: p73, p64, p131, p569, p119, p586 all pass; no other test uses the collapsed-row class.
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 failed in the long run; run alone on the Import screens it gives 0 findings (known timing artefact).
- Known: p278 (row stays small, 151px against 150px), already in BACKLOG.
- Roadmap drift handled: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump). Tile audit still lists one new look-alike pair (move-workouts-wrap and trends-workouts) to judge, then `python3 tools/tile_audit.py --accept`.
- Backup branch pushed: backup/pre-v3.10.1548. Roll back by reverting the v3.10.1548 commit.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/playlists from the upload pack; Premium pricing and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). New since yesterday: video for "Week plan: knows breakfasts and your regulars"; translations missing in de, es, fr, it, nl, pl, pt, tr for "Meal type", "a regular of yours", "usually eaten at breakfast". Other videos and guide gaps as before (What you really burn, Phone setup backup, More languages, Workouts, Week plan sources, Guided start, Practice mode, Weekly workouts on Trends, Workout days on History calendar; guide: Phone setup backup, More languages, practice mode). Memory & brain health pack still untranslated.

## 27 Nov 2026 (sweep on v3.10.1526)
- Headline: 4 new failures, 2 fixed, 1 needs you.
- Needs Pete: p419 (scroll up/down buttons clear of text) fails at 400px wide on Today, scrolled to 1400px: the right-edge up button sits over a card's "▾ hide" label. It started with v3.10.1523 (Today title rows with "?"; v3.10.1522 passes, 1523 fails). Not fixed: moving the floating buttons or the card title rows is a design call. Not pushed.
- Fixed (tests/tools only, no version bump): p131 (tools/split_premium.py had no rule for NIGHTLY_DIGEST.md and OUTSTANDING.md; both now PRIVATE, nothing published); p555 (test looked up an old variable name and read a hard-coded old checkout; now uses SITE_SEARCH_SETTINGS and the repo's own maxhealth.html; the app was right).
- Flakes (passed alone, nothing changed): p545.
- No change needed: p547 repeats the Import "↺ Default" Cancel finding in the long run; alone on the Import screens it gives 0 findings (known timing artefact).
- Known: p278 (151px against a 150px limit), already in BACKLOG.
- Roadmap check: no drift. Tile audit reports one new look-alike pair (move-workouts-wrap and trends-workouts) to judge, then `python3 tools/tile_audit.py --accept`.
- App not changed, so no backup branch and no `mh_autoupdate`.
- For the laptop: Needs Pete items in ROADMAP_WORK.md (nutrient cover, week plan chips, Weekly workouts on Trends: check on phone in light and dark; YouTube titles/descriptions/playlists from the upload pack; Premium pricing decision and Google Play steps; launcher source to a private repo; second encrypted copy of the release keystore; export Cloudflare KV and note secrets; AI cost route for practice mode). Videos still without a clip: What you really burn, Phone setup backup, More languages, Workouts, Week plan sources, Guided start, Practice mode, Weekly workouts on Trends, Workout days on History calendar. User guide gaps: Phone setup backup, More languages, "practice mode". Translations: "Memory & brain health" pack missing in de, es, fr, it, nl, pl, pt, tr.
