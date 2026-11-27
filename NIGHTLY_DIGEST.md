# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.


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

## 26 Nov 2026 (sweep on v3.10.1509)
- Needs Pete: p547 (23-minute press-everything crawl) flagged the device-import screen: after Cancel on "↺ Default" the stored device settings still changed. Looked at 26 Nov (v3.10.1513): run alone on the Import screens it gives 0 findings; recorded in BACKLOG as the known timing artefact. Nothing to do unless it also fails on the Import screens alone (`python3 tests/personas/p547_usual_week.py C import`).
- Flakes (passed alone, nothing changed): p03, p114, p133, p545.
- Known: p278 (151px against a 150px limit), already in BACKLOG.
- Roadmap check found drift: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch pushed: backup/pre-v3.10.1509.
