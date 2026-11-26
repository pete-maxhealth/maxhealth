# Nightly digest (written by the overnight task; read this at the start of every session)

Newest first. The overnight task replaces the top section each morning and keeps the last 7 days below it.

## 26 Nov 2026 (sweep on v3.10.1509)
- Needs Pete: p547 (23-minute press-everything crawl) flagged the device-import screen: after Cancel on "↺ Default" the stored device settings still changed. Looked at 26 Nov (v3.10.1513): run alone on the Import screens it gives 0 findings; recorded in BACKLOG as the known timing artefact. Nothing to do unless it also fails on the Import screens alone (`python3 tests/personas/p547_usual_week.py C import`).
- Flakes (passed alone, nothing changed): p03, p114, p133, p545.
- Known: p278 (151px against a 150px limit), already in BACKLOG.
- Roadmap check found drift: regenerated Coming-soon page and ROADMAP_WORK.md and pushed (no version bump).
- Backup branch pushed: backup/pre-v3.10.1509.
