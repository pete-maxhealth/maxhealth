# Open ideas and unfinished work (built 28 Dec 2026)
Every idea or half-finished job that is NOT done, one line each, so nothing lives only in an archive or a chat.
Rules: add a line the same turn Pete raises something; remove it only when it ships or Pete drops it; never tidy it away.
Sources: OUTSTANDING_ARCHIVE.md, BACKLOG.md, IMPROVEMENT_IDEAS.md, roadmap.json. Live actions stay in OUTSTANDING.md.
Lines are as the notes had them: not all re-checked against the app, so check the code before starting one.

## Small app faults
- "Monthly Summary" Copy-all-text button squeezed on a phone. (28 Dec: not squeezed at 360px on v3.10.1916; needs Pete to confirm on the phone before dropping.)
- p278 test: log bar 1px over its limit, long-standing.

## Guided start and help
- Weather tile has no "?" step in the guided start clip.
- "Where do I find..." pointer; guided practice on sample data (nothing saved).

## Ask Max and Insights
- A2 plain-words query builder: distinct / having / containing leftovers; move saved queries and correlations into Max.
- A3 wizard: goals, metrics, report, schedule.
- A5 one advice box that follows the chosen metrics; retire duplicates.
- A6 report links open the builder showing how the report was made.
- A7 recipe builder restyled to match Max.
- One digest of right / wrong / could improve, plus one ask-AI chat over everything.
- Max missed-phrase results into the nightly note; Hey Max wake-word tuning; downloaded-voice delay.
- Prompt library shared by tiles and Max.

## Layout
- C3 water and drinks grouped together, still separately controlled.
- C4 drill-down layers instead of long stacking.
- C6 trim overlapping Trends and Reports tiles.
- Undo everywhere still to do for supplements, symptoms, treatments, lab panels, routines, strength.

## Features raised, not built
- Recipe swaps and lighter cocktail swaps; drinks-only / food-only scope choice.
- Weather: pollen, air quality, tides.
- "Heavy day" next-morning nudge.
- Back-fill past How-are-you scores; all condition packs available offline.
- Week plan: choose shops, day type per day, roles per ingredient, re-fit on weight goal.
- Meal plan: fasting-window warning, fill-the-gap suggestions.
- Workouts: analysis view with larger route and zones, calendar dots, "possibly the same session" hint, share-my-walk picture.
- Day view split by where each value came from.
- Coach: weekly note in History, in reports and clinician share.
- History Select days: user guide, clip, search entry.
- PDF/photo pickers elsewhere (label and recipe photo).
- PC: default folder paths; phone and PC sync; family pantry share and succession; custom storage places.
- Retire the old CSV import screen.

## Videos and publicity
- Hero film "An ordinary week" (storyboard written). Promise sentence chosen by Pete 30 Dec: "See how your food, sleep and movement fit together, in one place." Karen is the main person (confirmed 7 Dec); Drinks has since been built, so the Saturday scene can be filmed.
- Flagship "One walk, one day"; Drinks video; Digest video (script on feature/digest-video).
- Re-record: hands-free with two timers where still old; clips on the old tune; 46 lines voiced but clips not re-recorded.
- Outreach list (check each group's rules first); YouTube subtitles in other languages.

## Business and housekeeping
- Register-interest page on pspence.co.uk before any ad links to it.
- ICO fee check.
- Old stale branches: delete only with Pete's OK.
- Native-speaker check of translations; long Settings help still English in places.

## If Premium takes off (Pete, 29 Dec 2026; wording as given, "p scaling" read as Premium scaling)
- Fully self-healing bug fixing, so the app is practically maintenance-free: failures found, fixed, tested and released with no one in the loop (builds on the overnight sweep that already fixes its own new failures; open question is what still needs a human sign-off, e.g. real app bugs and anything touching health advice).
- Premium scaling: capacity for many paying users (Worker and KV limits, AI and voice cost per user, allowances, support load) without manual changes.
- Automatic payment management: sign-up, renewals, failed payments, refunds, cancellations, and licence keys issued and revoked by themselves. Keep the go-live trigger (50 registered on the Tally form) and the rule that nothing public links to Premium until it is live.

## Ideas Max raised 29 Dec 2026 (Pete asked for new ones; none decided)
- Long-press shortcuts on the app icon (Log, Water, Ask Max).
- Share into MaxedHealth: send a label photo or recipe text from another app straight to Log.
- A "Rate on Google Play" link shown at a good moment (Google's built-in review pop-up needs native code).
- Home screen widget and Health Connect (both need native Android code, so a bigger job).
- Premium on Play: enrol in Google's billing choice programme (UK) before any in-app link to a web checkout, or use Play Billing.
- [ ] Layout polish pass (Pete, 29 Dec, after seeing Zepp Aura): consistent side margins and section spacing, one heading style, one card style, one message per card, starting with Today and Trends. Borrow the discipline, not their look; keep contrast (no faded text over pictures). 30 Dec: Today shipped v3.10.1937; Trends shipped v3.10.1938. Still open: Reports and other screens.
- [x] (v3.10.1931) Lab results from a photo or screenshot (Pete, 29 Dec): read NHS App results lists (name, date, value, unit, in/out of range), show them for checking, then save into Lab results by date. Today they are typed by hand.
- 29 Dec: single-result chart, demo Alex theme: the "Normal" pill looks red; check colour and contrast.
- [ ] 30 Dec (Pete): Zepp-quality graphics, not only layout: offer a second, more professional look (rings, area charts, stage bars, one drawn icon set) as a choice in Settings, keeping the current one. Concept picture sent 30 Dec, awaiting his view.
- [ ] 30 Dec (Pete): selectable design per card (e.g. rings and charts / bars and gauge / big numbers), plus more than a couple of overall graphic themes. Proposal sent: three independent choices (colour theme, overall style, design per card), starting with Weight, Food, Sleep and Steps. Look to be settled before the hero film.
- [ ] 30 Dec (Pete): every card to match Compare Metrics for flexibility and detail (standard written into CLAUDE.md). Start with Weight, Food, Sleep, Steps alongside the card designs.
- [x] 30 Dec: chart keys, gridlines, pale lines and clipped scales fixed (v3.10.1941).
- [ ] 30 Dec: Compare Metrics chart opens scrolled, so its "Date" label is cut to "ate" and its side title is off screen. Also detail screen "Days >10k" steps count uses a fixed 10,000, not your own target.
- [ ] 30 Dec: card designs shipped for Weight and Calories & macros (v3.10.1943). Sleep and Steps cards added (v3.10.1944). Own sleep target and Settings entry shipped (v3.10.1945). Overall styles already exist (Classic/Vital/Pulse/Forge). Reports headings tidied (v3.10.1946). Still: layout polish on Settings, Library, History, Shopping if wanted.
- Smart style (Pete, 30 Dec): shipped to every main screen, pop-up, sheet and chart screen (v3.10.1950-1954). Still to check on his phone: onboarding, History expanded days, anything he spots as plain.
- (30 Dec) RingConn's app now holds a persistent connection: keep it as a working example when looking at reminders and sync with MaxedHealth closed.
