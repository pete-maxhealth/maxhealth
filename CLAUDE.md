# Working notes for any Claude session on MaxedHealth

## Pete's phone paths (hard-wired, 28/11/2026: never guess, never use ~/app/maxhealth, it does not exist)
- Repo root on the phone: `/storage/emulated/0/maxhealth/app/maxhealth` (his prompt only shows `.../app/maxhealth $`). Every Termux hand-off starts with `cd /storage/emulated/0/maxhealth/app/maxhealth`.
- Downloaded patches/files: `/storage/emulated/0/Download/` (so `cp /storage/emulated/0/Download/<file> .`).

## Start of every session (do this BEFORE saying something does or does not exist)
1. `git fetch origin '+refs/heads/*:refs/remotes/origin/*'`, then `git branch -a` and `git ls-remote --heads origin`. Work is often pushed on a feature branch by an earlier session; `main` alone is not the whole picture.
2. `git log --oneline -15 --all`, `git status`, `git stash list`. Read the newest CHANGELOG.md entry and BACKLOG.md.
2b. Read NIGHTLY_DIGEST.md (last night's sweep result, written by the overnight task; Pete no longer pastes it) and OUTSTANDING.md (the running to-do list). Tell Pete what needs him from the digest in your first reply, and tick or remove items in OUTSTANDING.md as they are cleared.
3. If the user says work was done earlier today and you cannot find it, keep looking (other branches, `gh api repos/pete-maxhealth/maxhealth/branches`, recent events) and say plainly that you may have lost context. Never tell the user it does not exist until every branch has been checked.

## Release routine
- The version lives in one place: `const APP_VERSION` in maxhealth.html. Bump it, add a CHANGELOG.md entry, update tests that pin text.
- Release gate (Pete, 28/10/2026): test only what the change touched (its own persona test plus the neighbouring screens and every place the same thing appears), not the full sweep. Before pushing, a backup/restore path must be in place: tag the current `main` (e.g. `git tag pre-v<version> origin/main && git push origin pre-v<version>`) and say how to roll back (`git push -f origin pre-v<version>:main` only with Pete's OK, or revert the release commit). The full sweep runs overnight (scheduled task "MaxedHealth nightly tests") and is not a release gate. Since 17/11/2026 (Pete) the overnight run FIXES its own new failures automatically once the results are known (flake: report only; stale test or tools script: fix; real app bug: fix with the normal release routine; anything large, risky or a product decision: leave unpushed and say so) and sends Pete a next-morning note: what failed, what was changed and why. Nothing to triage by hand unless the note says it needs him. Known failures live in BACKLOG.md.
- Public "Coming soon" page (22/11/2026, Pete): `roadmap.json` is the source (public wording only). Every release: put `[roadmap:<id>]` in the CHANGELOG entry of anything that ships from it, add new ideas to `roadmap.json` when started, then run `python3 tools/build_roadmap.py` and commit `docs/coming-soon.html` + `docs/coming-soon.json`. The page moves shipped items to "Just shipped" and drops them after 90 days by itself; test p526.
- Push with `git push -q origin HEAD:main`. Then give Pete `bash ~/mh_autoupdate.sh` in its own code block.
- Commit trailers: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` and the `Claude-Session:` line.

## Running the tests (hard-won)
- All personas share ONE port (5757): never run two at once, and never run a single test while a sweep is running.
- A leftover `server.py` from a killed run keeps serving the OLD page on 5757 and gives false failures. Before any run: `ps -eo pid,args | grep server.py | grep -v grep`, and kill strays by PID. Never `pkill -f` a pattern that also matches your own command line; it kills your shell.
- Full sweep: `python3 -u tools/run_sweep_par.py <logfile> [workers=3] [timeout=240]` (as root). Each test runs in its own network namespace, so all keep port 5757 and run 3 at a time: about 27 min instead of ~75 (28/10/2026). Logs PASS/FAIL per test and ends with DONE. The old serial `tools/run_sweep.py` still works if namespaces are unavailable.
- Background jobs die when the workspace restarts; check the log is still growing.

## Reachability sweep (Pete, 27 Nov 2026: "bottom missing off the screen" happened five times)
- `tests/personas/p586_reachability_sweep.py` runs in the nightly sweep. It lints the source (no `height:100vh`, no `vh` cap without a `dvh` partner) and opens every main screen/sheet at 360x560, 360x640 and 412x740, scrolls each scroll box to its end and fails if content, a button or a full-screen overlay is still off the visible area or runs off the right edge. Every new screen, sheet or popup goes into `SCREENS` in that test when it is built. Verified to fail on v3.10.1533 (Library header) and on pre-1544 (vh lint).

## Keep going while work is outstanding (Pete, 4 Dec 2026: "we've lost so many hours where I thought you were still working and you'd just stopped")
- If OUTSTANDING.md (or the current task list) still has work Max can do, Max carries on with the next item. A progress note is not a stopping point: never end a turn with "next I'll..." or "I'm starting on X" without actually having started it in the same turn.
- Stop only for a good reason, and say which: (1) a step needs Pete (a phone command, a decision, an approval not yet given, a file only he has), (2) a decision that cannot be undone and could reasonably go either way, (3) something is broken and Max has tried the sensible fixes. Then say plainly what is blocked and what Max is doing in the meantime. Waiting on a long job is not a reason to stop; queue the next item while it runs.
- When something needs Pete, send the request, then keep working on everything that does not depend on him.
- Say honestly when work was not running. If a gap happened, say so, then pick the work back up. Never imply something is in progress when nothing is.
- Whenever there is a gap or a natural pause, send Pete the outstanding list (see below) before carrying on.

## Standing rules from Pete
- Dates are picked, never typed (Pete, 29 Dec 2026): anywhere the app asks for a date uses `<input type="date">` with class `modal-input`. Choices use the app's pill buttons (`hist-filter-btn`).
- Ideas must not vanish (Pete, 28 Dec 2026): the moment Pete raises an idea, fault or "later" item, write one line in OPEN_IDEAS.md (or OUTSTANDING.md if live) in the same turn and push. Tidying or archiving never removes an open line; only shipping it or Pete dropping it does. When asked what is next, read both.
- Compare Metrics is the standard for every card and detail screen (Pete, 30 Dec 2026): choose what is shown, the standard date chips with Custom, tap a point for that day, show/hide and reorder, choices remembered, "?" help, own targets, readable in every theme, and the same attention to detail.
- Accessible colour contrast is a MUST on everything, every time (Pete, 15 Dec 2026): text and controls meet WCAG AA (4.5:1 for normal text, 3:1 for large text and for icons and borders that carry meaning) in EVERY theme, light and dark, including accent, yellow and "muted" text. Check new screens with tests p191 and p729 to p732 (contrast sweeps), never trade readability for a look, and when a design choice would fail, pick the accessible colour and say so.
- Every new card needs show/hide and reorder controls.
- Never guess nutrition values or portions; a missing figure stays missing until he adds it.
- No ad or public page may link to the Premium page until it is live: Premium is "coming soon" with the Tally register-interest link.
- Keep personal health details out of the public repo and the app.

## Every new feature ships with all of these (Pete, 4 Nov 2026)
- Each new tile/card: show/hide, reorder, a Filter pill entry, a "?" for any text longer than a couple of lines, the standard date range where it has a period, and a Settings tile or entry.
- Styled like its neighbours: same class, size, icon, colour, position and wording as the existing control that does the same job (compare side by side in a rendered screenshot, light and dark themes).
- Findable: add it to the Settings/screen search list (label, key, keywords).
- Stays in step with the rest: AI context, reports, History, backup/export, the clinician/carer share (opt-in only, nothing shared by default), and language strings.
- Demo personas carry sample data for it, so it shows working in the demo.
- Docs: user guide, README/story page if it is a headline feature, CHANGELOG, BACKLOG.
- Videos: a new "floor" in the tour, a short clip, and a place in the right playlist. Prefer low-typing demos, and set any replaced version to Private, not deleted.
- Persona test walks it end to end (set up, use, undo, reload, neighbouring screens).

## The roadmap list is the development template (Pete, 22 Nov 2026)
- `roadmap.json` is the one master list: it drives the public Coming soon page, the video and playlist queue, documentation checks, translation gaps, the competitor map and the gaps list. `python3 tools/build_roadmap.py` writes `ROADMAP_WORK.md` from it (internal worklist): open design questions, the full "ships with all of these" checklist per item (auto-detected where the repo can tell), videos, guide, translations.
- Every new function, tile or card gets an entry with a "design" answer to each question in `DESIGN_QS` in `tools/build_roadmap.py` (graph link, overlap, "?", date range, retro, other places, reuse, share, AI, free or Premium) BEFORE it is built, and the template ticked as it ships. Read ROADMAP_WORK.md at the start of a feature and again before releasing.

## How every change is checked (Pete's standard, 24/10/2026)
- Before building: think the whole process through, including what it means retrospectively (past days, older data, other screens that show the same thing). List every place the same thing appears (Today, History, edit forms, calendar, copy/duplicate paths) and do all of them, not just the one he pointed at.
- Uniformity: a new button, chip, control or message must look and act like the existing ones that do the same job (same class, size, icon, position, wording, confirm/undo behaviour). Find the existing one first and reuse it; compare them side by side in a rendered screenshot, not from the code alone.
- Persona tests are part of building, not a later step: write a test that walks the whole process (set up, do it, undo it, reload, the neighbouring screens it touches) and run the targeted tests for everything it can affect. The full regression sweep runs overnight, not before a release (see Release routine).
- Say what was checked and what was not. Never tell Pete a change "landed" without having seen it render.
