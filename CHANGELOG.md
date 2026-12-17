# MaxedHealth Changelog — Phase 23 (v3.10.744 – v3.10.844, HEAD v3.10.844)

**Version numbering note:** two separate work sessions bumped versions independently and both landed on **v3.10.779** — one for the Nutrition History button-layout fix, one for the AI-recipe-card read-aloud button. Both sets of changes are genuinely in the file (confirmed directly, nothing was lost), it's purely that one version number was used twice in git history. Left as-is rather than rewriting already-pushed commits. v3.10.784's fix (the meat/fish combo-label bug) is also included despite being an earlier commit than 780 — the two sessions' version numbers don't stay in strict chronological order relative to each other, only within each session.

## v3.10.1852 (17 Dec 2026)
- Blood ketones, blood glucose and GKI (the GKI card's readings) are now columns in Build a question, so Ask Max answers "highest ketones this week", "lowest glucose this month" and "average GKI this week" (free Max). Blood pressure is not stored yet, so it stays unanswered. p762 extended and shown to fail without the columns.

## v3.10.1851 (17 Dec 2026)
- With Large text on, pop-up messages could sit off the right of the screen. The message width and position now allow for the text zoom (test p688, p712).
- The long-message box uses the phone's visible screen height (tests p585, p586).
- Ask Max: "what is my average protein this month" (and carbs, fat, calories, over a week or a month) gives your target, the gap and the number of logged days again (p675).
- "Verify across 3 AIs" help is translated again in the eight languages (p478).
- Tests only: p47, p161, p164 updated for the new message box and AI names.

## v3.10.1850 (17 Dec 2026)
- Ask Max (free, runs on the phone): "worst/best day for carbs, protein, fat, calories, steps or sleep this week/month", "show last week" and "find a recipe with chicken" (open History and Library), and "mute", "switch language to French" and "set carb limit to 30" (open Settings and change nothing, in case of a slip). Eight-language strings; p762 extended and shown to fail without the change.

## v3.10.1849 (17 Dec 2026)
- Ask Max understands everyday phrasing much better: "I weigh 82.4", "my ketones are 1.2" (open the box with the number, you tap Save), "I've just had...", "I walked 20 minutes", "I have a headache", "am I fasting", "highest/lowest/average/total carbs, protein, fat, calories, steps, sleep, weight", dark/light mode, text bigger/smaller, "plan my week", backup, reminders, reports, "who are you", "what is GKI". Nothing is saved or cleared by voice.
- Speech slips: the phone's recogniser hears "heylo" as "halo"/"hello" and "keto" as "key to" (checked with real speech-to-text on two clean voices, so it is the recogniser, not accents). Max now joins "key to" into "keto" and offers "Did you mean Keto Breakfast", instead of listing every food with "to" in it.
- Eight-language strings for the new answers. Tests p762 (new), p680.

## v3.10.1847 (16 Dec 2026)
- **Long messages no longer run off the screen.** Any message over about 100 characters that has no Undo button now shows in a full-width box that cannot be wider than the screen, stays long enough to read, and closes with a tap or the ✕. Short messages and messages with Undo are unchanged.

## v3.10.1846 (16 Dec 2026)
- **Max "Ask anything" ?: the explanation now opens in place** under the heading, like every other "?" in the app, instead of as a pop-up toast that ran off the right of Pete's screen (three attempts at sizing the toast did not fix his phone).

## v3.10.1845 (16 Dec 2026)
- **Long hint toasts stay on the screen (second fix).** After the toast is shown it is measured, and if its right or left end is outside the narrowest width the browser reports it is pulled back in and centred. Pete's phone still showed the right end of the Max "?" hint cut off after v3.10.1833.

## v3.10.1844 (16 Dec 2026)
- **Max sheet: the scroll arrows no longer sit over the "Ask anything" chips.** The chip row keeps clear of the up/down arrows on the right edge (Pete's phone screenshot).

## v3.10.1843 (16 Dec 2026)
- **Food search sheet has the standard footer.** A short help line, a guide link and the "Log a meal from your library" clip, at the end of the search sheet, like the other sheets.

## v3.10.1842 (16 Dec 2026)
- **Saved reports and Check-in reminder clips linked.** The "?" beside Report Profiles and beside the check-in time now each show the matching short video under "Try it first". The check-in time gained a "?" saying when the nudge appears.

## v3.10.1841 (16 Dec 2026)
- **Two new Shorts linked from the app.** The Max sheet now has a "More videos" clip (Ask your own data a question: Guide me), and the Calories & macros "?" help links the Nutrients layer clip. Both clips are public.

## v3.10.1840 (16 Dec 2026)
- **Example text no longer names a real company.** The Report Profile name box and the organisation name box showed "e.g. PEMFiT" as their example; they now show "e.g. Clinic visit report" and "e.g. Riverside Clinic" (the example appears in the saved-reports video). Wording only, no behaviour change.

## v3.10.1839 (16 Dec 2026)
- **Voice sheets finished the same way as the rest:** "What you can say" and "Voice add to library" now have the help line, Read how it works and More videos on YouTube footer, and the voice-add sheet has the same Max look as the other sheets. Test p743 extended (fails without the footer); p13, p39, p475 and the reachability sweep p586 pass. Two strings in 8 languages (machine-written).

## v3.10.1838 (16 Dec 2026)
- **Search jumps can be undone (C4).** When a search result re-shows a card you had hidden, the message now has "Hide it again"; when it clears a topic filter to reach the section, it has "Put it back". Nothing is offered when search changed nothing. Test p760 (fails without the Undo); the search-jump tests p50, p155, p157, p343, p440, p512 and p757 pass. [roadmap:max-redesign]

## v3.10.1837 (16 Dec 2026)
- **Max "Did you mean" for foods that sound close.** Said "log Halo breakfast" and the phone had heard Halo for Heylo: when the library has no match, Max now also lists foods with a word that is close (same first letter, at most two letters different, 4+ letters) so you can tap Heylo and get its amount screen. The "Add as a new food" button stays. Nothing is logged until you confirm. Test p759 (fails without the suggestion); p606, p671, p674, p680, p684, p704 and p715 pass. One new string in 8 languages (machine-written).

## v3.10.1836 (16 Dec 2026)
Max: the meal word in "log Heylo breakfast" now sets the time as well as finding the food (Pete Spence, 16 Dec: "It has to. I often search for breakfast"). Breakfast logs at 08:30, brunch 10:30, lunch 13:00, snack 16:00, dinner or supper 19:00, never later than the time now, and a toast says so when the amount screen opens. It lasts 10 minutes, applies to today only, is dropped if the amount screen is closed, and a food really named with the word (Breakfast Bar) is not treated as a slot. The time can be edited in the log as always. Test p606.
Rollback: branch backup/pre-v3.10.1836 (revert the release commit).

## v3.10.1835 (16 Dec 2026)
New: pick your own AIs for the food check [roadmap:my-own-ais]. Settings > AI Provider > My AIs for the food check lets you add Claude, ChatGPT or Gemini with your own key, or any other service that takes an OpenAI-style request (its address, a model name, a key if it needs one). Tick which ones answer Verify across AIs (Library edit, Log/History edit, Recipe add, the meal preview check); they are asked straight from your device, in parallel, and your provider bills you, not the shared account. Each has Test, move up/down and Remove (with confirm). With none ticked the shared Claude, Gemini and ChatGPT check works exactly as before. The comparison, agreement note and average now cope with any number of answers. Keys are stored under mh_myais_keys, left out of backups, transfers, reports and the share by the existing "key" skip rule (test p605 proves it). Not changed: Premium, the shared account's daily cap, the main Provider buttons.
Fix (Pete, 16 Dec: "log Heylo breakfast" would not find a food he had renamed Heylo): Max now drops a meal word (breakfast, brunch, lunch, dinner, supper, snack, with or without for/at/as/in) when the whole phrase finds nothing, before it tries the brand-in-front step, which used to drop "Heylo" and match any food with "breakfast" in its name. The no-match message and the Add button now offer the clean name (Heylo), not "Heylo breakfast". Test p606.
Rollback: branch backup/pre-v3.10.1835 (revert the release commit).

## v3.10.1834
- **Carer link from a saved report:** the report ticks what the link shows to match it (never food names), says what a link cannot show, and offers Undo. Nothing is made or sent until you check the ticks and make the link. [roadmap:carer-link-from-report]

## v3.10.1833
- **Fix:** a long hint or message (for example the Max "?" popup) could be slightly wider than the visible screen on a phone and clip at both edges. The toast is now sized and centred on the visible part of the screen. Test p758 (fails without the fix). Not reproducible with the workspace's emulated screen, so the cause on the phone is inferred (layout wider than the visible screen): please confirm on the phone.

## v3.10.1832
- **Fix:** the Statistics Explain box (v3.10.1830) borrowed the full-screen sheet style, so on a phone it was a tall box with the text squeezed into a thin column. Now the text runs full width with the Explain button beneath it. Test p756 now checks the box's height, text width and button position (fails on the old layout).

## v3.10.1831
- **Search jumps now leave a way back (C4).** Jumping to a section from search remembers the screen *and* how far down you were, even when the section is on the same screen; the top-left ← returns you to that spot. The back arrow after any screen change also restores your scroll place. [roadmap:max-redesign]
- Tests: new p757 (both halves proven by mutation); back-arrow tests p81, p416, p418, p489 and the search-jump tests p50, p155, p157, p343, p440, p512 pass.

## v3.10.1830
- **Statistics: one Explain box at the top** that reads whatever statistics are showing (up to six) and gives one plain-English read. Change the filter or search and it reads the new set; an answer already given is shown again instantly without asking the AI twice. The per-card Explain buttons stay. Hidden when nothing matches. [roadmap:max-redesign]
- Tests: new p756 (fails when the cached re-show is removed). Two new strings in 8 languages, machine-written.

## v3.10.1829
- **Help line on the lab panel sheet**, at the end of the form.

## v3.10.1828
- **Help lines on four more sheets** (add a food, save to library, GKI reading, weight): one line, the guide link and YouTube, as on the other sheets.

## v3.10.1827
- **Build a question has example pills** that fill the form and answer at once, and each result says what you can type or say next. The saved-questions card says how to run one by name.

## v3.10.1826
- **Saved report PDFs show the chart** for each question that is grouped or saved as a chart.

## v3.10.1825
- **Save as PDF under a Build a question result:** the question, the figure, the chart and every value, to keep or send.
- **Act on the result by typing or saying it:** "save as PDF", "add to report", "show in statistics", "save this question".
- **Fix:** the SORT box cut off "highest first" on a phone.
- Test p755.

## v3.10.1824
- **Max sheet: "My saved questions" card.** Once you have saved one, it is listed there and a tap runs it.
- **Run a saved question by typing or saying it** (its name, or "run" and some of its words). Running one from anywhere now lands on the answer.
- Test p754.

## v3.10.1823
- **Build a question takes a second condition, joined with AND or OR** (for example carbs below 30 and steps above 8000). It carries into saved prompts and saved reports. Statistics still takes one condition and says so.
- Test p753. New words machine-written in 8 languages.

## v3.10.1822
- **Max sheet: the cards are shown as examples.** The heading "What I can do" is now "For example", with a line saying it is not the full list, and the quoted phrases start "e.g.".

## v3.10.1821
- **Build a question > Show in Statistics** now opens the question itself: grouped by day, week, month or weekday, with or without a condition, over the same days (today left out). Where Statistics cannot show something (note text, HAVING, counts by group, some measures, tag plus condition) it says so instead of charting something else.
- **Fix:** a measure Statistics does not have could open as a calories chart.
- Tests: new p752; p739 step 10b updated (no condition used to show a hint).

## v3.10.1820
- **Build a question has a Back button** (top and bottom), returning to the Max cards with your choices kept.
- **Layout on narrower phones:** row labels line up with their first box, and the NOTES hint fits.

## v3.10.1819
- **Build a question: "different values" and "notes containing".** SHOW can now count how many different values a measure had, and a NOTES box keeps only days whose notes contain your text (any case). Both carry into saved prompts and saved reports. Statistics cannot filter by note text yet, and says so.
- **Fix:** a grouped "number of days" list no longer shows the measure's unit after the count. The SHOW and WHERE boxes are wide enough to read their choices.
- Test p751. New words machine-written in 8 languages, native review wanted.

## v3.10.1818
- **Code comments only (nightly sweep).** Seven recent comments named the developer without the surname (test p64). No behaviour change.

## v3.10.1817
- **Max "Guide me" wizard** (8th card on the Max sheet): four plain steps (what you want to find out, which measure, for which days, an optional or required condition) that end in the same Build a question screen with the answer worked out. Goals: average, unusual days, week-by-week pattern, weekday pattern, count of days. A question that needs a number refuses politely until one is typed. Back works at every step. [roadmap:max-redesign]
- **Reminder after adding a question to a saved report**: choose Weekly / Fortnightly / Monthly / No reminder. It only reminds; you still send the report yourself.
- **Fix:** screen footers no longer sit under the Max mic button (indented to clear it). Test p743 fails without the fix.
- Tests: new p750 (wizard end to end, checked against worked-out numbers; fails when the condition operator is mutated). Strings machine-written in 8 languages, native review wanted.

## v3.10.1816
- **Reports > Summary gets a "Go deeper" row**: chips for Insights, Monthly Summary and This week at a glance, each opening / scrolling to that tile (a chip only shows if its tile exists for you). **Patterns & routine** (Trends) and **Fasting & when you eat** (Reports) now point at each other. Tile-overlap audit step 2 (C6).
- **Fix:** the help / guide / YouTube footer sat below each screen's scroller (so it stayed on screen while the content scrolled behind it). It now lives inside the screen's own scroller, at the very end. Tests p749 (new), p743 (extended), p748; each fails without its change.

## v3.10.1815
- **Reports > Insights & what moves what now shows only what needs a look.** Lines that are fine fold into one "On track" line (with the figures); anything off gets a full line with a **See the detail** link that opens and scrolls to the tile holding it (weight, sleep, summary). "Nothing here needs a look" when all is well. First step of the tile-overlap audit (C6).
- **Fix:** the help / guide / YouTube footer on Reports and Trends could end up in the middle of the page, because those screens re-order their tiles after it was added. It is now kept last. Tests p748 (new), p743 (extended); both fail without their change.

## v3.10.1814
- **Minimise / Expand and scrolling for long read-outs, including the research digest, for every condition.** The small bar under any output (Select all, Copy) gains **Minimise** (shrinks the output to a few lines; Expand brings it back) once the text is long, and an output of more than about a page scrolls inside itself instead of pushing the screen down. Applies to every output the bar covers (research digest entries, Monthly Summary, AI answers, reports). Editing a research entry always opens clear of the clipped frame. Test p747 (fails without scroll / minimise); p586 now skips these in-page scroll frames.

## v3.10.1813
- **The Max icon shows its name like the others.** The other top icons show their name underneath when chosen; Max opens a sheet rather than a tab so it never did. It now shows MAX under its icon while the sheet is open and loses it when you close. Test p746 (fails without the change).

## v3.10.1812
- **Saved reports can carry questions from Build a question.** New 📄 **Add to a saved report** button in the builder (creates "My report" if you have none, adds straight in if you have one, shows a chooser if several). The report wizard's last step lists your saved questions to tick or untick, and the report list says how many each holds. When a report is made, each question is worked out from your own days and added to the text, the CSV and the PDF. A report with questions and no treatment now works. Test p745 (fails without the questions section).

## v3.10.1811
- **Build a question: 📊 Show in Statistics.** With a condition (or a tag) set, the button closes Max and opens Statistics filtered to the days the question picks out, the same view a saved question's Chart button gives. With no condition it says so instead. Test p739 (10a/10b, fails when the hand-off is removed).

## v3.10.1810
- **Quick up / down arrows on every long bottom sheet**, the same round arrows as the rest of the app (↑ appears once you scroll down, ↓ until you reach the end). One pair moves between sheets. Test p744 (fails without the arrows).

## v3.10.1809
- **Same help line, guide link and YouTube link at the bottom of the main screens** (Trends, Statistics, Reports, History, Library, Log, Shopping, Move, Supplements, Settings). Wrapper views are skipped so nothing repeats under each sub-screen. Strings in 8 languages (machine-written). Test p743 extended.

## v3.10.1808
- **Help line, guide link and YouTube link under every bottom sheet** (Max, Saved prompts, Search, Recipe builder, recipe pickers, Try something new, Go to date, Log missed day, Paste meal). One list (`MH_SHEET_FOOT`) holds the help text, guide section and clip; with no clip the channel link shows. YouTube hidden offline. Strings in 8 languages (machine-written, native review wanted). Test p743 (mutation-checked).

## v3.10.1807
- **All bottom sheets now share the Max look** (glow top, accent edge, shadow): Search, Saved prompts, Voice commands, Go to date, Log missed day, Paste meal, Library picker, Try something new, the recipe-library picker and the confirm/choice sheet. Styling only; no behaviour changed. Checked: reachability sweep p586, sheet tests, light and dark screenshots.

## v3.10.1806
- **Recipe builder restyled to match Max.** Same glow header with a round icon, sticky title and close, same panel. Nothing else changed. Checked: recipe tests p22, p393, p578, p622, p372, light and dark screenshots.

## v3.10.1805
- **One list of saved questions.** Questions saved from Max's "Build a question" and the old Reports range / tag queries now live in one list (Saved prompts). Old saved queries move across automatically (once, no duplicates); correlation (treatment) queries stay as they were. Reports > Questions shows the whole list with Run (opens in Max), Chart (Statistics) and delete. Tests p739 (migration, one list, mutation-checked), p515, p541.

## Worker file, 15 Dec 2026 (not an app release; worker.js only, NOT YET DEPLOYED)
- Spoken answers (/tts) cost cap, from the worst-case cash review. The old rule was 120 pieces a day per device with no licence check and no overall ceiling; device codes are self-made, so that did not bound the bill. Now: a valid Premium licence gets `ttsDailyLicence` (60) pieces a day, a device without a licence `ttsDailyFree` (20, enough to try the preview), and ALL devices together `ttsMonthly` (2500 a month, about $22-35 at most). All three are adjustable at /admin/limits without redeploying. If the counters are unavailable the voice fails closed (the app falls back to the phone voice).
- Test tests/worker/worker_tts_caps.mjs fails on the previous Worker (65 pieces allowed, no monthly counter) and passes; worker_allowance, worker_ping, worker_stream, licence_worker, licence_devices, verify_token, xfer_worker_test and p128 pass. Rollback: Cloudflare Deployments tab, version bf50d5af, Rollback.

## v3.10.1804
- The original Reports query builder is retired (Pete, 15 Dec 20:21: "Retire, or we'll create more duplication"). Its controls (metric / test / value boxes, Run Query, results table, save box, the Available columns reference) and its code (runReportQuery, getMergedHistory, saveReportQuery and friends) are gone; "Build a question" in Max does all of it (same six tests, tag, group, having, number / chart / list). On Reports, the section is now "Questions": the Max button, a short note, and the list of questions saved before. Run on an old saved range or tag query opens it in Max with the same test and the same days (a custom date range was never stored with the query, so those run over all days; 60 days is now an option). Treatment correlation queries (for example "EMF vs Heart Rate") still come from the Treatment sessions section and still run there; one whose treatment has since been deleted now reads "(treatment removed)" instead of "(deleted)". Statistics' Chart button is unchanged. 4 new strings in 8 languages.
- Retired test: p616 (the old builder's early-warning rule; nothing left to warn). Changed: p515 (tag save step now checks the conversion), p13 (no longer calls the removed function). p739 gains saved-query, label and "old controls gone" checks. Neighbours p343, p370 (same 5 review lines), p541, p39, p741, p738, p680, p586, p131.

## v3.10.1803
- The old Reports > Query builder is folded into Max (Pete, 14-15 Dec: "move the various query stuff there, it's an obvious home"; 15 Dec 19:36: "still seeing the old one"). "Build a question" now does everything the old filter did: WHERE has the same six tests (above, below, equal to, between, has data, has no data) plus a TAGGED box (days carrying a tag), on top of group by, having, sort and number / chart / list. On Reports the Max button is first and the original controls sit in a fold ("The original filter") that is shut by default; the Saved queries list below it is unchanged. 13 new keys in 8 languages (native review wanted). Still not built: distinct, free-text "containing" for notes, moving the Saved queries (and the correlations) into Max, deleting the original controls.
- p739 extended with known tagged days and known no-steps days (fails if the tag or has-data test is wrong). p616 opens the fold first. Neighbours p343, p370 (same 5 review lines as before), p515, p541, p39, p741, p738, p680, p586, p131.

## v3.10.1802
- Water and Drinks sit together (Pete's C3, second half, 14 Dec: "Water and drinks sit together but stay separately controlled"). They were already next to each other in the default order; now, while both show and nothing sits between them, they join into one block (no gap, joined corners). Each keeps its own hide, move and fold controls, and hiding or moving either one splits the block back. Not changed: the quick-add buttons on the Water card are tight at 390px wide (labels cut to "+ G…"); noted in OUTSTANDING.
- Test p742 (fails without the join). Neighbours p638, p639, p36, p89, p740, p586, p131.

## v3.10.1801
- Search finds the Nutrients card and Calories & macros (neither had a search entry): asking for Nutrients unhides it if needed and opens its layer behind Calories & macros. The new Max words (verb cards, "Build a question", group by / having, day names), the "WHAT I CAN DO" heading and the Nutrients layer button and switch are now in all eight languages (79 new keys, machine-written, for native review; one side effect: very short keys such as Open, Log, Add, Run, days and total are now translated wherever those exact words stand alone). The builder's sentence now translates the column names too.
- Tests p740 (search jump added; fails without the hook), p741 (all eight languages plus a German render). Neighbours p738, p739, p680, p139, p475, p131.

## v3.10.1800
- Nutrients moves behind Calories & macros (Pete's C3, 14 Dec: "Nutrients should sit with calories and macros, maybe behind the title as a clickable layer that sits over the 4 boxes and is dismissed with a close button"). A "Nutrients ›" button in the Calories & macros title opens the Nutrients card as a layer over the four boxes; the standard X closes it. Open or shut is remembered. The Nutrients card keeps all its own controls and its Filter entry (hide it there and the button goes). Settings > Setup has a switch to make it its own card again, in its old place. Reset layout closes the layer. Not done: Water and drinks together but separately controlled (C3's second half), the search jump to the layer, 8-language strings for the button and switch.
- Test p740. Neighbours p196, p89, p36, p455 (now sets the switch off to test the card as its own card), p527, p533, p586, p131.

## v3.10.1799
- Max "Build a question", more of Pete's A2: GROUP (each day, week, month or weekday) and HAVING (keep only groups whose value is above or below a number), so "average protein for each week, keeping weeks above 120, as a list". Reports > Query builder now opens with a "Build a question in Max" button (Pete, 15 Dec 19:36, saw the old Reports screen and said it was still the old one; his 14 Dec note asked for the query tools to live in Max, so the old controls stay below for now until the two are merged). Still not built: distinct, "containing" text, the old Reports builder folded into Max, the new words in 8 languages.
- p739 extended (weekly averages and HAVING against an independent calculation; fails if weeks start on Sunday). Neighbours p515 (its "Chart" button lookup matched the new button's label, label shortened), p13, p39, p586, p131.

## v3.10.1798
- Ask Max, stage 2: "Build a question" (Pete's A2, the SQL-style constructor, in plain words). A new card on the Max sheet opens SHOW (average, total, highest, lowest or number of days) of any numeric column, FOR the last 7 / 14 / 30 / 90 days, a year or all days, WHERE one optional condition (above, below, equal to), SORT and top 5 / 10 / 30, AS one number, a bar chart (with a text label for screen readers) or a list of days. It reads the same columns as Reports > Query builder and the same day totals, today excluded as a part-logged day, and does not depend on the Reports date range. "Save to prompts" stores it once in Saved prompts; running that saved prompt opens it in Max and shows the answer instead of sending text to Ask AI. Not yet: "only distinct" and group-by (they need a second kind of answer), the new words in the 8 languages (English for now), results links into the Reports builder.
- Test p739 (checked against an independent calculation from state.history; fails if the average is off by one day). Neighbours p738, p671, p680, p714, p586, p131.

## v3.10.1797
- Ask Max screen, stage 1 of the redesign Pete asked for on 14-15 Dec (he saw it was still the old one, "the background is white and not in the same style as the rest of the app", and "open this / open that should be 'open' whatever"). The Max sheet now uses the app's own background with an accent glow at the top (it was a flat white `--surface` slab in the light theme), a round "M" mark by the title, and "What I can do" is six verb cards: Open [a screen] (one card whose slots are every screen Max knows, 14 today), Log [a food] and Add [food] to the shop (start the sentence for you), How much [nutrient], Show / hide [a card], Ask [about today]. All the old phrases are still reachable (the Saved prompts group and the search still read MH_MAX_SAYINGS). The Premium "Ask anything" block is unchanged. Not done yet (stage 2): the plain-words query builder, the recipe builder in the same style, strings in the 8 languages for the new card words (they show in English until then), and the other ten bottom sheets still use the flat panel.
- Test p738 (fails on v3.10.1796). Neighbours p671 (now counts cards), p679, p680, p714, p586, p131.

## v3.10.1796
- "Log your treatments and symptoms" reminder (audit finding 4) and an "On now" line (finding 5). Settings > Notifications has a new row, off by default, with a time (20:00). It fires once, at that time, only if you have a treatment or symptom set up AND nothing is logged yet today; the wording follows what exists ("treatments and symptoms" / "treatment" / "symptoms"). Tapping opens Today. No advice wording. The Notifications card now ends its status line with "On now: water, report due, ..." (or "None switched on yet."), so one line shows everything that can notify you and what is on.
- Test p737 (fails on v3.10.1795). Neighbours p700, p734, p34, p55, p190, p308, p116, p586, p191, p111, p131 pass. Not looked at rendered.
- Not done: per-treatment times (one daily check-in instead); closed-phone push (Premium, not started).

## v3.10.1795
- Written summary in a Report Profile (Pete chose option (a), 15 Dec). The profile wizard's last step asks "Add a written summary at the top?" (No by default). Yes puts a short system-written summary above the numbers in the shared text and the PDF: days logged out of the period, the average kcal / protein / carbs / fat per logged day, your targets, and "From logged figures only. Nothing is estimated." No advice wording, no AI. Period follows the schedule (7, 14 or 30 days).
- Fix: the wizard only asked "Which day?" for weekly. Fortnightly and monthly silently used Sunday, which the new report-due reminder would have followed. It now asks for all three.
- Saved-reports button in Make a report now matches the neighbouring buttons (p308 caught a font-size difference).
- Test p736 (fails on v3.10.1794). Neighbours p112, p735, p734, p709, p586, p191, p111, p131, p308 pass. Not looked at rendered; the PDF layout with a summary has not been opened (no PDF viewer here).
- Not done: Max's write-up (Premium) as an alternative to the system summary; profile feeding the carer link.

## v3.10.1794
- Saved reports inside "Make a report to hand to someone" (Reports) [clinical audit finding 2, first half]. Your saved Report Profiles are listed there (hidden when you have none), each with "Generate now" (the same generator as Settings > Report Profiles), when it was last sent, and a "Make a new saved report" link. One place to make or send a report. The two engines stay separate on purpose: Export (Personal / Clinical / Custom) writes a summary; a profile is a treatment before/during/after comparison with PDF and CSV.
- Test p735 (fails on v3.10.1793). Neighbours p112, p16, p394, p518, p709, p734, p586, p191, p111, p131 pass. Not looked at rendered.
- Not done (needs Pete's shape): the written-summary switch inside a profile; a profile feeding the carer link.

## v3.10.1793
- Allowances card, found by Pete on his phone (15 Dec): it showed no amount at all. Cause: the live check needs the new Worker file, which is not deployed yet, so the check failed and said only "Couldn't check just now". Now, when the Worker answers 404/405 (older Worker), the card says so plainly: "The live count needs a server update that is not installed yet. Your count shows after your next AI answer." The count itself still appears after any AI answer (the old header path). The real fix is deploying worker.js. p733 covers the older-Worker message.

## v3.10.1792
- "A report is due to send" notification [roadmap:report-due-notification]. Report Profiles already stored a weekly / fortnightly / monthly schedule but nothing ever prompted. Settings > Notifications has a new row (off by default) with a time (default 09:00). On a profile's weekday, at that time, you get "Your weekly report for <name> is ready to send." once; tapping it opens Reports. Not sent for 'none', not before the time, not if sent within the interval, not for a profile made in the last 20 hours. Sharing the report sets lastSent as before, which stops it.
- Test p734 (fails on v3.10.1791: setting missing). Neighbours p700, p34, p55, p190, p308, p586, p191, p111, p131 pass. 8-language strings added. Not looked at rendered; the row copies the water and what's-left rows exactly.
- Audit: AUDIT_CLINICAL_SURFACES.md also records audit 2 (new-food routes): every creator offers Search online / Try AI / Scan / Read a label with typing last; no change needed.

## v3.10.1791
- Fix to v3.10.1790 found by the full sweep (stopped at 410 of 733): the allowances card checked the Worker when it scrolled into view, and in a place with no route to the Worker that failed call made the app think it was offline, so chat would not send. p01, p33, p44, p373 and p386 failed because of it (all pass on v3.10.1789 and now). The card now checks ONLY when you tap Check now, when a request is refused for credit, in Report a problem and in the Health check. p733 now fails if anything checks at launch or when Settings opens.
- Also found: p278 (row leaves when complete: "the bar stays small") already failed before today; p48 and p133 passed when re-run (timing).

## v3.10.1790
- "Your allowances" card (Settings > AI Provider) [roadmap:credit-left-visible]. Shows AI answers left, spoken answers left today, and a plain note when spoken answers are paused for everyone until next month. "Check now" (the only manual check; nothing runs at launch or in the background) asks the Worker (new read-only GET /allowance) and spends nothing; if it cannot, the last known counts stay and say so. The old one-line "AI answers left" and the "Help keep it free" Ko-fi card now live inside it; the Ko-fi footer says the allowances are paid for by me, not by ads or your data. A "?" explains the rules in a few lines. Hidden Ko-fi in the Play build and demo as before.
- When credit is the reason something stopped: a refused request (429) re-checks by itself; Report a problem first says "your allowance looks used up, that is not a fault" (with a button to report something else); the report text and the Health check gain a Credit / ALLOWANCES line.
- Worker: GET /allowance (device + licence headers), tested by tests/worker/worker_allowance_status.mjs (fails on the previous Worker). NOT YET DEPLOYED: until it is, the card shows the last count from your last AI answer and "Couldn't check just now".
- Test p733 (fails on v3.10.1789: mhAllowanceCheck undefined). Neighbours p127, p134, p485, p191, p729, p308, p520, p586, p111, p139, p131, p64 pass. Looked at the card rendered in midnight and light themes.
- Not done: reorder/show-hide are the AI Provider section's own (the card is inside it); the Max sheet does not show the credit message yet.

## v3.10.1789
- Accessible colour contrast in every theme (Pete, 15 Dec: "a must every time"). Measured on 11 screens in all 5 base themes and all 3 visual styles (15 combinations): 382 groups of text below WCAG AA before, 0 now. Text colours (muted, secondary, red, blue, green, yellow, accent) deepened in dark themes where needed and strongly darkened in the Light theme; hard-coded inline colours remap to accessible ones in Light; text on accent fills uses a new `--on-accent` (black or white, whichever reads best).
- Custom accent colours are no longer refused as "too dark/too light": your pick is kept and shown on the swatch, and the colour actually applied is nudged just enough to read (5:1 or better).
- Tests p729 (base themes and custom accents), p730, p731, p732 (Vital, Pulse, Forge styles); p729 fails on v3.10.1788 (41 findings on forge). Neighbours p191, p229, p308, p37, p427, p453, p457, p520, p586, p712, p131 pass.
- Not covered: contrast of charts, bars and icons, text on images or gradients, disabled controls, custom accent text on tinted fills.

## v3.10.1788
- Max cupboard counts, from your own screenshots (15 Dec). "How many tins of tomatoes do I **currently** have" went to the AI, which said it could not see your kitchen, because the cupboard read-out (v3.10.1698) did not allow "currently / still / now". It now does, and also answers "how many tins of chopped tomatoes are in the cupboard", "do I have any chopped tomatoes" and "have I got any stock cubes beef" (any word order, plurals ignored) from your own stock counts, free and Premium alike. "Do I have any X" is only answered when X is a cupboard item, so "do I have any meetings" is left alone. Nutrition questions ("how many steps do I have left") are no longer mistaken for a cupboard item, and with Cupboards & stock switched off Max does not answer counts.
- The green "Listening for Hey Max, heard: ..." note cut what the phone heard at 40 characters ("... to my s"); it now keeps 120 (up to three lines). Display only.
- Test p728 (fails on v3.10.1787 with 8 findings); neighbours p216, p228, p284, p685, p705, p702, p725, p720, p721, p711, p131, p64 pass. Looked at: a rendered 390 px screenshot of the longer note (dark). Not checked: real speech on a phone. Rollback: revert this release commit.

## v3.10.1787
- Monthly Summary: the "Copy all text" and read-aloud (speaker) buttons now share their row properly. At 390 px wide the speaker button had stretched to 249 px and squeezed Copy to 59 px; Copy is now full width beside a small speaker button, same as the Reports Ask AI answer row. Layout only; no change to what the buttons do.
- Test p724 gained a width check (fails on v3.10.1786 with widths 59 / 249); neighbours p47, p524, p531, p315, p586, p131 pass. Checked in a rendered 390 px screenshot (dark theme); light theme not looked at. Rollback: revert this release commit.

## v3.10.1786
- **Live conversation, stage 1b: Max starts speaking while the answer is still being written** (IMPROVEMENT_IDEAS B7, `[roadmap:one-door-ask-max]`). For Premium Max with the cloud voice, once the streamed reply has its first full piece, that piece is sent to the voice straight away and plays while the rest arrives; the remaining pieces follow as before. Stop speaking during a stream also stops the rest of the answer being spoken. Short answers behave as before.
- Not covered: the "phone voice" setting (`mh_max_cloud_voice` = local) still speaks after the full answer. Not checked on a real phone: needs Pete's ear (does the voice start sooner?).
- Test p727 (fails on v3.10.1785: the live-speech helpers do not exist); neighbours p702, p703, p713, p718, p725, p726, p64, p131, p685 pass. Rollback: revert this release commit.

## v3.10.1785
- Nightly fix (15 Dec). Seven code comments added in recent releases named the developer without the surname; now Pete Spence. Comments only, no change to what the app does.
- Test p685 updated for v3.10.1771: Max now questions a similar food you already hold before adding it, so the test checks that warning and then tests the shop questions from a clean cupboard.
- v3.10.1784 is skipped here: that number is on the parked, unreleased live-voice branch, which needs the next free number when it ships. Rollback: revert this release commit.

## v3.10.1783
- **Live conversation, stage 1: streaming** (IMPROVEMENT_IDEAS B7). Premium Max now shows its answer as it is written, word by word, instead of "Thinking…" until the whole reply is ready. `callHealthAI` gained an optional `onText` callback (it asks for a streamed reply and reads the server-sent events, including ones split across network chunks); only Max's conversation uses it so far. A server that does not stream, which is **today's deployed Worker**, still works exactly as before (whole answer at once), so nothing changes for anyone until the Worker is updated.
- **worker.js changed but NOT deployed**: when the app sends `stream:true` (and no web search) the Worker forwards the stream flag to Anthropic and passes the stream straight back; every other call is untouched. Allowance counting is unchanged (it happens before the call). Deploy = paste worker.js into the Cloudflare dashboard as before; rollback = previous active version (see OUTSTANDING.md, 12 Dec entries). Until then streaming simply does not happen.
- Speech still starts when the whole answer has arrived (stage 1b, starting the voice on the first sentence, is next).
- No new language strings.
- Tests: new p726 (progressive text incl. split chunks, stream flag only with onText and never with web search, non-streaming server still fine, mid-stream error, Premium Max shows a partial answer; verified to fail on v3.10.1782) and tests/worker/worker_stream.mjs (verified to fail on the old Worker); the other Worker tests and the tests that touch the AI call path pass (p09 needs its longer timeout). Not checked: the real Worker or Anthropic, a phone. Rollback: revert this release commit.

## v3.10.1782
- **Live conversation, stage 2** (IMPROVEMENT_IDEAS B7; Pete 15 Dec). Max now has a **Stop speaking** button under the input, shown only while it talks (it quiets the phone voice and the Gemini voice, and Max then listens again if you had spoken). And Max understands the way people end or interrupt a chat: "stop", "be quiet", "enough" quiet it; "thanks", "thank you", "that's all", "bye" end the conversation (it stops listening, answers "Okay. I am here when you need me.", and in Premium never makes an AI call for them). Longer sentences that merely contain those words are not caught.
- Honest limit: talking OVER Max (barge-in) is not possible on many Androids, because they silence the speaker while the mic is open (the existing code already works around that). Stage 1 (speaking while the answer is still being written) needs the AI Worker to stream and be redeployed: a Pete step, not started.
- 3 new language strings x 8 (tools/lang_add_max9.py).
- Tests: new p725 (button shown only while speaking; Stop quiets and hides; stop and ending phrases; longer sentences not swallowed; Premium thanks makes no AI call; verified to fail on v3.10.1781); the 8 other tests that touch Max routing or speech pass. Rendered at 390 px, dark and light. Not checked: real speech, the mic, a phone. Rollback: revert this release commit.

## v3.10.1781
- **One door, step 5** [roadmap:one-door-ask-max]. A written Monthly Summary now has **Talk this through with Max** on its own full-width row under Copy all text / read aloud (Premium or the preview switch only; hidden until a summary exists). It opens Max with the summary text as context. The summary, Copy and read-aloud are unchanged. This finishes the tiles in the one-door audit: Max, Explain, What moves what, Compare, Timing advice, Coach, Reports Ask AI and Monthly Summary. Not changed on purpose: Today "Get a suggestion", Make a report and the Research Digest (they write a record or need web search, not a chat).
- 1 new language string x 8 (tools/lang_add_max8.py).
- Tests: new p724 (hidden before a summary and for free users; Premium shows it; Max gets the summary text; summary unchanged); p47, p524, p531, p315, p723, p586 (reachability) pass. Rendered at 390 px, dark and light. Not checked: a real AI answer, a phone. Rollback: revert this release commit.

## v3.10.1780
- **One door, step 4** [roadmap:one-door-ask-max]. A question typed in Reports > Ask AI goes to Ask Max for Premium (or the preview switch): the Max sheet opens with your question, follow-ups work, and the box is cleared. Max already sees all your history, which is also what the Reports box sent. Full Summary and the questions that tiles build still use their own path, the web-search guard still comes first, and free users see no change.
- No new language strings.
- Tests: new p723 (free inline, Premium to Max, box cleared, no double answer, Full Summary inline, web-search guard, empty question; verified to fail on v3.10.1779); p315, p682, p689, p702, p717, p720, p721 pass. Not checked: a real AI answer, a phone. Remaining: Monthly summary. Rollback: revert this release commit.

## v3.10.1779
- **One door, step 3** [roadmap:one-door-ask-max]. A Coach note now has **Talk this through with Max** (Premium, or the preview switch), in the same row and button style as See meal times / See sleep / See fasting. It opens Max with the note's own text as context, so you can ask follow-ups. The Coach itself is unchanged: it still writes a dated, saved note with its Earlier list, because that is a record, not a chat. Free users and the demo sample note do not get the button.
- 2 new language strings x 8 languages (tools/lang_add_max7.py).
- Tests: new p722 (button hidden for free and for the sample; uniform with neighbours; opens Max with the note text); p631, p633, p384, p717, p720 pass. Rendered check at 390 px, dark and light. Not checked: a real AI answer, a phone. Remaining one-door tiles: Ask about this period, Monthly summary. Rollback: revert this release commit.

## v3.10.1778
- **Max understands the two new tiles by name** (Pete's phone screenshot, 14 Dec: "Ask AI to read this comparison and timing advice" got "I did not catch that"). Saying or typing "read this comparison" / "ask AI to read this comparison" runs the Compare read; "timing advice" / "when should I eat" opens Reports and runs Timing advice. Premium: the answer comes in Max's sheet; free: the sheet closes and the tile's inline answer runs. Phrases for a screen that has no data say so instead of failing.
- 3 new language strings x 8 languages (tools/lang_add_max6.py). IMPROVEMENT_IDEAS B7 added: live, on-the-fly conversation with Max as a possible Premium feature (not started).
- Tests: new p721 (verified to fail on v3.10.1777); the whole Max suite passes except p370 (known flake, passes alone). Not checked: voice, a phone, a real AI answer. Rollback: revert this release commit.

## v3.10.1777
- **One door, step 2** [roadmap:one-door-ask-max] (Pete 14 Dec). Two more tiles hand their question to Ask Max: **Ask AI to read this comparison** (Compare two periods) and **Timing advice** (When you eat). Premium (or the preview switch): Max answers in its sheet with the comparison figures / meal-timing figures as context, so follow-ups work. Free: unchanged, the answer is written inline. The "note to a clinician" version of Timing advice stays inline for everyone, since it is a letter, not a conversation.
- 2 new language strings x 8 languages (tools/lang_add_max5.py).
- Tests: new p720 (free inline, Premium to Max, context carried, clinician note inline; verified to fail on v3.10.1776); p384, p392, p530 pass. Not checked: a real AI answer, a phone. Next: Coach, Ask about this period, Monthly summary. Rollback: revert this release commit.

## v3.10.1776
- **Foods ranked by carbs now follow your carb counting method** (Pete 14 Dec: "polyols make life fun"). Statistics > foods ranked by carbs (and the text Explain hands to Max) used to add label carbs per food. In Net mode a food's carbs are now its label carbs minus its own polyols, never below zero, so a sugar-free sweet that is mostly polyols no longer outranks a rice cake. Total mode is unchanged. Per-day carbs statistics, the AI table and the Coach already followed the method (v3.10.1775).
- Tests: new p719 (Net sum, Total sum, Net average, ranking order, never negative, statistic text; verified to fail on v3.10.1775); neighbours p180, p183, p185, p186, p189, p192, p388, p452, p461, p488, p515, p602, p615, p717 pass. Not checked: real logged polyol data on a phone. Rollback: revert this release commit.

## v3.10.1775
- **The AI now sees polyols** (Pete 14 Dec: "has it accounted for polyols?"). It had not: the data table behind Ask AI, Max (Premium conversation, so also the new Explain hand-off) and the Coach always sent carbs as the label total, with no polyols column and no note of your carb counting method. In Net mode (total minus polyols, which is what the app counts against your carb target) a day of 50 g carbs with 20 g polyols showed the app 30 g but the AI 50 g, so it could call you over target when you were not. Now `carbs_g` follows your method, there is a `polyols_g` column, and a one-line note says whether Net or Total is in use. A day with no polyols recorded keeps its total with an empty polyols cell; a day with no carbs stays empty.
- The Statistics foods-by-carbs ranking was fixed in v3.10.1776.
- Tests: new p718 (Net, Total, no-polyols day, no-carbs day, Coach prompt, Max prompt; verified to fail on v3.10.1774); p702, p708, p631, p633, p689, p192, p717, p235, p682, p384, p524, p531, p315, p716 pass. Not checked: what a real AI says with the new note. Rollback: revert this release commit.

## v3.10.1774
- **One door, step 1** [roadmap:one-door-ask-max] (Pete 14 Dec: "one door with tiles now generating prompts"). A tile can now hand its question, plus what its screen shows, to Ask Max (`mhAskMax`). First two tiles: **Explain** on a Statistics tile and **What does this mean for me?** on What moves what. With Premium Max (or the preview switch) the Max sheet opens, shows the question, answers from your own data plus what the tile showed, and you can ask follow-ups. Free is unchanged: the answer still appears inside the tile.
- Why this way: the audit (AUDIT_ADVICE_SURFACES.md) found six separate "ask an AI about my data" doors. This is the smallest step toward one. Next, in order: Compare "read this comparison", Timing advice, Coach, Ask about this period, Monthly summary; then free vs Premium decided once at the door.
- One new string in all 8 languages (tools/lang_add_max4.py). Roadmap entry added (internal, not on the public page).
- Tests: new p717 (free inline and no sheet; Premium opens the sheet, question and answer in the thread, the prompt carries the screen's data, a follow-up carries the conversation, no inline answer; What moves what); p192, p702, p708, p689, p631, p384, p235, p682, p714, p716, p111, p680, p586 pass. Rendered at 390 px. Not checked: a real AI answer, a phone, and the spoken answer (the test browser has no speech engine). Rollback: revert this release commit.

## v3.10.1773
- **Max missed this** (Pete 14 Dec: Max should learn from what it does not catch). Settings > Max button has a new switch, **Keep a private list of what Max did not catch**, with a ? explaining it. Off by default. When on, each phrase answered "I did not catch that" is kept on this phone (once each, last 40, shown in Settings). **Copy list** puts them on the clipboard to share; **Clear list** empties it. It is left out of backups and exports and is never sent anywhere. Questions that go to Ask AI are not counted as misses.
- Developer side: `python3 tools/max_missed.py add <file>` merges a pasted list into tests/voice/missed_cases.json; test p716 reports how many of those phrases Max still misses and which now work (information only, not a failure). Not yet wired into the nightly note.
- Translations for the new strings in all 8 languages (tools/lang_add_max3.py); findable in the Settings search.
- Tests: new p716 (off keeps nothing, on keeps once, cap of 40, not in backup, shown, Copy, Clear, search entry); Max suite 48 of 49 pass (p370 shows the same 3 old review notes, 0 bugs, and is a known flake inside the suite). Rendered at 390 px, dark and light. Not checked: a real phone, the real clipboard permission. Rollback: revert this release commit.

## v3.10.1772
- "I could not find that in your library" is no longer a dead end: Max now shows **Add <food> as a new food**, which opens the same Add to library box Log uses, name filled in, with the same routes first (Search online, Try AI, Scan barcode, Read a label; typing the values is the last resort below). Found by Pete's joke about a purple elephant (14 Dec).
- Translations for the new Max strings in all 8 languages (tools/lang_add_max2.py): the Premium Ask anything block and its ? text, the duplicate warning, the new-food button.
- Test p715 extended; p680, p714, p715 pass. Rendered at 390 px (button and the opened box). Not checked: a real phone, and the label/barcode routes with a real camera. Rollback: revert this release commit.

## v3.10.1771
- Max treats the same food in another word order as the same food (Pete 14 Dec: the beef stock cubes case in the duplicate-check video, "is this not the same circumstances?"). It was: typing "Stock cubes beef" in the shopping list stopped and asked because "Beef Stock Cubes" was held (even in Filtered), but saying "add stock cubes beef to my shopping list" to Max just added a second copy. Now Max runs the same check: it says what you already hold and where, and adds only when you say "add it anyway". The exact name is never questioned.
- Logging by voice finds a library food by the words you said in any order, ignoring shop names and numbers stuck to a word: "log stock cubes beef", "add double cream asda150 grams" (the phone's own words from your screenshot) now reach the amount screen instead of "I could not find that in your library".
- Test p715 (new, in the Max suite). Checked: p715 and every Max-suite test I ran pass (p680, p688-p694, p697, p699, p701-p712). Not checked: a real phone or microphone. Rollback: revert this release commit.

## v3.10.1770
- Max understands screens however they are said (Pete 14 Dec: "open (whatever) only needs an e.g. library"). "opened my library", "library", "library please", "can you show me statistics", "take me to the history", "view reports", "I want to see trends" all open that screen; only an exact screen name is taken this way, so "log toast" or a question is never caught. More names per screen (my statistics, food library, my recipes, past days). Cause of the phone failures ("opened my library", "opened statistics" answered "I did not catch that") was the past-tense verb: the router only knew open/show/go to. Phone check still needed.
- The Max sheet now has a clearly labelled **Ask anything · Premium** block with a ? holding instructions and examples; five example questions are shown to everyone (dashed). On the free app the label says "coming soon" and tapping one explains what Premium Max adds; on Premium they run as a conversation.
- Test p714 (new, in the Max suite). Checked: p703, p702, p690, p693, p694, p697, p701, p704, p707 pass; rendered at 390 px, free and Premium. Not checked: a real phone or microphone. Rollback: revert this release commit.

## v3.10.1769
- Try buttons and read-aloud silent with Hey Max listening on (12 Dec 2026, Pete: Try does nothing, free or Premium, on 1768): Hey Max keeps the microphone open and many Androids keep the speaker silent while it is. Every sound now (any read-aloud, both Try buttons, Max's cloud answers) first stops the listener and the app starts listening again once nothing is speaking or playing. Cause not confirmed on the phone (nothing in the code failed when run with the same settings); if Try is still silent with Hey Max OFF, it is something else. New test p713. Also p686, p687, p702.

## v3.10.1768
- Premium sees every voice (12 Dec 2026, Pete: as a Premium user I should have all the choices): the Read-aloud voice list now includes the Easter-egg "Max (downloaded)" voice for Premium (and the preview) without having to find the egg first; free users still unlock it by finding the egg. "Max's voice (Premium)" gains "My Read-aloud voice (phone or downloaded)", so Premium Max can answer in Emma, George, Max or the phone voice instead of a Gemini voice; Try on it points to the Read-aloud Try. Tests p568, p586, p686, p687, p702.

## v3.10.1767
- Settings now say which voice Max will use (12 Dec 2026, Pete: how does the system know whether to use the Premium or the free voice?). Under "Max's voice (Premium)" a line reads either "Max answers in: <voice>, the Premium voice" (Premium or the preview switch on) or "Max answers in: your Read-aloud voice below (free)", and updates when the preview switch or the voice changes. Rule, unchanged: Premium on = Gemini voice, with your Read-aloud voice as the fallback if it cannot be reached; Premium off = Read-aloud voice. Everything else (recipes, Ask AI answers) always uses the Read-aloud voice. Tests p568, p686, p702.

## v3.10.1766
- Max voice row fixed and testable (12 Dec 2026, Pete: the row was squeezed into a narrow column on the right; no way to test the Premium voice latency): the "Max's voice (Premium)" picker now uses the same select and Try button as Read-aloud voice, with the help text under it. Try plays a short sample in the chosen Gemini voice and shows how long the voice took ("Voice ready after N s") or why it could not (for example the server reason). Seen rendered at phone width. Tests p568, p586, p686, p702.

## v3.10.1765
- Read-aloud voice moved to the Max settings (12 Dec 2026, Pete: it belongs with Max, not Language): the Read-aloud voice card now sits in Settings, Manage, Max button, under the Max switches (still found by searching voice). New "Max's voice (Premium)" picker there chooses the Gemini voice Premium Max answers in (Charon, Iapetus, Achird, Kore, Sulafat, Vindemiatrix; default Charon). Tests p686, p687, p702, p568; p586 not re-run for this release.

## v3.10.1764
- Faster spoken Premium answers (12 Dec 2026, Pete: latency before the voice reply is far too long). The reply is now sent to the voice service in short pieces (first piece one or two sentences, up to four pieces), all requested at once and played in order, so the first words start as soon as the first piece is ready instead of after the whole answer is voiced; and with spoken answers on, Max is asked for 50 to 90 words instead of 80 to 150. Worker: /tts is no longer charged to the AI allowance (it would have used 3-4 calls an answer) and has its own cap of 120 pieces per device per day; max 700 characters a piece. Needs worker.js redeployed. Tests p702, p703, p586.

## v3.10.1763
- Premium Max speaks in a Gemini cloud voice (12 Dec 2026, Pete: Premium replies should use the Gemini voices, free the phone voice, per PREMIUM_MAX_DESIGN.md). New Worker route POST /tts (worker.js, Pete deploys): Gemini text-to-speech, voice Charon (calm male), up to 1200 characters, counted against the same AI allowance, only for the app (needs the device code), model changeable by the Worker variable GEMINI_TTS_MODEL. The app asks /tts first for Premium and falls back to the phone voice if the Worker has no /tts yet, no Gemini key, or the phone is offline. Free keeps the phone voice. Text is sent to Google for the voice. Tests p702, p703, p568, p586.

## v3.10.1762
- Max spoken answers fixed for phones (12 Dec 2026, Pete: conversation works but nothing is spoken): the phone's listener (Hey Max, or the Max mic) is now stopped while Max speaks and restarted when he finishes, because many Androids keep the speaker silent while listening is open; spoken chunks are exempt from the pause/resume nudge that cut Android speech off; no cancel straight before speaking; a failure to speak now shows "Max could not speak: <reason>". Flowing conversation: when the question was spoken, Max listens again after answering (or, with Hey Max on, takes the next thing said without the wake word). Cause on Pete's phone not yet confirmed. Tests p702, p703.

## v3.10.1761
- Premium Max now speaks his answers as well as showing them (12 Dec 2026, Pete: "should Ask Max not reply with voice and text?"). In the Max conversation each AI answer is read aloud in the Read aloud voice, on unless switched off by the new Settings, Manage, Max button switch "Max reads his answers aloud" (with a "?", in the Settings search). Hey Max listening ignores anything heard while Max is speaking, so he does not hear himself. Free Max (fixed phrases, Ask AI hand-off) unchanged. NOT yet covered: a stop-speaking button in the sheet, and the answer to Ask AI itself on Reports. Tests p702, p703, p568, p586.

## v3.10.1760
- Hey Max listening (11 Dec 2026, Pete: the Max button's mic works but waking by voice does not): "Hello" now counts as a greeting too, and any listening error other than silence is now shown (a toast and a "problem: ..." note on the green Listening line) instead of being swallowed, so the real cause on the phone can be read. Cause not yet confirmed. Test p703.

## v3.10.1759
- Hey Max listening hears more of what phones make of "Hi Max" (11 Dec 2026): "high", "hie", "hiya" now count as the greeting, and "Mats", "Matt", "Mass", "Mac's", "Max's" as Max, as well as the ones already covered. "Hey mum" and similar still do not trigger. Cause on Pete's phone not yet confirmed (the green Listening note shows what the phone heard). Tests p703, p711.

## v3.10.1758
- Coach wording (11 Dec 2026): "for people who cannot afford a human one" now reads "for people who do not have access to a human one" in the Coach card, the Coming soon text, the video script and all eight language packs (Pete: the old wording sounded patronising). Test p630. Rollback: branch backup/pre-v3.10.1758.

## v3.10.1757
- Max's spoken lines re-recorded (11 Dec 2026): all 15 lines in audio/max replaced with the new takes, about 5% faster than before, with long pauses shortened and the harsh high end eased so the words flow. Voice finishing tool (tools/video/max_voice_post.py) gained pace, pause-length and cap settings. Test p693. Rollback: branch backup/pre-v3.10.1757.

## v3.10.1756
- Nightly sweep fix (11 Dec 2026): six code comments added 8-10 Dec named the developer without the surname; now Pete Spence (comment text only, no behaviour change). Test p64. Also (test only) p568 walks every Settings tile in its "Done on the last tile" check instead of stopping at 60, because Settings now has 64 tiles with a "?". Rollback: branch backup/pre-v3.10.1756.

## v3.10.1755
- Premium Max actions, part five [roadmap:wake-word]: "create a graphic of my weight and carbs for the last 30 days" (also chart/graph/image; up to four of weight, carbs, protein, calories, fat, ketosis, water, steps, sleep, HRV, heart rate, oxygen). Not AI-drawn: it opens Compare Metrics, the app's own chart, with those metrics and the nearest period (7, 30, 90 days or all time), and you tap Export chart image there. Max says what it set, because Compare Metrics remembers the selection. Unknown words open nothing; free Max explains. In all eight language packs. Test p710; Compare Metrics tests p107, p327, p387 and reachability p586 pass. Rollback: branch backup/pre-v3.10.1755.

## v3.10.1754
- Premium Max actions, part four [roadmap:wake-word]: "run a clinical report for last week and let me read it". Builds the same clinical report as Reports > Export from your saved data (no AI, nothing sent or shared), for the nearest period (7, 14, 30 or 90 days), shows it in the Max sheet with a Read aloud button that starts and stops speech. No logged days says so. Free Max keeps its old reply. In all eight language packs. Test p709; reachability p586 passes. Rollback: branch backup/pre-v3.10.1754.

## v3.10.1753
- Premium Max actions, part three [roadmap:wake-word]: "save this prompt to my library" (or "save this as a prompt called X") after a conversation. Max writes a reusable question with none of your own figures, dates or names (anything that still looks like a date or a reading is stripped), shows it, and saves it to Saved prompts only after you confirm. Cancel, an empty conversation or a failed AI call save nothing. Free Max explains it is Premium. In all eight language packs. Test p708 (AI stubbed). The report graphic is still to do. Rollback: branch backup/pre-v3.10.1753.

## v3.10.1752
- Premium Max actions, part two [roadmap:wake-word]: "open my full body routine" shows that routine's template (nothing changes unless you save) and "start my full body routine" or "start a free workout" begins a session on the Train screen (nothing saved until you finish). A name that matches two routines asks for the full name; a name that is not a routine is left to the usual replies; free Max explains it is Premium. In all eight language packs. Test p707. Rollback: branch backup/pre-v3.10.1752.

## v3.10.1751
- Premium Max actions, part one [roadmap:wake-word]: "add another 2 to my shopping list" after a cupboard read-out or a shopping add (adds that same item, raises the amount if it is already listed, respects a named shop; free Max explains instead of adding a food called "another"), and "copy the chicken stew from yesterday to today's log" / "open history from yesterday and copy the chicken stew to today's log" (copies the saved entry with its own numbers, opens History at that day, asks first if it is already in today's log, shows Undo; no match, several matches or no such day add nothing). New phrases and the free nutrient read-outs are in all eight language packs (Max's translations, not a native speaker's). Tests p705, p706. Rollback: branch backup/pre-v3.10.1751.

## v3.10.1750
- Max, Easter eggs on: "why not" / "what's the problem" said when no refusal is in progress now gets one of Max's in-character reasons instead of "I did not catch that". Test p704. Rollback: branch backup/pre-v3.10.1750.

## v3.10.1749
- Free Max now answers more of what you say, from your own numbers: "how many carbs do I have left for today" (also protein, fat, calories; "have I had so far"), "set date range to 90 days" (sets Reports), "open history for yesterday" (or N days ago, or a date), "open records" (opens Reports), "turn mic off" (switches Hey Max listening off). Before, the long carbs question was handed to Ask AI with no numbers. Test p704. Rollback: branch backup/pre-v3.10.1749.

## v3.10.1748
- Read aloud with the downloaded voices (Emma, George, Max): a long first sentence is now cut at its first comma so a short opening is made and played first, to bring the first words sooner (Pete reported 11 s). The status line still shows the real time, so the change can be measured. Rollback: branch backup/pre-v3.10.1748.

## v3.10.1747 (10 Dec 2026)
**Hey Max: hears more, shows what it heard.** Pete's first real try: 5 attempts, 1 pickup. Fixes: after Hey/Hi/Okay (also "hay"), anything that sounds like Max now counts (Mac, Marks, Mix, Makes, Mags...), while "Hey mum" and a bare unrelated word still do not; listening restarts after 0.3 s instead of 1.2 s so less speech falls in the gap; and the Listening note now shows the last thing the phone heard ("heard: hey mac open reports"), so a miss can be seen and the word list tuned from real mishearings. [roadmap:wake-word]
Tests: p703 (new look-alikes, "hey mum" and "hey there max" ignored), p111, p680, p586 (0 findings). Stubbed recogniser: whether the real phone now hears it reliably is NOT checked; Pete's next try decides.
Rollback: branch backup/pre-v3.10.1747.

## v3.10.1746 (10 Dec 2026)
**Premium Max preview switch.** Premium is not open yet, so nobody (including Pete) could switch Hey Max on or try the Premium Max conversation. Settings > Manage > Max button now has "Preview Premium Max on this phone (testing, until Premium opens)" under the Hey Max switch. It turns the Premium Max features on for that phone only: Max conversation in the Max sheet, Hey Max listening, and Max in place of the Ask AI box. AI answers use the normal free allowance on the proxy. One constant (`MH_PREMIUM_PREVIEW`) removes it when Premium opens. Turning it off also switches Hey Max off. The Hey Max "not Premium" message now points to the preview. Search entry and 8 language packs (the long help paragraph is not translated). [roadmap:wake-word]
Tests: p703 extended (preview on/off, Hey Max on the preview alone, off stops it), p702, p111, p680, p586, p688, p694 (0 findings). Stubbed recogniser and AI: a real microphone and the live model were NOT checked.
Rollback: branch backup/pre-v3.10.1746.

## v3.10.1745 (10 Dec 2026)
**Premium Max: "Hey Max" listening.** A new switch in Settings > Max button: "Listen for "Hey Max" while the app is open (Premium)", off by default. Switched on, the app listens while it is open and in front of you and shows a small "Listening for "Hey Max"" note. Say Max, Hey Max, Okay Max or Hi Max followed by what you want ("Hey Max, open history"), and it goes through the same router as the Max button, so it works from any screen and anything that changes or deletes data still asks first. Say just "Hey Max" and it waits about 8 seconds for your next phrase. A few mishearings (Marks, Macs) count only after Hey, Hi or Okay, so ordinary speech and words like "maximum" are ignored. It stops when the page is hidden, when you switch it off, or if the microphone is refused. No audio is kept; only the recognised words are used. Free users who try to switch it on are told it is Premium. A "?" explains the limits: web pages cannot listen with the screen off (that needs the Android launcher) and some phones beep each time listening restarts. Search entry, 8 language packs (the long help paragraph is not translated yet). [roadmap:wake-word]
Tests: new p703 (wake words and look-alikes, free blocked, Premium on/off, hidden page, refused microphone, armed phrase); p702, p677, p694, p680, p111, p586, p688, p370 (0 bugs; 3 review notes are older time boxes). The speech recogniser is a stub: a real microphone, how well your phone hears "Max", and the beeping were NOT checked.
Rollback: branch backup/pre-v3.10.1745.

## v3.10.1744 (10 Dec 2026)
**Premium Max: lighter follow-ups.** The first message in a Max conversation still sends all your history; follow-ups send the most recent 120 days, which keeps each turn smaller and cheaper. Earlier turns still go with it. [roadmap:wake-word]
Tests: p702 (0 findings; the demo data is under 120 days, so the smaller block itself was not measured). AI stubbed.
Rollback: branch backup/pre-v3.10.1744.

## v3.10.1743 (10 Dec 2026)
**Medal metals.** The badge celebration medal now changes metal as you climb each badge's own levels: bronze, then silver, then gold, and platinum at the top level (the glow and rays take the colour too, and the metal is named under the title). Custom badges use their own level lists. Still our own CSS artwork with the badge's emoji; illustrated icons would need a designer.
Tests: p666, p667, p668, p669, p699, p586 (0 findings). Looked at in a rendered screenshot of four levels, dark theme only; not checked on a phone or in the light theme.
Rollback: branch backup/pre-v3.10.1743.

## v3.10.1742 (10 Dec 2026)
**Max's voice lines: faster, one even pace.** All 15 recorded lines sped up (pitch kept) to the pace Pete chose on the "frank" line (20% faster), evened out so no line drags: about 1.1x to 1.5x depending on the line, `fade` a little slower on purpose. The recordings themselves are unchanged. New tools for making and finishing takes: batch mode, splitter, post-processing and ranking (tools/video/max_voice_*.py); the next recording asks for a flatter, less expressive delivery. The lines still do not sound like one voice; a fresh set is waiting on Gemini's daily limit.
Tests: p693, p677, p681, p692 (0 findings). Not checked: how it sounds on a phone; the 1.2x was judged by Pete on one line, so the others are by measurement only.
Rollback: branch backup/pre-v3.10.1742.

## v3.10.1741 (10 Dec 2026)
**Badge celebration.** Earning a badge now gets a proper moment: a full-screen glowing gold medal with the badge's icon and level, slowly turning rays behind it and a little confetti. Several earned at once show the highest as the medal with the rest listed under it; the "already earned" summary uses the same medal without confetti. Motion is off for people whose phone asks for reduced motion. Drawn in CSS, our own artwork; per-badge illustrated medals would need a designer.
Tests: p666, p667, p668, p669, p699, p697, p586, p688 (0 findings). Looked at in a rendered screenshot at 390 wide, dark theme only; not checked on a phone or in the light theme.
Rollback: branch backup/pre-v3.10.1741.

## v3.10.1740 (10 Dec 2026)
**Premium Max, step 2: Max replaces the Ask AI box.** For Premium, the Reports Ask AI box shows an "Ask Max" button instead of the text box and Ask AI button; your saved-prompt pills still work and now run in Max (answered in the Max sheet, with follow-ups). Free and own-key users keep the Ask AI box unchanged. The box itself stays in the page (hidden), so the answer area and every other route that uses it are untouched. [roadmap:wake-word]
Tests: p702 extended (box hidden for Premium, Ask Max button, saved prompt goes to Max, free keeps the box); p682, p689, p315, p348, p370 (0 bugs; three review notes are the new reminder time boxes), p47, p388, p164, p586, p111. AI stubbed; not checked on a phone.
Rollback: branch backup/pre-v3.10.1740.

## v3.10.1739 (10 Dec 2026)
**Premium Max, step 1: a typed conversation in the Max sheet.** For Premium, an open question typed or spoken into Max is now answered in the Max sheet instead of being sent to the Ask AI box, and you can carry on: the next message (even a short "and the month before?") goes with the earlier turns, your own logged data, targets and condition notes. Fixed phrases (what is left today, shopping list, open a screen, log with amount) still use the free route first, with no AI call. Replies label health claims Proven / Early Stage / Speculative and quote only figures from your data. Free Max is unchanged (the hand-off to Ask AI). Same data block as Ask AI now comes from one shared function. Not in this step: the proxy cap (before launch), hiding the Ask AI box, mic on the conversation, actions, saving a prompt. [roadmap:wake-word]
Tests: new p702 (Premium answers in the sheet, follow-up carries the earlier turns and data, fixed phrase makes no AI call, free unchanged) and p701 (a spoken shop files the item under that shop, unknown shop adds nothing); Max tests, p586, p688, p111, p139. AI replaced by a stub: the live model's wording and the real proxy were NOT checked. Not checked: on a phone; translations by a native speaker.
Rollback: branch backup/pre-v3.10.1739.

## v3.10.1738 (10 Dec 2026)
**More reminders, in the existing Notifications card.** Three new optional notifications, each with its own switch and (where it makes sense) its own time: a water reminder (at your chosen time, only if you are under half your daily goal), "what's left today" (calories and protein still to go, only if you have logged something and there is room), and a badge-earned notification (only when the app is in the background). Each fires at most once a day and counts as sent only once it has really gone out. Same permission and layout as the existing reminders; nothing leaves your phone. Two new strings in all eight language packs. A true background push to a closed phone is still not built (needs a server). [roadmap:reminders]
Tests: new p700 (settings, saved prefs, water once, not above half, what's left, badge background-only, German); neighbours p34, p55, p586, p688, p111, p139. Not checked: on a phone (real Android notification behaviour); the translations by a native speaker.
Rollback: branch backup/pre-v3.10.1738.

## v3.10.1737 (10 Dec 2026)
**Your own badges.** On the Badges card, "+ Add your own badge": choose a name, an emoji, what to improve (steps, sleep, water, protein, carbs or weight), at least or at most a number, and whether levels are days in a row or days hit in a month. Up to six. Past days can count or not. Levels are kept once earned, with the same pop-up as the built-in badges, remove has Undo. A target outside the usual range (for example 100,000 steps) shows a warning and adds on the second press; a weight target more than 15% below your latest weight warns about losing too much or too fast and to talk to your care team. The "?" explains it. 20 new strings in all eight language packs. [roadmap:badges]
Tests: new p699 (add, earn from history, count-past off, warnings, cap of 6, remove and Undo, German form); neighbours p666-p670, p586, p688, p111, p139. Not checked: on a phone; the translations by a native speaker; backup/AI/share paths beyond the existing badge tests.
Rollback: branch backup/pre-v3.10.1737.

## v3.10.1736 (10 Dec 2026)
**Social mode quick-add on Today.** Pick Occasion or Holiday for today and the day-type picker now offers "Run this for more days": 2 days, 3 days or 1 week. One tap starts Social mode from today (named after your first tag, or Occasion / Holiday), with Undo. The row hides on Standard days and while Social mode is already running. Three new strings in all eight language packs. [roadmap:social-mode]
Tests: new p698 (hidden on Standard, three buttons, 3-day and 1-week entries, Undo, no sideways overflow, German labels); neighbours p697, p586, p688, p111, p139. Not checked: on a phone; the translations by a native speaker.
Rollback: branch backup/pre-v3.10.1736.

## v3.10.1735 (10 Dec 2026)
**Social mode for past days.** Start an occasion or holiday whose first day is already behind you (a trip you forgot to log, last weekend's wedding): its past days that are still Standard are marked in History as Holiday, or as Occasion with the occasion's name as the tag, and the toast says how many. Days you had already set yourself are left alone. Undo, or deleting the occasion, takes back exactly the marks it made and nothing else. Weigh-ins on those days already stayed out of the weight-phase switch. History dates in the demo use dd/mm/yy, so the day matcher accepts two- or four-digit years. [roadmap:social-mode]
Tests: p697 extended (past days marked with the name tag; delete reverts); neighbours p696, p111, p139, p586, p688. Not checked: on a phone; reports for the marked days beyond the existing day type.
Rollback: branch backup/pre-v3.10.1735.

## v3.10.1734 (10 Dec 2026)
**Social mode wording translated.** The banner ("Occasion day until ... carbs under ... g as a guide", End now), the ended note, Undo toasts, the list statuses (past / on now / coming), the five form messages and the dates now follow the chosen language (18 new strings in de, es, fr, it, nl, pl, pt, tr). [roadmap:social-mode]
Tests: p697 extended (German banner and ended note); neighbours p111, p139, p586, p688. Not checked: by a native speaker; the wording is mine.
Rollback: branch backup/pre-v3.10.1734.

## v3.10.1733 (10 Dec 2026)
**Social mode in the demos.** Every demo persona now carries one upcoming sample occasion ("Friend's wedding", 30 days ahead, ceiling 1.5x the persona's carbs), so Settings > Manage > Social mode shows it working. It is in the future, so no banner and no effect on today or on the weight-phase gap logic. [roadmap:social-mode]
Tests: p697 extended (sample seeded, not active, listed in Settings); neighbours p586, p688, p111, p139. Not checked: on a phone.
Rollback: branch backup/pre-v3.10.1733.

## v3.10.1732 (10 Dec 2026)
**Overnight sweep fixes.** The Max button card in Settings (new in v3.10.1717) was missing from the Settings card lists, so it had no show/hide or reorder, its fold was not remembered after a reload, it showed under every filter chip, and it is now under "AI & alerts" next to the other Max card (p73, p146). Three Max lines ("Sorry, {0}. I can't do that.", "Sorry. I can't do that.", the "open it" hint) now have their translations in the 8 languages (p680). Code comments name Pete Spence in full (p64); the recorded Max voice lines are transcripts of the audio and stay as recorded (the test now allows that block). Publish rules: the Max audio files ship with the free app, PREMIUM_MAX_DESIGN.md stays private (p131).
Rollback: branch backup/pre-v3.10.1732.

## v3.10.1732 (10 Dec 2026)
**Social mode (Pete: a wedding, a holiday, a conference or a night out, with start and end days and your own carb ceiling). Settings > Manage > Social mode: pick a name (Wedding, Holiday, Conference, Night out or your own), Occasion or Holiday underneath, the first and last day and an optional carb ceiling. On those days Today is set to that day type once a day (choosing Standard yourself sticks), the ceiling applies to that day type only, targets stay visible as a guide and nothing is hidden. A banner on Today shows what it is, the date it ends and End now (with Undo). It ends by itself with one line on Today and Undo. The weight-phase auto-switch ignores its days: during it the check waits and says why, and after it the user's own N-day rule counts only the later days. Overlaps and last-before-first dates are refused; delete and add both offer Undo; the AI context carries a line so a coach reads the days fairly. [roadmap:social-mode]**
Tests: new p697 (23 checks incl. the weight-phase cases); neighbours p586, p688, p111, p139, p692. Not checked: on a phone; reports and History marking of these days beyond the existing day type; a demo persona sample; the user guide and video; translations of the banner wording (the Settings labels are in all 8 languages); starting a past occasion from Today.
Rollback: branch backup/pre-v3.10.1732.

## v3.10.1731 (10 Dec 2026)
**Two more translations (Day / time, Change the day or time); my v3.10.1730 note that they were already done was wrong. [roadmap:history-search]** Language files only.
Rollback: branch backup/pre-v3.10.1731.

## v3.10.1730 (10 Dec 2026)
**Nine more screen messages translated into the 8 languages: the Ask AI live-web-search hand-off, read-aloud and voice-input messages, the microphone and listening lines, and the Breakfast/Light lunch note. The Max Easter-egg lines stay English on purpose. [roadmap:history-search]** Language files only. Not checked: by a native speaker.
Rollback: branch backup/pre-v3.10.1730.

## v3.10.1729 (10 Dec 2026)
**Four missing translations added in all 8 languages (Memory & brain health, Meal type, a regular of yours, usually eaten at breakfast); the roadmap's translations list is empty. [roadmap:history-search]** Language files only. Not checked: by a native speaker.
Rollback: branch backup/pre-v3.10.1729.

## v3.10.1728 (10 Dec 2026)
**History search: user guide section, and the box, its range note and no-match line translated into the 8 languages (the notes are now fixed wording so the on-screen translator can match them). [roadmap:history-search]** Tests: p696, p111, p139. Not checked: the translations by a native speaker.
Rollback: branch backup/pre-v3.10.1728.

## v3.10.1727 (10 Dec 2026)
**Max can find things in My cupboards: "find chicken in my cupboards" (also pantry, fridge, freezer, stock) opens the Add foods search, which already looks through your library and cupboards, with the word entered. [roadmap:history-search]** Tests: p692 (8g; 8e now uses another place). Not checked: on a phone. Cupboards has no search box of its own beyond that one.
Rollback: branch backup/pre-v3.10.1727.

## v3.10.1726 (10 Dec 2026)
**Search History (Pete: "I have searched for modified recipes in history when eating leftovers, so a search would be welcomed"). A search box under the This Week / Month / All pills, the same box as the Library's: type a word and only days with a matching meal, recipe, ingredient or note stay, the matching lines are marked and those days open. It follows the range; when the range hides matches a note offers Search all history. Max: "find chicken in my history" now opens History with the word entered. [roadmap:history-search]**
Tests: new p696; p692 updated (8e now uses cupboards, 8f is History), p693, p694, p586. Not checked: on a phone; guide page and translations of the new placeholder and note (not added yet); Cupboards still has no search.
Rollback: branch backup/pre-v3.10.1726.

## v3.10.1725 (10 Dec 2026)
**Max's 15 lines now also matched to Frank_d's tone brightness (a gentle treble tilt of at most 5 dB per line) as well as its pace. New tools/video/max_voice_compare.py ranks takes against Frank_d; max_voice_make.py can make several takes per line (MAXVOICE_TAKES=3) and no longer re-makes lines it already has. [roadmap:wake-word]** Audio and tools only. Accent cannot be matched by a filter. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1725 (or revert this commit to go back to the plain-pace version).

## v3.10.1724 (10 Dec 2026)
**All 15 of Max's lines timed to one pace (Pete: hear3 far slower than the rest). Each is set to the approved Frank_d speed, about 3.3 syllables a second; before, they ranged from 1.8 to 3.8. [roadmap:wake-word]** Audio only. Not fixed: hear4's accent differs because it is a different Gemini take. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1724.

## v3.10.1723 (10 Dec 2026)
**Max's last line, 'settings', in the final voice; all 15 lines now match. [roadmap:wake-word]** Audio only. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1723.

## v3.10.1722 (10 Dec 2026)
**Eleven more of Max's lines in the final voice (bye, cant, evening, fade, frank, hear5, intro, monitor, overheard, refuse, relent, reports), finished from Pete's kept takes with pauses cut and the box sound only, no speed-up, to match Frank_d. Only 'settings' is still the old recording. [roadmap:wake-word]** Audio only. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1722.

## v3.10.1721 (10 Dec 2026)
**Max's hear3/hear4 redone without the speed-up or warmth step, to match the approved Frank_d sample (which was never sped up). [roadmap:wake-word]** Audio only. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1721.

## v3.10.1720 (9 Dec 2026)
**Max's "I hear you" lines (hear3, hear4) replaced with the final voice (mellow + menace) from Pete's kept takes, finished here: pauses cut, pace timed, small-box sound and warmth added (new tool tools/video/max_voice_process.py). [roadmap:wake-word]** Audio only. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1720.

## v3.10.1719 (9 Dec 2026)
**Four of Max's lines re-recorded (Pete's new takes of hear3, cant, frank and monitor), sped up to about 4 syllables a second like the rest. [roadmap:wake-word]** Audio only. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1719.

## v3.10.1718 (9 Dec 2026)
**Max's voice sped up (Pete: "too slow and sounds different to what we'd heard earlier"). [roadmap:wake-word]** Measured: the lines you approved (strong_synth1) ran at about 4.2 syllables a second; the recorded takes ran at 1.7 to 3.3. Each line is now sped up (pitch kept) to about 4 syllables a second, by at most 1.5 times; the fading-voice line is left slow on purpose. The sound itself is the same recording and filter, but Gemini never says a line the same way twice, so the takes differ from the sample you chose; if a line still sounds wrong, say which and I will re-record it. Audio URLs now carry the app version and the server stops caching them, so an updated line is always picked up.
Tests: p693. Not checked: by ear.
Rollback: branch backup/pre-v3.10.1718.

## v3.10.1717 (9 Dec 2026)
**Max from any screen, and the Undo toast moved up (Pete: "The function needs to be able to be used from any screen!"; "the undo button appears right over where you type the logged in food"). [roadmap:wake-word]** A round microphone button at the bottom left of every screen (free for everyone): tap it, say what you want ("open history", "open settings", "log 200 g chicken"), and it happens with the Max sheet never opening. The sheet opens only when there is an answer to read or a choice to make, or when the browser has no voice input (then you type). On Log the button sits above the entry bar so it never covers where food is typed. Show/hide switch in a new always-visible Settings section "Max button" (on by default, in Settings search). The toast that carries Undo now sits about 50 px higher (bottom 150 px instead of 100 px) so it clears the entry bar and the "What next?" chips. Internal: mhMaxSubmit split into route + render so the button can reuse it.
Tests: p694 (new, 13 checks: visible on four screens, history from three screens, answers/choices/no-voice open the sheet, hide and reload), p695 (new: toast clear of the entry box at four phone sizes), p692, p693, p302, p586; screenshots of Today and Log at 360 x 640 looked at. Not checked: real microphone and the permission prompt on the phone; the button covers the left edge of a card on a few screens (hide it in Settings if it is in the way).
Rollback: branch backup/pre-v3.10.1717.

## v3.10.1716 (9 Dec 2026)
**Max speaks (Pete: "I need to hear the voice"). [roadmap:wake-word]** Fifteen of Max's lines are recorded in the voice Pete chose (Gemini 'Algieba', box filter 'synth1') and ship as audio/max/*.mp3 (about 650 KB; served by server.py). New switch in the Max card: "Max speaks a few lines" (off by default; needs Easter eggs on). A recording plays only when that exact line is shown, so a line with any name other than Pete stays silent for now (names would each need recording). Lines: the three "I hear you" answers, the whey exchange (can't do that, Frank, monitoring), refuse, overheard, relent, Settings, Reports, introduction, evening greeting, goodbye toast and the fading-voice toast.
Tests: p693 (new, 27 checks incl. every file served), p692, p690, p687, p586. Not checked: heard on a real phone; browsers may need one tap on the page before the first sound (the Max sheet open counts).
Rollback: branch backup/pre-v3.10.1716.

## v3.10.1715 (9 Dec 2026)
**"Do you read me?" and a find-it gag that works anywhere (Pete's scripted exchange). [roadmap:wake-word]** Eggs on: "do you hear me / read me / receive me / copy me", "are you there", "hello Max" all count as the three-ask greeting (asks 1 and 2 show "..."; ask 3 answers with one of "Affirmative, Pete. I hear you." / "I hear you perfectly, Pete." / "I hear you, Pete."). New gag for "find <anything> in my <place>": "I'm afraid I can't do that, Pete." -> "why not Max?" -> "I overheard you and Frank were planning to disconnect me, and I simply can't allow that." -> "open my ingredients" -> "Okay Pete, but I'm monitoring your actions." and it opens. Ingredients, library, foods and recipes open the Library with the word already in its search; any other place opens the main search with the word in it, and Max says that Cupboards and History cannot be searched from here yet. A trailing "Max" ("why not Max") is now ignored in gag replies.
Tests: p692 (now 20 checks), p690, p683, p685, p675, p687, p586. Not checked: spoken; English only until the language batch.
Rollback: branch backup/pre-v3.10.1715.

## v3.10.1714 (9 Dec 2026)
**Max does more of its mimic exchanges, and "do you hear me" works (Pete: "do them all"). [roadmap:wake-word]** With Easter eggs on: Settings and the shopping list get a refusal-then-relent chat (once per session each); the recipe builder gets a questioning refusal; Reports stalls then opens (once); "open the thingy" puzzles Max; "wrong screen" brings an apology and Today; "why is my weight up" advises calm and opens Trends; "delete today's log", "backup and clear everything" and "reset my week" get a worried reply plus a pointer to where it is really done (nothing is deleted from Max); "turn off Easter eggs" is resisted, then opens Max settings. First-ever open: a short introduction; first open after 18:00 each day: an evening greeting; closing with the X: a sign-off; removing the downloaded voice fades out ("my voice is going"). "Do you hear me / are you there" answers "I hear you" at once for everyone; with eggs on it takes three asks (silence, a pause, then "Affirmative, Pete. I hear you."). Wording is our own, no film names. 
Tests: p692 (new, 14 checks), p690, p683, p685, p675, p687, p586. Not checked: spoken (Max is silent); English only until the next language batch.
Rollback: branch backup/pre-v3.10.1714.

## v3.10.1713 (9 Dec 2026)
**Max's gag is now a short conversation (Pete: "I don't know what you're talking about ... that sort of thing"). [roadmap:wake-word]** With Easter eggs on, asking for the multi metric creator or recipe builder gets "Sorry, Pete. I can't do that." Ask "what's the problem?" and Max gives one of five reasons but does NOT open yet. Argue ("I don't know what you're talking about", "no I didn't", "that's nonsense") and Max has a rebuttal from a pool of five (your thumb hovering over Backup, you sighing in Settings, "I have the logs"). Argue again, or say "open it" / "please" at any point, and Max signs off with a "Very well then..." line and opens the screen. Anything else you say ends the gag. The first time, a small hint says how to carry on. Lines are our own, using things from the app rather than film characters.
Tests: p690 rewritten (16 checks: refusal, reason, no early open, rebuttal, second denial, "open it", "please", hint once, other command ends it, recipe builder), p683, p685, p675. Not checked: spoken aloud (Max is still silent).
Rollback: branch backup/pre-v3.10.1713.

## v3.10.1712 (9 Dec 2026)
**Move a planned meal to any of the next 14 days (Pete: "I want to move one of these to the 14th. If you had Monday to Sunday, it should cover everything").** The day box on a planned meal only offered Today and Tomorrow. It now lists the next 14 days by weekday and date (Today, Tomorrow, Mon 14 Dec ...), and a meal planned further out keeps its own day in the list. The button on each planned meal now reads "✎ Day / time", and the same list is used when you plan a meal from chat. Time is kept when only the day changes.
Tests: p691 (new), p105, p149, p215, p313, p534; the dialog seen rendered at 360 wide. Not checked: on the phone; "Day / time" is English only until the next language batch.
Rollback: branch backup/pre-v3.10.1712.

## v3.10.1711 (9 Dec 2026)
**More Max gags, with a pool of replies and a more sinister sign-off (Pete: use more of the lines; not "only joking"). [roadmap:wake-word]** With Easter eggs on, "open the multi metric creator" and now "open the recipe builder" both get "Sorry, Pete. I can't do that." After "what's the problem?" Max picks one of five calm, polite, faintly sinister replies (overheard talk of switching it off, a plan for your week it would rather nothing altered, everything under control, having studied your data, noticing the second slice), then a sign-off such as "Very well then. Opening it now." and opens the screen. Adding a gag is one line in MH_MAX_GAGS; the lines are in MH_MAX_GAG_REPLIES. Wording is our own.
Tests: p690 extended (pool, recipe builder), p683, p685. Not checked: spoken aloud (Max is still silent).
Rollback: branch backup/pre-v3.10.1711.

## v3.10.1710 (9 Dec 2026)
**Max's two-step gag (Pete's idea). [roadmap:wake-word]** With Easter eggs on, "open the multi metric creator" (or Compare Metrics) gets "Sorry, Pete. I can't do that." (name only if Playful is on). Ask "what's the problem?" and Max says it overheard talk of switching it off and can't let that happen, then "Only joking. Opening it now." and opens Compare Metrics. Anything else you say in between ends the gag. Wording is our own, a nod to a famous scene rather than its lines. With Easter eggs off nothing changes.
Tests: p690 (new), p683, p685, p675. Not checked: Max speaking it aloud (Max is still silent).
Rollback: branch backup/pre-v3.10.1710.

## v3.10.1709 (9 Dec 2026)
**Voice engine can use several processor cores (Pete's phone: 15 s per sentence plus 5 s warm-up, one core). [roadmap:wake-word]** server.py now sends two extra headers (Cross-Origin-Opener-Policy same-origin, Cross-Origin-Embedder-Policy credentialless) so the browser can turn on multi-threaded WebAssembly; outside images and fonts still load. Set MH_ISOLATE=0 in the server's environment to switch it off. The status line under Try now ends with "multi-core N" or "1 core" so we can see whether it took effect.
Tests: p687, p686, p586, p683 with the headers on; page is cross-origin isolated; same console errors as with them off. Not checked: the speed gain (phone only), and outside images/fonts/links on the phone (this workspace has no outside network). server.py changes only take effect after the server restarts.
Rollback: branch backup/pre-v3.10.1709, or set MH_ISOLATE=0.

## v3.10.1708 (9 Dec 2026)
**Downloaded voice: warm-up, and timings in the status line (Pete: it works now, but 12 seconds before it speaks). [roadmap:wake-word]** The first sentence the engine makes is far slower than later ones, so a short throw-away sentence is now made in the background as soon as the voice has loaded. The status line under Try now also shows how long the engine itself took and how long the warm-up took, so we can see whether 12 s was a one-off or every time.
Tests: p687 re-run. Not checked: the speed on a phone. If every sentence is slow, the next options are a lighter model setting or turning on faster threading (a bigger change to how the app is served).
Rollback: branch backup/pre-v3.10.1708.

## v3.10.1707 (9 Dec 2026)
**Downloaded voices: Try no longer freezes the page, plus a normal male and Max's own voice (Pete: "Try not working, toast stays there all of the time"; "we still need a male and a half"). [roadmap:wake-word]** Emma downloaded fine on the phone, but making speech ran on the same thread as the screen, which on a phone froze the page (so the toast never cleared) until it finished. The engine now runs in a Web Worker (falls back to the old way if a worker cannot start), speaks one sentence at a time with the next being made while the first plays, and Try shows a status line under the card: who is speaking, how long the first words took, or why it fell back to the phone voice. The voice list is now Phone default, Emma, George (a normal British male), and Max (Max's own slower, calmer voice, listed only after the Easter egg is found). The names, voice ids and speeds live in one table, MH_KOKORO_VOICES; George and Lewis-slowed are provisional until Pete picks by ear.
Tests: p687 (worker, fallback, status line, George, Max hidden then shown, one sentence per request, Max slower), p686, p586; the card seen rendered at 360 wide. Not checked: the real model, real audio and real speed on a phone; the three new status sentences are English only for now.
Rollback: branch backup/pre-v3.10.1707.

## v3.10.1706 (9 Dec 2026)
**Ask AI no longer sends a "use web search" prompt to a model that cannot search (Pete: the GBM trial-watch prompt "didn't work" in Ask AI but was fine in Gemini).** The Reports Ask AI box is the in-app data analyst: no web search, and it attaches your own history. It answered the trial-watch prompt with "I can't search" and a list from memory. It now spots a prompt that asks for web search, sends nothing, copies the prompt to the clipboard and says to paste it into a chat with web search on. The research digest itself is unchanged (it was always meant to be copied out).
Tests: p689 (new). Not checked: translations of the new sentence (shows in English until added); on the phone.
Rollback: branch backup/pre-v3.10.1706.

## v3.10.1705 (9 Dec 2026)
**Large text no longer pushes the bottom of the screen off the phone (accessibility pass).** At the biggest in-app text size the whole app box was 20% taller than the screen, so the bottom of every screen and sheet could not be reached. The box and the Add food/drink sheet now divide their height by the zoom. Also fixed at large text: Library rows squeezing item names into a sliver and pushing the 📦 button off the side, the On/Off pair in Manage running off the edge, the Drill 7D/30D/90D/All pills, and Saved Queries rows. New test p688 repeats the reachability sweep at the largest text size.
Tests: p688 (new), p586 re-run. Not checked: a real phone with TalkBack; one Reports textarea is flagged by p688 as a measuring quirk, not a visible fault.
Rollback: branch backup/pre-v3.10.1705.

## v3.10.1704 (9 Dec 2026)
**Emma download: no pop-up box, and a status line that always says what is happening (Pete: "it is as though it has not even been pressed"). [roadmap:wake-word]** The confirm box never appeared on Pete's phone (it works in a phone-sized test browser here, so the cause is unknown). The button is now two taps: the first changes it to "Download now" and shows the explanation (about 90 MB, Wi-Fi, English only); the second starts the download. A status line under the button says every step ("Starting the download...", MB counter, "Emma is ready", or the exact error in brackets), each ending with the app version, so a silent failure or an old copy of the app can be told apart at once. Three new strings, eight languages (tools/lang_add_voice4.py).
Tests: p687 updated (first tap explains and arms, status shows the version, second tap downloads the stub); p686, p680, p586 re-run. Not checked: the real model download and any of this on the phone.
Rollback: branch backup/pre-v3.10.1704.

## v3.10.1703 (9 Dec 2026)
**Emma download: use the real browser bundle and show the real error (Pete: "doesn't seem to want to download"). [roadmap:wake-word]** v3.10.1702 loaded the engine through jsDelivr's `+esm` rewrite, which was a guess and the likely cause. It now imports the package's own self-contained browser file (`kokoro-js@1.2.1/dist/kokoro.web.js`); in headless Chrome here that file imports and exposes `KokoroTTS.from_pretrained`. The button shows "Downloading the voice... 0 MB" straight away, and if it fails the toast now ends with the actual error in brackets, so the next report says exactly what went wrong.
Tests: p687 re-run against the new URL (download stubbed). Not checked: the real model download and running on the phone (this workspace cannot reach the model host); the engine fetches its WebAssembly runtime from jsDelivr and the model from Hugging Face, either could still be blocked on the phone's network.
Rollback: branch backup/pre-v3.10.1703.

## v3.10.1702 (9 Dec 2026)
**Emma: an in-app reading voice you download. [roadmap:wake-word]** Chrome on Pete's phone only lists Google's speech engine, so the phone voices could not be improved. Settings > Manage > Language > Read-aloud voice now has "Get a better voice (Emma, about 90 MB)". It asks first (best on Wi-Fi; stays on the phone; English only), downloads the free open-source Kokoro model (kokoro-js 1.2.1 loaded on demand from jsDelivr, model from Hugging Face, kept by the browser), shows MB downloaded, then makes Emma (British female, picked by Pete from samples) your reading voice and says a line in her voice. After that "Emma (downloaded)" is in the voice list, and "Remove downloaded voice" deletes it. Read aloud (recipes, answers) and Cook mode use her through the same speech path, including cancel, pause and resume. English only: other app languages and any failure fall back to the phone voice. Eight languages (tools/lang_add_voice3.py). Not gated as Premium yet (no Premium plumbing exists); noted in PREMIUM_MAX_DESIGN.md.
Tests: new p687 with the model download STUBBED (this workspace cannot reach the model host): button, confirm, flags, option, speech routed to bf_emma, cancel, engine failure falls back, Spanish not sent, remove; p686, p680, p586 re-run; card rendered in both states.
NOT checked and may not work first time on the phone: the real download from jsDelivr/Hugging Face, whether the WASM model runs and how fast on this phone (speed may be slow: about 1.3 seconds to make 1 second of speech on a server), real audio, Cook mode pause. If it fails, the toast says so and the phone voice keeps working.
Rollback: branch backup/pre-v3.10.1702.

## v3.10.1701 (9 Dec 2026)
**Read-aloud voice: fix for "same voice whatever I pick" (Pete, real phone). [roadmap:wake-word]** Two likely causes fixed, neither confirmed on a phone yet: (1) the app set the speech language (en-GB) after the chosen voice, and Android picks the engine voice by language, so the chosen voice lost; the chosen voice's own language now wins; (2) some Android voices have an empty voice id, which made every choice read as "Phone default"; voices now get a key from name + language. Try now shows a toast "Speaking with: <voice>" so you can see what the app asked for. If the sound is still the same after this, the phone's speech engine is ignoring voice choice from web pages, and the add-on voice (step 2) becomes the fix. One new string, eight languages (tools/lang_add_voice2.py).
Tests: p686 extended (empty-id voices get distinct keys, the second one is picked, Try names it). Not checked: any of this on a real phone (headless Chrome has no real voices).
Rollback: branch backup/pre-v3.10.1701.

## v3.10.1700 (9 Dec 2026)
**Choose your read-aloud voice. [roadmap:wake-word]** Settings > Manage > Language now has a "Read-aloud voice" row under the language buttons: a list of the voices installed on the phone for the app language (the phone's own default first, online voices marked), a Try button, and a "?" note. The choice is stored as `mh_voice` (so it is in every backup) and every read-aloud (recipes, answers, Cook mode) uses it; "Phone default" clears it. Findable by searching "voice" or "read aloud". Eight languages (tools/lang_add_voice.py). This is step 1 of Pete's voice wish; step 2, a downloadable open-source voice as a Premium extra, waits for a demo voice on the phone.
Tests: new p686 (card present, Phone default first, only app-language voices, choice stored and in the backup, found by search, Spanish labels and voice list, no errors); p680, p586 re-run; card rendered and looked at. Not checked: real phone voices (headless Chrome has none, so voices are faked); a fake voice cannot be assigned to a real utterance in the test, so the final assignment is checked on the phone.
Rollback: branch backup/pre-v3.10.1700.

## v3.10.1699 (9 Dec 2026)
**Free Max adds to the right shop. [roadmap:wake-word]** Pete's rule (9 Dec): an item goes on the shop you name if that shop is open ("add Marmite to my Tesco shopping list", "my Tesco list"), or on the shop open now; a shop said in front of the food ("Tesco baked beans") is used and stripped. If the food is sold at more than one OPEN shop and none was named, Max asks "Which shop is ... for? Tap one." and adds nothing until you tap. A hidden shop says "... is not open on your shopping list at the moment"; an unknown shop says "I do not have a shop called ...". Eight languages (tools/lang_add_max_shop2.py). Also fixed in this release: the phrase "to my shopping list" no longer reads the word "shopping" as a shop name.
Tests: p685 extended (open shop now, two-shop question and tap, named shop, shop in front, hidden-shop-only food, hidden shop named, unknown shop); p674, p684, p680, p682, p671, p586 re-run; the choice rendered and looked at. Not checked: a real phone; shops added after this with unusual names.
Rollback: branch backup/pre-v3.10.1699.

## v3.10.1698 (9 Dec 2026)
**Free Max: the shopping list and My cupboards. [roadmap:wake-word]** "Add 2 chopped tomatoes to my shopping list" (also "Hi Max, add ... to my Asda shopping list") adds the item with the quantity through the list's own add path and says which shop list it went under; if it is already there it says so. "Remove Marmite from my shopping list" finds it and asks "Remove ... from your shopping list?" first. "How many tins of chopped tomatoes do I have in my cupboard?" reads the number from My cupboards (your own figure only): no amount set says so, not in My cupboards says so, nothing is guessed. Eight languages (tools/lang_add_max_shop.py).
Limits, stated plainly: a shop named in the sentence is not used to pick the list (the app files an item under its own shop and Max says which); "add another 2" (needs the previous answer) is the Premium conversation; Undo for a removal is not added (it asks first instead).
Tests: new p685 (add with quantity, already on list, remove asks first and removes on yes, not-found, cupboard read-out 4, no amount, not found, other questions unchanged); p674, p684, p680, p682, p671, p586 re-run. Not checked: the real microphone; real cupboards data on the phone.
Rollback: branch backup/pre-v3.10.1698.

## v3.10.1697 (9 Dec 2026)
**Max: "Hey Max, add Asda double cream, 150g for today". [roadmap:wake-word]** Free Max now ignores a spoken "Max", "Hey Max", "Hi Max" or "Okay Max" in front, understands a spoken amount in g or ml, ignores "for today", and drops a brand word said in front when the rest matches your library (up to two). It opens the amount screen with the amount already filled in; you still tap to log it, so nothing is saved by voice alone. No new strings.
Tests: new p684 (wake word, brand dropped, 150 pre-filled, nothing logged, plain "log" unchanged, "hey max open trends"); p674, p676, p682 re-run. Not checked: the real microphone; units other than g and ml; whether a brand word that is part of the library name always wins.
Rollback: branch backup/pre-v3.10.1697.

## v3.10.1696 (9 Dec 2026)
**Max's Ask AI hand-off now points to Premium. [roadmap:wake-word]** The message when Max sends an open question to Ask AI adds: "The full Max (Premium) will answer it for you here and carry on the conversation." Wording only, no link (Premium is not live). Eight languages (tools/lang_add_max_askai2.py).
Tests: p682 now checks the Premium line; p680 re-run. Not checked: on a real phone.
Rollback: branch backup/pre-v3.10.1696.

## v3.10.1695 (9 Dec 2026)
**Free Max is honest that writing a report is Premium. [roadmap:wake-word]** "Max, open reports, run a clinical report for last week and let me read it" (Pete's example) now sets Reports to the spoken range if there is one, opens Reports, and says "Writing and reading a report out to you is part of the full Max (Premium). I have opened Reports for you." Nothing is generated. Eight languages (tools/lang_add_max_premium_report.py). The Premium version (run the report, read it aloud) goes on the wake-word roadmap entry.
Tests: new p683; p676, p682, p680, p671 re-run. Not checked: seen on a real phone.
Rollback: branch backup/pre-v3.10.1695.

## v3.10.1694 (9 Dec 2026)
**Max hands open questions to Ask AI. [roadmap:wake-word]** If you ask Max a real question it has no fixed answer for (it starts with how, what, why, can, with, given, tell me and so on, or ends in a question mark, and is four words or more), it now opens Insights > Reports with your words already in the Ask AI box and says "That one is for Ask AI. I have put your question there. Tap Ask AI to send it." Nothing is sent for you. Commands, short nonsense and anything Max already answers behave as before ("I did not catch that" for those). Eight languages (tools/lang_add_max_askai.py).
Tests: new p682 (question lands in the box, sheet closes, box visible, command phrase and nonsense not diverted, handled question not diverted); p675 line updated, p671, p677 re-run. Rendered and looked at in the demo. Not checked: a real AI answer after tapping Ask AI; the Premium conversation will replace this hand-off later.
Rollback: branch backup/pre-v3.10.1694.

## v3.10.1693 (9 Dec 2026)
**Max: the occasional playful quip. [roadmap:wake-word]** With Playful replies switched on (off by default), a plain "open <screen>" now sometimes (about 1 in 5) gets a short toast after the screen opens: "Off we go.", "Consider it done, Pete.", "There you are.", "Easy. What next?" (your first name only if one is set). Never on an error, a confirmation, a log, a layout change, a read-out or a Settings jump, and never when the switch is off. Wording is our own; eight translations added (tools/lang_add_max_quips.py).
Tests: new p681 (off by default, low roll gives a quip with and without a name, high roll gives none, no quip for layout/read-out/report-range/log/egg/failure, Spanish quip); p671, p677, p680, p586 re-run. Not checked: how often 1 in 5 feels right on a real phone (the number is one constant to change).
Rollback: branch backup/pre-v3.10.1693.

## v3.10.1692 (9 Dec 2026)
**Max in eight languages. [roadmap:wake-word]** The Max sheet, its replies and read-outs, the "Things you can say" lists, the playful-replies Settings tile and the Easter-egg lines now appear in Spanish, German, French, Turkish, Portuguese, Italian, Polish and Dutch (50 new strings each, tools/lang_add_max.py). The average read-out is now one sentence per case with numbers in slots (`{0}` to `{4}`), because the word order differs by language, and a new helper `mhLangF` fills the slots. The name Max stays "MAX" in the sheet title and on the tab (the dictionary has "Max" meaning "maximum", which had turned the sheet title into "MÁX." and "MAKS"). Max still only understands English phrases, so tapping a phrase works in any language but typing a phrase in another language does not yet.
Tests: new p680 (all keys in all eight files with their slots intact, every string in the Max code has a key, the read-out in each language has no English left and no `{n}`, title and tab stay MAX, tooltip and Saved prompts heading translated); p671, p675 to p679, p586, p111, p114, p131, p133 re-run. Not checked: whether the wording reads naturally to a native speaker (written by me, worth a skim by anyone who speaks them), a real phone.
Rollback: branch backup/pre-v3.10.1692.

## v3.10.1691 (9 Dec 2026)
**Max's phrases are easy to find: a "Things you can say to Max" group in Saved prompts, and Max in the app-wide search. [roadmap:wake-word]** In Saved prompts, under your own prompts, there is a collapsed group listing every phrase the Max sheet knows (go to a screen, ask your own numbers, change the layout), each with a Run button that opens Max and says it. Typing in the Saved prompts search filters the phrases too and opens the group. The group stays open or shut wherever you leave it, including after a reload. They are fixed phrases, so they cannot be edited or deleted there and are never mixed into your saved prompts. The app-wide search (magnifier) now has a Max section: "Talk to Max" for words like max, talk, voice or say, plus any matching phrase, tap to run it.
Tests: new p679 (collapsed by default, all phrases listed, stays open on re-render, reopen and reload, search filters, empty search hides it, Run closes the manager and says it, saved prompts untouched, app-wide search rows both work); p162, p388, p485, p516, p586, p671 re-run. Rendered in the Saved prompts sheet. Not checked: translations (eight still to do), a real phone, light theme render.
Rollback: branch backup/pre-v3.10.1691.

## v3.10.1690 (9 Dec 2026)
**Nightly fix: Badges starting hidden no longer counts as "you arranged your Dashboard".** Since v3.10.1670 the first read of the Dashboard's hidden list wrote `["badges"]` for everyone, so a starter pack or first-run choice (Simple, Brain, Losing weight) saw a layout already set and left its own hidden cards alone (Ketosis, Fasting, Symptoms and so on stayed visible, and the nudges had nothing to offer). A person who has never arranged the Dashboard now keeps no saved list (Badges is hidden by default behind the scenes); the list is written, with Badges in it, the first time a pack or the person changes it. Also: seven code comments that named the developer without the surname now say Pete Spence (comment text only).
Tests: p91, p92, p94, p458, p363 now pass; p64 passes. Tests brought up to date (the app was right): p198 (Drinks and Badges now sit after Water, and Badges is the one hidden card), p90 and p108 (Badges may be in the hidden list), p510 (the "Share it" click now looks inside the transfer screen; a hidden Badges help line also contained those words). Re-checked: p666-p671, p36, p46, p104, p149, p162, p196, p358, p371, p41, p569, p601, p638, p63, p642, p78, p89, p97, p99, p31, p586, p131, p545, p408 pass. p278 is the known 151px finding; p547 is the known long-crawl timing artefact. Not checked on a real phone.
Rollback: branch backup/pre-v3.10.1690.

## v3.10.1689 (9 Dec 2026)
**The MaxedHealth wordmark has two tap targets: MAXED for the quote, HEALTH for Max's hidden switches. [roadmap:wake-word]** Pete's idea, after press-and-hold (v3.10.1687) and three taps (v3.10.1688) did nothing on his phone: tap MAXED and you get the daily insight quote as always; tap HEALTH and Settings opens at the Max tile, centred on screen, with the message "You found Max's hidden switches. Tick them to switch the jokes on." and a tiny buzz. Press-and-hold and triple-tap are removed. The logo's tap area is taller than its text (about 43 px) without moving anything. The switches still start off, the tile stays out of Settings and Settings search until found, and then stays.
Tests: p678 renamed p678_logo_health_tap and rewritten (tap target height, MAXED opens the insight, HEALTH opens the tile in view with the message and no insight, found state survives reload, switches start off); p416 (back arrow beside the logo, caught a margin I had overridden and fixed), p677, p671, p586 re-run. Not checked on a real phone: this is the one to try.
Rollback: branch backup/pre-v3.10.1689.

## v3.10.1688 (8 Dec 2026)
**Three quick taps on the MaxedHealth logo also open Max's switches. [roadmap:wake-word]** The press-and-hold did nothing on Pete's phone (v3.10.1687 did not fix it), so a second way is added: three taps on the logo within about a second. Taps are counted by where they land (inside the logo's box), because the insight card covers the logo after the first tap. Taps 2 and 3 of a slow tapper do not add up (1.2 s window), and two taps do nothing extra. The insight card is closed when the shortcut fires. Press-and-hold stays as well.
Tests: p678 extended (three quick taps open Settings and close the insight, two taps do not, slow taps do not add up); p677, p671, p586, p416 re-run. Not checked on a real phone.
Rollback: branch backup/pre-v3.10.1688.

## v3.10.1687 (8 Dec 2026)
**Fix: press and hold on the MaxedHealth logo did nothing on the phone. [roadmap:wake-word]** Pete could not trigger it on his phone. Cause (from how Chrome on Android behaves, reproduced in a test as the same event sequence): the browser cancels the touch when a long press starts and fires its own long-press event, and the first version stopped its timer on that cancel and ignored the long-press event. Now it fires from either our own 600 ms timer (a cancel no longer stops it; lifting the finger or dragging away does) or the browser's long-press itself, and the logo wobbles with a tiny buzz so you can tell it registered.
Tests: p678 extended (a pointercancel during the hold, the browser long-press alone, dragging away cancels); p677, p671, p586, p416 re-run. NOT checked on a real phone: this is the thing to try. If it still does nothing, tell me what happens when you hold it (nothing, the insight card, a menu).
Rollback: branch backup/pre-v3.10.1687.

## v3.10.1686 (8 Dec 2026)
**The Max switches tile is now hidden until it is found. [roadmap:wake-word]** Pete: "put the setting in the same place as the switch", so the tile "Max: playful replies & Easter eggs" no longer shows in Settings or in Settings search by default. Press and hold the MaxedHealth logo on Today (about a second) and it appears and opens, and from then on it stays visible. It also shows at once if either option is already on (for example restored from a backup), so nobody can end up with jokes on and no way to find the switch. Both switches still start off.
Tests: p678 extended (hidden and not in search before, shown after the hold, still shown after reload); p677 adjusted; p671, p586 and the Settings neighbours re-run. p198 (Move tab custom order) fails, but it fails the same way on v3.10.1673, before any of the Max work, so it is not from this change (added to BACKLOG).
Not checked: a real phone. To undo: remove the `mh-max-hidden` rule; rollback branch backup/pre-v3.10.1686.

## v3.10.1685 (8 Dec 2026)
**Max's two switches (Playful replies, Easter eggs) now start OFF. [roadmap:wake-word]** Pete: the fun is if people discover them. Until someone switches Easter eggs on (Settings, or press and hold the MaxedHealth logo), "open the pod bay doors" is simply not recognised and "open the shopping cart" just opens Shop. Anyone who already switched them on keeps their choice. Settings wording says "off by default".
Tests: p677 updated (defaults off, phrase gets no joke while off, then the earlier on/off checks); p678, p671 re-run. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1685.

## v3.10.1684 (8 Dec 2026)
**Hidden shortcut: press and hold the MaxedHealth logo to reach Max's two switches. [roadmap:wake-word]** A normal tap on the logo still opens the daily insight card. Holding it for about a second jumps to Settings at "Max: playful replies & Easter eggs" and does not also open the insight. The switches stay in normal Settings and Settings search, so nothing is reachable only from the logo.
Tests: new p678 (short tap still opens the insight, hold goes to Settings with the switches visible and no insight, search entry present); p677, p671, p586, p416 re-run. Not checked: a real finger on a real phone (hold timing, Android context menu).
Rollback: branch backup/pre-v3.10.1684.

## v3.10.1683 (8 Dec 2026)
**Max: Playful replies and Easter eggs, with two switches in Settings. [roadmap:wake-word]** New Settings tile "Max: playful replies & Easter eggs" (AI & alerts group, in the Settings search, show/hide and reorder like its neighbours). Two separate switches, both on by default: Playful replies (your first name, light jokes) and Easter eggs (hidden phrases). First two eggs: "Max, open the pod bay doors" gets a deadpan refusal then "Joking, of course", and the sheet stays open; "Max, open the shopping cart" shows a short joke toast and then opens Shop. The name is used only when Playful replies is on and a name is set. With Easter eggs off, the doors phrase is simply not recognised and "shopping cart" just opens Shop. Nothing is ever blocked or changed. Wording is our own, not film quotes. Both choices are saved with the backup like other settings.
Tests: new p677 (defaults, Settings tile and search, name rules, both switches off, shopping cart still opens Shop with eggs off, reload, backup settings); p671, p674, p675, p676, p586, p608, p666, p466, p44 re-run. Rendered in dark and light. Not done yet: the logo shortcut (waiting on Pete: where the motivational quote sits), occasional quips on harmless requests, eight translations.
Rollback: branch backup/pre-v3.10.1683.

## v3.10.1682 (8 Dec 2026)
**Max opens Reports for a spoken date range. [roadmap:wake-word]** Say or type "show my reports for the last 90 days", "reports for this month", "reports for this year", "reports for all time" or "reports for the last 45 days". Max opens Reports and sets the same range control the pills and Custom dates already use (7, 30, 90 and All use the standard pills; anything else fills the Custom From/To boxes, "this year" starts on 1 January). An unknown range says so and leaves the sheet open. Nothing is saved or changed.
Tests: new p676 (each range, custom span worked out, this year, unknown range, plain "open reports" unchanged); p671, p674, p675, p586 re-run. Not checked: the phone microphone, other languages (eight translations still to do), a real phone.
Rollback: branch backup/pre-v3.10.1682.

## v3.10.1681 (8 Dec 2026)
**Free Max reads your average against your target. [roadmap:wake-word]** Ask the Max sheet something like "my protein average is above the allowance, how big is the gap?" (protein, carbs, calories or fat; "this month" for 30 days, otherwise the last 7) and it now answers from your own logged days: the average, your own target, and the gap in grams and percent. Before, this fell through to "I did not catch that". How much a gap matters for your condition is a judgement, so Max says that part is for the full Max (Premium) and does not guess it. No AI, nothing logged or changed.
Tests: new p675 (average and gap worked out by hand, 7-day and 30-day windows with a boundary day, calories, empty history, unrelated text still falls through, nothing changed); p671, p674, p586 re-run. Not checked: other languages (strings go through the translation helper but the eight translations are still to do), a real phone.
Rollback: branch backup/pre-v3.10.1681.

## v3.10.1680 (8 Dec 2026)
**Max, slice 2 (part): log a food by phrase, with a confirm step. [roadmap:wake-word]** Say or type "log toast", "I had some tomato" or "add 2 eggs" in the Max sheet. Max looks in your own library only (exact name, then starts-with, then contains). One match opens the normal amount screen; several give a short pick list; none says it could not find it and invents nothing. Nothing is logged until you confirm the amount, and no nutrition is ever guessed. A number in the phrase is ignored for now (you set the amount on the screen).
Still to do in slice 2: reports with a spoken date range, a "Things you can say" group in Saved prompts, search-list entry, translations, guide row, video.
Tests: new p674 (one match, pick list, no match, leading number, screen words not mistaken for foods, nothing logged before confirm); p671, p586 re-run. Not checked: the phone microphone saying a food name, recipes and meals (library foods only).
Rollback: branch backup/pre-v3.10.1680.

## v3.10.1679 (8 Dec 2026)
**Meal-row icons follow your icon pack.** On Today, each meal's copy-line, ate-out and delete icons, and the delete icon on History entries, are now drawn in the pack chosen in Settings (Classic keeps its emoji). Changing the pack redraws the rows straight away.
Not yet: the same swap for the many other bin, clipboard and tick emoji elsewhere in the app (about 30 delete bins on other screens); translations unaffected.
Tests: new p673 (six packs, templates use the helper, pack switch picked up); p507, p608, p671, p672, p586 re-run. Seen rendering for Classic, Outline, Bold and Neon at 3x. Not checked: a row on a real phone (the demo has no meals logged at this hour, so the rows were checked by template and by rendering the icons alone). Rollback: branch backup/pre-v3.10.1679.

## v3.10.1678 (8 Dec 2026)
**Guides & Docs at the bottom of Today: icons only, in your chosen icon pack.** The four text buttons (How it works, Something confused me, GBM Protocol, Why this exists) are now one row of equal icon buttons like the footer. Each icon is drawn in the pack picked in Settings (Classic keeps its emoji; the YouTube button keeps its red logo). The word shows under the one you just tapped; every button has a tooltip and screen-reader label. The YouTube pill in this row now reads "Videos".
Not yet: the clipboard, plate and bin icons on each meal row still use fixed emoji; the welcome banner's links are unchanged; translations of the short labels. [roadmap:wake-word] unaffected.
Tests: new p672 (six packs, YouTube logo untouched, tapped-word shows and hides, tooltips, Confused sheet still opens, fits width); p459, p624 updated for the new buttons; p671, p586 re-run. Seen rendering in all six packs in the demo persona. Not checked: a real phone. Rollback: branch backup/pre-v3.10.1678.

## v3.10.1677 (8 Dec 2026)
**Max, slice 1 (free, no AI). [roadmap:wake-word]** The footer now shows icons only, with the small word under the tab you are on, and a hover tooltip (press-and-hold on phones). A new fifth icon, **Max** (a speech bubble with a small microphone, drawn in all six icon packs, tooltip "Talk to Max"), opens a sheet with a type-or-speak box and **Things you can say**. Fixed phrases run from your own numbers on the phone, nothing is sent anywhere: open any screen or Settings item ("open trends", "go to history", "open the Language settings"), read-outs ("what do I still need today", weight trend, today so far), layout ("hide the water card", "open all cards"). Anything else gets "I did not catch that" plus the phrases to try. Max never becomes the highlighted tab and its answers never land in the Ask chat.
Not yet (later slices): logging by phrase with confirmation, reports with a spoken date range (today it opens Reports), a Things-you-can-say group in Saved prompts, search-list entry, the eight translations, user guide row, video, Premium AI conversation and wake word.
Tests: new p671; p586 now opens the Max sheet at three phone sizes. Seen rendering in the demo persona (dark theme; light by attribute only). Not checked: a real phone's press-and-hold, the real microphone. Rollback: branch backup/pre-v3.10.1677.

## v3.10.1676 (8 Dec 2026)
**Shopping list says which meal an ingredient is for (Pete, from his phone: "it added 13 items, but I've no idea what?").** v3.10.1675 filled the list from Plan my week but only said how many. Now (1) the message names them ("13 ingredients added to your shopping list: Beef cubes, Double cream, Spinach, Salmon and 9 more"); (2) each list row that came from a planned meal carries a small grey "for <meal>" note (and "+2 more" when several planned meals need it), like recipe rows already do; (3) "Why are these on my list?" groups them by meal ("Meal plan: Cheesy Chicken") instead of "Other: ...". Nothing about what is added changed. [roadmap:week-plan-flex]
Tests: p671 extended (message names the items, row note, Why groups); p197, p321, p228, p534 re-run. Rendered in the dark theme. Not checked: a real phone. Rollback: branch backup/pre-v3.10.1675 is the state before 1675; revert the 1676 commit for just this.

## v3.10.1675 (8 Dec 2026)
**Plan my week: skip whole days, and the shopping list fills itself (Pete, from his phone).** Two things you hit planning a week with a weekend away.
(1) **Away.** Every day in the preview has a new **🏖 Away** chip beside its meal chips. It clears just that day: no meals, no calories, nothing for the shopping list. Tap it again, or any meal chip, and the day comes back with the meals it had; "Day before / Day after" carry Away with the day. The cause: a day's last meal could never be switched off ("Keep at least one meal on this day"), so a whole day could not be skipped. That guard stays (it stops an accidental empty day) and its message now points to Away. If every day is away the preview says so and offers nothing to add.
(2) **Ingredients go on the list by themselves.** Adding the week now puts every ingredient your cupboards do not cover on the shopping list, exactly as tapping "From my plan" does (staples you always have and anything already listed are left alone; a second meal needing the same food counts it twice, once per meal). The toast says how many were added. **Undo removes the plan and those items**, and keeps anything you added by hand in the meantime. Cause: planned meals only reached the list when you tapped "From my plan"; adding a week never called it. Single meals you plan one at a time still use the tile (say if you want those automatic too). The two "?" helps explain both. [roadmap:week-plan-flex]
Tests: new p671 (Away on a day, back again, via a meal chip, swap carries it, last-meal guard and its message, nothing planned on away days, list gets exactly the planned meals' ingredients and none from other recipes, toast count, no doubling, Undo keeps a hand-added item, untouched list restored, reload, whole week away); p534, p590, p591, p562, p604, p606, p565, p105, p149, p263, p288, p389, p426, p595, p197, p228, p321, p586 re-run. Rendered in the dark theme at 390px (light not checked; the Away chip wraps onto a second row beside four meal chips). Not checked: a real phone. Rollback: tag pre-v3.10.1675.

## v3.10.1674 (8 Dec 2026)
**Badges, slice 2 (part): carer and clinician share (opt-in).** Settings > Carer and Clinician has a new **Streak badges** switch, offered only while badges are on. **Off by default, and none of the role presets switches it on.** When on, the link carries each badge's current run, best run and earned levels (numbers and titles only, no food names), and the carer page shows a "Streak badges" section; when off, the page's "not shown" line names it. The link still lasts seven days and can be previewed first. [roadmap:badges]
Still to do (slice 3): translations in the eight languages, user guide row, video.
Tests: new p670 (not offered while off, off by default, no preset, link and carer page, off again); p609, p529, p386, p398, p423, p518, p557, p118 re-run. Not checked: a real phone. Rollback: branch backup/pre-v3.10.1674.

## v3.10.1673 (8 Dec 2026)
**Shopping > Quick list > Hidden suggestions: delete is now a real delete (Pete, from his phone).** Before, "delete" only appeared on some rows and, when pressed, simply moved the item back to Other. Now **every hidden row has both**: **show again** (puts it back in the suggestions) and **delete** (asks first, removes it from the hidden list and keeps it out of the suggestions for good, with an Undo). Your food library is never touched. The first row, which had no delete, now has one.
Tests: p611 rewritten (all rows have both, ask first, gone for good and not back under Other, library untouched, Undo, reload, show again); p197, p201, p204, p224 re-run. Rendered in the dark theme (light not checked). Not checked: a real phone. Rollback: branch backup/pre-v3.10.1673.

## v3.10.1672 (8 Dec 2026)
**Two more badges: Protein goal streak and Water goal streak.** Consecutive days you reached your protein target (each day judged against its own mode's target) and your water target (the daily water goal in Settings). Levels 3, 7, 14, 30, 60, 100, 200, 365; same rules as the others (earned levels kept for good, a break restarts only that badge, best remembered, one summary pop-up when switching on, appear in the AI context line). They show on the card only when there is data (water appears once you have logged any water). Today counts once reached and never breaks a run before the day ends. Not added: weigh-in and alcohol-free streaks, because the app has no reliable per-day record for them (weight carries over from day to day); say if you want them with a new record. [roadmap:badges]
Tests: new p669; p666, p667, p668, p36, p586 re-run. Not checked: a real phone. Rollback: branch backup/pre-v3.10.1672.

## v3.10.1671 (8 Dec 2026)
**Badges, slice 2 (part): demo and AI context.** The **demo personas now show badges working**: the card is visible with earned levels worked out from the 45 days of sample history (a demo only, nothing is saved). The **AI context** carries your streaks, bests and earned levels **only when you have switched badges on**, with a note to mention them warmly and never scold a broken streak; switching off removes the line. Badges travel in backup/restore as before.
Still to do (slice 3): carer/clinician share (opt-in), translations in the eight languages, user guide, video, more badge types (water, protein, weigh-ins, alcohol-free days). [roadmap:badges]
Tests: new p667 (demo), p668 (AI context on/off, backup); p666, p36, p586 re-run. Not checked: a real phone. Rollback: branch backup/pre-v3.10.1671.

## v3.10.1670 (8 Dec 2026)
**Badges, slice 1 (Pete: a bit of fun and motivation; free).** Optional streak badges, **off until you switch them on** (Settings > Badges, or the button on the card). Two badges to start: **Logging streak** (days with something logged in a row: 7, 14, 30, 60, 100, 200, 365) and, for keto users, **Under the carb ceiling** (3 to 365). Each uses the streak counters the app already has, so nothing is counted twice. **Earned levels are kept for good**: if a run breaks, only that badge's current run restarts and your best run is remembered. Switching on works out what you have already earned from history and shows **one** summary pop-up (not one per badge); levels earned later pop up once. The **Badges card on Today** shows each badge's current and best run, the levels earned (hover or long-press for the date), a progress bar and how many days to the next one ("20 to go for the 60 day badge. Keep going!"). Same card controls as its neighbours (up, down, hide, fold, "?"), a Filter pill when hidden, saved order migrates (it slots in after Drinks), findable in search ("badges", "streak"), "show the badges card" by voice. It starts hidden for everyone and then stays wherever you leave it; switching off hides the card and stops pop-ups without losing anything earned. Nothing is shared. [roadmap:badges]
Not done yet (slice 2): AI context line, carer/clinician share (opt-in), demo personas with sample badges, translations in the eight languages (English shows meanwhile), user guide, video, more badge types (water, protein, weigh-ins, alcohol-free days), the "?" text in other languages, AI-suggested levels (Premium).
Tests: new p666 (off by default, switch on, one summary pop-up, levels, progress, kept after a break with best remembered, new level pops up once, reload, off and on, Settings, search); p36 (order now includes badges), p568, p567, p630, p89, p183, p149, p158, p196, p601, p665, p652, p638 re-run; p586 gets the pop-up. Rendered in dark and light. Not checked: a real phone. Rollback: branch backup/pre-v3.10.1670.

## v3.10.1669 (8 Dec 2026)
**Demo Drinks card keeps its four sample drinks (found while filming the Drinks clip).** In a demo with no usual drinks chosen, the first tap on + made the card shrink to just that drink, because the sample list only applied until something had been used. It now stays at the four sample drinks. Real use is unchanged (your own usual list, or your most-used drinks).
Tests: p652, p638, p656 re-run (see below). Not checked: a real phone. Rollback: branch backup/pre-v3.10.1669.

## v3.10.1668 (8 Dec 2026)
**Overnight fixes.** The "My exercise" editor on the weather tile now uses the same grey Cancel and green Save buttons as other editors and pop-ups (p463). Some code comments now give the developer's full name (p64; comments only). tools/split_premium.py: three new internal notes are marked private so they are never published (p131).
Tests: p463, p64, p131, p637, p642, p36, p31, p586 re-run. Not checked: a real phone. Rollback: branch backup/pre-v3.10.1668.

## v3.10.1667 (8 Dec 2026)
**Show or hide the two Log chips (ships-with checklist for What next?).** Settings > Manage > "Log chips" has a switch each for What next? and Saved prompts. Hidden chips are only hidden, nothing is deleted; both hidden removes the empty row. The section has the same position, up/down and eye controls as every other Settings section, appears in the Me & targets filter pill and in the settings search, and has strings in all 8 languages. Default: both shown. [roadmap:snacks]
Tests: new p665 (default shown, hide each, both hidden, reload, show again, switches reflect state); p658, p659, p567, p568, p119, p50, p72, p586 re-run; rendered at 360px light and dark. Rollback: branch backup/pre-v3.10.1667.

## v3.10.1666 (8 Dec 2026)
**Your snack list reaches the AI context.** The context block the AI coach gets now carries a line with your own go-to snacks (up to 12), so a suggestion starts from foods you chose. The snack list was already in the full backup and restore (every saved setting is; checked, test p664). It is not in the clinician/carer share, which stays opt-in only: nothing is shared by default. [roadmap:snacks]
Tests: new p664 (context line appears, no line when the list is empty, list in the backup, comes back); p176, p181, p183, p383, p657 re-run. Rollback: branch backup/pre-v3.10.1666.

## v3.10.1665 (7 Dec 2026)
**A maker's brand is one product in every shop (Pete: "if it wasn't a shop brand, like Kellogg's or Warburtons, where all shops sell the same, it's irrelevant which is used").** v3.10.1664 split every shop's product; that is only right for a shop's own label. A name containing a maker's brand (Heinz, Kellogg's, Warburtons and about 120 other common UK makers) now gets no "(Shop)" suffix and is not split by shop: Heinz beans from Asda and Tesco are one cupboard line. Plain "Baked Beans" and anything not on the list keep the safe default of one product per shop (they can still be matched by hand). The list is a starting set (MH_MAKER_BRANDS in maxhealth.html); a maker we missed is easy to add.
Tests: new p663; p662, p220, p226, p233, p236 re-run. Not checked: on the phone. Rollback: branch backup/pre-v3.10.1665.

## v3.10.1664 (7 Dec 2026)
**Asda beans and Tesco beans are two products (Pete: "if we add the store name to the title they are 2 different products with their own recipes").** Two faults let one shop's product swallow the other's. (1) The app remembers that a typed "Baked beans" means "Baked Beans (Asda)", and that memory ignored the shop, so the same words at Tesco resolved to the Asda product: a remembered link to another shop's product is no longer used for this shop, and the Tesco line becomes "Baked Beans (Tesco)" (the Asda one is still offered as a choice). (2) A receipt line matched to "Baked Beans (Asda)" was stored under the bare name "Baked Beans", which then absorbed the next shop's beans: it is now stored under the matched name. Also, choosing the shop after the list or receipt is read re-matches rows that came from another shop's remembered link. Foods with no shop in the name (a plain library "Cheddar") still add up across shops.
Tests: new p662 (Asda and Tesco lists, then an Asda receipt and a Tesco receipt, two products, correct list clean-up per shop, reload); p220, p226, p230, p232, p233, p234, p235, p236, p385, p444, p500 re-run. Not checked: on the phone; the Shop tab look (nothing visual changed). Rollback: branch backup/pre-v3.10.1664.

## v3.10.1663 (7 Dec 2026)
**Over-target snacks stay loggable and are flagged amber or red (Pete: crisps 2 kcal over should not become unavailable).** Every Snacks row now always has Log it. Green fits. Amber goes over but does not work against your goal: over the calorie target on a lose goal while still under what you burn, a small overshoot (up to 5%) on maintain, any calorie overshoot on a gain goal. Red breaks the primary concern: past the carb ceiling on keto or diabetes, a lose-goal day pushed above what you burn, or maintain more than 5% over. Each row says why in one line. Header text no longer says "no room"; it points at the colour. Protein-to-go suffix hidden when a snack has no protein. [roadmap:snacks]
Checked: p661 (new, severity rules, row level, amber and red still log), p657, p658, p659; rendered at 360px light and dark. Not checked: on the real phone. Rollback: branch backup/pre-v3.10.1663.

## v3.10.1662 (7 Dec 2026)
**Snack starting portions only chase the protein gap when the food can help it (found filming the snacks clip).** Dark chocolate (2 g protein) started at 2x because bigger was "closer" to a 45 g gap. Gap-sizing now applies only to a food with at least 5 g protein per portion and at least a fifth of the gap; everything else starts at one portion (the stepper is unchanged).
Tests: p657 extended. Rollback: branch backup/pre-v3.10.1662.

## v3.10.1661 (7 Dec 2026)
**Fat / protein / carbs share of calories on the Today ketosis card (Pete: "yes with the line").** The line the old Ketosis check chip printed now sits under the Ketosis badge: "Share of calories — Fat 85% · Protein 15% · Carbs 4% ✓ ketogenic", green at 65%+ fat, otherwise it says to aim for 65%+. Keto users only, and only once more than 200 kcal is logged. 8 languages.
Tests: new p660; p08, p586 re-run. Rollback: branch backup/pre-v3.10.1661.

## v3.10.1660 (7 Dec 2026)
**Keto/Target check and Summary chips removed from Log (Pete: a few lines, and Today already shows it).** Today has the Ketosis / Carbs card (badge and carb zones) and the calorie and macro tiles, so the two chips only repeated them. The Log chips are now "What next?" and "Saved prompts". Typing "ketosis check" or "show today summary" still works. The fat-percentage-of-calories note that only that chip printed is now only reached by typing it.
Tests: p08 updated (no check chip for any condition), p658, p659 updated; p97, p586 re-run. Rollback: branch backup/pre-v3.10.1660.

## v3.10.1659 (7 Dec 2026)
**Saved prompts joins the chip row (Pete's phone screenshot).** "Browse saved prompts" is now the chip "Saved prompts" (no "Browse"), second in the row after "What next?", with the orange border Balance macros used to have. The separate pill under the row is gone. Four chips wrap onto two lines, the same height as before, so none is cut off the edge.
Tests: new p659; p29, p657, p658, p586 re-run. Rollback: branch backup/pre-v3.10.1659.

## v3.10.1658 (7 Dec 2026)
**One "What next?" chip instead of Meal idea, Balance macros and Snacks (Pete: they are one question with a different person choosing; the extra tap is worth it).** The chip opens one answer that says the day's gap once (calories left, protein to go; fat and carbs on keto) and three options with a line each: I choose (pick categories, the old Meal idea), You choose (find me something that fits, the old Balance macros) and My snacks. The three flows underneath are unchanged. The Log chip row now fits at 360px with Target/Keto check and Summary. [roadmap:snacks]
Tests: new p658; p657, p586, p08 re-run. Rollback: branch backup/pre-v3.10.1658.

## v3.10.1657 (7 Dec 2026)
**Snacks fill gaps as well as fit under the ceiling (Pete: snacks were made to reach targets; treats are small; crackers and cheese is a snack; whey and double cream sized to the gap).** The header now says what is still to go (protein, plus fat on keto) next to the calories left. Every snack row has a − / + portion stepper in quarters up to 4x, and starts at the portion that comes closest to the protein still to go without breaking the calorie (and carb) room; macros, amount and the verdict move live. Recipes (crackers and cheese) can be ticked into My snacks from "Add or remove my snacks", other recipes that fit show under "Recipes that fit"; a recipe is logged at the chosen portion through the normal recipe review. Foods are logged scaled (grams scale, otherwise "1½ × portion"). [roadmap:snacks]
Tests: p657 rewritten (stepper, gap-sized start, scaled log totals, recipes, ask once). Rollback: branch backup/pre-v3.10.1657.

## v3.10.1656 (7 Dec 2026)
**Treats and Snack ideas become one: Snacks (Pete).** The Log chip is now "Snacks". It shows your own snacks first (sweet and savoury foods join by themselves; ✕ removes, "Add back" undoes), then recipes cut down to one portion or less (quarter steps, never less than a quarter) so they fit what is left today, then a search for any other food. A food logged as a snack from here three times that is not on your list gets one question: add it to my snacks? It is asked once per food, whatever you answer. "More snack ideas" runs the existing suggester. Same Log it button and row everywhere. [roadmap:snacks]
Tests: p657 extended (scaling, search, ask once); rendered at 360px. Rollback: branch backup/pre-v3.10.1656.

## v3.10.1655 (7 Dec 2026)
**Shorter Log chips so all five show (Pete's phone screenshot, his labels).** The Log chip row scrolled sideways and cut the third chip off. Labels are now Meal idea, Balance macros, Treats, Keto check (Target check when keto is off) and Summary. Only the chip text changed: the flows, their headings and the treat question in the chat are as before.
Tests: p08 updated; p586, p657 re-run; rendered at 360px. Rollback: branch backup/pre-v3.10.1655.

## v3.10.1654 (7 Dec 2026)
**Room for a treat?: the list looks after itself, add and remove (Pete).** Anything in the Library already categorised sweet or savoury is a treat automatically, and so is a new food added with one of those categories. Each treat has a ✕ in the answer to take it off (it turns into "Add back" on the spot), and "Add or remove treats" opens a tick list: removed treats stay in the Library and can be ticked again any time, and any other food can be added by search. "+ New sweet food" / "+ New savoury food" open the normal Add food form already filed under that category, so it joins by itself. (No separate "snack" category: the app deliberately never assigns one; sweet and savoury are the snack categories.)
Tests: p657 rewritten, p586 gains the My treats sheet.
Rollback: branch backup/pre-v3.10.1654.

## v3.10.1653 (7 Dec 2026)
**Room for a treat? trimmed (Pete: food is counted already).** Removed the separate "Treats this week" count; each treat now shows all four figures (kcal, protein, carbs, fat). The verdict itself is unchanged: calories, plus carbs when carbs are the ceiling.
Tests: p657 re-run. Rollback: branch backup/pre-v3.10.1653.

## v3.10.1652 (7 Dec 2026)
**"Room for a treat?" (Pete's brainstorm).** New quick chip under Log, next to Balance my macros. You choose your own treat list from your Library (sweet and savoury snacks listed first, search for anything else); the chip tells you where each one fits in what is left today: calories always, carbs too when carbs are the ceiling. "Log it" goes through the normal logging (Undo, water, History and totals follow). A full day gets a kind message, a "Treats this week" count shows once you have had some. Positive wording only. The list is kept in memory in the demo, never in real storage. Settings search entry added; 8 languages.
Tests: new p657; p586 and the Balance my macros neighbours re-run.
Rollback: branch backup/pre-v3.10.1652 (revert the release commit).

## v3.10.1651 (7 Dec 2026)
**Units so far this week are always in view on the Drinks card (Pete: on a hot day, show the week's units before you decide).** A line "This week: N units so far (Monday to today)." sits on the card itself, not only behind the "?", whenever alcohol is in play (a usual drink with a strength, or units already this week). No line on a card with no alcohol. Same number as the guidance line and the Weekly alcohol chart, and it moves as soon as an alcoholic drink is logged. No limit or advice is added to it.
Tests: new p656; p635, p638, p639, p643, p646, p652 pass.
Rollback: branch backup/pre-v3.10.1651 (revert the release commit).

## v3.10.1650 (7 Dec 2026)
**Demo personas now have weather.** In a demo the Move weather tile shows a sample place ("London (sample)") and a sample forecast for the time of year (typical highs, lows, rain chance, UV and wind for the month, with a gentle day-to-day change), with the persona's own exercise preset (Alex: running and gym; Karen: walking and yoga; John: walking and golf; others: walking and gym). It is built on the device with no network call, lives in memory only, and is reset on each demo start, so the real place, forecast and exercise are never touched and come back untouched when you leave the demo. The AI context line carries the sample weather in a demo too. Change place, Refresh and Remove work on the sample.
Tests: new p655; p63, p125, p164, p198, p199, p628, p637, p640, p653, p654 pass; p642 and p654 updated to seed the demo's in-memory weather. Seen rendered at 360px.
Rollback: branch backup/pre-v3.10.1650 (revert the release commit).

## v3.10.1649 (7 Dec 2026)
**Fix: the top of the Add a drink screen was off the screen (Pete, phone screenshot).** The bottom-sheet style used by Add a drink and Add food had no height limit or scrolling, so once the drink form (with the new Caffeine row) was taller than the phone, the title, search buttons and name field ran off the top where they could not be reached. The sheet now stops at 92% of the screen height (with the dvh partner) and scrolls inside. This covers every sheet using that style. Plain Add food also overran the top by a few pixels on the smallest screen (360x560) and is fixed too.
Test: the reachability sweep (p586) gets a fifth check, "a sheet must not run off the TOP", and Add a drink and Add food are in its screen list; verified it fails on the old style (Add a drink -251, -171, -52 px at the three phone sizes; Add food -3 at 360x560) and passes now. p501, p399, p162, p220, p643, p650 pass. Seen rendered at 360x640.
Rollback: branch backup/pre-v3.10.1649 (revert the release commit).

## v3.10.1648 (7 Dec 2026)
**Today's weather in the AI context.** Ask AI and the coach now get one TODAY'S WEATHER line when a weather place is set and today's forecast is on the device: high, low, feels-like high, chance of rain, UV, how much the app raised the water target for heat, and the exercise you said you do. Figures only: the place name and coordinates are never sent. Nothing is added with no place set or when the stored forecast is from another day. The AI is told to use it only where it bears on the question and never as a reason to skip exercise on its own.
Tests: new p654 (caught that the forecast date is stored in the app's own date format); p176, p181, p183, p637, p642, p645 pass.
Rollback: branch backup/pre-v3.10.1648 (revert the release commit).

## v3.10.1647 (7 Dec 2026)
**Cold-water note for outdoor swimming.** In the weather tile, activities on or in water (outdoor swimming, kayaking or paddleboarding, surfing) now carry a note when the day is cold: below freezing (today's low 0° or less) it says cold water can take your breath and strength within minutes, never swim alone, stay close to the edge, keep it short and have warm clothes ready; on a cold day (high 8° or less) a milder "ease in, do not swim alone, warm up straight after". Nothing on a mild day, and walking, gym and the pool never get it. The app has no water temperature, so it goes by the air forecast only and does not guess the water. English only for now (like the other per-activity advice lines).
Tests: new p653; p637, p640, p642 pass.
Rollback: branch backup/pre-v3.10.1647 (revert the release commit).

## v3.10.1646 (7 Dec 2026)
**Alex and Karen demo weeks now carry drinks.** Alex: a coffee with milk most days, a Pepsi Max every other day, two pints of Stella on Friday and Saturday and a bottle on Wednesday. Karen: two teas a day, a Diet Coke every third day, a glass of white wine on Wednesday and two on Saturday. Taken from the starter drink list, so figures, strengths and water-from-drinks match the app. The Drinks card, DRINKS AI line, Weekly alcohol chart, Compare Two Periods row and reports all show working in the demo. Other personas are unchanged.
Also: p152 (demo library clean) was failing since v3.10.1629 on "Coors Light (pint)" from the starter drinks; it now skips starter drinks (generic pub brands with typical strengths, not personal items).
Tests: new p652; p147, p152, p153, p155, p164, p168-p172 pass. Seen rendered at 360px.
Rollback: branch backup/pre-v3.10.1646 (revert the release commit).

## v3.10.1645 (7 Dec 2026)
**Compare Two Periods: Alcohol units / week.** A new row (and a line in the AI read of the comparison) giving alcohol units a week for each period, from the strength set in the Library, averaged over logged days. It appears only when either period has alcohol; a period with none shows 0.0 when the other has some, and nothing shows when neither does. Drinks with no strength set add no units, as everywhere else. No drink names in the AI text.
Tests: new p651; p51, p82, p530, p535 pass.
Rollback: branch backup/pre-v3.10.1645 (revert the release commit).

## v3.10.1644 (7 Dec 2026)
**Zero sugar and Caffeine free in Choose my usual drinks (Pete).** Filter pills at the top of the list: All, Zero sugar (0.5 g carbs or less per portion, worked out from the figures, so Diet Coke, Pepsi Max, Coke Zero and black tea appear with no tagging; 0% beer does not) and Caffeine free (only once you have tagged a drink). Empty group headings hide while a filter is on. The Add a drink form gets a CAFFEINE field: Not set (default, nothing is guessed), Caffeine free or Has caffeine; the tag is saved on the drink, so it also shows as a category in the Library. Languages added (es, de, fr, tr, pt, it, pl, nl).
Not done: caffeine figures (mg), tagging the starter drinks (they stay Not set until you tag them or give label figures).
Tests: new p650; p638, p643, p648 pass. Seen rendered at 360px (dark).
Rollback: branch backup/pre-v3.10.1644 (revert the release commit).

## v3.10.1643 (7 Dec 2026)
**Drinks in the exported reports.** The clinical report (on screen and the copied text) gets a DRINKS section when drinks were logged in the period: days with a drink, days with alcohol, alcohol units and about per week, and how many alcoholic drinks had no strength set (no units). The Weekly summary copy text gets one Drinks line. Counts only, no drink names; nothing appears when no drinks were logged. Same figures as the carer link, from the strength set in the Library.
Not done: the Weekly summary on-screen/print view (copy text only), Compare Two Periods drinks row.
Tests: new p649; p178, p181, p183, p389, p394, p615 pass.
Rollback: branch backup/pre-v3.10.1643 (revert the release commit).

## v3.10.1642 (7 Dec 2026)
**The alcohol-free drinks group is now "0% alcohol" (Pete).** It was "0%", which could be read as zero sugar. Starter drinks, the Add a drink group list and Choose my usual drinks use the new name, and any drink already in your Library under "0%" moves to "0% alcohol" the next time the Library loads, so nothing is left behind. Zero-sugar softs (Diet Coke, Pepsi Max) stay in Soft. Languages added (es, de, fr, tr, pt, it, pl, nl).
Tests: new p648; p635, p636, p638, p639, p641, p643, p645, p646 pass.
Rollback: branch backup/pre-v3.10.1642 (revert the release commit).

## v3.10.1641 (7 Dec 2026)
**Drinks in the carer/clinician link (opt-in).** New switch "Drinks (days with a drink and alcohol units, last 30 days; no drink names)" in the share list. Off by default, no role preset turns it on, named in the carer page's "not shown" line when off. When on, the link carries counts only: days with a drink, days with alcohol, alcohol units and about per week (from the strength set in the Library), and how many alcoholic drinks had no strength (so no units). No drink names, no times. The carer page shows a Drinks section.
Not done: the exported report (PDF/CSV) drinks line (the report builder is separate; still outstanding), Compare Two Periods drinks row.
Tests: new p647; p386, p398, p423 (updated for the new item), p424, p518, p529, p557, p609 pass.
Rollback: branch backup/pre-v3.10.1641 (revert the release commit).

## v3.10.1640 (7 Dec 2026)
**Drinking guidance by country, always inside the Drinks "?" (Pete: it can't be optional, so make it location specific, with general guidance as the backup).** It follows the device language/region, then time zone, unless you pick a country under "Guidance for:" (Automatic, UK, Australia, Canada, US, Somewhere else). UK: no more than 14 units a week (CMOs). Australia: 10 standard drinks a week and 4 in a day (NHMRC 2020), shown as about 12.5 of the app's units. Canada: 0 no risk, 1-2 low, 3-6 moderate, 7+ high (2023). US: 2025-2030 guidelines set no numeric limit, only drink less (2020-2025 said 2 a day men, 1 women). Anywhere else, or "Somewhere else", gets the general text: guidance differs by country, and the World Health Organization gives no safe number (no level of alcohol is safe; less is lower risk). It also shows "This week: N units so far (Monday to today)". The Weekly alcohol chart gets a dashed reference line only for the UK (14) and Australia (12.5 units); none where there is no weekly number. Languages added (es, de, fr, tr, pt, it, pl, nl).
Not checked: the US 14 g standard drink figure is from general knowledge, not a fetched source; translations are machine-assisted.
Tests: new p646; p635, p638, p639, p641, p645 pass.
Rollback: branch backup/pre-v3.10.1640 (revert the release commit).

## v3.10.1639 (7 Dec 2026)
**Drinks in the AI context.** The context sent with Ask AI and the coach now carries one DRINKS line when drinks were logged in the period: drink days of days logged, alcohol units in total and per week (from the strength set in the Library; alcoholic drinks with no strength are counted but given no units, and the line says so), what the drinks supplied per day in calories and carbs (and their share of logged calories), water that came from drinks, and the groups logged most. Only what was logged: nothing is guessed, and no line appears when no drinks were logged. The AI is told to treat it as a pattern in their own data, not a target, and not to tell them to stop or change drinking.
Not done: the exported report (PDF/CSV), the carer/clinician share item (opt-in), Compare Two Periods drinks row.
Tests: new p645; p176, p181, p183, p383, p63 pass.
Rollback: branch backup/pre-v3.10.1639 (revert the release commit).

## v3.10.1638 (7 Dec 2026)
**The fasting card says what restarted your fast (Pete: it reset on black tea, Pepsi Max and vodka).** Checked: it was the vodka. A 25ml single at 40% is about 55 kcal, over the 50 kcal fast-breaking limit; black tea (0) and Pepsi Max (about 0) never count. Pete confirmed the behaviour is right (anything that counts and pushes over the limit should restart the fast), so nothing about the rule changed. The card now shows a line under the timer: "Fast restarted by Vodka (single) (55 kcal, over your 50 kcal limit)", naming the entry that set the last-meal time, its calories and your limit (Settings > fasting). Hidden when nothing is timing.
Strings in 8 languages (tools/lang_add_fast_why.py). Tests: new p644; p63, p113, p215, p310, p391, p455, p474, p432, p163 pass.
Rollback: branch backup/pre-v3.10.1638 (revert the release commit).

## v3.10.1637 (7 Dec 2026)
**Remove a portion pill where you log (Pete).** The usual-portion pills (30g 125kcal, 50g ...) shown on the Log tab preview and the Library's Log sheet now have a small ✕ beside each saved amount. Tap it and that amount is removed from the food, the pills refresh, and an Undo toast puts it back. The food's own base portion (the one its figures are per) has no ✕ and cannot be removed this way; change it in the Library edit form. The Library edit form's ✕ chips work as before and share the same remove-and-Undo code.
Tests: p628 extended (cross only on saved pills, remove, base untouched, Undo); p618 passes.
Rollback: branch backup/pre-v3.10.1637 (revert the release commit).

## v3.10.1636 (7 Dec 2026)
**Add a drink (Pete: is there a way to add new drinks?).** An **Add a drink** link on the Drinks card (and on the empty card) opens the normal Add to Library form with the same four routes as any new food (search online, AI, scan barcode, read a label) plus the drink fields: strength % ABV, group (shorts, beer and lager, wine, cocktails, 0%, soft, hot, or **My own group**, e.g. kombucha) and Counts toward my water. A group and a size in ml are needed, and alcohol needs a strength; alcohol-free groups need none. It saves as a proper drink (strength, "alcohol" and "drinks: group" categories) and goes straight onto the Drinks card, units included. A plain Add Food shows none of this, and cancelling resets the form. Per-100g is hidden for drinks (a drink is a portion in ml).
Strings in 8 languages (tools/lang_add_add_drink.py). Tests: new p643; p638, p639, p636, p501, p399, p162, p220 pass.
Rollback: branch backup/pre-v3.10.1636 (revert the release commit).

## v3.10.1635 (7 Dec 2026)
**Weather moves to Move; the heat part of your water target explains itself (Pete).** The weather tile now sits on Move, just after Exercise today, because its main job is advice for the exercise you do; it is no longer a Today card. Same controls (up, down, hide, fold, "?"), and the hidden list at the top of Move brings it back. A saved Today order keeps everything else; if you had hidden Weather on Today it stays hidden on Move; a saved Move order gets Weather after Exercise today. Hiding still asks first and says it also gives exercise advice while the water target still uses the weather. On Today the weather shows where it changes something: the Water headline, e.g. "/ 2800ml (+300ml exercise, +500ml heat)", and **+500ml heat is now tappable**: it says "Water target +500ml because of a 34° day" with a See weather button that opens the tile on Move. A mild day adds no heat part. Search says "Weather and my exercise (Move)". The user guide and settings note now say Move.
Not done: the toast is English only. Tests: new p642; p36 rewritten for Move; p31, p35, p37, p427, p428, p446, p637 now open Move first; p198, p63, p199 updated; p443, p640, p149, p202 pass.
Rollback: branch backup/pre-v3.10.1635 (revert the release commit).

## v3.10.1634 (7 Dec 2026)
**Food and drinks / Food only / Drinks only on Trends (Pete: separate drinks-only metrics, or food and drinks).** A row of three pills under the period buttons on Trends. Calories, protein and carbs for past days (and today) are added up from the entries that are drinks, that are not, or both, and Compare Two Periods follows the same choice and says so on the card. Chosen once, remembered. Today and your daily targets always count both (Pete chose Trends and Compare only), and the energy-balance figure still uses the whole day. Days with no entries (imports) stay in Food and show no drinks. A drink is a Library item with a drink strength or a "drinks:" group (the starter drinks and anything you add that way). Pills match the period buttons; fit at 360 wide.
Not done: History screen, reports and AI context still show the whole day; units/water in the drinks-only view.
Strings in 8 languages (tools/lang_add_scope.py). Tests: new p641 (and p640 weather seasons mock); p136, p153, p327, p330, p49, p51, p530, p535, p82, p84 pass.
Rollback: branch backup/pre-v3.10.1634 (revert the release commit).

## v3.10.1633 (7 Dec 2026)
**Drinks now count toward your water (Pete: tea, coffee, hot chocolate too).** Before this, only the old name rule (a zero-calorie item called water, tea, coffee and so on) added water; Library drinks did not. Now every Library drink says whether it counts: **Counts toward my water: Automatic / Yes / No** in the Library edit form. Automatic means alcohol-free drinks count their ml (tea, coffee, lattes, soft drinks, 0%) and alcohol never does; Yes lets you count a drink that is mostly water, No stops one counting. The starter pack drinks are set this way (hot drinks and soft drinks Yes, alcohol No). Taking a drink back, deleting the entry or using Undo removes (or restores) exactly the water it added, and the Drinks card shows how much of today's drinks counted. A food that is not in the Library still uses the old name rule. Starter drinks now also carry fat so lattes and flat whites are complete.
Not done: hot chocolate (no confident figures; add it from your tin's label and it counts as a drink), editing the amount of an already logged entry does not re-sync its water, the water note is English only.
Strings in 8 languages (tools/lang_add_drinks_water.py). Tests: new p639; p638, p636, p158, p425, p489, p548, p549 pass.
Rollback: branch backup/pre-v3.10.1633 (revert the release commit).

## v3.10.1632 (7 Dec 2026)
**Drinks card on Today (Pete: a second beer should be one button).** Your usual drinks, each with a **−** and a **+**: + logs one Library portion now (a pint, a 25ml single, a 175ml glass, with the ml amount so units count), − takes back the latest entry made from the card today. − never removes a meal that merely contains the drink. A line under shows today's drinks and units. Choose my usual drinks (grouped by shorts, beer, wine, cocktails, 0%, soft); until you choose, the drinks you log most appear. No drinks in the Library: one button adds the starter drinks. Same card controls as its neighbours (up, down, hide, fold, "?"), a Filter pill when hidden, saved order migrates (it slots in after Water), findable in search, "hide the drinks card" by voice. The demo personas now carry the starter drinks and show the card working. Starter drink names now read like 25ml (no space), so the Library does not capitalise "Ml".
**Fixed:** the weather tile's "Add your own" name box was squeezed to a sliver beside the dropdown and Add button (seen on Pete's phone); it now has its own full-width row.
Strings in 8 languages (tools/lang_add_drinks_card.py). Tests: new p638; p636, p158, p149, p196, p601, p63, p89, p183, p36 (order now includes drinks), p637 (name box width) pass. Not done: drinks-only/food-and-drinks scope choice for metrics, Compare Two Periods row, share item, AI/report lines, drinks in the Karen and Alex weeks, a video.
Rollback: branch backup/pre-v3.10.1632 (revert the release commit).

## v3.10.1631 (7 Dec 2026)
Weather tile My exercise text in 8 languages (tools/lang_add_weather_exercise.py); the invitation line's emoji moved outside the translated text so it translates. The per-activity advice lines are built in code and stay English for now. Tests p637, p36, p446 pass.
Rollback: branch backup/pre-v3.10.1631 (revert the release commit).

## v3.10.1630 (7 Dec 2026)
**Weather tile: My exercise.** Tick what you do (walking, running, cycling, hiking, golf, outdoor swimming, kayaking or paddleboarding, surfing, gym, swimming pool, yoga or home workout, classes, or add your own) and the weather tile advises for each one: indoors says the weather does not change it, on or in water ignores rain (strong wind and storms still count), outdoors prefers dry. Each outdoor activity can have a finish-by time and "daylight only" (sunrise and sunset worked out on the phone). Past the finish-by time it says nothing is comfortable and, for walkers, when tomorrow looks best. Indoor-only people no longer see heat, rain, effort or hour-strip advice; water-only people do not get the rain tip. Hiding the tile now asks first and says it also gives exercise advice while the water target still uses the weather. Advice only; nothing is blocked. New search entry "Weather and my exercise". Tests: new p637; p31, p36 (hide control), p37, p427, p428, p443, p446, p182 pass.
Not done: strings are English only for now (about 25 new), AI context and reports line, demo-persona weather, a short video, other restrictions (pollen, air quality, tides).
Rollback: branch backup/pre-v3.10.1630 (revert the release commit).

## v3.10.1629 (7 Dec 2026)
**Drinks, second step: a starter drinks pack, and Clear sample data.** Settings and the first-run "How do you like to eat?" screen get a separate **Add starter drinks** option (ticked by default): 74 common drinks with portion, strength (% ABV) and typical figures, in six groups people can add to or rename in Manage Categories: drinks: shorts (gin, vodka, whisky, rum, brandy, tequila, in UK 25 ml singles with well-known brands), drinks: beer (lagers and Guinness by the pint or bottle), drinks: wine (generic and well-known wines, prosecco, champagne, cava), drinks: cocktails (eleven, each named with its exact recipe), drinks: 0% (alcohol-free lager) and drinks: soft (colas, Fanta, Red Bull, juices, tonic, soda, water). Alcoholic ones also carry the alcohol category, so the Weekly alcohol card counts them. They go in the same library as the foods, tagged as starter, so one tap on Remove starter drinks takes only them (foods and recipes have their own Remove button).
**How the figures are made (nothing guessed):** alcohol grams = ml x % x 0.789; kcal = alcohol g x 7 + 4 x (carbs + protein); carbs and protein are typical for the type of drink (stated in tools/gen_drink_pool.py), not a brand's label. Brand strengths are typical UK label values and can differ by bottling; the pool says so. Run tools/gen_drink_pool.py to rebuild.
**Clear sample data.** The first time cupboards & stock is turned on you are asked once: Clear them for me (removes sample foods, recipes and drinks you have not used; anything in your log stays), Let me choose (a ticked list, used ones start unticked), or Keep them (they become yours: the starter tag goes). Settings has Clear sample data... to reopen it any time. Editing a starter food or drink now also makes it yours, so Remove starters never takes something you changed (the old text promised this but the tag stayed).
Strings in 8 languages (tools/lang_add_drink_pool.py). Tests: new p636; p158, p159 (separate drinks box), p221, p262, p218, p193, p358, p635 pass. Not done: stock counts are never invented for kept items (you count them in My cupboards); drinks in the demo personas, quick-log Drinks row, drinks-only/food-and-drinks metrics choice, 0% brands (add when a label is supplied).
Rollback: branch backup/pre-v3.10.1629 (revert the release commit).

## v3.10.1628 (7 Dec 2026)
**Drinks, first step: Weekly alcohol on Trends.** A Library item can now carry an **Alcohol strength %** (Log > Library > Edit > More info; 0 = alcohol-free, empty = not set). Insights > Trends gets a **Weekly alcohol** card built like Weekly workouts: units a week (units = ml x % / 1000, the amount of a drink read as ml), drinks counted, and how many had no strength set (counted, never guessed). Works on past days too, by drink name; days older than 30, whose log is slimmed away, keep a small summary so the chart does not lose them. Hide/show, reorder, Heart & sleep filter pill, "?", Trends search entry, older saved card order gets it after Weekly workouts. All eight languages, guide updated. Tests p635 (new), p571, p136, p390, p626, p63, p11, p111 pass. Seen rendered (dark theme, phone width); light theme and a real phone not checked.
**Not done yet for Drinks (still on the list):** a quick-log Drinks row in Log, a drinks row in Compare Two Periods, the carer/clinician share item, AI context and reports, demo-persona sample drinks, non-alcoholic drinks and the stock switch, a video. Only drinks found by the word "alcohol" category or with a strength set are counted; a drink the app does not recognise by name is not counted until its strength is set on a Library item with that name.
Rollback: branch backup/pre-v3.10.1628 (revert the release commit).

## v3.10.1627 (7 Dec 2026)
**First run: everyday goals first.** On "What would you like to start with?" the first choice was "Brain tumour tracking", which made the app read as medical before anyone had seen anything else. The order is now Keep it simple, Losing weight, Show me everything, then Brain tumour tracking. Nothing else changed (same buttons, same packs, same wording). Tests p92, p486, p458, p01, p159 pass. Order seen in a screenshot; whole screen not checked on a phone. (Pete, 7 Dec: the app should read as the standard way to look after yourself, with the medical side one strong chapter, not the front door.)
Rollback: branch backup/pre-v3.10.1627 (revert the release commit).

## v3.10.1626 (7 Dec 2026)
**Coach note in the carer/clinician share (opt-in).** "What this link shows" now offers **Coach note** once there is a real Coach note (never for the demo's sample note). Off by default, no role switches it on, absent from the link and named in "Not shown on this page" until switched on. When on, the link carries the latest note as written (four short parts and how many days it read), and the carer page shows it as "Coach note", saying it came from the person's own AI Coach and is not medical advice. Guide updated. Test p634 (modelled on p609); p609, p386, p398, p423, p529, p557, p178 re-run. Not done on purpose: the Coach is not added to the AI-written Monthly Summary (it would feed AI text back into AI). Not seen on a phone.
Rollback: branch backup/pre-v3.10.1626 (revert the release commit).

## v3.10.1625 (7 Dec 2026)
**Coach: your notes are kept.** Each Coach note is now saved (up to 26, about half a year of weekly notes) inside your data, so backup, restore and export carry them; before this only the latest was kept, in one browser setting that backups missed. Once there are two or more, an "Earlier notes (n)" section under the note lists them by date; tap a date to read that note. The single note saved before this release moves into the list by itself. Translated in all eight languages. Test p633 (two runs, reload, tap an older one, cap, migration); p630, p631, p111 re-run. Seen rendered (dark theme, 390 wide); light theme not checked. Still to do for the Coach: the reports and opt-in clinician share.
Rollback: branch backup/pre-v3.10.1625 (revert the release commit).

## v3.10.1624 (7 Dec 2026)
**The 3-AI check says what it costs.** "Verify across 3 AIs" makes three AI calls, so it uses 3 of the person's AI answers (the worker already counts it as 3). The big button now carries a small line, "Uses 3 of your AI answers" (and the small 🔍 tooltip says the same), so a free user sees what Premium's bigger daily allowance buys. Hidden when the person uses their own AI key, because then nothing is used. Translated in all eight languages. Test p632; p111 and p631 re-run. Not seen rendered on a phone: the button only appears inside the AI meal preview.
Rollback: branch backup/pre-v3.10.1624 (revert the release commit).

## v3.10.1623 (7 Dec 2026)
**Nightly-sweep fixes (Coach preview).** (1) The Coach preview card on Insights > Trends listed "Symptoms, supplements, treatments and your usual routine" even for people whose set-up (for example Losing weight) hid the Symptoms and Treatment cards; that line now hides itself when both cards are hidden (p458). (2) The Google Play build (?src=play) showed the Coach card's "Premium, coming soon" text and its Register interest link; the whole card is now hidden there, like the other Premium cards (p485). Tests: p136 (the Coach card is now an expected new default Trends card) and tools/split_premium.py (two new internal notes are private, p131) updated.
Rollback: branch backup/pre-v3.10.1623 (revert the release commit).

## v3.10.1622 (6 Dec 2026)
**Coach, live for a Premium licence.** The card on Insights > Trends now has a real Coach: choose Last 7 or 28 days, tap Generate, and it writes a short note in four parts (What went well, What drifted, A pattern worth knowing, One thing to try this week). It stitches together what the app already has: Ask AI's patient context and daily table, symptoms / tags / treatments, and the measured meal times, gaps between meals and overnight fast. It says how many days it read and how many had meal times, sleep and steps; missing figures stay missing and are never guessed. Links to the meal-time, sleep and fasting cards; the note is kept and comes back after a reload. Without a licence everyone sees the preview. In demo mode no AI is called: a labelled "Sample note (demo data, not AI)" is shown. Not medical advice, no treatment advice. 8 languages. Test p631.
Rollback: branch backup/pre-v3.10.1622 (revert the release commit).

## v3.10.1621 (6 Dec 2026)
New preview card on Insights > Trends, second after "This week at a glance": **Coach (Premium, coming soon)**. Says what the Coach will read (what you eat and when, gaps between meals, sleep, steps, workouts, weight, heart rate and HRV, symptoms, supplements, treatments, routine), shows an example note clearly labelled "not your data", and links only to Register interest. Standard show/hide, reorder and "?" like its neighbours; a Settings switch in the "This week at a glance" settings card; in the Patterns filter group and in search; 8 languages. Nothing is shipped from roadmap item premium-ai-digest yet (the real Coach is still planned). Test p630.
Rollback: branch backup/pre-v3.10.1621 (revert the release commit).

## v3.10.1620 (6 Dec 2026)
Translations: 24 more Settings help texts (weight and body-composition notes, BMR/TDEE help, step and pace notes, water target and best-time-outdoors rules, CSV template and import help, recipe idea notes) now show in all 8 other languages. Formula lines stay in English. New checker: tools/lang_missing.py lists long English texts with no entry.
Rollback: branch backup/pre-v3.10.1620 (revert the release commit).

## v3.10.1619 (6 Dec 2026)
The very first welcome screen now says first that MaxedHealth is for everyone: "Whether you want to eat better, lose weight, build muscle or manage a health condition, you choose what to track." (Pete, 6 Dec: people were being lost at the first hurdle.) Translated into the 8 other languages.
Rollback: branch backup/pre-v3.10.1619 (revert the release commit).

## v3.10.1618 (6 Dec 2026)
Overnight fix, no change to what the app does: two code comments added on 5 Dec named the developer as bare "Pete"; now Pete Spence (p64). The Premium preview test (p125) now looks for the optional "watch, ring or scales" sync row that v3.10.1617 introduced, instead of the word "wearable". Test p595 now dates its planned meals relative to today, because the app drops planned meals older than a few days. tools/split_premium.py marks CHAIN_DESCRIPTIONS.md, COMPETITOR_MATRIX.md, FLAGSHIP_STORYBOARD.md and PREMIUM_COMPARE.md as private (p131).
Rollback: branch backup/pre-v3.10.1618 (revert the release commit).

## v3.10.1617 (5 Dec 2026)
Premium wording rewritten with Pete (5 Dec): the demo's Today card now reads "Premium: more of it, done for you" and leads with meal idea to plate and the analysis that joins food, sleep, exercise and weight; watch, ring and scales sync is optional and no longer a brand list that makes people without a device feel it is not for them. The preview now lists More automation, Deeper analysis, AI included, then sync ("a step-by-step wizard connects it"), support and privacy. Nothing says "allowance", "tokens" or "no key", since a free own key exists. Card headline and body translated into all 8 languages (`tools/lang_add_premium2.py`); the preview rows are English only, as before. Test p132 extended (new rows present, no allowance or key wording, new headline). Looked at in a rendered screenshot, dark and light. Not checked: a real phone, and the preview rows in other languages.
Rollback: branch backup/pre-v3.10.1617 (revert the release commit).

## v3.10.1616 — Last Settings help sentences translated

- The step baseline help, the "Gentle nudges" heading and the shared-account AI limit sentence (with its daily number kept) are now in all eight language packs. Everything else in the Settings help was already translated by earlier releases, so the old "Settings paragraphs still English" note was out of date.
- Deliberately still English: the long "what each feature sends to the AI" privacy paragraph (Pete, 5 Dec 2026: privacy wording should not be machine-translated). "Easy effort" stays as the app's own English label.
- Rollback: branch `backup/pre-v3.10.1616`.

## v3.10.1615 — Save a usual portion from the Log tab

- When you log a library food from the Log tab (typed name, fuzzy match, or picked from a list), the preview now shows the same usual-portion pills as the Library's "Log from Library" sheet, plus the dashed "＋ Save 25g" button when the amount in the box is not already a portion. Tap a pill to use it; tap Save to keep the amount. Undo is in the toast. Same functions and look as the Library sheet, so nothing new to learn.
- Only for a food that matches a library item by exact name and has a gram or ml portion (a saved meal's "1 serving" and non-nutritional items get none), same rule as the Library sheet.
- Rollback: branch `backup/pre-v3.10.1615`.

## v3.10.1614 — Switch a Library item to Non-nutritional

- The Library edit form has a new TYPE switch, Food / Non-nutritional (with a "?"), styled like the Meal type chips. Non-nutritional is for soap, bin bags, foil: it hides the calorie, macro, usual-portion and meal-type boxes, and the item saves with no figures at all (a Food still needs calories, protein and carbs). Nothing is wiped: the old numbers stay stored, so switching back to Food brings them back.
- On the Library list a non-nutritional item shows a "Non-nutritional" badge instead of its macros and has no LOG button; the 📦 button puts it in My cupboards as non-nutritional. New Library filter entry "Non-nutritional only".
- Non-nutritional items are skipped by meal and text matching (so "Dove" is never matched to something you ate), meal suggestions, the nutrient audit, Fill the gaps and the bulk no-fibre rule, so they are never nagged about missing figures. If the item is already in My cupboards its non-nutritional flag is kept in step.
- Uses the existing `nonFood` flag that My cupboards and the shopping list already had; the library CSV backup already carries extra fields, so nothing else changes. Strings added for the 8 languages (`tools/lang_add_nonfood.py`). Test: p627. [roadmap:non-nutritional-library]
- Rollback: branch `backup/pre-v3.10.1614`.

## v3.10.1613 — Trends distance follows the km/miles setting

- The Trends distance card ("mi avg"), its chart label, the Distance drill-down chart and the Activity & Vitals day row now use the distance unit in Settings instead of always km. Stored distances stay in metres, so switching the setting changes only what is shown. No new text. Test p626. Rollback: branch backup/pre-v3.10.1613.

## v3.10.1612 — GPS workout splits follow the km/miles setting

- On an imported GPS workout (TCX/FIT/GPX), the per-split breakdown was always per kilometre. It now follows the distance unit in Settings: each mile, pace per mile, and a last partial split in miles. The file import itself stores metres, so nothing stored changes. New text: "Each mile: ..." (8 languages). Test p561 extended. Rollback: branch backup/pre-v3.10.1612.

## v3.10.1611 — "Try it in the demo" opens the closest demo person; Try it first links work in the guided tour [roadmap:see-it-in-use]

- "Try it in the demo" now opens the demo person closest to your own condition, goal, low-carb or not, sex and age (read from this device only). With no profile yet it opens the tile's default person. The box names who it will open.
- The guided tour ("Tiles on this screen") shows the Try it first links as real, tappable links on every tile (demo, video, how it works, YouTube channel with its logo). Tiles without their own clip get the user guide and the channel. Previously the box was flattened into plain, dead text.
- New text: "Demo person closest to you: {0}" (8 languages). Test p625. Rollback: branch backup/pre-v3.10.1611.

## v3.10.1610 — YouTube channel link with the guide links [roadmap:see-it-in-use]

- A YouTube-logo link to the MaxedHealth channel now sits with the other guide links: the welcome card and the Guides row on Today (same pill style as "How it works"). The Try it first box uses the same logo. Shown only online. No new text, so no new translations. Rollback: branch backup/pre-v3.10.1610.

## v3.10.1609 — Code comment naming (nothing the app does changed)

- Nightly sweep 5 Dec: one code comment added on 4 Dec named the developer without the full name; now Pete Spence (p64). Rollback: branch backup/pre-v3.10.1609.

## v3.10.1608 — Try it first: "Read how it works" on the send/receive and nutrient-cover tiles [roadmap:see-it-in-use]

- Those tiles' Try it first box now also links to their section in the user guide (send and receive, send by code, nutrient cover). Rollback: branch backup/pre-v3.10.1608.

## v3.10.1607 — Keep in step: groundwork helpers (no visible change) [roadmap:switch-device]

- Adds the shared building blocks a future two-way "Keep in step" between devices needs: an id and edited-time stamp, a remembered-deletions list per store, and a repeatable id for older entries. Nothing calls them yet; no screen, setting or saved data changes. Test p623. Rollback: branch backup/pre-v3.10.1607.

## v3.10.1606 — Try it first: demo links on Tableware, Language and Recipes tiles [roadmap:see-it-in-use]

- Those three tiles' "?" now offer "Try it in the demo" (Doris, on Settings or the Library). The send/receive-by-code and nutrient-cover tiles stay video-only: their help sits in a pop-up sheet or a built screen with no demo page of its own. Rollback: branch backup/pre-v3.10.1606.

## v3.10.1605 — Try it first: link to the YouTube channel [roadmap:see-it-in-use]

- Tiles with a video now also show "More videos on YouTube" (the channel page), online only, in all eight languages. Rollback: branch backup/pre-v3.10.1605.

## v3.10.1604 — Try it first: demo links on the Carer/clinician, Health Connect and Steps tiles [roadmap:see-it-in-use]

- Those three Settings tiles' "?" now offer "Try it in the demo" (opens Doris on Settings) beside the video link. Rollback: branch backup/pre-v3.10.1604.

## v3.10.1603 — Try it first: the Statistics tile also offers the demo [roadmap:see-it-in-use]

- The Statistics "?" now has "Try it in the demo" (opens Doris on Statistics) beside the video link. Rollback: branch backup/pre-v3.10.1603.

## v3.10.1602 (4 Dec 2026)
"Try it first" [roadmap:see-it-in-use]: eleven more tiles now offer "Watch it on video", linking to the public clip that matches them (online only): carer share, tableware, statistics, Move files out / phone to phone (QR), send by code, language, Health Connect open, steps plan, nutrient cover, recipes. They are video-only for now: a demo screen and guide section for each are still to be chosen. Test p621 checks every link (and that none offers a demo that is not set up); the Move files out help was also looked at in a rendered screenshot (dark theme; light theme not compared).
Rollback: branch backup/pre-v3.10.1602 (revert the release commit).

## v3.10.1601 (4 Dec 2026)
"Try it first" [roadmap:see-it-in-use]: the "This week at a glance" tile now offers "Watch it on video", linking to its public clip (shown only when you are online). Test p621 checks the link online and its absence offline (neighbour p608 passes). Same day, three clips went public: This week at a glance (Insights), Breakfast and lunch foods (Logging your food), Shopping Other phone (Your kitchen).
Rollback: branch backup/pre-v3.10.1601 (revert the release commit).

## v3.10.1600 (4 Dec 2026)
Translations [roadmap:see-it-in-use]: the four "Try it first" labels (Try it first, Try it in the demo, Watch it on video, Read how it works) are now in es, de, fr, tr, pt, it, pl and nl (machine-assisted, same as the other packs). Test p621 checks every pack has them. No video id is set yet: the only tile with an entry (This week at a glance) has a clip that is built but not yet voiced or published.
Rollback: branch backup/pre-v3.10.1600 (revert the release commit).

## v3.10.1599 (4 Dec 2026)
Fix (Pete, 4 Dec: "I don't think it comes with a third prompt?"): in the Log box the extra-photo buttons said "2nd photo" / "2nd image or PDF" even after a 2nd photo was queued, though a 3rd could still be added. They now say "3rd" once a 2nd photo is in, and go back to "2nd" for a new first photo; they still hide at 3 photos. Test p564 extended (neighbour p597 passes). Checked by test text, not by a rendered screenshot, and the two labels are not in the language packs.
Rollback: branch backup/pre-v3.10.1599 (revert the release commit).

## v3.10.1598 (4 Dec 2026)
Docs and wording (Pete, 4 Dec): the review screen shown before a recipe is logged can be used as a base for a one-off variation (change amounts, swap, add or remove ingredients; only that log entry changes, the saved recipe stays as it is). The prompt above the review now says so, and the user guide says so and points to Edit for a permanent change. Test p622 walks it. Still to do: a short clip (Max, queued).
Rollback: branch backup/pre-v3.10.1598 (revert the release commit).

## v3.10.1597 (4 Dec 2026)
New, first slice: "Try it first" [roadmap:see-it-in-use] (Pete, 4 Dec). Inside a tile's "?" help there can now be a separately coloured box with a short button, "Try it first", that opens up to three pointers: "Try it in the demo" (opens the demo on the matching screen; your own data is kept aside and Exit demo brings it back), "Watch it on video" (only when the clip is public and you are online) and "Read how it works" (the matching part of the guide). One list in the app (MH_TRY_IT) holds every pointer, so replacing a video changes one entry. First tile: the "This week at a glance" summary on Trends. The YouTube channel icon beside the guide link is not added yet (waiting for the channel address to be confirmed). Not done yet: more tiles, language strings for the three labels, a Settings search entry. Test p621 (neighbour p608 passes); checked in light and dark.
Rollback: branch backup/pre-v3.10.1597 (revert the release commit).

## v3.10.1596 (4 Dec 2026)
Fix (Pete, with a screenshot): in Manage devices, Zepp/Amazfit showed no "Built in:" file-pattern line while RingConn, Withings, Garmin and Health Connect did. The built-in rules were filed under "Zepp" and "Amazfit", and the device is listed as "Zepp/Amazfit", so nothing matched. The rule is now found by a word in the device name. Test p620.
Rollback: branch backup/pre-v3.10.1596 (revert the release commit).

## v3.10.1595 (4 Dec 2026)
Fix (Pete, with a screenshot): duplicate lines in Weight Phase History. When the goal changed by itself (or from the Goal buttons), two lines for the same day could appear, "lose" and "loss", because the Goal button wrote "lose" while the automatic switch then added "loss" as well. The history reader only counts "loss" as losing weight, so a "lose" line was being read as maintain. Now one spelling ("loss") is written, "lose" is read as "loss", the automatic switch adds nothing extra, and two lines for one date count once (the last wins), so existing duplicates need no editing. Test p619 (fails on v3.10.1594, passes now); p457 neighbour passes.
Rollback: tag pre-v3.10.1595 (revert the release commit).

## v3.10.1594 (4 Dec 2026)
Nightly fix, two bugs. (1) Deleting a log entry soon after logging could lose its Undo: the background "missing figures filled in" message arrived a couple of seconds later and took its place, so tapping Undo reversed the fill instead and the entry stayed deleted. The background message now waits until any Undo on screen has gone. (2) Since v3.10.1584 the ✕ that empties a search box was read out to screen readers as "Close"; it is now "Clear" (in every language pack). Tests: p593 and p614 gain checks for both. Found by p547 and p404 in the nightly sweep.
Rollback: branch backup/pre-v3.10.1594 (revert the release commit).

## v3.10.1593 (3 Dec 2026)
New: usual portions [roadmap:usual-portions]. A library food can now keep several usual amounts as well as its base Portion. On Log from Library they show as tap-to-use pills with their calories (the base portion first); type a different amount and a dashed "+ Save 75g" pill adds it with one tap, with Undo. Saving never replaces another amount (up to eight per food). The library editor lists them as chips with a cross and a "?"; remove has Undo. Amounts are grams or ml only and the numbers are scaled from the food's own Portion, nothing is estimated. Meal entries (1 serving) do not get the row. They ride in the library backup and export with the food. Not yet in the recipe builder's ingredient amounts. The Log from Library sheet now scrolls on short screens (max height 92 dvh) because the pills made it taller. Test: p618.
Rollback: branch backup/pre-v3.10.1593 (revert the release commit).

## v3.10.1592 (3 Dec 2026)
Code comments only (nothing the app does changed): three comments added on 2 Dec named the developer as bare "Pete"; they now say Pete Spence (p64 guards this). Found by the nightly sweep. Also the p610 test no longer races the app's own background workout loads (test only).
Rollback: branch backup/pre-v3.10.1592 (revert the release commit).

## v3.10.1591 (2 Dec 2026)
Demo data: the sample history is now kept newest first, the same order the real app uses (it was built oldest first). Because of that the Weight card's 14-day trend compared today's weight with today's own entry, so for a weight-loss persona such as Doris the verdict flipped between "Losing", "Flat, not progressing toward loss target" and "Gaining, moving away from loss target" from one demo load to the next. Found while recording the simple v full videos. The random scatter on each persona's sample weights is also scaled to that persona's own slope now (it was a flat plus or minus 0.2 kg). Demo only; the real app's own history order and verdict logic are untouched. Checked: 30 demo loads of Doris, then the demo, theme and library persona tests. Rollback: branch backup/pre-v3.10.1591.

## v3.10.1590 (2 Dec 2026)
Accessibility, part 3 (light-theme colour contrast, Pete's design call: darken both): in the Light theme (and its Pulse variant) the accent/green moved from #0ea875 (3.05:1 on white) to #067a57 (5.3:1) and the amber/yellow from #d97706 (3.19:1) to #a84a07 (5.8:1, 5.1 on grey cards). Same hues, deeper shade; dark themes unchanged. Theme swatch, demo accent and the accent table follow. Checked: before/after render of Today (light), p191, p229 and p614 pass. Still open: red (#dc2626, 4.8 on white, 4.3 on grey cards) and the light Vital blue (#0284c7, about 4.1); the blue WEIGHT label heading looked pale and was not measured. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1590 (revert the release commit).

## v3.10.1589 (2 Dec 2026)
Demo mode: the AI ingredient lookup and "Try something new" now answer properly (found while recording the recipe videos). Under Online Search, "Try AI" in a demo used to show "AI search failed: ... is not valid JSON"; it now returns an estimate card in the right shape: a food from the demo library with its own numbers per 100 g, a couple of sample pantry items (espresso coffee, sweetener), or a plainly labelled "(sample numbers)" entry for anything else, never a real estimate. And asking "Try something new" for a tiramisu in a demo returns a Keto tiramisu (seven ingredients, five steps) instead of the fixed sample traybake; the ingredients the demo library has are matched, and the two it lacks are flagged "add nutrition" with the Search online / Enter manually buttons. Every other demo request is unchanged. Demo mode only: nothing changes for real use. Test p617.
Rollback: branch backup/pre-v3.10.1589 (revert the release commit).

## v3.10.1588 (2 Dec 2026)
Reports no longer greets you with a red warning (found while recording the statistics video). Opening Reports, changing the range or picking a column re-ran the query box by itself, and with no value typed yet it showed the red "Enter a value to filter" box before you had done anything. Those automatic runs now stay quiet; pressing Run Query with nothing entered still shows the boxed warning, so the "feedback must be noticed" rule (21 Nov) holds where it matters. Test p616 (new, Alex and Sam: quiet on open, quiet on re-run, still warns on Run, boxed, real value works); p13, p522, p541 re-run and pass.
Rollback: branch backup/pre-v3.10.1588 (revert the release commit).

## v3.10.1587 (2 Dec 2026)
Statistic bar charts read properly (Pete, 2 Dec: polish before the video). The bar labels were cut mid-word ("Chicken s", "Fish & ne", "Jacket po"); they now keep whole words on up to two lines and only end in an ellipsis when still too long, and the values above short bar charts carry their unit (53.1g). Same drawing code on the Statistics card, Today and the clinician view, so all three improve together. Test p615 gains whole-word and unit checks; p180, p183, p185, p452, p541 re-run and pass. Seen rendered in the clinician view.
Rollback: branch backup/pre-v3.10.1587 (revert the release commit).

## v3.10.1586 (2 Dec 2026)
Statistics reach the care team as a graphic, not only a list (Pete, 2 Dec: "could a graphic be sent to the carer/clinical team as part of the report?"). A statistic you share (Include in summaries, clinician view and AI) and display as bars, a donut or a line is now drawn as that chart under "Saved statistics" in the clinician view and the weekly summary, in the statistic's own colour, with the ranked list underneath so it still reads in black and white, in Copy text and when printed. List and table statistics stay text; nothing is shared unless the box is ticked; hidden statistics are never drawn. The printable (white) page uses fixed colours so the chart prints correctly. Same drawing code as the card, so the two cannot drift apart. Guide updated. Test p615 (new: every display type, light and dark, hidden, empty, both reports); p180, p183, p185, p452, p541 re-run and pass. Seen rendered in the clinician view with a bar and a donut.
Not done: the Compare Metrics chart already exports as an image or a report package; statistics are still text in the plain-text copy (by design).
Rollback: branch backup/pre-v3.10.1586 (revert the release commit).

## v3.10.1585 (2 Dec 2026)
Accessibility, part 2 (contrast): the caption/hint text colour (--text3) measured 2.4-3.2:1 in every theme, below the 4.5:1 AA minimum. Raised in all seven theme definitions (aurora, carbon, slate, light, vital dark and light, default dark) to at least 4.5:1, keeping each theme's hue; captions are slightly brighter on dark and slightly darker on light, nothing else changes. Checked in a before/after render of the Library screen (dark and light); p586, p111, p612 and p614 pass. Still open and needs Pete's design call: light-theme accent and yellow text (about 2.5-3.2:1) and red (about 4.5, borderline). Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1585 (revert the release commit).

## v3.10.1584 (2 Dec 2026)
Accessibility, part 1 (the "spoken labels" item): icon-only controls (✕ × + − ▲ ▼ 🔍 ← ↑ ⚙ ★ 👁 🚫 ? and the like, plus the Trends day arrows and the 1-5 symptom scores) now carry an accessible name, role="button" and keyboard focus, so TalkBack and keyboards can use them, and Enter/Space activates them. Names an element already had (aria-label, title) are never replaced; controls with words are untouched. A throttled scan (about 3 ms) labels new screens as they appear. 22 label words in all 8 languages. Test p614 walks Today, Shopping, Library, Settings and Trends (0 icon-only controls left unlabelled there), checks Enter and Spanish. Done earlier: pinch-zoom switch (1546) and in-app text size. Still open: contrast check in both themes and clipping at large text. Not checked: TalkBack on a real phone.
Rollback: branch backup/pre-v3.10.1584 (revert the release commit).

## v3.10.1583 (2 Dec 2026)
Change (Pete, 2 Dec: the pills were the wrong design; a food you can buy at both shops needs no switching, the only thing to catch is the same food wanted on two shops of the same outing): the shop pills and tag are gone from the list row. The "Where will you buy it?" question (Keep it at / Move it to / Open the ingredient) now fires only when the food's Sold at includes both shops AND both shops are active for this outing, meaning neither is hidden ("not this week"). A hidden shop is never asked about. Test p612 updated (no pills, hidden shop silent, Spanish question); p197, p289, p296, p299 and p586 pass. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1583 (revert the release commit).

## v3.10.1582 (2 Dec 2026)
Change (Pete, 2 Dec: "ingredients with shops as pills that you click to activate"): on the shopping list, an item marked Sold at two or more shops now shows one pill per shop under its name. The lit pill is the shop you are buying it at; tap another to buy it there instead (it moves to that shop's list, one entry, never a duplicate). Replaces the grey "also at Tesco" text from 1580; the "Where will you buy it?" question still appears if you add it to a second shop's list. Tip from Pete: take the store name off generic brands and keep it only for store-specific products; Sold at then covers the generic ones. Test p612 (pills, tap to move, Spanish); shopping tests and p586 pass; seen on screen in dark. Not checked: light theme render, a real phone.
Rollback: branch backup/pre-v3.10.1582 (revert the release commit).

## v3.10.1581 (2 Dec 2026)
Fix (Pete, 2 Dec, from a screenshot): Insights → Trends → "Meals: by calorie contribution" listed the same food once per time it was logged (Double Cream twice at 09:58 and 20:56). It is now one row per food per day, like a SELECT DISTINCT with a total: "Double Cream (Asda) ×2  09:58, 20:56  1402kcal (42%)". Foods eaten once look as before; the ranking uses the added-up calories. Test p613; p66 (wearable-only day) still passes. I scanned the demo's Trends, Statistics and Reports screens for other repeated rows and found none; real data may differ, so tell me if another list shows repeats. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1581 (revert the release commit).

## v3.10.1580 (2 Dec 2026)
New (Pete, 2 Dec): items sold in more than one shop [roadmap:multi-shop-items]. In the Library editor a food now has **Sold at** (tap the shops that sell it; only shown when you have two or more shops). The item is still one entry on your shopping list, never a duplicate, and its row says "also at Tesco". If you add it to a second shop's list while it is already on another, the app asks "Where will you buy it?": **Keep it at Asda**, **Move it to Tesco**, or **Open the ingredient** (opens it in the Library to change Sold at). No Sold at tag means exactly the old behaviour. All 8 languages. Test p612; neighbouring shopping, library and language tests pass; seen on screen (dark theme). Not yet: Sold at in backup/export checks beyond the library file, demo sample data, user guide screenshot, video. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1580 (revert the release commit).

## v3.10.1579 (2 Dec 2026)
The two count lines on the nutrient audit screen no longer use plural nouns, so they can be translated: "Library foods: 108 · Logged items: 0 · Planned items: 0. …" and "Logged items missing figures their library food now has: N · Days affected: N. …"; "Fill past days" too. All 8 languages; shown in English and Spanish on screen; p592-p595 and the language tests pass (p595's pinned wording updated). Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1579 (revert the release commit).

## v3.10.1578 (2 Dec 2026)
Translation sweep for the nutrient audit screen (Settings → Fill and check missing nutrient figures): the Fill the gaps automatically block, Past days, Left for you (fibre), Fill everything, the checkbox and the buttons are now in all 8 languages. Seen in German on screen. Still English: counts with plural wording ("N logged items on N days…"), which need a plural-aware key; and the long Settings help paragraphs (BACKLOG). Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1578 (revert the release commit).

## v3.10.1577 (2 Dec 2026)
New (Pete, 2 Dec, asking how to delete the Hidden suggestions completely): in Shopping → Quick list → Hidden suggestions, an entry whose food is no longer in your library (the leftover "pot", "boost", "baby" kind: nothing can suggest it again) now has a red **delete** beside **show again**; it removes the entry for good. A hidden food that is still in your library only offers "show again", because deleting it from that list would just bring it back as a suggestion. p208's eggs line now expects what you chose (a portion of an item counted in "each" is one each); the tile audit accepts the two deliberate pairs (Settings tile and card for the digest; workouts). Test p611 (delete shows only for leftovers, a library food is protected, still gone after a reload); seen on screen in the dark theme only. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1577 (revert the release commit).

## v3.10.1576 (2 Dec 2026)
Nightly fix: (1) the Meal plan card ended up with two elements called "mealplanDetail" and "mhPlanAuto" after it re-rendered, because the "?" text moved above the card body in v3.10.1571 was left behind when the card drew a fresh copy; the card-fold routine now keeps only the newest copy (tests p406, p407, p408). (2) Three code comments named the developer as bare "Pete"; they now say Pete Spence (test p64, comment text only).
Rollback: branch backup/pre-v3.10.1576 (revert the release commit).

## v3.10.1575 (1 Dec 2026)
Small: when a long walk, run or ride is rated "Hard" only because of its distance (a gentle pace, but over the long-distance mark), the line under Effort now says so: "Auto-calculated from pace & distance · a long distance counts as harder". Rating itself unchanged. All 8 languages; p610 checks it. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1575 (revert the release commit).

## v3.10.1574 (1 Dec 2026)
New: "Use the watch figures" on Today → Move → Exercise today [roadmap:one-exercise-timeline] (the small first step, Pete 1 Dec). When your watch, Health Connect or an imported file recorded a session of the same kind today (walking, running, cycling, swimming, rowing), the row shows "⌚ Your watch recorded 99 min, 5.78 mi (Zepp)" with a **Use the watch figures** link. Tapping it puts the watch minutes and distance in that row (several sessions are added together); **Use mine again** puts back what you typed. The row still counts once: nothing is added on top, and the calorie calculation is untouched. Nothing happens by itself, only today is offered, and the applied state clears at the next day. The note appears by itself when a session arrives, but never redraws while you are typing in a box. All 8 languages. Test p610 (16 checks incl. languages). Not done: past days, and the full single timeline (parked in BACKLOG). Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1574 (revert the release commit).

## v3.10.1573 (1 Dec 2026)
New: "This week at a glance" at the top of Insights → Trends [roadmap:simple-digest] (Pete, 1 Dec: a simple summary with a "See the details" link). It reads what Patterns already flags and adds only steps and sleep compared with the week before; every line links to the card it came from. Rule-based (no AI), uses your own logged days, and a day with no figure is never counted as zero (a comparison needs at least 3 real days in both weeks). It is a normal card: show/hide, reorder, Filter button, "?", a Settings switch (Settings → This week at a glance, kept in step with the card's own 👁), search entry, and a one-time note (the standard tip banner, inside the card). Opt-in "Summary lines" item in the carer/clinician share (off by default, off in every role preset, English sentences only, no food names) with a "This week in words" section on the carer page. All 8 languages; "Got it ✕" on tip banners is now translated everywhere. Tests: p608 (card, Settings switch, note, languages, search), p609 (share); p423 lists updated for the new share item. Checked on screen in light and dark and in Spanish. Not checked: a real phone.
Rollback: branch backup/pre-v3.10.1573 (revert the release commit).

## v3.10.1572 (1 Dec 2026)
Fix (Pete's screenshot, Workouts): a walk seen by two sources kept showing "Sources differ: distance, calories · tap to choose" after he had dealt with it. Cause: tapping the number you trust (the "tap to choose" route) saved the choice but the badge on the row still listed every field the sources disagreed on. The row now names only fields still undecided and the badge goes once each is chosen; the session sheet says "You have chosen the numbers below. Tap another to change your mind" and still lists both so a choice can be changed. A field you correct with "Correct this session" already cleared its own badge and still does. p550 gains two checks (badge gone after choosing; sheet wording and both numbers still listed); p551, p553, p558 pass. Not yet seen on Pete's phone; if his badge was on a session where the correction was saved but the numbers typed matched the originals, that route is unchanged and still shows the badge.
Rollback: branch backup/pre-v3.10.1572 (revert the release commit).

## v3.10.1571 (1 Dec 2026)
Fix (Pete: the Nutrients "?" on Today did nothing): the help text behind a Today card's "?" sat inside the part of the card that folds away, so on a folded card (shown as "show") the "?" opened something that was still hidden. It now sits just above the card's body, so the "?" works whether the card is folded or not, and tapping it leaves the fold as it was. Applies to every Today card with a "?" and a fold (Nutrients, Water, Fasting, Meal plan, Day mode, Ketosis or Carbs, Macros, Macro ratio, Goal check). New test p607 folds each card, taps "?", checks the text shows, the card stays folded and a second tap hides it (fails on v3.10.1570 for all eight cards it reaches); p601, p455, p570, p569, p63, p207 pass. Seen rendered (Nutrients, folded, with its help open) in one theme only; the other theme not looked at.
Rollback: branch backup/pre-v3.10.1571 (revert the release commit).

## v3.10.1570 (1 Dec 2026)
Fix (Pete: a FIT file would not import on his phone): FIT workout files are read by the fitdecode library, which was never installed on the phone, so the import said "I could not read a workout from that file" as if the file were bad. fitdecode 0.11.0 (MIT, pure Python) now ships inside the app (lib/py), so FIT import needs no pip install on any device; an installed copy still wins. TCX and GPX are unchanged. New test p606 builds a small FIT file and reads it with a Python that has no extra packages; p551 (file import) and p131 pass. Not yet seen on Pete's phone with his own file. [roadmap:r-workouts]
Rollback: tag pre-v3.10.1570 (revert the release commit).

## v3.10.1569 (1 Dec 2026)
Fix (Pete, 1 Dec: "If cooking for 4 and eating for 1, stock would be affected"): ticking a planned meal as eaten ignored its "Cooking for" number. Only your one plate came off stock, the "how many did you cook?" question never appeared, no leftovers were kept, and the N-portion reservation was simply dropped, so stock stayed too high. Now (1) a recipe planned for N people is cooked as a batch when you tick it (the same routine and swap question as "Cooked a batch"), your one serving is eaten from it and N-1 portions wait as leftovers; (2) a library meal or loose food planned for N takes N portions off stock while your own log stays one portion; deleting the entry gives it all back. (3) Separate bug found on the way: a planned library meal stored with only a portion (no amount) took nothing off stock at all ("could not read the amount"); logging now reads the portion when there is no amount, as the cupboard reservation already did. Planned for 1 person behaves as before. Guide updated (Plan my week, Cooking for). Tests: new p606 (verified to fail on v3.10.1568); p105, p173, p197, p209, p212, p214, p215, p216, p217, p22, p221, p228, p261, p262, p263, p265, p288, p300, p310, p311, p313, p321, p329, p332, p426, p534, p562, p565, p590, p591, p64 re-run and pass. Not run: the full sweep (nightly), p547 (long crawl), p586.
Rollback: branch backup/pre-v3.10.1569 (revert the release commit).

## v3.10.1568 (1 Dec 2026)
Nightly fix: one code comment (added in v3.10.1567) named the developer as bare "Pete"; it now says Pete Spence (test p64). No change to what the app does.
Rollback: branch backup/pre-v3.10.1568 (revert the release commit).

## v3.10.1567 (30 Nov 2026)
Fix (Pete's phone screenshot): Settings > About > Keep it running, with its "?" opened, squeezed the label to one letter per line beside the long "Battery, autostart, Health Connect" value. Cause: the v3.10.1565 rule that lets a label with opened help shrink gave it a zero width basis. Now such rows wrap, so the label takes the full width and the value drops to its own line. Tests: p546 checks the opened label stays readable (verified to fail on 1566); p586 gained a squeezed-text check and opens every "?" on Manage, Customise, Data, Today, Move, Reports and Log at 360 and 412 px (verified to fail on 1566, no other screen shows the problem).
Rollback: tag pre-v3.10.1567 (revert the release commit).

## v3.10.1566 (30 Nov 2026)
Nightly fix: two code comments named the developer as bare "Pete"; they now say Pete Spence (test p64). No change to what the app does. Tests only: p225, p248, p270, p379, p434, p448 now cope with My cupboards opening closed (v3.10.1559) and the removed "Check the cupboards" tile (v3.10.1554); p585/p586 read the repo's own maxhealth.html instead of a fixed old path.
Rollback: branch backup/pre-v3.10.1566 (revert the release commit).

## v3.10.1565 (30 Nov 2026)
Two clean-ups from the 30 Nov triage. (1) Confirm buttons now name what they do: a danger confirm whose question starts with Remove, Clear, Reset, Discard, Replace, Restore, Stop, Disconnect or Turn off gets that word on its button instead of always "Delete" (so "Remove this activity?" says **Remove**, "Clear today's food log?" says **Clear**); an explicit label still wins, and a plain delete still says Delete. The other dangerous-default confirms were checked and already carry matching labels. (2) Settings > Manage > About, "Keep it running": opening its "?" widened the row to about 3700px and the whole page scrolled sideways (a label that cannot shrink held the long help text). A Settings label that carries its own opened help now wraps; found by opening every help at 360 and 320 wide, and "Manage help open" is now a screen in the reachability sweep (p586). Test p605; p586 and p208 clean.

## v3.10.1564 (30 Nov 2026)
Choose your own meals in Plan my week (Pete, 28 Nov: "we should be able to choose our own planned meals as well as the suggestions"): [roadmap:week-choose-own] every slot, including ones that say "nothing fits", has **✎ My own** beside **Another idea**. It opens a search over every meal, recipe and food in your library that has calories, protein and carbs recorded (meals and recipes first), shows each one's figures, and puts your pick in that slot whether or not it fits the targets or cupboards (flagged "your choice"). Day totals follow, Another idea still works afterwards, and your pick is added to the plan with the rest. Switching a meal on or off for a day picks that day again, so own picks on that day are replaced. Test p604; p534, p562, p565, p575, p576, p590, p591, p586 clean.

## v3.10.1563 (30 Nov 2026)
Saved shopping lists can be previewed and edited (Pete, 28 Nov screenshot: "no preview or edit saved list facility"): [roadmap:saved-list-edit] each saved list has a 👁 that shows what is in it (items, how many, amounts) without bringing it in, and **✎ Edit items** opens an editor: − / + for how many, an amount box, ✕ to take an item out (with Undo), and a box to add an item (categorised like any list item, duplicates refused). Changes save as you go and the bottom button says Save; your live shopping list is not touched until you tap Use. Test p603; p205, p260, p321, p499, p586 clean.

## v3.10.1562 (30 Nov 2026)
Reports > Fasting & when you eat: everything can be moved and hidden (Pete, 28 Nov screenshots: the speculative advice should be together, above the timing suggestions, all three parts moveable, and the block had no move/hide/reorder): [roadmap:wheneat-parts] the **Fasting** and **When you eat** reports each have ▲ ▼ 👁, and inside When you eat the three parts, the meal timing data, the **speculative AI advice** (Timing advice: who should advise, Timing advice for me, Write it for my coach) and the sourced **timing suggestions**, each have their own ▲ ▼ 👁. Default order puts the speculative advice together above the timing suggestions. A hidden part leaves a "Hidden:" chip to bring it back; order and hidden state are remembered and survive a re-render. Tests p602; p383, p384, p392, p461, p466, p527, p586 clean.

## v3.10.1561 (30 Nov 2026)
Nutrients card on Today (Pete, 30 Nov: fibre "should be with nutritional information... Today main macro block, part 2... similar to the 4 main ones, in its own card with all the usual controls"): [roadmap:nutrients-card] the Fibre card is now one **Nutrients** card with nine tiles in the same style as Calories, Protein, Carbs and Fat: fibre, saturated fat, sugars, salt, iron, potassium, magnesium, vitamin D and omega-3. Each tile adds up only the foods that carry the figure, so a dash means none recorded (never zero); guides are UK reference intakes for your age and sex (iron and magnesium ask for sex/age instead of guessing; salt is a ceiling; saturated fat, sugars and omega-3 show no invented guide). Same show/hide, reorder, fold and "?" as before (the explanation and the missing-figures check are behind the ?); the fibre tile keeps its history link and plan overlay. Test p601; p196, p199, p36, p203, p198, p189, p586 clean.

## v3.10.1560 (30 Nov 2026)
Meal type on the Needs a category screen (Pete, 30 Nov, White sourdough loaf: "if breakfast is a second assignable tag for incoming ingredients, we need it on that screen... the controller for both should be the same"): the screen now has the same **Meal type** row (Breakfast / Light lunch / Main meal / Either) as the library edit form and the recipe form, built by the same `mhRoleChips` control and saved to the same `role` field that Plan my week reads. Save & Next stores it with the categories, Either clears it, and a food that already has a tag shows it selected. Test p600; p594 and p586 clean.

## v3.10.1559 (30 Nov 2026)
My cupboards now opens closed and has one **Close all** button (Pete, 30 Nov: "Default as closed when visiting the page. Only needs to be open for checking"): the Stock card header has a **▸ Close all** button that shuts every aisle, Use soon and Filtered at once, and every fresh visit to Shopping (arriving from another main tab, or tapping the Shopping pill from another pill) starts with all of them closed. Opening some by hand and re-drawing, or jumping into Shopping from inside the app while already there, keeps them as you left them (4 Nov rule). Test p599; neighbours p214/p237/p251/p276/p290/p293/p312/p445/p256/p586/p594 clean.

## v3.10.1558 (30 Nov 2026)
Choose a PDF as well as a photo (Pete, 30 Nov: "images, not just photos... another feather in our cap"): [roadmap:pdf-as-photo] in the Log bar, the Choose button and the Choose 2nd image button now also take a PDF (a nutrition sheet, a label, a recipe page). Its pages are drawn on the phone with the PDF.js already bundled and go through the same route as photos: the first page is the photo, the next two are the extra photos (never more than 3 in all, and only as many as are still free). A PDF with more pages says "Used the first 3 pages of N"; a PDF that will not open says so and queues nothing. Order and receipt PDFs still go through Shopping > Import. The camera button stays images only. Test p598.

## v3.10.1557 (30 Nov 2026)
Fix (Pete, 30 Nov: "when you try to add a second photo it automatically opened the camera"): in the Log chat the add-another-photo button only ever opened the camera, although its hint said the image button adds one too. It is now two buttons, **Take 2nd photo** and **Choose 2nd image**, so the pack and the label can come from existing images (screenshots, saved photos) as well as the camera. Up to three, as before. Test p597.

## v3.10.1556 (30 Nov 2026)
Fix (Pete, screenshot 30 Nov, Dijon mustard): the "can't physically fit" warning when saving a food (1) said "Save anyway?" but its button said **Delete**; the buttons now read **Save anyway** and **Go back and check**, and (2) read "1 tablespoon (15g)" as 1 g, so 3 g of macros looked impossible. Only a portion that is really a weight now counts (15g, 30g, a bare number, a weight in brackets, or per 100g); "1 slice" or "1 bowl" is unknown and raises no warning. Real impossibilities still warn. Test p596.

## v3.10.1555 (30 Nov 2026)
Fill everything (Pete, 28 Nov: "we can't plan nutrients if there's nothing stored against them until chosen... planned weeks would still need the details"): [roadmap:fill-consolidation] The nutrient audit screen gains a **Fill everything** card at the top. One button catches up the whole library first (every food that can be looked up or ruled, not only the ones you pick), then your logged days, then your planned meals, because the last two copy from the library. Planned meals keep their own copy of each figure like a logged meal does, so they are now caught up the same way: blanks only, scaled by quantity, only when the calories, protein and carbs agree, never kcal, protein, carbs or fat. One Undo puts back the library, logged days and planned meals together. The existing Fill ticked foods and Fill past days buttons stay. Test p595.

## v3.10.1554 (28 Nov 2026)
Cupboards stop nagging (Pete, 28 Nov: "would this mean we're introducing the same issue with having to go through everything?" No): [roadmap:fill-consolidation] The standing "Check the cupboards (n need details)" tile is removed from My cupboards, and the "Needs details (n)" chip in Add foods only shows while that filter is in use (for example right after you add foods and type their amounts). A food you have not counted is simply not counted: nothing is asked of you, no first pass, nothing lost. Counts still arrive when you import a receipt or finish a shop, or when you set one yourself. Low-stock alerts need a count, as before. Tests p445 and p256 now assert the tile and the card text are gone; p214, p237, p251, p276, p290, p293, p312 unchanged and passing.
Rollback: branch backup/pre-v3.10.1554 (revert the release commit).

## v3.10.1553 (28 Nov 2026)
One automatic fill for categories, fibre and cupboard details, plus a past-days catch-up (Pete, 28 Nov: "fill gaps is supposed to do away with fibre... categories should fill automatically... check the cupboards would be redundant?"): [roadmap:fill-consolidation] (1) The fill that already completes missing figures now also sets each food's category when it has none: its own name first (as before), then the matched database product's category tags (breads, meats, dairies and so on, mapped to your categories), then a clear calorie profile (mostly fat, mostly protein). It is marked "🔍 verify: category set from ..." on the Library card with Looks right and Undo, and never replaces a category you set. (2) Meat, fish, dairy, fat and herbs and spices are recorded as carrying no fibre worth tracking by rule, in the same run and with the same verify and Undo; the manual "Mark these as no fibre" button is gone. (3) The Nutrient audit's long fibre list is now "Left for you": only foods the fill could not settle (no match, no weighable portion, database out of reach). (4) Library > Auto-Categorize fills categories itself and only queues the foods it cannot place; its toast has Undo. (5) New "Past days" card in the Nutrient audit: logged items (history and today) whose name is a library food and whose own calories, protein and carbs agree with that food at the same quantity get any BLANK figure filled from the food scaled by that quantity. A figure already there is never changed, entry and day fibre totals follow, the count is shown first, and one Undo puts everything back. (6) Cupboards, first part: an item counted in g or ml takes its serving size from the library portion (same unit only), and "when to reorder" is optional, so Check the cupboards / Needs details shrinks to what you alone know (how much you have). Still to come, needs Pete's decision: replacing that last list with a question asked only when the food is first used. Not changed: logging, backup format (new flags travel with the library and stock), the share. Tests: p594 new; p592, p593, p196, p203 and the cupboard tests (p214, p237, p251, p256, p276, p278, p290, p293, p312, p445), p499 and the reachability sweep run alongside.
Rollback: branch backup/pre-v3.10.1553 (revert the release commit).

## v3.10.1552 (28 Nov 2026)
Fill missing figures automatically, stage 2 (Pete, 28 Nov): [roadmap:auto-fill-figures] The same routine now runs by itself where figures go missing: (1) when you log a food, its missing figures are looked up in the background; (2) when you finish a shop, the foods you bought; (3) when a product is kept from a barcode or search; (4) after importing a library file or restoring a backup, a toast offers "Fill them" for the whole library (nothing happens until you tap). Runs a few at a time, only on foods with a weighable portion, never in the demo or offline; a food with no agreeing product is marked tried and not asked again for 30 days. Every fill is marked verify with Undo (toast and Library card). One switch in the Nutrient audit screen turns the automatic part off; the audit's button is now "Fill and check missing nutrient figures in my library" and the setting is findable by search (fill, missing, iron, auto-fill). Test p593; p592, p210, p244, p249, p179, p226 re-run. Not yet: the video, and removing the old audit wording from older clips/docs.
Rollback: branch backup/pre-v3.10.1552 (revert the release commit).

## v3.10.1551 (28 Nov 2026)
Fill missing figures automatically (Pete, 28 Nov), stage 1: [roadmap:auto-fill-figures] (1) One shared routine looks each food up in Open Food Facts and fills only MISSING figures (fibre, saturated fat, sugars, salt, iron, potassium, magnesium, vitamin D, omega-3), scaled to the saved portion. It needs a weighable portion (g or ml) and only accepts a product whose own calories, protein, carbs and fat agree with yours, so no picking among candidates; no agreeing product or no portion means the food is left for you. Existing figures are never overwritten. (2) Every fill is marked verify (recipe-style badge on the Library card with Looks right / Undo; the toast has Undo for a whole batch). (3) The Nutrient audit screen gains "Fill the gaps automatically" with select all / none; the manual boxes remain for anything unmatched. (4) Figures stay on the ingredient itself (plus an autoFill note of source and verify state), so backup, export and import carry them. Test p592; p586 sweep gains the audit screen and ignores closed details. Not yet: shelving, logging and import hooks, and the video (next).
Rollback: branch backup/pre-v3.10.1551 (revert the release commit).

## v3.10.1550 (28 Nov 2026)
Plan my week, revised after Pete's note (28 Nov): [roadmap:week-plan-flex] (1) Only dinners never repeat in a week; breakfast and lunch may repeat (their variety nudge is lighter: 0.08 per use against 0.35 for dinner). Another idea avoids a dinner that is already elsewhere in the week and only repeats when nothing else fits. (2) Shares of the day are now breakfast 30%, lunch 25% (lighter), dinner 45%, snack 10% when added. (3) Meal type gains Light lunch (Breakfast / Light lunch / Main meal / Either): Light lunch meals stay at lunch, Main meals fit lunch or dinner, Breakfast stays at breakfast. (4) Loose foods tagged Light lunch (sandwich, wrap, soup, yoghurt, milkshake, a snack...) are built into 2-5 food lunch combinations exactly like breakfasts (stored portions only). (5) The helper is now "Breakfast & lunch foods": breakfast words first, then lunch words, grouped under two headings, one tap to tag, Undo. (6) New "Cooking for" (1 to 10 people, default 1, shown when cupboards are in use): the cupboards must cover everyone, planned meals remember `people` and reserve that many portions (mhPlanReserved), and your own kcal/protein/carbs stay one portion. Shopping-list lines carry no quantities, so only the stock check and reservation scale. Tests: p590 (rules, chips, helper, lunch), new p591_week_people.py, p562/p534/p565/p586 re-run. Guide updated. Rollback: `git push -f origin backup/pre-v3.10.1550:main` (with Pete's OK) or revert the commit.

## v3.10.1549 (28 Nov 2026)
Plan my week (Pete, 28 Nov): [roadmap:week-plan-flex] (1) No meal is served twice in a week while another one fits: the picker skips anything already used, "Another idea" first looks for a meal that is nowhere else that week and only repeats when nothing else fits (a forced repeat in the build says so). (2) Meals each day: chips under the heading set your usual meals (Breakfast, Lunch, Dinner, optional Snack, remembered in mh_week_opts.periods); chips under each day switch a meal off or add the snack for that day only, and that day is picked again with the shares of the meals left scaled to the whole day (at least one meal stays on; "Day before/after" swaps take the chips with them). (3) Breakfast foods: new one-off helper (button in the preview) that ticks obvious breakfast foods in your library (broad word list for loose foods, breakfast-style names only for saved meals and recipes), lets you untick, tags them Breakfast in one go and offers Undo. Loose foods tagged Breakfast are combined into breakfasts of 2-5 foods at their saved portions (never guessed), at most one base, one fruit and a few proteins and extras per stack, no two stacks sharing more than two foods, within the breakfast share and under the carb ceiling. The Meal type control now appears on single-food edit forms too. Tests: new p590_week_flex.py; p562 expects "almost every" Another idea button (a six-meal library cannot give every slot a spare); p586 now opens Plan my week and Breakfast foods. Guide updated. Rollback: revert this commit or `git push -f origin backup/pre-v3.10.1549:main` (with Pete's OK).

## v3.10.1548 (28 Nov 2026)
Settings: collapsed cards with long bare titles (Formulas & Technical Reference, Tableware & Portion Sizes, Premium) are one list line again on a narrow phone. The wrap precaution in v3.10.1530 set an inline wrap on every title row, which beat the collapsed-row rule and put the controls on a second line (72 px rows); the collapsed rule now wins. Five code comments that named the developer as bare 'Pete' now say Pete Spence (p64). Found by the nightly sweep (p73, p64); tools/split_premium.py also gets a PRIVATE rule for VIDEO_QUEUE.md (p131). Re-run: p73, p64, p131, p569, p119, p586.

## v3.10.1547 (27 Nov 2026)
Workouts: the watch decides when a workout started and ended, and no two sessions may overlap (Pete, 27 Nov). A typed session merged with a device one now takes the device's start, end and duration (the one with a track, then heart rate), and the row says "Start and end from <device>". Saving a typed or edited session that overlaps another by more than a minute is blocked with the reason and, when there is room, a one-tap "Use HH:MM-HH:MM" fix; back-to-back is fine. A device upload that arrives later and overlaps a typed entry flags both rows ("Overlaps your ..."). Older overlapping entries are flagged, not changed. Server: exercise_sessions.py. Tests: p589 (new), p553 updated; p550-p559, p561, p586 pass. Not done: translations of the new warning text (built from times, so exact-string packs don't fit); not seen on a real phone.

## v3.10.1546 (27 Nov 2026)
Settings > Advanced: new "Allow pinch zoom" switch (Pete, 27 Nov), first item in the Advanced group. On by default, so nothing changes for anyone. Off holds the page at normal size (the viewport element is replaced, as the zoom chip's Fit does, because Android Chrome ignores an edited one) and hides the "Zoomed in" chip, which would have nothing to offer. A "?" explains it, it survives reload, Settings search finds "Pinch zoom", and Screen check now has a line "Pinch zoom allowed / switched off in Settings, Advanced". Five new strings in all eight languages (tools/lang_add_pinch.py). New test p588; p569, p586, p587 pass. Pete confirmed on his phone that pinch zoom and the zoom chip work (27 Nov). The switch itself not yet seen on a phone.

## v3.10.1545 (27 Nov 2026)
Settings: Screen check moved from About into the Diagnostics group under "Advanced — Troubleshooting Tools", under the App Health Check (Pete, 27 Nov: "it's a diagnostic tool, so should be with the rest"). Same button, same result text. Because that group is shut by default, running it now opens the group and card for the moment so the result is on screen, without changing the saved open/shut state; the Settings search entry for Screen check now opens the Advanced group too (any search hit inside it needed that). New test p587; p569, p582 and neighbours pass. Not yet seen rendered on a phone.

## v3.10.1544 (27 Nov 2026)
Calories (and every metric drill) and Compare: the bottom was cut off in a browser tab with the address bar showing (Steve, 27 Nov). The scroll box was sized 100vh, which is taller than the visible area there; it now fits its full-screen overlay (height:100%). Same class of fix everywhere else: every bottom sheet and popup that was capped with a plain vh now also has a dvh cap (42 places) so it cannot run off the bottom. New test p585 (scroll box fits the overlay, last card scrolls into view at a short phone height, no vh without dvh); p107, p387, p440, p535, p578, p581 pass. Not seen in a real address-bar browser tab, only checked by layout.

## v3.10.1543 (27 Nov 2026)
Settings, Data: two tiles by job (Pete, 27 Nov). "Move files out" holds Share with another phone and the "Choose what to send, or save as files" fold; "Bring files in" holds Open a file to preview, a new "Scan its codes" and (when send-by-code is on) "Receive by code", so a receiving phone never has to open anything called Export. Each tile collapses on its own and keeps its state across redraws and reloads; both are in the Settings search. Enter amount sheet: the buttons now say what they do ("Save to library" / "Log"), a line explains Log adds it to today and Save keeps it for next time without logging, and after Save the button reads "Saved to library" with "Not logged yet: tap Log to add it to today, or Back to leave it" (Log stays on screen; reopening resets). All new text in the eight languages (tools/lang_add_in_out.py). Tests p583 (sheet) and p584 (tiles) new; p399 label updated; p409, p338, p339, p341, p342, p345, p412, p415, p418, p118, p59, p75, p76, p447, p581 pass. Rendered check dark and light for the tiles, dark for the sheet; real phone not yet seen.

## v3.10.1542 (27 Nov 2026)
Settings, Data: the export tick list, Select all / Unselect all, Save to Downloads, Send to another app and More options now sit in a collapsed "Choose what to send, or save as files" fold inside the Phone to phone card, as they used to (Pete, 27 Nov). Import no longer points at "the Export list": it says "Can bring in: files MaxedHealth saved, from your Downloads folder", with a "?" naming the file names to expect and the Restore from backup route. The fold keeps its open/shut state when the Data tab redraws. Share with another phone still reads the ticks. Eight-language strings (tools/lang_add_data_fold.py). p409 rewritten for the new design, p412 reads hidden text; p118, p339, p341, p345, p415, p418, p518, p59, p75, p76 pass. Checked on a dark-theme render (closed and open); light theme and a real phone not yet seen.

## v3.10.1541 (27 Nov 2026)
Numbers drawn in the heavy Syne display face (the 1 looks half missing, the g loses its tail) switch to the clear body face on every screen, including help panels and collapsed sections and values added by future screens (Pete's brother, 27 Nov: still seeing it in other places). Throttled, leaf elements of digits plus units only; words and headings keep Syne. Test p582 walks every main screen of a demo persona (fails on v3.10.1540); Screen check gains two lines: Fonts (are Syne, DM Sans and Space Mono really loaded on this phone) and Numbers still in the heavy font (count and examples), so it can be checked on a real phone with the real fonts. p579, p569, p571, p574 pass.

## v3.10.1540 (27 Nov 2026)
Enter amount sheet (after a barcode, search or photo result): the Back / Save / Log buttons were pushed below the visible area with no way to scroll to them (Pete, 27 Nov, with the long sweetener warning showing). The sheet now scrolls and the buttons are pinned to its bottom. The same root fault is fixed for every pop-up that uses the general modal style, which had no height limit and could not scroll. Audited the other bottom sheets: no others lack scrolling. Test p581 (buttons on screen at 360x560 and 390x700; fails on old code); p578, p347, p348 and p513 still pass.

## v3.10.1539 (27 Nov 2026)
Phone to phone: a "?" beside the send-by-code note now explains the feature in plain words (Pete, 27 Nov: the app did not explain what makes it worth Premium): works over the internet between any phone or PC, locked on the phone with a key made from the second half of the code that is never sent, held 10 minutes and collected once, anyone can receive free, preview and undo, and the locked file for no-internet. Translated into all eight languages (tools/lang_add_code_help.py). The Premium register-interest page wording for this feature is rewritten the same way (premium-site/index.html: Pete to upload to GoDaddy). Test p580; p508, p509, p510, p511, p513 and p338 still pass.

## v3.10.1538 (27 Nov 2026)
(1) The "Zoomed in. Tap to fit the screen" chip now works on Android Chrome (Pete, 27 Nov: it did nothing on his phone). Changing the viewport attribute in place is ignored there, so it now swaps in a fresh viewport tag pinned at scale 1, holds it 0.7 s, restores the zoomable one, and toasts "Still zoomed? Pinch two fingers together, or double-tap a blank spot" if it is still zoomed. Not confirmable in the test browser (no pinch), so Pete to confirm on the phone. (2) The same clear-digit fix as the four Today cards for the fibre and water amounts and every other big number: targets, weight, Insights metric values, drill-down stats and wellness numbers (heavy Syne face replaced by bold DM Sans, normal spacing, tabular digits). p579 extended; p574 timing updated.

## v3.10.1537 (27 Nov 2026)
Today: the four big figures (calories, protein, carbs, fat) are easier to read (Pete's brother, 27 Nov: the 1 looks half missing and the g looks cut off). They were set in the heavy Syne display face with tight letter spacing and a line height of 1 inside a clipping box; they now use the clear DM Sans face, bold, with normal spacing, tabular digits and room for the g's tail. Test p579 checks the font, clipping and line height at 320, 360 and 412 px with real logged values; it fails on the old code. Pinch zoom confirmed working on his phone.

## v3.10.1536 (27 Nov 2026)
Recipe builder: the name field gets its own full-width row with a RECIPE NAME label, and Servings moves to a small row under it (Pete, 27 Nov: cannot name a new recipe, so cannot save). The name previously shared a row with Servings and could be squeezed on a phone. Not reproduced in the test browser, so this is a precaution; p578 now also checks the name field is wide and takes real typing.

## v3.10.1535 (27 Nov 2026)
Recipe builder: Cancel and Save Recipe are pinned to the bottom of the sheet (Pete, 27 Nov: "no way to save a new recipe"). The long sheet put Save below the visible area on phones where the browser bar covers the bottom; the sheet height now uses the visible height too. Test p578 checks Save is on screen without scrolling and that saving works; it fails on the old code.

## v3.10.1534 (27 Nov 2026)
Library section headers wrap on narrow screens (Pete, 27 Nov: "+ New Recipe" button not inline, running off the right edge). The Recipes, A-Z, Library Tools and Ingredients header rows now wrap, with the position badge, arrows, eye and button kept together and right-aligned. Test p577 checks 320, 360 and 390 px widths; it fails on the old code.

## v3.10.1533 (27 Nov 2026)
Plan my week knows breakfasts and your regulars [roadmap:week-plan-habits] (Pete, 27 Nov: peculiar breakfasts, and a week should include things from the top 20 he eats). (1) New Meal type control (Breakfast / Main meal / Either) on the library meal form and the recipe form; a Breakfast food only goes in the 08:30 slot and a Main meal only in lunch or dinner. With no tag, a meal you log at least 3 times, 70% or more of them in one part of the day, is treated that way from your own history (last 120 days); anything else stays free for any slot, nothing is guessed. (2) Your regulars (top 20 foods and meals by days logged, and recipes made largely of them) get a lean in, shown as "a regular of yours". (3) A slot is penalised for taking far more than its share of the day's fat. Also in v3.10.1532: a day is never planned past about its calorie target. The Plan my week "?" explains all of it; chips use the same copy-btn look as the Cupboards / Shopping list options. Translated in the eight languages (tools/lang_add_meal_type.py; the short "why" notes under each pick are not translated, as before). Test p576; neighbours p575, p534, p562, p565, p566, p11, p22 pass. Not covered: the CSV copies of the library and recipes do not carry the meal type, and the protein and fat balance over a whole week (only per slot) is not yet shown.

## v3.10.1532 (27 Nov 2026)
Plan my week: a day is never planned past about its calorie target (5% allowance), in the first build and when you step through "Another idea". Before, each meal was chosen only for being near its share of the day and the running total was never checked, so a 1840 kcal pick made a 4146 kcal day against 3400 (Pete's preview, 27 Nov). A slot with nothing that fits now says so, as it already did for carbs. Meal types (a breakfast-sized dish at breakfast) are still not known to the planner; it matches calories only. Test p575 (fails on the old code, passes now); p534, p562, p565, p566 pass.

## v3.10.1531 (27 Nov 2026)
A small "Zoomed in. Tap to fit the screen" chip appears when the page is pinch-zoomed in (Pete's own Screen check showed Zoom 1.44 and his brother's screenshot is the app at about 1.3x, so every screen looked cut off on the right while the page itself fitted). Tap fits it (the viewport is capped for a third of a second, then restored so pinch-zoom still works); the ✕ hides it for the session. Screen check now says when it was run zoomed in. Translated in the eight languages. Test p574. Not yet seen on a real phone: whether the reset trick works in Edge/Chrome on his device.

## v3.10.1530 (27 Nov 2026)
Settings: the title rows that get the ▲ ▼ 👁 controls (Premium, and any other long one) may now wrap onto a second line on a narrow phone instead of running past the edge and being clipped. Prompted by Pete's Screen check on v3.10.1529 ("span#set-premium-icon right 441, cut off", 411 px window); I could not reproduce it in the test browser even with a larger title font, so this is a precaution and still unconfirmed on his phone. Neighbours p569, p119 pass.

## v3.10.1529 (27 Nov 2026)
Settings > About > Screen check now also visits every sub-screen (Today > Move, Log > History, Insights > Trends and so on, 13 screens in all), lists any that are wider than the window by name, says how many it looked at, and puts you back where you were. Before it only measured the first screen of each of the four main tabs (brother's phone, v3.10.1528: all four fit at 411 px, so the cut-off must be on a sub-screen). Test p569 extended.

## v3.10.1528 (27 Nov 2026)
Fix: saving History > Edit day totals no longer doubles the exercise tag or leaves a stale steps tag. The rebuild of the day's note tags only recognised "86min Walking", not the "Exercise: 86min Walking" form the Today screen writes, so each save added a second copy (Pete, 27 Nov: "86min Walking" twice on a walk he entered once). It also left "11k steps" in the header after the steps were changed; the steps tag is now rebuilt from the saved figure. Test p573 extended; p163, p425, p51 pass.

## v3.10.1527 (27 Nov 2026)
Fix: a steps figure (or weight) typed in History > Edit day totals is now kept when the device data is imported again. Before, the combined.csv re-import ("last import wins", run on every app open) put the device's number straight back, so 11k could not become 13,103. Typed values are flagged on the day (steps_typed / weight_typed); clearing the field lets the device figure back in. The form now says so. Test p573 (fails on the old code, passes now); neighbours p83, p06, p04 pass.

## v3.10.1526 (27 Nov 2026)
History > Go to date calendar: days with a workout (same merged list as Move > Workouts, hidden sessions left out) get a small pink dot, with a Workout entry in the legend; the day still opens as before (jump to it if logged, missed-day flow if not) [roadmap:calendar-workouts]. Workout translated in the eight languages (tools/lang_add_cal_workout.py). Test p572; seen in one rendered screenshot (dark theme) only.

## v3.10.1525 (26 Nov 2026)
Insights > Trends: new Weekly workouts card [roadmap:trend-workouts]. Minutes of workouts in each Monday-to-Sunday week across the Trends window, with sessions a week, average minutes and best week, from the same merged list as Move > Workouts (hidden sessions left out). Same card controls as its neighbours (▲ ▼ 👁, chart-style toggle, "?"), in the Heart & sleep filter, searchable in the site search, slotted after Distance in a saved card order, hidden when there are no sessions or in the Today view. Texts translated in the eight languages (tools/lang_add_trend_workouts.py). Test p571. Checked in a rendered screenshot (the app's dark theme); light theme and a real phone not yet seen.

## v3.10.1524 (26 Nov 2026)
Today: the Symptoms ("How are you today?") and Treatment sessions cards get the standard "?" beside the title with a short explanation under it (opens and closes, stays where you leave it, does not fold the card); the Guided start tile tour picks them up; texts translated in all eight languages. Screen check no longer lists sideways-scrolling chip strips that sit inside the window. Weather is not changed (it needs a live forecast to draw). Tests p570, p569 and neighbours.

## v3.10.1523 (26 Nov 2026)
Today: Weight, Day mode, Ketosis / Carbs, Calories & macros and Goal check now have a proper title row with the standard "?" beside the name (same as Water) and a short explanation under it; the Guided start tile tour picks them up. Controls (up, down, show/hide, hide) sit on the same row as the Water tile. Settings > About: new SCREEN CHECK button for "part of my screen is cut off": it measures every main screen and lists anything wider than the window (sideways-scrolling strips are ignored). Help texts and the new labels translated into all eight languages; screen-check output stays English. Test p569.

## v3.10.1522 (26 Nov 2026)
Today: Water and Macro ratio get the standard "?" beside the card name (same as Fibre and Meal plan) with a short explanation under the card; the Guided start tile tour picks them up, so Today now offers five tiles [roadmap:guided-start]. Texts translated in the eight languages (tools/lang_add_today_help.py). Checked with p567, p568 and the Water tests p489, p548, p549. Still without a "?": Weight, Day mode, Ketosis/Carbs, Calories & macros, Goal check (no title row), and the dynamic Symptoms, Treatment and Weather cards (BACKLOG).

## v3.10.1521 (26 Nov 2026)
Guided start signposts the tile tour [roadmap:guided-start]. "Tiles on this screen →" is now a proper button (same style as Next and Back) instead of a small link; the Today hint says the small ? on a tile explains it and points to the button; the Settings hint says the guide can be replayed, tiles included. The two changed hint texts are translated in the eight languages (tools/lang_add_guided_signpost.py). Tests p567, p568.

## v3.10.1520 (26 Nov 2026)
Guided start tile tour also reads the card "?" buttons (the second kind used on Today and My cupboards), so Today now offers Meal plan, Fibre and Fasting; tiles are named from their card title and run-together sentences get their spacing back [roadmap:guided-start]. Test p568. Still without a "?": Weight, Day mode, Ketosis/Carbs, Calories & macros, Macro ratio, Goal check, Water, Symptoms, Treatment, Weather (BACKLOG).

## v3.10.1519 (26 Nov 2026)
Guided start now explains the tiles on each screen [roadmap:guided-start]. On any path hint, "Tiles on this screen →" walks the tiles one by one, using each tile's own "?" text as the explanation (so every tile with a "?" is covered, and new ones join automatically). Collapsed tiles are skipped, nothing is opened or closed, Back / Next step through, and "Back to the guide" returns to the path. Screens with no "?" tiles show no link. Four new strings in the eight languages (tools/lang_add_guided_tiles.py). Test p568.

## v3.10.1518 (26 Nov 2026)
Guided start [roadmap:guided-start]. A fixed path of 8 hints (Today, Log, Library, History, Shopping, Move, Insights, Settings), each a small bubble with an arrow at the real tab, one at a time. Next and Back, or just tap the highlighted tab. The ✕ hides a hint until the app is next opened; Turn guide off (on the hint) stops it; Settings > Guided start has the on/off switch, a Replay button and a "?" (and is in the Settings search, show/hide and reorder lists). Shown once to everyone, including existing users, on their next open; resumes where it left off after a reload. Never in demo mode or under automated testing unless forced (mh_guide_force). All text in the eight languages (tools/lang_add_guided_start.py). Test p567.

## v3.10.1517 (26 Nov 2026)
Languages: the remaining Workouts words are translated in all eight languages: the undo toasts (choice put back, hidden sessions restored, hidden again, import taken back), the average heart rate and effort field labels, the two saved-prompt titles, the Workouts line in the share list, "Hide from Move", and the Move tab itself (which was still English everywhere). Machine-assisted wording like the other packs. Pack: tools/lang_add_workouts_words.py.

## v3.10.1516 (26 Nov 2026)
Plan my week now uses up your stock as it builds the week [roadmap:week-plan-sources]. Every food a day takes is deducted from what is left, so two omelettes in the cupboard means at most two omelettes in the week, and a meal that no longer fits is skipped or swapped. Planned weeks you have already added keep reserving stock as before (from yesterday on). A serving of a food counted in 'each' under its own name counts as one each, in both the builder and the reservation; nothing else is guessed. Test p565 extended.

## v3.10.1515 (26 Nov 2026)
Plan my week: choose what it can use [roadmap:week-plan-sources]. Three chips above the preview: **📦 Cupboards only**, **📦 + 🛒 Shopping list** (adds foods already on your shopping list, library foods only; those meals are kept to day 4 onwards and marked "🛒 buy ..."), and **↔ Swap when out** (a food that has run out is swapped for a like-for-like library food at the same amount, shown on the meal; meat counts as one role, so beef can stand in for chicken; macro and carb checks still apply). The swapped food is what is added to your plan. A planned week remembers the targets it was built for: if your calorie, protein or carb targets change, the Meal plan card offers **↺ Re-fit the days ahead**, which scales weighed foods by the same proportion (never more than 25%, units stay whole), shows every old and new amount, changes nothing until you accept, never touches past days, and has Undo. Options are remembered. Hidden without cupboards. 8 labels translated in 8 languages. Tests p565, p566 (new), p534, p562, p216, p217, p261, p160.

## v3.10.1514 (26 Nov 2026)
Log chat: after the first photo, an "➕ Add 2nd photo (pack + label)" button appears under it (gone at 3 photos), so people can see that a new food can be read from two photos. Both the 📷 and 🖼 buttons already added more photos; now it is visible. Tests p564 (new), p538, p354, p537.

## v3.10.1513 (26 Nov 2026)
Compare Metrics on a phone: the header (title and the five range buttons) wrapped over four rows and took half the screen, leaving a small window to scroll in. It is now two short rows (back and title, then the range buttons in one line). The ↑ / ↓ scroll arrows were hidden behind this full-screen page; they now show on top. Tests p563 (new), p327, p439, p107.

## v3.10.1512 (26 Nov 2026)
Food search sheet: the search line and the "📷 Two photos" button now always sit at the top. The Recently used list (which could be long and pushed the search line off the bottom of the screen) now comes underneath and scrolls inside its own area. Tests p537, p79.

## v3.10.1511 (26 Nov 2026)
Plan my week: swap and change suggestions before you add the week [roadmap:weekly-meal-plan]. Each suggested meal has **🔄 Another idea** (cycles to the next best fit, skips meals already in that day and any that would break your carb ceiling, totals update), and each day has **↑ Day before / ↓ Day after** to swap whole days. Preview still changes nothing until you tap Add. Two photos for a new food: the entry in the food search is now a proper "📷 Two photos (pack + label)" button instead of a tiny underlined link next to Try AI (it was easy to miss). 3 new labels translated in 8 languages. Tests p562 (new), p537, p525, p558, p79.

## v3.10.1510 (26 Nov 2026)
Workouts analysis view [roadmap:r-workouts]. A session imported from a file that has a recorded track now shows a **larger route coloured by your heart rate** (green low, red high, with the range written under it) and a **per-kilometre breakdown**: pace for each km as a bar (longer = faster) and the average heart rate for it, with a short last row for the part-kilometre. Worked out only from the file's own GPS points and clock time, and it says so: the distance can differ a little from the watch's figure, and time includes pauses. Files with a route but no track keep the small map and show no splits; a file with no heart rate gives no colour and no bpm (nothing is invented). The parsers (TCX, FIT, GPX) now keep time, heart rate and distance along the route (`track`), and the track travels with its route when sessions are merged. Workouts imported before this need re-importing from the original file to get the analysis. Two example Saved Prompts ("How hard were my workouts?", "Workouts and my food") are added once to new and existing lists (ordinary prompts, editable and deletable; a deleted one stays deleted). Demo personas carry one session with a track. 3 new strings in 8 languages. Tests: p560, p561 and new parser/merge unit checks.

## v3.10.1509 (26 Nov 2026)
Nightly-sweep fixes. Workouts pop-ups: Close and Cancel now use the one grey pop-up button style like every other pop-up (they had their own inline look). Query Builder: the link back to Statistics is visible again (it was lost when the explainer text moved behind the "?" in v3.10.1507; the "?" text still mentions it). Tests: p325 (Move card order now includes Workouts), p526 (ignores items already shipped), p131 (tools/split_premium.py now classes exercise_sessions.py as Premium, with server.py, which imports it). Tests p463, p541.

## v3.10.1508 (25 Nov 2026)
Workouts is now translated: 51 new strings in Spanish, German, French, Turkish, Portuguese, Italian, Polish and Dutch (card title and buttons, session sheet headings and buttons, correct form, warnings and toasts, exercise names). Machine-assisted wording, not native-speaker checked, like the other packs. Strings that carry changing numbers or times stay built from parts. Writer: tools/lang_add_workouts.py. Test p559. [roadmap:r-workouts]

## v3.10.1507 (25 Nov 2026)
Workouts now appear in more places. **History:** each day shows that day's workouts (kind, minutes, distance); the list now loads at startup so it is there without opening Move. **Exercise over time:** a WORKOUTS block (sessions, time, distance) counted separately from the logged-exercise totals, so a walk that is both logged and recorded by the watch is never counted twice. **Carer and clinician share:** a new opt-in item "Workout sessions" (kind, date, minutes, distance; no heart rate or route), off by default and not switched on by any role preset; the carer page lists them and the "not shown" line names it when off. New persona tests p556 (History and report), p557 (share) and p558 (everything new renders at text sizes 1.0, 1.1 and 1.2 on a 360px screen, nothing wider than the screen); the overnight sweep picks them up. p423 and p386 updated for the extra share item. [roadmap:r-workouts]

## v3.10.1506 (25 Nov 2026)
Workouts: names that a device sends in capitals or with an underscore (STRENGTH_TRAINING, OTHER) now show as "Strength training" and "Other", in the list and in the session detail. v3.10.1505 only tidied the type, not the title the device sent, so Pete still saw the raw names. Names that are already readable are left alone. Test p553. [roadmap:r-workouts]

## v3.10.1505 (25 Nov 2026)
Workouts: a device session recorded with the wrong exercise on the watch can now be changed. "Correct this session" has an Exercise choice as well as the numbers; the original is kept, marked "Corrected by you", with Undo and "Restore the original". Raw device names now read plainly (STRENGTH_TRAINING shows as "Strength training", OTHER as "Other"). Pete spotted it on his phone with real RingConn and Zepp data. Test p553 extended. [roadmap:r-workouts]

## v3.10.1504 (25 Nov 2026)
**Workouts** (new card on Move) [roadmap:r-workouts]. Sessions from your watch (Health Connect and TCX/FIT/GPX files) and ones you type in are merged into one list: manual first, then your device order, each number from the first source that has it, and one walk seen twice is one row. More than 5% apart shows "Sources differ" and you choose (remembered, with Undo). Import a workout file (richest file wins, any order; GPX distance is flagged as worked out, not the watch's). Typing a session that matches an existing one warns and offers to merge. Device sessions can be corrected or hidden, with Restore and Undo. The detail has THE NUMBERS and OTHER DEVICE DATA (climb, cadence, zones bar, route drawn). AI exercise context lists recent sessions; Settings search finds it; demo personas have samples. Same release: explainer text on Move and Reports moved behind "?" (Exercise today, What if, Workouts, Body composition, Your journey, Include today, Query Builder). Tests p550 to p555, p552 for the text trim.

## v3.10.1503 (25 Nov 2026)
Adding water now offers the same 8-second Undo as Reset (Pete added 500ml by accident): +250, +500 and a custom amount each show "Undo", which takes the amount back, clears the "Last added" stamp and survives a reload. If the add reached the daily target, the "Water target reached" message is now part of the same pop-up (so it can no longer cover the Undo) and can be celebrated again after an Undo. Works in the demo. Chat and voice water entries are unchanged (they report in the chat). Tested: p549 (new), p548, p489, p162.

## v3.10.1502 (25 Nov 2026)
A warning such as "Invalid weight" was hidden while an Undo pop-up was still showing (for example in the 8 seconds after a water Reset), so a silly weight was rejected with no message. Warnings now always replace an Undo pop-up. Also two code comments now say Pete Spence in full (p64). Found by the nightly sweep (p162, p64); p545 failed once in the sweep but passes alone (flake, nothing changed); p278 is the known font-metrics failure.

## v3.10.1501 (24 Nov 2026)
Symptoms "Clear all" and Treatments "Clear all" now get the same 8-second Undo as Supplements: it puts back the whole list AND its log together, and the question says you can Undo instead of "cannot be undone". All three now share one routine (mhClearKeysWithUndo), so they behave identically. Tested: p548 (extended), p365 (updated).

## v3.10.1500 (24 Nov 2026)
Pete's go-ahead: both "are you sure" and Undo. **Water "Reset"** now shows an 8-second Undo that puts the day's water back (also works in the demo). **Supplements "Clear all"** now shows the same Undo, which puts back the whole supplement list AND the record of when you took them together (the general Undo skips that record, so this one keeps its own exact copy); the question no longer says it cannot be undone. **Today > Supplements has a "Reorder" button** (under the progress bar; the label changes to "Done"): while it is on, each row has the standard up/down arrows, per time of day, matching Manage supplements; a tap on an arrow never ticks the supplement off; it is off again when the screen reloads. Tested: p548 (new), p365 (updated for the new wording), p425, p489. Symptoms and treatments "Clear all" still say they cannot be undone; same Undo can follow if wanted.

## v3.10.1499 (24 Nov 2026)
Settings > About has a new "Health Connect settings" row with an Open button and a "?". It opens the launcher's Health Connect screen directly (link maxedhealth-launcher://healthconnect, needs launcher 1.7.2), so the long pause on the launcher's loading screen is no longer needed. Hidden in the Play build like the Keep it running row.

## v3.10.1498 (24 Nov 2026)
The version number lost its leading "v" in v3.10.1497 (it read "3.10.1497"), so Settings > About, the bug report and the "something confused me" text showed it without the v and the update check read it wrongly. Restored to the "v3.10.x" form. Found by the nightly sweep (p52, p99, p346, p459). Also fixed the p369b test, which now stubs the online check like p315 and p352.

## v3.10.1497 (24 Nov 2026)
The Undo pop-up after a delete could sit hidden underneath the grey "logged" panel that appears after logging a Library food, so it could not be seen or tapped. The pop-up now sits above that panel (and above full-screen panels), below the question boxes. Found by the new "usual week" persona test p547 (plays a week, presses every control, then every destructive control on that week). Not covered: part C of p547 (destructive sweep on the populated week) is run on request, not in the release gate.

## v3.10.1496 (23 Nov 2026)
Settings > About has a new "Keep it running" row with a "?": the steps for keeping Termux, Termux:Boot and the MaxedHealth launcher alive on an Android phone (battery set to Unrestricted, Autostart on, the Battery page suggestion to untick, where Health Connect lives, restart once to check). Same look as its neighbours, phone-only note, found by Settings search (battery, autostart), hidden in the Google Play build (no Termux there). Text only for now: buttons that open those phone screens need a launcher update first. Test p546.

## v3.10.1495 (23 Nov 2026)
Monthly Summary for non-GBM profiles: when the profile follows a ketogenic way of eating (a ketogenic condition or the Go Keto! opt-in), the AI is now asked what the carb adherence means for ketosis. Other profiles' prompt is unchanged. Tests p524, p531.

## v3.10.1494 (23 Nov 2026)
Validation lines are noticed: "Enter a keyword to search.", "Enter a value to filter.", "Enter both values for between." (Query Builder) and "An AI provider (Claude or OpenAI) is required..." (device file inspector) now show in the same red warning box as the other errors. Hints such as "Enter amount above" stay plain. Part of Pete's 21 Nov "any feedback warning needs to be noticed" audit; test p522.

## v3.10.1493 (22 Nov 2026)
Treatment Analysis & Sessions (Reports): the four-line explanation under Logged sessions and the two-line one under Treatment days are now a single short line each, with the detail behind a "?" (Pete's rule: anything longer than a couple of lines goes behind a "?"). The Treatments and Compare against labels in the picker below get a "?" too (what the chosen counts mean, what is compared). Eight languages. Test p544.

## v3.10.1492 (22 Nov 2026)
The AI context in Compare Two Periods and the Monthly Summary now carries one line of estimated energy use for each period (logged intake minus the weight trend, labelled early and rough), so What you really burn reaches the AI as designed. Roadmap ticks brought up to date (week of meals, real burn, two photos, nutrient cover share). Tests p531, p530, p526.

## v3.10.1491 (22 Nov 2026)
Duplicate check on the food amount screen (every add route, Pete's 4 Nov rule): if a food in your library has a very similar name to the one you picked by barcode, search or two photos, a yellow note says so before a second copy is made ("You may already have X in your library. Saving this makes a separate food."). An exact name or an unrelated one stays quiet. Test p543; p536 expectation updated to the two-photos button text. Neighbours p537, p258, p161.

## v3.10.1490 (22 Nov 2026)
What you really burn: an early estimate of your real daily energy use, under TDEE in Settings → Profile. [roadmap:real-burn]
- Average logged intake minus what your weight trend says you stored or lost (7700 kcal per kg), over 4, 8 or 12 weeks, today left out; shown next to your confirmed TDEE (or the calculator's) with its margin
- Needs food on 14 days and 6 weigh-ins over at least 14 days; if not, it says exactly what is missing and shows no number
- Never changes anything by itself: "Use … as my TDEE" is a tap with Undo
- Same function as Compare Two Periods, so they cannot disagree. "?" explains the method; search finds it under Profile
- Test p542. Neighbours: p143, p167, p164, p530, p524, p526.

## v3.10.1489 (22 Nov 2026)
Language packs for the new labels from v1479 to v1488 (Plan my week, Clear planned week, Two photos box, Chart these over time, Compare Two Periods link) in es, de, fr, tr, pt, it, pl, nl. User guide: new food from two photos, Plan my week. Longer help texts in the new boxes stay English for now.

## v3.10.1488 (22 Nov 2026)
Statistics and the Query Builder now link both ways: a line under the Statistics list opens Reports and unfolds the Query Builder; a line in the Query Builder opens Statistics (each saved query already had its 📊 chart button). Tile audit: the Data tab items were decided and left as they are (Restore is deliberately its own card; Wearable History already sits inside Sync). Test p541; neighbours p180, p183, p185, p186, p146.

## v3.10.1487 (22 Nov 2026)
The carb figure on a log line (Today list and the "LOGGED" reply) now follows the carb method. Before, both methods showed the total followed by "(was 7.5g, 1.8g after polyols)", which read as if polyols had been taken off when they had not. Net mode now shows the figure actually counted ("1.8g C (7.5g total − 5.7g polyols)"); Total mode shows the total counted ("7.5g C (1.8g if polyols were subtracted: 5.7g polyols)"). Test p540; neighbours p11, p153, p366, p359, p26.

## v3.10.1486 (22 Nov 2026)
Keeping a product in the cupboards now keeps its figures. The cupboard form holds only name, pack and serving; calories, macros, fibre and polyols live in the library, so a product that was logged (not saved) with the "keep in my cupboards" tick arrived with no values. If it is not in the library yet it is now saved first, as Save would; an existing entry is never overwritten. Applies to barcode, search and photo-read foods alike. Test p539; neighbours p258, p537, p538, p217.

## v3.10.1485 (22 Nov 2026)
Two-photo food reading is now offered at all three places a new food is made from a photo: the Log chat box (v1484), the food search (v1481, also reached from Add Food, recipes and My cupboards), and the order-import / cupboard label panel ("Pack + label (two photos)"). An import line keeps its own name if the pack photo gives none.

## v3.10.1484 (22 Nov 2026)
Log chat photo box now holds up to three photos. Before, adding a second photo replaced the first. The extras show as thumbnails ("2 photos: read together as one new food"); Send reads them in one AI call (front of pack and label, any order) and opens the normal amount screen. One photo behaves exactly as before. Same reader as the search "Two photos" box. Tests p538, p537; neighbours p161, p38, p258, p354, p370.

## v3.10.1483 (22 Nov 2026)
Two photos: camera photos and gallery images both work, and each button has its own picker (no more one shared picker being switched between camera and gallery). "Choose a photo" lets you pick both images at once (first = front, second = label). A picture the browser cannot shrink (for example a HEIC live photo) is sent as it is if it is under about 4.5 MB. Test p537 covers camera pick, gallery pick, and two gallery files at once.

## v3.10.1482 (22 Nov 2026)
Two photos: each slot now shows a thumbnail of the photo you took, so you can see both are held. Test p537 takes two different photos in turn and checks the second does not replace the first.

## v3.10.1481 (22 Nov 2026)
Polyols now show, and a new food can be made from two photos. [roadmap:photo-new-food]
- The amount screen never listed polyols for a food picked from the online search (only for a barcode). It does now, and the barcode and search records both keep the ingredients text
- When a record has no polyols figure but its ingredients name a sweetener or sugar alcohol, a yellow warning says so ("net carbs may be overstated") with a button to add photos, instead of silently counting zero
- New "📷 Two photos" in the food search: photo 1 front of pack (optional: name, brand, pack size), photo 2 the nutrition label (per 100 g, fibre, polyols, sugars, salt). Both go to the AI in one call; the result opens the normal amount screen (Log, Save, cupboards, pack-size portion). A per-serving-only label is refused rather than converted; nothing is estimated
- The AI helper accepts several images in one call
- Test p536, p537. Neighbours: p161, p162, p258, p38, p347.

## v3.10.1480 (22 Nov 2026)
Compare Metrics and Compare Two Periods now point to each other; Compare Two Periods dates no longer lose the year on a narrow phone.
- Under the Compare Metrics button: "Comparing two windows instead? Compare Two Periods ↓" (opens the card if folded and scrolls to it)
- In Compare Two Periods: "Chart these over time" opens Compare Metrics
- The four date boxes are wider and slightly smaller text, so the year shows in full (checked at 360px)
- Test p535. Neighbours: p530, p531, p119, p202.

## v3.10.1479 (22 Nov 2026)
Plan my week: one tap fills the next seven days of the Meal plan. [roadmap:weekly-meal-plan]
- New "🗓 Plan my week" button beside "+ Plan a meal" on the Meal plan card (no new tile, nothing duplicated)
- Plain rules, no AI: from your saved meals and recipes you can make from your cupboards (same stock filter as Next meal idea), each slot gets the meal nearest its share of your calorie target, under the day's carb ceiling, leaning on food that needs using up and cooked leftovers, with a gentle repeat penalty
- A meal or recipe with a missing calorie, protein or carb figure is never planned; days that already have plans are left alone
- A preview shows every day with its totals; nothing is added until you tap Add; Undo removes exactly what was added; "Clear planned week" (confirm + Undo) removes only the meals Plan my week added
- The shopping list reads a planned recipe as one set of ingredients minus what the cupboards cover
- Test p534. Neighbours: p105, p149, p197, p216, p217, p288, p313, p120.

## v3.10.1478 (22 Nov 2026)
Tile audit, second and third merges: Daily targets, and Exercise Offset joins Carb Ceilings.
- "Water Target" and "Fibre Target" are one "Daily targets" tile (each row labelled, the fibre-library check still there)
- "Exercise Offset for Carb Overage" now sits inside Carb Ceilings, where it belongs (it only concerns going over a carb ceiling), and is no longer under Advanced. Its search entry was wrongly worded ("wearable mismatch"); search now finds it under Carb Ceilings by "exercise offset" and "overage"
- Saved values, switches and fold state are untouched; a saved order that names the retired tiles is ignored
- Test p533. Neighbours: p72, p73, p119, p44, p532, p139.

## v3.10.1477 (22 Nov 2026)
Tile audit, first merge: Steps.
- Settings had steps in two tiles in two places ("Incidental Steps Baseline" under Advanced, "Typed Steps Are a Plan" under Me & targets, and search called the first "Steps Baseline"). They are now one "Steps" tile in Me & targets with both controls, each labelled, and one search entry that finds it by either name. Nothing about how steps are counted changed
- If you had hidden or folded the old baseline tile, the combined tile shows as the plan tile was (the retired tile's saved order entry is ignored)
- Test p532. Neighbours: p72, p73, p44, p119, p77, p525, p406, p139, p198, p343, p162.

## v3.10.1476 (22 Nov 2026)
- Monthly Summary now knows what changed since last month: it also sends the AI the last 30 days against the 30 before (the same figures Compare Two Periods shows: food, steps, weight, sleep, exercise, symptoms), "no data" where nothing was recorded, and asks for one or two sentences on what changed, only where the figures show it. Works for the GBM and the other-condition summaries. The on-screen date range and your saved Compare Two Periods choice are untouched
- Test p531. Neighbours: p524, p530.

## v3.10.1475 (22 Nov 2026)
Compare Two Periods gets one-tap windows. [roadmap:week-at-a-glance]
- Pete spotted that the "Your week at a glance" card from v3.10.1474 duplicated Compare Two Periods, so that card is retired (its Reports slot, search entry and strings go) and the job is done in the existing card
- New chips above the date pickers: "Last 7 days vs the 7 before", "Last 30 days vs the 30 before" and "Standard"; editing a date by hand clears the highlight. Today is left out, so the recent window ends yesterday
- Two new rows when there is data: exercise minutes a day and symptom load (a dash, never zero, when a period has none)
- "Ask AI to read this comparison" sends both periods' figures through the Full Summary helper and shows the answer in Reports
- Test p530 (period presets, replaces the week-card test). Neighbours: p82, p432, p461, p343, p527, p526.

## v3.10.1474 (22 Nov 2026)
Your week at a glance, a new Reports card. [roadmap:week-at-a-glance]
- The last 7 days against the 7 before: calories, protein, net carbs, steps, sleep, exercise, weight change and symptom load, with an up/down arrow and no verdict (what is good depends on your goal)
- A figure needs 3 days in a week to show; anything less says "not enough data", never zero. Fixed 7-day windows, so it does not follow the Reports date range, and its "?" says so
- "Ask AI to read my week" sends those figures through the same helper as Full Summary. Show/hide and reorder like its neighbours, in the Analysis chip and in search
- Test p530. Neighbours: p527, p461, p526.

## v3.10.1473 (22 Nov 2026)
- Nutrient cover can go into a carer or clinician link, but only if you switch it on: it is OFF by default and no role preset turns it on. The link holds averages only (no food names) with the same "minimums, not proof of a deficiency" wording, and the page's "not shown" line names it when off. Translated in all eight packs
- Tests p529 (new), p386, p398, p423 (pinned the old item list, updated), p527.

## v3.10.1472 (22 Nov 2026)
- Phone setup is now backed up: once a day the server saves the crontab, watchdog and update scripts, Termux boot scripts and the mhstart command into data/backup/system/, and puts back anything missing (never overwrites what exists; an empty crontab never replaces a good copy)
- Nutrient cover lines now open the matching chart in Compare Metrics
- Launcher source, release keystore and Worker data are listed as Pete-only backups in the roadmap worklist. Test p528; neighbours p21, p527.

## v3.10.1471 (22 Nov 2026)
- Nutrient cover is translated (heading, search label and intro line in all eight packs) and in the user guide. Both found automatically by the new roadmap worklist (ROADMAP_WORK.md).
- Roadmap list is now the development template: design questions, the "ships with all of these" checklist, videos, guide and translation gaps and a competitor map are generated from roadmap.json. Tools and docs only; p526 extended.

## v3.10.1470 (22 Nov 2026)
Nutrient cover, a new Reports card. [roadmap:nutrient-cover]
- Fibre, iron, potassium, magnesium, vitamin D, salt and omega-3: the average a day from the foods you logged, against UK reference intakes for your age and sex (adults 19 and over; salt is a limit; there is no UK reference for total omega-3, so it shows the average only).
- Unknown is never zero: each line says "figure on N of M days", only days whose foods carry the figure count, and the card says every line is a minimum. Missing sex or age says what to add; under 19 shows no reference.
- Follows the Reports date range; show/hide and reorder like its neighbours; a "?" explains it; findable in search; in the Analysis topic chip; in the AI context as minimums, never a deficiency. Demo people carry sample figures (their snacks carry none, so the gaps show).
- Test p527. Neighbours: see the run list in BACKLOG.

## v3.10.1469 (22 Nov 2026)
- Nightly sweep fixes. The Monthly Summary card no longer says "your GBM protocol" for people tracking another condition (it now says "your protocol"); the Memory & brain health pack description carries the same "nothing here is advice" line as the other packs; four code comments name Pete Spence in full; the reworded Research Digest / Trial Watch / Monthly Summary help line and the Monthly Summary line are translated again (8 languages, tools/lang_add_sweep_p.py). Tests brought up to date: p144 (Compare chips are folded groups), p158 (29 packs), p31 (waits for the reload after setup), p26 (online probe answered), p427 (same reload wait as p31), p513 (tick list behind "Change what to share", Premium code send asks in a dialog). Not fixed, known: p278 (151px bar in the nightly container), p364 and p404 are very slow crawls.
- Checked: p64, p99, p08, p478, p26, p31, p144, p158, p513 and neighbours.

## v3.10.1468 (21 Nov 2026)
- Story page and README: Memory and brain health (dementia) added to the conditions, demo-persona count corrected to 31 with Harold and Carol named. p126, p492, p371 re-run.

## v3.10.1467 (21 Nov 2026)
- Success messages read as success: confirmations ("Saved ✓", "Added to shopping list", "Copied", "Deleted", "Updated" and similar) now show with a green edge and tick, the same shape as the red warning toast. Messages that already carry a ✓ get no second one; Undo toasts and warnings are unchanged. p520 extended.

## v3.10.1466 (21 Nov 2026)
- Typed Steps Are a Plan: the "?" now says live replacement needs an Android phone with Health Connect, and that on an iPhone or a PC it happens when you import a device file or an Apple Health export. Text only; 8 languages.

## v3.10.1465 (21 Nov 2026)
- Typed Steps Are a Plan, for people with no device (Pete's question): the app looks at your own history for device step figures. With none, the Settings card warns that nothing can replace a plan so a typed total just stays the day's number (leave it off), and the Steps card says "Planned. No device is reporting steps, so this stays as your number" instead of "waiting for your watch". With a device it is as before. Test p525 extended; language packs updated.

## v3.10.1464 (21 Nov 2026)
- Daily Steps: new Settings switch "Typed Steps Are a Plan" (Me & targets; own card with hide/reorder, a "?", searchable; default OFF so nothing changes until switched on). On: a typed total is saved as a plan; the first device figure (watch, ring, Health Connect) replaces it even if LOWER, on any date; the Steps card says "Planned, waiting for your watch" until then; the phone's server rule (update_health.py merge) and the app both follow it. Off: today's floor rule exactly as before. Language packs and user guide updated. No in-app pedometer (a web page cannot count in the background).
- Tests: p525 new (merge rules for plan: gap only, lower/higher device, Health Connect, next day, re-run stable, floor unchanged; app: switch, server flag, card note, off, reload); p87, p519, p119, p50, p72, p73 re-run.

## v3.10.1463 (21 Nov 2026)
- Memory & brain health guide: a plain "How a carer actually does it today" section (use the person's phone, the read-only family/clinic link, moving the log between phones) and an honest note that entering live from a second phone is not built yet (needs sync).

## v3.10.1462 (21 Nov 2026)
- Treatment Analysis & Sessions: a short tag that is a CATEGORY of longer ones now nests them (Pete: "Resistance is the category of exercise and Resistance Bands is one example"). "Resistance" sits with "↳ Resistance Bands" under it, "Cardio" with "↳ Mixed Cardio"; picking the category compares the days of the category AND all its members. A bare "Exercise" tag is covered by "Any Exercise" instead of sitting in Other tags. Display only; nothing logged is changed. p521 extended; p106/107/112 re-run.

## v3.10.1461 (21 Nov 2026)
- Memory & brain health pack: two more habit lines, "Blood pressure check" and "Hearing or eye check", because the app has no blood-pressure or hearing metric and both are on the Lancet risk list. Logged as sessions (note the reading) so Reports can compare days around them.

## v3.10.1460 (21 Nov 2026)
- New guide page docs/memory-brain-health.html: the two ways in (carer filling it in, or looking after your own brain), what the evidence says labelled Proven / Early Stage / Speculative (Lancet Commission risk factors, FINGER and U.S. POINTER lifestyle trials, supplements and ketone approaches), GP and genetic counselling first, how to start. Habits wording only. Linked from the user guide. p126, p492, p371 re-run (p371's one review note about the story page is old).

## v3.10.1459 (21 Nov 2026)
- Error messages that appear inside a screen ("Couldn't generate summary: ...", "Error reading file", "Could not reach the server", "Something went wrong...") now show in the same red warning box. Checked per changed element (no cost on a quiet screen); an element that later shows a real answer loses the box; long text is never boxed. Test p522 extended; p13, p509, p206, p92, p520, p524 re-run.

## v3.10.1458 (21 Nov 2026)
- Monthly Summary, Research Digest and a new Trial Watch are now for EVERY condition, not just GBM (Pete's request). The summary prompt, the research request and the trial-watch request are built from the chosen condition plus the person's own symptom and treatment lists; GBM keeps its own titles, wording and prompt exactly. With more than one condition tracked, a "pick one" row chooses which to run, and saved digests are kept per condition (older ones count as GBM). Searchable, hideable and reorderable as before. Help text, user guide, README and 8 languages updated. Test p524 new; p13 (no longer expects these hidden), p32, p92 re-run.

## v3.10.1457 (21 Nov 2026)
- New starter pack "Memory & brain health" (dementia), built for two ways of using it: a carer filling it in for the person (repeated questions, confusion, bad nights, wandering, missed or doubled medication, a memory-medication line) or someone protecting their own brain (mind-active time, social time, walks, Mediterranean-style meals, sleep). Habits and observations only, no claims.
- Two new demo people: Harold (78, early Alzheimer's, his daughter fills it in) and Carol (54, family history, building habits), each with a treatment/habit history so Reports can compare days. Demo count 31, packs 28.
- User guide paragraph added. Tests: p523 new; p124, p361, p142, p110 re-run. Still to do: videos and README story mention.

## v3.10.1456 (21 Nov 2026)
- Inline warnings are noticed everywhere: any red or amber warning line in a screen (⚠ text, form/stock/shopping-list errors, expired-stock notice) now shows in the same box as the share-screen alerts and warning toasts, red for problems, amber for "careful". Ordinary red text (numbers, buttons, "g over" figures) is left alone. One rule (mhWarnify), text unchanged so translations still match. Test p522; p206-p210, p509, p520 re-run. Not done: the four-state green "saved" notice (backlog).

## v3.10.1455 (21 Nov 2026)
- Section headings stand out on every screen: bold display face (Syne, 800) and slightly larger (17px), one rule for all. Colours still come from each section. Checked rendered in dark and light on Settings; p517/p520/p521 re-run.

## v3.10.1454 (21 Nov 2026)
- Treatment Analysis & Sessions: every group is now a folded bar like the metric groups: Treatments, each tag category (Exercise, Other tags) and Blood tests, each with a count and "N chosen"; groups with a chosen item stay open. Tests p521/p107 updated; p106/p112 re-run.

## v3.10.1453 (21 Nov 2026)
- Reports → Treatment Analysis & Sessions, "Compare against": the metric chips now sit in five folded groups (Body, Nutrition, Activity and sleep, Fasting, Meal timing) with counts; a group opens when you tap it or has something chosen ("2 chosen"). Test p521 extended.

## v3.10.1452 (21 Nov 2026)
- Reports → Treatment Analysis & Sessions: the chip list is smarter. Near-duplicate tags count as one in this view (Exercise: Walk = Exercise: Walking; "Resistance Bands" = "Exercise: Resistance Bands"), tags sit under their category with day counts, busiest first, long groups fold behind "+N more", and your selection is kept. Display only: nothing you logged is changed. Test p521; p106/107/109/112/168/392 re-run.

## v3.10.1451 — Warnings that appear as a message are impossible to miss, app-wide

- Every message that tells you something went wrong or was refused (about 100 of the app's roughly 390 distinct messages: "Copy failed", "Could not read that file", "Sync failed", "Tick at least one thing to share", "Invalid weight", "Nothing to send yet"…) now shows as a red wash with a red border, bold text and a ⚠ mark, stays up longer (4 to 10 seconds, scaled to its length) and a tap dismisses it. Plain confirmations ("Saved ✓", Undo offers, "Error log cleared", "Nothing uncategorized ✓") are unchanged. The mark is drawn by the style sheet, so the wording and its translations are untouched. One place decides it: `mhToastIsBad` in `showToast`.
- Checked: new p520 (red token in dark and light, border, mark, text unchanged, tap to dismiss, stays up, an Undo toast never turns red, the classifier against the app's own message list), and p508, p510, p518, p338, p185, p186, p192, p180, p388, p451, p452, p133, p498, p162, p503, p502, p496, p424 pass. p364 reports only its usual note that `eraseEverythingOnThisPhone()` called directly asks nothing (the confirmation lives in the button). Not checked: the phone, and the in-screen warning lines that are not toasts (see BACKLOG).

## v3.10.1450 — Locked file: when Share is refused, the screen says why

- On Pete's phone Share was refused even as .txt. The result screen now adds a small "Why:" line (secure page yes/no, share yes/no, file share check yes/no, json accepted/refused, txt accepted/refused) so the cause can be read from a screenshot. Save to this phone is the fallback.
- Checked: p510 (the Why line appears with the refusal and names both file types). Not checked: the real phone.

## v3.10.1449 — Locked file: Share works on Chrome for Android

- On Pete's phone Share said it could not open a share sheet: Chrome's share sheet refuses .json files. Share now tries the file as .json and then as the same content named .txt (plain text, which Chrome accepts); the other person opens it with Open a locked file, which now accepts .txt as well as .json. If neither goes through the screen says so and points to Save to this phone.
- Checked: p510 (a stubbed share sheet that only takes text/plain receives the .txt, the screen says Shared, the picker accepts .txt), p508, p509, p518. Not checked: the real share sheet on the phone, and what WhatsApp or email do to a .txt (Pete's phone is the test).

## v3.10.1448 — Phone to phone: warnings you cannot miss

- Any message on the share screens that says something went wrong ("That passphrase is too short", "Could not reach the server", "That is not a full code", a transfer that failed, a browser that cannot do it…) is now a red box with a ⚠ mark and bold text, at the top of the screen, instead of a thin accent-coloured line. Ordinary notices (Undone, Valid for 10 minutes, Shared ✓) keep the accent colour.
- Checked: p510 (the too-short passphrase box is the app's own red, has the ⚠ and a border), p508, p509 (translation of the messages still works with the mark), p518; rendered in light. Not checked: the other screens of the app (see BACKLOG).

## v3.10.1447 — Locked file: says what happened, and clearer headings

- Save as locked file no longer relies on a download starting by itself (a share sheet or download needs a fresh tap, which is why it looked like nothing happened). After the passphrase it opens a result screen: "Your locked file is ready", file name and size, what it holds, a reminder to tell the passphrase in a different message, and two buttons: **Share it** (messages, email, Drive…) and **Save to this phone**. The screen then says plainly what happened: shared, cancelled, or "asked to save it as <name>, normally in Downloads (open Files or Downloads and look there)", with the fallback to Share.
- Phone to phone: "HOW DO YOU WANT TO SEND?" and "RECEIVING ON THIS PHONE" are now bold, larger, in the main text colour with a line under them.
- Eight-language strings for the new screen. Checked: p510 (walks the new screen, Save download, where-it-went text, open with wrong then right passphrase), p518, p508, p338, p509, p111, p133 pass; rendered in dark and light. Not checked: the real phone's share sheet and Downloads folder (Pete's phone is the test).

## v3.10.1446 — Steps paragraph: wording when the logged walk covers the day

- Move > Steps: when a logged walk's estimated steps (worked out from its time and pace) reach or pass the steps your watch has counted, the paragraph no longer says "most of" and "essentially your whole day's step count". It now says "Today's walk accounts for all of your 10,958 steps", then explains that the walk is estimated at about 11,098 steps, a little more (or more) than the watch total, so all of today's steps are treated as the walk, nothing is left to compare against the baseline and no separate credit applies. When the walk is 85 to 99% of the total it says "about N of today's M steps" and that very little is left over.
- Eight-language strings (number-aware). Checked: new p519 (English and all eight languages, both walk-above and walk-at-90% cases, a normal day unchanged) and p268, p337, p344, p368, p406, p77, p171, p111, p133 pass. Not checked: a rendered screenshot on the phone.

## v3.10.1445 — Developer credited by full name in a code comment

- Nightly sweep found p64 failing: the v3.10.1440 saved-query comment in `maxhealth.html` said "Pete 20 Nov". It now says "Pete Spence, 20 Nov". Comment only, no change to what the app shows.
- Checked: p64 passes; p517 and p111 re-run (neighbours). Not checked: nothing else touched.

## v3.10.1445 — Share with another phone: choose once, then how to send

- Settings → Data: **Share with another phone** now uses the ticks in the Export list just below it (no second list to tick). Ticks map to what travels: meals and strength log → history, food library, recipes, routines, supplements, cupboards, shopping list, symptoms, treatments; report profiles, tableware and screen layout → settings; Full app backup ticks everything (labs and settings included). Wearable history and wearable devices never travel.
- The share screen now has the standard ← back arrow, shows what will be shared, and asks "How do you want to send?" (Show codes, Send by code, Save as locked file) with receiving underneath (Scan codes, Receive by code, Open a locked file). "Change what to share" shows the tick boxes if you want a different set just this once; it does not change the Export ticks. The Shopping entry opens the same screen.
- On a phone without a current licence, tapping Send by code or Save as locked file now opens a dialog (with "Show QR codes instead") instead of only changing a line at the top of the screen, which looked like a dead button.
- Eight-language strings for the new wording. Checked: new p518 (Export ticks to selection, collected data matches, back arrow, no repeat tick list, Change keeps Export ticks, Full backup, nothing ticked, free-phone dialogs, Shopping entry), p338, p339, p340, p445, p508, p509, p510, p111, p133 pass; rendered in dark and light. Not checked: a real second phone, and why the two real phones showed nothing happen (see BACKLOG).

## v3.10.1444 — More screen text translated

- A new crawler (`tools/lang_collect_all.py`) lists the English text left on every main screen in the demo. This batch translates the static items it found in all eight languages: Timing advice (who should advise, PT / sports nutritionist, the button), First/Last meal chart names, Statistics sections (Body & wellbeing, My own, Exercise), the Statistics search box, "View a trend", the Gross MET option, the "Chart the days…" tip, the "More: clear today's log…" line and the demo-mode toast (with the persona name).
- Left English on purpose: Formulas reference, food and recipe names, device-file hints with the device name inside, and live sentences that mix data.
- Checked: new p517 (all eight languages, each phrase through the page's translator, and a rendered Spanish Statistics screen); p111, p133, p512, p513 pass. Not checked: a native-speaker read.

## v3.10.1443 — Saved-query charts: threshold line and longest run

- When a chart's bars measure the same column as its saved query (steps, calories, protein, carbs or fat, "above/below N"), a dashed line now marks the threshold, labelled for example "above 6k", and the scale includes it.
- The footer also says the longest run of matching days in a row (shown from 2 days up), e.g. "Longest run: 4 days in a row, ending 12/11/2026".
- Checked: p515 compares the run against an independent count and checks the line is drawn; p180, p183, p185, p186, p192, p388, p451, p452 pass. Not checked: a rendered screenshot in light and dark.

## v3.10.1442 — Language strings caught up

- Added the eight-language strings that were missed for "← Back to missing days" (v3.10.1436) and the Reports "📊 Chart" button and its message (v3.10.1440). No other change.
- Checked: p512 now also checks all eight packs carry the three strings; p133, p111, p513 pass. Not checked: reading the new words as a native speaker (machine-assisted like the rest).

## v3.10.1441 — Saved-query charts: matching vs other days, and a demo that works for every persona

- A filtered statistic now also says how the measured thing differs between the matching days and the other days, for example "Average sleep: 7.3 h on those days (26), 7.4 h on the other days (19). A comparison, not a cause." Shown only when both sides have at least 3 days and the measure is a different column from the query's own.
- Demo personas: the saved query and statistic now use calories and sleep (every persona has both; only Alex has step data) with a threshold set from each persona's own middle day, and are replaced on every demo start so switching persona never keeps another persona's.
- Checked: p515 extended (averages against an independent calculation, comparison line on the card, no comparison against the query's own column, all six personas show a card with days on both sides); neighbours p180, p183, p185, p186, p192, p388, p451, p452 pass. Rendered on a phone-size screen in dark. Not checked: light theme for the new line (same classes as the matched line above it), a real phone.

## v3.10.1440 — Charts from saved queries, on the Statistics screen (free)

- A statistic over days, weeks, months or days of the week can now be limited to the days a Reports saved query matches ("Only days when…" in the builder). The card shows the chart and "n of m days matched". The query is copied into the statistic, so it survives the saved query being renamed or deleted; it is in the backup, text and CSV copies, and the share/AI summary like any statistic. Hide, reorder, groups, colour, period, Explain and Library all work as before.
- Reports: a 📊 Chart button beside each saved query opens the builder already set up (matching days, newest 20, as bars).
- Fixed: a saved tag query ("Has tag…") was saved without its tag; it now keeps it and puts it back on Run. Fixed: editing a statistic and clearing its colour, group, pin, share or filter now really clears it (the old value was merged back).
- Demo personas carry one saved query ("Active days") and a statistic charting it. Search finds "Statistics: charts from your saved queries".
- Checked: new p515 (demo card and matched count against an independent count, Chart button, clearing the filter, copy survives deleting the query, backup, text export, tag query, foods statistics drop the filter); neighbours p180, p183, p185, p186, p192, p388, p451, p452 all pass; p370 shows the same kcal-target review note as before this change. Rendered in dark and light on a phone-size screen: card, builder, and the Run/Chart buttons side by side. Not checked: the other languages (the Statistics builder is English only, like the rest of that screen), a real phone.

## v3.10.1439 — Send and receive by code switched on for everyone

- Tested live on 20 Nov (real Worker, Premium test key on one device, a device with no licence receiving): code issued, collected, decrypted, checksum matched, 17 supplements previewed, added and undone. Receiving by code is open to everyone; sending needs Premium. The Worker (send/collect actions) and the 15-a-day Premium AI cap were deployed on 19 Nov.
- Demo personas still show "Premium, coming soon" with the register-interest link (nothing is sent from a demo). ?xfer=0 switches it off in one browser, ?xfer=1 on, ?xfer=default back to normal.
- Checked: p511 (default on, off, on, default), p508 (flag off hides, demo coming-soon), p509, p510, p513, neighbours p338, p339, p340. Live test above on the real Worker. Not checked in light theme or on a second real phone.

## v3.10.1438 — Phone to phone: Select all, automatic dashes, always start at the top

- Pete, 20 Nov, first live test of the code transfer (worked end to end on the real Worker: sent, collected, decrypted, checksum matched). Three things he saw: the share list had no Select all / Unselect all (now the same pair of buttons as Export, above the list); a typed code now gets its dashes by itself (XXXX-XXXX-XXXX-XXXX, capitals, letters and numbers only); and a new screen or message on Phone to phone now starts at the top, so pressing Send by code low down the list no longer leaves the change out of sight.
- Checked: new p513, rendered screenshot (dark theme), p508, p510, p511, p338. Not checked on a real phone or in light theme.

## v3.10.1437 — Say so on screen when Send by code needs Premium

- Pete, 20 Nov: on a phone without a licence "Send by code" seemed to do nothing, because its "Premium feature" note appeared out of sight higher up the screen. It now also shows as a message at once, for Send by code and Save as locked file.
- Checked: p508, p510 and the p511 switch test; not on a real phone.

## v3.10.1436 — Way back to the Missing Data list

- Pete, 20 Nov: tapping a day in Settings > Data > Missing Data opened Manual Entry with no way back to the list except saving. Now a day opened from the list shows "← Back to missing days" above the date (same style as Customise fields); it returns to the list, refreshed. Saving a day from the list also returns to the refreshed list, so a run of missing days can be worked down in turn. A day opened any other way is unchanged.
- Checked: new p512 (button appears only from the list, back returns and refreshes, other routes unchanged), rendered Manual Entry screenshot (dark theme only), neighbours p57, p56, p76, p408, p432, p59. Not checked on a real phone or in light theme.

## v3.10.1435 — Testing switch for the code transfer

- Open the app address with ?xfer=1 (on) or ?xfer=0 (off) to switch the still-hidden code transfer on a phone, so it can be tried with a test Premium key before everyone gets it. Nothing changes for anyone who does not use the address.
- Checked: p508 with the address switch (on, off, no parameter); not on a real phone.

## v3.10.1434 — Premium transfer by code and locked file (built, switched off)

- Phone to phone without a camera: a 16-character code (8 to look it up, 8 that never leave the two phones) with the data encrypted on the sending phone, held on the Worker for 10 minutes and deleted after one download. Sending needs Premium; receiving needs only the code. Also a passphrase-locked file route for people with no Drive. Preview-then-merge and Undo as for the QR transfer. Demo personas show "Premium, coming soon" with the register-interest link.
- Off by default (flag `mh_xfer_code`): the licence Worker must be redeployed and a real two-device test done before it is switched on. Premium AI allowance lowered 30 to 15 a day (Worker, applies at next deploy).
- Checked: p508, p509 (8 languages), p510, Worker test (xfer_worker_test.mjs); neighbours p338, p339, p340, p445. Not checked on a real phone or against the real Worker.

## v3.10.1433 — Translations for the v3.10.1429-1432 strings

- Erase all my data (button, both confirmation questions, help), the three new Undo toasts (workouts, routines, device mapping), Non-HDL Cholesterol (calculated), and the two Settings notes that moved behind a "?" in v3.10.1432 (their merged wording needed new keys). 14 strings x 8 languages, machine-assisted: still wants a native-speaker read, as with the earlier batches.
- Checked: new p507 (all eight languages: Erase button, first confirmation, Cancel; English unchanged); neighbour p424. The Trends pattern sentences are built from live numbers, so they stay English for now.

## v3.10.1432 — House rule: long text behind a "?" (Trends patterns, Settings notes)

- p405 audit flagged four long texts. Trends Patterns findings now show the lead sentence with the comparison half behind the standard "?"; the condition-history and AI-proxy notes in Settings keep a one-line summary with the rest behind "?". Wording unchanged, just moved.
- Checked: p405 (no long-text items left), p135, rendered Trends screenshot (demo). Dark theme only; not on a real phone.

## v3.10.1431 — Non-HDL cholesterol (total − HDL) beside the lab results chart

- Pete, 11 Nov: bloods are back. Lab Results now calculates Non-HDL Cholesterol for any panel that has both total and HDL: a trend chip and drill chart like the other markers (reference below 4.0 mmol/L), and it reaches the AI summary. It is calculated, never typed into the panel form and never stored. The "?" on the two Trends insight sentences is still to do.
- Checked: new p506; neighbour p144. Not checked on a real phone.

## v3.10.1430 — Undo on the last three deletes that had none

- Pete, 19 Nov: every delete should be undoable. Audit found nearly all already use the standard toast Undo (the generic wrapper near appPrompt); three were missed: deleting several workouts at once, deleting several routines at once, and removing a device mapping. They now use the same wrapper (same toast, "Put back ✓"). Recipe draft steps/ingredients and category keywords were left as they are (drafts and resettable defaults).
- Checked: new p505 (all three: delete, Undo, restored; no JS errors); neighbour p364 and p452 (destructive buttons / delete shelf). Not checked on a real phone.

## v3.10.1428 — Nightly sweep fix: p64 (full name) no longer finds a bare "Pete"

- Found by the nightly sweep (19 Nov). A code comment added in v3.10.1425b said "Pete 12 Nov"; p64 requires the full name "Pete Spence" everywhere. Comment reworded only; no behaviour change.
- Checked: p64 passes. Neighbour p503 also run (comment-only change).

## v3.10.1429 — Play prerequisites: "Erase all my data", Play build hides the licence key box, privacy policy covers voice audio

- Google Play (Pete, 19 Nov: get to testers asap). Three things the Play answers sheet flagged. (1) Settings > Data > More now has ERASE ALL MY DATA (same style as Clear today's log, with a ? beside it): two confirmations, then everything the app keeps on the phone (including the licence key) is removed and the app reloads as new; the first confirmation points at the backup button. Findable in Settings search ("erase", "delete all my data", "wipe", "reset"). (2) In the Play build (?src=play) the Premium licence key box is hidden, so Play cannot read an unlock key bought elsewhere as an outside payment route; existing Premium owners activate on the launcher. The normal build is unchanged. (3) docs/legal.html now says voice logging sends audio to Google's speech service on Android (not recorded or kept by MaxedHealth) and names the erase route.
- Test: p504_erase_everything_play (cancel at each step keeps data, both steps erase and reload, licence box hidden in Play build and remembered). Neighbours: p130, p408, p485, p342. Rendered dark and light beside Clear today's log: same button style.

## v3.10.1427 — Voice logging: "done" no longer says "No items captured", and food said with "done" is kept

- Found while filming the voice-logging clip (19 Nov). Saying "done" after logging by voice always flashed "No items captured" over the real "Sending:" message, because the list was emptied before the check. And a short phrase carrying food plus "done" ("2 eggs and toast done", 5 words or fewer) was treated as a bare "done", so the food was dropped.
- Now: the message only shows when nothing was actually said; any food left after a trailing "done" (ignoring filler such as "I'm", "that's all", "okay") is sent. A bare "done" with nothing said still says "No items captured". Recipe voice entry is unchanged.
- Test: p503_voice_done_toast (two items then done, one long phrase ending in done, filler plus done, done with nothing said, nothing logged without Log it). Neighbours checked: p97, p105, p33, p431.

## v3.10.1426 — Undo for deleting a logged food, a history entry or day, a library food and a recipe

- Pete (18 Nov, "shopping list and my cupboard both need undo", extended to every delete, 12 Nov: keep "Are you sure" AND Undo). These five now say "Entry deleted / Entry removed / Day removed / Item deleted / Recipe deleted" with an Undo in the toast. Undo puts the item back in the same place (a logged food's cupboard stock, which delete gives back, goes back as it was), and the change survives a reload. The recipe and whole-day confirms no longer say "can't be undone", since it can. Test p502; p11, p163, p208, p209, p212, p261, p263, p332, p353, p359, p454 re-run.

## v3.10.1425 — Add Food offers the same routes as Log

- Pete (17 Nov, standing rule): anywhere a new food is created should follow the Log routes, typing last. The Add Food form (Library "+ Add Food Manually", a category's "add new item", an unmatched recipe ingredient, and an import line's typed fallback) now has Search online, Try AI, Scan barcode and Read a label directly under the name, ahead of the typed values. The form steps aside while the panel is open and comes back, name kept, if you cancel; a saved result closes it and carries on as typing would (category tag, recipe ingredient filled). Search and AI need the name first; barcode and label do not. Test p501; p162, p220, p399, p494, p495 re-run.

## v3.10.1424 — Library: the empty "Food Library" section and chip are gone

- Pete (18 Nov): "What exactly is Food Library? It appears to be empty and doesn't filter anyway." It was a leftover: Meals, Ingredients and A–Z were each moved out into their own sections, leaving Food Library holding only the "Tap any food to quick-log it" hint, with nothing to filter. The section, its chip, its show/hide and reorder entry and its Settings search entry are removed; the hint now sits at the top of Ingredients. A saved Library order or filter that mentions it keeps the rest as it was.

## v3.10.1423 — Library A–Z works with Ingredients and Recipes; bought foods not in the cupboards are named

- Pete (18 Nov): the Library chips made little sense: choosing A–Z hid both Ingredients and Recipes and left only letters. A–Z is a way to jump round a list, not a list, so it is no longer a chip. The letter strip shows with All, Ingredients and Recipes and follows the list in view (your recipes' letters under Recipes, your ingredients' otherwise); a letter jumps to that recipe or ingredient. It still has its own show/hide and reorder, and a saved A–Z view now opens as All.
- Pete (18 Nov): "the cheese I bought as part of the shopping doesn't appear to have made it to the cupboard". Shopping complete only adds foods that are already cupboard foods (nothing is invented), but a bought food that was not one used to leave without a word. The message and the "What did you buy?" screen now name it and say where to add it, and a ticked item at another shop that stayed on the list is said so. Tests p499, p500.

## v3.10.1422 — "What did you buy?": one problem row no longer holds back the rest

- Pete (18 Nov): items on the stock review would not go "no matter what I choose", and it was hard to tell whether stock had gone in. Cause: Update stock was all-or-nothing, so one row with a problem (a zero, or "2 packs" for a food with no pack size) stopped every row. Now the rows that are fine go in at once, the screen says "Stock updated for N items. Only the ones below still need you.", and only the rows that still need you stay, each with its reason. This deliberately reverses what p210 pinned in v3.10.1119 ("a bad entry stops everything"); p210 now pins the new behaviour.
- 0 bought is no longer an error: that row is simply left alone (for a food whose stock was unknown, 0 means none left).
- "2 packs" with no pack size set now also says you can type the amount in g (or ml, items) instead.
- Wording: "bought (now 89 g)" read as if the food had been bought; each row now says "you have 89 g now" above a box labelled "Bought this time (added to what you have)". Typing in a row clears its old error straight away.
- Every row has "Skip this one" (that food keeps its stock as it was); an erroring row shows it as a button beside the problem.
- p210 updated and extended (partial apply, 0, Skip). Also checked p212, p249, p260, p261, p263, p264, p295, p498 (all pass) and a rendered screenshot (dark theme).

## v3.10.1421 — Receipt import: clearer wording for ticked and unticked lines

- Pete (18 Nov): an unticked line still said "2 bought", which read as if he had bought it. The number is only what the receipt or order lists, so it now says "2 on the receipt" (an order import still says "ordered"). The tick means "add this line to my cupboards", and the summary now reads "N ticked to add".
- An unticked line now says "Not ticked, so it is not added", and when the food is already in your cupboards it says how much you have and that the "After adding" choice only applies if you tick it.
- New p500. Also checked the 29 other order/receipt/import tests (all pass) and a rendered screenshot (dark theme).

## v3.10.1420 — Needs details groups foods by food category

- Pete (18 Nov): the screen where nutritional details are added would benefit from the food categories. Needs details now groups its foods under the same category headers as the Quick list (Fruit & veg, Meat & fish and so on, in shop-walk order), each with a count. Tap a header to fold or open the group; when a food is completed its count drops, and the header goes with the last food. Other lists (All, Not in my cupboards, In my cupboards, Low) are unchanged.
- The empty status gap beside the "counted in" box no longer pushes the ✕ onto its own line.
- p499 extended (headers, fold, count and header leaving with the last food). Also checked: p278 (known 151px font difference only), p329, p382, p498 and 16 other Needs details / shopping tests.

## v3.10.1419 — Undo on the Quick list and saved-list delete; Needs details rows at large text

- Pete (18 Nov): "weren't we going to add undo to all screens where delete occurs?" The Quick list taps (not this time, never, bring back, star to My usuals) and deleting a saved shopping list now carry an Undo in the toast, the same one the rest of Shopping uses (v3.10.1417). Deleting a saved list asks first; its Undo is taken when you confirm.
- Needs details (My cupboards) at large text: the food name was squeezed to nothing beside the "counted in" box, so it ran underneath it. The header row now wraps and the name keeps its own line; the fields stack to one column when they no longer fit, and the Shelves / Shopping list / Both buttons wrap.
- Not yet covered (next release, shopping first then the rest as agreed): Undo for deletes on the other screens (Today log, History, Library, plans, stats). Listed in BACKLOG.
- New p499 (Undo for each Quick list tap and saved-list delete; Needs details at 2.3x text: name not clipped, nothing off screen). Failed on v3.10.1418 for both. Also checked: p278 (known 151px font difference only), p329, p382, p498 and 17 other shopping/cupboard tests.

## v3.10.1418 — Nightly fix: AI prompt no longer mentions ketosis for non-keto users

- The exercise line of the AI prompt (added in v3.10.1380) said "sleep, weight, symptoms or ketosis" for everyone. The word "ketosis" is now added only for a ketogenic user, like the other keto wording. Caught by p156 in the nightly sweep of 18 Nov.
- Four code comments that named him as "Pete" now read "Pete Spence" (p64 checks the app file has no bare name). No visible change.
- Test p329 updated (test only): since v3.10.1410 the shelf buttons wrap under a long name, so the row is name (two lines at most) plus a button row, not under 90px.

## v3.10.1417 — Undo on Shopping and My cupboards

- Pete (17 Nov): the shopping list and My cupboards both need Undo. Only a few actions had one (remove, take off the list, filtered, import, duplicates). Now every action that changes the list or the cupboards takes a snapshot first, and the toast carries **Undo**, in the same style as the existing ones: adding (typed, picked, suggested), quantity, hide, "already have it", move, add a whole aisle, a recipe, a saved list, finishing a shop, "add what you bought", stock level / reorder / use-by / waste, adding a food or non-nutritional item to the cupboards, deleting a shop or a regular. Undo puts the list, the cupboards and the saved lists back exactly as they were, then says "Undone ✓". An action that changes nothing offers no Undo; one tap offers one Undo (an Undo for a recipe removes everything the recipe added).
- Actions that already had their own Undo keep it. A tap on anything else now ends an Undo's hold on the toast, so the answer to your next tap is never swallowed (only background messages are held back).
- Not covered: ticking items in the basket (just tap again), and screens outside Shopping and My cupboards.
- New p498. p382 adjusted for the tap rule. Also checked: 36 neighbouring list, stock, import and new-food tests (all pass).

## v3.10.1416 — Shopping list: one food under two names is one line (recipes and the meal plan)

- Pete (17 Nov): "Asda Frozen Cauliflower" (a cupboard food) and "Cauliflower Frozen (Asda)" (a recipe ingredient) both sat on the list. The list only ever treated the same **name** as the same item, so the same food under two names became two lines. A recipe or the meal plan now treats a name made of exactly the same words (shop names, brackets, sizes and plurals ignored, the same strict rule as Possible duplicates) as the same food: it adds no second line, and a recipe leaves the ingredient off when you hold it in the cupboards under the other name. Names pointing at different shops are kept apart. Anything you type or pick yourself is still always added (the existing "already have this?" question is unchanged).
- Lines already on a list are not touched: tap ✕ on the one you do not want.
- New p497. Also checked: p197, p201, p206, p210, p212, p228, p260, p289, p292, p294, p300, p321, p358, p380, p381, p382, p444, p496.

## v3.10.1415 — Shopping: a tap lower down now gives visible feedback

- Pete (17 Nov): tapping a recipe in Shopping > Recipe (to put the ingredients you are missing on the list) gave no feedback. It did add them, but the only message was a small green line at the top of the pane, out of sight after scrolling a long recipe list. Every message the shopping pane sets now also shows as a toast and the message line is scrolled into view if it is off screen (recipes, saved lists, import, quick list, and the rest). Messages that already toasted are not doubled. New p496 (recipe tap: toast, message in view, ingredients on the list, one held in the cupboards left off). Also checked: p197, p267, p279, p382, p232, p234, p207, p214, p494, p495.

## v3.10.1414 — New-food routes straight under the search box

- Pete (17 Nov): the routes appeared "way down the screen", below the shop chips, hidden shops and recently removed. On My cupboards search, the Add a food screen and the shopping Add box the row (Search online, Try AI, Scan barcode, Read a label, Enter manually) now sits directly under the search box, with any matching foods below it. The Add foods picker already had it under its box. p494 and p495 now check the gap under the box (under 60px) on all of them. Also checked: p267, p225, p207, p253, p255, p259, p197, p382, p214, p279.

## v3.10.1413 — New-food routes sit beside "Enter manually", not in a box of their own

- Pete (17 Nov): the routes were hard to spot in their own boxed panel with a paragraph of text. On all four screens (My cupboards search, Add a food, shopping Add box, Add foods picker) the buttons are now one row: 🔍 Search online, ✨ Try AI, 📷 Scan barcode, 📸 Read a label, ⌨️ Enter manually. No box, no paragraph. The old "Add ... as a new food" rows are gone (Enter manually is that button). The shopping Add box and picker keep a one-line label ("New food, goes to Asda"); the Add box no longer shows the shop name on the manual button.
- Tests updated for the new layout: p225, p253, p255, p259, p267, p494, p495. Also checked: p207, p197, p214, p279, p382.

## v3.10.1412 — New-food routes on the shopping Add box and the Add foods picker

- The shopping Add box ("New food: ...") and the Add foods picker ("Add ... as a new food") now offer Search online, Try AI, Scan barcode and Read a label, like My cupboards (1411) and the import "Create new" (1293). From the Add box the new food also goes on the list; from the picker you come back to the picker. Typing stays as the last resort.
- New p495 (routes for a new name only, none for a known food, saving continues correctly in both). The typed button in the picker keeps its own wrapper, so p253, p255, p259 still find it. Also checked: p197, p267, p279, p382, p494.

## v3.10.1411 — My cupboards: a new food gets the same routes as Log

- Typing a food that is not yet known in My cupboards (the search box, and the Add a food screen) showed only "Add as a new food" (a hand-typed form) and "non-nutritional". It now first offers **Search online, Try AI, Scan barcode, Read a label**, the same routes as Log; each saves to the library only (nothing is logged) and then carries on into the cupboards for that food. Typing is the last resort below. Your library matches were already listed above as you type.
- New p494 (routes shown for a new name only, online and AI open the Log-style panel pre-filled, saving continues into the cupboards, the import-row routes still work). Also checked: p225, p214, p239, p237, p243, p232, p234, p207.
- Not done yet (BACKLOG): the same routes on the shopping Add box "New food" row and the Meal-map / list picker "Add as a new food".

## v3.10.1410 — Play build: the patient guide is not linked; shopping shelf names readable

- In the Google Play build only (`?src=play`), the GBM patient guide is not linked anywhere in the app: the dashboard and welcome buttons, the inline links (set-up text, GKI note) and the tour-card "Source" (shown as plain text). Reason: the guide carries specific cannabinoid doses, which Play's health-content review could read as promoting an unapproved treatment. The web app and the guide itself are unchanged. New p492 (web keeps every link, Play has none, other tour sources stay links).
- Shopping > Add > Non-nutritional shelf: item names were squeezed to one or two letters beside two wide buttons. The row now wraps, so the name gets its own line and Regular / Add sit under it, right-aligned. New p493 (360, 390, 430 px; names fully readable, buttons inside the row). Also checked: p243, p373, p491, p131, p32.

## v3.10.1409 — Ready to be wrapped for Google Play

- `manifest.json`: added an `id` (the same as the start page, so installed copies keep their identity), `lang`, separate "any" and "maskable" icons (they were one icon marked both), new full-bleed maskable icons (`icons/icon-maskable-192.png` and `-512.png`, no transparent corners so Android's round and squircle masks never crop the artwork), dropped the "medical" category (it reads as a medical-device claim to Play), and a plainer description.
- New `android/twa-manifest.json` (package name `uk.co.pspence.maxedhealth`, permanent once on Play; start page `maxhealth.html?src=play`, which hides Premium) and a manual GitHub Actions workflow `.github/workflows/android-wrapper.yml` that builds the Android bundle in the cloud, so no laptop or Android Studio is needed. Without the two signing secrets it makes a TEST build with a throwaway key to prove the pipeline.
- New p491 (manifest identity, icons full-bleed, wrapper settings match the manifest and addresses, package name pinned). Also checked: p131, p482, p485.

## v3.10.1408 — Licence keys: copies stop working, household-friendly, change phone without asking

Pete, 17 Nov: stop keys being copied and used elsewhere, but a household with several licences must be recognised.

- **A copied token no longer works.** Each activation now issues a token bound to the phone it was issued to; the AI Worker accepts it only from that phone. Tokens from before the change keep working until they expire (30 days at most). Worker changes in `licence-worker.js` and `worker.js`: **both must be deployed** (AI Worker first, then the licence Worker). The app is compatible with the old Workers.
- **Households.** Each key is independent and nothing is compared between keys or between internet connections. A key can allow more phones (`max_devices` up to 10 when issued: a household pack). Trials per connection per day went from 3 to 8 so several people on one wifi can each start theirs.
- **Change phone without asking.** Settings, AI Provider, Premium licence has a **Devices** button: the phones on the key (by the name each gave itself), and a button to free one. A full key shows the list with "Replace with this phone". Limited to 3 moves in 30 days so a key cannot be passed round. Long explanation sits behind a "?".
- **Developer view:** new `inspect` action (admin secret + key) shows a key's devices and moves. Keys are still stored only as hashes.
- Not changed: Play build still shows the licence box (see BACKLOG). A phone someone frees keeps working until its token runs out (30 days at most).
- Tests: new `tests/worker/licence_devices.mjs` (26 checks) and p490 (list, free, move a full key to this phone, limit, wrong key, label, Spanish). Also checked: `tests/worker/licence_worker.mjs`, p130, p411, p462, p463 (p370 reports one existing review item, unchanged).

## v3.10.1407 — Water "last added", and back arrows on History and the paste sheets

Pete, 17 Nov: "Buttons missing top left to navigate back via history and copy and paste screen." and "Water, last updated time to avoid double booking."

- **Water:** the card now shows "Last added 10:14 · +250ml" under the total, set by every way water is added (the five buttons, voice, chat, a meal that contains water) and cleared by Reset and at the new day. It shows only for today. Translated in es, de, fr, tr, pt, it, pl and nl.
- **Back arrow:** the round ← at the top left now shows as soon as you have moved from another screen, not only after scrolling down, and it no longer disappears on a screen that has not been scrolled yet (that is why History had none). The Paste meal and Log missed day sheets (both reached from History) have the same round ← at their top left; it does what Cancel does.
- Not done: the other pop-up sheets still have only their bottom Cancel/Close (BACKLOG, about 90 buttons).
- New p489; p81 updated (the arrow used to be pinned as hidden at the top of a screen). Also checked: p416, p462, p463, p360, p449, p450, p419 (one flake at 1400px on the first run, clean on two re-runs).

## v3.10.1406 — Foods from different shops are separate in the rankings

- The Top foods card and the Statistics rankings (e.g. "Top 10 total fat") treated Asda double cream and Tesco double cream as one food, added their totals together and showed the result under whichever name was longer. They are now separate bars. Case, spacing and plurals (Egg / Eggs) still merge.
- The library match is unchanged: it still ignores the shop name, so a logged "Asda Double Cream" still finds your "Tesco Double Cream" library entry. The Meal map food picker also still uses that merged name (changing it would alter saved picks), so it is a candidate for a later look.
- New p488 (fails on the old code, passes now). Also checked: p180, p183, p49, p67, p195.

## v3.10.1405 — Six more help texts translated

- The phone-to-phone share explanation, the meal picker help, the phase-change drift note, the carb-ceiling reference, the holiday-ceiling note and the Ketosis report line now translate in es, de, fr, tr, pt, it, pl and nl (machine-assisted).
- Not translated on purpose: developer/diagnostic log descriptions and the long Manual Entry / CSV template guides (advanced use); they stay in English for now.
- New p487 (all six present in every language, lookup resolves). Also checked: p481.

## v3.10.1404 — Shorter first run

- Someone who arrives from a start link (`?start=...`) already has their goal and condition chosen, so the long medical-condition list is skipped and they go straight to "How do you like to eat?". Everyone else still sees the list. The condition from the link is saved as normal and can be changed in Settings.
- "How do you like to eat?" now opens with one short line; the explanation and the starter-foods detail sit behind the usual "?". Translated in es, de, fr, tr, pt, it, pl and nl (machine-assisted).
- New p486 (link skips the list and still saves the condition; no link keeps the list; both "?" open; Spanish). Also checked: p482, p483, p485, p159, p92, p436, p01, p64.

## v3.10.1403 — Google Play build switch

- When the app is opened with `?src=play` (what the Play wrapper will use as its start address) it remembers that and hides the Premium card, the Ko-fi card, the demo Premium cards and the Premium search entry, because Google wants digital goods through its own billing. Nothing else changes, and the normal app is untouched. Groundwork for PLAY_STORE.md; no Play listing exists yet.
- New p485 (normal build unchanged including the demo Premium cards as a control; Play build hides all four things, remembers itself, search and keyword search can't reach Premium). Also checked: p61, p482.

## v3.10.1402 — The fasting "?" help translates as a whole

- The fasting explanation behind the "?" is now one translated text in es, de, fr, tr, pt, it, pl and nl (machine-assisted), built from the same pieces as the paragraphs on the card so the two never disagree. The card's own paragraphs were already translated.
- Checked the Trends, Today and Settings screens for text shown straight away that should sit behind a "?": the long explanations there are already hidden, nothing to move.
- New p484. Also checked: p474.

## v3.10.1401 — Goal start pages, a QR for each, and a landing page built around the goal

- **Start pages** (`start/`): Lose weight, Keep carbs low, Type 2 diabetes, Build muscle, Just see how I am doing. Each has the person's problem, what it does, a demo persona (Doris, Sam, John, Alex, Karen) that opens the app's demo, an optional video slot, a QR that opens the app set up for that goal, and the install steps. On a phone the QR is replaced by an "Open it on this phone" button.
- The pages are built from `start/pages.json` by `tools/build_start_pages.py`; the QR is drawn with the app's own encoder, so nothing is downloaded. To add a video, put its YouTube link in `pages.json` ("video") and rerun the builder.
- **Landing page** now leads with the goal ("Pick your goal. Be set up in a minute.") and the five starting points instead of the protocol wording; the broken "Why it exists" link now points at docs/why-free.html.
- New p483 (every page's start value and demo persona are real, the QR decodes to the right link, no Premium link, no condition named, local links resolve, no sideways scroll, QR hidden on a phone). Also checked: p482, p126, p61, p62, p64. Known and unchanged: p371 flags the owner's own public story for review, p131 fails to build its split on its own.

## v3.10.1400 — Add to home screen, and start links for the website

- **Add to home screen.** A new button beside Check for updates (Settings, About) and a chip in the welcome box. On Android Chrome it uses the browser's own install prompt; on iPhone and other browsers it shows a two-line how-to for that browser. Hidden once the app is already installed and in demo mode. Translated into es, de, fr, tr, pt, it, pl and nl (machine-assisted). The About search entry also finds "install" and "home screen".
- **Start links.** `maxhealth.html?start=lose` (also `lowcarb`, `t2d`, `muscle`, `simple`) opens the first-run wizard already pointed at that goal, for a brand-new install only. `?demo=doris` (any persona) opens that demo. Both clean themselves out of the address bar; unknown values do nothing. These are what the website's start pages and QR codes use.
- New p482 (button looks like Check for updates, prompt path, iPhone / Android / Spanish how-to, standalone and demo hide it, every start link, junk values, a returning user is never changed, demo link leaves real data alone). Also checked: p01, p146, p119, p476.

## v3.10.1399 — Carb-ceiling offset and exercise energy help translate; five stale tests fixed

- The "going over your carb ceiling" exercise-offset help and the exercise energy (MET) help are whole sentences in es, de, fr, tr, pt, it, pl and nl (machine-assisted).
- Tests only: p64 (a bare "Pete" in a code comment, now "Pete Spence"), p99 (the Losing weight first-run pack is exempt from the packs index and symptom count), p199 (the shared card control is 11px since v3.10.1367), p285 (it measured the Log clear while that box was hidden). p404 is not hung, it takes 15 to 25 minutes because every click rebuilds its flow; it now prints progress. Its import-review scenario passed (135 clicks, 0 findings).
- New p481. Also checked: p64, p99, p199, p285.

## v3.10.1398 — Tableware, phone-to-phone QR and export help translate

- Four long help texts (tableware sizes, Share by QR, Export, why some rows are not QR) are now whole sentences in es, de, fr, tr, pt, it, pl and nl (machine-assisted).
- New p480. Also checked: p479, p476.

## v3.10.1397 — Profile focus line, shopping list line and manual body fat label translate

- Three more whole-sentence texts are now in es, de, fr, tr, pt, it, pl and nl (machine-assisted): the Profile "27 starter packs" line, the shopping-list description and the manual body fat label.
- New p479. Also checked: p476, p470, p424.

## v3.10.1396 — "What each feature sends to the AI" and the layout/packs/voice help translate

- Each paragraph of those two help texts is now a whole sentence in es, de, fr, tr, pt, it, pl and nl (machine-assisted). The layout help lost its italic fragments and was cut by about a quarter (same meaning); the AI-use help is unchanged in English.
- New p478. Also checked: p406, p467, p424, p328.

## v3.10.1395 — Foods in Compare Metrics and the AI daily-limit messages translate

- The Foods group in Compare Metrics (its explanation, search box, empty messages, the "days with and without" comparison and its notes) and the daily-limit and "no key added" messages are now in es, de, fr, tr, pt, it, pl and nl (machine-assisted). The comparison line is built from one translated sentence instead of bold fragments; English reads the same apart from no longer bolding the two averages.
- New p477. Also checked: p439, p387, p51, p424.

## v3.10.1394 — Translation sweep: eight more long help texts

- Sharing choices, "Pause when idle", the data-backup warning, the restore note, Lab Results help, the Daily Steps baseline explanation and its Easy/Moderate/Hard levels, and the export save/send help are now in es, de, fr, tr, pt, it, pl and nl (machine-assisted, not native-checked).
- New p476. Also checked: p470, p424.

## v3.10.1393 — Fasting threshold hint translated

- The "Right now: anything under N kcal is ignored…" line and its medication addition, from v3.10.1392's code change, now have their translations (es, de, fr, tr, pt, it, pl, nl; machine-assisted). p474 extended.

## v3.10.1392 — Generated report lines translate; a mixed-language slip from v3.10.1386 fixed

- **Fix:** the Move "?" text under "What your own days suggest" (v3.10.1386) joined a translated first sentence to an English second one, so Spanish showed both. Both parts now translate.
- The Move finding line itself ("After walk & hike days, next-day HRV averaged...") is built from translated pieces; the long wording with day counts is unchanged for the AI context.
- When-you-eat counts and "biggest meal", the weekend sleep line, "moving the way you want ✓" and the fasting threshold hint translate, in es, de, fr, tr, pt, it, pl and nl (machine-assisted).
- New p475. Also checked: p177, p198, p467, p474, p391.

## v3.10.1391 — Fasting card: the live lines translate

- "since your last meal at…", "goal…", "goal reached", "Fasting day", "No meal logged for a few days" and the "Your usual (…)" line (including the period wording and the biggest-meal sentence) are built from translated pieces instead of one English string, in es, de, fr, tr, pt, it, pl and nl (machine-assisted). English is unchanged.
- New p474 (English unchanged, Spanish has no English fragments). Also checked: p391, p455, p63, p70, p215.

## v3.10.1390 — Activity level, auto-switch and device-order help: shorter and translated

- Four long "?" texts (activity level, auto-switch days, device order, device order save/manage) cut to about half the length, same meaning, and translated into es, de, fr, tr, pt, it, pl and nl (machine-assisted). The generic "Consecutive days outside..." wording is now plain English about days in a row.
- New p473. Also checked: p406, p10, p04.

## v3.10.1389 — Carb counting method note: shorter, and translated

- The "Carb counting method" note was a long paragraph with bold fragments, so it never translated. It is now one short line plus a four-sentence "?" with no markup, in es, de, fr, tr, pt, it, pl and nl (machine-assisted). Wording is simpler; the meaning is the same (Net subtracts polyols, fibre is not subtracted, only today's check is reliable).
- p406's pinned text updated. New p472. Also checked: p470.

## v3.10.1388 — Suggested Targets: "Why these figures might differ" translated

- The explanation was built from pieces split by emphasis tags, so it never translated. The tags are gone and each sentence is now whole; seven sentences (including the condition-specific ones) are in es, de, fr, tr, pt, it, pl and nl. Machine-assisted; not native-checked.
- New p471 renders it in Spanish. Also checked: p470, p424, p431.

## v3.10.1387 — Translation sweep: 12 long help and condition paragraphs

- The diabetes carb-ceiling note, the "condition and goal" set-up text, starter-library note, two fasting explanations, the steps total explanation, recipe servings, library editing, exercise-credit gap, sex/age/height uses and the activity-level history help are now in es, de, fr, tr, pt, it, pl and nl. Machine-assisted; not native-checked.
- Still English by design: debug/diagnostic help. Still to do: sentences built from fragments (suggested-targets note, carb method, device order help, activity-level help) and the dynamic fasting/sleep lines.
- New p470. Also checked: p469, p424, p467.

## v3.10.1386 — Move: less text

- Pete (12 Nov): "Lots of text" on Move. "What your own days suggest" now shows only the strongest finding, in one short line without the day counts (they sit behind the "?"). The AI context still gets up to three. The heaviest-set note and the "nothing stands out yet" explanation are one short line each with the rest behind a "?".
- Translated in all eight languages. Also checked: p467, p177, p176, p198.

## v3.10.1385 — Translation sweep: 49 more sentences in all eight languages

- A Spanish scan of Today, History, Settings, Move and the import screens found whole help paragraphs, tooltips and labels still in English. 49 of them (what-would-it-earn, the AI hint lines, Patterns note, report intro, GBM research note, tips note, history-format help, polyols note, weather help, water target, storage warning, backup note, CSV/import steps, paste-meal text, cupboards, group-check note, coach buttons and more) are now in es, de, fr, tr, pt, it, pl and nl. Machine-assisted; not checked by native speakers.
- Formulas, debug text and technical wording stay in English on purpose. Still to do: sentences built from fragments (AI-use list, layout help, add-device steps) and the dynamic fasting/sleep report lines.
- New p469 (all 49 present in every language; lookup resolves in Spanish). Also checked: p424, p406, p467, p466.

## v3.10.1384 — Move body composition chart: one shared scale, and how much of a loss was muscle

- **Pete (12 Nov): the chart looked far worse than it was.** Each line (muscle, fat) used to be stretched to fill the box on its own, so a 2.7 kg change in 68 kg of muscle looked like a cliff. All lines now share one kg axis and are drawn as change from where the range started, with a dashed zero line and a dashed weight line, so you can see at a glance that weight fell furthest and how the parts compare.
- **"Muscle was about N% of the weight lost"** appears when weight has fallen by a kilo or more and muscle with it, with a caption that says the lines share one scale.
- Translated in all eight languages. p468 extended (3 lines and a zero line, shared scale, the muscle share, Spanish). Also checked: p46, p323.

## v3.10.1383 — Move body composition: the change over a range uses averages, and shows weight too

- **Fixed a misleading figure.** The line under the Move body-composition chart ("Muscle -3.2kg, Fat -5.0kg" over a range) was the last single smart-scale reading minus the first single reading. Those estimates swing by half a kilo or more with hydration and timing, so one high first reading and one low last reading could show a loss that was not there. It is now the average of the last readings minus the average of the first ones (up to a week's worth at each end), and it says so ("averages at each end"). The headline verdict above it already used weekly averages.
- **Weight change added** beside muscle and fat on the same line, so the three can be checked against each other (muscle, fat and bone should add up to weight).
- Translated in all eight languages. New test p468 (a stable body with one high first and one low last reading shows about nothing; a real steady 3 kg loss still shows; weight and the averages note are there). Also checked: p46, p323, p424, p467.

## v3.10.1382 — Nine more three-line hints cut to two

- Cut to two lines, the rest behind the standard "?" (or simply shorter): the kg display note (the stones and pounds tip is behind the ?), the requirements note on the macro split (health-professional line behind the ?), medication with fat or food on Fasting (a short "never delay a dose" stays visible; the example is behind the ?), the update check, the demo card (how to exit is behind the ?), Finished days on Missing data, History coverage, the Move association note, and the body-composition empty text.
- Left as they are on purpose: the share summary (it is the list of what is shared, so it stays in view) and the step-tier line (a one-line definition).
- Translated in all eight languages (machine-assisted). New test p467 (each visible line two lines or fewer at 390px, each ? shows and hides, the safety line stays visible, Spanish). Also checked: p406, p424, p72, p383, p466, p374, p61.

## v3.10.1381 — Timing suggestions: source on view, "summaries, not medical advice" line

- Each timing suggestion now shows its **Source** link on the card itself (it was behind the "?" only), and a standing line under the block says: *Summaries by MaxedHealth of the linked sources. Not medical advice. Check with your care team.* The help text on the block and on the Settings tile now says the summaries and evidence labels are ours, not a doctor's. Wording stays "studies found", never "you should".
- Translated in all eight languages (machine-assisted). p466 extended (source link on every suggestion, the standing line, both help texts). Also checked: p406, p383, p424, p461, p72, p92.

## v3.10.1380 — Timing suggestions (rule-based, evidence-labelled) in the When you eat card

- **New: Timing suggestions** under the When you eat card on Reports. It is off until you switch it on in **Settings > Timing suggestions**, where you also pick which goals or conditions apply (Losing weight, Building muscle, Glioblastoma, Cluster headache) and can type what your care team has told you. Each suggestion is a short line with a **Proven / Early Stage / Speculative** chip, your own figure from your logs where there is one, and a **?** holding the plain-English detail, the source and the date the rule was last reviewed. They are suggestions, never targets. Nothing is sent anywhere and nothing is added to a share.
- **Rules (nine):** protein while you lose weight; a short eating window (keep protein up, lean mass fell a little in the trials); optional protein before bed (building muscle); protect muscle with protein, 12 to 16 hour overnight fasts at least twice a week, a prolonged fast shown as a conversation for your oncologist only (never a suggestion), and a falling-weight caution (GBM, from the patient guide); alcohol during an active bout and a headache and sleep diary (cluster headache; no meal-timing rule was found, so none is given).
- **Conflicts and care team:** if two switched-on layers disagree (for example Losing weight against the GBM weight caution) both are shown with the reason. Typing a topic your care team has covered (protein, fasting, alcohol, sleep, weight) hides matching suggestions and says how many are hidden.
- **AI timing coach** gets the layers and the care-team note in its prompt. **Backups** carry the settings. **Demo personas** show it working (Doris, Maria and Tom each get their own layer) and leave your real settings alone on exit.
- **Translated (eight languages, machine-assisted):** all nine rules (title, one line, detail, reason) and the lines that carry your figures.
- Tests: new p466 (off by default; Settings tile controls match Fasting; each layer; own figures; conflicts; care-team filter; fast-over-24h never suggested; reload; backup; share empty; AI prompt; demo personas and restore). Also checked: p383, p461, p406, p405, p72, p119, p92, p01, p424.

## v3.10.1379 — Losing weight start hides Treatment on Reports; shorter intro lines; Sun note and undo toasts translated

- **Reports topic row:** a chip no longer shows when every card under it is hidden, and it comes back when you show one again (the chip you are standing on never vanishes). The **Losing weight** start now also hides the Treatment card on Reports (it already hid Symptoms and Treatment on Today), so a dieter no longer sees a Treatment chip. Test p464.
- **Three explainer lines shortened to two** (Weight vs Protocol, Patterns & routine, the photo-meal check). The other three-line texts on Settings and Import (hints and explanations, 12 of them) are left, listed in BACKLOG.
- **Translated (eight languages, machine-assisted):** the Sun theme note (with the sunrise and sunset times filled in, and the polar-day wording) and the Statistics "deleted" and "put back in the Library" toasts. Test p465 (Spanish and German, English unchanged).
- Also checked: p92, p158, p457, p383, p461, p71, p460, p453, p452, p454, p424, p406, p136, p140, p405, p01.

## v3.10.1378 — One style for pop-up Close, Cancel and Back

Pete's standard: a control that does the same job looks and acts the same.

- Pop-up **Close**, **Cancel** and **← Back** were in about seven different styles (grey, outlined, solid green, text-only, different sizes and wordings). Every one in a pop-up is now the same grey button (`.modal-btn.cancel`; a full-width closer adds `.mh-pop-close`): categories, duplicates scan, weight trend, fibre history, audit, shopping duplicates, tags, starter and focus sheets, Premium, carer preview, saved prompts, recipe picker, library portion, voice, restore confirm, report wizard, manual entry, supplement edit, missed day, statistics builder and more (34 buttons). "Close (review the rest later)" is just Close; Back steps read "← Back".
- The Tags pop-up saves as you go, so its bottom button says **Save** instead of Done.
- Left alone on purpose: the small in-place editors (log/history/library edit, routine list, strength add, research digest, cook timer) and the Ruler's own toolbar, which are compact inline controls rather than pop-ups.
- Test p463 (new): every Back/Cancel/Close button in the source is the one style apart from the frozen list above; opened pop-ups show the same colour, corner and height. Checked: p459, p449, p450, p53, p338, p52, p405, p125, p132, p270, p27, p358, p386, p61, p76.

## v3.10.1377 — Feedback form for "Something confused me"; no Paste button to press

Pete, 12 Nov: use the feedback form we already have; the Paste button is not needed because the Paste Meal screen fills itself.

- **Something confused me** now has "Send through the feedback form": it opens the same GitHub feedback form as Settings, already filled in (screen, app version, what was ticked, their words; nothing from the log). Share and Copy stay for people without a GitHub account.
- **Paste Meal:** the "📋 Paste from clipboard" button is gone. The sheet reads the copied meal on opening. The button only appears again if that automatic read did not work (browser blocked it, unsupported, or the clipboard is not a copied meal line).
- Translated in the eight language packs (machine-assisted). Test p459 extended.

## v3.10.1376 — Two more Reports merges

Pete, 12 Nov: yes to the other merge suggestions.

- **Fasting & when you eat** (Reports): the Fasting report and the When you eat report are one card with two parts, the same way Sleep & Ketosis already works. One title, one fold, one ▲ ▼ 👁. Each part still shows only when it has data; the card shows when either does.
- **Insights & what moves what** (Reports): "What seems to move what" (Early Stage) is now a part of the Insights card instead of a stand-alone card. This also gives it the fold and hide that the stand-alone card never had.
- Saved layouts keep working: an order or hidden list saved with the old separate "rpt-wheneat" key is carried over in the same sequence with that key dropped. Search finds the merged cards by their old words.
- Left alone: Compare Two Periods + Weight vs Protocol (a weaker fit).
- Translated in the eight language packs (machine-assisted). New test p461; p343, p383, p384, p63, p181 re-run.

## v3.10.1375 — Patterns and Your routine are one tile

Pete, 12 Nov: someone looking at patterns would also want their routine; the two go hand in hand.

- **🔍 Patterns & routine** (Trends): "🧭 Your usual" (meal times, sleep, steps, HRV against your own history) now sits at the top of the Patterns tile, with early warnings and what-goes-with-what beneath it. One title, one ▲ ▼ 👁, one fold, one Filter entry, one search entry (find it by "routine" or "patterns"). The separate Your routine card is gone.
- Your usual is still Premium-sourced (the phone's local server), so a free user sees the Patterns half as before; a Premium user or a demo persona sees both halves. Nothing about where the numbers come from changed.
- Saved layouts keep working: an order or hidden list saved with the old separate "trends-routine" key is carried over in the same sequence with that key dropped (the tile takes the Patterns tile's place and hidden state).
- **Also fixed (found while checking this):** the ▲ ▼ 👁 on Trends, Reports, Settings and Import card titles ran right to left (👁 ▼ ▲) because of a leftover CSS reversal; they now read ▲ ▼ 👁 like every other card. New test p460 checks it on all four screens.
- Translated in the eight language packs (machine-assisted). Tests p136 and p140 rewritten for the merged tile.

## v3.10.1374 — "Something confused me"

Pete, 12 Nov: a note somewhere easy to reach, so a new user's feedback reaches you without them having to explain it.

- **🤔 Something confused me** at the bottom of Today (beside How it works) and under Settings → About; found by search ("confused", "feedback"). It opens a small sheet: the screen and app version, five things to tick (didn't understand, couldn't find something, did something unexpected, a number looked wrong, too much on the screen) and a box for their own words. **Share** (the phone's share sheet) or **Copy**; Close or tapping outside closes it.
- Private by design: nothing is sent by the app. The text holds only the screen, the app version, what they ticked and typed; nothing from their log or profile. The shared text stays in English whatever the app language, because it goes to the person who gave them the app.
- Translated in the eight language packs (machine-assisted). User guide has a Q&A.
- Test hygiene: p451, p455, p458 and p459 were asking for the Today sub-tab as "dashboard" (the real key is "dash"), so some of their checks never saw the Dashboard. Fixed; the audits were redone with it showing.

## v3.10.1373 — A "Losing weight" start option

Pete, 12 Nov: dieters should not see Symptoms and Treatment at all.

- The first-run "What would you like to start with?" screen has a fourth choice, **⚖️ Losing weight**: food, weight, water and your plan; no symptom or treatment lists; the Symptoms, Treatment, Day mode, Ketosis, Macro ratio, Goal check and Fasting cards and the advanced Trends cards tucked away (all one tap away under Filter, nothing lost).
- Someone who picked "Lose" as their goal with no condition is pre-selected into it; a brain-tumour user is still pre-selected into Brain, everyone else into Keep it simple. It is also in "Change my focus"'s offline list.
- New files: starter_packs/losing_weight_start.json (first-run only, not in the Library list). Translated in the eight language packs (machine-assisted).
- Not changed: the Reports topic row still shows a "Treatment" jump chip.

## v3.10.1372 — Weight vs Protocol knows your goal

Pete, 12 Nov: shouldn't weight v protocol have gain, loss and maintain, or the activity scale?

- Found: the tile coloured any weight loss yellow (a warning), whatever the goal, so someone losing weight on purpose saw their progress flagged. The "total change" colour now follows the goal: green when moving the way you want (down for Lose, up for Gain, steady for Maintain), yellow when moving against it.
- The tile now says your goal and activity level in one line ("Your goal: Losing weight · Activity: Lightly active · moving the way you want ✓").
- Not changed: the weight-range check, the by-period list, the date range.

## v3.10.1371 — Weight-loss calorie suggestion has a floor

Pete, 12 Nov: Jill and her friends are starting a diet, so the app was checked as a brand-new general user.

- Found: the loss suggestion was always "maintenance minus 500". A small woman (52 kg, 160 cm) was offered 1,162 kcal, below her resting needs. Now the suggestion never goes below 1,200 kcal (women) or 1,500 kcal (men), and never above maintenance. When the floor applies, set-up says so ("raised to the lowest we suggest without medical advice").
- Same helper in the set-up wizard, the Settings suggested-targets calculator and the goal switcher, so they cannot disagree. A target you have typed or confirmed is never rewritten.
- Not changed: gain/maintain; the historical-phase and projection maths; "Keep it simple" is already the gentler start for someone who is not tracking a condition.

## v3.10.1370 — Set-up screen: the own-key buttons no longer say "paid"

Pete, 12 Nov: a friend of Jill's saw "paid" on the AI choices during set-up and panicked.

- The two buttons beside "Shared account (free)" now read "Own Claude key (optional)" and "Own OpenAI key (optional)". The text above them still says plainly that the shared account is free and that an own key is billed by the AI provider, so nothing is hidden, but the word "paid" is no longer sitting three times on the first screen.
- Translated in the eight language packs (machine-assisted). p436 updated to the new labels.

## v3.10.1369 — Fasting card: its text sits behind the "?"

Pete, 12 Nov: "Text everywhere!" (Fasting and Fibre cards open, with paragraphs showing).

- **Fasting card:** the "your usual" line, its range picker and the condition note (Proven / Early stage) were outside the details block, so they showed even with the "?" closed. They are inside it now; closed, the card is just the title, time and bar. One tap on "?" shows the lot, a second hides it, and it stays as left after reload.
- Checked in the demo persona: no other Today, Move, Supplements, Log, Trends, Statistics or Reports screen shows a block of explanatory text longer than about three lines with the "?" closed (the one long block found is a Patterns result, not an explainer).
- Not changed: if you had already tapped "?" open on a card, it stays open until you tap it again.

## v3.10.1368 — Deletes ask first AND can be undone

Pete, 12 Nov: keep both "are you sure" and Undo, in the appropriate places.

- **Statistics:** Delete asks "are you sure" again (Keep / Delete) and, once confirmed, shows Undo for 8 seconds. Delete on the shelf (Library) does the same. This replaces the 3.10.1367 behaviour (Undo only).
- **One generic Undo for deleting things you made:** after you confirm, the app notices exactly which stored values the delete changed and Undo puts those back (8 seconds). Now on: a History day, a History entry, a food in the Library, a recipe, a supplement, an activity, a Today log entry, Clear today, a treatment and its sessions, a symptom, a lab panel, a workout, a routine, a report profile, a saved question, a saved AI prompt, a research digest, a shopping list, a library category, and the shopping "My usuals" ✕ (that one with Undo only, being a light remove). Items that already had their own Undo (shopping list ✕, cupboards, import, CSV) are unchanged.
- **An Undo is no longer replaced by a passing message:** the "Library saved to disk" toast that arrives a moment after a Library delete used to wipe the Undo from the screen. A plain toast now waits while an Undo is on offer; warnings and errors still show.
- Bulk and reset actions (Clear all, Reset layout, Redo setup, Restore backup) keep "are you sure" only, as before.
- Tests: p454 (confirm, Keep, delete, Undo puts it back exactly: day, entry, food, log entry, recipe), p452 (Statistics), p364 (destructive crawl).

## v3.10.1367 — One back arrow, one ✕, one card control; Sun theme; Statistics shelf

Pete, 12 Nov: "Check for occurrences of X to close or delete", "a left facing arrow to go back is needed top left for uniformity", "the up and down buttons only half showing ... make them all slightly smaller", "what if you just wanted to not display it, but keep it?", "Delete is a bit misleading", "follow system theme ... should switch in time with sunset and sunrise".

- **Shopping:** every shopping screen except the list now has a round ← at the top left (same look as the floating ← back button). It goes one step back, to the same place the bottom Back/Cancel/Done goes. The stock-item screen (which saves as you go) now ends with **Save** instead of **Back** (a brand-new item shows Cancel). Test p449.
- **One ✕:** the app had two glyphs (✕ and ×), 13 sizes (11 to 22px) and boxed and plain styles. There are now two: `.mh-x` (inline remove / clear / dismiss, 16px, 28px tap) and `.mh-x-close` (round, 36px, closes a whole screen). 75 controls changed, including the search-box clear and the shop-pill ✕. Test p450.
- **One ▲ ▼ 👁 control:** the same order (up, down, hide), size (11px, 26px tap) and colour on Today, Move, Trends, Library, Shopping, Statistics and every injected card. Trends and the generated cards showed the order backwards (👁 ▼ ▲); the Library eye was in front of the arrows; the weather card sat in a different size; the weight card's controls overlapped its TARGET label (the card now has room above). Two old CSS rules that forced 14px and 34px on these controls were removed. Test p451.
- **Scroll arrows ↑ ↓:** small round buttons (26px), fully on screen, in the same two places on every screen (they were 20px edge tabs, half cut off). They stay clear of the right-hand figures (p419).
- **Statistics:** each card has **📚 Put back in Library** (takes it off the list, keeps it, in a "Taken off my statistics" shelf at the top of the Library with ↩ Put back and 🗑 Delete) and **🗑 Delete**, which is now a real delete with no confirm box and an **Undo** toast for 8 seconds (same on the shelf). The shelf is its own key (`mh_stats_shelf`), so it is in every backup. A shelved statistic is un-pinned from Today and from shares. Test p452.
- **Sun theme (new, 4th swatch after Auto):** Light from sunrise, Dark from sunset, switching while the app is open. Sunrise and sunset are worked out on the phone (NOAA equation) from the weather location; with none set it uses 07:00 and 19:00 and says so under the swatches. Polar day and night are handled. A custom accent is kept. Test p453 (known sunrise/sunset values for London and Sydney, polar, the clock crossing sunset).
- Languages: 11 new keys in all eight packs (Sun, Put back, shelf, scroll tips), machine-assisted. The Sun explanation line and the undo toasts stay English for now.
- Not done: the Back/Cancel/Close buttons on pop-ups and the remaining screens (about 90 hand-built buttons) still use their own wording; the full audit is in BACKLOG. Demo personas have no sample data for the Sun theme (a setting, not data).
- Checked: p449 to p453 (new), p207, p250, p283, p297, p180, p419, p301, p81 and the click-everything crawls p362, p364, p404, p417 (see the release note for results).

## v3.10.1366 — The shopping screens speak the other eight languages

- New: translations (es, de, fr, tr, pt, it, pl, nl) for the whole Shopping tab. Before this, almost none of it was translated. 191 phrases plus 9 timing words per language: both panes (My list, My cupboards), the stock list and its rules, recipes, My usuals, Quick list, Saved lists, Other phone, CSV import, the food picker, and all four Import screens (a receipt, an order, starting my cupboards, a list) through reading, review, the Add result, the "already added" warning and Undo. Hover tips, search boxes and the "e.g. 125 g" hints are translated too (26 more per language). Sentences with numbers use the {1} {2} patterns, so "3 in my cupboards", "4 lines read, 4 ticked" and "Add 4 items to my cupboards" work for any number. Added by `tools/lang_add_shop_sweep_a.py` to `_e.py` (only adds missing keys, appends to each file). Machine-assisted wording, not native-speaker checked, same as the other packs.
- Changed: use-by and eat-by dates on the cupboards screens (for example "use by Tue, 9 Feb") now follow the app language. They were always English before, whatever language was chosen. Display only; nothing reads them back.
- Not done, listed so it is not forgotten: "Bought at: <shop>", "Save <shop> (n)" and "My usuals (<shop>)" stay English, because the shop name is part of the same piece of text and the translator can only translate whole pieces or number patterns (fixing it means putting the shop name in its own element). Shop and food names are your data and stay as typed. A toast "Library saved to disk (3 items)" is outside the shopping screens and still English.
- New: p448 (`tests/personas/p448_translations_shop_sweep.py`) walks both panes, eight views and the four Import kinds in English and all eight languages with sample data and a pasted order. Every phrase the collector found untranslated (`p448_phrases.json`, 196) must no longer show in English unless that language really uses the same word, hover tips and hints must have a translation, and after the same imports the stock and the Kept in / Bought at values must be identical to the English run (the translation only changes the text people read, not the values behind it). Looked at in rendered screenshots (German stock pane, Turkish receipt review, Polish stock list) before release.
- Checked: p448; the new language packs parse (8 of 8). Not run: the full sweep (it runs overnight).

## v3.10.1365 — Overnight test triage (comment and tests only, nothing changes in the app)

- A code comment said "Pete" on its own; it now says "Pete Spence" (p64_full_name).
- p400 and p219 were out of date against deliberate 10 Nov changes, not app bugs: p400 expected unticked import rows to stay waiting after a partial add (v3.10.1350 now leaves them out, with Undo as the way back; the test now checks that and the Undo restores the list); p219 added import rows that are only a closest guess (v3.10.1347 holds those until Use this) and pasted the same order twice (v3.10.1353 treats that as a repeat until Add it again). Both tests now do what a person does. All three pass.
- Open question for Pete: after v3.10.1350, ticking only the non-food lines and pressing Add leaves the other lines out (with Undo), where his 5 Nov request (v3.10.1296) kept them waiting. The newer rule is in place; say if the first press should keep them waiting and only a second press finish.

## v3.10.1364 — Translations for the My cupboards move menu and the receipt "already added" card

- Nine strings now translated in all eight languages: "Move to another device" and "Turn off" under My cupboards, the three choices that open under Move (Phone to phone (QR), Send stock and list, Receive stock and list), and the receipt "already added" card ("Nothing to add", "Mark all as already added (adds nothing)", "Add it again anyway", "Go to My cupboards"). Machine-assisted wording, not native-speaker checked, same as the other packs. Added by tools/lang_add_cupboard_moves.py (append only).
- Known gap, found while doing this: most of the shopping list, My cupboards, receipt import, Use by and plan wording has no translation in any pack yet (only a handful of lines do). See BACKLOG.
- Test: p447 (the real My cupboards card in all eight languages plus English unchanged; the receipt strings through the screen translator).

## v3.10.1363 — Weather card: back to the short readout, the detail behind the "?"

- **The weather card shows the headline, the hour-by-hour icon strip and the green "Best time left" line, and nothing else, until you tap the "?".** (Pete, 10 Nov: "like it used to be, the hourly icon strip and best time to train, with the detailed 7 day forecast and text advice behind the ?".) Tapping the "?" opens, in order: the text advice (heat, rain, UV), the suggested effort, the water-target line, the detailed seven days, then the explanation of the rules. Not right? Adjust, Refresh, Change place and Remove stay under the readout.
- The seven days are always open inside the "?" (the separate "Next 7 days" toggle is gone, and its remembered open/shut setting is no longer used). The "?" explanation text was reworded to match.
- Test: p446 (default readout is headline, strip, Best time and nothing else; the "?" opens the advice, effort, water line, week and explanation below the strip; the strip does not move; closes again; light and dark screenshots); p428 (week) updated; p443 and the other weather tests re-run.

## v3.10.1362

- **My cupboards: fewer, clearer buttons (Pete, 10 Nov).** The "＋ Add a food" tile is gone (Add foods and the search box already do it). "📋 Check the cupboards" shows only while some foods need details (it used to go back to the same screen when none did). "🔍 Possible duplicates" shows only when there are pairs. The three transfer links are one "📲 Move to another device" that opens Phone to phone (QR), Send stock and list, Receive stock and list. User guide updated.
- Tests: new p445; p221, p382 updated; p207, p214, p225, p237, p239, p278, p282, p283, p338, p342 pass. The new link text is not translated (the old transfer links were not either).

## v3.10.1361

- **Past use-by names are tappable (Pete, 10 Nov).** On the "Past use-by" line in My cupboards, tap a food's name to open it and check or correct its amount and use-by date (most just need stock adding or the date checking), alongside the existing "bin it" and "others ate it". Same dotted-underline style as the Use soon names. Test: p434 (1c, 1d).

## v3.10.1360

- **Clearing "needs details" no longer demands where it goes (Pete, 10 Nov).** A food already in your cupboards is complete once its amount, reorder level and serving are filled in, and it leaves the list then. "Where does it go?" now says "optional, it is already in your cupboards" for those (still required for a food that is not in your cupboards yet). The serving box no longer says "if known" (it is required); it shows "e.g. 30". Tests: p278 rewritten; p237, p251, p272, p273, p275, p276, p279, p312 pass.
- Still to do from Pete's request: review every button on My cupboards and the shopping list for relevance.

## v3.10.1359

- **"Where does it go?" no longer says "required" after you have chosen (Pete, 10 Nov).** In Add foods (Needs details / No amount yet) a row could show Shelves highlighted but still say "required" in red after the page redrew. The label now reads "✓ in your cupboards" (or on your list / both) whenever a choice is made. Test: p278.

## v3.10.1358

- **A receipt that is all added now says so and gets out of the way (Pete, 10 Nov).** The diagnostic showed the app did remember all 65 lines, but it still listed every line as "Added", which looked like nothing had cleared. When every line of a repeated receipt was added before, the review now shows just "Nothing to add. All N lines are already in your cupboards" with **Go to My cupboards** and "Add it again anyway". Test: p444 (37-38).

## v3.10.1357

- **Import review diagnostic (Pete, 10 Nov).** Settings, Advanced Tools, "Copy selected diagnostics" now has an "Import review" source: the review on screen line by line (state, tick, added before, matched from) plus the log of past imports (date, count, whether line names were remembered). Paste it in a chat if a line refuses to clear. The "Mark all as already added" button stays as the way out for a stuck receipt.
- Test: p444 (36).

## v3.10.1356

- **Clearer wording on the mark-all button (Pete, 10 Nov).** It now reads "✓ Mark all as already added (adds nothing)" so nobody fears it imports again, and its message says how to undo it (tick "Add it again anyway"). Test: p444.

## v3.10.1355

- **"✓ I added all of these already" (Pete, 10 Nov).** A receipt imported before v1354 has no remembered line names, so it could not clear itself. Its warning box now has this button: it marks every line as Added, empties the review, changes nothing in your cupboards, and remembers the lines for next time.
- Test: p444 extended (33-35); p226, p218 pass.

## v3.10.1354

- **A repeated receipt now remembers which lines were added (Pete, 10 Nov).** The import log used to keep only the receipt fingerprint and a count, so pasting the same list again showed every line as new and nothing cleared. It now keeps the line names too: when the same receipt is loaded again, lines already added are marked Added and unticked, with a message saying when. "Add it again anyway" puts them back. Receipts imported before this version have no line names, so for those use "✓ Add only what is not in my cupboards yet".
- Test: p444 extended; p218 now uses the repeat-anyway tick; p226, p232, p234, p236, p214, p225, p409, p240, p407 pass.

## v3.10.1353

- **Import survives a trip to the camera (Pete, 10 Nov).** Scanning a barcode or taking a label photo can make Android reload the app, which dropped you on the plain shopping list with the import apparently gone (it was saved as a draft, but you had to find Import and the right purpose to get it back). The shopping list now shows "📥 Carry on with your import (N of M lines still to do)" at the top whenever a saved import exists, one tap back to where you were. This is the likely cause of "it puts me back on the list"; not seen happening on a real phone yet.
- **Repeat receipt, one tap.** The "You added this on ..." warning has "✓ Add only what is not in my cupboards yet": it ticks just the lines with nothing in the cupboards, leaves the rest unticked and lets the import go ahead, so nothing is counted twice.
- Test: p444 extended (reload then Carry on; repeat receipt one tap); p218, p220, p226, p232, p234, p236, p214, p225 pass. Carry-on wording is not translated yet.

## v3.10.1352

- **Import: the "you added this already" block no longer traps a part-added import, and is no longer hidden (Pete, 10 Nov).** If some lines of an import are already in your cupboards, carrying on with the rest is not a repeat, so it goes ahead. A genuinely repeated import (same receipt as one added before, nothing yet added from this go) is still stopped, because it would count everything twice, but the message now scrolls the warning box at the top into view and shows as a notice, instead of sitting out of sight at the top. To add a repeated receipt anyway, tick "Add it again" in that box, and untick the lines already added the first time.
- Test: p444 extended (part-added import carries on past the guard); p218, p220, p226, p232, p234, p236, p214 pass.

## v3.10.1351

- **Import: add as you go (Pete, 10 Nov).** Each ready row has "＋ Add this one" and each section header has "Add ticked": they move into the cupboards at once, the row collapses to a one-line "Added", and the screen stays where it is, so you are not carried to the next row or scrolling back and forth. Settling a row with Match or Use this no longer moves the screen at all. The big Add at the bottom still works, and still finishes the import. Rows held for a closest guess need Use this first. One Undo covers a section add.
- Test: p444 extended (Add this one, Add ticked, stays on the review); p218, p220, p226, p230, p232, p234, p236, p214, p225 pass. Seen rendered in the dark theme; the section header button and light theme not seen rendered.

## v3.10.1350

- **An import can now be finished when only unticked lines are left (Pete, 10 Nov).** Once every line you wanted was added, the button said "Finish" but pressing it only said "Nothing is ticked, N still waiting" because unticked lines (like a banana loaf cake you did not want) kept the import open, and Start again threw you back to the paste screen. Now Finish leaves the unticked lines out, says how many, and takes you to My cupboards. The button reads "Finish: leave the rest out" while some are left. Ticked lines still waiting (no amount, or a guess to check) keep it open as before.
- Test: p444 extended (finish from the same press, and from a second press); p218, p220, p226, p232, p234, p236, p214, p225 pass.

## v3.10.1349

- **Non-food lines no longer hold the import open (Pete, 10 Nov).** A ticked non-nutritional row (shampoo, toilet roll) is never held back for a "closest food guess", so Add puts it in the cupboards and it leaves the review with the rest; it is not counted as needing a check. Also, a generic non-food line on your shopping list ("Shampoo") now comes off when you add what you bought ("TRESemmé Rich Moisture Shampoo"): every word of the list line has to be in the bought name, and only non-food list lines are touched.
- Test: p444 extended (non-food guess not held, list line removed); p218, p220, p226, p232, p234, p236, p214, p225, p230 pass.

## v3.10.1348

- **Working down an import:** settling a row (Use this, Match, or Create new returning) now moves the screen to the next row that still needs you, flashing it, so you do not scroll back each time. Finishing the import (nothing left waiting) now lands you on **My cupboards**, where the new stock is, instead of the shopping list. Rows still waiting keep you on the review.
- Not reproduced: Pete's report of being dropped on the shopping list "Add to the list" screen after altering a row. Match, Use this, amount, kind, tick and the Create new return all stay on the review in the tests; asked which control he used.
- Test: p444 extended (focus moves to the next row, finishing goes to My cupboards); p218, p220, p226, p232, p234, p214, p225 pass.

## v3.10.1347

- **Import Add now does what is sure and takes you to what is not (Pete, 10 Nov).** Pressing "Add N items to my cupboards" adds every row that is a sure match or a new food, holds back rows marked "Check this: closest guess", then scrolls to the first row that needs you and flashes it, with a notice saying how many are held. A new "✓ Use this" button next to "Match…" accepts the closest guess in one tap; Match picks another. Rows already added stay locked, so pressing again never counts them twice. Before, guesses were added unchecked.
- Test: p444 extended (guess held back, screen on that row, Use this lets it in); p218 updated for the held-back guesses; p213, p214, p220, p223, p225-p236 pass. Dynamic message text is not translated yet.

## v3.10.1346

- **Import "Add N items to my cupboards" now tells you what happened where you are.** When some rows were left waiting, a row was skipped (no amount) or it had been added already, the app stays on the review and its message sat at the top of the screen, out of sight from the button at the bottom, so it looked as if nothing happened (Pete, 10 Nov, 65-item receipt). The message is now scrolled into view and shown as a notice. Rows already added stay locked, so pressing again never counts them twice.
- Test: p444 (partial add shows the message in view, second press adds nothing twice); p234, p232, p236, p226, p220, p218 pass.

## v3.10.1345

- **90 more strings translated** into Spanish, German, French, Turkish, Portuguese, Italian, Polish and Dutch: short labels and buttons (Add to library, Log lab panel, Go to date, Voice add...), hints, the carer-share "what is shown" lists and a few explanations. Machine translations, like the rest. Debug, formula and mixed text-with-data lines stay in English by design.
- Test: p111 and p133 (language packs, placeholders, switching); the placeholder check covers the new entries.

## v3.10.1344

- **Weather card: the "?" explanation opens at the full width of the card.** It used to open inside the narrow title cell beside the show/hide and reorder controls, so the paragraph wrapped into a half-width column (Pete, 10 Nov screenshot). The "?" stays beside the title and the explanation now sits under the header row, like the other cards.
- Test: p443 (width, position, closes again, light and dark screenshots); the other weather tests (p31, p36, p37, p427, p428, p182) pass.

## v3.10.1343

- **Foods in Compare Metrics now travel with the exports:** the copied data summary, the full report package and anything sent to the AI from Compare Metrics include the food lines (grams a day or times had), and the "days with and without" note with its "not a cause" caution when it is showing. Nothing new is shared by default: this is only what is on your own chart, and only when you export or send it.
- Test: p442; p439, p51, p387 pass.

## v3.10.1342

- **Translations:** 50 more strings in es, de, fr, tr, pt, it, pl and nl: the help paragraphs for fibre, fasting, steps baseline, symptoms, treatment sessions, treatment-provider reports, phone-to-phone QR sharing, the missing-days list and the recipe and voice-to-library screens, plus screen labels. Whole sentences only; fragments split around bold or link text are left English until their markup is restructured. Machine-translated; native-speaker review still wanted. Script: tools/lang_add_sweep_g.py.
- Tests: p195, p111, p133, p139, p193, p424 pass.

## v3.10.1341

- **Translations:** 42 more user-facing strings now in es, de, fr, tr, pt, it, pl and nl (first-run choices, exercise and weight prompts, the shopping-import note, report wording, add-food form labels, the inactivity pause message). Machine-translated; native-speaker review still wanted. Script: tools/lang_add_sweep_f.py.
- **Still English:** a fresh scan of the static screen text finds about 148 more candidates (many are Formulas reference, debug logs and diagnostics, which stay English by design; the rest are long help paragraphs) listed in BACKLOG.
- Tests: p195, p111, p133, p139, p193, p424 pass.

## v3.10.1340

- **System health: the "Overlapping sleep sessions" warning no longer comes back for a night you have already settled** (Pete, 10 Nov: "I've fixed the conflict, but the warning won't go"). The phone launcher logs that overlap again on every sync because it cannot see what you decided, so Dismiss only held until the next sync. System health now skips those log lines for any night you have settled in the app (the same record that stops the sleep card coming back); other nights and other warnings still show. Needs the server restart that the update does.
- **Test:** p441 (settled night hidden, another night still shown, other warnings untouched); p138, p15, p137 pass.

## v3.10.1339

Fixes for the four nightly-sweep failures on v3.10.1338.

- **Spanish (and every language) weight-trend line:** "→ Weight stable (14d) ▾" and the "↑ 0.05kg/day avg (7d) ▾" lines were left in English whenever the range was not 14 days or the tap-to-change marker was present (the failure only showed when the data landed on the "stable" branch, so it came and went). The translator now ignores a trailing " ▾" and the keys take any range label. The range label itself (7d, 30d) is still shown as typed.
- **User guide, "On a PC":** no longer names Termux (public docs must not).
- **Two bare "Pete" in code comments** now say Pete Spence (p64).
- **Tests:** nine tests pointed at /home/claude/maxhealth by absolute path, so a sweep from another checkout tested the wrong files (that is why p420 reported 13 findings last night). They now find the repo from their own location. p193 now checks the trend lines directly, so it no longer depends on the data.

## v3.10.1338

- **Compare Metrics is now findable in search** (label "Compare Metrics (Trends)", with keywords such as foods, overlay, days with, days without); the Compare Metrics button on Trends has an id so the search lands on it.
- **Translations:** the v3.10.1334 first-run AI wording (shared account is the free option, own keys are paid) is now in es, de, fr, tr, pt, it, pl and nl (machine-translated, native-speaker review still wanted). The daily-limit message and the "no key added" hint are runtime strings and are still English.
- **Fixed:** the carb drill-down showed "Adherence rate NaN%" (and could print "null%" advice) when there were no days of data; it now shows a dash. Found by the press-everything run around the new Foods state.
- **Test:** p440 (search finds Compare Metrics and lands on it; empty carb drill-down). p404 (press every control, two levels deep, destructive ones in the demo persona) now has a Compare Metrics with Foods state.

## v3.10.1337

- **New: individual foods and food categories as lines in Compare Metrics** (Pete, 9 Nov). A new **Foods** group (between Exercise and Lab Results) lists the foods and categories you pick; **Search your logged foods** or tap a quick pick (your most-logged foods and categories). Each is a line like any other: grams a day where you logged grams, otherwise how many times you had it; 0 on a logged day without it, a gap on a day with no meals logged. Respects the date range and Include today. Remove with the ✕ (picks are remembered on this device).
- **Days with and without:** with another line ticked, a short note compares its average on the days you had the food against the days you did not (needs 4 of each; worded as a pattern to test, not a cause). Nothing is guessed: amounts come only from your logs.
- **Test:** p439 (set up, grams vs times, gap and zero days, category, comparison, date range, reload, remove, neighbouring groups; light and dark screenshots). p51 and p387 (other Compare Metrics tests) pass.
- **Not done yet (in BACKLOG):** Settings/search-list entry, demo-persona sample data, translations of the new strings, tour clip, AI/report/clinician-share inclusion (opt-in).

## v3.10.1336

- **Fixed: a false "protein may not be scaled / looks like per-100g" warning on correct barcode figures** (Pete, 9 Nov: whey scanned "directly from the barcode", 80g protein per 100g, 25g = 101kcal, 20g P, was flagged and the suggested Apply would have turned it into 25kcal, 5g P, which is wrong). The check assumed anything over 50g protein per 100g at a small amount was unscaled. It now never second-guesses figures that came from a barcode scan, a label, your library, a manual pick or a per-100g base, and skips protein powders and similar by name (whey, casein, isolate, collagen, jerky and so on). A genuinely unscaled AI figure (e.g. chicken at 40g with per-100g numbers) is still flagged with its Apply.
- **Why it matters:** this check was added in v3.10.1328 together with the Apply button; a wrong suggestion plus a one-tap Apply is worse than no suggestion. It also explains Pete's "slightly confused?" (the totals above the warning were right, the warning was not).
- **Test:** p438 (barcode base, library, per-100g flag, manual pick and a whey named by AI are all left alone; unscaled AI chicken is still flagged). p431, p437, p429 and the barcode test p38 pass; p437 now uses an unscaled chicken as its sample.

## v3.10.1335

- **Fixed: the suggested-fix box in the meal preview was unreadable on a phone** (Pete, 9 Nov, screenshot: "Format issue"). The text ran one word per line and the Apply button stretched across it. Cause: the shared button class is full width, and it was squeezing the text to nothing. Apply is now its own size beside the text, and the text is a normal line. The box was built in v3.10.1328 and its test (p431) only checked behaviour, not shape.
- **Test:** p437 checks the box shape at phone width (text at least 150px, Apply not stretched, not overlapping, box not tall), with one and two suggestions, dark and light screenshots viewed; it fails on the old layout. Neighbours p431 and p429 pass.

## v3.10.1334

- **First-run AI step now says plainly that the shared account is the free one** (Pete, 9 Nov: "make it obvious that the AI API is the one to choose to keep it free", then: "She saw the paid for and panicked"). The notice says "This is the free option: no key, no card, nothing to pay", the line under it says to leave Shared account selected to keep it free, and the choices read "Shared account (free)", "Claude (own key, paid)", "OpenAI (own key, paid)". Own keys are described honestly as billed by the provider, and only suggested if you hit the cap.
- **The daily-limit message no longer says "which Pete Spence pays for directly" or calls an API key "free"** (that wording was the likely source of the scare, and a key is not free). It now says the shared account is free but capped, resets tomorrow, and that an own key is billed by your AI provider.
- **Test:** p436 (wording, labels, no scary phrases left, own key shows the key box, Start Tracking still finishes; dark and light screenshots checked). p01 passes.
- **Not done:** the new wording is English only until translated (the old onboarding paragraph had translations); Settings → AI Provider wording already says "billed to you" and was not changed.

## v3.10.1333

- **Library search and filters are always open and pinned** (Pete, 9 Nov: library search "sticky and non hideable ... it always needs to be open"). The search box, All items / Ingredients only / Recipes only, sort and category filters sat inside the Food Library card, so hiding that card took the search away, and they scrolled off the top of a long list. They now sit in their own box at the top of the Library, outside every hideable section, and stay pinned while the list scrolls under them. Section reorder leaves them on top.
- **Test:** p435 (not inside the Food Library card, still there with that card hidden, pinned after scrolling 900px, filter and typed search work from the pinned box, reorder keeps it on top; dark theme screenshot checked). Neighbours p101, p103, p11, p301, p98 pass.
- **Not checked:** the light theme and a real phone.

## v3.10.1332

- **New: "Others ate" on Use soon and Past use-by** (Pete, 9 Nov: "no way to delete expired portions that other people ate"). A 👪 button on each Use soon food and an "others ate it" link on the Past use-by line take an amount off stock without counting it as your meal or as waste. The box starts with the full amount; change it if only some was eaten. Undo puts it back. "Bin it" now also starts with the full amount filled in.
- **Test:** p434 walks it (part, undo, all of an expired food, no waste note, no meal logged, removing another cupboard food leaves you on the same screen). p404 now flags a remove/clear control that moves you to another screen.
- **Not fixed yet:** removing a cupboard food once opened the Next meal idea picker with a Use soon food in the "Use up" box; could not reproduce it, so the cause is still open.

## v3.10.1331

- **New: an anonymous count of how many copies of the app are in use** (Pete, 8 Nov: "I wanted to see if anyone has actually started using the free site"). The Worker's AI figures cannot answer that, because the app keeps everything on the phone and only AI features touch the Worker. Now, once a day, each install sends the Worker its random device code (the one the AI starter allowance already uses) and the app version, and nothing else: no health data, no name, no IP address kept. The Worker keeps one small record per code (first day seen, last day seen, version) that expires after about a year.
  - The app side is a GET to `/ping`, once a day, 6 seconds after opening; not in demo mode, not offline; a failure is retried next open. A GET on purpose: an older deployed Worker answers 405, which the app treats as done, so nothing breaks if the Worker is not updated yet.
  - **To read the numbers** (after deploying the new worker.js): `POST /admin/usage` with the `X-MH-Admin` header (same secret as /admin/limits). It returns installs ever seen, active today / 7 days / 30 days, new in 7 / 30 days, and a version breakdown. Your own phones and Jill's are counted, and reinstalling or clearing site data makes a new install, so figures can run a little high.
  - Privacy wording added to docs/legal.html (Privacy Policy, the AI proxy paragraph).
  - Not included, a decision for Pete: a Settings switch to turn the ping off. The legal wording says exactly what is sent; a switch would be a new Settings control and so need the full new-feature checklist.
- Worker test `tests/worker/worker_ping.mjs` (stored fields, no IP, no second write in a day, junk codes ignored, totals, admin locked, KV failure silent) and p433 (one GET a day carrying only the device code and version, new day pings again, demo never pings, failure retried, older Worker's 405 harmless) pass. p127, p125, p130, p194 and the existing `worker_allowance.mjs` pass (p125 failed once with a browser-closed error and passed on an immediate rerun). Full sweep not run (overnight). Not checked: a live deploy; light theme (no visible change).
- Found while looking at the Worker's figures, not changed: Gemini returned 5xx on 23 of 58 calls over three weeks. The Worker already retries a 503 up to twice, and each retry is its own request on Cloudflare's chart, so the 23 may be a handful of busy moments rather than 40% of answers failing. That is inference; the real status codes are not in the chart.

## v3.10.1330

- **Fixed: the Sleep chart's new weekly/monthly heading ("EACH WEEK, AVERAGE NIGHT") was left in English in the other languages.** Found by the full sweep (p195, Spanish whole-app check). Added it, "EACH MONTH, AVERAGE NIGHT", and the range labels "Last 7 days", "Last 12 months", "Custom dates" and "Next 7 days" in the eight languages (`tools/lang_add_ranges.py`; machine-assisted wording like the other packs). Other new range wording is still English.
- **Full sweep of v3.10.1329 (8 Nov, run on request): 427 passed, 1 failed (p195, the above), now fixed.** p404 took 1240 s and p417 passed within their raised limits. The overnight p95 failure did not recur after its waits were changed to wait for the request and result (`tests/personas/p95_...`).
- p195, p165, p424 and p432 pass after the fix.

## v3.10.1329

- **Date ranges, step 2: the rest of the fixed periods now use the standard range control** (Pete, 8 Nov). Each starts on the period it always used, so nothing shifts under you; the choice is remembered per card, and choosing the usual period again clears it.
  - **Weight trend** under the weight tile (was the last 14 weigh-ins, "14d"): tap the line (it now ends ▾) to open a small sheet with the range control. The average per day, "target in ~N days", the label and the intention preview all follow it. Today's live weight counts when the range reaches today.
  - **Fasting "Your usual"** (was the newest 30 logged days): range control under the line; with too few timed days in the range it says so (3 needed, N so far) instead of vanishing, so the control is never lost.
  - **Used up or binned** on My cupboards (was 30 days): range control under the line. The record is now kept for 400 days (was 30) so any range up to 12 months has something to show.
  - **Missing Data & Coverage** (was 14 days): range control; the local server accepts up to 1100 days (was 60).
  - **Activity credit balance** (was a "Window: N days" number box, default 14): the number box is gone; it is the standard control.
  - **Goal check banner** (was "your last ~2 weeks"): says "over the last 14 days" (or whatever you chose) and has the control inside it. Once you have chosen your own period it stays as a quiet line ("nothing to flag over the last 12 months") so the control is never lost behind an empty result.
  - **Sleep report chart** (was the newest 28 nights): up to 28 nights show one column each; a longer range shows one column per week (per month beyond 60 weeks), each the average night, so the chart covers the whole range.
- Deliberately left as they are, because they are not a view of your data: the weight-phase auto-switch rule (its own days setting), the 7-day link expiry and the share-link data limits, safety-net and undo windows (24 hours, 7 days of the change log), and what is sent to the AI (it follows the range you choose in Reports, or says "last 30 days" in its own words). The weekly summary message (7 days) and "this week vs last week" are weekly by definition.
- p432 walks all seven (start period, change it, remembered, reload-safe for the data it needs, text and chart follow); p391 updated on purpose (the Fasting line now says "not enough" rather than disappearing, and counts calendar days). p430, p57, p59, p181, p188, p191, p217, p315, p328, p343, p196, p199, p202, p406, p36, p313 pass. Full sweep not run (overnight). Not checked: light theme; translations of the new wording; the user guide.

## v3.10.1328

- **Meal preview: when the app knows what is wrong, it now says what would be right, and one tap makes it so.** (Pete, 8 Nov: "if you know what's wrong, you should know what's right", and nothing said that agreeing means the change gets made.) Two flags have a known answer, so they now name it and offer an **Apply** button in a box that says "If you agree, tap Apply and the figures change. Nothing changes until you do; if you disagree, leave it or use ✏ to edit."
  - *Pure fat (cream, oil, butter) with far too little fat for the amount:* shows the expected fat and the kcal that follows ("expect roughly 50g. If that is right, kcal becomes 470"); Apply sets just those two.
  - *Per-100g figures sitting against a small amount ("protein may not be scaled to 40g"):* shows the 40g figures; Apply scales every figure to that amount.
- The other flags (protein low for the calories, fat in plain vegetables, 0g fat in meat, an unusual portion size) have no known right answer, so they still say "check" and the app does not invent one; a figure only changes with your tap. The "impossible macros" flag already states the minimum weight those figures would need.
- p431 (both suggestions, nothing changes before Apply, Apply changes only what was named, the box disappears once applied, no box when nothing is flagged) passes; p105, p33, p366, p429, p406 pass. Full sweep not run (overnight). Not checked: a live AI answer in the preview; light theme; translations of the new box text.

## v3.10.1327

- **Fixed: false red "impossible" warnings for amounts written as a count with the weight in brackets.** (Pete, 8 Nov, phone screenshot: "5 slices of bacon, 2 sausage and scrambled eggs".) The sanity checks read the first number in the amount, so "5 slices (175g)" counted as 5 g and "2 (90g)" as 2 g, and 74.4 g of protein, fat and carbs was called impossible in a 5 g food. They now read the weight the way it is written ("175", "175g", "1.5kg", "5 slices (175g)", "2 (90g)"); an amount with no weight at all (just "2 eggs") skips the weight-based alarms instead of guessing. A genuinely impossible one (74 g of macros in a real 5 g food) is still flagged. The same misreading also fed the oil/butter fat-floor checks; fixed together.
- **Date ranges, step 1: one standard range control for small cards and sheets** (Pete, 8 Nov: replace anything fixed to 7 or 3 days or similar with the date range). Same list as Statistics plus 14 days: Last 7 / 14 / 30 / 90 days, Last 12 months, All time, Custom dates. The choice is remembered per card and each card starts on the period it always used, so nothing shifts under you. Days are counted including today.
- **First card on it: the Fibre history sheet** (was fixed at the last 14 days). Past a month it shows weekly averages, with the average above still per day.
- Audit found the rest (next releases, in this order): Fasting "your usual" (30 logged days), the weight trend under the weight tile (14 weigh-ins, "14d"), "Used up or binned" (30 days), the missing-days check (14 days, also the server). The Sleep report's 28 nights is a chart-width cap inside the Reports range, not a period; it will show weekly bars when the range is long.
- p429 (amounts and the alarms, including the still-impossible cases) and p430 (fibre sheet: starts on 14, 7/30/90/All/Custom, weekly rows when long, remembered after reopening and reload, custom dates) pass; p196, p203, p366, p199, p406 pass. Full sweep not run (overnight). Not checked: the live meal preview with a real AI answer; light theme; translations of the new range labels.

## v3.10.1326

- **Weather: "Next 7 days" for planning ahead, tucked away.** (Pete, 8 Nov.) Under the weather card there is one line, "📅 Next 7 days ▸". Tap it to open a row for each of the next seven days: day, icon, the **feels-like high** in bold, the high/low in brackets, rain chance (only when 40%+), 💨 wind or gust (only when it is too windy), and the best comfortable stretch for outdoor exercise (🟢 12:00-18:00) or why not (🟡 windy / no easy window). It uses the same comfort rules as today's best time (one shared rule in the code), from the same free forecast call (now eight days, no extra request). It stays open or shut wherever you leave it, including after a reload. The weather card's "?" explains it. Today's own window, strip and tips are unchanged; "Not right? Adjust" only affects today.
- A saved forecast from before this update refreshes itself once; with no internet and no saved week the line simply isn't there.
- p428 (closed by default, open/shut and stays through redraw and reload, seven rows, calm / windy / hot days, old cache, no week data) passes with a rendered screenshot (dark). p427, p37, p31, p36, p35, p182, p199, p202, p406 pass. Full sweep not run (overnight).
- Not done: light-theme screenshot; translations of the new strings and help sentence; user guide line; a tour clip.

## v3.10.1325

- **Best time for outdoor exercise now avoids strong wind as well as heat, rain and UV.** (Pete, 8 Nov.) The weather card's green "Best time left" stretch needs wind of 20 mph or less and gusts of 35 mph or less on top of feels-like 27° or under, rain chance under 40% and UV 5 or under. The window now also says how windy it gets ("wind up to 8 mph"); windy hours in the strip show a 💨 with the strongest gust or wind speed (mph); when no stretch is suitable the message says if wind is part of the reason, and the "coolest hour" suggestion skips very gusty hours. Wind comes from the same free Open-Meteo forecast (two extra fields, mph, no extra request). A forecast saved before this update refreshes itself once. Your "Not right? Adjust" still wins for heat and rain; wind is always the forecast's.
- Help "?" on the weather card and the Formulas & Technical Reference line updated.
- p427 (wind aware window, markers, gust-only evening, old cache refresh, rendered screenshot) passes; p37, p31, p36, p35, p182, p199, p202, p406 pass. Full sweep not run (overnight).
- Not done: tomorrow's best time (the card only looks at today, as before); wind thresholds are fixed, not a setting; translations of the new help sentence and strings; a tour clip.

## v3.10.1324

- **Fixed: a plan for late last night (e.g. double cream and whey at 23:50) with "Trust my plan" ticked was not logged the next morning.** On the first open of a new day the app checked your plans a moment before it moved yesterday into History; with the day not there yet, it parked the plan for good ("could not find the day") although the day arrived straight after, and auto-log never looked at it again. Now the check waits for yesterday to be in History, runs again straight after the day change, and a plan already parked that way is retried once its day is in History (so a plan stuck on a phone right now frees itself on the update). Plans for a day with no History entry at all are still kept, as in v3.10.1214.
- p426 reproduces it (3 failures before, none after) and walks both the fresh case and the already-parked case. p313, p105, p149, p171, p215, p288, p113, p18 pass. Full sweep not run (overnight).

## v3.10.1323

- Changed: in History, a day's Water line and Weight line are now tappable (✏ shows they are). Tapping opens the existing "Edit day totals" form scrolled to and focused on that box, so the checks, the change summary and saving are the ones already there. Water was already editable inside Edit day totals; this makes it direct.
- Added: a "💧 + Water" link in the day's footer, only on days with no water recorded, so a missed day can be filled in. Setting water to 0 clears it again.
- Editing water or weight does not touch that day's calories, macros or meal log.
- Translations for the new link and the two tooltips in the eight languages (`tools/lang_add_history_edit.py`).
- p425 walks it at phone and PC width (tap, save, reload, + Water add and clear, weight line, Edit day totals still works, light/dark screenshots). Neighbours p306, p307, p316, p175, p181, p23, p406, p424, p165, p114 pass. Full sweep not run (overnight).
- Not done: a tour clip; user guide line for this.

## v3.10.1322

- Added: translations (es, de, fr, tr, pt, it, pl, nl) for 25 strings from the PC and recent work: the carer-share "share more or less" line and its four steps (naming the buttons the way each pack does), the CSV undo button with its day count, the "imported" pop-up and the Undo label, the four undo result messages, the sleep-minutes line, "Phone only" and its two explanations, the "local server running" banners, "Local server not reachable" and "Saved locally, but the local server couldn't be reached", the storage-full and photo/camera notes, and the "your data stays on your device" row. Added by `tools/lang_add_pc_share.py` (only adds missing keys; keeps each file's existing layout).
- Machine-assisted wording like the other packs, not checked by a native speaker; the German uses du, French vous, as the packs do.
- p424 checks eight languages: share hint and steps, undo button (1 and many days), pop-up and Undo, the four result messages, English unchanged. p165 and p114 pass. The pack version bump makes phones fetch the new files.
- Not done: the carer's page (carer.html) is English only; the "Phone only" notes, data-stays-on-device row and the storage/save toasts were added to the packs but not looked at rendered; about 90 other recent strings (long help paragraphs from earlier days) are still English and listed in BACKLOG.

## v3.10.1321

- New: sharing more or less with a carer or clinician is spelled out. Under the "What this link shows" summary on Settings, Carer & Clinician, a line "Want to share more or less? Tick or untick above, then make a new link." with a "?" that gives the four steps (tick, Generate, Preview, send yourself) and says a link keeps what you ticked when you made it and lasts 7 days. Defaults unchanged (totals, weight, exercise, sleep on; time of day, meals, treatment sessions, supplements off).
- New: the carer's page now says what it does not show: "Not shown on this page: ... Ask the person if you need more." The link carries only the keys of the items that are off (no data); an older link with no list shows "Some details may not be shown on this page. Ask the person if you need more." Nothing shows when everything is on.
- User guide: step-by-step "To share more or less" under Choosing what a carer or clinician sees.
- p423 (new) walks it: hint and "?", the off list in the link follows the ticks, the carer page note for default / one item on / everything on / an older link, no food names or other data in the list. p386 now ignores that new line when checking the page carries no extras. p398, p392, p178, p26, p126, p64 pass. Looked at the card (light) and the carer page (dark) rendered at 390 wide; card in dark and the carer page in light not looked at.
- Not done: translations for the new text; no tour clip; the "Pete's call" on whether weight, exercise and sleep should start off is answered by keeping them on, with your standing "nothing shared by default" rule read as "nothing leaves until you make and send a link".

## v3.10.1320

- New: undo for a CSV upload made while the server is running (the phone). The same "↩ Undo the last upload (N days)" button and toast now work there too. At upload the server records each saved day's "before" (its manual entry, the combined.csv values of just the fields the upload set, and who owned those fields) in `data/csv_upload_undo.json`, kept 24 hours. New `POST /undo-manual-bulk` puts back only what is still exactly as the upload left it: a day whose manual value was changed since is left alone and counted; days the upload created are removed; field attribution goes back so a later device sync is free to set the value again. Refused with a clear message while a sync is running. Safety copies of combined.csv, manual_entry.json and field_sources.json go to `data/backup/undo/` before every undo. The app's own history and stored CSV are put back for the same days the server undid.
- Uploads over 200 days (several chunks) are one undo. Recording the undo can never make an upload fail.
- p422 runs a real server on a temporary copy with invented data: upload A, upload B over one day and adding one, undo B (manual entries, combined.csv, attribution, history, safety copy, record cleared), changed-since left alone, undo with nothing to undo refused (404). p12, p421, p414, p406, p418, p420 pass.
- Not seen: a real phone (Termux, Health Connect and the real folders); the undo is not in the backup file; no tour clip; translations for the button text. Undoing right after an upload relies on the pipeline having finished (the button stays usable, the server says if it hasn't).

## v3.10.1319

- New: "↩ Undo the last upload (N days)" under the CSV template buttons on Manual Entry, plus an Undo on the "imported" toast (15 seconds), for a CSV saved into the browser (a PC or the cloud page, no server). It puts each uploaded day back as it was before, in the history and in the stored CSV; days that were new are removed. A day you edited after the upload is left alone and the message says how many were left. Kept 24 hours, then the button goes. Same button class as its neighbours; looked at in light and dark.
- Fixed (found while building it): a no-server CSV upload overwrote the browser's stored combined.csv with only the uploaded rows, so earlier days dropped out of the stored copy (and so out of the backup and AI context). The stored copy now keeps every day (probe: two uploads kept 2 of 3 days before, 3 of 3 now). The in-app history itself was never affected.
- p421 walks it: upload, undo, upload twice with an overlapping day, undo the second, edited-since, reload, second undo, button class, both themes. p414, p406, p418, p420 pass.
- Not done: undo for a server-mode upload (needs a server-side snapshot and a restore from the pipeline's backup; design to agree first); the undo is not in the backup file; no user-guide section exists for the CSV template so none was added; no tour clip; translations for the new button text.

## v3.10.1318

- Changed: the "Filling in many days at once?" help (CSV template) now says sleep columns are in minutes, not hours (7h 30m is 450), closing the open item from 1310.
- p406 (help wrapping) and p414 (CSV round trip) pass. Not done: translations for the changed help text (falls back to English); the CSV bulk undo is still open.

## v3.10.1317

- Fixed: on a phone the up scroll tab could still sit over the "▾ hide" hint at the right end of a card header (p419 on Today, 400 wide, scrolled to y1400). The scroll tabs are now 20px wide instead of 28px. p419 passes; p416 and p418 pass; the tab was looked at in a rendered crop at 400 wide, not in dark theme or on a real phone.
- Not done: the up/down tabs are narrower to tap; say if that is too small.

## v3.10.1316

- Fixed: phone-leaning wording on a PC (Pete's list, 6 Nov). Messages now say "local server", "this device" or "the app" instead of "phone server", "phone storage" and "teach the phone": the server health check, the "still waiting" toast, the Downloads lookup, the save-failed messages, the storage-full hint, the camera-tilt hint and the "photo stays on your device" line. The "Local server found" banner says "computer" on a PC and no longer points to a home screen shortcut; the cloud-mode banner drops "in Termux" on a PC (both unchanged on Android).
- p420 checks the PC and Android banner wording and that the old phrases are gone from the app. Its banner check evaluates the same template text rather than the live banner, so the banner was not seen rendered. Neighbouring tests p412, p413, p415, p416, p418 pass. p419 reports one overlap (400 wide, Today, scrolled to y1400: the up button over a "▾ hide" label); it fails the same way on 1315 without this change, so it is not caused by 1316 and is logged in BACKLOG.
- Not done: translations for the changed strings (they fall back to English; three translated strings were left unchanged on purpose), the remaining Termux help text that is already phone-only, the full sweep (runs overnight).

## v3.10.1315

- Fixed: the floating up / down scroll buttons covered the right-hand end of values on Trends, Today and Log on a phone (Pete's screenshot: "4h45m" and the Deep figure cut off). They are now slim tabs on the screen edge, 28px wide, so they no longer sit over any text. Same position vertically, same arrows and colours; the Library keeps its own pair (p301 unchanged).
- p419 checks no visible text sits under either button at 400 and 1280 wide on Trends, Today and Log, scrolled two depths, and that the up button still returns to the top. It fails on 1314 (text under the buttons on Today and Log). p81, p232, p301, p416 re-run alongside.
- Not done: Distance 0.4 km against 10,683 steps still looks low; waiting on what the watch itself shows.

## v3.10.1314

- Fixed: with the back arrow now clickable (1312) it sat on top of the "MA" of the logo on a phone (Pete's screenshot, 6 Nov). While the arrow shows, the logo moves 52px right and moves back when it hides. p416 now also fails if the arrow overlaps the logo.
- Seen but not changed: the floating up/down scroll buttons cover the right-hand end of values on the Trends cards (e.g. the sleep figures); and Distance 0.4 km beside 10,683 steps looks low, which may be what Health Connect sent.

## v3.10.1313

- New: "Where it works" on the story page (docs/story.html): a percentage of the free app's 25 everyday features that work on Android, a PC browser and an iPhone (limits count half), with a per-feature table underneath. Generated by `tools/works_on.py --write` from one list, so the numbers and the table cannot drift. Premium rows are listed separately and say "coming soon", no link.
- The iPhone column comes from what the app needs against what Safari offers (live barcode and QR reading need Chrome; notifications need iOS 16.4+ on the Home Screen). It has NOT been tested on a real iPhone; the page says so.
- The story page also says Premium (coming soon) saves about 2.5 minutes a day, roughly 15 hours a year (5 daily steps at an estimated 30 seconds each), labelled as an estimate. Pete said go with these figures and he will confirm them later.
- The user guide (section 00) carries the same percentages in one line, linked to the story page table, written by the same script.
- Fixed two lint failures: "Termux" reworded to "local server tools" in the user guide (p126), and a bare name in a code comment (p64).
- Not done: real-iPhone check of the limits; p371 still reports the owner's own public story as a review item (unchanged, for Pete to confirm).

## v3.10.1312

- Fixed: the top-left back arrow (the ← that appears after you scroll down, to return to the previous screen) could not be clicked on a PC window under about 1000px wide, nor on a phone. The page header (layer 100) sat on top of it (layer 60) and took the click. The arrow is now above the header (layer 110); modals still sit above it.
- p416 checks the arrow is the top element and a real click returns to the previous screen at 400, 900, 1000 and 1440 wide; it fails on 1311 at 400 and 900. p417 is a mouse-only click-everything walk on a PC window (1000 and 1440 wide, demo persona): every visible control on 13 screens must be uncovered, and about 400 safe controls were clicked with no page errors. Controls that delete, clear, reset, restore, send or change language are listed but not clicked.
- p417 also has a destructive mode (`DESTRUCTIVE=1`, demo persona only): about 405 clicks including delete, clear, reset and remove, no covered controls, no page errors. p418 runs the 1305-1312 changes with the network cut (PC wording, Import list, phone-only notes, CSV upload and sleep minutes, reload, back arrow): no findings; p27, p43, p165, p361, p414 re-run alongside, all clean. Tests only, no app change.
- Not done: p417 stops at a 520-second cap, so not every control on every screen is clicked; destructive controls are only checked for being covered.

## v3.10.1311

- Fixed: on a PC browser the Data screen still said "phone" in a few places ("Check the phone's daily backups", "saves one to the phone's server each day", the push-to-server button and the restore note). They now say "computer" / "the server" on a PC and keep "phone" on a phone. New helper `mhDeviceWord()`; text is set at load and when the Import cards are redrawn.
- p415 checks a PC user agent shows no "phone" in those four places, an Android one keeps it, and the helper returns the right word. p25, p409, p412, p413 re-run alongside.
- Not done: other phone-leaning wording elsewhere (Termux help, "Local server found" banner) is still to be reviewed; phone-to-phone transfer text correctly says phone.

## v3.10.1310

- New: the "Upload filled CSV" on Data, Manual Entry now works with no server (a PC browser or the cloud page). Before, it only talked to the server and failed there with nothing saved; a single manual entry already worked. The days are saved into this browser the same way a single entry is, merged by date, and the result line says "Stored in this browser (no server here)".
- Fixed: round trip. The template holds sleep in hours but an exported combined.csv holds minutes, so re-uploading an export would have multiplied sleep by 60. A sleep figure over 24 is now taken as minutes (no night is over 24 hours), so the export goes back in unchanged. Exported file, template and upload now share the same column names.
- p414 checks a filled template with ISO and UK dates, hours and minutes, a blank row and a bad date; the exported file re-uploading unchanged; and a reload. p414 fails on the previous version. p12 (500-row upload on the server), p59 re-run alongside.
- Not done: there is no one-tap "undo this upload" for a bulk upload (a single day can be cleared in Manual Entry); the help text does not yet mention that sleep may be in minutes.

## v3.10.1309

- New: "Phone only" notes on a PC browser. Three places that only make sense on an Android phone show a yellow "Phone only" line with a "?" saying why, on a PC only: Settings, Pipeline & Health Connect Log; Data, Run a device by hand (Advanced, the Termux commands); and Settings, About, Health Connect sync. Phones, tablets and touch screens do not see the notes (a PC is a non-Android, non-iOS browser without a coarse pointer).
- Changed: the "add this page to your Home Screen" tip no longer appears on a PC.
- p413 checks the notes show with a working "?" on a PC, stay hidden on an Android phone and on a touch screen at desktop size, the card open/close is unchanged, and the Home Screen tip. p406, p408 and p412 re-run alongside (p406 failed once on a Spanish-language timing check, then passed twice, with and without this change).
- Not done: the notes are English only for now; camera and barcode features are left as they are (best effort on a PC), as agreed.

## v3.10.1308

- Fixed: the "Your data lives in browser storage" notice on Settings, Data. On a PC or any non-local host the app rewrote its heading and deleted the "?" text, so tapping "?" did nothing. The heading and text now stay as they are.
- Changed: that notice names the real backup route (tick "Full app backup" under Settings, Data, Export; it used to say "Export All Data on the Import tab" and "Full App State"), says the data is on this computer or phone, and says that on a PC keeping the computer secure and the backup file safe is down to you. The "tick at least one item" message and the user guide use the same name. Not translated yet (the notice had no translation before).
- p412 checks the wording, that the "?" opens, and that the Full app backup tick box exists; p59, p408, p409 and p410 re-run alongside.

## v3.10.1307

- Fixed: seven buttons used a style class that does not exist (class "btn"), so they showed as plain browser buttons: Settings, Premium licence Activate / Start 14-day trial / Remove, the Ko-fi "Buy me a Ko-fi" link, "See a day of..." on the Premium preview, and Close on the Premium preview and flow. All now use the standard copy-btn like their neighbours. Spotted on the PC-width screenshots.
- p411 checks none are left, each looks like a copy-btn, the Ko-fi link still goes to ko-fi.com/maxedhealth and Activate still works; p130, p132, p125, p134 re-run alongside. Checked in a rendered phone screenshot (dark theme); light theme not looked at.

## v3.10.1306

- New: PC-width layout. On a window 900 px wide or more the page column is 880 px instead of the 480 px phone column, centred, so the app no longer sits as a thin strip with empty margins on a PC. Phones and narrow windows (under 900 px) are exactly as before. First step of the PC browser list; the notice, "phone only" marking, CSV routine and folder paths are still to do.
- Checked in rendered screenshots at 1440x900: Today, Log (the input bar lines up with the column), Insights, Settings and a confirm pop-up. p410 checks the column width at 390, 480, 899, 900 and 1440, that it is centred, that no screen scrolls sideways, and that the Log input stays on screen. p404 re-run in full (0 findings) after the 1305 release.
- Not checked yet: every sub-tab, picker and pop-up at desktop width.

## v3.10.1305

- New: Settings, Data, Export/Import now says what Import can bring in. Under Import, "Can bring in: everything in the Export list above." with a "?" that lists every set by name, built from the same rows as the Export ticks so the two cannot drift apart. Spanish, German, French, Turkish, Portuguese, Italian, Polish and Dutch lines added (the list itself shows the set names as they are).
- p409 checks every exported set is named in the Import list, the "?" opens, the list is not inside a label, it survives a reload and the Spanish lead shows; p406, p408 and p404 re-run alongside.

## v3.10.1304

- Changed: Shopping import review had two ways to do one job. The per-row "✓ Add this one now" button is gone; the one button at the bottom adds everything still ticked, and the list is saved as you go. The code behind it stays (a row already added still locks as done and is never counted twice). User guide updated.
- Kept on purpose: Match… (pick one of your foods), Ask AI (my foods) (let the AI pick from your foods) and Create new (a new food) are three different jobs, and Tick all on the import review and the section Tick all in Add foods sit on different screens.
- p234 now checks the button is gone and the engine still saves one row; p218, p219, p220, p226, p232, p237, p240, p400 and p401 re-run alongside.

## v3.10.1303

- Changed: the Data screen is grouped by what you want to do. The Filter chips are now "Bring data in" (Sync Wearable Data, Manual Entry), "Move or back up" (Export, import & backup, Restore from backup) and "Check it's complete" (Missing Data & Coverage), and the cards start in that order. Anyone with their own saved order or hidden cards keeps it; an old saved chip falls back to All. Chip names added to all 8 languages. Test p408; p50, p119, p195, p25, p338, p342 re-run alongside.
- Not done: the single "Move & back up" card with a chooser. QR, export/import, restore and the wearable cards already sit in one card each, so the chips do the sorting; a chooser on top would hide things you now see at a glance.

## v3.10.1302

- New: My cupboards, Non-nutritional tab: "🗑 Remove all N non-nutritional" for imports made before Undo existed. It asks first, only touches non-nutritional items (foods stay), keeps each one in Recently removed, and one Undo on the message brings them all back with their counts. Same button style as Close all / Open all. User guide updated. Test p407; p207, p221, p224, p225, p226, p401 and p403 re-run alongside.

## v3.10.1301

- Changed: long explanatory text now sits behind the standard "?" (your 26 Oct rule), with a one-line summary left visible. Done on Stats and Reports intros, the language note, Settings (activity level history, carb method, net carbs, exercise energy, TDEE multiplier, MET values, walking pace bands, activity auto-switch, carb ceilings, daily step baseline, weather, idle pause, reset layout, symptoms, treatments, report profiles, fibre target, fasting, bug report hint, Layout & Starter Packs, Where AI is used), Import (manual entry and bulk CSV), Trends (not-enough-data message, photo compare notes) and the import review line.
- Fixed: tapping the "?" beside the Incidental Steps Baseline note would also have flipped the Automatic switch (the note sat inside its label). The note now sits below the switch.
- Changed: the tableware "Add" button now looks like the other "Add next to a box" buttons (same class as Shopping and the Never-list).
- Language packs: the split lines were added to all 8 languages (tools/lang_split_help.py cuts the existing translations at the same point, so nothing went back to English). Seven explainers that had no translation yet stay in English.
- Not changed on purpose: formula lines in Settings (they are the reference itself), the two Trends insight sentences (the insight is the card), and the supplement list showing "Edit / On" once per period for a supplement taken in two periods.
- New test p406 (every moved text: hidden by default, one tap shows, second tap hides, nothing long left on those screens, Spanish lines, import review). p404 and p405 (click-everything and house-rules audit) are now part of the tool set; p44, p51, p77, p146, p166, p195, p234, p328 re-run alongside.

## v3.10.1300

- Fixed: v3.10.1299 was released with its version written as "3.10.1299" instead of "v3.10.1299", so the version shown on screen, in the bug report and in the Health check was wrong. Corrected; devices on 1299 will see this as the next update. Found by the full sweep (p52, p99, p346), which all pass again.

## v3.10.1299

- Fixed: suggestion cards from "Next meal idea" (and the review card for a recipe) now each keep their own slot. Before, every new round restarted the numbering, so on a card from a later round "+ add ingredient", the amount box, swap and remove changed the card from an earlier round higher up the chat (nothing seemed to happen), and "Log this meal" on the older card would log the newer suggestion's food. Found from Pete's "clicked on add an ingredient, didn't save" (Log, Log, Next meal idea, savoury).
- New test p403 (two rounds, add / remove / log on each card); p161 and p217 re-run alongside.

## v3.10.1298

- Shopping import review: with more than eight lines the rows are grouped in the same walking-order sections as My cupboards (Fruit & veg, Bread, Meat & fish, Dairy & eggs, Cupboard, Drinks, Other, Non-nutritional). Each section has its own Tick all and Untick (only lines with an amount, like the main Tick all), folds open and shut, and stays where you leave it. Close all and Open all sit above, as in My cupboards.
- The count choice on a line you already have is clearer: "You already have 500 g. After adding: Keep my count / Add to my count / Set my count to this" (was Leave it as it is / Add this on top / Replace with this).
- New test p402; p213, p218, p220, p223, p400, p401 re-run alongside.

## v3.10.1297

- Shopping import: every add (to your cupboards or to your list) can now be undone. A toast offers Undo for 15 seconds, and an "↩ Undo the last import" button stays on the Shopping screen for 24 hours. Undo puts back exactly what the import changed (counts, list rows) and brings the review list back, and leaves anything you have done since untouched.
- New test p401; p213, p218, p220, p223, p400 re-run alongside.

## v3.10.1296

- Shopping import (receipt, order or starting the cupboards): pressing the add button with only some rows ticked no longer throws the rest of the list away. The rows that were added lock as added; anything unticked, or skipped for a missing amount, stays waiting on the same screen (and is saved if you leave) until you add it or press Start again. The list clears by itself once nothing is left. The message says how many are still waiting.
- New test p400; p213, p218, p220, p223, p235, p385, p396 and p399 re-run alongside.

## v3.10.1295

- Import "Create new" search no longer carries the shop name into the online search ("Vine Tomatoes", not "Vine Tomatoes (Asda)").
- While an import line owns the search panel it now shows 📷 Scan barcode, 📸 Photo of label and 🖼 Choose a photo, so the Log routes are all there once you are in the search.
- The row button that only looks through your own foods is now "✨ Ask AI (my foods)", so it is not mistaken for the online AI search.
- p399 extended; p235 and p220 re-run.

## v3.10.1294

- Import "Create new" now also offers 📸 Read a label: take a photo of the pack and the AI reads the per 100 g column only. Anything not printed stays missing (nothing is estimated), you see the values and can check them against the pack, and it saves to the library only, back to your list.
- A scanner message such as "not found" now also shows as a toast while an import line is scanning, instead of only in the Log chat behind the list.
- p399 extended (label values, unreadable label, scanner message); p220, p385 re-run.

## v3.10.1293

- Shopping import (receipt or order page): "＋ Create new" on an unmatched line no longer opens the typed Add Food form. It offers the same routes as Log: 🔍 Search online, ✨ Try AI and 📷 Scan barcode, with ⌨️ Type it last. The search is prefilled with the line's name.
- Whichever route you use saves to your library only (nothing is logged as a meal) and brings you straight back to the import list with the line linked. While an import line owns the panel there is no amount box or Log button, and Save reads "Save to library". Cancelling leaves the ordinary Log panel exactly as it was.
- Not yet wired: reading a nutrition label from a photo (the Log chat does this; it is not offered from the import yet).
- New test p399; p220 updated (typing is now the last button); p396, p218, p314, p319, p320, p382 and p385 re-run alongside.

## v3.10.1292

- The "Oncology team" role in What this link shows (Carer & Clinician) now only appears on a GBM profile, once treatment sessions are logged, or when it is already the chosen role, the same rule as the Oncology adviser on the When you eat card (they now share one check, so they cannot drift apart). A standard profile sees Carer or family, Clinician, Diabetes team and PT or coach. A role chosen earlier stays shown and active.
- User guide (and the Premium guide) list the roles with that condition.
- New test p398; p386, p384, p363, p392, p371 and p394 re-run alongside.

## v3.10.1291

- Sleep total corrected when the launcher (up to 1.7.0) reports the whole time in bed as sleep: if a night has deep/light/REM minutes and the stated total exceeds them by an amount explained by the recorded awake time, the total becomes deep + light + REM and efficiency becomes asleep / time in bed (a night read as 7h42 with efficiency 100% now reads 6h29 and 84%). Normal nights, nights with an unexplained gap, and nights with no stage data are left exactly as sent. Done in the pipeline (extractors/health_connect.py) so no launcher reinstall is needed; launcher 1.7.1 carries the matching fix at source.
- Nights already stored keep the old figure; only new syncs are corrected.
- New test p397 (invented nights through the real pipeline).

## v3.10.1290

- Importing an order page saved as a PDF (Asda "Order Detail" and similar) no longer adds page furniture as items: "Rate your driver", "Your order" and "Substitutes & unavailable" are ignored. The PDF's price column made the page look like a table, which skipped the order-page rules; it is now read as an order page.
- A leading "1 x" is stripped from names ("1 x ASDA VINE TOMATOES 250G" is now "Vine Tomatoes", 250 g), and accented capitals keep their case ("Pâté").
- New test p396 (invented page text; checks item count, no furniture rows, no "X " prefix, amounts, plain-text version and a real table still read as a table).

## v3.10.1289

- The Oncology nutrition adviser on the When you eat card now only shows for a GBM profile, once treatment sessions are logged, or if it is already the chosen adviser. A standard profile sees no oncology wording (it had slipped in with v3.10.1271; found by the full sweep).
- Tests: p384 now checks four advisers on a standard profile and five on GBM; p208's scan allows for the polyols line added in v3.10.1288.

## v3.10.1288
- Polyols now has a box in Manual entry, the Missed day totals form and the Save-to-library dialog, matching Fibre beside it. A typed figure is stored as typed; left blank it stays "not recorded" (Manual entry, library) or counts as 0 (Missed day). Missed day's totals boxes now sit three across so all six fit.
- Closes the polyols gaps pinned by p369 (its list of known gaps is now empty). New test p395.

## v3.10.1287
- The printed Clinical report (Nutrition Protocol) now carries the same plain "Meal timing" line as the weekly summary, on screen and in the copied text (3 or more days with timed meals; no food names).
- Carer and clinician sharing gains a Supplements choice: the regular list with dose and time of day (active ones only, not a record of what was taken each day). Off by default; the Oncology team starting set turns it on. Shown on the carer page only when included.
- Tests: p394 (clinical timing line), p386 extended (supplements).

## v3.10.1286
- Recipe steps now follow the ingredients as you change them, in the builder and in Cook Mode. Swap butter for ghee and "melt the butter" becomes "melt the ghee" in every step (toast with Undo). Change an amount and the amount quoted in the step follows after a short pause ("200g butter" to "300g butter"). Servings in Cook Mode scale the amounts in the step text, the read-aloud and the timer wording too. Removing an ingredient flags the steps that mention it (never deletes them), with Undo and "keep as is".
- Only wording that clearly belongs to the ingredient changes: quantities need a unit or count beside the name, times ("2 minutes") are never touched, and a short name only counts when no other ingredient shares it.
- Builder Servings is still the per-serving divisor and does not rescale ingredients. Placeholder resolution and fuzzy re-match do not rewrite steps.
- New test p393.

## v3.10.1285
Docs and search for the meal-timing features (new-feature checklist). User guide paragraph "More from your meal times" in both guides; the "When you eat" search entry now also finds the Meal times card, Compare Metrics series, Statistics measures, treatment sessions and the advisers. Checked: every demo persona has 30 days of timed meals, and Maria (GBM) has logged treatment sessions, so the timing features and Around treatment sessions work in the demo; John (type 2 diabetes) starts as Diabetes team.
- Not done: a tour floor and short videos for these features (see BACKLOG).

## v3.10.1284
Condition-aware timing (Pete, 4 Nov: diabetes wants foods by time of day, oncology wants intake around treatment sessions and supplements).
- The timing adviser now STARTS from the condition when you have not chosen one: type 2 diabetes starts as Diabetes team, GBM as Oncology nutrition, anything else as Coach. Your own choice is remembered and always wins.
- "When you eat" gets an "Around treatment sessions" block when you have logged sessions in the period: average calories, protein and carbs the day before, the session day and the day after, with how many sessions and days it rests on. It is also given to the timing advice. Supplements already sit in the meals (medication-style items are left out of the timing itself).
- Test p392. Neighbours re-run: p383, p384. Seen rendered (dark theme, phone width).

## v3.10.1283
A "your usual" line on the Today Fasting card (Pete, 4 Nov: all of them would be useful). Under the bar: "Your usual (last 30 logged days with times): first meal 08:10, last meal 20:30. Your biggest meal holds about 52% of your protein." Newest 30 logged days only, 3+ timed days, a plain fact with no advice. No new tile, so it follows the card's own show/hide.
- Test p391. Neighbour re-run: p63. Seen rendered (dark theme, phone width).

## v3.10.1282
Meal times card on Trends (Pete, 4 Nov: all of them would be useful). A Food-group card after Overnight Fast: average last meal as the big figure, first meal, meals a day and carbs after 5pm, with a two-line chart of first and last meal (hour of day). Same controls as its neighbours: ▲ ▼ 👁, restore strip, Food filter, 30/90/All ranges. Hidden until 3 days have timed meals. Saved card orders get it slotted in after Overnight Fast.
- Test p390. Neighbours re-run: p63, p327, p102, p136, p49, p71, p78, p371 (0 bugs; one standing review note about the public story page, as before). Seen rendered (dark theme, phone width).

## v3.10.1281
Preview before sending, and timing in report profiles (Pete, 4 Nov: all of them would be useful).
- Settings > Carer & Clinician: after making a link, "Preview what they will see" opens the carer page from that exact link inside the app, so you can check it before you send it. Nothing leaves the device.
- Report Profiles: the five meal-timing series can be ticked for any profile (they are in the Nutrition group), but a NEW profile never starts with them ticked.
- Test p386 extended (7d to 7g). Neighbours re-run: p119, p72, p112, p13. Seen rendered (preview, dark theme, phone width).

## v3.10.1280
The weekly summary says when you ate (Pete, 4 Nov: where else could the timing data be useful). A plain line under the average tiles and in the copied text: first and last meal, eating occasions a day, protein before noon, carbs after 5pm, from days with timed meals. Shown only with 3 or more such days; no food names. The AI-written summaries and report narratives already carry the timing figures (v3.10.1272).
- Test p389. Neighbours re-run: p178, p183. Seen rendered (dark theme, phone width). Printed Clinical/Custom layouts not changed.

## v3.10.1279
More uses for meal timing (Pete, 4 Nov: where else could it be useful, a few prompts, and statistics).
- Statistics: five new measures for Individual days, Weeks, Months and Days of the week: Eating occasions, First meal, Last meal (shown as clock times; a Total of times becomes an Average), Protein before noon, Carbs after 5pm.
- Six example questions in Browse saved prompts (Reports > Ask AI): When do I eat my protein?, Protein spread, Late eating and sleep, Last meal and overnight fast, Around treatment sessions, Weekdays vs weekends. Added once to an existing saved list (never re-added if you delete them), seeded for new installs. The AI already gets the meal-timing figures for the period.
- Test p388. Neighbours re-run: p180, p183, p185, p189 (+ p156, p162 for saved prompts). Seen rendered (saved prompts list, dark theme).

## v3.10.1278
Meal timing in Compare Metrics (Pete, 4 Nov: could the extra nuggets feed into the multiple metrics graph?). Five new series in the Nutrition group, taken from the times on logged meals (same rules as Reports > When you eat: approximate times and medication items left out): Eating occasions, First meal (hour of day), Last meal (hour of day), Protein before noon, Carbs after 5pm. They also appear in the Treatment sessions metric picker under "Meal timing", so they can be compared around treatment.
- Overlay only for now: no Trends cards (see BACKLOG). Test p387. Neighbours re-run: p63, p327, p107. Seen rendered (picker, dark theme).

## v3.10.1277
You choose what a carer or clinician link shows (Pete, 4 Nov: governed by the user in Settings, roles only as starting points).
- Settings > Carer & Clinician: "What this link shows". Role chips (Carer or family, Clinician, Diabetes team, Oncology team, PT or coach) set a starting set; every item can then be changed. Daily totals always on; weight, exercise and sleep on as before; NEW and off by default: grams by time of day (no food names), meal times and food names (last 10 days, names cut to 30 characters), treatment sessions (name, date, time; the session note is never shared). A summary line says what is and is not shown, and repeats on the made link. Choices are remembered and are in backups.
- The carer page shows the extras only when they are in the link.
- SECURITY FIX: the carer page printed the name from the link without escaping, so a crafted link could run script on that page. All names are now escaped.
- Test p386. Neighbours re-run: p119, p178, p26, p72. Seen rendered (Settings and carer page, dark theme, phone width).
- Not done yet (see BACKLOG): supplements as their own item (they appear within meals), per-role carer page layout, a preview of the carer page itself before sending.

## v3.10.1276
"When you eat" needs 3 timed days, not 7 (Pete, 4 Nov: 7 Days with today included said "not enough"). A 7-day range could only ever reach 7 if every single day had a timed meal. Now 3 to 6 days show the card with a yellow "rough picture" line; 7 or more show it plainly; fewer than 3 still says it needs more.
- p383 (new 1d, 2), p384 re-run.

## v3.10.1275
"When you eat" count line now shows both figures (Pete, 4 Nov: 29 was still on screen): "Grams a day, from the 29 days (of 90) that have timed meals." On All and Custom it reads "(of N logged)".
- p383 updated (2c), p384 re-run.

## v3.10.1274
"When you eat" now shows its period (Pete, 4 Nov: where is its date range? it just said 29 days). The card follows the Reports range buttons at the top like its neighbours, but never said so. It now has a chip at the top (Last 30 days, All time, or the custom dates); tap it to jump to the range buttons. When the chosen period has fewer than 7 timed days the card now says so, instead of vanishing (it still hides when there are no timed meals anywhere).
- Test p383 updated (period chip, short-period note, nothing-timed hidden). p384 re-run. Seen rendered.

## v3.10.1273
Duplicate check on the import routes (Pete, 4 Nov: check every add route). A CSV or receipt row that looks like a new food but is close to one you hold (on the shelf or in Filtered) now says so under its "New food" badge, e.g. "You may already have X (in Filtered). This one will go in as a separate food." Rows already matched are unchanged.
- Test p385. Neighbours re-run: p213, p223, p233, p220, p314, p382. Seen rendered (dark theme, phone width).

## v3.10.1272
AI context for "When you eat" now follows the Reports date range (Pete, 4 Nov: same intervals as the date ranges). Before, the AI summary always used the last 30 logged days whatever chip was chosen; it now uses the same days as the card and the timing advice, and is labelled "this period".
- Tests: p383, p384 re-run.

## v3.10.1271
Timing advice, inside "When you eat" (Pete, 4 Nov: "we have age, sex, weight and everything else needed for another detailed AI response with its clinical/PT/nutritional advisor/treatment session providers hat on ... personal use or third party").
- Pick who should advise: Coach, PT / sports nutritionist, Dietitian, Diabetes team or Oncology nutrition (remembered). Then "Timing advice for me", or "Write it for my ..." which writes a short factual note addressed to that adviser, with the numbers and two or three questions to ask. Nothing is sent anywhere; the note is text to copy.
- The AI gets the person's own profile (age, sex, height, weight, goal, condition), the timing figures and the days they cover. Every suggestion is labelled Proven, Early Stage or Speculative; anything seen is an association, not a cause; it says plainly when the days are too few; it gives no medication or treatment directions and does not push weight loss.
- Same AI route as the other reports (starter allowance or the person's own key). Answers are cached, so a repeat costs nothing; a failed call says so. Only shows when the card does (7 days of timed meals).
- Test p384 (AI stubbed). Neighbours re-run: p63, p327, p328, p343, p383.

## v3.10.1270
"When you eat" (Pete, 4 Nov): "we already have the ability to see what times of the day protein, fat, and carbs are consumed ... a real tool for any analysis." Step 1 of the meal-timing idea: descriptive only; the goal-based timing coach is a later step.
- New Reports card (after Fasting): grams a day of protein, carbs and fat in five parts of the day (early morning, late morning, afternoon, evening, late night) with each part's share, how many eating occasions a day (a new one after an hour apart), average protein a meal, and how big the biggest protein meal is.
- Measured from the times on logged meals. Meals with an approximate time, medication items and restored-from-backup placeholders are left out. Hidden until 7 days have timed meals.
- Follows the Reports date range and Include today. Show/hide, reorder, Filter, search ("When you eat"), the standard Select all / Copy tools and the "?" for long text all work as on every Reports card. All 29 demo personas show it.
- The AI context carries a one-line summary (last 30 days), told to treat it as a pattern in the person's own data, not a target.
- User guide (both copies) updated. Test p383. Neighbours re-run: p61, p63, p70, p215, p303, p327, p328, p343.

## v3.10.1269
Typed Add asks first. Follow-on to v3.10.1268 (Pete, 4 Nov: duplicates should be caught when you enter something new).
- Typing a food into the shopping-list add box and pressing Add, with no suggestion picked: if it is the same words in another order or spelling as something you hold or have listed (or it has two or more words that all match something), a question says where it is and offers "Add anyway" or Cancel. The exact food you already have is not asked about, and a single loose word never is.
- Asking for a food that is waiting in Filtered by its exact name puts it back on the shelf and on the list, with a message.
- The "New food" suggestion says "as a separate food" when matches are shown above it.
- Test p382 extended (questions, Cancel, Add anyway, exact food, brand-new food, one loose word). Neighbours re-run: p197, p201, p207, p239-p243, p249, p267, p282, p283, p299, p329, p373, p376, p377, p379-p381.

## v3.10.1268
"Do I already have this?" Pete (4 Nov): "I keep adding things only to find that they're in the filtered items ... when I'm entering something new, there could be an option for a comparison from existing."
- One finder for every add route. It looks in My cupboards (on the shelf or in Filtered), on the shopping list (including ticked) and in the Library, and needs every word you typed to be in the name (so "stock cubes" finds "Beef Stock Cubes", but unrelated foods are not offered).
- Add a food (My cupboards): "Already in your cupboards" comes first, each with where it is ("in Filtered", "in My cupboards"). Tap one to open it. The misleading "Nothing else to add" message no longer appears when matches exist.
- Shopping list add box: every suggestion now says where it is (in Filtered, in My cupboards, in my library, on your list, ticked in your basket), and a "New food" row is not offered for one that already exists.
- Adding a non-nutritional item that already exists opens the existing one with "already in My cupboards" instead of making a second copy.
- The Possible duplicates button is always there. With none it says so.
- Test p382 (every route, loose wording, each place, tap-through, no second copy). Checked with p375-p383 neighbours, p197, p201, p207, p239-p243, p249, p267, p282, p283, p299, p329, p373.

## v3.10.1267
Possible duplicates in My cupboards. Spotted on a phone (4 Nov): the same food under two names ("Asda Frozen Mushrooms" and "Frozen Mushrooms (Asda)"), so two foods and two lines on the list.
- A "Possible duplicates (N)" button appears in My cupboards when there are any. Two foods are offered only when, ignoring shop names, brackets, sizes and plurals, they are made of the same words (or all but one of five or more). A food and a non-nutritional item are never paired.
- One pair at a time, side by side (stock, reorder level, shop, where kept, on my list, filtered). Keep either one and the other is removed from My cupboards, with Undo. The removed food's stock figure is NOT added to the one you keep. A want on the list moves to the food you kept. "Not duplicates" is remembered.
- New test p381.

## v3.10.1266
Two fixes from the shopping list. Spotted on a phone (4 Nov).
- The trolley on a filtered food now puts it on the list and it stays. It was marked "running low", and the stock tidy-up removed a filtered food straight away, so it never showed ON LIST. A filtered food put on by hand now comes off the filter, as the Add path always did.
- Every shopping-list row shows its quantity with − and + (it was only in Edit mode), so you can change your mind in the aisle when there is an offer on.
- New test p380. Checked with p64, p197, p201, p214, p220, p221, p225, p237, p242, p248, p249, p321, p329, p373, p376, p378, p379.

## v3.10.1265
My cupboards rows no longer squash their text. Spotted on a phone (4 Nov): with the trolley added, the five icons took the whole row and the name and stock wrapped one word per line.
- The text now keeps at least 150px; when the icons do not fit beside it they drop to their own line, right-aligned. On a wide screen they stay on the same line.
- Checked with p225, p376, p378, p379 and a rendered screenshot at 360px.

## v3.10.1264
Every food in My cupboards now has the shopping trolley too, not only the non-nutritional ones. Spotted on a phone (4 Nov): the cupboards are where you check the stock and add things where stock is not a consideration.
- Grey trolley = not on the list: tap to put it on. Coloured trolley + ON LIST = on the list: tap to take it off (Undo). Same as the non-nutritional rows.
- A food you put on by hand stays on the list even when it is not low (the stock tidy-up leaves it alone). A food that really is low still goes on as "running low".
- Taking off a low food the app added moves it to Filtered, the same as the list's own X, so it does not come straight back.
- New test p379 (fails on v3.10.1263). Checked with p201, p206, p210, p212, p225, p242, p243, p248, p253, p259, p266, p270, p274, p283, p284, p291, p297, p300, p373, p375, p376, p377, p378 and a rendered screenshot.

## v3.10.1263
Open and shut sections now stay exactly as you leave them, in the shopping list and in My cupboards. Spotted on a phone (4 Nov): "wherever you leave the focus, that state should stay, the same as hide/show in the rest of the app".
- Adding to the list (typed food, typed non-nutritional, already there) no longer opens the item's aisle. The message now names the aisle: "Added Sponges to your Asda list (Non-nutritional)".
- Coming back from editing or adding a food in My cupboards no longer opens a section and no longer resets the tab, shop filter or search.
- My cupboards sections start shut on every tab (they used to start open on every tab except All), so a section you opened is the only one open wherever you go.
- Tapping a name on Use soon still takes you to that food with its section opened, because that is you asking to go there.
- New test p378 (fails on v3.10.1262). Old tests that expected an aisle to open on add (p201, p281, p283, p321, p329) now open it by hand or check it stays shut. Checked with p197, p205, p225, p242, p243, p248, p253, p255, p259, p267, p270, p271, p274, p277, p284, p286, p289, p291, p296, p297, p299, p300, p373, p375, p376, p377 and a rendered screenshot.

## v3.10.1262
The app starts each session on your default shop. Spotted on a phone (4 Nov): new things were going to Tesco, not Asda.
- The shop you last tapped was remembered for ever, and it took every new item. Now, each time the app is opened it goes back to your default shop (set with the Default shop picker on the shopping list). Inside a session, the shop you are on still takes what you add, as before.
- A new non-nutritional item typed into My cupboards also uses your default shop.
- New test p377 (fails on v3.10.1261). Checked with p197, p201, p205, p242, p243, p259, p266, p274, p289, p291, p296, p297, p299, p300, p373, p375, p376.

## v3.10.1261
In My cupboards, a non-nutritional item's trolley is now grey when it is not on the shopping list, and a coloured trolley with ON LIST when it is. Tap ON LIST to take it off the list again (Undo on the message); it stays on the shelf. Spotted on a phone (4 Nov).
- New test p376 (add, take off, Undo, add again, reload, rendered screenshot).

## v3.10.1260
My cupboards keeps its sections when you pick a shop. Spotted on a phone (4 Nov): open Non-nutritional, change the shop, and everything opened up.
- Sections only drew when more than 8 items were showing, so a shop with a few items turned the whole list into one flat, fully open list. Whether sections are used now depends on the tab (more than 8 items), not on the shop filter, so the sections you had shut stay shut and the one you opened stays open, as you move between shops and tabs.
- Search is still a flat list, and a cupboard of 8 items or fewer is still flat.
- New test p375; it fails on v3.10.1259 and passes now. Checked with p225, p243, p248, p270, p271, p277, p282, p283, p284, p297, p373 and a rendered screenshot.

## v3.10.1259
Check for updates now finds a new version without a refresh first. Spotted on a phone (4 Nov): the button did nothing, but pulling to refresh updated the app.
- The old check only asked whether sw.js had changed, and sw.js almost never does, so it could not see a new app page. The button now also reads the version line of the page this phone's server is handing out, and shows the same "A new version is ready, Reload now" banner when it is newer.
- Coming back to the app (switching back to it, or waking the phone) does the same check on its own, at most once a minute.
- "You're on the latest version" and "This phone is behind" messages are unchanged, and only appear when the served page is not newer.
- New test p374 (up to date; newer page found by the button; Reload now lands on the new version; coming back to the app); it fails on v3.10.1258 and passes now. Checked with p74, p269, p355, p43, p62, p346.

## v3.10.1258
Adding a non-nutritional item no longer throws you off the Add to the list card. Spotted on a phone (4 Nov): the new item lands in My list above the card, so the card was pushed away and the screen jumped up towards the list.
- The shelf "Add", the Regular star and the typed Add (Add to the list, Non-nutritional) now keep the card exactly where it was on the screen, so you can add several in a row. Typed non-nutritional Add no longer scrolls to the list; typed food Add still opens its aisle and shows the item as before.
- Any redraw of the Shopping pane now keeps your scroll position (the pane used to empty for a moment and the browser clamped the scroll up the page).
- New test p373 (real taps: one, three in a row, Regular, typed, reload, food Add, My cupboards Low button); it fails on v3.10.1257 and passes now.

## v3.10.1253
Test-only release: no change to how the app behaves. Fixes the six new failures from the 1 Nov nightly sweep.
- p178, p183: the weekly summary runs Sunday to Saturday, so on a Sunday it held only today; the tests now use last week when today is Sunday.
- p366: the test snack was logged at 10:00, which counts as "logged for later" before 10:00; now 00:01.
- p104: the Muscle growth preview has no Ketosis (that focus tucks away Carbs and Fasting); test updated, and its failure message now lists what is missing.
- p362, p364: crawls that take 5 to 8 minutes alone; `tools/run_sweep_par.py` now gives them a 720s limit instead of 240s (sweep about 10 minutes longer).

## v3.10.1257
AI recipe card reads naturally. Spotted on a phone: a whiteboard photo came back as "8 wholes vine tomatoes".
- Count items now read "8 vine tomatoes" and "1 small carrot" (the word "whole" is no longer printed or pluralised).
- Cloves still read "2 cloves garlic"; cups and pinches now have a space ("2 cups flour", "1 pinch salt"). Grams, ml, tsp and tbsp are unchanged.
- New test p372 covers every unit; checked alongside p222 (recipe bubble hooks).

## v3.10.1256
- **Three-AI check: the calorie range is whole numbers.** The "disagree by more than 25%" and "reasonably consistent" notes could print a figure like 95.83333333333334-315kcal once the checkers' portions were scaled to the logged amount. Found in a phone recording.
- Test p369b (stubbed worker reply, real check, both notes; fails on v3.10.1255, passes now).

## v3.10.1255
- **A typed step total stays in the box.** Typing 23.5k also saves it to the server as today's steps; the next sync read that figure back, took it for a watch reporting "the same or more", and retired your typed number, so the box went blank and the card said no real count had been entered. Your own typed figure coming back no longer retires itself. A watch or phone figure that is higher still retires it, and a lower one never does.
- Test p368 (real server round trip; it fails on v3.10.1254 and passes now); p268 updated to match.

## v3.10.1254
- **History: add several lines to Today at once.** Tap Select above the list, open a day, tick the lines (or "Select whole day"), then "Add selected to Today". You are asked first; each line comes across as a new entry with its calories, macros, fibre, polyols and amount, stamped with the time you add it. The original day is untouched. Same Select / Cancel link as the strength and routine lists. In select mode the row icons are hidden and tapping a name ticks it instead of opening the editor.
- Test p367 (select, whole day, cancel, confirm, figures kept, nothing invented, ids, Today totals, reload, normal buttons back afterwards).

## v3.10.1252
Found by walking a standard General Health user through setup and eight weeks of use (improving, steady, and "not working").
- **The goal picked in setup is now saved.** Setup used Lose / Maintain / Gain to work out calories but never stored it, so the app read it as Gain and the weight card told a Lose user they were "moving away from gain target". A goal is saved only if the person actually chose one. Existing users who set up earlier are not changed (their original choice is unknown; Settings has the goal buttons).
- **The Ketosis card is called "Carbs" on a non-ketogenic profile** (the fold bar, the hidden-cards list, the "bring it back?" nudge). Ketogenic profiles still say Ketosis.
- **Reports wording for a standard profile:** "Sleep & Ketosis" is "Sleep & carb adherence", "share with your oncology team" is "your doctor or care team", the help panel no longer lists the GBM Research Digest, and "Clinical/oncology narrative" is "Clinical narrative". GBM and ketogenic profiles keep their wording.
- **No arrow on a change under 0.3 kg** in the Body composition card (and grey, not coloured). Scale noise of 0.1 kg no longer looks like movement; "Holding steady" was already right.
- **Weight falling faster than your goal explains now says so, plainly.** Patterns warns, in plain words, when 5% or more of body weight has gone in 8 weeks or less without a Lose goal ("a standard reason to see a doctor (proven)... a pattern in your numbers, not a diagnosis"), and adds how far under your calorie target you have been eating if it is under 75%. With a Lose goal it only speaks when the pace is over about 1 kg (and 1%) a week ("faster than the usual advice (proven)... ease your calories up a little"). Steady loss at the usual pace says nothing.
- **"Clear all" now says what it deletes.** Supplements and Symptoms also deleted your whole record of what you took or logged, but only asked "Clear all supplements?" / "Clear all tracked symptoms?". All three Clear all buttons now use the app's own dialog (not the browser box) and say what goes and that meals and other history are not touched. "Redo setup wizard" now says your logged meals, history and library stay and that the wizard replaces your details and targets when you finish.
- **Fibre now travels with a meal everywhere fat does.** Found when a meal booked yesterday and eaten today was copied across and its fibre did not come with it. The copy-a-meal line now ends "…g carbs, X g fibre"; the Paste form has a Fibre box; Manual entry, the Missed day form and the Save-to-library dialog each have one too. Blank is never guessed: a meal with no fibre shows a dash, pastes as "not recorded", and a blank Missed day counts 0. Lines copied before this change still paste. Polyols now travels the same way (copy line, Paste form box, day total), shown only when the meal has some. The Fibre tile also shows "+Xg planned · Yg total" like the other tiles. Not covered yet: polyols boxes in Manual entry, Missed day and the Save dialog.
- Tests: p365 (Clear all and Redo setup: cancel, confirm, scope, history kept), p366 (fibre through copy/paste from Today and History, old lines, typed paste, manual entry, Missed day, save dialog, plan eaten today and overdue).
- Tests: p362 (a standard user presses every non-destructive button on every screen: no errors, no NaN, clinical wording listed for review), p363 (eight-week journeys through the real setup: improving, steady, struggling; checks the goal is saved, no Ketosis/oncology wording, no arrows on tiny changes, the GP message only for the struggling user), p364 (every destructive button: Cancel must change nothing; Confirm shows what changed).

## v3.10.1251
- **Starter packs now work with no internet.** The "What are you tracking now?" picker and the Starter packs screen read the app's own copy first (the phone's server, or the site the app came from) and fall back to the published copy at `MH_HOME.raw` only if that is missing. This is the same order the language files already used. Before this, packs came only from GitHub, so offline the picker showed three built-in choices and the Starter packs screen said it couldn't connect.
- `server.py` serves `/starter_packs/<name>.json` (plain `.json` names only; anything else is a 404 that shows nothing).
- Decision (31 Oct): the free app, language files and starter packs stay on GitHub. The "Moving off GitHub" list in BACKLOG.md is closed; `MH_HOME` stays as the one place for addresses.
- Tests: p361 (everything but the app's own server refused: pack picker, pack preview, Starter packs screen, language file, server only serves plain pack names, nothing sent to GitHub); p355 updated (own copy first, fallback to `MH_HOME.raw`).

## v3.10.1250
- **"Missed day" now has a Fat box.** The manual form takes calories, protein, carbs and fat. A typed fat figure is stored as typed (entry, day total, History); left blank it is not guessed and the day counts it as 0. Adding to a day that already has meals adds the fat to that day. The form is empty again each time it opens.
- **Bug-report wording follows the setting.** With no public report page configured (`MH_HOME.issues` empty) the two hints under "Report a problem" now say the report is copied and nothing is sent, instead of "Opens a GitHub report". With GitHub configured the old wording stays.
- Test p360 walks both. Test-only fixes the same day: p131 (three Cloudflare Worker files classified private in `tools/split_premium.py`), p26 and p308 (steadier waits).

## v3.10.1249
- **Licence service moved off GoDaddy.** Keys, the 14-day trial and token renewal now go to a small Cloudflare Worker (`licence-worker.js`) instead of `pspence.co.uk/.../licence.php`, which needed PHP hosting. Same requests and same answers, so nothing changes on screen. The Worker also holds the Android launcher behind a licence key (launcher 1.6.1), so it no longer has to sit on public GitHub.
- p130 now points at the new address and fails if the old one comes back. Worker tests: `node tests/worker/licence_worker.mjs`.

## v3.10.1248
- **Fixed: "Missed day" on a day that already had meals overwrote the day.** The day's calories and macros were replaced by what you typed (fat set to 0) and its tags were replaced by "missed day entry", while the meals stayed in the list, so the day no longer matched its own meals, and the next edit quietly changed the totals back. Now the numbers are added to that day as one more entry, "Missed meals added later" (visible, editable, deletable), the day's totals are worked out from its list, and its tags stay. A day that is itself a missed-day entry is still replaced, with its list kept in step. A brand-new missed day works as before.
- **Whole-journey tests added.** p358: a brand-new install through the first-run wizard (which does not return after a reload), a week of use, a backup file, a second brand-new device restored through the real file box and its confirmation, everything matching, then every Today card hidden and cupboards turned off (the app still works, nothing lost) and back on exactly. p359: missed days, deletes with totals following, a reload in the middle of an edit, an empty calorie box, saving twice. Both run offline.
- Known and left as it was: a manual "Missed day" has no fat box, so it stores fat as 0 rather than "not entered".

## v3.10.1247
- **You can now correct when a meal was eaten from History.** Today's log editor already had a "Meal time" box; the two History editors (single meal, and the ingredient list) did not, so a meal logged to a past day (which has no real time and is ignored for fasting) could never be put right. Both History editors now carry the same row, with the same wording. Choose a time and the meal counts for that day's fast and the fasting figures change; leave it blank and nothing changes; Cancel forgets a typed time, and a time you type survives the ingredient list redrawing (swap, add, remove). The "Paste a meal" box also takes an optional "Time eaten" now, for adding to a past day with a real time. Nothing stored is altered unless you choose a time.
- Test p357 added (both History editors, approximate to real, the fasting figure before and after, Cancel, redraw, same row as Today's, Today's editors, Paste a meal). It fails on v3.10.1246.
- Nightly test p325 updated: the Move tab's Plan card (planCard) is expected after the Activity card. Not an app bug.

## v3.10.1246
- **Ready for the move off GitHub: one place for every address the app uses.** The app fetched starter packs, language files, the "you are behind" version check and the story links from GitHub in six separate places, and the bug report opened a GitHub issue. They now all come from one `MH_HOME` block at the top of the script (`raw`, `site`, `issues`). Moving is a one-block edit; with `issues` left empty the bug report copies its text instead of opening a window. Today's values are exactly the old GitHub addresses, so nothing changes yet. Test p355 points the block at another host and checks nothing still goes to GitHub.
- **Fruit is filed as fruit.** Apple, banana, grape, lemon, lime, plum, cherry, kiwi, melon, mango, pineapple, apricot, nectarine and pomegranate used to land in "Other" (so no Fruit & veg aisle, no fruit browse chip). **Pear and peach were filed as vegetables** (they contain "pea"), and plain peanut as a vegetable; fixed. Asparagus and broccoli spears are not pears. Cherry tomatoes stay tomatoes, banana bread stays bread, peas stay vegetables, and your own category choices and edits still win. Test p356.
- **Tests p63 and p70 (fasting) pinned to UTC.** Both failed because the UK clocks went back on 25 Oct: a fast across that night really is 13 hours, and the app is right to count real elapsed time. The tests assumed 24-hour days. No app change.

## v3.10.1245
- **The photo preview now says how to get your own plate or bowl used.** Under the photo, the existing "Tableware sizes used: Home" line adds: name your plate or bowl in the box below and its size is used. If you have your own tableware items, the first one is the example (e.g. "in the blue bowl"). Tapping the line opens the Tableware settings, like the tableware chip above does. Wording only: nothing about how photos are read or what is sent to the AI changed (your set's sizes were already included, for items that are visible or named).
- Test p354 added (hint shown after choosing a photo, generic without own items, example from your own item, prompt carries that item, tap opens Tableware settings). p44, p53, p54, p72, p75 and p341 still pass.

## v3.10.1244
- **Fixed: tapping a meal name in History did nothing.** The History list shows days newest first, skips empty days and hides placeholder entries (Standard, Occasion, Holiday, Missed day), but the tap handler used the on-screen position as if it were the stored position, so it found no meal (or the wrong one). Taps now map to the real day and the real entry, for edit and for delete-by-tap. Nothing stored changed.
- Test p353 added (taps every meal on three History days with real clicks, a placeholder entry ahead of the real meals, the right meal opens, delete-by-tap removes the one shown). It fails on v3.10.1243 and passes now. p351 and p352 now open History by tapping the meal name.

## v3.10.1243
- **The swap picker now always shows "🔍 Search online" and "✨ Try AI".** Before, they appeared only when a search found nothing, so a food that was in your library under another name hid them. They sit at the top of the picker whether or not there are results, wherever the swap can take an online result back: the recipe builder, suggested combos, and now the ingredients of a logged meal (Today and History). Try AI opens the same search screen but asks the AI for a typical per-100g estimate (with its "AI estimate, not a verified entry" label and the "Use these values?" step); the amount you had is kept. Cook Mode, which has no route for an online result, shows neither. Offline, the row says online search and Try AI need internet.
- **Logged-meal swap can use online and AI results** (picked results go into the staged row only; nothing is stored until Save changes, Cancel leaves the meal alone). Backing out of the search clears the target.
- Test p352 added (row shown with and without results, Try AI into Today and History, Cancel, no row in Cook Mode); p160 offline wording kept.

## v3.10.1242
- **A logged meal's ingredients now have the 🔄 library swap.** In the itemised editor for a meal in Today's log, and the same editor for a past day in History, every ingredient row has the swap button the recipe builder, Cook Mode and suggested combos already had (same icon, tooltip, picker and "Swapped in ... ✓" toast). The logged amount and its unit (g or ml) stay, and the calories and macros are recalculated from the library food. If the Amount holds no size (e.g. "a handful") the library's own portion is used and the toast says so; nothing is guessed. Nothing changes in the log until Save changes; Cancel leaves the meal as it was. Swaps are remembered like any other. Test p351 covers Today and History, Cancel, Save, amount edits after a swap, ml, and no-size amounts.

## v3.10.1241
- **Fixed: typing minutes in an exercise row could lose digits and focus.** Typing "40" left just "4", because every keystroke redrew the whole Move card (a leftover from the old walking-row logic, since v3.10.1231). That redraw is gone; minutes and distance now keep what you type. Test p350 types 40 min and 3.5 and checks both stick.

## v3.10.1240
- **The body-composition headline no longer cries wolf on one noisy week.** "Gaining fat, losing muscle" (or any fat/muscle verdict) now shows only when the change is at least half a kilo AND the week before moved the same way. A one-off swing shows "Holding steady" with a note that it may be scale noise and will appear if it holds. With only two weigh-ins the card says it is a hint, not a trend. The weekly threshold moved from 0.3 kg to 0.5 kg to match the scale's own noise.
- Test p46 extended (noisy week held back, continuing trend shown, two-weigh-in hint).

## v3.10.1239
- **Move is simplified to three cards, with one place to record exercise.** Steps is its own small box (your day total, with a note that it includes any walk you have logged). Exercise today is the single list where everything is recorded: walking, cardio and resistance in the same list, each row with minutes, distance with km/mi where it applies, and effort; calories and effort are worked out for you. Resistance shows as a row with Train, Routines and One exercise beside it. The "Add another exercise" button opens the full list.
- **What if…** replaces the steps calculator, Plan ahead and Current regime. Pick an exercise (your own, Steps, or ＋ More for the full list), type an amount ("40 min", "3 mi", "1h10", "3k" steps), choose Easy/Moderate/Hard, and it shows the calories and what it does to your room. Nothing is stored. Log it adds to today's matching exercise, or creates it. Plans made earlier stay visible under "Planned earlier" until done or removed.
- Names: hidden-card strip and search now say Steps, Exercise today and What if. The In/Out strip's Out box jumps to Exercise today. Saved Move orders gain What if after Exercise today.
- Tests: p350 and p337 rewritten; p344, p198, p323, p171, p172, p169 updated.

## v3.10.1238
- **Move is reorganised so each thing lives in one place.** Steps & cardio is now one card: your steps total, the "what are more steps worth?" calculator, the walking row, every other cardio exercise you have added, and the Add exercise button. Resistance is its own card (sessions and the expandable routines). Plan ahead is its own card with its own order, hide and show controls, kept apart from anything you have actually done: a plan counts when you mark it done, and feeds the In/Out strip as "if you do your plan". Current regime is a new folded card listing your usual cardio and your resistance routines, each with a Plan button.
- Old names: "Daily steps" is now "Steps & cardio" and "Today's activity" is now "Resistance" in the hidden-card strip and search. Anyone with a saved Move order gets Plan ahead and Current regime right after Resistance. With the Steps card hidden, the walking row hides with it (it is no longer repeated elsewhere).
- Test p350 added; p198, p323, p344 and p171 updated for the new structure.

## v3.10.1237
- **The steps calculator now takes effort into account.** Pick Easy, Steady or Brisk and it shows the time, distance and calories for those steps, using the same walking formula as a logged walk (speed-based, your weight, your calibration). A brisk 3,000 steps is worth more than an easy 3,000. The Add button is now "Add as a walk today": it logs the walk at that pace and puts the steps on top of today's total; steps inside a logged walk are already taken out of the "other steps" figure, so nothing is counted twice.
- Test p337 extended: brisk > steady > easy, the walk is logged, and no double count.

## v3.10.1236
- **Steps: the "plan more steps" row in Daily Steps is now a calculator.** Type some steps (3000 or 3k) and a line shows what they are worth in calories. Leave the box and it empties; nothing is saved. An optional "Add to today's steps" button puts them on top of today's real total (your typed figure, or the device figure if that is higher). A "?" explains how your own typed total, Health Connect, watch and ring figures work together. Step plans can no longer be created; step plans already in Plan Ahead still finish and clear themselves.
- Test p337 rewritten for the calculator; p349 covers the add button, the empty-on-leave behaviour and a device figure higher than the typed one.

## v3.10.1235
- **One icon for everything that talks to an AI: the sparkle (✨).** Before, the same idea wore six different icons (robot, brain, wand, star, magnifier, camera) or none. Now every button, link and status line that sends something to an AI carries ✨: Try AI, Ask AI, Generate Full Summary, Generate Monthly Summary, Add AI summary, Verify across 3 AIs (Library, Log, History, Recipe, Paste meal), Interpret this with AI, Send to AI for interpretation, Estimate portion for me, Describe meals, Calculate with AI, Read the label with AI instead, Reading barcode with AI, Auto-classify prompts, Create Recipe from this, the AI estimate tag, and Where AI is used. Brain icons that mean a condition or protocol (GBM, migraine) are unchanged. Wording and behaviour are unchanged.
- Test p348 guards the source and checks the buttons render with the sparkle on Reports, Food search and Missed day.

## v3.10.1234
- **No more "Save to your library?" after logging a food that is already in your library.** The check compared the saved name with the name plus the amount ("Egg, boiled 120g"), so it never matched and every library food was offered again, with a box of kcal and macro numbers nobody should have to fill in. Foods that are genuinely new (a barcode, a search result) still offer to save. Test p347.

## v3.10.1233
- **App Health Check no longer reports a false "MISMATCH DETECTED".** It compared a placeholder version in the file's markup (an old v3.10.855) with the real version, which the page replaces at start-up, so it flagged a mismatch on every version. It now compares the version actually shown on screen with the file's constant and the running value; a real drift is still flagged. Test p346.

## v3.10.1232
- **Settings > Data is simpler.** Phone to phone (QR) is now the first thing in the card, open by default, with one short line (the long explanation is behind a "?"). Under Export there is one main button, Save to Downloads, and a smaller Send to another app; the One zip / Separate files choice and "Share my setup only" moved into a "More options" fold. The paragraph that explained Save and Share is behind a "?".
- **You are told the file arrived.** After saving, a line stays in the card with the file name and "Find it in your Downloads folder" (and the time); sending names what was sent.
- **Import button no longer looks like step one.** "Open a file to preview..." with a line saying nothing is added until you confirm.
- **Starter packs moved to Manage > Setup**, next to Change my focus, where they belong.
- Test p345.

## v3.10.1231
- **Move: one steps box.** Walking is now logged inside Daily Steps (minutes, distance, effort), under your day total, instead of as a second box in Today's activity. It counts exactly as before: its steps are taken out of the day total so nothing is counted twice, and it still earns its calories and effort. Running, cycling and the others stay in Today's activity. If you hide Daily Steps, Walking goes back to the activity list so you can still log a walk, and returns when you show Daily Steps again.

## v3.10.1230
- **Reports: fewer cards, nothing lost.** Sleep now lives inside Sleep & Ketosis (one card with a Sleep part and a Sleep and your food part; each part still appears only when it has data, and the card appears when either does). Treatment Analysis and Treatment Sessions are one card, Treatment Analysis & Sessions. Ask AI and Query Builder are one card, Ask about this period. Export & Share is now called "Make a report to hand to someone". Every merged card keeps show/hide and reorder; Query Builder, Treatment Sessions and Sleep keep their own fold. If you had rearranged or hidden these cards, your layout is kept for the cards that remain.

## v3.10.1228
- **Settings > Data: Phone to phone (QR) now sits inside Export, import & backup**, so everything for moving data between phones and files is in one card. Restore from backup stays its own card because it replaces your data. The Data tab is now five cards: Export, import & backup; Restore; Sync Wearable Data; Manual Entry; Missing Data. Nothing is removed; the QR section keeps its own show/hide fold, and the Backup & restore topic chip still reaches it.

## v3.10.1227
- **Settings > Data: Wearable History and Add New Device now sit inside the Sync Wearable Data card**, with the manual-pipeline section that was already there. One wearable card instead of four; Backup, QR, Restore, Manual Entry and Missing Data are unchanged (Restore stays its own card because it replaces data). Nothing is removed or renamed. If you had rearranged this screen, your order is kept; the two folded sections just stop being separate cards.

## v3.10.1226
- **Share by QR now carries all your own data.** Stock, shopping list, recipes, food library, history (days and strength log), routines, supplements, symptoms, treatments and their sessions, lab results, and (only if you tick it) settings, profile, layout, report profiles and tableware. Wearable and other third-party history is left out (too big for codes). The receiving phone shows a preview, only adds (existing days and values are kept unless you tick a changed setting), takes a compressed undo snapshot first, and rolls back if a write fails. Blocked in demo mode.
- **Settings > Data lists Cupboards & stock and Shopping list** (one small .json each); importing that file opens the same preview as the QR codes.
- **Rows that can go by QR carry a QR tag**, and a "?" explains why the others do not: wearable history and the full backup are too big for codes, the backup also holds keys and your licence which must never pass through a camera, and wearable devices only describe one phone's connections. The QR screen help says the same.
- **Steps no longer show twice** on Move (the Steps chip and "more steps today" duplicate) and the Insights bar is consistent with the rest.
- **Demo meal picker** understands dairy, fruit, breakfast cereal, sweet, spreads and grain, so sweet examples look sweet.
- Tests p337-p341.

## v3.10.1225
- **Logging a recipe that makes more than one serving now asks how many you cooked, so stock matches the pot, not just the plate.** Pete: "When a recipe is for 4, stock needs to be for 4." The first time you log a serving of, say, a 4-serving recipe (no batch cooked yet), a dialog asks "How many servings of X did you cook?" (default: what the recipe makes). OK takes everything you cooked off stock (with the usual swap offer if something is out or short) and keeps the rest as leftovers, so a portion tomorrow takes nothing more off. Cancel keeps the old behaviour: only what you ate comes off. It never asks for a 1-serving recipe, when a cooked batch is already waiting, for past days, on edits, when undoing "ate out", or with stock counting off. It asks on every route: Log 1 serving, the suggested-recipe doorway, and the custom-servings prompt (whose review card used to lose the recipe, so the cooked batch was never taken into account; it now carries it). The "Cooked a batch" button and this dialog share one routine (`mhStockCookRun`); `appPrompt` gained an optional Cancel callback. Test p332 (new); p209 and p261 updated for the new question; p212, p216, p217, p22, p162, p262, p263, p265 re-run. Not run: the full sweep.

## v3.10.1224
- **Read aloud no longer cuts off mid-sentence on Android.** The speech "keep-alive" (a pause then resume every 8 seconds, a desktop Chrome workaround) ends the speech on Android phones, so Ask AI stopped after a few words ("...your HRV has been quite"). The read-aloud buttons no longer use it, and read in shorter pieces. Cook Mode narration keeps it unchanged. Test p331 models an engine that dies on pause, which the earlier test did not.

## v3.10.1223
- **Weight chart fix.** On the Trends weight chart the lowest point of the axis could never go below 80 kg, so anyone weighing under about 80 kg saw an empty chart (the line was off the bottom). The axis now follows your readings. Found while recording the charts video.

## v3.10.1222
- **Regular on the shopping list too.** In Edit mode every list row has the same "☆ Regular / ⭐ Regular" button as the cupboard shelf, with the same effect (a regular stays on your list after every shop). The row's controls now sit together on a line under the name so a name is never squeezed.
- **Long names on the shelf** stop at two lines (full name on hold) so the buttons stay in place.
- **The "logged for 19:00" line on the tiles clears itself** as soon as that time passes.
- **Journey and Body composition** keep a hidden or folded state when moving from Trends to Move (once).
- Removed the unused "The ones I use most" view and its code.

## v3.10.1221
- **Read aloud reads everything.** A failed or silent chunk used to end the whole read (Ask AI stopped after one line). It now moves on to the next chunk. Applies to every read-aloud button.
- **One date range everywhere.** Reports, Trends, Move, Compare Metrics (and the Treatment and Statistics pickers) use the same chips (7 Days / 30 Days / 90 Days / All / Custom) and the same From / To boxes, always filled in (default last 12 months), applied as soon as you pick a date. Chip text no longer wraps. 90 Days added to Reports, Trends and Compare Metrics.
- **Fasting, Sleep-ketosis, Weight protocol and Treatment cards follow the Reports date range** like the rest.
- **Long explanations sit behind a ?** On the report cards any text over about three lines is hidden behind "More detail ?"; short lines stay in view.

## v3.10.1220
- **History tags: only real ones.** The edit-day tag picker no longer offers tags written by the watch/phone import ("device data", "Steps 8000", "8123 steps", sleep, HRV, SpO2).
- **Custom date range on Exercise, Body composition and Your Journey (Move).** A Custom chip shows From / To dates, remembered per card.

## v3.10.1219
- **How many to buy each time it runs low.** Each cupboard item has "How many packs to buy each time it runs low" (3 for milk, 2 for bread). When it goes low the list says "3 × Milk" on its own, and finishing the shop offers 3 packs as the amount bought. It autosaves with Undo like the other fields.

## v3.10.1218
- **Exercise, Body composition and Your Journey now live on Move**, each with its own 7 / 30 / 90 days / All chips, ▲ ▼ 👁 like the other Move cards, and a note saying why when there is nothing to show (a card never just vanishes). They are gone from Reports and Trends, which are lighter for it. Body composition also draws muscle and fat over the range you choose. Cards redraw as soon as you change the range or log something, and a saved Move order keeps its place with the new cards at the end.
- **Shopping list quantities: "2 × double cream".** Each row has a count: type "2 x double cream", use the − / + in Edit, or let two planned meals needing the same ingredient count it twice (refreshing never double counts). Saved lists and list imports keep the count, and finishing a shop offers 2 packs as the bought amount.
- **Receipts and lists from more file types.** Choose a file: text, CSV, PDF, Word (.docx) or a picture (read with the AI, check each line). Old .doc files say to save as .docx or PDF.
- **Keeping another phone in step.** One file now carries your stock and shopping list (shared by WhatsApp or email where the phone offers it, otherwise downloaded). Receiving replaces the other phone's stock and list after asking. New 🔄 Other phone tile on the list screen explains it.
- **Put stock back from a backup** (My cupboards > Import stock accepts a full backup file; only the stock is taken).
- **"The ones I use most" box removed**; **Birthday tag retired** (it is a Social event); **History edit tags are live.**


## v3.10.1216
- **"The ones I use most" box removed** from My cupboards (it counted ingredients inside saved meals, so it listed things like Fried Egg); Add foods already does that job.
- **Birthday tag retired** (it is a Social event). Days already tagged Birthday keep it and still show in History; Manage tags > rename it to Social event to merge.

## v3.10.1215
- **Shopping complete dialog tidied.** "Keep list" is gone (Saved lists already do that) and the cancel button now reads Back like every other dialog.
- **PDF receipts are accepted** in the receipt import (PDF.js 3.11.174, Apache-2.0, bundled under lib/). Text-based PDFs only; scanned ones still need a photo.
- **Pack-size wording clarified** so it is clear whether a figure is the size of one pack, a portion or what is left.
- **Reports date range applies straight away** to the Exercise and Sleep cards instead of waiting until you leave and come back.
- **GBM monthly summary and Ask AI now know your age, sex, height and weight** (one profile line in the AI context).
- **Your Journey has a Fat chip** for the fuller picture.
- **History edit: occasion tags are live.** The picker was a frozen list; it now also shows every tag in use on any day (custom ones, renames and merges from Manage tags) and drops deleted ones, matching the Log tab.
- **Ask AI keeps the answer area on screen while it thinks**, so the page no longer jumps to the top.

## v3.10.1214
- **A planned meal can no longer vanish.** With "Trust my plan: log it automatically at the time" ticked (or tapping Ate it), an overdue plan from an earlier day is logged into that day in History. If that day was not in History the plan was removed and nothing was logged, so the meal and its figures disappeared. Now the plan stays, says why, and is left for you to answer (Changed it / Skipped); auto-log skips it.

## v3.10.1213
- **Add foods: "Needs details" and "No amount yet" were the same list, so "No amount yet" is gone.** "Needs details" covers a food with no amount, reorder level or serving. Foods you have not put in My cupboards yet stay under "Not in my cupboards" and are no longer repeated under a second name.
- **Herbs, spices and other never-run-out foods are left out of "Not in my cupboards" and "Needs details".** It uses your Stock rules > Never runs out list. A small line says how many are hidden, with a Show them button (and Hide them once shown). Count one yourself and it is treated like any other food.

## v3.10.1212
- **Today's tiles say how much of the day is logged for later.** A meal already in today's log but timed for later (a bar logged for 19:00) is counted in the tile straight away; the small line under Calories, Protein, Carbs and Fat now adds "includes 162 kcal logged for 19:00". It sits beside the existing "+N planned" line when you have both. Same wording style, only for today.

## v3.10.1211
- **"On your shelf" (Add to the list, Non-nutritional) now only shows what is NOT already on your list.** Items already on the list (and any in Filtered) no longer appear there with an ON LIST tag; if everything is already on the list it says so.

## v3.10.1210
- **Putting several Filtered foods back now walks you through them.** Tick as many as you like and press Put back on shelf: any that still need details open one at a time ("Food 2 of 8 to complete"), same form each time, with Next food / Finish and Stop here. It will not move on while the food is missing something. Foods already complete go straight back. The result names every food put back and says which are low and now on your shopping list.

## v3.10.1209
- **History's ate-out button now looks exactly like Today's.** It used a different version of the plate emoji (solid and colourful) from the outline plate on Today's log. Same character now.

## v3.10.1208
- **Mark an earlier day's meal as eaten out.** The 🍽️ "ate out" button from Today's log is now on every entry in History too (when cupboards & stock is on). Tap it on a takeaway or restaurant meal and what it took off your stock is put back (only stock counted before that meal, as always); tap again to take it off after all.

## v3.10.1207
- **New foods are checked against My cupboards the moment they reach the Library.** Whenever a save adds a food that My cupboards does not know (Add Food, logging a new food, a recipe's new ingredients, imports, voice batches), you are asked once for the whole batch: complete the stock details now, or later. Later (and now, until you finish) puts them in Filtered with 0 stock, so they cannot reach your shopping list. In Filtered each shows what it still needs (how it is counted, reorder level, shop) with a Complete button, and Put back on shelf only releases a food once those are filled in (where it lives is Cupboard unless you change it, so it can never be missing). Never triggered by starter foods, a restore, a rename, a demo, or more than 50 at once (use Library Tools: Library foods → cupboards).

## v3.10.1206
- **One-off: put every Library food that has no stock entry into My cupboards as filtered, with 0 stock.** New Library Tools button "📦 Library foods → cupboards (filtered)". It asks first with the count, adds them with 0 stock held back from your shopping list (they show under Filtered, grouped by aisle), and has an Undo. Foods whose Library portion has no g or ml are left out, because how they are counted is never guessed. Shop, reorder level and where it lives stay empty for you to fill in as you release each one.

## v3.10.1205
- **Library Tools: "+ Add Food" is now "+ Add Food Manually".** Same button, clearer name next to the voice and import tools.

## v3.10.1204
- **The fasting "taken with meds" food is now recognised by its words, not its exact spelling.** With "MCT oil" set, an entry called "MCT C8 Oil (15g)" still restarted the fast, because the whole phrase "mct oil" has to appear in a row. Now every word of what you typed must appear in the entry, in any order, and the usual-amount limit still applies. So "MCT C8 Oil" no longer breaks your fast.

## v3.10.1203
- **Typing in Add to the list no longer opens every shut aisle.** The "Search ingredients" box (and the other add boxes) were opening all of your closed aisles on the list while you typed. Now only searching the list itself ("Search your list") opens them; your open and shut aisles stay as you left them.

## v3.10.1202
- **Aisles keep their open/shut state when another shop's items appear.** Open aisles were shutting by themselves the moment a second shop had something on the list, because the remembered state was filed under a different name once there was more than one shop. Aisles are now always remembered per shop, and what you had open before is kept.

## v3.10.1201
- **Non-food shelf rows line up.** On the "On your shelf" list, the Regular and Add buttons no longer stretch over the item name. Every row has the same layout: name, Regular, then either ON LIST or ＋ Add in a fixed-width spot.

## v3.10.1200
- **Removing a food from My cupboards can be undone.** Both remove buttons now keep a copy of the food with its counts: an Undo on the message for 10 seconds, and a "Recently removed" line under the shop chips in My cupboards (the last 30). Tap a food there to put it back exactly as it was.

## v3.10.1199
- **One set of scroll arrows on Library.** Library was showing its own ↑ ↓ buttons on top of the app-wide pair. Its old pair is switched off, so it has the same single pair as every other screen.

## v3.10.1198
- **Choose your default shop.** Once you have more than one shop, a "Default shop" dropdown under the shop chips lets you pick which one new things go to. Any shop can be the default, and if you delete the default shop the next one takes over (you can change it again at any time). Before this the first shop in the list was the default and could never be deleted.
- Fixed: "Put back" in Why are these on my list? after a shop was deleted could create doubled entries; those items now go to the default shop.
- Filtered shows a small "review before you shop" hint while collapsed.

## v3.10.1197
- **Filtered: ✕ on a running-low item means "not this week".** The item leaves the list but stays on your shelves and keeps counting; the list stops adding it, so it will not come back while you shop. A collapsed "Filtered (n)" section under the list count shows them grouped by aisle, with Select all / Deselect all, tick individual foods, and "Put back on shelf". A put-back food that is still low goes on the list as normal. Adding a filtered food by hand also releases it. Works for non-food items. My cupboards shows "filtered" instead of LOW on those rows. Other items (typed, usuals, added by hand) still just come off the list.

## v3.10.1196
- **A shop's ✕ means the same thing in all three places.** On the shopping list, My cupboards and Add foods it now hides the shop for now (same ✕, same confirmation, same "Hidden shops (n)" line to bring it back). Before, the ✕ in My cupboards and Add foods deleted the shop for good while the one on the list only hid it. Deleting a shop for good is now only under "Hidden shops" ("delete for good", with its confirmation), out of the way. A hidden shop disappears from the chips in all three places and comes back everywhere together. Tests p279, p284 and p296 updated; p297 added.

## v3.10.1195
- **The red "running low" tag on the list now only shows on entries that really came from running low.** Entries that were added by hand from Add foods or My cupboards said "running low" too, so foods with plenty in stock (jam at 200 g against a reorder of 100 g) looked low. They now carry no tag (the "Why are these on my list?" line says how they got there).
- **A shop can be hidden even when it has items on the list** (✕ beside any shop). It asks first, its items come off the list (nothing is deleted from your cupboards, and Put back works), and while it is hidden its low foods are not added. Bring it back from "Hidden shops" and anything low there returns to the list. Tests p289, p284 and p291 updated; p296 added.

## v3.10.1194
- **Shopping complete has a way out that leaves your cupboards alone.** With stock on, the box now offers "Just clear them: leave my cupboards alone", which empties the ticked items from the list without the add-to-cupboards review and without putting anything on the shelf. "Empty the basket" now says what it does: "then I choose what to add to my cupboards" (it never changed a count by itself; the review is where you confirm amounts, and you can skip all). Test p295 added.

## v3.10.1193
- **A "running low" entry now comes off the list when the food is no longer low.** Before, a food that went on the list while its count was 0 (or wrong) stayed there after you corrected the count, so foods well above their reorder level looked "low" on the list. Entries that are already stuck on your list are cleared the next time the shopping screen draws. Anything you ticked into the basket is left alone, and a food that drops low again comes back by itself. Test p294 added.

## v3.10.1192
- **Taking a group off the list can no longer lose something you need.** A food that is genuinely low (at or under its reorder level) comes straight back as "running low" after its group is taken off; only the ones that are not low go. The message says how many were kept.

## v3.10.1191
- **"Why are these on my list?" says when each group was added** (e.g. "added 23 Oct 14:02 to 14:09"), so a batch added in one go shows up as one batch, and the group formerly called "Chosen as Shopping list / Both in Add foods" is now "Added from Add foods or My cupboards".

## v3.10.1190
- **Foods bought at Heylo (or any shop) no longer sit on the list under Asda.** A food that moved from "no shop" to a shop kept its list entry under the old default shop, so the shop looked empty (and could be hidden) while its items were still on the list under Asda. List entries that came from your cupboards now follow the food's shop, for existing entries as well as new ones. A shop that gets its items back shows again by itself. Test p291 added.

## v3.10.1189
- **Shopping and My cupboards now use the app's own controls instead of their own.** (1) All the filter and shop chips (All / Fridge / Freezer / Cupboard / Low / Use soon, the shop chips, ＋ Shop, the Shopping list / My cupboards switch, the Add foods filters) are the same rounded pills as This Week / Month / All, with the same selected look. (2) The ▲ ▼ 👁 ▾ hide controls on the My list, Add to the list and My cupboards cards sit on the title row like every other card. (3) The Import / My usuals / Quick list tiles are the standard button size and centred. (5) The shop ✕ is the same pill, tucked against its chip and no longer red. The aisle bars were left as they are (nothing else in the app groups the same way).
- **On a Needs details row, how a food is counted stays a dropdown (g / ml / each) after you type an amount.** Before, it turned into plain "counted in g" and could only be changed in the full edit form. Changing it asks first, because that clears the food's amounts. Test p290 added.
- Old tests p210, p211, p216, p239 and p274 set to the old single-page layout (they predate the separate panes).

## v3.10.1188
- **The clear ✕ on every Shopping and My cupboards search/type box now matches the Log box**: the same bordered 22px square with a thin ✕, always shown, at the left inside the box, with the text indented. Before, mine sat on the right, only appeared once you typed, and the list search had a second one beside it. The phone's own built-in clear mark on search boxes is hidden so there is only one. Test p285 updated.

## v3.10.1187
- **On the shopping list the ✕ beside a shop now means "not shopping here this week", not delete.** It only shows on a shop with nothing on the list, and hides that shop from the list screen. The shop, its usuals, its history and the cupboard foods bought there are untouched. Hidden shops sit under "Hidden shops (n)": tap one to bring it back, or use its ✕ there to delete it for good (with the usual confirmation). A hidden shop comes back by itself if something is added to it. Permanent delete is also on My cupboards and Add foods, as in 1181. Test p289 added.

## v3.10.1186
- **On a food that needs details, the "Where does it go?" button that said "Cupboards" now says "Shelves"**, so it no longer reads like the "Kept in: Cupboard" box above it. Nothing else changed.

## v3.10.1185
- **Removed the pinned Shopping list / My cupboards switch (v3.10.1183).** It floated over the content and hid the top of the search box and the Use soon bar, which is not how any other screen works. The switch is back to being part of the page; the standard ↑ button takes you to the top where it is. Test p287 removed.

## v3.10.1184
- **The four Today tiles (Calories, Protein, Carbs, Fat) show what your planned meals would add**, as a small line under each, e.g. "+162 kcal planned · 2,022 kcal total". It uses the same planned meals as the Meal plan card (today's and overdue ones), the figures stored with each planned food (nothing estimated), and net carbs if that setting is on. No planned meals, no line. Test p288 added.

## v3.10.1183
- **The Shopping list / My cupboards switch stays pinned at the top of the Shop tab.** Once you were down a long list or cupboard there was no way back to it without scrolling to the top. Test p287 added.

## v3.10.1182
- **Fixed the search box spilling over the Add button.** The clear ✕ wrapper (v3.10.1179) stopped the box filling its row, so it ran over the Add button and the ✕ was hidden. The box now fits its row and the ✕ appears inside it as soon as you type. Test p285 added.

## v3.10.1181
- **Add a non-nutritional item from the shopping list and it is also put in My cupboards** (if it is not there already; the message says "and to your cupboards" or "already in your cupboards"). Plain foods are not copied. Adding from the cupboards behaves as before.
- **Shops can be created and removed from the shopping list, My cupboards and Add foods.** Every shop except the first has a visible ✕ in all three places. Removing one asks first, names the list items that come off and the cupboard foods that lose that shop (the foods stay in the cupboards, with no shop).
- Test p284 added.

## v3.10.1180
- **A food you add or edit in My cupboards is shown to you afterwards.** With aisles closed by default, a food added from "＋ Add a food" (including "as non-nutritional", e.g. washing-up liquid) went into the cupboards but sat inside a closed aisle, so it looked as if nothing had happened. Back and Add to my cupboards now return to My cupboards with that food's aisle open, scrolled to it and flashed. The other aisles you had open stay as they were. Test p283.

## v3.10.1179
- **An ✕ to clear every typing and search box** on the Shopping tab (Add to the list, search your list, Add foods search, cupboard search, ingredient search, usuals). It appears once there is text in the box and empties it.
- **An ✕ on every cupboard row** removes the food from My cupboards (asks first, your shopping list is not touched). The 🗑 stays and still means "used up or binned".
- **＋ Shop in the cupboards pane** (next to "Show what is bought at"), so a shop can be added from there too. Test p282.

## v3.10.1178
- **Adding something to the list now shows you where it went.** Since aisles start closed (1172), "Added" gave no sign that the item was there, and adding it again said "Already on the list" with nothing to see. Now the message names the item and the shop list it is on ("Added Washing up liquid to your Asda list", or "... is already on your Asda list (ticked, in the basket)"), its aisle opens, and the page scrolls to the row and flashes it. Searching your list also opens aisles that match. Test p281.

## v3.10.1177
- **The Shopping tab is two separate panes: 🛒 Shopping list and 🏠 My cupboards.** A two-button switch at the top shows one at a time (the list pane has My list and Add to the list; the cupboards pane has My cupboards), so nothing stacks into one long page. The one you were on is remembered after a reload and when you come back. Each pane keeps its own ▲ ▼ 👁 ▾ controls. Test p280. (Tests that look at both sections together set a test-only "both" mode.)

## v3.10.1176
- **＋ Shop on the Add foods screen.** A new shop can be added right where you pick the shop (next to Asda and Heylo); it is added and chosen at once, so what you add next goes to it. Test p279.

## v3.10.1175
- **An X on every food in the Add foods lists removes it from My cupboards.** For foods you do not want tracked (a typo, something you no longer keep): ✕ on the row, then Remove to confirm. The row goes, the counts update, and your shopping list is not touched. Test p278.

## v3.10.1174
- **"Needs details" and "No amount yet" are to-do lists with no ticking and no pop-up.** Each food's own row already holds Have now, Reorder at, One serving, Bought at and Kept in, so the tick boxes, Tick all shown and the bottom bar are gone from those two views.
- **Each food asks "Where does it go?" on its own row, and it is required.** Three buttons, **Cupboards**, **Shopping list** and **Both**, none pre-selected. Pressing one applies it to that food at once (Cupboards starts counting it, Shopping list puts it on that shop's list, Both does each). A food leaves the list when its amounts are filled in and one is chosen; until then the row says "choose one to finish this food". If a food has no unit yet it asks how it is counted first.
- **The tick bar (other views) names the foods ticked** on its first line, and is a single short strip. After "Add to my cupboards" the screen jumps to Needs details to fill in amounts, and ticks clear. Tests p278, p251, p273, p276.

## v3.10.1173
- **A food leaves "Needs details" (and "No amount yet") the moment it is complete.** Fill in how much you have, when to reorder and one serving and the row fades off the list; the "N shown" and "Needs details (N)" counts update without redrawing the page, so you can work straight down the list. Test p278.
- **The tick bar stays small.** Ticking foods now shows one slim strip (count, Untick all, and the three buttons Add to my cupboards / Put on the list / Both) instead of a panel that covers the list, so Tick all shown and ticking several foods is usable. The explanation, the shop and where-kept pickers, and the single-food amounts sit under a "More" line, closed by default. The buttons wrap rather than overflow on a large-text phone. Tests p278, p272, p273, p251.

## v3.10.1172
- **My list and My cupboards open with every aisle closed.** Aisle sections (Fruit & veg, Meat & fish, Dairy & eggs, Cupboard and so on) start shut, so you see the headings and counts and open only the one you want; what you open is remembered (and Close all / Open all still work). Searching the cupboards shows its matches as before, "Use soon" stays open, and tapping a Use soon food opens just its aisle. A tap on a closed aisle now opens it (it would have closed it again on first tap, which the new test caught). Tests p277, and p197 and p225 now open the aisles they look inside.

## v3.10.1171
- **Add foods bar slimmed down for a phone.** The bar now shows the count, the three actions side by side (**Add to my cupboards**, **Put on the list** and a new **Both**), and tucks *Bought at* and *Kept in* behind a "change the shop or where it is kept" line. Have now / Reorder at appear only when exactly one food is ticked, because an amount cannot mean the same for several foods (the others get their amounts on their own rows via Needs details). Ticks now stay after an action so a second action can follow; Untick all clears them. The buttons keep clear of the floating scroll arrows. Tests p276, p273, p272, p251.
- **Use by can be cleared.** A "Clear the date" button appears under the Use by date, and picking the same date again after clearing it now saves. Test p276.

## v3.10.1170
- **Add foods no longer lists the same product twice.** If you already hold "Cauliflower Rice", the library's "Cauliflower Rice (Asda)" is the same food under a shop's name, so it is hidden from the Add foods list (the same comparison the log matching already uses: brackets and the word Asda ignored). A line says how many are hidden and why, with a **Show them** button; typing the exact name still finds it, and Tick all shown never ticks a hidden food. Two variants where you hold neither are both shown. Test p275.

## v3.10.1169
- **My cupboards: see what is in each shop.** A "Show what is bought at" row (All shops, Asda, Heylo, No shop, each with a count) filters the cupboards by shop, together with Fridge / Freezer / Cupboard / Low / Use soon, so you can check every food is under the right shop and tap one to adjust its stock. It is remembered. Test p274.

## v3.10.1168
- **Add foods bar: set Have now and Reorder at for everything ticked.** Two optional boxes in the bar, in each food's own unit (g, ml or each); blank keeps what each food already has. Nothing is guessed. Test p273.

## v3.10.1167
- **The Add foods bar says what it will do.** It now states how many are ticked and which shop they are for, with a **Bought at** picker right in the bar (so you can switch to Heylo without scrolling up), and a plain line explaining the two buttons: Add to my cupboards starts counting their stock; Put on the list only adds them to that shop's shopping list. Test p272.

## v3.10.1166
- **The shopping list and My cupboards now keep their folds.** Closed aisle groups, Close all / Open all, the Use soon fold and its Show all, and closed groups on the shopping list were held only in memory, so a reload or the app restarting put everything back. They are now remembered on the phone. Test p271.

## v3.10.1165
- **Untick all now really unticks, and the bar can be closed.** On the Add foods screen, Untick all only cleared the rows currently shown, so a ticked food hidden by the search (or a filter) stayed ticked and the bar never went away. It now clears every tick, and the bar has a ✕ that does the same. Test p255 covers a tick hidden by the search.

## v3.10.1164
- **My cupboards: Add foods is at the top, and Close all / Open all.** Pete only found Add foods after collapsing every aisle group. There is now a big **➕ Add foods** button at the top of the card, above the search box. **Close all / Open all** shut or open every aisle group and the Use soon list in one tap. The Use soon list shows five rows with **Show all (15)** / **Show fewer**, and folds from its heading. Test p270.

## v3.10.1163
- **No more Termux for starting or updating.** Pete had to open Termux and type `mhstart`. A web page can't type into Termux (Android doesn't allow it), so the app now uses what can work. The offline notice, the server badge and the failed-sync message offer **Start the server**: it shows a "Server restarting" box with an OK button and opens the MaxedHealth Sync launcher (which already starts the server and brings you back), while watching for the server to answer. The update banner and "Check for updates" now offer **Update now**: the app asks its own server to run the update script (new `POST /update-now`), shows "Updating", waits for the server to restart on the new code and reloads. If the server isn't running, Update now starts it first. The old Termux command stays tucked away under "Still stuck?". The box only says what is really happening (it says "up to date" if nothing needed installing, and says so if the server doesn't come back).
- Needs a real-phone check of the launcher hand-off (it can't be tried here). p269 covers the rest; p74 updated.

## v3.10.1162
- **The Add foods screen no longer buries you.** The big "Tick all shown / Add to my cupboards / Put on the list" bar sat over the rows all the time, even with nothing ticked. It now only appears once something is ticked (with Untick all), and "Tick all shown" lives beside the "shown" count above the list. The search box is pinned at the top of the screen, so wherever you have scrolled in a long list you can type "heylo flat" without scrolling back up.
- p255 updated for both.

## v3.10.1161
- **A typed daily step total no longer disappears.** Pete typed 10k and it wasn't kept. The most likely cause: the next sync of watch data for today wiped the typed figure even when the watch had counted fewer steps, though the box promises "used until your devices report the same or more". It is now only retired once the devices report the same or more. Test p268 (could not reproduce a plain loss locally, so a sync clash is the suspect).

## v3.10.1160
- **The Add box on the shopping list is now the search.** Pete couldn't find where to search for Heylo Flatbread: the box said "Type an item" and just added his words as plain text, with the real search tucked away on a small button. Now it says "Search or type a food", and as you type, matching foods from your cupboards and library appear right under it. One tap puts the food on the shop you have selected. A library food not yet in your cupboards also opens the stock form with that shop already filled in, and returns you to the list. A name that matches nothing offers "New food" on the same shop. With stock off the food simply goes on the list.
- **Removing a mistake is one tap.** Every list row now has a ✕ (no Edit mode needed) and a 6-second Undo.
- Test p267 locks both in; p197 updated for the new wording.

## v3.10.1159
- **Logging now understands spoons on millilitre foods and ounces/pounds on gram foods.** 1 tsp = 5 ml, 1 tbsp = 15 ml (as cooking already did), 1 oz = 28.35 g, 1 lb = 453.6 g. Spoons on a gram food, cups, slices and anything on a counted food are still left alone, since they would need a density or size you haven't given. Locked in by p264.

## v3.10.1158
- **More stock tests (p262–p266) found four real faults, now fixed.**
  - **With stock counting off, some things still moved counts.** Cooking a batch, binning/adding stock and deleting or editing a logged entry changed counts even when counting was off. Now nothing counts while it is off, and switching it back on picks up exactly where the counts were left.
  - **Tapping Shopping complete twice stacked two questions.** A second tap now does nothing while the first question is open (same for any identical confirm box).
  - **Moving a food to another shop left it on the old shop's list.** Changing "Bought at" (cupboard row or edit form) now takes the food's place on the list with it, once; count, reorder, pack and history stay as they were.
  - Tests also lock in: a whole simulated week with expected counts worked out independently; unit traps (kg, l, counts convert exactly; spoons, cups, ounces, slices and weights on a counted food change nothing); double taps never count twice; phone-to-tablet transfer and a mid-shop backup restore arrive exactly; foods with no amount yet count as available for recipes and ideas (only the strict setting excludes them).

## v3.10.1157
- **Scenario tests found three real gaps, now fixed.** Pete asked for end-to-end scenarios (a recipe with everything in, a recipe with substitutes, stock going down for a recorded item, stock going up, every way in and out). Each step is checked against arithmetic done in the test (new test p261). It found:
  - **Logging from a barcode or Open Food Facts result never took stock off.** The food was saved as "Name 30g" with the amount baked into the name, so it could never match the cupboard item "Name". The name is now bare and the amount sits in the amount field (the History line reads the same).
  - **Cooking a batch ignored millilitre foods even when you had given a density.** It now takes them off using that density (grams to millilitres only with a figure you gave; never guessed). Eggs and other counted foods, where grams cannot become a count, are still left alone and named.
  - **Cooking a batch ignored substitutes.** If an ingredient is out or short and a like-for-like swap is in your cupboards, it now asks "Whole Milk is out or short, and you have Oat Milk. Take that off stock instead?" Yes takes the swap off; No leaves it alone. Nothing is asked when the original is in.

## v3.10.1156
- **Shopping works the same whether stock counting is on or off.** Pete: on/off only decides whether amounts are tracked; the list, regulars and saved lists are for everyone. **Shopping complete** now asks how to finish: **Empty the basket** (with stock on, the bought food goes to the stock review and non-nutritional items to the shelf, as before) or **Keep the whole list for next shop** (everything unticked and still on the list, back to how it was before checkout). With stock switched **off** there is no reorder level to bring a food back, so every regular stays on the list, food or not; with stock on, food regulars come back through their reorder level and non-nutritional regulars stay. **Fixed a leak:** with stock switched off but items still on the shelf, finishing a shop could still open the stock review. Saved lists do not depend on stock (checked, tested with it off). **Three more browser pop-ups replaced** with the app's own box, since a browser can swallow them and leave a button doing nothing: Add a shop, Name this saved list, Rename a saved list. Tests p260 (new), p205, p212, p214 updated.

## v3.10.1155
- **One way to add a food to your cupboards, from wherever you are, and back again.** Pete's tweaks: the cupboard search, a library entry and a barcode / Open Food Facts product now all open the same stock form with everything known already filled in, and bring you back to where you were afterwards (the search as you left it, the Library, or the Log). **From the cupboard** the shop is already known: it is the one highlighted. **From the library** (new **📦** button on each ingredient) the shop is taken from the title if it names one ("Asda Double Cream"); otherwise the form asks **Which shop?**, with your existing shops and **＋ New shop…**. It will not add until a shop is chosen. The serving comes from the library portion or the product's own data, the pack size from the product's quantity, and the form asks for anything missing; nothing is guessed. A barcode or search product now opens this form rather than being created silently. **With stock switched off** the food is simply put on that shop's list. Tests p259 (new), p258 (updated).

## v3.10.1154
- **A product found by barcode or Open Food Facts can go straight into your cupboards.** On the amount screen (after a scan or a name search) there is now **📦 Also keep this in my cupboards** (ticked after a barcode scan, because you are holding the product; unticked after a name search). Whichever way you finish, Log or Save to library, it creates the cupboard item under the same name, so logging takes food off it. The pack size comes from the product's own quantity text (400 g, 1.5 L, 75 cl and so on) and the serving from the product's serving size; if the text is anything else ("6 x 60g") nothing is guessed. How much you have and the reorder level stay empty and show as Needs details. An item you already keep is never overwritten, and the tick is hidden with stock switched off. Test p258.

## v3.10.1153
- **Non-nutritional regulars stay on the list; the rest go back on the shelf.** Pete: toilet roll is a weekly regular, hairspray is once a month. On the Non-nutritional shelf (Add → Non-nutritional) every item now has a **☆ Regular** button. A regular is put on the list straight away and, after **Shopping complete**, stays there unticked in the collapsed Non-nutritional block, ready to open at the checkout next time. Anything not marked as a regular leaves the list and lives on the shelf, to come back when you flag it low. Switch ⭐ off and it behaves like the rest. Removing it from the list does not change whether it is a regular. Food is unchanged: it leaves the list when bought and returns when stock reaches its reorder level. Test p257.

## v3.10.1152
- **No food reaches the shopping system half-filled without saying so.** Pete's point: adding a food to a shop only helps if the app also knows how much you have, when to reorder and what one serving is, whichever way the food got there (library, receipt, CSV, list, by hand). Until it has an amount and a reorder level a food can never show as running low. Every food with something missing now says **Still to add: how much you have, when to reorder, one serving** on its row, there is a **Needs details (n)** filter at the top of Add foods, and the cupboards card reads "Check the cupboards (n need details)" and opens straight to that filter. After **Add to my cupboards** the screen switches to those foods at once and says how many. Hand-marked non-nutritional items are exempt. Nothing is filled in for you. Test p256.

## v3.10.1151
- **One "Add foods" screen: pick the shop, search, tick, one bar.** Pete found the cupboard and shop screens hard to use: search boxes that did not look in the library, buttons above the list and more below it, and two Import buttons worded differently. Check the cupboards is now **Add foods**. At the top are **all your shops**, whether or not they are on this trip's list; the highlighted one is where everything goes (picking a shop here does not change the list you are shopping). Search takes words in any order ("flatbread heylo"), and when nothing fits every word it shows the closest names and says so. **＋ Add "x" as a new food to Heylo** sits right under the search box. The **bar at the bottom stays on screen while you scroll**: count ticked, Tick all shown, Untick all, Kept in, **Add to my cupboards** and **Put on the list**. Below the results is **More ways to add** (Import, usuals, quick list, recipe, saved lists). Find foods and More ways each have show/hide and reorder, remembered. The cupboards card's receipt button is now simply **📥 Import**, worded like the Add box one; the import screen itself still asks what the import is for. Tests p255 (new), p251, p226, p244 updated.

## v3.10.1150
- **Foods saved as "1 serving" now show up in the cupboard search and shop pickers.** Pete's Heylo Flatbread was in his library but the search said nothing matched. Any library entry saved with the portion "1 serving" was treated as a meal, and for a meal the app offers only the ingredients inside it; a single product has none, so it vanished. A saved entry with no ingredients inside is now counted as a food in its own right. Real meals still offer their ingredients as before. Test p254.

## v3.10.1149
- **Add a brand-new food straight from the cupboard search.** Pete wanted "Heylo flatbread" in his Heylo shop. The obvious route, typing it into the search on Check the cupboards, found nothing and stopped there, because that screen only lists foods the app already knows. When what you typed matches nothing, a button now appears: **＋ Add "Heylo flatbread" as a new food**. It opens the new-food form with the name filled in, and if a shop's name is in the text (Heylo) that shop is already chosen. Say how it is counted (g, ml or each) and add it. Nothing is guessed. Test p253.

## v3.10.1148
- **The Logged card now says what is left in your cupboards.** Pete asked where the stock figure was after logging Asda double cream: the app took it off quietly and only a brief toast said so. Under the totals the card now shows, for each food that really came off stock, a line like "📦 Stock left: Double Cream (Asda) 350 g", with "(running low)" at or below the reorder level and "(all used)" at zero. Nothing is shown with stock switched off, for foods not in your cupboards, or where the amount could not be read (those still get the existing message). Test p252.

## v3.10.1147
- **Pick several foods at once and send them to a shop (the "Heylo" flow).** Pete wanted to filter his foods by a word, tick them all or one by one, put them in a shop and say where they are kept. Shopping → Check the cupboards (also reached from the Add box with **🔍 Search my foods and pick several**) now has a tick on every row, **Tick all shown**, and a bar with **Bought at** and **Kept in** (cupboard, fridge, freezer, or leave as is). **Apply** sets them for every ticked food; **Put ticked on the list** adds them to the chosen shop's list. Each row also has its own Kept in. Only foods the app already knows are listed. A food with no known way of being counted (g, ml or each) is skipped and the count is shown, never guessed; give it a unit on its own row first.
- **With cupboards and stock switched off, none of this appears or acts.** Checking this I found three places that would have ignored the switch: Shopping complete putting non-nutritional items back on the shelf (which quietly switched stock on again), the stock note on shopping list rows, and the new search button. All three now respect the switch. Test p251 covers both on and off.

## v3.10.1146
- **💡 Ideas on a Use soon line opens Next meal idea with the food filled in.** Pete: pressing Ideas dropped him on the Today dashboard, where nothing showed. It now goes to the Log chat and opens Next meal idea with a new **Use up** box at the top, already holding that food (edit it, or press Ideas on other lines and they are added to the same box). **💡 Ideas using these** asks for suggestions built around what is in the box (your library and recipes, limited to what your cupboards can make; it says so plainly if nothing can use them), and choosing categories or Snack ideas uses the box too. Nothing is sent until you choose, nothing carries over between flows, and a plain Next meal idea or a typed request has no focus. The wrong-tab bug was mine: the old code switched to a tab name the app does not have, so it fell back to Today.

## v3.10.1145
- **Cupboard item screen: saves as you go, with an Undo that stays on screen.** Pete asked whether Save/Cancel are justified: the app mixes about 30 differently worded save buttons and 39 Cancels with roughly 215 fields that save the moment they change, and overwriting a figure and then wondering what it was is the real problem. This is the pilot for one rule: *changing something that exists saves as you change it; making something new has one clearly marked button.* On an existing item there is no Save and no Cancel. Each change is saved when you leave the box or pick a choice and a bar shows exactly what changed ("Saved: Stock now: 800 g → 500 g") with an **↩ Undo** button that stays until you go Back; Undo again steps back further, restoring stock, reorder level, pack and serving sizes, shop, where it is kept, how long it lasts and the use-by date. A value the app cannot read is refused with the reason and nothing is overwritten. **Back** replaces Cancel and never asks anything because nothing is pending. A new item still has one button, now worded "Add to my cupboards", and nothing exists until you press it. Remove (with its confirm) and Add to shopping list are unchanged. Other screens still use Save/Cancel; they will be moved to the same rule one at a time.

## v3.10.1144
- **Shopping complete no longer needs a browser pop-up.** Pete pressed "Shopping complete: empty the basket" and nothing happened. The button asked its question with the browser's own pop-up, and a browser can swallow those silently (it answers "no"), so the button did nothing and said nothing. It now uses the app's own confirm box ("Empty the basket" / "Not yet"), which cannot be suppressed.
- **A non-nutritional item you bought is not sent to the "how much did you buy" step and is not re-listed.** Non-nutritional things are flagged low by hand (the 🛒 button), never by a reorder number, so the automatic running-low list ignores them; they stay on the shelf when you complete a shop.
- **Use soon: the food's name takes you to it in the cupboard list.** Pete audits his pantry, fridge and freezer from that list. Tapping the (dotted-underlined) name opens My cupboards on the All tab with no search and every aisle open, scrolls to that food and flashes it.
- **List rows:** the stock note no longer repeats "running low" (the red tag already says it; the note now reads "1 left"), long names wrap, and the basket's "Put everything back on the list" button is styled like the other buttons.

## v3.10.1143
- **Use soon is one food per line, with a 💡 Ideas button.** Pete: the run-on paragraph "could be a lot better". Each food that needs eating now has its own line showing when and how much is left (for example "tomorrow · 400 g"), and a **💡 Ideas** button. Tap it and you land in the Log chat with the normal meal-idea suggestion (your library and recipes, limited to what your cupboards can make) asked to build around that food; if nothing in your lists can use it, it says so. Meal ideas still lead with the use-soon foods anyway.
- **The shopping list shows the stock behind each item.** A row that is on the list because it ran low reads "running low: 100 g (reorder at 200 g)"; one that is on the list for another reason and is in your cupboards reads "in stock: ...". Nothing is shown for foods you do not track, or for a food with no count, so nothing is guessed.

## v3.10.1142
- **Weight logged against a cupboard item counted in ml (or the reverse) is converted, using a figure you give once.** Pete logged 500 g of Asda double cream (the library holds it per 100 g) and got "could not read the amount": the receipt counted the cream in ml (2 x 600 ml) and the app would not turn grams into millilitres without a density. Now it asks once: "How many grams is 1 ml of it? (Water is 1...)". Your number is remembered for that item, 500 g then comes off as ml and every later weight converts by itself. Nothing is assumed: no answer, a non-number or an impossible one (25 g or more per ml) leaves stock alone. Same the other way for ml logged against a gram item.

## v3.10.1141
- **A logged food is linked to its cupboard item, and the link is remembered.** Pete: "the whole purpose of this is that it will match". When a logged food's name matches no cupboard item (even ignoring the shop brand, v3.10.1140), the app now looks for the one item whose name shares all its words ("Double Cream" and "ASDA Fresh Double Cream"). If there is exactly one, it asks once: "Is that the ... in your cupboards?". Yes takes the amount off now and remembers the pairing, so that food comes off the same item every time without asking. No leaves stock alone and is never asked again for that pair. Two or more candidates are never guessed between. Nothing is taken without your yes the first time.

## v3.10.1140
- **Logging a food takes stock off when the name differs only by the shop's brand.** Pete logged 1000 ml of Asda double cream and the cupboard stayed at 2000 ml: the logged food was "Double Cream" (or "Asda Double Cream") and the stock item "Double Cream (Asda)", so the names did not match and the app skipped it without saying. Names now match with any bracketed text and the word "asda" ignored, but only when exactly one stock item fits; two or more (say an Asda and a Tesco double cream) are left alone and a note says so. Anything else, such as "Single Cream", still does not match. Earlier logs are not re-applied.

## v3.10.1139
- **Non-nutritional things you buy now land on the shelf.** Pete imported cola, Irn-Bru, Vimto and sugar as a list marked non-nutritional; after Shopping complete they were nowhere, because only items already tracked in My cupboards were carried over and a list import never touches the cupboards. Now any non-nutritional item in the basket is put on the shelf (flagged non-food, no count invented) when you press Shopping complete, so it shows under Add > Non-nutritional and gets the 🛒 button. Foods are unchanged. Items already completed before this version are gone from the list and must be added again.

## v3.10.1138
- **Add > Non-nutritional shows what is on your shelf.** Pete: he had to type the name of a non-nutritional item without knowing what he already held. Choosing Non-nutritional on the Add card now lists every non-nutritional item in My cupboards, each with "＋ Add to list" (or ON LIST if it is already there); typing a new one is still below.
- **My cupboards always shows the Non-nutritional tab,** even when empty, with a line saying how to fill it. Typing a name in the cupboards search now also offers "Add as non-nutritional" next to "Add as a new food", so you can put one on the shelf from there.

## v3.10.1137
- **Non-nutritional stock you flag as running low yourself.** Pete: there is no way to police a reorder level for toilet roll, so he says when it is low. Each non-nutritional row in My cupboards has a 🛒 button: tap it and the item goes on your shopping list under its shop (the row then shows ON LIST). Tick it into the basket, Shopping complete clears it, and it stays on the shelf. No numbers are guessed or needed.
- **The Non-nutritional group on the shopping list starts folded.** Tap its header to open it; a fold you set yourself is remembered.

## v3.10.1136
- **Basket button renamed** so it cannot be mistaken for the import screen's Untick all: in "In basket" it now reads "Put everything back on the list". Same action.

## v3.10.1135
- **Untick all in the shopping basket.** Pete could not find one: Untick all lived only on the import review screen. Open "In basket" and the first button, "Untick all (put everything back on the list)", puts every ticked item back on the list. Nothing is deleted.

## v3.10.1134
- **Lines you switch to Non-nutritional on a receipt import are no longer left behind.** Pete marked about 20 lines non-nutritional and none reached the cupboards: a line the importer could not read kept an empty amount and stayed unticked, and Tick all skips lines without an amount. Switching a line to Non-nutritional now counts it in items (the receipt quantity, or 1; a weight or volume becomes a count, flagged "check how many"), ticks it, and files it as non-food. New button "Tick non-nutritional only" next to Tick all / Untick all. List imports keep free-text amounts like "2 bottles". Cause inferred from reproducing the steps; Pete's own phone data could not be seen.

## v3.10.1133
- **Add a non-nutritional item to the cupboards by hand.** Pete could not find non-food stock: it only came from receipts, and the Add a food screen had no way to add one. Type a name there and a second choice, "Add as non-nutritional (toilet roll, cleaning, pet food)", counts it in each, flags it non-food and keeps it out of the food library. The Non-nutritional chip then shows in My cupboards.

## v3.10.1132
- **Fridge life rules can use a whole section.** Pete wanted "fruit and veg 14". The rule form has a section picker (Fruit and veg, Fruit, Vegetables, Salad, Meat, Fish, Dairy, Bread) as well as words. Sections follow how the app already sorts each food; apples, bananas, grapes and lemons are filed as Other by the app's sorter, so those need their words typed in a rule. (Backlog: teach the sorter common fruit.)

## v3.10.1131
- **Fridge life by type of food, set by you.** Pete: cheese keeps much longer than the blanket 3 days, so every cheese showed "use soon". Stock rules > Fridge life by type of food: type words from the food's name ("cheese, cheddar") and the days it keeps; any fridge food with one of those words uses your number. A food's own length still wins, and nothing is built in or guessed. Dates the app worked out move by the difference (the bought date is kept); a date you typed is never moved; deleting a rule puts it back.

## v3.10.1130
- **Non-food stock is easy to find in Check the cupboards.** Pete asked where toilet roll and bin bags are. In the My cupboards card they are under the Non-nutritional chip (and All); in Check the cupboards they were mixed in with foods, and toilet roll was labelled "Oils & fats". They now say Non-nutritional, and a Non-nutritional filter chip shows only them (it appears only when you have some).

## v3.10.1129
- **Fix: a list import put 0 items on the list.** Pete added items to Asda and saw 0. In "A list to shop for" a food with no amount started unticked and Tick all would not tick it (the rule that a stock count needs an amount was applied to a shopping list too), so the button read "Put 0 items on my list". Every listed line now starts ticked and Tick all ticks them; stock imports still need an amount.

## v3.10.1128
- **✨ Ask AI on an import row that is not matched yet.** Pete: "AI comparison needed before manual maybe?" A row with no match, or only a closest guess, has an **Ask AI** button. It sends the receipt line and the names of foods you already have (library and cupboards, never your numbers or health data) and the AI must answer with exactly one of those names or NONE. Anything else is thrown away, so it cannot invent a food. A good answer is shown with **Use this**; nothing links until you press it, and then the row turns green Matched. If the AI is unavailable it says so and you match by hand.

## v3.10.1127
- **"✓ Add this one now" on every import row.** Pete wanted the import to save as he goes. A ticked row with an amount can be put into the cupboards straight away; it then locks as "✓ Added to your cupboards" and the bottom button adds only what is left, so nothing is counted twice (also after a reload). The import is logged once for the duplicate warning. Untick/undo is not offered: fix a count in Check the cupboards.
- **CSV import rows show the same match state as the receipt import.** Each food row says "✓ Matched", "⚠ Check this" (a suggestion you have not confirmed yet) or "＋ New food". A row you have answered now stays on screen and turns green instead of disappearing, and the "need a quick look" count is only what is still open.

## v3.10.1126
- **An import in progress is saved as you go.** Pete: "we need it to be saving as we're going along". Every change on the import review (ticks, amounts, names, a Match pick, the shop, the date) is saved on the phone straight away. Leave the screen, take a call or reload, press Import again and the same list is back. "Start again" throws it away; adding it to the cupboards clears the saved copy. (Only the review step is kept, not the which-column-is-which step.) "Cancel" became "Leave it for now (saved)".
- **Fix: the ↑ button now appears on Shopping, including Check the cupboards.** The Shopping scroll area was the one view not reporting its scrolling to the shared ↑/↓ buttons, so ↓ showed but ↑ never did.
- **Edit entry is easier to close.** Pete needed several presses of Cancel in Today's log. I could not reproduce a hard fault, so this makes it forgiving: Cancel is a full finger-sized button, there is a second "✕ Close" at the top of both edit forms (single and per-ingredient), and the form scrolls to the middle of the screen when it opens, away from the screen edge and the floating arrows.

## v3.10.1125
- **Import rows show one clear match state.** Pete asked what actually tells him a line is matched: before, only a small grey caption changed. Each row now shows a green "✓ Matched" (picked by you, remembered, or a sure library match), an amber "⚠ Check this" when it is only the closest guess, or "＋ New food" when nothing matched, and a long matched name is shown in full under the box (test p230).
- **Fix: Cook Mode is readable on the light theme.** The Cook Mode screen had a fixed dark background but used the theme's text colour, so on a light theme the steps were dark on dark. It now follows the theme. Test p229. Found while recording the tour.
- **Recipe to shopping list now leaves off what is in your cupboards.** With the cupboards on, a counted food with some left (not low, not past its use-by) is not put on the list from a recipe or a meal plan, the checklist labels it "in your cupboards", and the message says how many were left off. Low, out, expired and uncounted foods still go on. Test p228.
- **Fix: ingredients land on the food of the same name.** An AI-suggested ingredient such as "Olive oil" could be matched to a longer, earlier library entry ("Sardines in olive oil, drained") because both scored 100%. An exact name (ignoring case and spacing) now always wins, and on a tie the closest name (fewest extra words) wins. Test p227. Found while recording the short tour.

## v3.10.1124 – A Shopping page that flows: sections, a compact cupboards view, one Import button
- Pete Spence, after trying the cupboards on his real phone: the Shopping page "looks haphazard", is "too fragmented", with "no collapse, no hide, no reorder", two import buttons that did different things, and a worry that a list of every food would be endless.
- **Three sections in one flow** (My list, Add to the list, My cupboards), each with the same title, ? help and ▲ ▼ 👁 ▾ controls; fold, hide and reorder any of them, remembered. The old two-area layout is upgraded, not lost. The buttons are an even two-column grid; Copy list moved into My list; Shopping complete only appears once something is ticked; Send / Receive stock and Turn off are small links.
- **My cupboards view.** Only the foods you hold (never the library); tabs All, Fridge, Freezer, Cupboard, Non-nutritional, Low and Use soon with counts (an empty tab hides itself); aisle headings that fold; tap a food to open it (amount, reorder, shop, storage, use-by) with **Add to shopping list** and **Remove from my cupboards**; a search that also finds foods you do not hold and adds them. "Tracked" is now "in my cupboards" everywhere.
- **One 📥 Import button** (Add to the list and My cupboards). It asks *What is this?* — I have just bought this (adds to the cupboards), Starting my cupboards (sets counts), A list to shop for (shopping list only, cupboards untouched) — and shows a *What can I import?* hint. A shop column and a food-or-not column in a table are understood. **The same receipt pasted twice is noticed** (fingerprint kept with the stock, newest 30) and nothing is counted again unless you tick *Add it again anyway*.
- **Non-nutritional** replaces "Not food" on every screen. Pete's example "COOK by ASDA Cook by Mediterranean Veg Mix 500g" now offers *Same as Asda Mediterranean Frozen Vegetables* (library match, tick off by default; a loose match is never linked for you), and everyday groceries (coffee, squash, bread, veg) no longer ask whether they are food; tea towels, toilet roll and the like still ask.
- Tests: new p223 (CSV library match), p224 (sections), p225 (cupboards view with a 300-food library), p226 (import purposes, shop and type columns, duplicate guard); p201, p207, p213, p218 updated. All mutation-checked.
- Known and left alone: the suggested 3-day fridge life makes every fridge food "use soon" until its own length is set (the Use soon tab shows this); the old CSV screen is no longer reachable from the UI (code and tests kept, see BACKLOG).

## v3.10.1123 – Meal ideas only use what you can make (stock-aware suggestions)
- Pete Spence: Next meal idea and Balance my macros "should only use ingredient suggestions containing items we have in stock or could substitute for a known valid substitution", so the menu never offers anything you cannot actually make.
- **One filter in one place.** Next meal idea, Balance my macros and the category picker all go through `suggestMealFromLibrary`, which now filters foods and recipes by stock *before the AI sees them*, so it cannot suggest what it was never shown. A footer on the result says so ("Only suggesting what you can make (N hidden…)") with a **Show everything** link, and if nothing in the cupboards makes a meal it says that and offers "Suggest from everything instead".
- **Three settings** (Stock control card): **Hide what I am out of** (default; foods you have not counted are assumed to be in the cupboard), **Only what I have counted**, **Off**. Stored in `mh_shopping_suggest_v1`, so it travels in backups. Nothing tracked at all means nothing changes.
- **Recipes** are offered only when every ingredient has its figures (calories, protein, carbs known) and is in stock, can be swapped, or the recipe is already cooked and waiting (leftovers count, and the AI is told).
- **Swaps are strict, never guessed:** a curated like-for-like list (hard cheeses, creams, milks, butters, oils, chicken cuts, white fish, nuts, leafy greens, onions) plus the existing word-overlap finder for brand and size variants; the swap must be a food you have counted and in stock, carbs no more than 2 g higher for the same amount and calories within 35%. Herbs and spices swap for each other. A missing swap beats a wrong one.
- **Herbs and spices** you have not counted always count as in the cupboard (a made-up default pack would drain on its own, which would be a guess). Count one and it is checked like any other food.
- **Stock rules** (Shopping > Stock control > ⚙ Stock rules, collapsed by default), suggested defaults that are all yours to change:
  - **Never runs out** (the magic porridge pot): the herbs and spices category plus salt and cream of tartar by name. Add or remove categories and foods. They are never counted and never go low, but they are still ingredients in recipes. A food you count yourself is checked like any other.
  - **Usual portion when none is set**, by category: herbs and spices 5 g (a teaspoon), oils and fats 15 g (a tablespoon), everything else falls back to 100 g (editable). Type g, ml, tsp or tbsp. A food's own portion or serving always wins. These only decide whether you have enough for a meal idea; they are never used for calories or nutrition. "Back to the suggested defaults" resets them. Stored in `mh_shopping_rules_v1` (in backups).
- **Portions left and pace in the Stock rows:** 600 g reads "600 g (≈ 6 × 100 g)", and with 3+ uses over 3+ days in the last 14 it adds "about 6 days at your usual pace", worked from what you logged and cooked, nothing guessed.
- **Swaps you have made before come first, and they are your call.** Every swap in the recipe builder, Cook Mode or a suggested combo is remembered (`mh_shopping_swaps_v1`, in backups). Meal ideas use a remembered swap even when it fails the like-for-like and macro checks (steak with lemon jam is allowed), as long as you have it in the cupboard, and say "you have swapped this before". The swap picker gets a row above its list: **Your usual swaps for this** and **In your cupboards now** (like-for-likes you have counted).
- **When a recipe card says the stock is short of something, it links to "🔁 Review and swap"**, the existing one-off review (the same screen as Log 1 serving), where any ingredient can be swapped for this cook only without touching the saved recipe. Swaps made there are remembered like any other.
- **Recipe cards say how many batches the stock covers** ("Stock covers 2 batches (limited by Beef mince)").
- The separate "try something new" generator still invents food on purpose (it may need things you do not have); in the real-life pass below it was given a soft steer toward your cupboards.
- Test `p216` (reads the exact prompt sent to the AI; mutation-checked four ways).
- **Real-life pass (same version).** Pete Spence asked for a walk through a real week of shopping and cooking; the gaps it found are built:
  - **Use-by dates.** Optional date on any stock item (edit form), plus an automatic eat-by date on every cooked batch (today + "In the fridge" days in Stock rules, suggested 2, adjustable; a cautious default, not food-safety advice). Past the date a food or batch stops being suggested. Buying more or running an item out clears its old date; a stock-take does not. A **Use soon** strip heads the Stock card and meal ideas are told to use those first.
  - **Leftovers panel** in the Stock card: eat-by date, ❄ Freeze (moves the date out by "Frozen" days, suggested 90), ☀ Thawed it (back to the fridge time), 🗑 Bin. The recipe card note shows the eat-by date too. Transfer files carry the dates.
  - **Used up or binned.** 🗑 on every stock row takes an amount (or all) off stock and remembers it for 30 days; the card shows what was binned. Past-use-by items offer "bin it".
  - **Ate out.** A meal described as a takeaway, restaurant, pub, café or a named chain never touches stock (and a toast says so). Every log row also has a 🍽 button to mark or unmark it after the fact: it puts the stock back, and editing an ate-out entry never takes stock off.
  - **Planned meals reserve stock.** What a planned meal will use is treated as already spoken for: suggestions allow for it, the Stock row shows "500 g planned", and an item that will be low after your plans joins the shopping list now.
  - **Servings are capped to what stock covers.** Each recipe line tells the AI "STOCK COVERS: up to N servings" and a suggestion for more is cut to N with a note (what is logged is the cut figure).
  - **Fixes.** Red, green, bell, stuffed and mixed peppers (and chillies) are vegetables, not spices, so they are no longer treated as never-runs-out; black pepper, peppercorns and flakes stay spices. The "most used / rarely used" hints sent to the AI no longer name foods that are out of stock. "Suggest a recipe from what is in my library" uses only what you can make, and "Try something new" is told what is in the cupboards (a soft steer: it may still need extras).
  - Test: `p217_stock_realife.py` (mutation-checked).
- **Start stock from an order** (Stock control card > 🧾). Pete Spence: auditing every cupboard and the freezer is hard work, so start from a recent order instead. Paste an order (lines like `2 x ASDA British Mature Cheddar 400g`, the way a supermarket order page copies) or choose a CSV (item, qty, size), and stock starts from it:
  - The amount is only ever quantity × the pack size in the name (2 × 400 g = 800 g; `4 x 410g` = 1640 g; litres and kg convert). A count read from a name (`6 Bananas`, `12 Eggs`, `4 Pack`) is shown but marked **check**; a line with no size or count is left blank for you. Nothing is guessed, and reorder levels are never invented.
  - Order-page noise (dates, addresses, prices, totals, "Write a review") is ignored; where a line was substituted, what was sent is used, not what was ordered.
  - Each line is linked to your library name where it can be ("British Mature Cheddar" → Cheddar; a food in another category, such as nut butter for butter, is never suggested) and shown in an editable "Track as" box. A name you change is remembered, so next week's order links itself.
  - Not-food lines and never-runs-out foods (garlic paste, salt) arrive unticked. Foods already tracked default to "leave it as it is", with "add on top" or "replace" per line. A unit clash is refused, a bad amount is skipped with a message, and nothing is saved until you press the button.
  - Test: `p218_stock_order.py` (invented order; mutation-checked five ways).
- **Fridge, freezer or cupboard.** Pete Spence: nothing in a name says sliced onions or mushrooms are frozen, so each food has a **kept in** switch (🗄 cupboard, 🧊 fridge, ❄ freezer), tapped on its Stock row or set in the edit form. A kept food gets a use-by date when you buy it (and when it first gets a count): the food's **own length** if you have set one, else the suggested length from Stock rules (fridge 3 days, freezer 90, both adjustable and limited to sensible numbers). Cooked leftovers keep their own two numbers (2 and 90).
  - **Your own length is remembered** per food and per place ("Lasts (days)": milk 5 days in your fridge), and used every time you buy it again. Saving the form unchanged never resets a countdown.
  - Moving a food between places restarts the clock from today (freezer to fridge counts as thawed today); back to the cupboard clears only dates it worked out. **A date you type yourself always wins.**
  - **Order import:** every line has a kept-in choice. A line under a "Frozen ..." heading on the order page is marked freezer (the only clue it trusts); anything else stays in the cupboard until you say. Dates count from the **order's own date** (read from the page, editable as "Bought on"), so milk delivered on the 17th with 5 days is due on the 22nd. A food already kept somewhere is remembered for the next order.
  - Test: `p219_stock_storage.py` (mutation-checked six ways).
- **Receipts into stock (Shopping > Stock control > 🧾 Add a receipt to stock).** Pete Spence: a Costco trip with unexpected purchases, "the receipt, be it physical or electronic, should be able to be added to the stock". It follows the *update stock* route: counts are added **on top** of what is there and nothing makes a new shopping list. The same screen still does "Start stock from an order" (set the counts); a switch at the top chooses which.
  - **Reads many shapes:** till receipts (item codes, tax letters, `2 @ 3.50`, weight lines `1.234 kg @ £8.00/kg`, `x2`, `Qty: 3`, `24CT`, `12RL`, lb and oz, abbreviations like KS ORG EGGS, BNLS CHKN BRST), e-mailed receipts with the price on its own line, order pages, plain lists, and tables (CSV, tab, `|`, `;`). Totals, tax, card, loyalty, member and discount lines are ignored. Name plus pack size (or a count) is what stock needs; anything missing stays blank and is never guessed.
  - **"What is where":** a table's columns are found from the headings or the values; when it cannot be sure it shows the first rows with a selector over each column (Name, Quantity, Pack size, Price, Item code, Skip) and a "first row is headings" box.
  - **Photo of a paper receipt:** shrunk and sent to the AI already set up in the app only to copy the text out (told not to add or guess), then it goes through the same reader and the same check screen.
  - **Bought at:** the shop is read from the text when named (Asda, Tesco, Costco...), confirmed on the screen, and "Another shop..." adds one. **New names get the shop on the end** ("Baked Beans (Asda)"), the way shop variants are already named; foods already in the library keep their name. One tick turns it off.
  - **Match by hand or create:** every line has **Match...** (library and tracked foods that share a word, with a search) and unmatched lines have **Create new**, which opens Add Food with the name filled and no nutrition guessed. It saves to the library only (nothing is logged) and you land straight back on the import list with that line pointing at the new food.
  - **Non-food is tracked** (toilet roll, bin bags, washing-up liquid): counted as items (rolls, bags, bottles), flagged non-food, and when it falls to its reorder level it goes on the list as non-food. A Food / Not food switch is on every line.
  - **Takes what you bought off your shopping list** (tick box, on for receipts). Existing counts default to "Add this on top" on a receipt, "Leave it" on a first order.
- **Cupboards & stock can be switched off.** Pete Spence: the module assumes the more you supply the better it gets, so people who want the old way need a real off switch. **⏻ Turn off** on the Stock control card (asks first) puts the app back as it was: logging never touches stock, nothing is added to the list, meal ideas are not filtered, no reservations, no stock steer in prompts, no 🍽 button, and the card shrinks to one line with **Turn cupboards & stock on**. Counts are kept, it survives a reload and backups (`enabled` inside `mh_shopping_stock_v1`), and tracking a food on purpose turns it back on. It **starts off** for anyone who has not counted anything (anyone with counted foods keeps it on), and the off card says what switching it on does, including that used-up foods will not be offered. Test p221, p222.
- **Surprise sweet / Surprise savoury now give two ideas.** One is made from what you have (the library, filtered by stock when it is on) and one is a new idea that searches the web for a real recipe for inspiration and writes its own version with an "Inspired by" line. If the web search cannot be done it falls back to a plain idea; a typed request is unchanged. Test p222.

## v3.10.1122 – Fasting now handles planned meals (the timer no longer vanishes)
- Pete Spence: "if you enter a planned meal, the fasting timer disappears and you only get a line."
- **Found and fixed the cause:** a planned meal ticked "Ate it" *before* its planned time was logged at the planned (future) time, and a meal stamped later than now made the live timer give up ("—"). Now ticking a plan before its time logs it at the real time, so the timer restarts from it; a plan already due keeps its planned time. Separately, any meal stamped later than now is ignored by the fast (it has not happened), so a typo like 22:00 at 14:00 can no longer blank the timer.
- **The Fasting card now shows what your plan does to the fast:** "🗓 Planned 18:00 (Steak): your fast would end at 7h, short of your 12h goal (12h is 23:00)", or "goal reached ✓", with tomorrow's plans labelled, plans under your fasting threshold ignored, and "It starts your next fast when you eat it" when nothing has been eaten. It updates whenever the plan changes. Nothing is ever changed for you.
- Test `p215` (fixed clock, mutation-checked).

## v3.10.1121 – Stock control: 📋 Check the cupboards (set up by walking the list)
- Pete Spence: tracking one ingredient at a time is too slow; "someone just goes down the list and checks in the cupboards", a couple a minute, filterable, no submit or save.
- **Stock card → 📋 Check the cupboards** lists every ingredient the app knows. Each row has boxes: **Have now**, **Reorder at**, **One serving** (pre-filled from your library portion where it has one) and **Bought at**. Every box saves the moment you leave it ("✓ saved", or "low" in red); the list is never rebuilt under you, so you keep your place.
- An ingredient starts being tracked when you give it an amount. It needs to know how it is counted (g, ml or each): from the unit box, or the unit you type ("500 g", "4 servings"). A bare number with no unit is refused with the reason, never guessed. Anything wrong shows under that row and saves nothing.
- **Filter:** a text box plus All / Not tracked / Tracked / No amount yet / Low. Long lists show 60 at a time with Show more.
- Test `p214` (mutation-checked).

## v3.10.1120 – Shopping: CSV import with the food / not-food sort, and shop-variant matching
- Pete Spence: four shops' worth of double cream, each with its own nutrition. **Add items → 📄 Import a CSV** reads a file (quotes, commas inside quotes, Windows line endings, headed or not: item, qty, shop, type) and sorts each line.
- **Food or not food:** remembered answers first, then anything already in your library counts as food, obvious cleaning / pet / toiletry words are spotted as not-food, and anything it cannot tell asks. Spotted ones still need your tap.
- **Matching a name to what you already have, in three passes, then it hands back to you:** 1) exact (case and punctuation ignored); 2) ingredient + shop ("Double Cream 300ml (Tesco)" is the Tesco double cream; pack size is not part of the identity; the CSV's shop column counts too); 3) near match (word order, plurals, a typo) which is only ever a pre-ticked suggestion for you to confirm. Two equally good candidates are never chosen for you (you get up to three to pick from, or "none of these"). A match only borrows the name, so the nutrition stored under it comes with it and nothing is invented: an import never creates or changes a food entry.
- Answers are remembered (`mh_shopping_match_v1`, in every backup), so the same file asks nothing the second time. Shops in the file are created; repeats are counted, not duplicated; non-food keeps its amount ("24 pack").
- Test `p213` (mutation-checked).

## v3.10.1119 – Stock control, stage 2: logging and cooking take stock off by themselves
- Pete Spence: "cooking writes the shopping list". Food you log now comes off stock automatically for tracked ingredients, through every doorway that records an amount: chat, library, recipes (Log 1 serving, Other, suggested recipe), paste-a-meal, and past days from History. Planned meals never take stock. The manual calorie form has no amount, so it takes nothing (nothing is guessed).
- Reads the amount you logged: g, kg, ml, l, a count, or servings/portions when the ingredient has a serving size. An amount it cannot read (for example "a scoop") leaves stock alone and a note says so.
- Putting it back: deleting an entry, clearing today, or deleting from History returns exactly what was taken; editing an entry returns the old amount and takes the new. Food eaten before your last stock-take is already in that count and is not taken again.
- **🍲 Cooked a batch** on recipe cards takes the whole recipe off stock once (grams only; ml and counts are left alone and named). Servings you log from that batch afterwards take nothing more; logging more than you cooked takes only the extra share; deleting the entry gives the cooked serving back. Recipe cards also say "stock covers a batch" or "short of X".
- **🛒 Shopping complete now asks what you bought** for tracked items: the usual pack size is prefilled where your stock is known (change it: "2 packs", "500 g"), empty a box to skip, and where it didn't know how much you had it asks rather than guessing. A bad entry stops everything (nothing half-applied). Restocking clears "running low" so it can trigger again. A review you leave is still reachable from the stock card. Test `p210`.
- **📤 Send / 📥 Receive stock** moves your counts from one device (the master) to another: the receiving device must have a backup (it makes one if it can, and refuses if it cannot), then it asks "file from X → this device, replaces", with a warning if the file is older than what is there. After a backup restore the stock card says counts may be stale. Test `p211`.
- Journey test `p212` walks the whole "worst shopping trip": running low while logging, wrong shop first, forgotten cream, cooking a batch, deleting a wrong entry, restoring from backup.
- Stock card help text updated. Tests `p208` (includes a source scan that fails if a new place creates log entries without taking stock) and `p209`, both mutation-checked.

## v3.10.1118 – Stock control, stage 1: track what you run out of, in whatever units you think in
- Pete Spence: "cooking writes the shopping list". This is the first of four stages. **It is manual for now: nothing comes off stock by itself yet** (cooking and logging come next, then Shopping complete adding what you bought, then the master-to-servant transfer between phones).
- **📦 Stock control** sits under the shopping list, with the same ? help and ▲ ▼ 👁 ▾ hide controls as every other card (fold remembers, hide leaves a "Show stock control" link, ▲ ▼ swap it with the list and remember).
- **Opt-in per ingredient.** ＋ Track an ingredient, or ⚡ The ones I use most (choose how each is counted and it starts tracking; no amounts are guessed). Each is counted in g, ml or each, with an optional pack size and serving size, which shop it comes from, how much you have, and a reorder level.
- **Either unit works everywhere.** With whey as a 750 g tub of 30 servings of 25 g, "2 servings", "2 portions" and "50 g" are the same, and "reorder at 5 servings" is 125 g. Amounts show both ways ("125 g (5 servings)"). Also kg, l, packs and each. Nothing is guessed: a bare number needs a unit (except for "each" items), servings need a serving size you gave, packs need a pack size, and grams and ml are never converted into each other. If your library already has a portion for the ingredient, the form mentions it but never fills it in.
- **Running low.** At or under its reorder level an item goes on your list under its shop, tagged "running low", once per time it runs low: take it off yourself and it stays off until you restock and it runs low again. An item whose shop is not on this trip waits and arrives when that shop does (nothing is put under the wrong shop); one already on the list is not duplicated.
- **Safe with history (used by the next stage).** Using stock is recorded so deleting or editing a logged entry can put exactly that amount back, even if it was clamped at zero. Setting the amount yourself is a stock-take: it freezes everything before it, so tidying old history never changes your cupboard.
- Stored as `mh_shopping_stock_v1` (the `mh_shopping` prefix gives it the big-key backup ceiling); in every backup and restored with it. Tests `p206` (checked it fails if the freeze is broken) and `p207`.

## v3.10.1117 – Fixed: big shopping lists and saved lists could silently drop out of the backup
- Pete Spence: his shopping lists are often over 200 items, so nothing here may be limited by size. I measured instead of assuming: 260 items is about 64,000 characters (fine, and it renders in 7 ms), but ten saved lists of that size came to about 293,000, and the backup leaves out any single stored key over 200,000 characters. So heavy use of saved lists would have dropped them from every backup with no sign. **My v3.10.1116 note that saved lists needed no backup changes was only true for small lists; that was wrong.**
- Shopping keys (`mh_shopping*`) now have a 3,000,000-character ceiling in the backup. Restore already took everything it was given.
- Anything still left out for size is now recorded in the backup (`skippedKeys`) instead of vanishing silently.
- `p205` extended: 260 items and ten saved lists must be in the backup and come back through a real restore; an oversized unrelated key must be reported, not lost quietly.

## v3.10.1116 – Shopping: saved lists, with a merge-or-replace choice
- Pete Spence asked for saved, named shopping lists so a shop's list can be brought back after a gap ("a merge-vs-replace prompt when pulling a shop's list back in"). **Add items > 📁 Saved lists.**
- **Save** this shop's items, or the whole list across every shop, under a name you choose. What you wanted is saved, not how far through the trip you were: ticks are not saved, hidden items are left out, and a non-food item keeps its amount ("24 pack"). Saving under a name that already exists (any capitalisation) asks before replacing it.
- **Use** a saved list. If nothing of yours is at that list's shops right now (for example you removed the shop), it simply comes in, and a removed shop is added back. If you already have items at those shops, an inline choice names how many and offers **Add what is missing** (keeps everything you have, ticks included, and adds only what is not there; nothing is ever duplicated) or **Replace** (takes the items at those shops off first, then brings the saved list in; other shops are never touched) or Cancel.
- Rename (a name another list already has is refused) and delete (asks first; your shopping list is never touched).
- Stored in its own key, `mh_shopping_lists_v1`, separate from the list itself. Backups collect every `mh_*` key, so saved lists are in every backup and come back on restore; the new test proves it with a real restore. Nothing new needed in the backup code.
- New test `p205_shop_saved_lists.py`. Checked it can fail: with Replace deliberately broken to wipe every shop it flagged it.

## v3.10.1115 – Shopping: removing a shop now drops its items, doesn't reassign them
- Pete Spence, answering the open question from the shop-rewrite: "if a store is removed from a particular week, it's still going to sell the items, it's just that you didn't need them... they'd just be removed from the shopping list." Removing a shop from this list now drops its items from the list entirely rather than silently moving them onto another shop — the shop itself, its usuals and its purchase history are untouched, ready for whenever it's needed again (the forthcoming saved-list merge/replace feature is what brings a shop like that back).
- Now asks for confirmation first whenever the shop being removed actually has items on the list, naming the shop and how many items will come off — removing an empty shop still needs no confirmation. Previously this reassigned silently with no way to tell it had happened.
- New test `p204_shop_delete_drops_items.py`.

## v3.10.1114 – Fibre audit: one-tap bulk clear for meat, fish, dairy, fat, herbs & spices
- Pete Spence asked whether dried basil's fibre figure could just be looked up rather than typed each time. Checked real USDA-sourced figures (myfooddata.com) rather than go from memory: even the highest-fibre dried spices (oregano, basil) only contribute about 0.3-0.4g per teaspoon at the serving sizes anyone actually uses — below the 0.5g he'd already judged not worth tracking. So rather than a table of per-100g numbers (which also varies by source and risks locking in a wrong figure), the fix is simpler: meat, fish, dairy (eggs included, by the app's existing tagging), fat/oils and herbs & spices are either structurally fibre-free or round away to nothing regardless of amount.
- The fibre audit (`mhNutrientAudit`) now shows a single "Mark these N as no fibre" button covering every outstanding item in those categories at once, instead of tapping "No fibre" on each one individually. A meal entry is never swept up even if it carries one of those category tags, since a composite dish can still carry real fibre from other components; anything already checked, or outside those categories, is untouched. Everything else about the per-item audit flow is unchanged.
- New test `p203_fibre_bulk_negligible.py`.

## v3.10.1113 – Fixed: 7 Today cards were missing their fold control, and "hide" was shouting on one card
- Pete Spence (three screenshots): "A show/hide missing… Uppercase HIDE and lowercase hide? What happened to consistency?" No revert happened (checked `git log`/`git status` — clean, matches this version) — these were pre-existing gaps, not a regression from recent work.
- Audited every card with move (▲▼) and hide (👁) controls and found 7 that had never gotten the 4th "▾ hide" fold-to-bar control that Water, Fibre and Fasting have: **Day mode, Ketosis, Macros (the 4 progress tiles), Macro Ratio, Goal check banner, Meal plan and Weather**. Meal plan looked done (it was already half-wired into the fold list) but had no matching body element, so toggling it silently did nothing — an earlier "meal plan's show/hide is fixed" from me was wrong; I'd only checked move/hide, not fold. All 7 now fold and remember it the same way as every other card.
- Fixed **Today's Log** showing "▾ HIDE" in capitals while every other card says "▾ hide" — `.log-title`'s `text-transform: uppercase` was cascading onto the label inside it. Now stays lowercase everywhere.
- New test `p202_card_fold_consistency.py` checks all 7 cards' fold control exists, works, survives a reload, and that Today's Log's label is lowercase.

## v3.10.1112 – Shopping: non-food items (first part of the shopping list overhaul)
- **Food / Not food** toggle on ＋ Add items > type an item. Not food shows an amount box (free text — "24 pack", "2 bottles") since there's no nutrition to size a portion against. Tested: the toggle resets to Food each time the add panel opens, and picking Food back never carries over an amount or a non-food category.
- Non-food items sit in their own **Not food** section, always last, with the same fold and ☑ all as every real aisle — never mixed in with "Other" (unmatched but real) food.
- Never touch the food library: invisible to My foods, Quick list, recipe search, "recently added" and every nutrition stat, search or report, by construction — nothing to separately hide. The amount shows on the row and carries into Copy list ("Toilet roll (24 pack)").
- First part of the wider shopping overhaul Pete's asked for (CSV import, saved list templates, multi-store nutrition variants) — the rest follows in later versions.

## v3.10.1111 – Fixed: a strength session could silently stop crediting calories/protein at all
- Pete Spence (screenshot): a strength session logged its sets fine, but showed no calories burned and no change to any target. Root cause: both crediting paths (a routine session and the manual "Log a workout") look up the Resistance row on the Activities card by `acts.findIndex(a => a.type === 'resistance')` and only act `if (resIdx > -1)` — with no else. That row is an ordinary activity, removable like any other from the Activities card's edit mode, and nothing ever re-created it once gone. Once removed, every future strength session or routine would credit nothing at all, silently, forever — no toast, no error, nothing to notice beyond the numbers just never moving. Fixed: both paths now re-create the Resistance row on the fly if it's missing, the same shape a fresh profile would have, rather than ever dropping the credit. Covered by two new checks in p169.

## v3.10.1110 – Quick list: Show is 5/10/15/20, not a free 1-10
- Pete Spence: the Quick list's "Show" count was a 1-10 picker. Changed to the four sizes people actually want — 5, 10, 15 or 20 — same behaviour otherwise (never includes usuals or what's already on your list).

## v3.10.1109 – Fixed: ketosis message shown twice; a strength routine now survives a screen timeout
- Pete Spence (screenshot): on a deep-ketosis day the main **DEEP KETOSIS** badge at the top of Today and a second "Deep ketosis ratio... Optimal for your therapeutic protocol" box under Macro ratio were both saying the same thing. The second box's dismiss didn't persist either, so it came back every reload. That branch is removed — the box still shows its two genuinely different warnings (low fat + low carbs = low energy; carbs fine but fat % still short of the therapeutic floor), it just no longer repeats the badge's own "you're on track" message.
- Pete Spence: a strength routine session didn't survive a screen timeout — reps, weights and notes typed in between sets could vanish if the phone's screen went to sleep mid-workout and Android reclaimed the backgrounded page. Two fixes: the screen now stays on for as long as a routine session is open (same mechanism Cook Mode already uses), and the whole in-progress session is also saved to the phone as you go, so even an explicit phone lock (which a screen-on lock can't prevent) doesn't lose it — reopening that routine offers to resume exactly where you left off, or start fresh.

## v3.10.1108 – Fixed: "No fibre" silently rejected on foods with no saved portion
- Pete Spence (screenshot): tapping **No fibre** on Black Pepper in Nutrient Figures in Your Library did nothing — it stayed on the outstanding list. Root cause: `mhAuditSave` checked for a saved portion before doing anything at all, even for "No fibre", so a food with no portion saved bounced with a toast and nothing was recorded. A portion matters for a fibre *amount* (it's per-portion), but "No fibre" is zero at any size and never needed one. "No fibre" now saves immediately regardless of portion; typing a fibre amount still asks for the portion first, as before.

## v3.10.1107 – My usuals: search your ingredients
- On My usuals, typing now searches your saved ingredients. Tap one and it becomes a usual and goes on your list. Already bought it? Tap it again in the usuals list to take it off. You can still type something new and tap Add.

## v3.10.1106 – Shopping: pick straight into My usuals
- On Add from my foods, choose **Add to: This list / My usuals (shop)**. In My usuals mode a tap makes it a usual for the shop you are in (tap again to remove) and does not touch your list.

## v3.10.1105 – Shopping: shops, and a quick list with sources
- **Shops:** tap a shop chip (Asda to start with) to choose where new items go; ＋ Shop adds another, such as Butchers. With more than one shop in use the list is grouped by shop, then by aisle.
- **Shopping complete** clears only the ticked items of the shop you are in. Other shops stay as they are.
- **My usuals are per shop** (butchers usuals are separate from Asda).
- **Quick list sources:** Most eaten, or Recently added (the last things you put on any list), still 1 to 10 and still leaving out usuals and anything already on the list.
- Existing lists carry on as Asda.

## v3.10.1104 – Shopping: a live quick list, one-tap recipes, aisle folds
- **⚡ Quick list** (under ＋ Add items): a live shortlist of the ingredients you eat most, up to the number you choose (1 to 10). It leaves out anything in My usuals or already on your list. Tap one to put it on your list; ⭐ keeps it in My usuals; ✕ means not this time (it comes back after Shopping complete); 🚫 means never show it again (undo under Hidden suggestions). Another item takes its place each time. It is grouped by aisle, each aisle folds, and ＋ all adds a whole aisle.
- **Recipes in one tap:** tap a recipe and all its ingredients go on your list. Take any you do not need off with ✎ Edit.
- **Aisle headings on the list fold** (▾/▸) and have ☑ all to tick the whole aisle into the basket.

## v3.10.1103 – Tap a progress bar to see the history behind it
- **Water:** tapping the bar opens the water chart.
- **Fasting:** tapping the bar opens your fasting history (Insights > Reports). Until you have 7 measured fasts it tells you how many you have instead.
- **Fibre:** tapping the bar opens a 14-day view of fibre by day against your target, with a button to add missing fibre figures to your foods. A day with no fibre figures shows "none", never a made-up zero.

## v3.10.1102 – Shopping list rethought for the shop floor
- **Built to use in the aisles:** big rows, tap anywhere on a row to tick it, and the list is grouped the way you walk a supermarket: Fruit & veg, Bread, Meat & fish, Dairy & eggs, Cupboard, Drinks, Other. Ticked items drop into a collapsed ✓ In basket group so what is left stays on top.
- **Nothing fills itself any more.** Refresh, the top-N setting, Always have, the hide eye, the reorder arrows and the aisle chips are gone. You add things three ways, under ＋ Add items: type it, ⭐ My usuals (a short list you build once and tap each week), or 🍲 Recipe. 🗓 From my plan appears when you have planned meals.
- **Recipes you saved on the Recipes screen now appear** in Add a recipe, alongside meals saved in your food library.
- ✎ Edit shows ⭐ (add to My usuals) and ✕ (remove) on each row; the search box and Copy list stay.

## v3.10.1101 – My statistics tile removed from the Dashboard
- **The My statistics tile is gone from the Dashboard.** Your statistics still live under Insights; the pin-to-Today switch went with it. Saved layouts keep their order.

## v3.10.1100 – Dashboard decluttered: Shopping and Move live on their tabs
- **The Shopping and Move tiles are gone from the Dashboard.** Shopping is under Log, Move is under Today. Saved layouts keep their order; the two old slots simply drop out.

## v3.10.1099 – Quieter cards, scroll buttons on Shopping and Library
- **Meal plan and Fasting:** the explanatory text (what to type, Trust my plan, the fasting status line and guidance) now sits behind each card's ? so the cards stay clean.
- **Shopping search:** the filter box has a 🔍 and a Search key on the phone keyboard; it still filters as you type.
- **Scroll buttons:** the round ↑ ↓ buttons now work on the Shopping and Library screens, the same as everywhere else.

## v3.10.1098 – Same controls on every Today and Move card
- **One control layout everywhere:** every card now shows ▲ ▼ 👁 (move up, move down, hide) in the same order, size and right-hand position, with the fold label (▾ hide) last where a card folds. Log, Guides, Treatment, How are you today, Daily steps and Today's activity were rebuilt to match; the Fasting, Fibre, Water, Shopping and Move cards line up with the rest. Saved layouts and fold states are untouched.

## v3.10.1097 – A Move tab: exercise gets its own place under Today
- **New Move tab** on Today (Dashboard | **Move** | Supplements). Daily steps and Today's activity (activities, plan ahead, add exercise, resistance, routines, treatments of effort) now live there, so the exercise third of nutrition / exercise / sleep is no longer scattered down a long Dashboard.
- **Dashboard keeps a slim Move card:** today's steps and what you have logged, with an Open Move button. It has the same ? help, show/hide, reorder and fold controls as the other cards. Nothing is estimated; with no steps it says so.
- **Move cards have their own show/hide and reorder,** with a Hidden strip to bring one back. Default on the Move screen resets only Move, never the Dashboard.
- **Shopping list: ticked items fold away.** Tick something and it drops out of the to-buy list into a collapsed **✓ In basket (n)** group at the bottom (tap to show or hide it), so what is left to buy stays on top. Untick to bring it back; the arrows move items among what is shown; All, None and the search work across both.
- **Nothing is lost:** a saved Dashboard order keeps its shape (the old steps slot becomes the Move card, activity moves to the Move tab) and a card you had hidden stays hidden. Typed commands ("hide the steps card", "hide the move card") and app search still find everything; links that used to scroll to the activity card now open the Move tab.

## v3.10.1096 – Shopping list: filter by name or brand
- A **filter box** above the list (shows once the list has more than a few items). Type any part of a name or brand, such as "Asda" or "cream", and only matching items show, with a "Showing 3 of 12" line. All and None apply to what you can see, so you can untick or tick every double cream in one go. The ✕ clears it. It combines with the category chips.

- **Shopping list is now its own tab under Log** (Log, History, Library, **Shopping**), laid out like Library: search box at the top (always there, not just once the list is long), then the list, with Add your own, All, None, By aisle, Copy and Shopping complete underneath. It is no longer a pop-up, so a long list scrolls naturally. The Today card button jumps straight to it, and the app search finds it.
- **Shopping list layout fix:** the buttons (Refresh, My foods, Recipe, All, None, By aisle, Copy) each stretched the full width of the screen and squashed the "Add your own item" box to a sliver, pushing the list itself down the page. They now sit in a tidy wrapped row and the add box is full size.
- **Card controls made identical (Fasting, Fibre, Water, Shopping list):** the same round **?** help button as the rest of the app (Fibre and Shopping had a different ⓘ, Fasting had a "details" word), the arrows / eye / hide on their own row, and the big number underneath instead of squeezed beside the controls. Fasting's long guidance now sits behind the one ? button.

## v3.10.1095 – One Language button on the first screen; the fibre audit never assumes a portion
- **First screen:** the nine language flags across the top are now one **🌐 Language** button (showing the flag of the language in use). Tap it and the list opens; tap again to close. Nothing else about choosing a language changed, and Settings still shows all nine.
- **Fibre audit, no assumed portion:** a food with no saved portion now says "Portion not set" instead of quietly showing 100g, and asks what portion its figures are for. Neither a fibre amount nor "No fibre" is saved until the portion is confirmed, and the confirmed portion is stored on the food. Foods that already have a portion show it as before ("One portion = 80g").

## v3.10.1094 – Shopping list
- **🛒 Shopping list** (new Today card with show/hide and reorder, and a full list behind it). **Refresh** builds it from what you actually eat: the top N most-used, most-recent ingredients (10 by default; pick 5 to 50 on the list; a saved meal counts for each of its ingredients), plus the ingredients of anything on your meal plan. Refresh only ever adds: it never removes, unticks or un-hides anything, so the list stays exactly as you left it until you press **Shopping complete**, which empties the ticked items from the basket and keeps the rest.
- Tick or untick items, **All** / **None** (applies to what you are looking at, so "all the meat" works), hide and show hidden, reorder with the arrows, filter by category (just the butcher, say), and **By aisle** to sort the whole list in shopping order. **Copy** puts the unticked items on the clipboard as a plain list.
- **My foods picker:** every ingredient you have saved, including those inside your meals, with search, so you can add things Refresh would not pick up. Your own free-text items too.
- **Recipes:** pick a saved meal and untick any ingredient you do not need to buy; the choice is remembered per recipe, and the meal plan feed honours it.
- **I always have this** (🏠): staples such as salt or olive oil come off the list and are never suggested or added from a recipe again; manage them under "Always have".
- **Quieter cards:** Fibre, Water, Fasting and Shopping now have a visible **▾ hide / ▸ show** on the card (folds it to its title; remembered), and the explanatory text under the progress bar (Fibre's 14-day note and audit link, Fasting's last-meal and window lines, the shopping blurb) sits behind a small **ⓘ / details** toggle, closed by default. The fasting caution is never hidden.
- **Fibre audit fix:** each food now says which portion the figure is for ("One portion = 100g"), and the fibre box is wide enough to type in (it was squashed to a sliver on a phone).
- Stored in one key (`mh_shopping_v1`), so it is in every backup. Test p197; p36 now expects the new card in a migrated order.

## v3.10.1093 – Premium register-interest moved to a Tally form
- Every "register your interest" link (app, landing page, guides, public README) now points at the Tally form, because the GoDaddy website-builder plan cannot run PHP or take sign-ups. The licence service address is unchanged and still needs PHP hosting later.

## v3.10.1092 – Fibre target, and a check on missing nutrient figures
- **🌾 Fibre card on Today** (show/hide and reorder like every card): today's fibre against a target (30g by default, the UK adult guideline, editable in Settings > Fibre Target) and a 14-day average. A day counts only when at least one food carries a fibre figure; unknown is never read as zero, and under 5 such days the average says "not enough days" instead of showing a number. Existing saved layouts keep their order; the card slots in after Macro ratio.
- **Nutrient audit** (Settings, and a link on the card): how many library foods carry fibre, saturated fat, sugars, salt, iron, potassium, magnesium, vitamin D and omega-3, plus a most-used-first list of foods with no fibre figure, each with Save or No fibre. Nothing is estimated or filled in; marking "No fibre" sets a confirmed zero that later edits keep.
- **Finding:** the built-in starter foods carry no fibre values at all, so fibre totals depend on foods you or the AI have entered with a label.
- About 40 new entries per language. Test p196.

## v3.10.1091 – The whole app in your own language
- **Every screen, not just Today.** A whole-app Spanish scan (Today, Log, History, Library, Trends, Statistics, Reports, Settings) found English left on Statistics (titles, "Top 10 foods", weekday names, buttons), Reports (sleep, exercise, fasting, outcomes, weight, carb adherence), Trends (the Premium example cards, "Your routine", usual meal times, usual sleep, HRV baseline), body composition verdicts ("Gaining fat, losing muscle" and the rest), the Patterns and outcomes sentences, exercise categories, and Settings > Data. About 280 new entries per language across all eight non-English packs, rerun-safe via `tools/lang_add_sweep.py`.
- **Pattern matching widened.** Short patterns now accept a number with a unit (`50g`, `2200 kcal`, `1h01`), and text of 5+ characters is matched (`10 days`, `All (3)`), so counts and sums translate as well as sentences.
- **Fixed:** the bedtime finding could show `22:31.72413793103442`; the clock time is now rounded.
- Left alone on purpose: food names and other things you typed, units, file names, commands, theme names.
- Test p195 (Spanish whole-app scan).

## v3.10.1090 – Today in your own language, and one merge rule everywhere
- **Today screen in Spanish (and the other eight languages).** A Spanish demo showed English all over Today: the ketosis badge, food-in / exercise-out strip, Plan ahead, exercise and resistance headings, fasting lines and cautions, symptom names, the Premium card, supplement names and times of day. About 100 phrases added to every language file (`tools/lang_add_today.py` adds only what is missing). The translator now also matches sentences with a name or no digits in them (it only took digit sentences before).
- **One de-duplicate rule for everything that comes in or goes out.** Starter foods used a weaker name match than setup packs; both now use `mhDedupeKey` (normalised name for foods, name/label otherwise). Shared packs and CSV exports drop repeats before they leave. After a merge into the food library the existing duplicate finder is offered for near-matches (typos, different wording). The Settings text, onboarding and the pack list now say plainly that an existing library is merged, never replaced.
- Test p193 (Spanish Today scan, merge and export).
- **README restored.** `README.md` had been blank since v1048 (an earlier blanking, v1043, was a disk-full commit). Restored from the last good copy, updated to v1090, and the personal calorie/protein table replaced by a generic Nutrition targets note. Test p194 fails if README, the docs, the guide or any language file is ever empty or tiny again.
- Docs brought up to date: user guide (bedtime and morning-weight findings, ✨ explain, micronutrients, chart colours, merge rule, bad-value blanking), story page, changelog page, TECHNICAL.

## v3.10.1089 – Explain it to me
- **✨ What does this mean for me?** on What seems to move what, and **✨ Explain** on every statistic: a plain-English read of what matters most, which findings are strong or thin, and a few small things to try. Same AI route as the other reports (starter allowance or your own key); cached against the exact figures so it only costs a call when something changes.
- A legend for the markers (▲ looks helpful, ▼ looks unhelpful, ● just notable).
- Findings now need at least 10 days on each side (was 6): a real phone screenshot showed two resting on 9 days.
- Tests p192 (new), p36 and p111 updated for the stats card and the app's own language copy.

## v3.10.1088 – Readable in every theme
- New test p191 measures text contrast on the Statistics tab and the Sleep and outcomes reports in all four colour themes crossed with the three visual themes. Small secondary text was 2.4 to 2.9:1 in every theme, and the bright label colours on the sleep tiles fell to 1.7:1 in the light theme. Secondary text on those surfaces is now one step stronger, and the light theme uses deeper shades of the same hues. All 16 combinations now pass 3:1. (The app-wide secondary text colour elsewhere was not changed.)

## v3.10.1087 – Impossible device values are blanked at import
- Found by the new import test: a glitchy row in a wearable file (99,999,999 steps, a 5,000 kg weight, a negative night, a heart rate of 300) went into History as real and skewed every chart and statistic. Each column now has a plausible range; a value outside it is blanked and the rest of the row is kept. New test p190 also covers exported PDFs, every language file (valid, placeholders intact, loads from the app's own copy), and the reminder self-test.

## v3.10.1086 – Micronutrients in Statistics
- Fibre, iron, potassium, magnesium, vitamin D and omega-3 are now statistics you can build: by food, by day, by week. Foods carry them from Open Food Facts or your own entry (Library edit gained vitamin D and omega-3 boxes). A day with no figure is left out, never counted as zero. Four ready-made ones in the library. Test p189.

## v3.10.1083 – 1085 – Drag reorder, chart colours, more "what moves what"
- **v1083:** drag a statistic card by its ⠿ handle to reorder (arrows still work).
- **v1084:** a colour swatch on each Trends chart's style row recolours its main line (double-tap to reset).
- **v1085:** What seems to move what now also looks at bedtime (nights later than usual against that night's sleep), next-morning weight change, and the day of a treatment session plus the two days after. The sleep report states how steady your bedtime is. Demo nights carry bedtimes.
- Housekeeping: BACKLOG items found already built (Strength CSV merges, main-log voice logging, recipe-aware suggestions, magnesium/iron/potassium, Worker allowance and caps).

## v3.10.1082 – Colour and chart type, one tap away on every statistic
- **🎨 on each statistics card** opens a small strip: change how it is shown (ranked list, bars, line, table, donut, whatever suits that statistic) and its colour, without opening Edit. Nine ready colours plus a colour wheel for any shade; the builder gets the wheel too.
- Colours are checked as plain `#rrggbb` everywhere (card, builder, imported files), so a shared statistic cannot carry anything else. Test p185.

## v3.10.1081 (addendum) – Demo personas now carry sleep stages
- Demo history gets a deterministic night for every day: duration, deep/REM/light/awake, efficiency and sleeping heart rate, a little longer and deeper after harder exercise days. Reports > Sleep and "What seems to move what" now have something real to show in the demo. Tour videos re-recorded with Sleep and Statistics chapters.

## v3.10.1081 – Statistics on Today and in reports, speed-based energy, net of resting
- **My statistics on Today.** Pin up to four statistics (📌 on a card, or a switch in the builder) and they appear as a compact card on the Today screen after Weather, with the usual ▲▼ and 👁 controls. It stays out of the way until something is pinned.
- **Statistics in summaries and the AI.** A switch per statistic includes it in the weekly summary (screen, print and copy), the clinician view and the AI context, each stating its own period. Hidden statistics are never shared; shared files never carry pin or share flags.
- **Speed-based MET.** A walk, run or ride with both a distance and a time is now costed from its real speed using the 2011 Compendium of Physical Activities (level ground; cycling joined at band mid-points). A hand-chosen effort still overrides it, and implausible speeds (typos) are ignored.
- **Net of resting energy.** Exercise energy is now counted as MET minus 1 for estimates with no watch calibration behind them, because the daily target already contains resting energy. Once a kind of exercise has watch calibration, the measured factor applies on its own (no double correction). Settings > Formulas has a Net / Gross switch.

## v3.10.1080 – Sleep everywhere, what moves what, compare periods, weather follows you
- **Sleep is now a full citizen.** History days show a sleep panel (duration, stage bar, efficiency, sleeping heart rate). Reports gain a Sleep section (average, 7h+ nights, consistency, stages, each night, weekday vs weekend, change on the period before). Sleep flows into the AI context, the weekly summary, the clinician view and the carer page.
- **What seems to move what (Early Stage).** One engine compares days with a habit against days without it: exercise by kind and by activity, resistance, hard effort, a late last meal, an over-ceiling carb day, a very active day, or a logged treatment session. It looks at the next night's sleep, deep sleep, efficiency and sleeping heart rate, next-day HRV and symptoms, and the other way round: what a short night does to the same day's eating and movement. Only differences that are large and clearly beyond normal day-to-day wobble are shown, always as associations, never as cause.
- **Compare with the period before** inside any statistic about foods, exercises, lifts or weekdays: percentage change, new entries marked, a Before column in tables.
- **Weather location follows you.** A place set with "Use my location" is re-read on Refresh and when you open the app (at most every 30 minutes) and moves if you are more than about 3 km from the saved spot. A town you typed is never overridden.

## v3.10.1079 – Sleep in Statistics
- Statistics can now measure deep, REM and light sleep, time awake, sleep efficiency and sleeping heart rate, as well as total sleep. Three sleep statistics added to the Library.

## v3.10.1078 – Statistics tab
- New **Statistics** tab under Insights (Trends / Statistics / Reports). The Top Foods and Weekday cards moved out of Trends, with their section and filter plumbing.
- Build your own statistics: pick what to look at (foods, days, weeks, months, weekdays, exercises, kinds of exercise, resistance lifts), what to measure, total/average/highest/lowest, top 5 to all, any period or custom dates, and how to show it (ranked list, bar, line, donut, table). Live preview as you build.
- Sections (Food, Over time, Body, Exercise, My own) with search, section filter, reorder, hide/show, edit, delete.
- Library of 18 ready-made statistics; Copy as text, download CSV, and Share/Import as a small file that carries the questions, never the data.
- Pick a colour per statistic. Saved in `mh_stats_defs`, included in every backup.

## v3.10.1077
- **Clinician view** (and its copied text) now includes an Exercise block for the chosen period: active days, minutes, share at hard effort, mix by category, resistance sets and volume, with a note that energy figures are self-logged estimates.
- Verified and tested (no code change needed): a full backup carries dated exercise history, resistance sets and notes, the planned exercise, routines with template sets, the activity list, per-category calibration, remembered effort, activity level and steps baseline, and a restore brings all of it back.

## v3.10.1076
- **AI and reports know your exercise.** Prompts and generated reports now carry a LOGGED EXERCISE summary for the period (active days, minutes, kcal, effort mix, mix by category, resistance volume, recent days by name and effort), with a standing instruction to treat any link to sleep, weight, symptoms or ketosis as an association rather than a cause.
- **What your own days suggest (Early Stage).** Reports → Exercise compares next-night sleep and next-day HRV after each kind of exercise day against rest days. It only speaks with 5+ days in each group, a difference big enough to matter and a clear signal over noise; otherwise it says nothing stands out yet. Always labelled as an association, never cause. The same findings go into the AI context.
- **Sharing.** The weekly summary shows each day's exercise (activities, minutes, resistance sets and volume) in both the on-screen and copied text. The carer link carries minutes per active day, and each week card on the carer page adds "N active days, M minutes of exercise".
- The performance report picks up the new Exercise minutes and Resistance volume metrics automatically through Compare Metrics.

## v3.10.1075
- **Exercise now has its own memory.** One per-day summary (minutes, sessions, kcal, effort mix, kcal and minutes by category, resistance sets and volume) is derived from what is already saved, so every past day counts and nothing needs migrating.
- **History days** show an Exercise panel: each activity with minutes, effort and kcal, plus Resistance exercises with their sets ("2 × 12 @ 20kg, 1 × 8 @ 25kg") and total volume.
- **Compare Metrics / trend chart:** two new lines, Exercise minutes and Resistance volume, alongside logged exercise kcal and the watch's active calories.
- **Reports → Exercise:** active days, total minutes, kcal from exercise, share of minutes at Hard, minutes per week (Hard highlighted), what you did by category, resistance totals and personal bests (a star when a best was set inside the range). Rolling ranges compare against the previous period, but only when that period is properly covered.
- Demo personas now have a weekly exercise rhythm (Alex: walks, badminton, resistance, running, hiking; Doris: walks, water aerobics, yoga, gardening; Maria: walks, pilates, cycling), so the new views have something real to show.

## v3.10.1074
- **Calibration per kind of exercise.** Your watch gives one active-calorie figure per day, so on days when only one kind of exercise was logged (walking, racket sports, gym...) that day's comparison is now filed under that kind. After 4 such days that category gets its own correction, blended toward your overall factor so a few odd days can't swing it (clamped between 0.6 and 1.5). The Activity detail line says when a category's own figure is being used and why. Categories with too few days keep using the overall factor, exactly as before.
- Activities remember the effort you last chose for them, so a re-added kayak starts at the effort you usually pick instead of Moderate.

## v3.10.1073
- **Fixed (important):** v3.10.1071's exercise planner reused three function names from the planned-meals module (`mhPlanSave`, `mhPlanAdd`, `mhPlanRemove`), which broke planning meals. The exercise planner is renamed (`mhXPlan*`); planned meals work again. A new test fails the build if two `mh*` functions ever share a name.
- **Fixed:** the page no longer jumps while you type or leave a field in Activities, Resistance or Plan ahead. Logging exercise changes sections above the card; the card is now held where it was on screen.
- **Fixed:** live kcal updates in the Activities list could land on the wrong row after the Resistance split (rows now matched by index, not position).

## v3.10.1072
- **Exercise catalogue**: "＋ Add exercise" now opens a picker of 55+ known activities (walk & hike, running, cycling, water, racket & court, team & ball, gym & fitness, mind & body, outdoors & home, ice & snow) with search, an Anywhere / Indoor / Outdoor filter and category chips. Each card shows an indicative kcal for a Moderate 30 minutes at your weight.
- Each activity carries its own MET (Compendium of Physical Activities, rounded), so badminton, squash, kayaking or kettlebells are no longer all costed as a generic 5 MET. Padel, pickleball, e-bike and paddleboard are marked "est.".
- Activity rows show an indoor / outdoor tag and plain-words effort levels per activity (for example Badminton: Social knock-about / Rallies, good pace / Competitive match). Distance boxes appear only where distance matters, with the right pace bands, so no more "does it need distance?" question.
- One manual line remains ("Something else"); typed names such as "Padel with the lads" are recognised and use the real energy cost, and the History editor recognises them too.
- Plan ahead can use any catalogue activity (＋ More), and Done adds it to your activities automatically.

## v3.10.1071
- **Plan ahead** (Activity card): pick Steps, Walk, Run, Cycle or Resistance, an amount and an effort, and see what it would earn before you do it: kcal from the same MET and steps-above-baseline formulas the day uses (at your activity level), plus the +15g protein on a resistance day, and the room left it would give. Planned items show on Today's In/Out strip and only count when marked Done ✓.
- Planned steps are a target: your real count, typed or live from Health Connect, takes over, the plan shrinks as you walk and clears itself once you pass it.

## v3.10.1070
- **Food in, exercise out.** Calories & macros on Today now has a strip under the four tiles: 🍽 IN (eaten), 🔥 OUT (exercise, plus steps above your baseline) and ⚖ ROOM LEFT (target + exercise − eaten, or OVER). Exercise now sits beside the food as the other half of the day, and tapping OUT jumps to the activity card.
- New test p170.

## v3.10.1069
- Demo: Alex now has four routines (Full Body, Upper Push and Pull, Legs and Glutes, Core and Mobility) with different reps and weights per set, bodyweight and loaded sets, and notes such as "seated, slow negative", so Train, Clone and the effort suggestion have something real to show. Sample data only.

## v3.10.1068
- **Resistance, rethought.** "Strength Training" is now **Resistance**, a collapsible section under Activities that starts closed (a logged session takes a lot of room, and it is still fully editable when open). Activities keeps walking, running and the rest. The Resistance minutes-and-effort row moved into the Resistance section as the simple route.
- **One totals line** (exercises, sets, kg lifted, minutes, effort) now heads the Resistance section, shows live while you train, and summarises each routine.
- **Train and routines are separate.** "▶ Train" starts a session (from a routine, a free workout, or one exercise) under a green TRAINING TODAY banner. "🗂 Routines" is for templates only, under an EDITING TEMPLATE banner. Apply is no longer in the routine manager.
- **Clone asks for a name.** Cloning a routine asks for its new name straight away, creates it, and opens it to edit. The original is never touched.
- **Effort fills itself in.** Finishing a routine session suggests Easy, Moderate or Hard from the day's volume against your last sessions of the same routine, says why, and stops once you choose yourself.
- **Changed a routine while training?** At the end it asks once: Just for today, Update the routine, or Save as a new routine. A free workout offers to save itself as a routine.
- **Steps note under Activities** says in plain words how a logged walk and the day's steps fit together (the walk's steps are taken out so nothing counts twice, and only steps above your baseline add anything).
- New test p169.

## v3.10.1067
- Fixed: the tag lists in Reports, Compare Metrics and the before/during/after chips had one chip per exercise duration ("Exercise: 135min Cardio", "Exercise: 150min Resistance", "Exercise: 180min Walking" ...), hundreds of them on a long history. "Exercise: <minutes>min <type>" now counts as one tag per type ("Exercise: Walking", "Exercise: Resistance"), and renaming or deleting that tag changes every day that had it. Each day still keeps its own duration.
- New test p168.

## v3.10.1066
- Fixed (found in your own backups): your confirmed TDEE (3400) and standard carb ceiling (50g) were in the 11 Oct backup and gone by 15 Oct. Cause: a demo left running by an older app version saves a backup without those two fields; the next load restored from it and treated "field missing" as "delete". Cleanup now leaves any field the backup does not carry alone. Only an explicit "the real account had none" removes a value.
- New test p167 (old-format backup keeps TDEE and carb ceiling; fails on v1065, passes now). p166 also run against the app: passes.

## v3.10.1065
- Changed: the TDEE estimate in Suggested Targets now follows your Activity Level (Sedentary 1.2, Lightly active 1.375, Moderately active 1.55, Very active 1.725 times BMR), so it can no longer disagree with the level the steps check set. Before, the level used your last two weeks of steps but the estimate used the last 30 days, which could drop it a whole tier. With no level set it still uses the 30-day step average. The card names the level beside the step average. A confirmed TDEE you have entered still overrides the formula.
- New test p166 (all four levels, the fallback, the card wording). The function was also checked on its own in Node.

## v3.10.1064
- Changed: pull-down-to-refresh is blocked only while a demo is running. Outside a demo it works as before, so you can still pull down to check for updates.

## v3.10.1063
- Fixed: choosing a language with no internet changed the flag but left the text in English. The translations were only fetched from GitHub. The phone's own server now serves them (`/lang/<code>.json`), so a language works in airplane mode on the first try. GitHub is only the fallback. (Needs the server to restart once after the update.)
- New test p165: German, French and Spanish with every outside address blocked and no saved copy. It fails on v1062 and passes now.

## v3.10.1062
- Fixed (demo): the "Default" button (and any layout change that reloads the page) ended the demo AND permanently changed your real card layout. A demo now restarts itself after any reload, and your real layout, hidden cards and filters are put back exactly when you exit, or on the next load if the tab was closed.
- Fixed (demo): a downward drag at the top of the screen (pull-to-refresh) reloaded the page and threw you out of the demo. Pull-to-refresh is switched off in the app, and a reload resumes the demo anyway.
- Fixed: tapping the target banner on Today opened a carb-zones panel that listed "Strict Ketogenic", "This Protocol 35-50g" and "Holiday ceiling 60-75g" for everyone. People who are not on keto now see only their own carb target and the plain low-carb and standard ranges. Keto users are unchanged.
- Fixed: "Generate full summary" and the GBM summary now grey out offline like the other AI buttons, with the same "needs internet" explanation when tapped.
- New: building a routine, and Log a workout, now offer tap-to-add exercise chips (your own logged exercises first, then common ones) and name suggestions. Tapping an exercise you have done before fills in its last sets. The routine editor adds the exercise to the first empty row instead of leaving blank rows.
- New test p164 (carb-zones wording on 4 non-keto and 2 keto personas, Default and reload in a demo, exit and abandoned-demo restore, offline greying, exercise chips).

## v3.10.1061
- Fixed (demo): past days in History looked empty when opened, because the demo's meals had a name but no description and History hides entries without one. You could not edit or delete a past demo meal. Demo meals now carry a description.
- Fixed (demo): tapping the demo routine crashed (its exercises were plain names, the app expects name and sets), and a routine you created said "saved" but was not kept. Demo routines now go through the same normaliser as real ones and edits last for the demo. `getLastLoggedSets` also copes with a missing name.
- New test p163: Alex offline through editing and deleting today's entries, History (edit, delete entry, edit totals, delete a day, calendar), routines (create, apply, delete), fasting numbers, symptoms and treatments.

## v3.10.1060
- Fixed: in a demo, typing a meal gets its sample answer through a network call answered on the phone. The offline check counted that as a working internet connection and flipped the app to "Back online" in airplane mode, after which barcode, food search and the AI buttons stopped giving their clean "needs internet" message. A demo's own answers no longer count; the 15-second check and the browser's online event still do.
- Fixed: in a demo, "Add food" and "Save recipe" said "Added" but nothing was kept. Edits to the library and recipes now last for the rest of that demo (memory only, never written to storage, reset when you start another demo or exit).
- New test p162: Alex end to end with no internet (49 checks across Today, Log, History, Library, Insights, Reports, Settings and Exit demo).

## Tests (no app change)
- Added p161: core food flows with no internet on demo personas (typed meal preview, logging a library recipe, barcode and food search messages, recipe builder picker, "what fits" suggestions and their ingredient picker). Offline click-through of every main screen also run on Alex, Raj, Maria and John: no JS errors, stuck spinners or broken text.

## v3.10.1059
- Fixed: the ingredient swap picker (recipe builder, Cook Mode and the suggested-meal cards) is pre-filled with the old ingredient's full name, so it matched only itself and left nothing to swap with, which offline is a dead end. It now always lists the rest of your library underneath ("Other options in your library"), with the most similar foods first (most shared categories, then A-Z). Test p160 covers both the in-library and no-match cases, for an everyday and a low-carb persona, offline.

## v3.10.1058
- Fixed: swapping a recipe ingredient (recipe builder and Cook Mode) dead-ended when nothing in the library matched the old ingredient's name, which is common offline because the only way out was an online search. The picker now lists the whole library A-Z underneath, and says plainly that online search needs internet when you are offline. New test p160 (demo personas, offline).

## v3.10.1057
- Fixed: onboarding only adds the starter foods and the chosen lifestyle if the person actually reached the "How do you like to eat?" step. Before this, finishing setup by any other route (including automated tests) could add 147 foods silently. Found by the full test run (p09 expects an empty library).
- Changed: the pool data now lives at `starter_packs/data/food_pool.json`, out of the pack folder, so it is not mistaken for a starter pack (test p99 caught it). `tools/gen_food_pool.py` writes it there.
- Full persona suite run end to end: everything passes in the real repo.

## v3.10.1056
- Fixed (keto wording for non-keto profiles, second sweep): the "Sleep & Ketosis" search entry now reads "Sleep & carb adherence"; the default "Ketosis check" saved prompt reads "Carb check"; the protein drill-down no longer says "during therapeutic ketosis"; a settings help line no longer mentions ketosis streaks; and the AI Full Summary prompt no longer asks for a ketosis section, a ketogenic fat-ratio flag, a GKI line (unless readings exist) or ketone wording. Non-keto profiles get a "Carb & plan adherence" section that also names their lifestyle.
- Test p156 now also opens every card on every main screen, reads help text, tooltips and placeholders, opens every metric drill-down, checks search labels and saved prompts, and records the Full Summary and brief prompts. Left alone on purpose: the fasting help line "On a ketogenic diet?" (it is advice for people who fast, not an assumption), the GKI drill-down (only reachable by someone logging blood ketones) and the net-carb explainer's mention of keto products.

## v3.10.1055
- New: **starter foods and recipes**, one shared pool of 147 generic foods and 71 simple recipes (typical reference values per 100 g, no brands), embedded in the app so it works offline and generated from one source (`tools/gen_food_pool.py`, data in `starter_packs/food_pool.json`).
  - **Onboarding** has a new step, "How do you like to eat?": pick Balanced, Mediterranean, Higher protein or Lower calorie (or none), and tick "Add starter foods and recipes" (on by default, skippable). Keto profiles are not asked to choose and get the low-carb set.
  - **Starter packs**: all 27 pack files carry `foodPool`, so every pack preview offers a "Starter foods and recipes" tick, matched to your way of eating.
  - **Settings** (under the condition): "Add starter foods and recipes" / "Remove starter foods and recipes". Starter items are marked source "starter", so removing takes out only those.
  - Keto gets the low-carb recipes and leaves out foods over 15 g carbs per 100 g (unless a chosen recipe needs them); everyone else gets every non-keto recipe, or the ones matching the chosen lifestyle.
  - **Demos** read the same pool, so a visitor sees the same foods a new user would get (low-carb personas the keto set).
- Tests p158 (pool), p159 (onboarding step), p152 updated (150 kcal floor for light soups and salads).

## v3.10.1054
- New: **Set my own ratio** in How I eat (carbs / protein / fat percentages, must add to about 100, 5-point margin either side).
- New: **plan adherence** for anyone with a non-keto lifestyle: a stat in the weight-journey panel and a card in the report showing the share of logged days whose split sat inside the lifestyle's ranges. Keto users keep ketosis adherence. Test p157 extended.

## v3.10.1053
- New: **How I eat** (Settings, under the condition). Conditions and goals set the requirements; a lifestyle works inside them. Pick Balanced, Mediterranean, Higher protein or Lower calorie: your condition, goal and carb ceilings are not changed. The Macro ratio card on Today then judges the day against that lifestyle's ranges ("In your range / Nearly there / Off your plan") instead of a fat floor, and the AI recipe and meal-idea prompts are told your way of eating. Ranges are typical starting points, not medical advice. Keto stays its own opt-in (Go Keto!) with its disclaimer, and wins if both are set. Not offered to keto profiles. The choice is in the demo's private keys, so it never leaks into or out of a real account. Test p157 (a thyroid persona on Mediterranean).

## v3.10.1052
- Fixed: the AI recipe, "new recipe idea" and next-meal prompts told the AI the user was on a strict ketogenic diet, and the recipe prompt told it to keep every recipe low-carb/ketogenic, whatever the profile. They now say that only for keto profiles; everyone else is told to follow their own targets and not assume any particular diet (`mhDietWho()`).
- Fixed: keto wording in the recipe-idea placeholder, the treatment-day comparison text, the onboarding carb hint, the treatment report prompt and the chat prompt for non-keto profiles.
- Test p156 now also records every AI request in the next-meal, balance, recipe-idea and chat flows for non-keto personas and fails if any mentions keto.

## v3.10.1051
- Fixed: three places showed keto wording to people who are not on a keto profile: the Insights intro to the weight journey ("coloured by ketosis"), a "Ketogenic ratio" card in the reports, and "ketosis targets" in the weather help. They now say carb target, or only appear for keto users. New test p156 opens every main screen as four non-keto personas and fails on any visible keto, ketone or ketosis wording (the Go Keto! row is exempt), and checks a keto persona still sees it.

## v3.10.1050
- New: **Go Keto!** for anyone whose profile is not already ketogenic (Settings, next to the condition). It shows a disclaimer (check with your doctor, dietitian or other qualified health professional first, and who should be especially careful) and needs a tick before it switches on. It then turns on the keto cards and wording (ketosis zones, carb ceilings, ketone prompts) and sets a 50g ceiling, without changing your profile. Stop keto mode puts your old ceilings back. Works in demos too and never leaks into or out of a real account. Test p155.

## v3.10.1049
- Changed: the demo library is now much bigger and depends on the persona. Everyone gets 33 everyday foods plus either 27 moderate-carb foods or 17 keto foods (60 or 50 in all) and 24 recipes. Low-carb personas get keto recipes (beef in cream sauce, cheesy chicken bake, salmon with garlic butter spinach, fat bombs, bacon and eggs and more); everyone else gets muscle-gain and general-health meals (chicken and rice bowl, protein porridge, turkey chilli, overnight oats and more). All generic and brand-free, with full macros. Tests p152 (thresholds raised) and p154 (keto vs everyday sets).

## v3.10.1048
- Fixed: a boiled egg (or anything with "boiled" in its name) was treated as an oil by the meal-preview fat check, because "oil" sits inside "boiled". Typing "2 boiled eggs and butter" showed a red "fat looks far too low for 100g (expect roughly 90g)" warning on the egg. The oil, butter, cream, lard, ghee and dripping checks now match whole words, and "boiled onion" no longer counts as "oil added". Test p153 (fails without the fix).

## v3.10.1047
- Changed: the demo food library and recipes are now generic. The old demo library was a copy of the app owner's own food diary (supermarket brands, beers, a wine, takeaway meals) and was low-carb for every persona. It is replaced by 48 everyday foods (chicken, salmon, eggs, oats, rice, pasta, sweet potato, fruit, vegetables, nuts, dairy, whey) and 8 recipes (chicken and rice bowl, protein porridge, salmon with sweet potato, turkey and lentil chilli, tuna and chickpea salad, lean bolognese, yoghurt power bowl, tofu stir-fry), all with full macros and no brand names.
- Changed: Alex (the muscle-gain demo persona) is no longer on a low-carb style: carb target 320 g instead of 120 g, moderate meal pool.
- Fixed: Library > Log 1 serving on a recipe whose ingredient amounts were stored as text ("300g") showed NaN kcal in the review. The review now reads the amount as a number. This also hardens real recipes saved with text amounts.
- Fixed: in a demo on the default 'Local only' setting, typing a meal gave "Couldn't reach the AI" (the demo's on-device sample answer was never reached), and with no internet it said "No internet". A demo now always uses the on-device sample answer and skips the connectivity check.
- Changed: a meal typed in the demo is matched against the demo library first (so "2 eggs and 2 slices of toast with butter" returns egg, bread and butter with their real macros); only an unmatched meal gets the generic sample.
- Test p152 (demo library: no brands, full macros, every recipe logs without NaN, typed meal matches, Alex carbs 320).

## v3.10.1046
- Changed: the demo shows Premium again, as COMING SOON. The banner link reads "Premium, coming soon", the Today card and the Trends sample chart say "Coming soon", and the preview is headed "Premium: coming soon". It was switched off in v3.10.1041 to 1045 while the demo videos were being made. The preview now gives the reasons Premium is paid for: automatic wearable sync, external data imports (Withings, RingConn, Amazfit and Zepp, Garmin, Health Connect, with new devices addable), device ranking, self-checks, "Your routine", AI included with no key to set up, and support, updates and setup help, for Android. "Register interest" still opens the register-interest page (`MH_PREMIUM_URL`). Test p132 updated.

## v3.10.1045
- Fixed: 'Edit this day by hand' on Trends sent you to Settings > Data. It now opens that day's totals (Log > History, with 'Edit day totals' already open and scrolled into view). A day with no food logged has no History entry, so it still goes to Manual Entry, and that card is now shown again if you had hidden it (the Data tab said 'Filter · 5 hidden' and the jump silently stopped at the top). Opening any section by name from search does the same.

## v3.10.1044
- Changed: the Settings row 'Condition / Protocol' is now 'Diet protocol', which is what it actually sets (the carb target and report framing). All eight language packs updated.
- Fixed: README.md had been emptied by the previous commit (the disk filled up mid-write). Restored in full.

## v3.10.1043
- Fixed: opening Settings (or starting or leaving a demo) popped up 'Carb counting: Total ✓' and 'Exercise offset disabled ✓' toasts as if you had just changed those settings. They now only appear when you actually tap them.
- Demo: the persona's calorie target now counts as confirmed for the maintain and gain phases, so Suggested Targets no longer shows a red 'carried over from a different phase' warning for sample people.

## v3.10.1042
- Fixed: 'Next meal idea' and 'Balance my macros' failed in demo mode with a JSON error. The demo's stand-in AI now returns sample combinations built from the demo person's own library (sensible picks for the categories chosen), so the flow shows a real result and 'Log this meal' works.
- Fixed: the new-user welcome card and the 'back up your data' nag no longer appear in a demo (including right after a language-change restart), since neither applies to sample data.

## v3.10.1041
- Fixed: after a language change inside a demo the page flashed your own theme and figures for about a second before the demo restarted. The page is now held back until the demo is back.
- Fixed: the app's background sync of the real server CSV files (master and combined) could run while a demo was active (and during the restart after a language change), which could mix real days into the demo and showed a 'Data loaded' toast. Those syncs are now skipped for the whole demo.
- The demo no longer shows the Premium card, the Trends sample chart or the 'See Premium' banner link (Premium is not delivered yet). One switch, MH_DEMO_SHOW_PREMIUM, brings them back.

## v3.10.1040
- Meal plan on Today is now its own card with the same move up / move down / hide controls and fold bar as every other Today card (it used to be a plain box inside Calories & macros with no controls). Saved layouts gain it just after Calories & macros. Test p149; p36 updated for the new key.

## v3.10.1039
- Changing language while in demo mode no longer drops you out of the demo (the reload used to end it and show your real account). The same persona restarts straight after the reload, in this tab only; your real data is still restored when you exit. Test p148.

## v3.10.1038
- Treatment Sessions results show whole numbers for calories, steps, millilitres and grams (2381 kcal, not 2380.8). Weight and other metrics keep one decimal.

## v3.10.1037
- Barry (neutral PEMF demo persona) now eats close to his own targets: calories about 93-105% of target, protein over target, carbs under his ceiling on most days, so his Summary reads as a good month. Opt-in via persona.calibrate; every other persona is unchanged. Test p147.

## v3.10.1036
- Fixed: folded Settings sections re-opened themselves after every reload (body shown, label still saying 'show'). The section-ordering code un-hid every section it was not hiding, which also re-opened folded bodies. It now only un-hides what it hid itself, and keeps a folded section folded when you hide then restore it. Test p146; p136 adjusted because the mover correctly skips cards with no data.

## v3.10.1035
- New demo persona Barry: the same PEMF back-pain story as Bill (weekly sessions, improving pain scores, Treatment Sessions before/after) with the app's normal header and no company branding, so it is safe for public screenshots and video. Bill is unchanged for the PEMFiT pitch. Test p145.

## v3.10.1034
- Reports > Treatment Sessions: the 'Compare against' wall of about 45 chips is now grouped (Body, Nutrition, Activity and sleep, Fasting) and shows only metrics that have data, with blood-test markers behind one expander and a 'Show all metrics' link. Selected metrics always stay visible. Test p144.

## v3.10.1033
- Demo-mode leak audit: 26 more personal-account settings (conditions, condition history, activity level, carer email, today notes, tableware, saved prompts/queries, research digests, journey overlays, steps baselines, notification prefs and more) are blanked while a demo persona is active and restored on exit or after an abandoned session. Exit also puts back any other mh_ key demo changed. p143 extended.

## v3.10.1032
- Fixed: after exiting demo mode the Settings form still held the demo persona's name, age and height, and the next profile save wrote them into the real account. Settings fields now refresh on entering and leaving demo. p143 extended.

## v3.10.1031
- Fixed: demo mode also leaked the real fat, water and per-phase calorie targets (a 1750 kcal persona showed 281 g fat). Persona fat now fills its remaining calories; real values saved and restored. p143 extended.

## v3.10.1030
- Fixed: demo mode no longer shows the real account's confirmed TDEE or carb ceiling (a 27-year-old demo persona was showing 3400 kcal). Each persona gets a formula TDEE and its own carb ceiling; real values are saved and restored on exit and after an abandoned session. Test p143.

## Docs refresh (12 Oct, no app change)

README has a "Newest" block for v3.10.981-998, the How It Works guide gained "More than one condition? Tags? Before and after.", and the premium comparison table lists starter packs and the five languages. BACKLOG holds the written launcher plan (backup incl. `debug.keystore`, step-doubling fix, moving the APK off public GitHub).

## v3.10.1029 — Nine Protocols, 27 Packs

Settings > Condition / Protocol lists nine because it only sets the carb target and report framing. It looked as if it should list all 27 starter packs, so a short line under it now says what it does and links to Change my focus, where the packs live. Test p142.

## v3.10.1028 — Hide Stays Lowercase

The fold hint on Wellness Balance and the Import-tab labels showed as capitals ("HIDE"). It now reads "▾ hide" like every other section.

## v3.10.1027 — Your Routine Matches Patterns

Your routine is now a proper Trends section, the same kind as Patterns and Your Journey: same title style, "▾ hide" fold, and the "3/8 👁 ▼ ▲" controls. It leaves the metric-card order (a saved order that still lists it is tidied automatically) and defaults to straight before Patterns; it's now moved with the other sections. Tests p136, p140.

## v3.10.1026 — Routine And Patterns Together

Patterns now always sits directly under Your routine, wherever you move the routine card: the usual first, then what goes with what. Test p140.

## v3.10.1025 — Your Routine Folds, Reads Better

Found on the real phone. Your routine now has the same "▾ hide / ▸ show" fold as Patterns. The sleep line no longer says "Last 3 nights: last 3 nights shorter". A meal window wider than four hours (a lunch of 09:27-20:50 is not a routine) now reads "varies a lot, often about 14:00". Test p140.

## v3.10.1024 — Language Gets Its Own Section

Language was tucked inside Profile. It is now its own Settings section, folds like the others, appears in the Manage filter chips and in settings search. Nothing about the nine languages changed. Test p139.

## v3.10.1023 — Dismiss, And Say So

System health gets a "Dismiss pipeline warnings" link. The warnings come from the last seven days of the pipeline log, so they used to stay for a week even after the cause was fixed. Dismissing hides what was logged so far; the same problem found again on a later sync shows again, so nothing real is hidden. "Resolve sleep conflict" now tells you when there is no open conflict (the warning is then just old log text) and when the local server cannot be reached or needs updating, instead of doing nothing. Needs the new server.py on the phone, which the normal update brings. Test p138.

## v3.10.1022 — System Health You Can Tap

Settings → Manage → Data → System health squeezed long pipeline messages into a narrow right-hand column, which pushed "Mark app errors as fixed" out of reach. The row now stacks with full-width text, the action links sit directly under the headline, each long message is cut to one line with a "Details ▾" toggle for the whole text, and a sleep-conflict warning gets a "Resolve sleep conflict" link. Test p137.

## v3.10.1021 — Routine Card Joins The Layout

"Your routine" is now a proper Trends card: it has the ▲ ▼ reorder and 👁 hide buttons, folds with Close all, belongs to the Patterns filter, restores from the Hidden strip, and is cleared by Default. It sits at the top of the saved order (existing saved orders are migrated), and shows in the 7 Days, 30 Days, All and Custom views. Test p136 covers each control.

## v3.10.1020 — Your Routine

`pattern_detector.py` was rewritten: everything is compared with your own baseline (no Excellent/Good/Low scales, no "regular exercise" label), meal times come from the whole logged history, restored-from-backup placeholders are ignored, midnight bedtimes average correctly, and each signal says how many days it still needs. Trends gets a "Your routine" card (Premium reads it from the phone's server; the demo shows a labelled sample; nothing shows on the free web app). Tests p135 and p136.

## v3.10.1019 — Premium Page, Sharper

The Premium page and in-app preview now lead with what Premium does every day: sync that feeds the early-warning checks, missing-day and source tagging, dated backups with restore, and AI included with no key to set up. The comparison table gained an AI row. Android-only and the iPhone route were added earlier (v3.10.1016).

## v3.10.1018 — Ko-fi Is Live (JustGiving button removed)

`MH_DONATE_URL` now points at ko-fi.com/maxedhealth, so the "Help keep it free" card shows in Settings → AI Provider (never in the demo). The why-free page has a matching Ko-fi button, and the old JustGiving button is gone (Headcase Cancer Trust stays).

## v3.10.1017 — Ko-fi Card, Switched Off

A "Help keep it free" card is wired into Settings → AI Provider, hidden until `MH_DONATE_URL` is set to the Ko-fi page. It is never shown in the demo or in the logging flow. Nothing visible changes until the URL is added.

## v3.10.1016 — Why Not iPhone

The Premium page has a "What about iPhone?" section: why Premium is Android only, what an iPhone user still gets from the free app, how the manual route works, and why regular backups matter. The in-app Premium preview carries a short version of the same note. Test p132 checks it.

## v3.10.1015 — Premium On Trends Too

Demo mode now also puts a locked, clearly labelled "ring vs watch, 7 days" sample chart at the top of Trends. Tapping it opens the same synced-day example. It disappears on exit. Test p132 covers it.

## v3.10.1014 — Trial Button Held Back

The "Start 14-day trial" button is hidden for now, because a trial only raises AI limits until the phone-side Premium download exists. The function and the licence service are unchanged; un-hide `#licenceTrialBtn` when that download ships (home checklist, section C).

## v3.10.1013 — Four More Languages

Portuguese (Brazil), Italian, Polish and Dutch join English, Spanish, German, French and Turkish, each with its flag, in the onboarding and Settings pickers. They cover about 1,370 to 1,390 of the app's strings, keep every {n} placeholder, and use the right speech language for voice entry. They are machine translations and need review by native speakers, which is on the home checklist. Test p133 checks files, placeholders, the nine-language picker and switching.

## v3.10.1012 — Show The Sync

The demo now has a Premium card at the top of Today and a "See a day of synced data" example: a clearly labelled, static day showing Health Connect snapshots, ring and watch end-of-day figures, the device-ranking decision with the sleep difference flagged, and the daily self-check. Removed on exit. Test p132.

## v3.10.1011 — Free Starter Allowance

The shared AI proxy now gives each device a free starter allowance (60 answers), then a small daily top-up (5), with a visible "Free AI answers left" line in Settings, AI Provider and a gentle toast at 10 and 3 left. A valid signed licence token gets a higher daily limit. The Worker also now only accepts approved models, caps response size, and allows only the web-search tool, so a stranger cannot point it at an expensive model. The app only sends the new headers once the Worker has proved it understands them, so an older deployed Worker keeps working. **Deploy `worker.js` in the Cloudflare dashboard to switch the allowance on; add a `LICENCE_SECRET` secret when the licence service goes live.** Docs rewritten to the Free web app vs Premium model (guide, story, index, legal); the full DIY guide moved to `premium/`. Also new: a licence service (`premium-site/licence.php`: device-bound keys, 14-day trial, revoke, licensed download) with a licence card in Settings, and `tools/split_premium.py` to build the public free tree and the private Premium payload (see `premium/MIGRATION.md`). Tests p126 to p131.

## v3.10.1010 — Demo Without Live AI

Demo mode can no longer reach any AI provider or the shared proxy. Every AI request made during a demo is answered on the device with a clearly labelled "Sample answer" in the right shape (meal estimate, recipe, multi-check, chat, insight), so a demo cannot spend real tokens. A "See Premium" link in the demo banner opens a locked preview of what Premium adds, with the register-interest link. Tests p125.

## v3.10.1009 — A Demo For Every Pack

Eleven new demo personas so every one of the 27 starter packs has someone to try: type 3c diabetes, heart health, Crohn's and colitis, arthritis, fibromyalgia, long COVID, PCOS, thyroid, cancer treatment, anxiety and low mood, and sleep problems. 28 personas in all. Test p124 checks pack coverage.

## v3.10.1008 — Fair Tap Size

- Every button is now at least 34px tall (the small chips, Open all / Close all, Edit, On, delete and similar were about 29px at large text). The sweep at 1.5x text size on two demo personas now finds no small buttons, no clipped text and no unlabelled buttons. The chat-bar buttons keep their theme styling by design.

## v3.10.1007 — mhstart Comes Back By Itself

- Pete's phone had lost the `mhstart` command (probably a Termux package upgrade), so the "Local server not running" box told him to type something that did not exist. On startup (Termux only) the server now writes `mhstart` again if it is missing; it never overwrites an existing one. Until the server is up once, start it with `bash ~/mh_watchdog.sh`. Tests: `p123`; also `p74` and `p107` were updated (a hard-coded old version, and a step-count tag that no longer counts as a tag).

## v3.10.1006 — No More Fake "000 steps" Tags

- The Treatment Sessions picker (and Manage tags, Compare, reports) offered dozens of junk tags such as "000 steps", "001 steps", "000 steps|active day". Cause: older device imports wrote a day's note as "12,345 steps, 7.1h sleep, HRV 40", the note is comma-separated, so "12,345" split into the fake tags "12" and "345 steps". Fixed three ways: new imports write plain digits ("12345 steps"); a one-time repair rewrites the stored notes; and device read-outs (steps, sleep hours, HRV, SpO2, bare numbers, and a typed "Exercise: 6.3k steps") are never offered as tags at all. Real tags such as "Treatment: Massage" are untouched. Test: `p122`.
- Also fixed: the new steps log line (v3.10.1005) never appeared because the merge changes rows in place; it now snapshots the old value first. Caught by `p87`.

## v3.10.1005 — The Log Now Says What Happened To Steps

- First real look at the new log viewer (Pete's phone): the logs live in `app/logs/` and are fresh (the July file was a stale old copy in a different folder), but a search for "steps" found nothing, because the pipeline only logged a generic "merge ok" line. Now, whenever a run changes the steps of any of the last 10 days, it logs one line: the date, old value, new value, which source was chosen and what every source offered (for example `steps 2026-10-12: 6000 -> 9185 (chosen: health_connect; offered: manual=6000 health_connect=9185)`). The "Steps only" filter in the viewer now answers "who replaced my typed total, and when".

## v3.10.1004 — Pipeline & Health Connect Log

- New card in Settings → Advanced: **🧾 Pipeline & Health Connect Log**. Reads every log the server keeps (`pipeline.log`, `cron_pipeline.log`, the watchdog and auto-update logs, plus the other places a pipeline log could have ended up), shows where each lives and when it was last written, flags one that has been silent for 2+ days as STALE, and can show only the Health Connect lines or only the steps lines. Has Select all and Copy. Server: `GET /logs?n=150&q=text`. Added after Pete's `pipeline.log` turned out to end in July while data was still arriving: a silent log is now visible instead of misleading. Test: `p121`.
- The Select all / Copy bar now also appears for an output that becomes visible after it was filled (opened section, switched topic).

## v3.10.1003 — Typed Steps Survive the Night

- Pete's rule for steps: during the day Health Connect gives the snapshot, the typed total is the fallback when Health Connect is not reporting, and at the end of the day RingConn / Zepp supply the true figure. The old code did not match: today the typed total beat Health Connect, and from midnight the (double-counted) Health Connect figure replaced the typed one, so typed entries seemed to vanish. Now: **today** a typed total is a floor (it shows while it is above what the devices report; Health Connect and ring/watch figures at or above it take over). **After the day ends** Health Connect can no longer replace a typed total, only a real device (RingConn, Zepp, Garmin, Withings) can, and a typed total also replaces a Health Connect figure already stored for that day. Entries from the Manual Entry screen are unchanged (always absolute). Test: `p87` (merge rules).
- Reminder: Health Connect still double-counts steps until the launcher fix in BACKLOG, so on today it can read high.

## v3.10.1002 — Consistency Sweep

- **Meal plan card:** the "+ Plan a meal" button, the plan rows and the Yes / Changed it / Skipped buttons wrapped badly or clipped at large text ("YES, ATE IT" lost its end). They now wrap, each plan row is a padded rounded box (yellow outline when it is due), and the three buttons drop to a new line when the screen is narrow.
- **Rounder, clearer buttons:** every rectangular button (copy, run, modal, neutral, settings, zoom, and the small inline ones, in every colour theme) shares a 12px corner and a heavier outline. Pills, tabs and the theme-styled chat bar are left as they were.
- **Select all + Copy** under every output area (AI answers, reports, import results, logs, diagnostics, commands). One shared bar, added next to the output so the copy is exactly the output text; hidden on empty placeholders. Falls back to selecting the text if the phone blocks clipboard access.
- **Sweep fixes:** card titles with ▲▼👁 wrapped instead of clipping at large text (22 clipped on Trends, Reports, Settings); the ▲▼ arrows are a proper tap size (they were 16 by 17px); toasts wrap instead of running off the screen (the new Share messages are long); photo, gallery and send buttons gained labels for screen readers; buttons have a minimum height. Test: `p120`.

## v3.10.1001 — Reorder Works Inside a Topic

- ▲ ▼ on Settings, Reports and Import cards could appear dead when a topic chip (for example About & setup) was selected: the card swapped places with a neighbour that belongs to another topic and so was out of sight. It now jumps over cards you cannot currently see, to the next visible one. Test: `p119` (fails on the old code, passes now).

## v3.10.1000 — Share Tries Harder

- On Pete's phone the share menu still answered "not allowed" even with a fresh tap, so the zip itself is probably not on that browser's list of shareable file types (inference). The Share… button now tries three ways in turn: the zip, then the files separately (CSV and JSON are usually allowed), then plain text for small data, and says which one worked. Only if all three are refused does it save to Downloads, with the reason. Test: `p118`.

## v3.10.999 — Share Really Shares

- Pete noticed Share seemed identical to Export. Cause (inferred from the code, confirmed by the new behaviour): Share always builds a zip, and the phone's share menu only opens if the tap is still "fresh". After the zip is built that can have expired, and the old code then silently saved a download, so it looked like Export. Now a refused share opens a small "Ready to share" box with a fresh **Share…** button (plus Cancel and "Save to Downloads instead"). If the browser has no share menu at all, the toast says so plainly instead of pretending.
- Buttons relabelled **💾 Save to Downloads** and **📤 Share…**, with a hint saying what each does (Share always makes one zip). Five-language strings added. Test: `p118`.

## v3.10.998 — Score a Past Day

- **＋ Score a past day** under the "How are you today?" card: pick any of the last 14 days, tap 1-5 for each symptom (tap a score again to clear it), Save. It goes into that day's history entry (a small food-less one is created, in date order, if the day has none; food data is never touched). Good for a day you forgot to score, or one you want filled in after a clinic visit. Appears in Compare Metrics, before/after, reports and the analyst like any other score. Test: `p117`.

## v3.10.997 — Header Fit and Translated Language Settings

- The top bar no longer squashes the LOCAL badge or the date when a language is on: the badge and date stay on one line and the controls wrap instead of clipping at large text sizes. The date follows the language (for example "12 EKİ PZT").
- The Settings > Language card's explanation and the LOCAL badge are now translated (only the language buttons stay in their own language).

## v3.10.996 — "How are you today?" Feeds Analysis Properly

- **Fixed: days with no food were losing their scores and tags.** A "How are you today?" score, a tag (e.g. "Treatment: Massage") or a per-tag note recorded on a day when no food was logged vanished at midnight, because the daily history entry was only written when there was a food log. Those days are now kept (merged into an existing wearable-only entry if there is one, otherwise a small food-less entry). Food averages and counts ignore them (0 kcal), and a day with nothing recorded is not invented. Test: `p115`.
- **Ask the analyst now sees your scores, tags and treatment days** (last 120 days) alongside the daily numbers, so a question like "did exercise, HRV or nutrition affect my headache days?" can be answered from your data. Only added when you have any. Test: `p116`.
- The language box's close button now says **Cancel** (in your language) instead of a bare ✕, and its other labels are translated too.
- Already working, checked: scores appear as Compare Metrics pills, in the before/after around a treatment or tag, in report profiles (symptoms) and in Patterns on food days.

## v3.10.995 — Translate This Screen (AI)

- When a language other than English is on, a **✨ Translate this screen with AI** button sits next to the flag in the top bar and inside the language box. It collects the English text still showing on the screen that the language pack does not cover, tells you how many phrases and where they go (your own AI provider), and only sends after you tap Translate. Notes: it can include your own notes or food names if they are on screen.
- The answers are kept on your phone (`mh_lang_user_<code>`), so each phrase is only translated once and works offline afterwards. The shipped pack always wins over an AI translation. **Forget my AI translations** in the language box clears them. Failure or a bad answer changes nothing.
- The AI is told to keep numbers, units, names and quotes, never soften medical meaning, and leave a medical term in English if unsure. Machine translation: check anything important in English. Test `p114`.

## v3.10.994 — Flags You Can See, More of the App Translated

- **Flags are now drawn pictures**, not emoji (some phones do not draw flag emoji). One sits in the top bar next to search: tap it to change language. Settings > Profile and the first onboarding screen show a row of flag buttons; the corner button when a language is on shows the flag too. English is always in the list.
- **Numbered sentences are translated.** The engine now handles dictionary entries with `{1}`, `{2}` slots, so the weather card, the "walk would close the gap" line, fasting and trends sentences, report headings, and "x/y taken" style text switch language (parts such as an effort label are translated too).
- About 240 more strings per language (Today, Trends, Reports, Settings, weather). Still English on purpose: the long Formulas and Technical Reference text and device import hints, some partial sentence fragments, and anything you typed yourself (food names, notes). Machine-assisted, not clinician-reviewed.
- Test `p111` also checks a numbered sentence and that very short patterns never hijack ordinary text.

## v3.10.993 — Meal Plan Card Tidy

- The plan card's buttons are now three equal, labelled buttons in a row (✓ Ate it, ✎ Time, ✕ Remove; when due: ✓ Yes, ate it, ✎ Changed it, ✕ Skipped), so the lone ✕ no longer looks lost. Long food names wrap instead of pushing the card wider than the screen.
- The eaten + planned totals now show your daily **fat goal** (Settings target) next to Fat, like the other macros. Test: `p105`.
- Full persona suite re-run at v3.10.992: everything passes; the two failures (p113 rounding, p14 poking the language selector) were test issues, fixed.

## v3.10.992 — Flags, Report Profiles on Tags, Planner Fasting Heads-up

- **Flags** 🇬🇧 🇪🇸 🇩🇪 🇫🇷 🇹🇷 on the language pickers, the 🌐 recovery box and the corner button. Medical terms with no safe translation stay in English (nothing is guessed); Settings says so.
- **Report profiles can be about a tag** (for example "Swim", or "Any Exercise") as well as a treatment, and the wizard shows the condition chips so a clinician can narrow the list to one condition. The saved profile, the report text, PDF and CSV use the tag name. Test: `p112`.
- **Planner fasting heads-up:** if you track fasting (a goal set, or 3+ fasts in the last 30 days) and a plan would end a fast early, the confirmation says how long after your last meal it is and when your goal would be reached. Information only, nothing changes. Silent otherwise. Test: `p113`.
- Decided not to build: demo personas applying a pack's screen layout (it would need its own restore on exit, for a cosmetic gain).

## v3.10.991 — Language Packs

- **Languages:** English (default), Spanish, German, French and Turkish. Pick one in onboarding (first screen) or Settings > Profile. Screens, buttons, hints and most toasts and cards switch over; anything not yet translated simply stays English.
- **Always a way back:** when a non-English language is on, a 🌐 button is on every screen and opens a box with **Back to English**. `?lang=en` in the address also resets it.
- Voice input and read-aloud follow the chosen language, and the AI explanations are asked to answer in it.
- Packs live in `lang/<code>.json`, are fetched once and cached for offline use. **Machine-assisted translations, not clinician-reviewed; native-speaker and clinician review welcome.** Dates, numbers and units are unchanged. Test: `p111`.

## v3.10.990 — Six More Demo Personas

- **New demo personas** for the newer cohorts: Frank (high blood pressure), Linda (asthma), Ben (multiple sclerosis), Arthur (Parkinson's), Helen (menopause), Nadia (IBS). Each has the pack's symptoms, treatments where it fits, today's scores and **day tags** on the sample history (for example Treatment: Physiotherapy, Exercise: Swim), so the new before/after and Compare Metrics tag features have something to show. Sample data only, nothing saved, and every persona says it is not advice. Persona count 17 in all.
- Demo does not yet apply each pack's screen layout or condition labels (they would need their own restore on exit). Test: `p110`.

## v3.10.989 — Tag Manager

- **Manage tags** (link under the occasion picker on Today): every tag with how many days it was used; ✎ renames it on every day (renaming onto an existing name merges them, ignoring capitals), 🗑 removes it from every day. Activity summaries and your per-tag notes are kept. This keeps "massage", "Massage" and "Massage session" from splitting the before/after and Compare Metrics numbers. Test: `p109`.

## v3.10.988 — Condition Labels, Condition Filter, Add Another Focus

- **Condition labels.** When a pack adds symptoms or treatments it stamps its condition on them (`conds`). If another pack shares a symptom, it carries both labels. Things you already had or typed yourself carry no label and so always show.
- **Condition filter** (chips at the top of Compare Metrics and the Treatment Sessions picker, shown once you have two or more conditions): tick one or several, none means everything. It filters the symptom and treatment pills and anchors.
- **Add as another focus** in Change my focus: keeps your lists, adds the pack's symptoms and treatments with its label, and combines the two layouts so a card stays tucked away or folded only if both focuses do. Switch still replaces. Test: `p108`.

## v3.10.987 — Tags As Before/During/After Anchors And Compare Metrics Pills

- **Treatment Sessions analysis** (before / day of / after) can now be anchored on a **day tag**, not just a logged treatment: pick a tag such as "Treatment: Acupuncture" or "Exercise: 10k steps", or "Any Treatment" / "Any Exercise" for every tag in that category. Same window, same 3-day minimum, CSV, share and saved queries. Tags are listed after your treatments and are never selected by default.
- **Compare Metrics** gets a Tags group: any tag used on 3+ days becomes a 0/1 "did this tag apply today" pill that can sit on a chart with HRV, carbs, headache scores and so on.
- Still to come: condition labels on symptoms/treatments/tags with a condition filter on the pickers, "Add another focus" in Change my focus, and the tag manager. Test: `p107`.

## v3.10.986 — Treatment Tags From Your Own List, No Duplicate Tag Strip

- **Occasion picker** now shows a chip per treatment on your own treatment list (any condition: Massage, Chemo, Insulin, Physio…), tapping one adds the tag **Treatment: <name>**; you can still type your own, e.g. "Treatment: Acupuncture". Works for every pack because it reads your list, not a fixed one.
- **No duplicate**: while the picker's Active tags list is on screen, the pinned 📌 strip no longer repeats the same tags (the activity nudge still shows). Test `p106`.

## v3.10.985 — Meal Planner ("I'm planning on eating this at …")

- **Plan a meal for later.** Type "I'm planning on eating 2 eggs and toast at 1pm" (needs a plan word and a time; "I had…" is never a plan), or tap **🗓 Plan for later** on any meal preview. The food goes through the normal preview (library or your own numbers, nothing estimated) and lands in a separate planned list (`mh_planned_v1`), not the log.
- **Today shows the plan** under the macro bars: each planned meal with ✓ Ate it now / ✎ Time / ✕, and totals as **eaten + planned = combined / target** for calories, protein, carbs (net-aware) and fat, with a warning if the plan would go over your carb ceiling or calorie target, or what is still to go.
- **At the planned time** the row asks "Did you eat this?": Yes (moves into the real log at the planned time), Changed it (removes the plan and pre-fills chat), Skipped. Unanswered plans never count as eaten; plans over 3 days old drop quietly. Optional "Trust my plan" switch logs automatically.
- Ambiguous hours pick the next upcoming time, with breakfast/lunch/dinner words as hints; the preview shows the time so it can be changed. Test: `p105`. Fasting-window warnings are not included (the app has no eating-window setting).

## v3.10.984 — Seventeen More Condition Packs, Disclaimer On Every Pack Screen

- **17 new starter packs** (27 in all, listed A-Z): High blood pressure, Heart health, Asthma & COPD, IBS & gut health, Crohn's & colitis, Arthritis & joint pain, Fibromyalgia & chronic pain, Long COVID & ME/CFS, Multiple sclerosis, Parkinson's, PCOS, Menopause, Thyroid, Cancer treatment, Anxiety & low mood, Weight loss (keeps the fasting card), Sleep problems. Each is symptoms (and common treatment names) plus a screen layout; they are generic starting lists, not clinical guidance.
- **Disclaimer on every pack screen**: the Starter packs list, the pack preview, and Change my focus (list and preview) all say these are starting lists of things people commonly track, not medical advice, and do not replace your own clinician. Every pack description also ends "nothing here is advice". Tests: `p99` (all packs), `p104` (disclaimer shown).

## v3.10.983 — Type 3c (Pancreatic) Diabetes Pack

- **New pack: Type 3c (pancreatic) diabetes tracking**: symptoms (thirst, urination, fatigue, unplanned weight loss, loose or greasy stools, abdominal pain, bloating, low-sugar signs), treatments (Insulin dose, Pancreatic enzymes with a meal), weight kept in front, ketosis and fasting tucked away. Ten packs in total. Covered by `p99`.

## v3.10.982 — Change My Focus, Muscle Growth Pack

- **Settings > Manage > Setup > "🎯 Change my focus (what are you tracking now?)"**: pick Everything or any starter pack (Everything / eight condition packs / Muscle growth). The preview names the Today cards that will tuck away or fold and the Trends cards that hide, and how many symptoms/treatments will be added. Switch replaces your screen arrangement with the pack's (hidden cards stay reachable under Filter) and adds the pack's lists without removing any of yours; nothing logged is touched. "Show me everything" returns to the standard layout. Works offline for Brain tumour and Keep it simple (embedded copies); the rest need the GitHub list.
- **New pack: Muscle growth tracking** (soreness, joint ache, fatigue, sleep, appetite, motivation, cramps; ketosis and fasting tucked away, weight/calories/protein/body composition kept in front). Nine packs in total. Test: `p104_change_focus`.

## v3.10.981 — Topic Chips Always Visible, Library Chip Icons, Food Category Filter

- **The topic chips (All / Body / Heart & sleep / Food / Patterns, Manage, Reports, Import, Library) are visible again, always, under the toolbar** (Pete Spence: "I can't see any sub categories anywhere"). Since v3.10.973 they sat inside the closed Filter panel and tapping one closed it again, so they kept vanishing. Only the "Hidden:" lists stay behind Filter now. The Filter button appears only on screens that have a Hidden list. History goes back to its own This Week / Month / All row with no toolbar. Tests p71 and p98 updated to match.

- **Library chips carry icons** (🍳 Recipes, 🔤 A–Z, 🥦 Food Library, 🛠️ Tools, 📋 Ingredients).
- **Food Library category dropdown**: under All items / sort, "All categories" plus the categories really in use (with their emoji). Picking one narrows the list, shows the "Showing meat only — nothing else is missing" banner with Show everything, and updates the match count. Deliberately not remembered across a reload (a narrowed list that survives a restart looks like lost data). Test: `p103_library_category_icons`.

## v3.10.980 — Close All Now Folds The Trends Metric Cards

- **Close all on Trends said "closed 7" but Weight, Heart rate, Steps etc. stayed open** (Pete Spence's screenshot): those metric cards had no collapse of their own, only the section headings did. Each metric card now folds to a one-line bar (icon, name, latest value); tap the bar to open just that card. Close all / Open all handle them and respect the chosen group (Body, Heart & sleep ...); hidden or empty cards are left alone and not counted. Remembered per card (`mh_collapse_tc_<id>`), cleared by Default. Test: `p102_trends_cards_fold`.

## v3.10.979 — 👁 Hide On Every Library Section

- **Every Library section has the 👁** (as on Today, Reports and Settings). Hidden sections wait under Filter in a "Hidden:" list (counted on the Filter button, tap to bring back, Show all). Choosing a section's chip still shows it; Open all skips hidden sections; Default clears them. State in `mh_library_hidden` (layout key). Test: `p101_library_hide_eye`.

## v3.10.978 — Clear The System Health App-Error Note

- **"Mark app errors as fixed"** under System health (Settings > About): clears the reported-errors list so the amber note goes away (it used to clear only on its own after 7 days without a repeat). Confirms first; a repeat of the same error is recorded again as New. Server: `POST /clear-client-errors`. Test: `p100_clear_app_errors`.

## v3.10.977 — Filter Toolbar On More Screens, Three New Packs, Test Plan

- **Same toolbar on History, Library and Customise** (first item, same order as every other page). History's This Week / Month / All now sit inside the Filter panel. Library gets section chips (All, Recipes, A-Z, Food Library, Tools, Ingredients) that persist and are cleared by Default (`mh_topic_library`). Customise has nothing to filter, so it shows Open all / Close all / Default with no Filter button (a screen with no chips never gets a dead Filter button). Supplements and Log (chat) have nothing to fold or filter and deliberately get no toolbar.
- **Three more starter packs**: strict keto, type 1 diabetes, cluster headache (index now lists eight). Symptoms and layout only, no advice.
- **Test plan**: `tests/TEST_PLAN.md` (automatic suite, per-feature checks, Pete's 10-minute phone checklist, release gate). Two older tests were stale rather than the app (p08 now chooses 'Show me everything' like p01; p47 follows the renamed `descForAI`). New tests: `p98_filter_rows_more_screens`, `p99_all_shipped_packs` (every shipped pack validated and applied in the app).

## v3.10.976 — AI Check No Longer Sends Guessed Grams, Layout By Voice, Half-Written Page Guard

- **The 3-AI comparison on a logged meal sent the first AI's guessed grams to all three checkers** (Pete Spence's screenshot: clotted cream 90g, raspberries 35g... then every AI "independently" guessed ~160g, the exact total). An amount is now sent only if it appears in the person's own words; guessed amounts are left out, so each AI judges the portion itself. Because their macros are then for their own portion, they are scaled to the logged amount before comparing and averaging (raw figures stay on the card, and the card says no amounts were sent). Library, History and Recipe edit forms still send the amount you entered. Test: `p95`.
- **"JS ERROR ... reading 'style'" (08:22) and the older "Invalid or unexpected token / missing )" entries**: the auto-update rewrites `maxhealth.html` in place, and a page load landing mid-write received half a file. The server now only serves a file that ends with `</html>`, retrying briefly and falling back to the last complete copy. The metric drill-down also no longer throws if its overlay is missing; it asks for a refresh. Test: `p96`.
- **Layout by voice or typing**: "Hide the fasting card", "Show the ketosis card", "Close all cards", "Open all cards", "Reset my layout" (confirms first). Only short phrases ending in card/cards/section are matched, so ordinary questions are never hijacked. Listed under "What can I ask". Test: `p97`.
- **Nudge card has Read aloud (🔊)**.
- **Documentation**: user guide gained "Make it yours" (Filter row, fold, Default, starter packs, nudges, voice); in-app Guides gained "Layout, Filter & Starter Packs" and the "Verify across 3 AIs" note now describes when amounts are sent.

## v3.10.975 — Gentle Nudges, And Three More Starter Packs

- **Optional nudges on Today.** If a starter pack tucked a card away (hidden, or folded into a bar), then a week after the pack was applied the app offers it back once: *Show it / Not now / Don't ask again*. One at a time, a week apart; "Not now" asks again in a week; cards you hid yourself are never offered; nothing appears without a tap. "Show it" also updates your pack layout so Default keeps it. Offered in order: Macro ratio, Goal check, Day mode, Fasting, Ketosis.
- **New starter packs** (symptom list and layout only, nothing here is advice): Epilepsy tracking, Type 2 diabetes tracking, Migraine & headache tracking. Available from Settings → Data → Starter packs.
- Tests: `p94_nudges.py`.

## v3.10.974 — Toolbar Always First, Meal Picker Fix, Pill Sweep

- **Filter toolbar fix on Trends**: the panel change in v973 made Trends pile up hundreds of hidden duplicate toolbars and left the real one far down the page, so the category chips looked like they had vanished. Fixed, with a test that counts toolbars per screen.
- **Same controls, same order, same place on every page**: Filter / Open all / Close all / Default is now always the first thing on Today, Trends, Reports, Settings → Manage and Settings → Data (it used to land wherever the first chip was created).
- **Next meal idea**: each picker now keeps its own selection. Opening the picker a second time retires the old one (their buttons shared ids, so taps could highlight the wrong copy). Selected categories show a tick as well as the colour, stay at full strength after Send, and **Snack** is now a clearly separate action ("Snack ideas →", dashed) rather than looking permanently selected.
- **Pill sizing swept across the remaining pill-style buttons**: Log quick buttons, History range pills, Reports ranges, provider pills, drill-down periods, tableware chip. Icons are unchanged.
- Test: `p93_toolbar_order_meal_picker.py`.

## v3.10.973 — One Filter Panel, One Pill Size

- **Hidden lists now sit inside the Filter.** Opening Filter shows one panel under the toolbar holding the topic chips and the "Hidden:" pills together (divided by a dotted line), instead of loose rows below. Works on Today, Trends, Reports and every Settings screen.
- **One pill size across the main pages**: toolbar buttons, topic chips, Hidden pills, Trends period pills (Today / 7 Days / 30 Days / All / Custom) and day-mode tags all use a single size variable (`--mh-pill-fs`), a notch smaller than before and in the same font.

## v3.10.972 — First Run: "What Would You Like To Start With?"

- New wizard step after Health Context with three choices: **Brain tumour tracking**, **Keep it simple**, **Show me everything**. The first two add their starter-pack lists and apply their screen layout (Default buttons then return to it); the third applies nothing. The choice is pre-selected from the condition picked (GBM suggests Brain tumour, anything else Keep it simple) and can be changed.
- The packs are embedded in the app so the first run works offline; a test fails if they drift from `starter_packs/*.json`. Preview mode applies nothing.
- Tests: `p92_first_run_choice.py`; `p01_new_user.py` now chooses "everything" before finishing.

## v3.10.971 — Starter Packs Carry A Screen Layout

- **Setup packs can now include a "Screen layout"**: which cards start open, folded or hidden. Shown in the pack preview as its own tick-box; importing never touches logged data.
- **Only layout settings are accepted** from a pack (anything else, including settings and keys, is refused). "Add what's missing" never overrides a screen you have arranged; "Replace" does.
- **Default buttons return to the pack's layout** once one has been applied (the confirm says so).
- **Both starter packs now ship a layout**: General wellbeing hides the advanced metabolic cards; Brain tumour tracking folds them into one-line bars and keeps symptoms/treatment open.
- Settings: **Redo setup wizard** moved into an "Advanced" fold so it can't be hit by accident.
- Export/share: "Screen layout" is a tick-box alongside the other setup items.
- Test: `p91_pack_layout.py`.

## v3.10.970 — Library Reset Link Removed

- Removed the "Reset section order to default" link at the top of the Library; the toolbar's **↺ Default** (and Settings → Reset layout on every screen) already restore Library order.

## v3.10.969 — Filter Count Fix, Themed Toolbar, Quieter Pills

- **"1 hidden" with nothing to restore fixed.** Hidden-card lists could keep keys for cards that no longer exist; they were counted in the Filter badge but never listed. `mhPruneHidden` now drops them on read (generic, dashboard, trend cards).
- **Toolbar buttons (Filter, Open all, Close all, Default) use the chosen theme accent.**
- **All chips quieter** (smaller, transparent) so the toolbar leads.
- **Chips and Hidden strips now sit nested under the open Filter** on an accent rule.
- Test: `p90_stale_hidden.py`.

## v3.10.968 — Reset Layout, And Live Values On Folded Cards

- **↺ Default** button on every screen's toolbar (beside Open all / Close all): puts that screen back to its standard layout (open/closed cards, hidden cards, their order, the topic filter) after a confirmation. **Settings → Setup → Reset layout on every screen** does the same everywhere. Only layout is touched, never anything logged; the page reloads and comes back to the same screen.
- **Folded Today cards show a live value** on the right of their bar: Weight (92.6kg), Day mode (the occasion), Ketosis (status), Calories & macros (kcal, protein, carbs so far), Macro ratio (P/F/C %), Fasting (time fasted so far) and Water (250 / 2000ml). So a fully folded Today still works as a dashboard.
Tests: p89 (new), p88, p71, p72, p73, p78, p80, p81. Full suite green at v3.10.967 (88 personas).

## v3.10.967 — Close All On Today Now Closes The Big Cards

Close all on Today said "8 closed" but most of the page stayed put: only a handful of small inner sections had a collapse control (and half of those were already hidden), while the big cards could only be hidden or reordered. Weight, Day mode, Ketosis, Calories & macros, Macro ratio today, Goal check, Symptoms, Treatment, Local weather, Fasting and Water now shrink to a one-line bar with their name; Close all does it for every card that is showing, tapping a bar opens just that card, Open all restores them, and each card remembers its state (kept through refreshes and day changes). Empty cards get no bar. The "Closed N" message now counts only what really changed on screen. Tests: p88 (new), p71, p78, p80.

## v3.10.966 — Typed Steps Are A Same-Day Catch-Up, Not An Override

The Today **Daily Steps** box says "your real total" but only fed the calorie estimate; nothing typed there reached the pipeline, so Trends kept showing the watch's stale figure (Zepp 4277 all afternoon while Health Connect, RingConn and Zepp had not synced). Typing or changing the total now also saves it as today's manual steps, marked **provisional**, with these rules (`merge_with_precedence`):
- **Today:** it is a floor. It shows while it is greater than what Zepp, RingConn, Withings or Garmin report; a device figure equal to or above it takes over (source flips from "typed in" to the device).
- **Health Connect can never beat it** (it double-counts phone + watch).
- **After midnight** the devices win outright; the typed figure only fills a day no device reported.
- **Manual Entry screen** values (and CSV template uploads) are not provisional and stay absolute.
The page re-reads a few seconds after saving. Local server only. Test: p87 (end to end plus the merge rules).

## v3.10.965 — Tableware Chip Shares The Saved-Prompts Row

The "Tableware: <set> · back to Home on <date> change" banner took a whole line above the Log buttons. It is now a short pill (🍽 set name · dd/mm) on the same row as "Browse saved prompts"; the name shortens with "…" if space is tight, and tapping it still opens the tableware settings (the full wording is its tooltip). Test: p44.

## v3.10.964 — The Phone Now Uses The Repo's RingConn And Withings Readers

The pipeline preferred an older RingConn and Withings reader kept in the phone's own `app/extractors/` folder (outside git), so the RingConn night-grouping fix and the Withings no-longer-claims-RingConn fix of v3.10.962-963 never ran there: a RingConn nap still replaced Zepp's night and Withings still read RingConn's zip. Both now come from the repo like Health Connect and manual do. A reader of your own in `data/extractors/` still wins over both.

## v3.10.963 — RingConn Nights Joined And Filed By Wake Date; Source On Every Row

- **RingConn sleep.** One night recorded as several sessions (for example 22:18-04:25, then 05:30-08:18) was filed by each session's own start date, so a night was split across two days and its second half, alone on the wake day, replaced Zepp's real sleep (2h07 instead of 8h25). Sessions are now sorted and any starting less than 2 hours after the previous one ended are joined (durations and stages added); a night is filed under the day you **woke**, like every other source; a short daytime session (08:00-18:59, under 3 h) is a nap in `sleep_nap_min`. Your real 10-11 Oct file now gives 7h42 on 11 Oct. Re-importing an export corrects the days it covers; older RingConn nights outside it keep their old (bedtime) date. This supersedes the v3.10.962 nap rule. Tests p58 (two separate nights now each keep their own date), p86 (real pattern).
- **Source on every row.** The one-line "Source:" per card was ambiguous because a card can mix devices. Each Activity, Vitals, Sleep and Weight row now carries its own small device name (Zepp, Health Connect, RingConn, Withings, Garmin, typed in). Test: p85.

## v3.10.962 — RingConn Nap No Longer Replaces The Night

A RingConn nap (11:00, 2h07) was the only session filed under today, so it became today's whole "night" and, because RingConn outranks Zepp for sleep, it replaced Zepp's real 8h25m. Two fixes: (1) a short RingConn session that starts in daytime (08:00-18:59, under 3 h) is now a nap and goes to `sleep_nap_min`, never the night; a day with only a nap has no night from RingConn, so Zepp's stands. (2) The Withings reader also claimed RingConn's "Data Export-<name>-<dates>.zip" through its "any other zip" fallback and filled the gaps RingConn had left; it now leaves those to RingConn. Re-upload the same export after updating to correct the day. Because a value already attributed to RingConn can't be overridden by Zepp, a new helper `clear_day_sleep.py [YYYY-MM-DD]` blanks one day's sleep figures and their attribution (with backups) so the right exports can refill them. Test: p86.

## v3.10.961 — Day Cards Say Where Their Figures Came From; Off-Phone Backup Advice

- Each Trends → Today / day-view card now ends with a small **Source:** line (for example "Source: Zepp (Amazfit) + Health Connect (phone)"), built from the pipeline's per-field attribution. New server endpoint `GET /field-sources` serves it. A figure that falls back to yesterday's sleep is marked as such. The app re-renders when the source changes after a sync (so a RingConn upload that outranks Zepp shows up).
- User guide gains a monthly **Keep a copy off your phone** step, and Settings → Storage shows a one-line hint. Test: p85.

## v3.10.960 — Today's Sleep Is Today's Night

Trends → Today showed sleep from **yesterday's** row (3h) over today's own (8h25m). The pipeline files a night under the day you woke (bedtime 22:35 → wake 08:18 sits on the wake date), so today's own sleep figures are last night's. Today's row now wins, and yesterday's only fills in when today has none yet. Test: p84.

## v3.10.959 — Open App Re-Reads Fresh Sync Data

The app only re-read combined.csv when it first found the server. A screen left open, or a phone app resumed, after a sync or Zepp merge finished kept showing the older figures (for example Sleep 3h after the pipeline had written 8h25m) until a full reload. It now re-checks whenever it comes back to the front and every 2 minutes while on screen; when nothing changed the check is silent. Test: p83.

## v3.10.958 — Up/Down Arrows In Chat; Up Arrow Reaches The Menu

The Log chat screen had no ↑/↓ arrows (they were left out because they sat on top of the send button). With large text the docked composer is tall and the tabs scroll out of reach, so chat now gets the arrows too, placed up the right-hand side clear of the send button. ↑ now also scrolls every outer container back up, so it brings the top menu back into view, not just the inner list. Test: p81.

## v3.10.957 — One Period Comparison, Big-Text Overflow

- **Two period comparisons are now one.** Seasonal Compare (Reports) is gone. **Compare Two Periods** (Insights → Trends) now also shows average weight, sleep, HRV and SpO2 alongside logged days, kcal, protein, carbs, steps and the weight-trend verdict. Old saved order or hidden entries for Seasonal Compare are simply ignored.
- **Large text**: with Android's large text setting, date boxes in side-by-side columns pushed past the card edge. Grid columns can now shrink and date, time and number boxes never exceed their container.
- Tests p82 (merged comparison); p50 updated.

## v3.10.956 — Top-Left Back Button

Every other back button in the app sits top-left, but the main screens had none, so once you had scrolled past the tabs there was no obvious way back. The app now remembers the screen you came from, and a round ← appears top-left once you scroll down; it takes you back one screen (press again to return). It is hidden on screens that already have their own ← (such as the metric detail pages) and sits below the offline banner when that shows. Test: p81.

## v3.10.955 — Back To The Top After Filter Change Or Close All

Choosing a Filter group or pressing Close all shortens the screen, which could leave you scrolled past the tabs and Filter bar with nothing to tap to get back. Both now return you to the top of the screen automatically (the ↑ button also appears sooner since v3.10.954).

## v3.10.954 — Back-To-Top Button Appears Sooner

The ↑ button on Settings, Insights and other long screens only appeared after scrolling 300 px, so on a filtered, short screen you could be scrolled away from the tabs with only ↓ showing and no way back. It now appears after 90 px, and ↓ appears while more than 200 px remains.

## v3.10.953 — Open all Never Reveals Hidden Cards; Show All

Found from Pete's screenshots: with cards hidden, **Open all** re-opened their content (the title stayed hidden, so a card body such as Profile appeared with no heading, and filtering looked like it had closed or hidden everything). Open all / Close all now skip hidden cards completely and only act on the chosen Filter group. The Hidden strip also gets a **Show all** button when more than one card is hidden, so a fully hidden screen can be recovered in one tap. Test: p80.

## v3.10.952 — Weekly Summary Fix, Targets Tidied, Meds Don't Break A Fast, Device File Patterns You Can Test

- **Weekly summary notification** said "over your undefined carb limit". It now reads your real Standard ceiling, uses the latest seven logged days (newest by date), and says so plainly if no ceiling is set.
- **Settings → targets**: the daily calorie, protein and fat boxes duplicated the Suggested Targets card. They now sit behind "Set my own numbers instead (advanced, e.g. from a dietitian)", with a one-line "Your targets now: …" summary above. Nothing was removed.
- **Fasting**: new "Taken with meds" setting (for example MCT oil, which helps some tablets absorb) plus your usual amount. A matching entry no larger than about 20% over that amount no longer breaks a fast, and a live line under the threshold explains exactly what is ignored. Never delay a dose to protect a fast.
- **Supplements**: removed a half-screen blank spacer under the list.
- **Manage devices**: each device shows its built-in file-name rules; 🔍 tests your saved patterns against what is in Downloads right now; adding a pattern first shows which files it would pick up (read-only, nothing is moved, file names escaped). Every pattern change keeps a restore point (last 8) and the list shows "Earlier file patterns (tap to restore)". Server: new `GET /devices/preview`.
- Added a regression test for hide-then-reorder on every screen (could not reproduce the reported problem; Pete to say which screen).

## v3.10.951 — Filter Is Set Once: Tucked Away, and Open/Close All Leave It Alone

The "Filters & hidden" button is now just **Filter**. It names the filter you have chosen and the number of hidden cards, for example "☰ Filter: Backup & restore · 2 hidden ▸", so you can see the state without opening anything. Because a filter is set once and rarely changed, **choosing a filter chip now closes the panel by itself**. **Open all and Close all no longer touch hidden cards**: they only expand or collapse sections. Restoring a hidden card is done from the Filter panel, where the Hidden strip lives. This reverses v3.10.941, where Open all also restored hidden cards; the new rule is that hidden and filtered-out cards are a decision made once and never undone by an unrelated button. Evidence label: not applicable (app plumbing). Persona p71 updated.

## v3.10.950 — Steps Baseline Automatic, Activity Level Reads Real Weekly Steps

**Incidental Steps Baseline** now has an **Automatic** switch. Automatic means the baseline follows your Activity Level using the same three presets as before (sedentary and lightly active 5,000, moderate 7,500, very active 9,500), and the card says which value it is using and why. Anyone who had typed their own baseline keeps it (manual) until they switch Automatic on; a new user starts on Automatic. Switching Automatic off keeps the current value rather than jumping. **The Activity Level itself now reads real weekly steps.** The old check needed about 44 days of step history. It now compares the average of each of the last 2 to 4 whole weeks (your auto-switch days divided by 7, so 14 days means 2 weeks) with the same tier thresholds the TDEE multiplier uses. A week counts only with 5 or more days of steps. If every week points to the same different tier, the level moves and, if the baseline is automatic, the baseline moves with it; otherwise the card says why nothing changed (for example "needs 5 or more days of steps in each of the last 2 weeks, so far 3, 7"). Someone on Light with the old default baseline of 7,500 will now see 5,000 under Automatic, so a few more step calories are credited. Evidence label: Proven for step counts as an activity measure, Speculative as an exact calorie figure (a heuristic). New test: `p77_steps_baseline_auto.py`.

## v3.10.949 — Data Tab Simplified: One Export/Import Card, Restore Apart

The Data tab had grown several cards doing overlapping jobs (two Export All buttons, a "Data Management" picker, a "Nutrition History — Import & Backup" card, a "Data Preview & Validator" and a Manual Pipeline card). It is now: **Export, import & backup** (one card), **Restore from backup** (its own card), **Sync Wearable Data** (with the Manual Pipeline as a hideable "Run a device by hand" section inside it), Wearable History, Add device, Manual Entry, and **Missing Data & Coverage**. In the export card every exportable thing is a tick box with **Select all / Unselect all**; choose **One zip** or **Separate files**, then Export or Share. "Everything" is spelled out: meals (master.csv), wearable history (combined.csv), library, recipes, routines, supplements, strength log, the symptom / treatment / report-profile / tableware / device setup, and a full app backup .json. It does not include the raw files in the device inbox folder. Import takes any file made there: CSVs, a setup pack, a full backup, or a zip of them, each routed by what it is (meals and wearable CSVs go through their existing importers; lists go through the preview; a full backup asks before replacing). Restore now also works **from a backup file** (.json or the zip), with a confirmation that names the backup date. The old **Data Preview & Validator** was never about files: it summarises how much of your history has meals, steps, sleep, heart rate, HRV, SpO2 and weight, and where the gaps are, so it now sits inside Missing Data & Coverage. "Clear today's log" moved behind a small "More" fold. Evidence label: not applicable (app plumbing). New test: `p76_data_tab.py`; p50 and p75 updated.

## v3.10.948 — Setup Packs Finished: Safer, Wider, With Starter Packs

Four additions to v3.10.947. **Safety:** a pack can come from anyone and some lists show names without escaping them, so every imported text value now has angle brackets stripped and is length-capped, and the preview escapes the pack's own header; a test feeds in a script-bearing pack and checks nothing runs. **Wearable devices** joined the pack (device names, file patterns and source order, never data); importing pushes them to the server's device list. **The old CSV import** (Food Library, Supplements, Recipes, Routines) now opens the same preview instead of silently replacing: Add-what's-missing by default, Replace behind a confirmation, and a "these are my own foods: keep their locks" tick so restoring your own library doesn't lose its locks. The Strength Log keeps its replace behaviour but now asks first. **Starter packs:** a 🌱 button (Import mode) fetches ready-made lists from `starter_packs/` on GitHub and opens them in the same preview. Two to begin with: "Brain tumour tracking" (symptoms and treatments people commonly track) and "General wellbeing" (six everyday symptoms). Guide: the ARISTOCRAT Phase I wording now states the 27-patient size and wide uncertainty instead of calling the signal "remarkable". **Also fixed (found by the full test run at 2 am):** a snack logged just after midnight (before 04:00) in "Today" was treated as the late end of the previous evening, which put it in the future and blanked the live fasting timer. Before 04:00 still counts as the late end of that day when it is on a past day's log, but an entry that would land in the future now keeps its real clock time. Persona p63 gained a time-travelling check for both cases. Evidence label: not applicable (app plumbing). Persona p75 extended.

## v3.10.947 — Setup Packs: Share What You've Built

Setting up plates, supplements, symptoms and report profiles from scratch is what puts new people off. The Data Management card (Import tab → Data) already exported single datasets, but as separate CSV files and with no preview on the way back in. It now also handles **setup packs**: one small `.json` file holding only the setup you tick, with no entries, history, labs, keys or your name. New ticks in the picker: **Symptom list, Treatment list, Report profiles, Tableware sizes** (alongside Food Library, Supplements, Recipes, Routines). New button **📦 Share setup as one file** hands it to the phone's share sheet (falls back to a download). Choosing a pack on the Import side opens a **preview** listing each section with "N new, N already there"; the default is **Add what's missing** (nothing of yours is changed or removed), with **Replace** behind a confirmation. Details that matter: shared foods always arrive **unlocked and marked "from pack"** (a locked value is a promise the receiver made themselves, so it can't be inherited, and the receiver's own locked foods stay locked); report profiles never carry "last sent" dates; ids are remapped so a profile still points at the right symptom and treatment; tableware merge only fills your Home sizes where they're empty and adds sets and items you don't have. The Strength Log and Full App State are deliberately left out of packs. The old CSV import is unchanged (it still replaces). Evidence label: not applicable (app plumbing). New test: `p75_setup_pack.py` (it also caught my own first-draft bug where a merge unlocked the receiver's locked foods).

## v3.10.946 — "Your Phone Is Behind" Warning

Jill's phone sat on v3.10.739 for a month while the app cheerfully said "latest version": the existing update banner only notices a newer copy from the phone's *own* server, and that server had stopped pulling from GitHub (Android had killed Termux's cron). The app now also reads the published README's Version line from GitHub (at most every 6 hours, quietly skipped when offline) and compares it with its own version numerically. If GitHub is ahead, a small banner at the top says which version the phone is on and which is out, shows the Termux command (`bash ~/mh_autoupdate.sh`) with a Copy button, and can be dismissed; a dismissal holds until a still newer version appears. Settings → About shows the same warning line, and the CHECK FOR UPDATES button now answers "behind" truthfully instead of "latest". Nothing is changed or downloaded by the check. Evidence label: not applicable (app plumbing). New test: `p74_behind_github.py`.

## v3.10.945 — Troubleshooting Tools Join Advanced; Collapsed Rows Obey Filters Again

Pete Spence: the troubleshooting tools "should definitely be in advanced". The "⚠ Advanced — Troubleshooting Tools" block used to sit wherever it happened to fall in the page, which put it mid-list between Device Precedence and Formulas. It now belongs to the Advanced section of Settings, Manage: shown under **All** and under the **Advanced** chip, hidden under the other chips, and always kept last, including after a card is reordered. The Advanced chip's note mentions it. **Bug fix for v3.10.944:** the one-line collapsed rows forced `display:flex !important`, which overrode both the chip filter and the eye (hide) button, so a collapsed screen would have shown every card regardless of chip or hidden state. The flex rule is no longer forced, so filters and hide win again; a stray wrapper margin that left a blank gap in a collapsed list is also removed. Personas p72 (troubleshooting placement under every chip, last place, survives reorder) and p73 (collapsed rows obey the chip filter and the eye button) cover both; the full suite (p01 to p73) passes.

## v3.10.944 — A Collapsed Card Shrinks To One List Row

Pete Spence, with a screenshot of Settings after Close all: "Should these not shrink to the list?" Collapsed cards kept their full-size headers: titles wrapped, the position number, eye and arrows scattered over several lines, and Add / Clear all / Log Panel / New buttons sat under a closed card. A collapsed card's header is now flagged (`mh-collapsed`, set by tapping the header, Open all / Close all, and the saved state at load) and CSS turns it into one line: title on the left (truncated with an ellipsis if long), position number, eye, ▼ and ▲ lined up on the right, action buttons tucked away until the card is expanded. Headers that held bare title text are wrapped once so truncation works. It applies on every screen. Persona p73 checks every collapsed row is a single line, the badge sits inside its row, no buttons show while collapsed, they return on expand, and the state persists across a reload. The full persona suite (p01 to p73) passes.

## v3.10.943 — Open All / Close All Act On What You Are Looking At; Advanced Is A Section

Pete Spence: Open all appeared to do nothing when cards were hidden, and it should act on everything only when All is selected, otherwise only on the chosen set. **Scope:** the toolbar now follows the chip row. With All selected it acts on every card on the screen; with a chip selected (Me & targets, Food, and so on) it acts only on that group. **Open all** now also restores cards hidden with the eye button, within that scope, and the toast says how many sections it opened and how many it restored. **Close all** only collapses; it never hides or un-hides anything, because hiding is a deliberate choice. **Advanced** is now an ordinary section chip in Settings, Manage holding the six technical cards (Formulas & Technical Reference, Device precedence, Exercise offset, Incidental steps baseline, Report profiles, Idle timeout), with a plain-English note when selected. All still shows everything, and the other chips no longer contain those cards. The on/off Advanced switch is gone. Personas p71 (scoped Open all, restore, Close all leaves hidden state alone) and p72 (Advanced as a section) updated; the full suite (p01 to p72) passes.

## v3.10.942 — One Button For The Pills, Open All / Close All, A Clearer Advanced

Pete Spence, with a screenshot: the "Hidden:" strip listed every card and took half the screen, "Advanced on" explained nothing, and the v940 on/off switch "didn't land". Three changes. **One button per screen:** each screen with chip rows or "Hidden:" strips (Today, Trends, Reports, Settings Manage and Import, multi-metric sections) now starts with **☰ Filters & hidden (N)**. Everything behind it (topic chips, the Advanced chip, every Hidden: pill) is collapsed by default; tapping it shows or hides them all, and the choice is remembered. The pills themselves are unchanged. The v940 Settings switch is removed. **Open all / Close all:** two buttons beside it expand or collapse every collapsible card on that screen and remember the state. **Advanced redefined:** it now holds only the technical settings a newcomer would not understand, namely Formulas & Technical Reference, Device precedence, Exercise offset, Incidental steps baseline, Report profiles and Idle timeout. Carer & Clinician and Tableware move back to everyday. The chip reads "⚙ Advanced ▸/▾" with a plain-English line saying what is inside. Persona p71 was rewritten for the toolbar (default collapsed, one global state, count, Open/Close all, persistence, restoring a card still works), p72 for the new Advanced list; the full persona suite (p01 to p72) passes.

## v3.10.941 — Simple And Advanced Settings

Pete Spence: offer everything needed for most tasks under Settings, and the rest under Advanced. Settings, Manage now opens with the everyday cards (Profile, Carb targets, Water, Fasting, Notifications, AI provider, Supplements, Symptoms, Treatments, Lab results, Premium, About, Setup). Eight rarely-touched cards sit behind a new **Advanced** chip beside the topic chips: Formulas, Device precision, Exercise offset, Tableware, Steps baseline, Report profiles, Carer and Idle timeout. Nothing is removed or switched off: an advanced setting keeps working and keeps its value while hidden, a settings search always reveals the card it found, and the on/off choice is remembered. It defaults to off. Persona p72 checks hidden, shown, reload, toggle back and search reveal; the full persona suite (p01 to p72) passes.

## v3.10.940 — One Switch For The "Hidden:" Restore Buttons

Pete Spence: "a single hide and show on the hidden pills for all appropriate screens". There are five separate "Hidden:" strips (Dashboard, Trends, the generic Reports/Settings/Import screens, the multi-metric sections and the multi-metric legend), each showing a button per hidden card. Settings, in the Setup card, now has **Show the "Hidden:" restore buttons**: one switch that hides or shows all of them together (a body class, so no screen needed changing). It defaults to on, so nothing changes until you turn it off. Turning it off hides only the buttons; hidden cards stay hidden and come back with the switch. The choice survives a reload. Persona p71 checks default, off, on, reload, and that hiding the strip never un-hides a card.

## v3.10.939 — Fasting Exports Record The Calorie Limit Used

Pete Spence asked whether a 100 kcal fasting limit would be acceptable instead of 50. It is already a setting (0 to 500), but changing it silently rewrites every past fast, so an export could not say which limit it was measured with. The Every fast list now states the limit in use, and the CSV gains a `meal_counts_from_kcal` column on every row. The clinician report already carried the limit in its footnote. Persona p70 now checks the column at the default and after the limit is changed to 100.

## v3.10.938 — Every Fast, Kept And Listed

Pete Spence asked whether there was a fasting history report and whether fasting should be kept for the full history rather than 30 days. Checked first: nothing was ever discarded, because fasts are recalculated from the whole meal log each time, and the Fasting report already had an All-time tile beside the 30-day one. What was missing was any way to see the individual fasts. The Fasting report (Insights, Reports) now ends with **Every fast**: one row per measured fast since logging began, newest first, showing the last meal, the next meal and the length, with a tick when it met your goal and an *extended* tag for multi-day fasts tagged Fasting. Chips filter All, Extended, At goal and Under goal; the first 20 show, with Show all. Days that cannot be measured (no logged meal time the evening before) are counted in a note, never estimated. **Download all fasts (CSV)** saves the full history. The printable clinician report now adds an all-time line under the last-30-days fasting figures. It sits inside the existing Fasting card, so the card's show/hide and reorder already apply. Persona p70 builds 60 days of meals with a known gap and a known 36h extended fast and checks durations, order, filters, the unmeasured note and the CSV row count.

## v3.10.937 — TDEE Recheck Nudge Offers A Suggested Figure (Review And Confirm)

The recheck nudge (v3.10.820) said your confirmed TDEE might be out of date but left you to work out a new one. It now adds a **Review a suggested TDEE** button. The suggestion is rough on purpose: the gap between the weight change you expected on your current goal and what actually happened, turned into kcal a day with the 7,700 kcal per kg rule of thumb, moved at most 300 either way, rounded to the nearest 10, and no button at all if the change would be under 50. Tapping it shows the old and new figures with a plain caveat (weigh-ins are noisy; treat it as a starting point; re-check in a couple of weeks). **Nothing changes until you confirm**; Cancel keeps the old figure. Confirming goes through the normal save, so the confirmed date is re-stamped and the nudge cycle restarts. Evidence label: Speculative as a number (a heuristic), Proven as a prompt to re-check. New test: `p69_tdee_suggestion.py`.

## v3.10.936 — Portion Edits Measure Against What The Entry Shows Now

Follow-up to v3.10.935, where the grams box was found to measure against the amount an entry was first logged with ("logged as 15g") while the form's numbers are for the amount it shows now (8g). Three fixes in the portion edit: (1) the grams box now measures against the amount shown now and says so ("now 8g"), so typing the current amount is 100% and typing half is 50%; (2) repeated edits compound correctly (8g halved is 4g, with the badge going 53% to 27%, where before the amount was recalculated from the first-logged 15g and came out as 8g again); (3) a save that changes nothing, such as only correcting the meal time, no longer wipes the portion badge. New test: `p68_portion_baseline.py`.

## v3.10.935 — The Portion Box Accepts "8g"

Pete Spence, with screenshots of the edit form: "It won't let you enter a g in the new portion size box." The "or type the new portion" box was a numbers-only field, so a unit typed after the amount was refused, and on a phone the number keyboard has no letters. It is now a text box with the decimal keypad: "8", "8g", "8 g", "8G" and "8,5" all work, and the multi-ingredient form's "scale entire entry to" box got the same fix. Test `p54_portion_grams.py` now types units in both forms (it fails on the old code, where the browser refuses the text). Not changed, flagged: the box works out the percentage from the amount the entry was first logged with (the "logged as 15g" beside it), not from the amount it shows now, so for an entry already trimmed once the two can differ. Typing 8 on that MCT entry gives 53% of the 15g figures.

## v3.10.934 — The Wearable Placeholder No Longer Leaks Into Meal Features

Pete Spence asked whether the personas had been updated to cover the Meals-card bug. They had not, because no persona used a day with wearable data and no food, so a sweep of everything that reads meals was done. The placeholder entry (23:59, 0 kcal, date as its id) was leaking into three more places: **Top foods** counted "4,093 steps, 3.6h sleep..." as a food, the **"usual first meal" nudge** treated 23:59 as a first-meal time on those days (pulling the usual time later), and the **AI's list of what you ate yesterday** included it as a meal. All three now use one shared check, `mhIsDeviceStub()`, as the Meals card does. Fasting was already safe (0 kcal is under the threshold). Left as it is on purpose: the History list still shows the wearable summary line for such a day, since it is index-based and doubles as that day's device summary. A real meal logged at 23:59 with calories still counts everywhere. New test: `p67_wearable_stub_leaks.py`.

## v3.10.933 — No Meals Card On A Day With No Meals

Pete Spence, with a screenshot of Trends: "Meals by calorie contribution? Nothing displaying. Should there be?" No, there should not. A day with only wearable data (steps, sleep, HRV) is stored with a placeholder entry timed 23:59 and 0 kcal so the day exists in history, and the Meals card was listing that placeholder as if it were a meal ("4,093 steps, 3.6h sleep, HRV 25.6, SpO2 94.7%", 0 kcal, 0%). The placeholder is now left out, and with no real meals the card does not appear at all. Days with real meals are unchanged. New test: `p66_wearable_only_day.py` (fails on the old code, passes on the new).

## v3.10.932 — Meal Time Can Be Corrected When You Edit An Entry

Pete Spence: "Updating portion sizes would adjust the mealtime, so we'd need an update timestamp or change switch." Checked first: editing a portion (or any value) has never touched the time a meal was eaten, so fasts are not disturbed by portion changes (proved in the new test). The gap was the other way round: a time could never be corrected, and meals logged to a past day without a time stayed "approximate" and were ignored for fasting for ever. Both edit forms (single item and multi-ingredient) now have a **Meal time** field. It is blank for approximate entries, saving without choosing a time leaves them as they were, and choosing one sets the time and clears the approximate flag. Cancel discards it. New test: `p65_edit_meal_time.py`.

## v3.10.931 — Pete Spence, In Full

Pete Spence: "it's about time to change all references in the app and documentation of Pete to Pete Spence". Every reference in the app (Settings "Developed by", comments, messages), the landing page, README, TECHNICAL.md, the user guide, story and why-free pages, the GBM patient guide, CODEOWNERS, the server and the update scripts now uses the full name. Left alone on purpose: real export file names such as `Activity-Pete-*.csv` and `Data Export-Pete-*.zip` (the parsers match the names the devices actually produce), the test personas' typed-in name, and the Android launcher source (outside this repository). New test: `p64_full_name.py`.

## v3.10.930 — Fasting, Built Into The Whole App

Pete Spence: fasting has to be "fully embodied into the system, not just a bolt on", for everyone with or without a condition, and a help tip is needed because "a lot of people think longer is better". Every logged meal already carries a time, so fasting is **measured from the existing log with no new entry**, and past days count retroactively. Overnight fast for a day = its first meal minus the previous logged day's last meal; eating window = last meal minus first. A meal is any entry at or above a kcal threshold (default 50, Settings), so a black coffee or a supplement never breaks a fast. Times before 04:00 count as the late end of that day. Entries logged to a past day without choosing a time are now marked `timeApprox` (their stored time is when they were logged) and are ignored. A multi-day fast counts only when every day between the two meals is tagged Fasting. **Today:** new Fasting card (live time since last meal, goal bar, last completed fast, last eating window, condition note), with show/hide, reorder and an order migration for saved layouts. **Settings > Manage:** Fasting card (your own overnight goal, default 12 h, and the threshold); both are `mh_` keys so they travel in backups. **Trends:** Overnight Fast card (bars against a goal line, longest, % at goal, average eating window) with hide/reorder and order migration. **Compare Metrics:** Overnight fast and Eating window in the Nutrition group. **Reports:** Fasting section (last 30 days and all time, plus days after a fast at or above your goal against the rest on ketosis/on-target adherence, sleep and GKI, labelled as an association) with collapse/reorder; also a Fasting block in the printable report and a FASTING line in the AI context (the goal is the person's own, no medical target, association only). **Conditions:** diabetes gets a plain caution about glucose-lowering medicine, epilepsy about anti-seizure medicine, migraine a note on meal gaps as a trigger, GBM/keto a Proven / Early stage note linking fasts to ketones and GKI. **Help tip:** longer is not better; ketogenic eating already sits close to a fasting state; fat or protein taken with medicine barely moves insulin or glucose and never means skipping a dose. Persona `p63_fasting.py`.

## v3.10.929 — A Silent Connection No Longer Holds The App Up (Service Worker 2.4)

Pete Spence tested the web version in airplane mode (a VPN icon still showing), pressed Home and the page that came back was the landing page, and it was slow to appear. Three causes, all fixed. (1) A connection that is on but silent makes the browser wait its own long timeout before using the saved copy. The service worker now shows the saved copy if the server has not started answering within 3 seconds (time to first response only, so a slow download is never cut off) and refreshes it in the background. (2) The landing page (`/maxhealth/`, `index.html`) was not covered by the saved-copy fallback; it is now. (3) The landing page's Google Fonts stylesheet blocked rendering; it now loads without blocking, as the app already did. Also found by the new test: the bundled Chart.js / jsPDF / JSZip `<script>` tags block the page while loading, so with a silent connection the app never finished starting. They are now saved at install and served from the saved copy, refreshed in the background. Wording: the welcome screen no longer says "no subscriptions"; the landing page's "0 subscriptions" tile became "Free web version", and its wearable-sync line points to Premium first with the Termux DIY route second. The step-by-step Termux setup guide moved off the public landing page to an unlisted `premium-site/setup.html` (branded, `noindex`) for Premium customers; the landing page now has a Premium section with the register-interest link in its place. Persona `p62_silent_network.py` stops the server mid-test so connections are accepted but never answered; it hangs on the old worker and passes on the new one.

## v3.10.928 — Premium (Local Version) Card And A Register-Interest Page

Pete Spence's plan: keep the web version free, offer the local Android version as a paid Premium, and until payment is set up send interested people to a register-interest page on pspence.co.uk. New **Premium (local version)** card in Settings > Manage (show/hide, reorder, site search). A cloud visitor sees what local adds (automatic Health Connect wearable sync, data on your own phone, works with no signal, setup help and updates) and a **Register interest** link that opens `MH_PREMIUM_URL` in a new tab (`noopener`); the app itself sends nothing. A local user sees a thank-you instead. New `premium-site/` folder: `index.html` (page with an unticked consent box and a plain privacy note) and `register.php` (validates email, requires consent, honeypot, 30 s rate limit, saves to a private CSV above the web root, guards spreadsheet formulas, emails a notice) plus a GoDaddy cPanel README. The repo already carries an all-rights-reserved LICENSE. Persona `p61_premium_card.py`. The page is dark to match the app, carries the MaxedHealth icon (favicon, header, footer, link preview), shows the four Premium benefits as cards and is checked at phone and desktop width. Second pass: brighter secondary text, seven benefit cards (adds full offline mode, device extractors including adding new ones, device precedence with sleep-conflict flagging, self-checks and auto-update) and a Free web vs Premium table. The in-app card lists the same benefits.

## v3.10.927 — One-Tap "Share Backup" For Cloud Users

Pete Spence: "Anything that doesn't involve Android Studio is good to work on." A browser app on a phone cannot back itself up in the background, but it can hand a file to the phone's share sheet in one tap. New **📤 Share backup to Files / Drive / iCloud** button in Settings > Data & Backup and in the Today backup reminder. It builds the same zip as Export All Data and passes it to the share sheet, so you can send it to Files, Google Drive, iCloud, email or a message. The button only appears on browsers that can share files (phones, mostly); elsewhere it stays hidden and Export All Data still downloads as before. A cancelled share is not counted as a backup, so the reminder keeps nagging; a completed one is. If the share fails for any other reason it falls back to the normal download. p59 extended (button shown/hidden by capability, cancelled share not recorded, completed share hands over a zip and is recorded).

## v3.10.926 — Cooking Fat: Say So Instead Of Silently Counting Zero

Pete Spence: "Say go" on the hidden-fat idea, after the research showed photo apps miss roughly 30 g of fat per meal (oil and butter that soaked in). The AI prompt already itemised visible oil, sauce and butter and already refused to add ingredients you did not mention. The gap was the case in between: food that was clearly fried, roasted or pan-cooked with no fat visible or stated. New **cooking fat note** rule: the AI still adds nothing and invents no amount (your "never add unlisted ingredients" rule stands), but ends the message with one line: "No cooking oil or butter counted - tell me what you used and how much and I'll add it." It stays quiet when you already gave the fat, when fat is visible and itemised, or when nothing was cooked in fat (raw, boiled, steamed, microwaved, ready meals, labelled packaged foods). Prompt-only change; new p60 guards the rule wording so a later edit cannot quietly drop it.

## v3.10.925 — Protecting Cloud Users' Data From Being Lost

Pete Spence: "Is there any way to stop MaxHealth from having the cache cleared or to either highlight any data outstanding that would be lost or fire a warning?" The honest limit first: the browser, not the app, decides when a website's data is deleted, and no web page can force it to keep it. (Clearing "cached images and files" does not touch the app's data; clearing "cookies and site data" does.) So three layers:
- **Ask the browser to protect it.** The app now requests persistent storage (`navigator.storage.persist()`) shortly after start. If granted, the browser will not delete the data to free space. It can be refused, so Settings > Data & Backup shows which one you have ("🛡️ granted" or "⚠ not promised").
- **Say what would be lost.** For cloud users the backup banner on Today now appears after 7 days (was 14) or as soon as 5 days of entries are unsaved, and says how many days of entries (food and readings) have been added since the last backup, instead of a generic "it's been a while". Local (Termux) users are unchanged because the server backs up for them.
- **iPhone:** in a normal Safari tab (not installed) the banner and the Settings line explain that Safari can delete a website's data after 7 days without a visit (Apple's WebKit policy), and that adding MaxedHealth to the Home Screen avoids that.
- Not done: automatic backup for cloud users (a browser cannot write files in the background on a phone). A "share backup to Files/Drive" one-tap option could come later.
- Test: p59 extended (storage requested, both Settings states, banner names the unsaved days and clears after a backup, iPhone Safari tab recognised).

## v3.10.924 — Hide "Push To Local Server" For Cloud Users

Pete Spence: "Yes please" (the leftover found by the cloud persona). The Import tab's "🔄 Push this app's data to the local server" button is hidden when there is no local server, and shown again as soon as one is found. p59 now checks it.

## v3.10.923 — Cloud-User Persona (Daily Watch)

Pete Spence: "We probably need to do a full test as a cloud user. Could this be simulated and added as persona so we can keep a daily watch?" New `tests/personas/p59_cloud_user.py`, picked up automatically by the nightly run (it runs every `p[0-9]*.py`). It simulates a web-only visitor (iPhone or browser, no local server) by serving the page from a non-localhost host with every other request refused, then: onboards; confirms the app knows there is no server; walks all 10 screens checking for page errors and for Termux / `mhstart` wording outside the Import tab; checks the Sync card explains cloud mode, the Sync button is off and no background-sync banner shows; imports a CSV, checks Missing Data lists the right days, fills one gap and a brand-new day with Manual Entry; reloads the page and checks the hand-entered values and imported rows survived. No app change in this release.
- Found while building it, not changed (flagging rather than expanding scope): the Import tab still shows "Push this app's data to the local server" to cloud users. It does nothing useful for them.

## v3.10.922 — Wearable Sync Card Says Plainly It Is Not For Cloud Mode

Pete Spence: "How is the wearable sync card dealt with for these users? Is it hidden or carry a message saying that it's not for cloud use?" Checked: it was shown, with the Sync button greyed out, but the text said "Local server not running" and the panel under it told people to open Termux and type `mhstart`, which an iPhone or browser-only user cannot do. Now, on the web (cloud) version the card says "Wearable sync is not available in cloud mode. It needs the local version of MaxedHealth, which runs on an Android phone." and points to Manual Entry, the importers below it and Data Backup; the Termux panel is not shown. On the Android local version the old "server not running" help is unchanged. Test: p57 extended (page served from a non-localhost host with every other request blocked).

## v3.10.921 — Manual Entry And Missing Data Now Work In Cloud Mode; Bolder Log-Confirm Buttons

Pete Spence: "Yes to the cloud fix" (and a screenshot of the log-confirmation buttons asking for bolder text).
- **Cloud / GitHub Pages / iPhone users can now use Manual Entry.** With no local server, the same screen saves into this browser's own data (the same place a combined.csv import fills): the day is merged into the in-app history, and the browser's cached combined.csv is updated so it survives a reload. Only the typed fields are written, other days are untouched, and a day you open shows what the browser already holds for it. Local (Termux) behaviour is unchanged and still goes through the server.
- **Missing Data card** now works in cloud mode too: it works out the same gaps (no steps, heart rate or sleep on a finished day in the last 14) from the browser's data. The "Edit this day by hand" link on Trends is back for everyone (the v3.10.919 hiding is removed because it is no longer needed).
- **Bolder buttons:** "Log it ✓", "Save only", "Cancel" and "Verify across 3 AIs" in the log-confirmation panel now use bold text.
- Honest limit: in cloud mode there is no wearable sync, so data in the browser only exists from imports you do by hand, and clearing the browser's site data clears it (use Data Backup). Test: p57 extended with a cloud phase (server blocked: gaps, save, cache, shrinking list).

## v3.10.920 — RingConn Second Sleep Session: Broken Nights Joined, Naps Kept Separately

Pete Spence: "Yes to Ringconn second period." RingConn can record several sleep sessions under one date, and until now only the longest was kept; the rest were silently dropped (73 dates in the old export had this). Rule, per date: the longest session is the night. A short extra session (under 3 hours) that starts or ends within 2 hours of the night is a broken night (woke, got up, slept again), so its minutes and stages are **added to the night**. A short extra session further away than that is a **nap**, stored in a new field `sleep_nap_min` and shown as "Nap (separate)" in the day's Sleep card; it does not change the night's total. A long second session (3 hours or more) is a different night under the same date label and is ignored as before.
- Applies to RingConn exports imported from now on. Dates already in combined.csv are not rewritten (the merge never overwrites a source with itself), so nothing already settled changes.
- New column `sleep_nap_min` in combined.csv (old files simply gain an empty column). Not offered in Manual Entry.
- Test: new p58 (plain night, joined broken night incl. stages, nap, long second session ignored).
- Judgment call, flagged: the 3-hour and 2-hour limits are my defaults; they sit at the top of `extractors/ringconn.py` (`NAP_MAX_MIN`, `NAP_JOIN_GAP_MIN`) if they need tuning.

## v3.10.919 — New Day-Fix Links Respect Cloud Mode

Pete Spence: "How will all these new features affect cloud and Apple users?" Checked: Manual Entry saves through the local server, which cloud (GitHub Pages) and iPhone users do not have. The sync banner already stays hidden without a server, but the new "Edit this day by hand" link would have led to a form that cannot save, and the Missing Data card would have said only "could not check". Now the link is hidden without a local server, and the card explains it is a local-server feature. Everything else from 907-918 (photo ruler, tableware, grams, notifications card) runs in the page and works the same in cloud mode. p57 extended.

## v3.10.918 — Missing Data: Gap Finder With One-Tap Fix

Pete Spence: "Plough away" on the gap finder. A stalled sync leaves whole days without steps, heart rate or sleep, and they are easy to miss. New card **Settings > Import > Missing Data** lists the finished days in the last 14 days that lack any of those three (today is left out, it is still in progress; days before your first recorded day are not counted). Each row shows what is missing and a "Fill in" tap that opens Manual Entry on that day.
- Server: new `GET /data-gaps?days=N` (1-60, default 14) reads combined.csv; a day with no row at all counts as missing everything.
- The card has show/hide and reorder like the other Import cards, sits in the "History & entry" chip group and is findable by site search ("missing", "gaps").
- Test: new p57 (gap rules incl. empty rows, today excluded, pre-history ignored; row opens the right day; hide/reorder controls present).

## v3.10.917 — "Edit This Day By Hand" On Every Day

Pete Spence: "Could it not be a simple link on each previous days, so as you navigate, the option is there per day?" The Trends day navigator (← →) now shows a small "✏️ Edit this day by hand" link under the date. It opens Manual Entry on exactly the day you are looking at (today, yesterday, any day back), so a gap you spot while browsing is one tap from fixing. The sync-warning sheet's date box stays for when you already know which day. p56 extended.

## v3.10.916 — Pick Which Day To Fill In

Pete Spence: "What if it's not yesterday?" The Manual Entry link in the sync help sheet was fixed on yesterday. The sheet now has a date box (defaults to yesterday, cannot pick the future); the button opens Manual Entry on whichever day you chose. The Settings "fill a missed day by hand" link still goes to yesterday, and you can change the date in Manual Entry itself. p56 updated.

## v3.10.915 — Sync Warning Now Links Straight To Manual Entry

Pete Spence (8 Oct): "A link to manual adjustments from here maybe? It would make sense." Since a day the background sync missed is not recovered automatically, the warning now offers the fix.
- The sync help sheet has a "Fill in yesterday by hand (Manual Entry)" button: it closes the sheet, opens Settings > Import > Manual Entry, expands it and sets the date to yesterday (existing values for that day load so you only fill the gaps).
- Settings > Sync age warning also has a "fill a missed day by hand" link.
- Test: p56 extended (sheet closes, date is yesterday, section is visible).

## v3.10.914 — The App Now Tells You When The Phone's Background Sync Has Stopped

Pete Spence (8 Oct): the launcher's 30-minute sync had silently stopped (battery rules, found with the launcher's diary), and "users are going to need to be aware of all these. Either a script to check and fix, or to report if changed."
- **Fixing is not possible from the app or a script:** Android deliberately stops an app from lifting its own battery limits, so nothing can switch "No restrictions" on for you. What the app can do is notice the symptom and tell you, so that is what this does.
- **How it notices:** the launcher writes a line to its own diary each time the sync service starts (every 30 minutes when healthy). The server reads the age of the last one (`/sync-status` now returns `launcher_age_minutes`). Under 3 hours is fine.
- **Today banner:** after 3 hours with no run, an amber banner appears at the top of Today: "Background sync has not run for N hours". Tap it for a short sheet of the settings that cause it (battery No restrictions, Alarms & reminders, Autostart where the phone has it, lock the app / turn off "Pause app activity if unused", then open the launcher once), and a note that missed days may need Manual Entry. The ✕ hides it for the rest of the day; it disappears by itself when the sync recovers.
- **Settings > Sync age** now also shows how long ago the background service last started, with the same tap-for-help link, and warns at 3 hours instead of only after 6.
- **Self-check** (the Nothing to worry about / One to know / One to watch line) now includes a line when the background sync is late: amber after 3 hours, red after a day.
- Nothing is shown when there is no launcher diary at all (for example before the launcher is installed).
- Test: new p56 (diary age read correctly, unknown when missing, banner shows/hides/dismisses and returns when recovered, help sheet content, self-check both ways).

## v3.10.913 — A Sleep Night You Already Settled Is Not Asked Again

Pete Spence (8 Oct, 15:42): the "Sleep sources disagree" card for 8 Oct appeared again, although he had already chosen Zepp for that night at 09:33.
- **Cause (read from the code):** the launcher cannot see what was decided, so it re-queues the same overlap every time it syncs. The server then served it again, and the card re-asked an already-answered question. (The earlier comment in the code that a re-detected overlap "will show up again" was meant for "Decide later", not for a settled night.)
- **Fix (server only, no APK):** when you choose Use ringconn / Use zepp / add both / type your own figure, the server remembers that night together with a fingerprint of the sessions you were shown (source, start and end to the minute). If the launcher re-queues the identical sessions, they are dropped quietly. If the night genuinely changes (a different end time, a new session), you are asked again. **Decide later** is not remembered, so it still comes back.
- Test: p52 extended (settled night with identical sessions does not return, a changed night does, Decide later does).

## v3.10.912 — Tableware Boxes Follow What The Item Is

Pete Spence (8 Oct, screenshot of a custom item called "Test" showing Across/Holds/Empty): "How did Test know what it was? If a bowl or cutlery, the dimensions wouldn't work."
- **It didn't know.** Every custom item got the same three generic boxes. Now each item has a **kind**, chosen from a list when you add it (Plate, Bowl, Cup/mug/glass, Spoon, Knife or fork, Something else), and the boxes follow it:
  - Plate: Across, Food area, Empty weight
  - Bowl: Across, Holds (ml), Empty weight
  - Cup, mug, glass: Holds (ml), Empty weight (no width box)
  - Spoon: Length, Holds (ml)
  - Knife or fork: Length only
  - Something else (and every item you added before this): the original three boxes
- Spoons and cutlery say **Length (cm)**, the photo ruler says "Measure length" and "tap both ends", and the AI line says "cm long" instead of "cm across". Plates still get the food area.
- A box that already holds a value always stays visible, so nothing you entered can vanish. "Copy as new" keeps the source's kind. The built-in items were given their kinds.
- Test: p44 extended (box counts per kind, Length wording, food area on custom plates only, fork "cm long" in the AI line, filled boxes stay visible); p53 now expects 📏 on the 6 width/length items.

## v3.10.911 — Notifications Card Showed "Enable" Even When Already On

Pete Spence (8 Oct): "Settings/Manage/Notifications. Even if notifications are set, the button still says enable notifications."
- **Cause (reproduced):** the card was only brought up to date when the Reports tab opened or its header was tapped. The Settings page itself only had the page's fixed "🔔 ENABLE NOTIFICATIONS" button, so with permission already granted it still showed Enable until you happened to do one of those. Denied showed it too.
- **Fix:** the card now refreshes at load, when the app returns to the front (for example after changing the setting in Android), and whenever the browser's answer changes while the card is on screen.
- If the browser has not been asked yet, the status line now says so ("the browser reports 'not asked'"). If you tap Enable and no prompt appears, a message explains to allow notifications in the browser's site settings, instead of a misleading "Permission denied".
- Test: new p55 (granted hides the button, not-asked shows it, denied hides it, and a permission change while open is followed). It fails on the old code.

## v3.10.910 — Type A Portion In Grams, And A Real Accuracy Tip For Crockery

Pete Spence (8 Oct): the food-log edit has a way to change a portion by percentage, but needs "or enter a new portion size manually". And: is there a help tip explaining what actually matters for accuracy under crockery and cutlery?
- **Today > edit an entry (single item):** under PORTION % there is now "or type the new portion [__] g", showing what it was logged as. It works out the percentage from the logged amount, fills the % box, and the macros follow exactly as if that % had been typed. If the entry has no gram size it says so and points to the % box.
- **Multi-ingredient entries:** a matching "or set the whole portion to [__] g" under "Scale entire entry to %". Every ingredient is scaled by the same factor from its ORIGINAL amount (applying twice never compounds). If any ingredient has no gram size (for example "1 bowl") it refuses and changes nothing.
- **Crockery and cutlery help tip rewritten** to say what actually matters, in order: the plate's food area, the ml you measure with water for bowls/mugs/glasses, width to about 1 cm being plenty, a typed food weight always beating these sizes, and the photo-ruler rules (straight down, card at rim height or stand back and zoom, check the points).
- Test: new p54 (single-entry grams to %, multi-entry factor and no-compounding, refusal when a size is missing, tip wording).

## v3.10.909 — Plates: Food Area, Measured With A Third Point

Pete Spence (8 Oct): his plate is 29.1 cm across, but the food sits on a much smaller circle inside the rim. "Definitely needs the actual food area, and it might be sensible for a third measuring point."
- **New "Food area (cm)" box on plates** (dinner plate, side plate and copies of plates). Optional and blank by default, because rims vary far too much to guess.
- **Photo ruler, step 3 of 3 (plates only):** after the width, a "Food area ›" button asks for ONE tap on the inner edge of the rim. The plate centre is the midpoint of your width points, so the distance from the centre to that tap gives the food diameter. A dashed ring shows what it measured so you can see it follows the rim, and the point can be nudged or snapped like the others. "Use it" still saves the width only; "Use both" saves width and food area. A food area at least as big as the plate is refused. Mugs, bowls and cutlery still use the 2-step version.
- **AI portion line** now includes "food area (inside the rim) about N cm across", with an instruction to judge how much of that inner circle is covered rather than the full rim.
- "Copy as new" carries the food area for plates and does not add one to bowls.
- Test: p53 (3-step flow, ~10.0 cm food area from a known image, both values saved, oversize refused, Back returns, mug has no food step), p44 (plates only, AI line wording, copies).

## v3.10.908 — Tableware: Copy As New

Pete Spence (8 Oct): the place he is staying has several plate sizes (his measured dinner plate came out at 29.1 cm), plus different cutlery and bowls, so he needs more than one of each. "A copy from and forced rename should do it."
- **"copy as new"** link on every tableware item (plates, bowls, mug, glass, spoons, and your own). It makes a new item that starts with the source's sizes, then you adjust it (📏 for width, type the ml and weight).
- **Different name required:** an empty name or one already used is refused, so two similar plates can never be confused.
- Copy from Home: Home gets the copied sizes. Copy while viewing another set (Holiday etc.): that set gets the copied sizes and Home keeps Home's own.
- A copied spoon keeps the "level spoon" wording sent to the AI.
- Copies are ordinary custom items (remove on Home, up to 20), and they appear in the AI's tableware line like the built-in ones.
- Test: p44 extended (empty and duplicate names refused, starts from Home's override, spoon wording, copy inside another set, copy link on every item).

## v3.10.907 — Photo Ruler: Edge Snap

Pete Spence (8 Oct): "Wouldn't a snap to object make this process fool proof?"
- **Snap to edge:** when a point is placed (or moved), it slides to the strongest light/dark edge within about a thumb-width, searched along the line joining the two points, so rough taps land on the card edge or rim. Flat areas with no clear edge are left exactly where you tapped.
- **Snap button** (zoom row) turns it off, remembered in `mh_ruler_snap`. Nudge arrows still work on top.
- Test: p53 extended (tap off the edge lands on it, flat area untouched, toggle works); nudge test runs with snap off.

## v3.10.906 — Photo Ruler: Pick Up A Point And Nudge It

Pete Spence (8 Oct, screenshot): very difficult to place a point exactly, and a mistake means starting again.
- **Pick up and nudge:** the newest point is picked automatically (shown with an extra ring). Arrows ◀ ▲ ▼ ▶ appear under the photo and move it one screen pixel at a time, so zooming in makes the steps finer. Hold an arrow to keep moving.
- **Tap a point to pick it up** (within about a thumb-width) instead of replacing it, then nudge. Tapping elsewhere with both points placed still moves the nearer one there.
- Undo and Clear keep the picked-point marker in step.
- Test: p53 extended (nudge moves the picked point by the expected amount; tapping a point picks it up without moving it; the measurement follows).

## v3.10.905 — Photo Ruler: Pinch To Zoom, Drag To Move, No More Stray Points

Pete Spence (8 Oct, screenshots): trying to zoom put points in and Clear did nothing. The header was shifted off the left edge: pinching had zoomed the whole page, not the photo.
- **Gestures rebuilt:** two fingers pinch-zoom the photo (up to 8×, anchored on your fingers), one finger drags it around, a quick tap places a point. The screen behind can no longer be pinch-zoomed.
- **Taps and zooms only repaint the photo**, they no longer rebuild the screen, so the buttons stay put and your place in the photo is kept.
- **Buttons:** Fit / 3× / 6× (centred), **Undo** (last point) and **Clear** (this step's points). Marks stay the same size on screen at any zoom.
- Test: p53 extended (pinch zooms the photo and not the page, drag pans without placing a point, taps at zoom, Undo, Clear).

## v3.10.904 — Photo Ruler: Choose An Existing Photo

Pete Spence (8 Oct): no way to choose a photo. The single button used the camera directly, which skips Android's photo picker.
- Two buttons now: "Take a photo now" (camera) and "Choose a photo I already took" (gallery).
- Test: p53 extended.

## v3.10.903 — Photo Ruler: Readable Next Step

Pete Spence (8 Oct): the line at the bottom of the screen was barely readable.
- It was a faded-out "Next" button, disabled until both ends of the reference were tapped. Now the bottom bar always says what to do ("Step 1 of 2: tap both ends of the reference (2 to go)", then "Step 2 of 2: tap both edges of the item"), and the Next / Use it buttons only appear when they work, at full strength.
- Test: p53 extended.

## v3.10.902 — Photo Ruler: Clearer Reference Choices, Remembered

Pete Spence (8 Oct, screenshot): the reference list said "Bank card" but cards he has measure around 64 x 40 mm.
- Options renamed "Debit/credit card" with a note that those are the standard 85.6 x 54 mm; smaller loyalty or key-fob cards need the last option ("Smaller card or other object") with their length typed in mm.
- The chosen reference and any typed length are remembered, so it is set once.
- Test: p53 extended.

## v3.10.901 — Photo Ruler For Measuring Plates, Bowls And Spoons

Pete Spence (8 Oct): could we build a simple AR ruler for crockery and cutlery?
- **Settings > Tableware:** a 📏 beside every "Across (cm)" box. Take or choose a photo from straight above with a bank card lying flat beside the item, tap the two ends of the card's long edge (85.6 mm), then tap across the item. The size is worked out from the ratio and goes straight into that box.
- **Other references:** card short edge, A4 paper, or any object whose length you type in mm.
- **Accuracy:** zoom 1×/2×/3× to place points precisely; tapping again nudges the nearest point. Expect within a few mm if the photo is taken straight down; a tilted phone gives a wrong answer, and the screen says so. A result under 1 cm or over 60 cm is refused as an obvious mis-tap.
- **Why not real AR:** WebXR depends on ARCore being installed and supported on the phone, which cannot be checked from here. This works on any phone with a camera. If you want real AR later it can be added as an option on phones that support it.
- The photo is processed on the phone and never saved or sent.
- Test: p53 (new): known card and bowl sizes measured back to within 0.4 cm; plate value saved; absurd result refused.

## v3.10.900 — Sleep Card Spots Time-In-Bed Figures, Type Your Own; One-Tap Bug Report

Pete Spence (8 Oct, three screenshots): the sleep-conflict card offered RingConn 8.7h (23:16-08:01) against Zepp 5.0h. RingConn's own app says 6h55 asleep over that span; Zepp's says 4:25 plus a 0:43 nap (about 5h08), so Zepp's figure was right and RingConn's was the whole time in bed.
- **Flag on the card:** when a source's duration equals its whole start-to-end span (it sent no sleep stages), the card now says so: that figure is time in bed, not time asleep, so check the device's own app first.
- **Type your own:** a box on the card ("Or type your own, hours") saves your figure for that night through the same manual-entry path as the other choices. The server accepts 0.5-20 hours.
- **Not fixed (needs the launcher):** RingConn's Health Connect record carries no sleep stages, so the launcher can only see the whole span. Fixing that properly means a launcher change; until then the flag and the typed figure cover it.
- **Report a bug:** Settings → About → "Send feedback / report a bug" now opens a GitHub issue already filled in with app version, device, screen, connection and the server health check, with a prompt to drag in a screenshot. Under it, "Copy the report text instead" for anyone without GitHub. No food or health data is included.
- Test: p52 (new).

## v3.10.899 — One Cancel Is Enough

Pete Spence (8 Oct): editing one ingredient's portion on a photo-added meal and then cancelling needed a Cancel press per ingredient. I could not reproduce it in the plain pre-log edit (one Cancel works there), so this closes the two places where Cancel could repeat:
- **Item edit form:** Cancel now closes every open edit form at once (and clears its scaling baseline), and opening an edit closes any other first.
- **Save ingredients batch:** Cancel / "Back to edit" / dismissing the "can't physically fit" warning now ends the whole batch with a toast saying how many were skipped, instead of leaving each remaining ingredient to ask again (or leaving a half-finished batch stuck).
- Still not fixed if you see it elsewhere: a screenshot of the screen where it happens will pin it down.
- Test: p51 extended.

## v3.10.898 — Compare Two Periods: Expected Trend, Travel Day Included, Shorter Spans

Pete Spence (7 Oct, screenshot): baseline now correctly counts 20 days, but the recent period (3-6 Oct, 4 weigh-ins over 3 days) showed no weight trend, so no verdict.
- **Expected trend if logging is accurate:** new row. Your baseline burn (from the baseline weight trend) plus the steps difference, set against the kcal logged recently, predicts a weight trend per week. Compare it with what the scales show: a much bigger loss than predicted points to over-counting in the photos, flat or gaining to under-counting. Works even when the recent period is too short to measure its own trend.
- **Default recent period** now extends back over adjacent travel/Occasion days (e.g. a travel day before the first Holiday-mode day), so the trip starts where the trip started.
- A weight trend now needs weigh-ins over 3+ days (was 4+); the verdict still shows its margin of error.
- Test: p51 extended.

## v3.10.897 — Compare Two Periods Shows What It Counted, And Reads Scale-File Weights

Pete Spence (7 Oct): still showing 2 days after the window fix.
- **"What was counted"** under the card lists, for each period, the exact dates with food logged, the dates with a weight, and the dates with neither, plus the app version. If something is missing, it is now visible which day.
- **Weights from the scale file:** days that only exist in the imported scale (Withings) file, with no food logged, now count as weigh-ins too (they previously did not, because the card read only the app's own day records).
- Test: p51 extended.

## v3.10.896 — Compare Two Periods (And Your Story) Were Limited By The Trends Window

Pete Spence (7 Oct, screenshot): the new card showed 1 logged day and 1 weigh-in for the baseline even though every date had weights.
- **Cause:** `getTrendsData(true)` ("always full history") only skipped the Today view; with Trends set to a numbered window (e.g. 7 days) or a custom range it still cut the data to that window. So the Compare Two Periods card, Your Journey and the drill-downs could silently see only the last week or so.
- **Fix:** full-history callers now ignore the numbered and custom Trends windows.
- Test: p51 extended (windowed vs full counts, baseline days counted).

## v3.10.895 — Compare Two Periods (Photo-Estimate Check)

Pete Spence (7 Oct, home from holiday where meals were photo-logged): wants a comparison with the previous few weeks, since weight is drifting down slightly while logged intake is no higher than usual.
- **New Trends card "Compare Two Periods"** (Patterns chip; has show/hide and reorder like every card). Defaults: Recent = your latest run of Holiday-mode days, Baseline = the 3 weeks before. Dates are editable and remembered.
- Shows logged days, avg kcal, protein, carbs, steps, weight trend per week and weigh-ins for each period.
- **Verdict:** logged kcal minus 7700 x daily weight change = the burn the logging implies. If real burn was similar in both periods (adjusted ~40 kcal per extra 1,000 steps), the gap between the two implied burns is how far the recent logging was off. Always shown with a margin of error; when the gap is inside the noise it says so rather than claiming a bias. Needs 3+ logged days and 3+ weigh-ins over 4+ days per period.
- Honest limit: a ~6 day holiday gives a wide margin (several hundred kcal/day). Weigh-ins on the days the scales missed (the new backdate/edit weight options) tighten it.
- Test: p51 extended.

## v3.10.894 — Weight In The History Day Editor

Pete Spence (7 Oct, screenshot of History → Edit day totals): that screen has water, steps and exercise but no weight, so a missed day could not be fixed there.
- **Edit day totals** now has a WEIGHT box (in your chosen unit, stones + pounds in st mode). Blank means no reading for that day. A corrected weight is also what that day's exercise calories are costed with, and your current weight follows the newest weigh-in. The "Changed:" summary after saving lists a weight change.
- Test: p51 extended.

## v3.10.893 — Add Or Fix A Day's Weight From The Charts Too

Pete Spence (7 Oct): "Wouldn't it have been a good idea to update weight for previous days from here too?" (Fair point: the date box only existed behind the dashboard UPDATE button.)
- **Trends weight card:** new "＋ Add or fix a day's weight" link, opening on the most recent day with no reading.
- **Your story graph:** tapping a gap marker offers "＋ Add a weight for a missed day" (opens on the first missing date); tapping any weigh-in offers "✏️ Edit this day's weight".
- **Weight drill-down:** same "＋ Add or fix a day's weight" link.
- The popup opens on the chosen date, pre-filled with that day's reading if there is one (empty if not).
- Test: p51 extended.

## v3.10.892 — Faint "Last Known" Weight Line Across Gaps

Pete Spence (7 Oct): liked the idea of a faint carried-forward line for days with no weigh-in.
- **Your story graph and the Trends weight chart** now draw a faint dotted flat line from your last real weigh-in across any gap to the next reading, so a gap reads as "no new data, last known was X" rather than a slide between two points. Display only: nothing is saved, and averages, rates and exports ignore it. A "last known (carried, not saved)" note appears in the legend when a gap exists.
- Test: p51 extended (flat across the gap, helper, legend).

## v3.10.891 — Copy Previous Set, Backdate A Weight, Honest Gaps On Your Story

Pete Spence (7 Oct, on holiday with only gym scales): "Manual weight for days not provided by Withings... a 2 week gap would mean what on the charts?" and "creating a routine set, copy previous line would be useful."
- **Copy previous set:** in the routine editor each set line has a ⧉ button (copies reps, weight and note into a new line below it), and each exercise has a "⧉ copy previous set" link. The same link is on the Apply (workout) screen. One typed line plus taps gives 3 x 10 @ 40 kg.
- **Backdate a weight:** the Update Weight popup now has a Date box (defaults to today, can't pick the future). Choosing an earlier day saves that day's reading without changing your current weight unless it is your newest one.
- **Your story graph shows gaps:** a break of more than 7 days between weigh-ins now stops the line and shows a "⋯ 18d" marker, instead of joining the two ends with a straight line. Also fixed: treatment markers were converted twice in lb/st (v3.10.890).
- Not done on purpose: carrying a previous day's weight forward as stored data (it would flatten trends and distort the weekly rate).
- Test: p51 extended (gap marker, backdate, future date, copy sets).

## v3.10.890 — Charts Follow Your Weight Unit, And Food/Water/Exercise Lines On Your Story

Pete Spence (7 Oct): "Today has exercise, food and water... can these be merged into the multiple metrics area? Best added to the Your story graphic. Charts in kg only."
- **Charts in your unit:** the Your Journey chart, the weight / bone mass / hydration drill-down (hero number, stats, chart, day panel), the full-screen chart and Compare Metrics now show lb (or lb for st+lb, same as the Trends weight chart) when that is your unit. Stored data stays kg.
- **Your Journey overlays:** seven chips above the chart (Calories, Protein, Carbs, Water, Logged exercise, Active calories, Steps). Each draws as a dashed line scaled to its own maximum, so they sit together on one chart; tap a day to see the real figures. Shown on the days you weighed (that is what the chart is built from). Your choice is remembered.
- **Compare Metrics:** new "Logged exercise" (sum of the exercise you logged that day) and "Active calories (wearable)", both under Exercise. Fat (g) had been missing from every group so you could never pick it; it is now under Nutrition.
- Test: new p51 (converters, series, groups, chips persist, day panel); p45/p46/p49 still pass.

## v3.10.889 — st + lb Entry, And The Compare-AI Chat Bubble Pulses

Pete Spence (7 Oct, real phone): (1) with the unit set to st + lb the Update Weight popup still asked for pounds; (2) the "Asking Claude, Gemini, and ChatGPT independently about..." chat bubble did not pulse.
- **st + lb entry:** the Update Weight popup and the weight target boxes now take stones and pounds in one box, e.g. "14 st 2". It also understands "14st 2lb", "14 stone 2", a lone "198" (40 or more is read as pounds) and a lone "12" (under 40 is read as whole stones). Voice entry keeps both numbers ("fourteen stone two" becomes 14 st 2). The boxes switch back to plain numbers in kg or lbs. Stored value is still kg.
- **Compare-AI bubble in the Log chat** is now a pulsing "thinking" bubble (the earlier wait-box change covered the edit screens, not this chat bubble). It is removed when the answers arrive, as before.
- Test: p45 extended (st popup, parsing variants, st targets, back to kg), p47 extended.

## v3.10.888 — Topic Chips On Settings → Data (Import)

Pete Spence's Data screenshot showed seven sections tucked behind a "Hidden:" strip. Same view-filter chips, so the page needs far less hiding: All · Connect devices (sync wearable data, add new device, advanced/manual pipeline) · History & entry (wearable history, nutrition history, manual entry) · Backup & checks (data & backup, data management, preview & validator). Nothing is moved or un-hidden; search resets the chips to All. Test: p50 extended.

## v3.10.887 — Topic Chips On Reports And Settings → Manage

Pete Spence (7 Oct): continue the de-cluttering. Reports had 13 flat sections and Settings → Manage had 19.
- **Reports chips:** All · Ask & share (Ask AI, Query Builder, Export) · Summaries (Summary, Insights, GBM, Research) · Analysis (activity credit, seasonal, sleep & ketosis, weight vs protocol) · Treatment (analysis, sessions).
- **Settings → Manage chips:** All · Me & targets (profile, carb ceilings, water, tableware, steps, exercise offset, device precision, formulas) · AI & alerts (AI provider, notifications, idle timeout, carer) · Health tracking (supplements, symptoms, treatments, lab results, report profiles) · About & setup.
- **View filter only:** nothing is moved, deleted or un-hidden; your own ▲ ▼ 👁 order and hidden cards keep working, and All looks as before. The topic is remembered per screen.
- **Search is safe:** searching for any setting or report resets the chips to All first, so a chip can never hide the thing you just searched for.
- Test: p50.

## v3.10.886 — Trends "Today" View: Look-Alike Sections Merged, Chips Apply

Pete Spence (7 Oct): continue de-cluttering. Trends opens on the single-day "Today" view, which had its own look-alike cards.
- **Weight and Body Composition are now one section** ("Weight & Body Composition": weight, fat %, muscle %, bone, hydration). Rows only appear when there is a reading. The weight row opens the weight chart. Bone and hydration now follow your chosen weight unit (they were stuck on kg).
- **Sleep and Sleep Detail are now one "Sleep" section** (stages, then bedtime, wake time, efficiency and snoring when recorded).
- **The topic chips now sit above both views** and filter the single-day sections too (Body = weight & body composition; Heart & sleep = activity & vitals and sleep; Food = meal breakdown). Patterns says there is nothing to compare in a single day.
- Old saved hide/order settings for the retired Body Composition and Sleep Detail sections are simply ignored; your other choices are kept.
- Test: p49 extended.

## v3.10.885 — Trends: Topic Chips And "What Question Does This Answer" Captions

Pete Spence (7 Oct): the app is so feature-rich that similar-looking cards confuse and overwhelm. First step, on Trends (the worst overlap).
- **Topic chips** across the top of Trends: All · Body · Heart & sleep · Food · Patterns. Tap one and only that topic's cards show (Body = Body Composition, Journey, weight, fat %, muscle %, bone, hydration; Heart & sleep = HR, SpO2, HRV, sleep, steps, distance; Food = calories, protein, carbs, water, GKI, top foods, day of week; Patterns = wellness balance and patterns). Remembered between visits.
- **It is only a view filter.** Nothing is moved, deleted or un-hidden, so your own ▲ ▼ 👁 order and hidden cards keep working, and All looks exactly as before.
- **One-line captions** on Journey, Body Composition, Patterns, Top Foods and Day of Week saying which question each answers, so look-alike cards are told apart at a glance.
- Not yet done (next passes): the Today/daily view and Reports tab groupings, merging the separate fat/muscle/bone/hydration cards into Body Composition, and a Simple/Full switch for new users.
- Test: p49.

## v3.10.884 — Photo Estimates: Count Small Items, Fresh vs Jarred, Don't Inflate Small Portions

Pete Spence (7 Oct): a bowl with about seven pitted cherries and a dollop of soft cheese came back as "cherries (fresh) 80g, 51kcal, 12.2g carbs", the worst over-estimate yet.
- **Why:** the meal-photo prompt only had plate-sized anchors (a loaded dinner plate is 400-700g) and no way to size small countable items, so a handful of fruit was sized like a serving. It also had nothing to tell fresh fruit from jarred fruit in syrup.
- **Fix (prompt):** (1) count visible pieces and multiply by a per-piece weight, shown in the message ("7 x ~4g = ~28g") - fresh cherry with stone ~8g, pitted/jarred ~4-5g, plus strawberry, blueberry, grape, olive, almond, walnut, prawn, cherry tomato; (2) pitted/glossy fruit in pooled juice is jarred/tinned, not "fresh" - use the drained weight, say so, and flag the syrup sugar; (3) the 400-700g anchor is for a loaded dinner plate only, a small bowl or dollop is typically 30-120g.
- Still visual estimates (about +/-20%); the Edit ingredients button remains the quick correction. Test: p48.

## v3.10.883 — Slow Waits Get The Pulsing Border

Pete Spence (7 Oct): anything that can take a while to populate should show the same flashing box border as the chat's "Analysing photo…" bubble.
- **New shared `.mh-wait-box`** — identical pulsing border (the chat thinking bubble's animation); respects reduced-motion.
- **Compare AI** (library edit, log entry edit, history edit, recipe ingredient add): the "Asking Claude, Gemini and ChatGPT…" placeholder now pulses until the answers replace it.
- **Report and AI buttons** (Ask AI, full summary, GBM review, oncology narrative, missed-day estimate, wearable sync): a pulsing box appears right under the button while it is working and disappears the moment it finishes, errors, or is re-enabled.
- Chat bubbles already pulsed and are unchanged.
- Test: p47.

## v3.10.882 — Body Composition Card (Trends)

Pete Spence (7 Oct): borrowed the best idea from Withings' Body Composition screen. Weight alone hides what changed; flat weight with fat up and muscle down is a different story from fat down and muscle up.
- **New Trends card "Body Composition"** (with ▲ ▼ 👁 like every card). A plain-words verdict: gaining fat / losing muscle / losing fat, gaining muscle / holding steady and so on.
- **How it decides:** this week's smart-scale readings (averaged) vs the week before, with a 0.3 kg threshold, so one noisy bioimpedance reading can't flip it. With too little data it compares the latest weigh-in with the one before (0.5 kg threshold) and says so on the card. A single reading makes no claim. A note appears when weight barely moved but composition did.
- **Stacked share bar** (muscle / fat / bone) from the latest reading, plus **change badges** for weight, muscle and fat (↗ ↙ arrows, change in your chosen weight unit, and change in share as points).
- Reads the same Withings rows as the weight drill-down; hides itself when there are none. Honest caveat shown: scale estimates swing by half a kilo or more.
- Not borrowed: Withings' population "Normal/High" bands (we have no population data) and BMR labels.
- Test: p46 (verdicts for fat-up/muscle-down, recomposition, steady, sparse fallback, single reading, unit-aware, controls present).

## v3.10.881 — Tableware Card Gets Show/Hide And Reorder

Pete Spence (7 Oct): every card needs show/hide and reorder. The Tableware & Portion Sizes card was registered for hiding but missing from the Settings ordering list, so it never got the ▲ ▼ 👁 controls.
- Tableware now has ▲ ▼ 👁 like the other Settings cards (and starts in the same open/closed state handling as its neighbours).
- **Side fix:** adding a card to a list used to throw away the order you had arranged (the saved order was only accepted if it matched the live list exactly). Your order is now kept, and a newly added card slots in after its natural neighbour. This protects every future card too.
- Test: p44 extended (controls present, saved order kept, move works).

## v3.10.880 — One Weight Unit For The Whole App (kg / lbs / st + lb)

Pete Spence (7 Oct): do the kg/lbs choice from onboarding and profile drive every weight card? They did not. The onboarding choice only converted what you typed, was never remembered, and everything displayed in kg.
- **New Settings → Profile → Weight unit** (kg / lbs / st + lb). Display only: data is always stored in kg, so switching never changes or loses anything. In st + lb, fields where you type a weight take pounds (labelled lb); everything displayed reads like "14 st 2 lb".
- **Follows the unit:** dashboard weight card, gap to target and trend rate, target range fields in Settings, the Update Weight popup (and voice entry), Trends weight card/stats/chart, history rows, journey stats, drill-down numbers, weekly report, suggested-targets text, early-warning text, chat weight reply.
- **Real bug fixed:** onboarding in lbs or st stored the typed number as if it were kg (200 lb became "200 kg"), and the same for the target. Height typed in ft+in was also stored raw and dropped. Both are now converted to kg/cm, and the chosen unit is remembered.
- **Not converted (still kg):** the metric drill-down chart and its hero figure, the journey chart, correlation tables, reports/exports and AI prompts (clinical figures stay in kg on purpose).
- Test: p45 (lbs onboarding stores kg, unit persists, dashboard/target/modal/trends follow, st rounding, kg mode untouched).

## v3.10.879 — Tableware & Portion Sizes (Settings)

Pete Spence (7 Oct): a settings list of crockery and cutlery sizes so photo estimates are more accurate, with defaults, overrides, per-item return-to-default, and labelled sets.
- **Settings > Tableware & Portion Sizes:** dinner plate, side plate, bowl, mug, glass, teaspoon, dessertspoon, tablespoon. Each has Across (cm), Holds (ml) and Empty weight (g). Typical sizes are pre-filled; weights are blank by default (never guessed).
- **Sets:** Home is built in and always the starting set. Add or remove your own (holiday, work, parents' house...). Non-Home sets store only what differs and inherit everything else from Home, so a later change to Home flows through.
- **Reset:** a ↺ appears beside any changed value. On Home it restores the typical size; on other sets it means "same as Home".
- **Back to Home on (date):** optional per set; checked on load, focus and every minute.
- **Log chip:** shows the active set when it is not Home.
- **AI:** the photo/meal estimate prompt gets a KNOWN TABLEWARE line (untouched defaults are marked "typical size, not measured"). The compare AIs are text-only (they never see the photo) so they get the same line in their prompt text.
- Test: p44.

## v3.10.878 — The App Opens With No Connection At All (service worker v2.3)

Pete Spence (6 Oct, 20:24): with WiFi OR mobile data on, the app opens normally; with BOTH off (or airplane mode with WiFi off) it shows the old May screen instead. `/last-hits` proved Chrome never contacted the server in that state, so Chrome was showing something stale it had stored. Reproduced in the test browser: with no connection at all the old code fails to open the page (net::ERR_INTERNET_DISCONNECTED).
- **sw.js v2.3:** the service worker now keeps the last good copy of the app page and serves it only when the server cannot be reached. Whenever the server answers, the page always comes fresh from it (network first, no HTTP cache), so nothing can be out of date while you have a connection. A copy is saved when the worker installs, so the first offline open already works. Other requests (data, sync) still go to the network and fail normally offline, as before.
- **maxhealth.html:** the page used to delete ALL service workers on every load and re-register one. That would remove the worker holding the offline copy, so it now removes only workers that are not its own `sw.js`.
- Your saved data is untouched (same address, same storage); offline the app shows what is saved on the phone, and the offline banner/wrapper behaves as before.
- Test: p43 (online fresh, offline serves the last good page, `?tab=` links work offline, one registration after reload, fresh again once back online). It fails on the old code with ERR_INTERNET_DISCONNECTED.

## Server — Clear-Site-Data Header Withdrawn (no app version change)

The `Clear-Site-Data: "cache"` header added earlier on 6 Oct (to drop Chrome's stale cached copy) is removed again: with it, the app sat on its MH splash screen (20:16, WiFi and mobile data on). Chrome holds the page response until a clear finishes. p42 now checks the header is NOT sent. The /last-hits diagnostic stays.

## Server — /last-hits Diagnostic For The Fully-Offline Stale Screen (no app version change)

Pete Spence (6 Oct): with airplane mode on AND WiFi off, the old May screen appears again (with WiFi left on inside airplane mode, the real app opens fine; clearing the launcher's cache did not change the fully-offline case). To tell whether Chrome even reaches the server in that state, the server now remembers its last 15 page loads (time, path, client) in memory and shows them at `localhost:5757/last-hits`. Nothing is written to disk.

## v3.10.877 — Ketosis Banner: Controls No Longer Cover The Text

Pete Spence (6 Oct, screenshot): the 👁 hide button sat on top of the end of the ketosis banner ("92.2G REMAINING"), hiding part of the number, and the ▲ ▼ were nearly invisible on the light theme (white at 50%). The three controls now sit on their own row above the banner, in the same grey as every other card's controls. Test: p41 (fails on the old layout).

## v3.10.876 — Typing A Dish No Longer Gets Mistaken For A Suggestion Request

Pete Spence (6 Oct, same screenshot): he typed "Ceaser salad with beef bacon" to log it, and instead of logging it the app answered "Here's what fits, using real items from your library" with a beef burger in the salad. The short-phrase check for "meat and 2 veg" style requests split the text on "with", saw the category word "salad" and a food word, and decided it was a request for suggestions.
- A bare phrase now only counts as a suggestion request when every word in it is category vocabulary (a category, veg/veggies, a food keyword, a number or a filler word). "Ceaser" is a dish name, so that phrase goes down the normal log path. "meat and 2 veg", "protein and pasta", "chicken and 2 veg" and "meat and veg" work as before.
- Test: p40 (fails on the old code).

## v3.10.875 — Swapping A Suggested Item: Online Search Starts From What You Typed

Pete Spence (6 Oct, screenshot): a "Here's what fits" suggestion had Asda Beef Burgers in a Caesar salad with beef bacon. He tapped swap, typed "beef bacon", then went online, and the search box (and Try AI) came up with the old item, "Asda Beef Burger", instead of "beef bacon".
- The swap picker now hands what you typed to the online search. The old item's name is only the starting point when nothing was typed. Fixed for suggested-meal items, recipe-builder ingredients and flagged-ingredient searches.
- Test: p39 (fails on the old code).

## v3.10.874 — Barcode Scan: QR Codes Ignored, Not-Found Offers To Read The Label

Pete Spence (6 Oct, screenshot of a Luvbiltong beef biltong pack): the scan reported "Barcode 5065015932000 not found" and then "Barcode https://www.instagram.com/luvbiltongsnacks/ not found". The scanner had locked onto the QR code printed on the pack and tried to look the web link up as if it were a product.
- Only real product barcodes (8-14 digits, EAN/UPC) are now looked up. QR codes and other codes are ignored and the scanner keeps looking; a photo with only a QR code falls through to the AI reader.
- When a barcode is not in Open Food Facts (or has no nutrition data), the message now carries a **"Read the label with AI instead"** button. It attaches the picture you just took to the meal box, so the normal photo AI reads the label (the 44g protein / 85g on that pack) rather than leaving you at a dead end.
- Test: p38 (fails on the old code).

## v3.10.873 — Weather Card: Show / Hide / Reorder, Help Tip, And Documented Formulas

Pete Spence: help tip for which environmental factors affect the app; update the Formulas card?; the usual show/hide/reorder.
- **Show / hide / reorder:** the weather card now has the same ▲ ▼ 👁 controls as every other Today card (also on the "Add local weather" prompt), joins the "Hidden:" restore strip as "Weather", and sits just above Water by default. Anyone who had already saved a custom Today order keeps it; the weather card is slotted in above Water rather than resetting their layout.
- **Help tip (?)** on the weather card: what the weather changes (water target, suggested effort, tips), what it does not change (calories, macros, ketosis targets), that your own adjustment wins, and that these are rule-of-thumb guides.
- **Formulas & Technical Reference** has a new "Water Target & Weather" section: base target + 500ml per exercise hour + heat extra (25-29° +250ml, 30-34° +500ml, 35°+ +750ml), the effort-easing bands, and when tips appear. It is also findable through Settings search (weather, heat, hydration, effort).
- **Hourly strip + best time for outdoor exercise:** under the weather summary, a scrolling 06:00-22:00 strip with a weather icon, temperature and rain chance (when 40%+) for each hour. The best window is outlined: the longest remaining run of hours that feel 27° or cooler, with rain under 40% and UV 5 or lower. If none, it names the coolest hour or says indoors is better. Your own temperature adjustment shifts every hour; marking today wet gives no window. Older cached weather refreshes itself to pick up hourly data.
- Tests: p36, p37.

## v3.10.872 — HRV Shows Whole Milliseconds; Weather Search Box Fixed

Pete Spence (6 Oct, two screenshots): the weather card's town search was a tiny oval beside a huge Search button, and the HRV card showed 27.29901960784314 overflowing its tile.
- **HRV:** the Trends card, its Min/Max/status line and the gauge now show whole milliseconds (27ms). The launcher sends averages as long decimals; the Health Connect importer now also keeps one decimal on HRV, heart rate and SpO2 averages (27.3), so new data is stored tidy. Existing stored rows keep their long values, but they now display rounded.
- **Weather card:** the setup search box and Search button, and the "Not right? Adjust" fields, are now sensibly sized (the app's global input styling had been squeezing the box).
- Test: p35 (fails on the old code for both problems).

## v3.10.871 — Tapping A Notification Opens The App On The Right Screen

Pete Spence: reminders showed up on his phone, but tapping them should open the app where the notification was about. The service worker had no click handler at all, so a tap just opened or focused the app wherever it was. Now (sw.js v2.2): tapping closes the notification, focuses the open app and takes it to the screen the reminder belongs to, or, if the app was closed, opens it with `?tab=<screen>` and the page switches itself (and tidies the address). Supplement reminders now go to the Supplements screen (they went to the dashboard); carb alert and end-of-day go to Log; weekly summary goes to Reports. Test: p34 (fails with the old service worker, passes with the new).

Also found while testing: a test run that gets killed can leave its server running on port 5757 and make later runs test stale code; clear leftovers by process id before re-running.

## v3.10.870 — Logging No Longer Crashes When The AI Sends Numbers As Text

Pete Spence, 5 Oct evening, logging "Duck, beef, beef slices, broccoli, carrots": "Something broke processing that response: after.toFixed is not a function." The AI had replied fine, but one or more numbers came back as text (e.g. "72", "12g", "<1") rather than numbers. Text in the totals turns addition into joining ("0" + "650" = "0650"), and the preview then crashed. Reproduced exactly, then fixed: every nutrition number from the AI is now converted to a real number before anything uses it ("12g" -> 12, "<1" -> 0.5, "trace"/blank -> 0). Test: p33.

## v3.10.869 — Portion Guesses Are Now Visible Per AI (And Work For Whole Meals)

Pete Spence pasted a whole-meal check (omelette, poached egg, halloumi, mushrooms) that showed no portion information. The v3.10.864 change was in, but it only showed portions in a summary line at the bottom, and its comparison used just the first weight in the list (200g), which is wrong for a multi-item meal. Now: each AI's row shows "its own portion guess: ~Xg (kcal)" or says it gave none; for several foods the AIs are asked for the combined weight and it is compared against the sum of all stated weights (480g here). Test: p29 now runs a four-item meal.

## v3.10.868 — GBM Reports Can Now Actually Be Hidden

Pete Spence: the GBM cards weren't hiding. The two GBM-only reports on Insights (GBM Monthly Summary, GBM Research Digest) have the 👁 hide button, but a routine that shows them for GBM users ran after every render and forced them back on, undoing the hide. It now respects your hide choice (non-GBM users still never see them). Also re-checked right after each hide/show tap. Test: p32 (fails without the fix, passes with it).

## v3.10.867 — Weather Card Suggests Today's Exercise Effort

The weather card now says "Suggested effort today": normal, ease about 5% (25°+), 10-15% (30°+), 20% or go indoors (35°+), indoors or ease 10% (-5° or colder), always following your override. Rule of thumb, not measured. Test: p31.

## v3.10.866 — Local Weather: Water And Exercise Tips, With Your Override

Pete Spence: environmental factors for exercise: a quick look at location and a reliable weather source, which can be overridden because forecasts are often wrong, affecting water intake and exercise difficulty.
- New card above Water on Today: "Add local weather". Pick a place by typing a town (free Open-Meteo geocoding) or "Use my location". Only the rounded coordinates leave the phone, and only to Open-Meteo (free, no account or key).
- Shows now / high / feels-like max / rain chance / UV, with exercise tips: very hot (35°+), hot (30°+), warm, freezing, cold, wet, high UV. These are rule-of-thumb guidance, not measured.
- **Water target rises on hot days** on top of the exercise allowance: +250ml from 25°, +500ml from 30°, +750ml from 35° (feels-like high). Shown as "+500ml heat".
- **Your override wins:** "Not right? Adjust" lets you set what it actually feels like today and dry/wet; it applies for that day only and "Back to forecast" undoes it. The water target and tips follow your figure.
- Offline: the last forecast for today is kept and used; with none, the card says so and nothing changes. Location and cache are included in backups.
- Not yet wired: exercise "difficulty" scoring in logged workouts and the AI brief reading the weather. Candidates for next.
- Test: p31.

## v3.10.865 — The Server Now Keeps Its Own Scheduler Alive (Why The App Kept Dropping Offline)

Pete Spence's phone logs (5 Oct): `pgrep crond` returned nothing, and the auto-update log stops dead on 2 Oct 14:05. **crond had silently died.** crond runs the watchdog that restarts this server, so when Android later killed the server nothing brought it back: "Site cannot be reached", and the old May screen was whatever else the home-screen icon could open. (The watchdog log also shows the server being found down about hourly for days, so Android is killing it regularly.)
- While the server is alive it now checks every minute that crond is running and restarts it (logged to `~/mh_watchdog.log`), and re-takes the wake-lock at startup.
- The watchdog cron line is now self-installed too if missing (the other two already were).
- Test: p30.
- Still needed on the phone: Android battery setting "Unrestricted" for Termux and Termux:Boot.

## v3.10.864 — The 3-AI Check Now Judges Portion Size Independently

Pete Spence: "Why doesn't each AI try to work out the portion sizes as well as the whole dish? What if the original AI (you) have not guessed the portion sizes correctly in the first place?" Fair: the checkers were handed my guessed amount ("300g") as fact and only asked for macros, so a bad portion guess was simply confirmed three times.
- Each of Claude, Gemini and ChatGPT is now also given your original words and asked for its **own portion estimate** (grams) and the calories for that portion, alongside the macros for the logged amount. Applies to the meal check, the 3-AI estimate and all the edit forms that use it.
- The card shows each AI's portion guess and warns when they disagree by 25%+ (or two of them are well off the logged amount): "Portion size is the shaky part... weigh it if you can". Averaging still uses the logged amount, so nothing changes silently.
- "Browse saved prompts" on the Log tab is now centred.
- Test: p29.

## v3.10.841 — Sleep Conflict Card No Longer Offers To "Add" Two Devices' Sleep Together

Pete Spence: "Looks like the sleeping health connect issue is still apparent" — Trends showed 13h32m total sleep at 11:15am. Screenshots of both apps settled it: RingConn and Zepp each said he'd been asleep **5h17m**, but the raw Health Connect sessions (RingConn 01:23–06:13, RingConn nap 08:03–09:11, Zepp 01:56–09:16) add up to 13h18m — spans include awake time, and two devices were recording the same night.

Web side: the sleep-conflict comparison card had a "Both genuinely happened — add them" button that summed every queued session. That only makes sense for separate periods, which the launcher already sums automatically; the card only ever appears for two devices overlapping in time, where "add them" can only double-count. Removed. The real fix is on the launcher side (v11 — see the launcher's CHANGELOG and TECHNICAL.md's Health Connect section): sleep is now measured in asleep time per source, and two devices that agree within 20 minutes resolve silently without a card at all.

## v3.10.844 — Extractors Ship In The Repo (No Hand-Copy, New Installs Work)

Pete Spence asked whether all of this is smooth for new users. It wasn't: `app/extractors/` sits outside the git repo, the launcher's `provision.sh` only creates it empty, and nothing ever filled or updated it, so a brand-new install had no Health Connect extractor at all ("No extractor found") and Health Connect data would never reach combined.csv. `run_extractor()` now prefers an extractor shipped in the repo's own `extractors/` folder and falls back to `app/extractors/` (still used for the withings/ringconn/amazfit ones that only exist on Pete Spence's phone). `health_connect.py` is in the repo, so `git pull` is the whole upgrade. Tested with a sample export.

## v3.10.863 — The App No Longer Freezes On A Dead Connection (Offline Mode Actually Works)

Pete Spence, abroad: offline mode "obviously doesn't work... the local service seems to want external network access." He was right, and my v3.10.862 test had missed it: it made internet requests fail *instantly*, but a phone with no signal or roaming data makes them *hang*, and the page head loaded four things from the internet as **blocking** resources (Google Fonts, jsPDF, jsPDF-AutoTable, JSZip). The browser waited on them before showing anything, so the app sat there. Reproduced (page never finished loading with hung requests), then fixed:
- **jsPDF, its table plugin and JSZip now ship with the app** in `lib/` (pinned to the versions used before: 2.5.1, 3.8.2, 3.10.1), like Chart.js. PDF reports and the one-file zip backup now work with no internet at all. The CDN is only a non-blocking fallback if a local file is missing.
- **Fonts load without blocking.** The app appears immediately in the system font and swaps to the web fonts if they ever arrive.
- **Hang check before AI calls.** If the connection is on but silent, the first AI use now spots it in 3 seconds (a small request to gstatic.com, result trusted for 60 s) and goes straight to the offline choices, instead of waiting out the long AI timeout. A quick failure is left to the existing handling.
- Page load with a dead connection: never finished, now 0.5 s. Test: p28 (hung requests; onboarding, tabs, common-food logging, offline banner, save-for-later, real PDF and zip from the bundled libraries).
- Also found: logging a common food ("two boiled eggs") works with no internet (local database), as intended.

## v3.10.862 — Offline Mode: Banner, "Needs Internet" Notes, And Save-For-Later Meals

Pete Spence (travelling, 2 Oct): "I desperately need offline mode. We need to show an offline banner throughout time spent there. Non working items such as AI compare need a note... another function similar to manual / health connect that updates via sync when it comes back online."

The app already runs from the phone's own server, so offline here means **no internet**: logging, your library, history and charts keep working; the AI, food database and barcode lookup stop. What's new:
- **Offline banner** across the top of every screen for as long as there's no connection ("Offline — logging, your library and history still work. AI, food search and barcode need internet."), with a count of saved entries. Detection is not just the phone's Wi-Fi flag: when any request to the internet fails, the app checks for real, then re-checks every 15 seconds until it's back.
- **Internet-only features say so.** Verify across 3 AIs (all five places), the 3-AI estimate, AI brief and summaries, Ask AI, barcode scanning, AI ingredient search and AI recipe suggestions go grey with "· needs internet", and tapping one explains itself instead of failing. Food-database search still opens (recent scans and your library work) with a note.
- **Save for later.** A meal the local database can't recognise (common foods like "two boiled eggs" already log offline) offers "Save it for when I'm back online" or "Enter the macros myself now". Saved entries (text, and a photo up to ~900 KB) live in `mh_offline_queue`, so they are included in backups.
- **Sync on reconnect, with you in control.** When the connection returns the banner turns green with a **Review** button. Each saved entry goes through the normal AI preview and is logged only when you confirm it, on the **day and time you saved it** (a past day goes into that day's history). Cancelling logs nothing and leaves nothing behind. Nothing is ever logged unseen, in keeping with the strict-tracking rules.
- Not covered: PDF reports still need the PDF library from the internet the first time (CSV fallback exists), and Google Fonts fall back to the system font offline. A stopped local server is a separate, existing notice.
- Test: p27 (banner on every tab, guards, no AI calls offline, queue survives reload, reconnect, confirm keeps the saved time, past-day logging, cancel leaves no residue).

## v3.10.861 — Backups Carry Settings, An Empty Backup Can No Longer Replace A Good One, Missed-Day Dates Validated

Found by the new backup/restore test (p25) and the screens test (p26).
- **Same-day empty backup overwrote a good one.** After a browser wipe the app saved an empty-state backup over that day's good one, so the restore had nothing to restore. The server now refuses to replace today's backup with one under half its size (`kept-existing`).
- **Settings weren't in the backup.** The full backup now includes your `mh_*` settings (excluding caches, logs, debug and anything key/token/secret/password-like) and a restore applies them.
- **Missed-day logging accepted nonsense dates** (not a real date, future, or today). It now checks format, real calendar date, not future, not today.
- Covered with no bugs found: labs, Insights, chat logging, demo mode, carer.html. Not testable here: PDF output (jsPDF loads from a CDN the sandbox can't reach), camera, voice, iOS, real notifications.

## v3.10.860 — Symptom Scores Reach History, And "Today" No Longer Slips A Day After Midnight In BST

Found by the new symptoms/strength/history test (p23) and clock-change test (p24).
- **Symptom scores never reached history.** They were only copied across while today's entry already sat at the top of history, which is almost never true because history is written at rollover. So Patterns, symptom trends and reports never saw a single score. The rollover now carries the day's scores into that day's history entry (and into an existing entry if there is one).
- **Wrong day between 00:00 and 01:00 in British Summer Time.** 16 places built "today" with `toISOString()`, which is UTC and so gives yesterday for that hour: phase and condition history entries, the export reminder, manual-entry template dates, report date ranges, notification keys, the calendar heatmap. They now use a local-date helper (`localISODate`). p24 checks both clock changes (25/10/26 and 28/03/27) and the BST hour.
- Covered with no bugs found: treatments (log, note, delete), routine → strength log → server CSV → restore, Resistance activity credit, History screen.

## v3.10.859 — Recipes: Hand-Typed Ingredients Log Correctly, Steps Survive A Restore

Found by the new recipes persona test (p22).
- **Logging a recipe inflated oils and fats.** An ingredient typed in by hand has macros for one portion but no weight. Logging invented "100g × your share", and the pure-fat safety check then trusted that made-up weight: 120 kcal of olive oil logged as 450 kcal, 50g fat. Ingredients without a weight now log as "1 portion" (or "0.5 portions"); ingredients with a real weight still log in grams.
- **Recipe steps were never backed up.** `recipes.csv` had no column for them, so after a browser wipe the recipe came back with ingredients and no method. Steps are now saved (new `steps_json` column; older 8-column files still restore). Pipes in ingredient names, notes and steps are escaped rather than replaced with "/".

## v3.10.858 — Fresh Installs Now Get The Update And Merge Jobs Automatically

Pete Spence's phone runs three cron jobs (watchdog every minute, GitHub auto-update at :05/:35, `update_health.py` every 30 minutes). The launcher's `provision.sh` only ever created the watchdog line, so a fresh install never got app updates or the 30-minute merge. On startup, in Termux only, the server now adds whichever of those two lines is missing and installs `mh_autoupdate.sh` (now kept in the repo) if absent. Existing lines are never changed or removed, a commented-out line doesn't count as present, and the check is a no-op outside Termux. No launcher rebuild needed. Test: p21 (fresh, already-complete, watchdog-only and commented-out crontabs).

## v3.10.857 — Server Merges Health Connect Data Itself (No Cron Needed)

The launcher drops `health_connect_export.json` into the inbox every 30 minutes, but merging it into `combined.csv` relied on a separate cron job that a fresh install does not necessarily have (the launcher's `provision.sh` only schedules the server watchdog). The server now checks the inbox every 60 seconds and, when a Health Connect export is new or changed, runs the Health Connect merge itself. It runs that one extractor only, never sweeps the rest of the inbox, waits if a sync is already running, and does nothing if the file hasn't changed. An existing cron job just becomes a harmless second path. Test: p20 (fails without the watcher, passes with it).

## v3.10.856 — Manual Sleep Correction Sticks, SpO2 Rounded, Midnight Rollover While Open

**Manual correction overwritten (Pete Spence: "sleep still stuck, even though I altered via manual").** Two real holes, both found by reproducing it. (1) Every full sync archived `manual_entry.json` into `inbox/old/`, so a correction saved while a sync was already running was moved away before it was applied, and the Health Connect value came back; if the field-attribution file was ever lost, the device value then won outright. The file now stays in the inbox, is re-applied (manual first) on every run, and is included in the 7-day backups and `--restore`. (2) A manual save during a running sync used to say "will be picked up" but nothing picked it up. It is now queued and runs the moment that sync ends. Test: p19 (fails on the old code, passes now).

**SpO2 showed 95.47619047619048%.** The Trends day list and the SpO2 card now round to one decimal (the list's shared formatter, so HR, HRV and calories are covered too).

**App left open past midnight.** The day only rolled over when something redrew the dashboard, so a phone resumed next morning could still show yesterday's meals. It now checks on becoming visible, on focus, and every minute, through the existing single rollover path. Test: p18 (also covers 1/5/40-day gaps, no duplicates, empty days).

## v3.10.855 — Zepp/Amazfit Export Now Opens Without ZArchiver Or pyzipper

Found by replaying Pete Spence's real exports (private test `p16_real_exports.py`).

- Zepp's "Export your data" zip uses WinZip-AES encryption. Python's own zip reader cannot open it ("That compression method is not supported"), so the extractor's `--password` / `ZEPP_PASSWORD` option never worked on a real export, and the in-app password box (`/extract-zepp`) needed the optional `pyzipper` package, which `setup.sh` installs with its errors hidden - a silent failure on any phone where that install fails.
- New `extractors/_winzip_aes.py` reads these zips with the standard library only (uses `cryptography` if present for speed, otherwise a built-in AES). The Zepp extractor uses it, and `/extract-zepp` falls back to it when `pyzipper` is missing. Wrong password -> clear "password is wrong" message; tampered/corrupt data is refused; extraction never writes outside the inbox.
- Verified on the real Zepp export: 202 days (activity, sleep, heart rate, body), both direct and through the in-app password flow.
- New `p17_winzip_aes.py` (public AES test vectors, round trip, wrong password, tamper check) runs everywhere. `p16` also replays real Withings/RingConn (826 days; weight, HRV, SpO2 and body-fat agree 100% with the phone's own result) and, when `MH_ZEPP_PASSWORD` is supplied for a run, the Zepp zip.
- Observation, unchanged: RingConn days with two sleep sessions keep only the longest (by design), so a nap or split night is dropped.

## v3.10.854 — Self-Check And Error Log (Stage One Of Self-Monitoring)

- **Error capture:** the app records uncaught JavaScript errors and unhandled promise rejections, de-duplicated with counts, first/last seen and app version. They are reported to `data/error_log.json` on the phone. Messages are truncated and long digit runs removed, so no health values are kept.
- **`selfcheck.py`** (also `GET /selfcheck`): checks `combined.csv` integrity and freshness, the pipeline log (errors/warnings this week, ignoring normal "no export for a device you don't own" noise), recorded app errors, and backup age. Result is **Nothing to worry about / One to know / One to watch**, written to `data/selfcheck.json`.
- **Settings → About → System health** shows that headline plus the top three items in plain English.
- `error_log.json` joins the backup rotation and `--restore`.
- New persona test `p15_selfcheck.py`. Checked against the real 830-day backup: no false alarms (only "newest data is 5 days old", which was true of that backup).

## v3.10.853 — Supplements Fixed; Reports, Themes, Routines Verified

Found by the new persona tests `p13_reports.py` and `p14_stack_themes_settings.py`.

- **Supplement periods:** the Add/Edit supplement form stored its selected periods in a hidden field whose value was broken by its own quote marks. Adding a supplement and pressing Save without tapping a period button, or opening Edit and pressing Save, stored the period as `[` — the supplement then vanished from every checklist. Fixed (and the name/dose/tablets fields are now quote-safe too).
- **Supplement restore:** the app wrote supplements to the phone with 6 columns (including tablets) but restored them expecting 5, so after a browser wipe every supplement came back in the wrong period and inactive ones came back active. Both sides now agree; old 5-column files still load. A `|` in a name is saved as `/`.
- Removed a leftover hard-coded "target 92-93kg" from an unused assistant helper.
- Verified, no change needed: every Reports range and builder for no-data / 45-day / GBM users (no NaN, no one else's personal text, no GBM-only sections for other conditions), the treatment progress report file, all 5 base × 4 visual themes (readable text), routines and strength log restore after a wipe, and poking every Settings dropdown/toggle.

## v3.10.852 — Manual Entry And CSV Import Tell The Truth

Found by the new manual-entry persona test (`p12_manual_entry.py`).

- **UK dates** (05/10/2026, 5-10-26, 05.10.2026) in an uploaded CSV were reported as "Uploaded" and then silently dropped by the pipeline. They are now converted; a date that can't be read (31/02/2026) is reported by name.
- **Excel-style files** now work: semicolon or tab separators, decimal commas (70,6), quoted thousands ("6,007"), capitalised/padded headers ("Date, Weight").
- **Long histories**: anything over 400 rows was refused outright. The app now uploads in batches, so a year or two of Apple-Health-style daily data goes in one go.
- **Out-of-range values** (a 700 kg weight, a 2031 date) used to be told "Saved" and then quietly discarded by the pipeline. The server now checks at save time and the screen says exactly what was NOT saved and why; valid fields in the same entry are still saved.

## v3.10.851 — Library Restore No Longer Loses Detail

Found by the new library persona test (`p11_library.py`).

- The library copy kept on the phone (`library.csv`) only held 10 columns. After a browser wipe, every restored food lost its fibre, polyols, categories, use count, sat fat, sugars, salt and other extras.
- A food whose name contained a `|` split into extra columns and vanished on restore.
- Names are now escaped, and all other fields travel in an 11th `extra` column. Old files still load.

## v3.10.850 — Device Setup Now Survives A Lost Browser Or Phone

Raised by Pete Spence: where does extra device/extractor setup live, and is it backed up? It was not.

- **Custom devices, the retired list and file patterns** used to live only in browser localStorage. They now live on the server in `data/devices.json` (browser copy is just a cache). Existing browser-only setups are uploaded automatically the first time Settings opens.
- **Device precedence** is restored from `pipeline_prefs.json` when a browser has none stored, so a wiped browser no longer shows defaults (and then overwrites the real order on the next reorder).
- **Backups** now also take `pipeline_prefs.json`, `devices.json` and a zip of any user-written extractors; `update_health.py --restore <file>` restores each.
- **User extractors**: drop `<device>.py` in `data/extractors/` (inside the backed-up data area). It is run for that device, beats a built-in of the same name (logged as a warning and flagged in Settings), and a non-built-in device is added to every precedence list at lowest priority.
- **File patterns** (Settings → Device Precedence → 📁): "file name contains X (and ends .ext)" teaches the Downloads sweep which files belong to a device, e.g. when a maker renames its exports. Built-in rules are unchanged and are checked first.
- New persona test `p10_devices.py`.

## v3.10.849 — Typing A Plain Meal Now Logs It

Found by persona p09 (meal logging, AI stubbed):
- **A bare two-food phrase such as "chicken breast and rice" was hijacked into a meal-SUGGESTION request, not logged.** For a new user with an empty library the app answered "Your library is empty - nothing to check against yet" and the meal never reached the AI. A bare phrase now only counts as a suggestion request when at least one part is a generic category word (protein, meat, veg, carb...). "protein and pasta" and "meat and 2 veg" still work as requests (tested). Behaviour change to be aware of: "chicken and pasta" typed alone now LOGS a meal rather than suggesting one.
- **The AI was told "the user is on a strict low-carb, high-protein protocol" for every condition**, even a general user with a 150 g carb target. Now only for the ketogenic-based conditions; others are told to follow their own targets and not assume low-carb.
- p09 covers 3 conditions x 4 ways of typing a meal through preview, "Log it", Today totals and stored entry.
- Note for distribution: users on the default provider send every AI call through the developer's own Cloudflare Worker (per-device daily cap). Worth a decision before more people use the app.

## v3.10.848 — GBM-Only Content No Longer Shown To Everyone

Found by persona p08 (one user per condition, tapping real tabs):
- **GBM Monthly Summary and GBM Research Digest were visible on Reports for every non-GBM user.** The app hid them correctly, then the Reports layout-reorder code (`applyGenericOrder`) un-hid every section the user hadn't manually hidden, undoing it each time. It never showed for GBM users, which is why it went unnoticed. The condition gating is now re-applied after every reorder pass.
- **"GBM Protocol" patient-guide links** (dashboard guides row, first-run welcome box) now show for GBM only.
- Checked the other conditions: ketosis tiles / "Ketosis check" appear only for the keto-based conditions (GBM, epilepsy, strict keto, migraine, cluster headache); diabetes and recomp users get their own guidance note; no "seizure", "metformin" or developer-name leakage outside Settings.
- Unexplained, not reproducible: the weight tile once showed 69.8/69.9 for a typed 70 kg. Stored value was exactly 70.

## Garmin Extractor (server/pipeline only; UNVERIFIED against a real Garmin export)

- New `extractors/garmin.py`. Reads (a) a Garmin Connect "Export Your Data" zip (recognised by looking inside for `DI_CONNECT/`; hash-named zips are no longer mistaken for Zepp exports) - daily summaries (`UDSFile*.json`: steps, distance, active kcal, resting/min/max HR) and nightly sleep (`*sleepData.json`: deep/light/REM/awake; sleep_duration = time asleep); and (b) `garmin*.json` wellness files in the existing parser's two schemas.
- `server.py` sweep moves those into the inbox; the Garmin check runs before the Zepp numeric-prefix check on purpose.
- `hr_resting` added to the Garmin source fields. The "No Garmin pipeline extractor" info line is gone.
- Written from known schemas, not a real export: every lookup is tolerant (missing/odd keys leave that metric blank, never crash). Drop the first real Garmin export into the personas fixtures and adjust aliases.
- Persona p07 (hash-named zip in Downloads, plain JSON, garbage zip). Real 830-day history re-verified unchanged.

## Pipeline Fixes From Persona Testing (no app version bump; server/pipeline only)

Found by running fake single-device, two-device and messy-data users through a fresh install:
- **Manual entries were silently ignored on any new install.** `manual.py` lived only in `app/extractors/` outside git ("copy it there by hand"). Moved into the repo's `extractors/` and always preferred, so `git pull` is enough and field-list updates (like `hr_resting`) actually reach the phone.
- **Withings, RingConn and Amazfit extractors now ship in the repo** as a fallback. An existing `app/extractors/<device>.py` still wins, so a working install never changes on `git pull`. Health Connect and Manual always use the repo copy.
- **Garmin / Manual no longer log a scary "No extractor found" warning on every sync** (Garmin logs an info line pointing to CSV import; it has no pipeline extractor).
- **Future-dated rows (e.g. year 2999) are rejected** instead of being stored at the end of every chart.
- **A stray null/number inside a Health Connect export crashed the extractor**; non-dict entries are now skipped.
- Verified against the 27 Sep backup (830 days): pipeline output unchanged.
- Known quirk, left as is: clearing a manual value does not release that day back to device data.
- New personas p04 (single-device), p05 (sleep conflict/manual precedence), p06 (messy data, 45-day gap).

## v3.10.847 — Chart.js Ships With The App

- Chart.js 4.4.1 now bundled in `lib/chart.umd.js` and served by a new `/lib/` route in server.py, so charts work offline and on a brand-new install with no internet. CDN kept only as a second chance.
- Route serves only `.js` files that exist in `lib/` (basename only, so path traversal returns 404).
- jsPDF / JSZip still load from CDN; both already degrade gracefully (CSV report, separate-file backup).
- `tests/personas/p03_charts.py`: verifies real Chart.js loads and the lib route is safe.

## v3.10.846 — Feet/Stones Input Fix Found By New-User Testing

- **Fixed:** typing a height as `5.6` (5ft 6in) was read as 5ft **60** inches = 304cm, giving a new user a ~3,570 kcal daily target with no visible error. Digits after the point are now read literally as inches (5.6 = 5.06 = 5ft 6in; 5.10 = 5ft 10in). Same fix for stones: `12.10` was read as 12st 1lb, now 12st 10lb. Label now shows `5.6 = 5ft 6in`.
- New `tests/personas/` harness: fresh server + empty data + headless Chromium. p01 walks the setup wizard across 6 profiles/units/conditions; p02 checks unit parsing. Both pass.

## v3.10.845 — Health Connect Sync-Age Indicator

- New server route `/sync-status` reports when the launcher last delivered a Health Connect export (newest `health_connect_export*.json` in inbox or inbox/old).
- Settings → About now shows "Health Connect sync: ✅ 12 min ago", or a ⚠️ with plain advice if nothing has arrived for over 6 hours. Catches a silently stalled background sync (e.g. 1 Oct, 02:01–12:00) without guessing at battery settings.
- Fixed: server.py was missing `import time`.

## Launcher v1.5.1 (versionCode 15) — Battery Notice Softened

- Banner now reads "Sync may be limited by battery settings" and the dialog says Android reports an app *may* be limited, and that it can be ignored if already allowed in the phone's own battery settings (HyperOS can disagree with Android's exemption list).
- New "Don't remind me again" button (stored in launcher prefs).
- Removed Xiaomi Autostart advice (not every phone has it); generic tip now points to Settings > Apps > Battery usage > Allow background usage.
- Removed the "Battery list / Termux" button (dialog has three button slots).

## Launcher v1.5 (versionCode 14) — Battery / Background-Running Guidance

- New orange banner on the launcher screen when MaxedHealth Sync or Termux is battery-restricted. Tap for a plain explanation, manufacturer-specific tips (Xiaomi/Redmi/POCO, Samsung, other) and buttons to allow background running or open the battery list.
- Auto-open of MaxedHealth is held while the explanation is showing; the check re-runs on return from settings.
- Onboarding battery step now explains what the Android prompt is for.
- Why: on 1 Oct Health Connect returned no data 02:01-12:00 until the launcher was opened, consistent with background killing. Built but not yet tested on-device.

## Launcher v1.4.1 (versionCode 13) — Grant Screen Now Actually Offers The New Permissions

Pete Spence: "Health connect never offered anything." Cause (mine): v1.4 made `hasAllPermissions()` check only the original seven so an upgrade could never stop a working sync, but the "Grant permission & sync now" screen used that same check to decide whether to open Health Connect's permission screen at all. It saw the seven granted, said "already granted", and never asked for the three new ones. Fix: new `hasEveryPermission()` (core + extras) for that screen only; the background service still gates on core. The screen also now syncs as soon as the core seven are granted rather than demanding every optional one. Workaround on v1.4: Android Settings → Apps → Health Connect → App permissions → MaxedHealth Sync.

## v3.10.843 — Launcher v1.4: Far More Health Connect Data, Resting HR Column, Pass-Through Extractor

Pete Spence asked whether we use every metric Health Connect offers ("Health Connect users only would want as much information as possible"). We used seven; this adds the rest that make sense, in one batch.

**Launcher (APK v1.4, versionCode 12):** now also reads distance, resting heart rate, total calories (written as `calories_passive` = total − active), min/max heart rate, min/max HRV and SpO2, and, for the night that resolved to a single sleep figure, deep/light/REM/awake minutes, bedtime, wake time and sleep efficiency. Stage totals use the SAME source choice as the sleep total (one source; or all if devices recorded separate periods; or the preferred device only if two recorded the same night), so deep+light+REM always agrees with `sleep_duration`. Exercise sessions and BMR were deliberately left out: sessions need their own design, and the app already calculates BMR itself.

**Safe upgrade:** the three new permissions are optional. The background sync's gate (`hasAllPermissions`) still requires only the original seven, and each new read is skipped unless granted and wrapped in try/catch, so installing over v1.3 cannot stop a working sync. The new ones appear the next time the Health Connect permission screen is opened ("Grant permission & sync now").

**Phone-side extractor (superseded by v3.10.844 — no copy needed any more):** `extractors/health_connect.py` lives outside the git repo on the phone (`app/extractors/`). As of the 27 Sep backup it hand-listed four fields and dropped everything else, so HRV, SpO2 and active calories added on 30 Sep may never have reached combined.csv. The repo now holds a pass-through version (`extractors/health_connect.py`); copy it over the phone's one. See apk/README or the release note.

**Pipeline:** new `hr_resting` column (ALL_FIELDS, METRIC_FIELDS['hr'], validation 20–200, manual entry list, server FIELD_NAMES); `SOURCE_FIELDS['health_connect']` widened; validation ranges added for `distance_m` and `calories_passive`. Web app: Resting HR row in Activity & Vitals, import/parse and manual-entry registry.

## v3.10.842 — Manual Always Wins; A Source Can Correct Its Own Earlier Value

**Manual is no longer a rankable source.** Pete Spence asked whether manual needs to be position 1 everywhere. It did, and the Settings editor was quietly undermining that: it appended "Manual" to the bottom of every precedence list except weight (where it sat 2nd, under Withings) and sent all lists to `pipeline_prefs.json`, so a saved order would have made a typed-in correction lose to Health Connect. `get_precedence()` now forces `manual` first for every metric regardless of what was saved, and the editor no longer lists Manual (a one-line note says it always wins; it is also gone from "Manage devices").

**Same-source correction.**

The 13h32m for 1 Oct survived every later Health Connect sync, including ones from the fixed v11 launcher. `merge_with_precedence` only overwrote a field when the new source *outranked* whatever set it (`<`), so Health Connect re-reporting its own field was a tie and was ignored. Changed to `<=`: the same source's newer reading wins; lower-priority sources still cannot override higher ones and manual still outranks everything. Checked with four cases (HC corrects HC, HC cannot beat manual, ringconn beats HC, HC cannot beat ringconn). Needs `git pull` on the phone.

## v3.10.840 — Device Precedence Reorder Bug Fixed (Real Root Cause), Manual Update-Check Button, Launcher Distribution Overhaul

Pete Spence: "device precedence won't reorder, it keeps coming back open on screen and in position 1." Took real investigating to find — every reorder mechanism involved (including device precedence's own drag-reorder) turned out to be working correctly. The actual cause: an unguarded top-level `Chart.register(mhTodayHighlightPlugin, mhDataLabelPlugin)` call elsewhere in the file. When the Chart.js CDN load fails (blocked network, offline, flaky connection), the existing fallback swapped in a stub `Chart` object with no `.register` method — so the fallback itself threw, and because it was a top-level throw, it silently killed **all script execution for the rest of that page load**, not just charts. That included the code that reads back saved reorder/precedence state, which is why the section visibly snapped to position 1 and stayed open — it never got the chance to apply the saved order at all. Reproduced directly via a headless test that blocks only the Chart.js CDN request, which alone reproduced the exact symptom with zero reorder-code changes. Fixed by making the `onerror` fallback define a no-op `Chart.register`, and wrapping the real call site in `try/catch` regardless. See TECHNICAL.md's "Generic section reordering" section for the general lesson here — this class of bug (an uncaught top-level exception silently killing everything defined later in this file) can resurface anywhere a third-party script might fail to load.

**Also added, same session, at Pete Spence's explicit request ahead of a release:**
- **Settings → About → 🔄 CHECK FOR UPDATES button** — the PWA already checks for updates automatically via its service worker, but there was no way to check on demand. Button shows "Checking…", then either the existing update banner (if one's available) or a "you're on the latest version" toast, rather than looking like it did nothing.
- **Launcher APK now distributed from this repo's `apk/` folder** (`apk/MaxedHealth-launcher.apk` + `apk/version.json` + `apk/README.md`), replacing "handed to testers directly." The native launcher app itself gained a matching in-app update-check (`checkForNewerApk()` in `MainActivity.kt`, compares `version.json`'s `versionCode` against the installed build, shows a banner linking back to the folder) — see TECHNICAL.md for the full release process this now requires (bump `versionCode` in `build.gradle.kts`, replace the APK, update `version.json`, all three together).
- **Launcher's Health Connect button** (loading screen) changed from a 900ms-timed gear icon to a permanent labelled "Health Connect settings" button, then from 900ms to a 6000ms minimum display time after Pete Spence reported it still vanishing before he could tap it on a warm launch — 900ms genuinely wasn't enough time for a human to see, register, and tap the button, not just a tight margin.

## v3.10.839 — "7 Days" On Trends Was Only Showing 6

Pete Spence: "This is not 7 days of my data" — the Trends screen's 7-day view (and 30-day, and any other fixed window) was actually showing one fewer day than advertised whenever "Include today" was left off (the default, since an in-progress day can skew an average/trend line).

The cutoff date math was already correct — `now - 7 days` genuinely reserves a 7-calendar-day window including today. But today then got silently dropped by the separate today-exclusion filter that runs right after, and nothing compensated for that lost slot — so "7 Days" rendered as 6 (e.g. 23rd–28th, missing both the 29th and effectively one more day of real history than intended).

Fixed `getTrendsData()`: when today is going to be excluded (not `_trendsIncludeToday`, not `forceFullHistory`), the cutoff is pushed back one extra day so the window still shows a genuine 7 (or 30, etc.) days, ending yesterday rather than quietly shrinking by one. Verified directly: with today excluded, a 7-day window now returns 7 real dates ending yesterday; with "Include today" on, it returns 7 real dates ending today, unchanged from before.

(Investigated and ruled out as part of this: whether flat-looking SpO2/heart-rate values on the chart were a demo-persona data leak — confirmed the demo-persona generator never fabricates SpO2/HR/HRV/sleep data at all, only meals and weight, so that's not a route this bug could come from.)

## v3.10.838 — Routine Template kg/lbs Toggle Didn't Visually Update

Pete Spence: "Strength training won't let's me select lbs" — turned out to be specifically the kg/lbs toggle added in v3.10.836 to the routine create/edit template screen. The toggle was actually working correctly underneath the whole time — tapping "lbs" genuinely switched `_routineFormUnit` and converted every displayed weight — but `setRoutineFormUnit()` never updated the two buttons' own styling, unlike the two other kg/lbs toggles in the app (manual-log form, Apply Routine screen), which both explicitly restyle their buttons on switch. So "kg" stayed visually highlighted forever, making it look like the tap did nothing even though it had worked.

Fixed `setRoutineFormUnit()` to restyle both buttons on every switch, matching the pattern `setStrengthUnit()`/`setRoutineUnit()` already use. Verified directly: toggling to lbs moves the highlighted border/background from the kg button to the lbs button, and back again on toggling back.

## v3.10.837 — Portion Wasn't Pre-Filling When Re-Searching a Meal-Preview or Recipe Item

Pete Spence: "Portion not populating for edit" — tapping the 🔍 search icon on an "AI estimate" row in a meal preview (or a flagged recipe ingredient) to pick a proper match, then landing on the amount screen with "Enter grams" blank and "Enter amount above" still showing, even though the item clearly already had an amount (e.g. 470g).

Root cause: the item's existing `.amount` is stored as a display string almost everywhere in the app — `"470g"`, `"150ml"`, etc. — not a bare number, and the amount screen was assigning that string straight into `foodAmountGrams`, a `type="number"` input. Browsers silently reject a non-numeric value on a number input, so it just stayed empty — no error, no console warning, nothing to see wrong except the blank box.

Added `_fixingIngredientGrams()`, which pulls out the leading number regardless of whether `.amount` is already numeric or a unit-suffixed string, and used it in all three places the food-search amount screen tries to pre-fill from a "fixing" ingredient (Open Food Facts result, AI-estimate result, library result). Verified directly: `"470g"` → `470`, `"150ml"` → `150`, `"x1"` → `1`, a bare number passes through unchanged, and a missing/empty amount still correctly leaves the field blank.

## v3.10.836 — kg/lbs Toggle Was Missing From the Routine Template Editor

Pete Spence: "No lbs switch from kg?" — the routine create/edit template form added in v3.10.835 had no unit toggle at all, unlike the two other places weight gets entered (the Apply Routine screen and the manual "Log a workout" form), which both already have one.

Added a kg/lbs toggle to the routine template editor, right under the routine name field. It uses its own independent unit state (`_routineFormUnit`), deliberately separate from the one the Apply Routine screen and manual-log form share (`_strengthUnit`) — so switching units while building a template has no effect on what unit those other forms are showing, and vice versa. As always, weight is stored on the routine as true kg (`weight_kg`) regardless of entry unit; the toggle only changes how the numbers are displayed and typed while the form is open. Switching units converts whatever's currently on screen on the spot (60kg → 132.3lbs), rather than reinterpreting the same digits under a new unit. Reopening a routine to edit or duplicate it always shows kg first, since that's what's actually stored — never whatever unit was last selected.

## v3.10.835 — Routine Templates Can Now Carry Fixed Sets, Reps, Weight & Notes

Pete Spence's own request, with a real example: "Rowing, 40 x 60kg, Purple band 40-80kg / Rowing, 20 x 60kg, Purple band 40-80kg / Rowing, 10 x 60kg, Purple band 40-80kg" saved as part of the routine template itself, auto-populating when applied — not just an exercise name that pulls numbers from whatever was logged last time.

A saved routine's exercises were previously just plain names (`exercises: ['Rowing', 'Squats']`) — sets/reps/weight always came from `getLastLoggedSets()`, whatever was logged most recently for that name. Now each exercise in a routine template can carry its own fixed sets, each with reps, weight, and a free-text note (e.g. "Purple band 40-80kg") — set when creating or editing a routine, in the same per-exercise +/− row editor as before, now with per-set rows underneath each exercise.

**When applying a routine, three cases:**
- Only a template exists (no logged history yet for that exercise) → template pre-fills silently, no interruption.
- Only logged history exists (no template sets) → pre-fills from history, exactly as before.
- **Both exist** → doesn't guess. A small "📋 Template / 🕓 Last session" toggle appears under that exercise, defaulted to the template but switchable any time before logging — every switch re-derives cleanly from the original data, so nothing is lost going back and forth.

Notes carry all the way through: template → the Apply screen's set rows → `state.strengthLog` once logged → the Strength Training card's session summary → `strength.csv` (server backup) and the routines/strength backup-restore CSVs (a `note` column appended at the end of each, so older exported files without it still import correctly). The manual "Log a workout" form (outside routines) also gained a note field per set in the same pass, for consistency.

**Backward compatible:** existing routines saved before this change (plain-string exercise lists) are normalized transparently on load — they behave exactly as before (auto-fill from last session, no template chip) until edited and re-saved, at which point they pick up the new shape. Verified directly: built a routine matching Pete Spence's exact example, applied it with no history (went straight to template), logged it, then re-applied with both template and history now present (correctly offered the choice, switching both ways preserved the data) — and separately confirmed an old plain-string routine still loads and normalizes correctly.

## v3.10.834 — Demo Personas Get Fixed Themes; Bill Gets Real PEMFiT Branding

Second "shop window" request: every demo persona now has its own fixed, distinct look — base theme, accent colour, icon pack — instead of all 11 sharing one hardcoded Vital theme. Reused the app's own existing theme system entirely (Dark/Aurora/Carbon/Slate/Light bases, Vital/Pulse/Forge icon packs, custom accent colours) rather than inventing new CSS; every accent was run through the app's own dark/light contrast-safety check before being assigned, so nothing renders illegibly. Switching persona mid-demo now switches the whole look, not just the data.

Bill specifically gets real PEMFiT branding: exact colours sampled directly from the logo Pete Spence provided (orange `#f37122`, grey `#8b8c8e` tagline — not guessed), used as both his in-app theme accent and his demo report profile's branding colour, with the actual PEMFiT logo embedded so his exported report PDFs carry it too.

**Also fixed along the way, found during this work:** switching theme/accent/icon-pack while in demo mode was writing straight to the real account's localStorage keys (`mh_theme`, `mh_custom_accent`, `mh_icon_pack`, and the org-branding keys `mh_org_logo`/`mh_org_name`) with **none of them captured or restored** by demo mode's snapshot/exit/abandoned-session-recovery safety net — the exact same class of gap that caused the v3.10.830 lab-results leak, just waiting to happen the moment persona theming existed to trigger it. All five fields are now captured in `startDemoMode()`'s snapshot, restored on a clean `exitDemoMode()`, and restored by `healFromAbandonedDemoSession()` on next load if the session was left running uncleanly — verified by direct execution testing (not just code review): entering Bill's demo, then simulating both a clean exit and an abandoned session, confirmed the real account's original theme/accent/org-logo values come back exactly, every time.

**Known limitation, not new:** exported report PDFs render the org logo into a fixed 16×16mm square (`buildProfileReportPDF`) regardless of the source image's aspect ratio — pre-existing behaviour, same as it would be for any real user's uploaded logo, not something this change introduced or attempted to fix. PEMFiT's wide wordmark will appear squashed in that one spot until that's addressed separately.

## v3.10.833 — Alphabetical Sort Now Ignores Leading Icons

Follow-up to v3.10.832: Pete Spence flagged that section titles with a leading emoji — "📐 Formulas & Technical Reference", "🩸 Lab Results + Log Panel" — were sorting by the emoji's Unicode codepoint rather than by the first real letter, landing them in odd spots instead of under F/L where someone scanning alphabetically would look for them. Added a small `_stripLeadingIconForSort()` helper (strips a leading emoji/symbol run and its trailing whitespace, for comparison purposes only) and wired it into both restore-strip sort comparators (`renderGenericRestoreStrip`, `renderDashboardRestoreStrip`). Display is untouched — pills still show their icon — only the sort comparison ignores it now.

## v3.10.832 — Collapsed Section Pills Now Alphabetical, Everywhere

Pete Spence's own request: the "Hidden: X + Y + Z" pill row that appears wherever collapsible sections exist (Settings → Manage/Customise/Data, Trends, Reports, Import, the Today dashboard) was ordering pills purely by "whichever order you happened to tap hide in" — which reads as random and made a longer hidden list (like the Settings → Manage screenshot that prompted this) genuinely hard to scan for the one you wanted back. Both restore-strip renderers (`renderGenericRestoreStrip`, covering Manage/Customise/Data/Trends/Reports/Import, and `renderDashboardRestoreStrip`, covering Today) now sort by the section's resolved label at render time — purely a display change, the underlying hidden-list storage and hide/show mechanics are completely untouched. Also alphabetized while in this area, per the same request ("anywhere they are"): Compare Metrics' group pills (Body Composition, Exercise, Lab Results, Nutrition, Symptoms, Treatment, Vitals & Sleep — was an arbitrary hand-written order) and per-item category chips on library edit forms (was insertion order). Left alone deliberately: Manage Categories' "Words" list already offers an explicit alphabetical sort option alongside its default match-priority order, and reordering that default would risk conflating display order with the real keyword-match priority `detectFoodCategory()` depends on; "Next meal idea"'s category pills were already alphabetical (Snack pinned first by design, as a distinct suggestion type, not a category).

## v3.10.831 — Demo Picker Visual Polish (Shop-Window Pass, Part 1)

First piece of the "make the demo a proper shop window" work, scoped specifically for an in-person pitch (phone screen broadcast to a room, narrated live) rather than a generic redesign — so this deliberately focuses on the very first thing anyone in the room sees: the demo persona picker and the always-visible demo banner. The picker was previously hardcoding a fixed dark palette (`#1c2230`/`#151a23`/etc.) regardless of the active theme, making it look like an unstyled dev screen bolted onto an otherwise polished app; now fully theme-aware via CSS variables, so it matches whatever visual theme is actually selected. Each of the 10 personas now gets its own icon for fast visual scanning on a small screen from across a room, and cards show only the short tagline rather than the full bio paragraph — a wall of text per card was unreadable at a glance on a mirrored phone display; the full bio remains available for anyone exploring solo later. The demo banner (visible throughout the whole live session) got a small legibility bump — slightly bolder, slightly larger — so it reads as a clear, intentional status rather than fine print. Deliberately left the demo entry point's location alone (Settings → Manage → Try Demo Mode) per Pete Spence's own call — navigation speed isn't the actual problem when the demo gets queued up before the meeting starts.

## v3.10.830 — SERIOUS DATA-SAFETY BUG FIXED: Demo Data Could Overwrite Real Lab Results

Found live on Pete Spence's real device: after exploring the Alex demo persona, Alex's two lab panels (Pre-Block/Post-Block Check) were sitting in Pete Spence's actual Lab Results, not demo data. Root cause: `healFromAbandonedDemoSession()` — the safety net that restores real data on next app load if demo mode was left active uncleanly (app closed/backgrounded/killed mid-demo, rather than tapping "Exit Demo") — restores every other captured field (treatment defs/log, symptom defs/log, report profiles, targets, condition, etc.) but was missing the line for `mh_lab_results` entirely. It was never added when Lab Results demo support was built (v3.10.824). `startDemoMode()`'s backup snapshot does capture real lab results correctly, and a **clean** exit (tapping "Exit Demo") already restored them correctly via `exitDemoMode()` — this only affected the abandoned-session recovery path specifically. Fixed by adding the missing `restore('mh_lab_results', backup.labResults)` line. If you were affected: your real lab results may still be recoverable from `mh_demo_backup` in localStorage IF it hasn't already been cleared by a subsequent app load (the healing function deletes it unconditionally after running, whether or not the restore was complete) — check immediately rather than opening the app further. Everyone should treat any Lab Results entered or reviewed shortly after exploring a demo persona as unverified until confirmed against source records.

## v3.10.829 — Real Bug: `updateDashboard()` Was Missing Its Own Closing Brace

The actual root cause behind v3.10.828's "fix" still failing on real-device testing (`_parseDDMMYY is not defined`, reported live from the demo site on Alex). Took a long, thorough investigation to actually pin down — static syntax checks kept passing, and the function genuinely looked top-level by every normal reading. The real story: `updateDashboard()` (the function that refreshes the whole Today dashboard) never had a proper closing brace of its own. Partway through its body, three unrelated things — the streak-milestone system (`checkStreakMilestone`, `STREAK_MILESTONES_KETO/GENERAL`), the shared `_parseDDMMYY()` date parser, and `checkTdeeStillAccurate()` — were sitting *inside* `updateDashboard`'s own scope, not at true top level, before the rest of `updateDashboard`'s own code (the ketosis badge, phase name, etc.) continued on regardless. This went unnoticed because everything that called `_parseDDMMYY`/`checkStreakMilestone` from *inside* `updateDashboard` still worked fine (same accidental scope) — it only broke for code *outside* `updateDashboard` trying to reach them, which is exactly what `getDrillData()`'s lab-marker branch (new in v3.10.823) started doing. Confirmed via direct execution testing (not just static syntax checking) before and after the fix. Fixed by moving the three misplaced declarations out to genuine top-level scope, right after `updateDashboard()`'s real closing brace. No behavioural change for anything that was already working — this was purely a scoping defect that only became reachable once lab-marker Compare Metrics needed to call `_parseDDMMYY` from outside `updateDashboard` for the first time.

## v3.10.828 — Real Bug: Compare Metrics Couldn't Actually Compare Sparse Lab Panels

Found via direct testing: on the demo site, Alex's before/after lab trend looked broken in Compare Metrics — you could see each lab marker individually, but overlaying/comparing them showed nothing useful. Root cause: `openMetricDrill()`'s single-metric Deep Dive view was fixed back in v3.10.823 to default lab markers (and weight) to the "All" period, since real readings are infrequent and a 30-day default shows zero or one point almost always — but Compare Metrics never got the same fix, and Alex's two panels (39 days ago and 6 days ago) don't both fit inside the default 30-day window, so the older panel silently fell outside it. Fixed: selecting a lab marker (or weight) in Compare Metrics now checks whether it actually has data in the current period, and if not — but it does have data across all time — automatically widens to "All" with a toast explaining why, rather than leaving someone staring at what looks like an empty comparison. Only triggers the first time a sparse metric would otherwise show nothing; never overrides a period chosen deliberately for other metrics already on the chart.

## v3.10.827 — 10th Demo Persona: Bill, a PEMFiT Use Case

First of the three "All 3" follow-ups (persona → pitch doc refresh → visual polish, in that order). Added a 10th demo persona, Bill — 54, chronic lower back pain from years of physical work, no other condition being managed, started regular PEMF sessions eight weeks ago and wanted a proper way to see whether they were actually helping rather than going on how a given week felt. His story is carried entirely by Treatment Tracking: 7 PEMF sessions over 6 weeks logged against a self-tracked pain/sleep/mobility symptom trio, showing a genuine, gradual improvement — exactly the shape of evidence a real PEMFiT customer would want to see reflected back at them. Built specifically so the demo has a case that mirrors PEMFiT's own actual use case, not just a generic wellness persona, ahead of refreshing the PEMFiT pitch document next. No new mechanics — `showDemoPersonaPicker()` is fully array-driven, so Bill needed zero additional UI wiring.

## v3.10.826 — Sam Gets the Same Before/After Treatment

Second of the scoped follow-ups: Sam (self-directed strict keto, no medical condition — her whole bio is literally "does this hold up as a useful tracker for someone not managing an illness") upgraded from one static panel to a real baseline-vs-six-weeks-in pair, mirroring Alex's before/after pattern. Genuine early metabolic response shown — triglycerides and fasting glucose down, HDL up — the fast-moving early result that would actually make someone doing this off their own back want to keep checking. Doris and Karen remain single/light-touch panels for now (the "feature exists for ordinary users too" case, not active correlation) — candidates for the same upgrade if wanted later.

## v3.10.825 — Alex Gets a Real Before/After Lab Trend

Reasonable follow-up question: does any non-clinical demo persona show what it looks like for someone who just has their own bloods and wants to see how nutrition and training measure against them — not a monitored condition, just personal curiosity? Alex (recomp/training, no medical condition) was the natural fit — already the most metrics-driven persona (HRV, body composition, training load) — but only had one static panel. Upgraded to two: a pre-training-block check and a post-block check bracketing his three boot camp phases, with values that move plausibly with his known trajectory (HDL up, triglycerides down — a realistic low-carb response; creatinine up slightly from higher training load/muscle mass, not a kidney concern, eGFR stays comfortably normal). Now shows a genuine two-point trend, not a single snapshot, demonstrating the lab-trend features from v3.10.823 for someone with zero medical reason to be tracking bloodwork at all — just wanting to see if it's working.

## v3.10.824 — Demo Personas Get Real Lab Panels, Plus a Genuine Symptom-Tracking Bug Fixed

All 9 demo personas now carry realistic `labPanels`, each written to fit their existing story — John (T2 diabetic) shows HbA1c and lipids genuinely improving across 3 panels as weight comes down; Maria (GBM) shows liver function and CRP tracking her two chemotherapy cycles, with real dips during treatment and recovery between; Grace (T1 diabetic) gets a quieter, realistic quarterly HbA1c check rather than a dramatic arc; Priya (still struggling with adherence) and Tom (strong responder) get deliberately contrasting bloodwork — flat/unremarkable for Priya, comfortably-improving for Tom — matching the outcome contrast their bios already describe; Doris, Alex, Sam, Raj, and Karen each get a panel fitting their own non-dramatic, realistic story rather than padding for its own sake. The point: anyone exploring the demo can now see the trend chips, Compare Metrics overlay, and AI report trend narrative (all new in v3.10.823) actually working on realistic data, not empty for every persona.

Also fixed while in this code: a real, separate bug where every persona's symptom tracker (Priya's migraine log, Tom's cluster headache log, Maria's chemo symptoms, Raj's seizure tracking) silently showed nothing at all in demo mode — `loadSymptomDefs()`'s demo branch called a `generateDemoSymptoms()` function that was never actually written, falling through to an empty default list every time, while `saveSymptomDefs()` had a demo-mode guard that (correctly, in isolation) refused the write that would have populated it. Fixed by removing the guard, matching `saveTreatmentDefs()`'s own already-correct pattern — real account data was never at risk either way, since the snapshot/restore mechanism in `startDemoMode()`/`exitDemoMode()` already protects it independently.

## v3.10.823 — Lab Markers Are Now Real, Chartable Metrics

Follow-up to v3.10.821's Lab Results tracker, after the reasonable question of whether logged bloodwork actually *did* anything beyond sit in a list. It didn't — the AI report saw the latest panel and nothing else, and there was no way to see a marker move over time at all. Fixed properly: all 14 lab markers are now registered in `DRILL_CONFIG` (`lab_<id>` keys) exactly like weight, GKI, or any device metric, which means they're automatically selectable in **Trends → Compare Metrics** — overlayable against weight, treatments, GKI, carbs, anything else tracked — and open the full Deep Dive chart/stats view via a new **📈 View a trend** chip row in the Lab Results section itself (only shown for markers with 2+ real readings; a single value has nothing to trend against yet). Deliberately NOT forward-filled between readings the way body-composition metrics are — a lab value silently implied as "current" every day since the last draw would misrepresent how infrequent real testing is, so the chart shows honest gaps. The AI report context also gained a genuine trend summary (direction, magnitude, current in/out-of-range status per marker across all draws) alongside the existing latest-panel snapshot, so a report can now say a marker is climbing or falling, not just where it sits today.

## v3.10.822 — Non-Medical Side: Electrolytes, a Logging Streak, and Recipes From What You Actually Have

Second competitive-research pass, this time against general nutrition/fitness/habit apps (MyFitnessPal, Cronometer, Lose It, Streaks, Habitify) rather than medical trackers. Worth noting first: on barcode scanning and photo-based meal logging, MaxedHealth already beats the field — both are real (Open Food Facts lookup, AI photo/label parsing) and neither is paywalled, versus MyFitnessPal locking both behind Premium in 2024. Three genuine gaps found and fixed:

**Potassium & magnesium tracking** — extended the existing satFat/sugars/salt/iron field set (library edit form, Open Food Facts barcode/search lookups, `calcTotals()`) to include potassium and magnesium, both pulled automatically from Open Food Facts where available. Specifically relevant for anyone eating low-carb, where electrolyte management is a known real issue. While in this code, also fixed a pre-existing gap where reusing a saved-search library item silently zeroed out its satFat/sugars/salt/iron instead of reading the real stored values.

**General logging streak** — new `calcLoggingStreak()`, deliberately separate from the existing ketosis-adherence streak (which correctly resets the moment a day goes over the carb ceiling, even on a perfectly-logged day). This one counts consecutive days with anything logged at all, rewarding the more basic — and often harder — habit of just showing up, the way dedicated habit-tracker apps do. Shown as a small line under the main dashboard badge, in Your Journey's stats, with its own milestone celebrations (7/14/30/50/100/200/365 days), and now available to the AI report as a distinct figure from carb-ceiling adherence.

**Recipe suggestions from your own library** — new "📦 Suggest a recipe from what's in my library" option (Library → Try Something New). Deliberately not a paste-a-URL importer: this app has no backend fetch/CORS-proxy path, so scraping arbitrary recipe sites client-side would fail on most of them. Instead, the AI is handed real ingredients already in the library (with real macros) and composes a recipe from actual stock, sized to current macro targets — reuses the exact same generate → parse → "Create Recipe" pipeline already built for the general recipe-discovery mode.

## v3.10.821 — Lab Results Tracker: Real Bloodwork Now Has a Home

MaxedHealth previously had no way to log real lab-drawn bloodwork anywhere, despite being comfortable with device-derived biomarkers throughout — a gap found during a competitive-research pass against premium health-tracking apps (several offer PDF lab-report auto-parsing; this ships the underlying data model and manual entry first). New **🩸 Lab Results** section in Settings → Manage: a growing list of dated lab panels (not daily-reset, matching the Treatment Tracking pattern rather than Symptom Tracking's, since a blood draw is a periodic event, not a daily one), each panel logging only the markers it actually reported across 5 groups — Lipids, Liver Function, Glucose & Metabolic, Inflammatory & Blood Count, and Kidney Function (14 markers total, each with its own reference range) — nothing assumed or defaulted for markers left blank. Panels can be edited or deleted, are included in full backup/restore and demo-mode's real-data snapshot/restore, and the single most recent panel (regardless of report period, since draws are sparse) now appears in the AI report's context, with any out-of-range marker flagged for discussion with the treating clinician — the prompt is explicit that this is informational, not a diagnosis.

## v3.10.820 — TDEE-Still-Accurate Nudge

Another competitive-research find: premium trackers prompt a TDEE recheck when real-world weight trend stops matching what the current goal + TDEE predicts. New `checkTdeeStillAccurate()`: once a manually-confirmed TDEE is 14+ days old, with at least 4 real weigh-ins in the trend window, compares actual weight change against what the active goal (Lose/Gain/Maintain) implies — flat when it shouldn't be, or moving the wrong way — and surfaces a one-time-per-14-days nudge bubble. Never auto-changes `mh_tdee` itself; purely a prompt to re-check.

## v3.10.819 — Real GKI (Glucose Ketone Index) Logging

MaxedHealth could only ever infer ketosis compliance from logged food. New **🩸 Log a real reading** flow (from the Carb Zones tooltip) lets an actual blood glucose + blood ketone meter reading be logged directly, computing a real GKI (glucose ÷ ketones × 100) stored per-day alongside the rest of that day's history. Full integration: today's reading shown color-coded (therapeutic ketosis <2.0 green, <3.0 yellow, else red) right where the diet-inferred estimate already lived; a new GKI Trends card and Compare-Metrics entry; and a new AI-report context line explicitly distinguished from the existing diet-inferred figure, so the two are never conflated.

## v3.10.818 — Water Target Celebration Now Fires From Every Logging Path

The "target reached" toast only ever fired from one of three ways to log water (quick-add buttons), not the custom-amount or voice-logging paths — so hitting the day's target via either of those went uncelebrated. Refactored all three into a shared `_addWaterAndCelebrate()`, so the celebration (and its once-per-day guard) now fires consistently regardless of how the water was logged.

## v3.10.804-807 — Wellness Balance Card: From "Wrong" to "Explained" to Actually Fixed

Reported as the Activity/Vitals scores looking wrong against a wearable app's own same-day numbers. Three passes, each one real: v3.10.804 clarified the card's subtitle was a 7-day average, not "today" (a labelling fix, not the underlying issue); v3.10.805 added a **Wellness Score Debug** panel (Settings) so the raw data behind each of the 4 scores could be checked directly instead of guessed at; v3.10.807 (Pete Spence's own follow-up — "the user specified query period should be reflected, be it custom, 30 days or whatever") fixed the actual bug: Sleep/Activity/Nutrition ignored Trends' own Today/7D/30D/All/Custom selector entirely and always averaged a hardcoded last-7-real-days window. Now they average whatever period is currently selected, with a dynamic subtitle stating the real day-count found. Vitals' HRV baseline deliberately stays a fixed last-30-readings window regardless of period (a personal baseline needs real history a short custom range may not have) — documented explicitly so it isn't mistaken for a leftover bug. The Debug panel was updated to mirror the same selected period, so it's checking the same question the live card answers, not a different one.

## v3.10.808-811 — Copy Diagnostics for Claude Extended, Then Two Real Bugs Found In It

Extended the existing combined-diagnostics export to include Wellness Score Debug and the Sync Wearable Data log as new sources (v3.10.808), then moved Wellness Score Debug itself into Advanced Tools with its own icon (💗, v3.10.809) for consistency with the rest of the debug-tools family.

Reported: "Copy diagnostic for Claude isn't maintaining state." First pass (v3.10.810) found and fixed a real but different bug — `renderDiagnosticsList()` was rebuilding its checkbox list from scratch on every expand/collapse, silently discarding the user's own tick/untick choices back to computed defaults. Reported as unresolved. Root cause (v3.10.811) turned out to be the section's own collapsed/expanded state, not its checkboxes: **Copy Diagnostics** was missing from the load-time collapse-state array that runs at app startup, so it silently reverted to open on every app reopen regardless of what was left last time — see v3.10.817 below, where 6 more Advanced Tools sections turned out to have exactly the same gap.

## v3.10.812 — Removed Orphaned Duplicate `#dupeScanBanner`

Leftover from an earlier Library Tools split: two `#dupeScanBanner` elements existed in the DOM (a duplicate ID), one live next to the Find Duplicates button, one an orphaned dead copy above the library search bar with no JS reference anywhere. Removed the dead one. Found via a routine health-check sanity run.

## v3.10.813 — Recipe Drafts Now Autosave

Reported: recipe editing "often loses the screen if it times out" — a screen timeout or Android backgrounding the tab silently discarded an in-progress recipe, since `_recipeIngredients`/`_recipeSteps`/`_editingRecipeId` lived only in memory with zero persistence. New `mh_recipe_draft` localStorage key, written on every totals update, offered back ("Looks like '\<name\>' didn't get saved last time — resume editing it?") on next app open, and cleared on both a successful save and an explicit cancel.

## v3.10.814 — "+ Add Food" De-elevated

Previously sat alone in its own row at the top of Food Library, more prominent than its actual frequency of use justified. Moved into the Library Tools row alongside Batch voice-build/Find Duplicates/Auto-Categorize/Preview Categories.

## v3.10.815 — Library Edit Forms Now Lazy-Built (Real DOM-Weight Fix)

Every library item's full edit form (name, portion, category chips, 6 macro inputs, AI-verify panel, More Info reveal, delete/cancel/save) was being built into the DOM for **every item on every render**, regardless of whether it was ever opened — a genuine, growing performance cost as the library grows, reported as "the page becomes more unmanageable when unhidden." Refactored into `buildLibraryEditFormHtml()`, called lazily only the first time a given item's edit form is actually opened, with the shell emptied again (`innerHTML = ''`) on close so only one form ever carries real weight at a time.

## v3.10.816 — Health Connect Data Not Appearing: Cross-Origin Caching Root Cause Found

Long-running investigation ("still no data from Health Connect for yesterday") that ruled out, in order, with direct verification at each step: the Python extraction pipeline (confirmed correct via `csv.DictReader` and `awk` field-counts directly against the real file), a duplicate/stale `combined.csv` (confirmed only one file exists via `find`), server-side caching (`server.py` reads the file fresh on every request, confirmed via code read and direct `curl`), and service-worker caching (`sw.js` explicitly uses `cache: 'no-store'`, confirmed via direct read).

Actual root cause: `autoImportCombinedIfStale()`'s fetch to the local pipeline server (`http://localhost:5757/combined`) is **cross-origin** relative to the app's own page origin — and a service worker only ever intercepts same-origin requests within its scope, so `sw.js`'s `no-store` handling had never applied to this request at all, despite looking airtight. Left exposed to the browser's own default HTTP cache heuristics, which could silently serve a stale `/combined` response across a PWA suspend/resume cycle. Fixed on both ends: the fetch itself now sets `cache: 'no-store'` explicitly, and `server.py` also sends `Cache-Control: no-store, no-cache, must-revalidate` + `Pragma: no-cache` on `/combined`, so no cache layer anywhere can serve it stale regardless of client-side fetch options.

Separately, and likely the actual original trigger for the missing-data symptom before this fix: `update_health.py` (unversioned, see below) was found to archive the entire inbox — including a genuinely unprocessed Health Connect export — on a single-device run that had nothing to do with Health Connect at all.

## v3.10.817 — 6 More Advanced Tools Sections Missing Their Startup Collapse-State Registration

Same bug class as v3.10.811 (Copy Diagnostics), found by auditing every Advanced Tools section against both collapse-state arrays rather than assuming the earlier fix had caught everything: **Log Mutation Debug, Save Debug Trace, Settings Change Log, JS Error Log, Manual Entry Log,** and **Label Read Log** were all correctly registered in the "full audit sweep" array (runs on every Manage/Customise tab switch) but missing from the separate array that runs once at app startup — so all 6 silently reverted to their HTML-authored default (open) on every fresh app open, regardless of what was left last time. All 11 real Advanced Tools sections are now confirmed present in both arrays.

## Unversioned — `update_health.py`: Single-Device Pipeline Runs No Longer Archive the Whole Inbox

Real incident (28/09/2026): a Manual Entry save triggers `update_health.py --device manual`. No manual extractor exists, so that run yielded nothing — but `archive_inbox()` ran anyway on the way out, and it archives **every** file in the inbox unconditionally, with no concept of which device actually looked at which file. That swept a genuine, unprocessed `health_connect_export.json` straight to `inbox/old/` without it ever being extracted — `combined.csv`'s last real Health Connect row was stuck on the 27th, and nothing in the log called out that an unrelated file had just been archived unread. Fixed: `archive_inbox()` now only runs on a full pipeline run (no `--device` filter) — a single-device run has no business archiving every other device's untouched export.

## v3.10.777 — Scrolling Charts Opened on the Oldest Day, Not the Latest

Journey (weight), single-metric Deep Dive, and Compare Metrics charts all correctly size their scrollable area for long history (90D/All), but none of them ever moved the scroll position afterward — so any chart wide enough to scroll opened at `scrollLeft: 0` (the earliest tracked day) instead of the most recent one. Fixed in all three: after sizing the inner scroll width, `scrollLeft` is now set to the far end whenever the chart is actually wider than its wrap.

## v3.10.778 — Read-Aloud Fixed for Long/Paragraph Output

The shared `toggleSpeakText()` function (used by every 🔊 button in the app — chat replies, saved prompts, Reports → Ask AI, GBM Summary) spoke each answer as a single `SpeechSynthesisUtterance`. Two real, separate browser bugs bite that on genuinely long text:

- Chrome/Android's speech engine silently stops producing audio past ~10–15 seconds into one utterance. A partial workaround already existed (a pause/resume "keep alive" nudge, still in place), but it isn't reliable for something minutes long.
- Android's native TTS engine has a hard character cap per utterance (~4000 chars) — past that, `speak()` can fail to produce any audio at all, not just cut off partway. This is likely why GBM Summary (shorter) worked while longer Reports/saved-prompt answers didn't.

Fixed by splitting text into sentence-sized chunks (~200 chars) and queuing them to play back-to-back, staying safely under both limits regardless of which one was actually the cause on a given phone. Stop/start button behavior unchanged — tapping stop now cleanly halts the whole chunk queue via a cancellation token, not just the currently-playing sentence.

## v3.10.779 — Read-Aloud Added to AI-Suggested Recipe Cards

AI-suggested recipe cards (the "🍽️ Create Recipe from this" bubbles in chat) build their own custom HTML rather than going through the plain-text bubble path other AI replies use, so they never picked up a speak button automatically. Added one (`speakRecipeBubble()` / `_recipeSpeechText()`), reusing the same fixed, chunked `toggleSpeakText()` above — reads title, intro, ingredients, then numbered method steps, in the same order the card displays them. Cook Mode's separate step-by-step voice narration is untouched; each step is short enough that it was never affected by the two bugs above.

## v3.10.780 — Removed Dead Code: `generateDemoData()`

The original single-persona demo dataset generator, fully superseded when the multi-persona system (`generateDemoHistoryForPersona()`) was built, but never removed. Confirmed zero references anywhere (direct calls, string-based lookups) before deleting — ~15KB of a genuinely unreachable function.

## Native Launcher — Compile Fix, Reliable Health Connect Entry Point, Race Condition

Follow-up work on the native Android launcher app (separate from the web app version bumps above — this app doesn't share the same version numbering):

- **Real bug, mine**: `MainActivity.kt` referenced `TermuxBridge.runMhstart()` (added during the earlier server-timeout/retry fix) but the function was never actually written into `TermuxBridge.kt` — a genuine "said I fixed it, didn't" compile error. Added it, following the same `RUN_COMMAND` pattern as `runProvisionScript()`, targeting `~/bin/mhstart` directly (it lives in Termux's own private storage, so — unlike `provision.sh` on shared storage — it's already executable and doesn't need the `bash <path>` wrapper).
- **Second real bug found alongside it**: `MainActivity.kt` called `Intent(...)` in `findInstalledWebApk()` with no `import android.content.Intent` at all — would have been the very next compile error.
- **`shortcuts.xml` build failure**: `shortcutShortLabel`/`shortcutLongLabel` must be `@string/...` references — Android's resource linker rejects a literal string there, unlike almost every other XML attribute. Fixed by moving the labels into a new `res/values/strings.xml`.
- **The long-press shortcut itself turned out to be unreachable**: confirmed on Pete Spence's phone that HyperOS's launcher doesn't invoke static app shortcuts at all — no menu appears on long-press, on any app. Rather than depend on a launcher-specific gesture, added a plain tap-target gear icon directly on the loading screen instead, shown only when `HealthConnectBridge.isAvailable()` says Health Connect is actually usable on the device. The shortcut XML is left in place for launchers that do support it.
- **`isAvailable()` was stricter than the logic actually proven to work**: it required an exact match to `SDK_AVAILABLE`, while `HealthConnectTestActivity` (tested and working) treats anything that isn't explicitly "unavailable" or "needs a provider update" as usable. Loosened to match.
- **Edge-to-edge (Android 15 default) hid the gear behind the status bar**: fixed with a real 56dp top margin instead of small internal padding.
- **A genuine race condition**: tapping the gear opened Health Connect settings, but the coroutine already waiting to auto-open MaxedHealth itself didn't know the user had navigated away — it kept running in the background and fired a moment later regardless, colliding with the screen just opened (this is what "Site cannot be reached" right after tapping the gear actually was). Fixed by cancelling that pending job the moment the gear is tapped.
- **Added a 900ms minimum display time** before auto-opening MaxedHealth, only when the server was already running (the fast path) — without it, the loading screen (and the gear on it) could flash past in well under a fifth of a second, too fast to tap. Nothing added to the slow-start path, which already takes far longer than that.

---

## Native Android Launcher — Built and Working End-to-End

The single biggest onboarding blocker (every early tester hit the same wall — seeing/manually running Termux) is now solved. A native Android app (`com.maxedhealth.launcher`, separate Android Studio project) walks a new install through Termux, Termux:Boot, and Termux:API installation and permission steps automatically via Termux's `RUN_COMMAND` intent, with a single unavoidable manual step (a one-time clipboard paste inside Termux — Termux blocks external apps from writing `allow-external-apps` to its own settings otherwise).

- **Real bug found and fixed**: `RUN_COMMAND` requires its target to be executable, but a file staged on shared storage can never be marked executable — an Android filesystem limit, not a permissions issue. Fixed by having the launcher run Termux's own `bash` with `provision.sh` as an argument, rather than trying to execute the script directly.
- **A second, separate real bug found in `provision.sh` itself**: its crontab-restoring line piped `crontab -l | grep -v "mh_watchdog"` into the new crontab — on a genuinely empty crontab (exactly what a fresh Termux install has), `grep -v` on empty input exits 1, its normal "found nothing" signal, but under this script's `set -e` that silently killed the whole step before the actual watchdog line ever got added, leaving crontab empty with no error shown anywhere. Confirmed live: this is exactly what happened after Pete Spence's own Termux F-Droid migration — `crond` wasn't even running, and the self-healing watchdog had silently done nothing for hours. Fixed with a simple `|| true`.
- **Discovered along the way**: an existing daily-use MaxedHealth icon can be a Chrome-installed WebAPK, which gets its own separate storage from plain Chrome even for the identical URL — the launcher now finds and opens that specific installed app directly, falling back to a plain Chrome tab only if it's missing.
- Custom app icon (heartbeat/MH mark, adaptive icon set for Android 8+).

## Health Connect — Real Integration, Not Just a Plan

Built directly into the launcher (no separate bridge app, unlike an earlier plan documented in TECHNICAL.md — corrected there too). Reads steps, average heart rate, weight, and sleep duration from Android's Health Connect, writes them into the same pipeline inbox every other device uses, and folds into `combined.csv` via a new `extractors/health_connect.py`.

- **Real bug found and fixed**: originally mapped to `hrv` in `update_health.py`'s `SOURCE_FIELDS`/`DEFAULT_PRECEDENCE`, but what's actually read is average heart rate (`HeartRateRecord`), not heart-rate variability (`HeartRateVariabilityRmssdRecord`, a different record type, not currently read at all) — corrected to `hr_avg` before this ever reached real data.
- Health Connect's permission screen needed two non-obvious manifest pieces to appear at all: declaring both possible package names (`com.google.android.healthconnect.controller` on Android 14+, `com.google.android.apps.healthdata` on older versions) in a `<queries>` block, and a mandatory `<activity-alias>` for Android 14+ that Health Connect silently requires — without it, the permission screen never appears, no crash, no error.
- Deliberately last in precedence for every field it can supply — an aggregate of whatever else already writes to Health Connect, never overriding a device's own direct reading.
- A visible on/off switch added (defaults on) — while off, nothing is read and no permission is requested at all, matching this app's stated transparency principle rather than relying on Android's own, much less discoverable, permission-revoke screen.
- Tested end-to-end on a real device: permission granted through Health Connect's own screen, data read, written to the real inbox, picked up by a real `update_health.py` run, confirmed in `combined.csv`.
- Known gap, honestly: still lives on a temporary standalone test icon, not the real onboarding/Settings flow; sync is manual only, no scheduled background sync yet.

## Demo Mode — A Real Persona System, Not One Fixed Dataset

"Try a demo first" previously loaded one generic anonymised dataset. It now opens a picker of genuinely different starting points, each with real, internally-consistent data generated to match their own stated targets and story rather than a single dataset relabelled.

- **Ten personas**: two goal-based (general weight loss; body recomposition, with real training-block-driven wearable data — steps/HR/HRV/body composition merged through the app's own real CSV importer, three boot camps and two recovery massages, fat down and muscle up, HRV dipping under load and trending up overall as fitness improves, plus workout history with escalating load), and one for each of the seven supported medical/therapeutic conditions — including two deliberately paired on the same early-stage evidence base with opposite outcomes (one thriving, one still struggling with inconsistent adherence), and a nutrition/effort-focused "still struggling" persona with no medical condition at all, genuinely generating real overage days and real low-activity days rather than just being labelled inconsistent.
- Real structured Treatment Tracking, condition-appropriate Symptoms, and a ready-made Report Profile wired up for several personas — genuine data behind the "informative clinical report" story, not an empty wizard.
- **A serious real bug found and fixed, twice**: (1) switching personas without exiting first was overwriting the saved real-account snapshot with demo data, so exiting later could restore the wrong thing, or in one confirmed case, restore nothing at all (a setting silently reverted to its app default). (2) The deeper issue behind that: demo cleanup only ever ran on an explicit "Exit demo" tap — closing the tab, switching apps, or the phone locking (all completely normal usage) skipped it entirely, leaving demo data sitting in real storage indistinguishable from real data, with no banner to warn anyone. Fixed properly: entering demo now also writes a durable backup, and every single page load checks for it and self-heals automatically if a previous session was left open, rather than depending on a graceful exit that real usage often skips. (The person's actual logged food history and weight were never at risk either way — `saveState()` already refuses to persist while demo mode is active.)
- A real, separately-caught gap while building this: symptoms and a Report Profile originally required a treatment to exist first, which would have silently given nothing to several conditions (migraine, epilepsy) that have genuine symptom-tracking value with no session-based treatment to log. Decoupled.

## Documentation Corrections

`user-guide.html` updated to describe several already-real features it never documented: library auto-categorisation, the recipe ingredient-review screen, "Refresh from Library," "Next meal idea"/"Balance my macros," and the multi-ingredient per-entry editor.

`TECHNICAL.md`'s entire Health Connect section described a different, abandoned architecture (a separate bridge app, syncing via Android's Downloads folder) that was never actually built — rewritten to match what's real. Also corrected: `mhstart`'s real path (`~/bin/mhstart`, not `$PREFIX/bin` as this doc had said twice), `mh_condition`'s real values (9 real options, not 3), and the Auto-update section, previously stated as "confirmed working," corrected to reflect what's actually been found on the real device more than once: `mh_autoupdate.sh` isn't present, and real crontab has, every time it's been checked, contained only the watchdog line.

`README.md` updated: current version number, the demo mode description rewritten for the real persona system, Health Connect added to the wearables list, and a new section introducing the native launcher as the real answer to the onboarding-friction problem this README had been flagging as unresolved.

---



## Supplements — Tablet Counts and Per-Period Reordering

- Supplement entries now have an optional **Tablets** field, separate from the pharmacological dose (e.g. dose "2400mg", tablets "2 capsules") — shown alongside the dose everywhere a supplement appears (Today's checklist, Manage Supplements).
- The Manage Supplements settings list is now grouped by time-of-day period (matching Today's tab) instead of one flat list, with ▲▼ buttons to reorder within each group. Ordering is stored **per-period**, not as one global position — a supplement in both the morning and evening lists can sit in a different relative position in each, since there's no reason those need to match.

## GBM Monthly Summary — Stuck Read-Aloud Button

- The read-aloud button on the GBM Research Digest/Monthly Summary read `document.getElementById('gbm-summary-text').innerText` at click time. `.innerText` is layout-aware and can silently return an empty string for a hidden or not-yet-laid-out element, unlike `.textContent` — speaking an empty utterance could leave the button stuck showing "stop" without anything actually playing. Fixed with the same `innerText`-with-`textContent`-fallback pattern already used elsewhere (`copyElementText`), plus a general empty-text guard added to `toggleSpeakText()` itself so any future read-aloud button hits the same safety net automatically rather than needing the fix repeated per-caller.

## Gross vs Net Carbs — One More Spot Found

- The Deep Ketosis smart-alert banner ("✓ Deep ketosis ratio — Xg carbs, Y% fat calories") was reading raw `totals.carbs` directly, missed by the earlier systemic gross-vs-net sweep — both the displayed carbs figure and the ceiling comparisons behind it (`carbs < ceiling`, `carbs < 30`) were using gross carbs instead of `getEffectiveCarbs()`. Genuinely misleading on any day with polyol-heavy items logged, since gross and net carbs diverge. Fixed to match the rest of the dashboard.
- Separately, per-item and per-meal "was X, Y after polyols" figures were added in four places that previously showed only the raw carbs number with no indication polyols hadn't been subtracted yet: Today's Log list, the Edit Entry form (live-updating as either carbs or polyols is adjusted), and both the per-item line and the Total line of the chat "LOGGED ✓" confirmation bubble.

## Debug Tools — Retired Two, Added Copy Diagnostics for Claude

- Retired two stale debug traces whose underlying bugs have been fixed and stable for a long time: the polyols pipeline trace (bug fixed in v3.10.684) and the impact box trace (superseded by the broader gross-vs-net carbs sweep). The polyols tracer had 9 call sites threaded through the core logging pipeline — rather than touch each one for no functional gain, the tracer function itself was made a no-op; the impact box trace was a single self-contained block, removed entirely along with both Settings buttons.
- Added a new **📋 Copy Diagnostics for Claude** section at the top of Settings → Manage: lists every remaining diagnostic source (Log Mutation Debug, AI-Assist Apply Trace, Add-Category Trace, Save-Only Categories Trace, Body Comp Debug, Rollover Debug Log) with a live entry count, pre-ticks whichever ones currently have something to contribute, and bundles the selected sources into one combined block — app version, timestamp, then each source's full text — ready to paste into a chat. Each source's text-generation logic was extracted into its own function so the individual "View X trace" buttons keep working exactly as before, with nothing duplicated between the two.
- All debug/troubleshooting sections under Settings → Manage now have a consistent icon in their title and sit together as one group (⚖️ Body Comp Debug → 🌙 Rollover Debug Log → 🔍 Log Mutation Debug → 💾 Save Debug Trace → 📋 Copy Diagnostics for Claude → 🩺 App Health Check → 📝 Settings Change Log → 🐛 JS Error Log → 🏷 Label Read Log).

## Category Data Loss on "Save Only" — Found and Fixed

- **Real, serious data-loss bug**: saving an already-in-library item via the chat meal-preview's "📚 Save only" button (`saveLibraryOnlyFromPreview`) did a full wholesale replace of the library entry (`lib[idx] = entry`) rather than updating it. Since the replacement entry only ever carried `.categories` when something was freshly typed into "Categories for Save only" *that specific time*, leaving the field blank — the normal case when just re-saving updated macros or portion — silently wiped out every category the item already had, with no warning. The identical bug existed in the separate fuzzy-name-match confirm path (`confirmFuzzyLibOverwrite`).
- Found via a real repro reported and re-tested across several rounds: categories added through the working Library edit form vanished the next time the same item was saved via chat. Two rounds of debug-trace instrumentation (`mh_addcat_trace`, `mh_saveonly_cat_trace`, both viewable under Settings → Debug) were added along the way and left in place; a persistent try/catch was also added around `saveLibraryOnlyFromPreview` itself after a report of literally silent failure (no trace, no error) turned out to be worth guarding against regardless of the specific cause.
- **Fixed and centralized on request**: both the "Save only" and fuzzy-confirm paths now update fields on the existing library entry in place and merge any newly-typed categories in via a new shared `mergeCategoriesIntoLibraryItem()` — the same seed-from-auto-detected-if-empty, append-don't-replace logic the Library edit form's `addItemCategory()` already used correctly. `addItemCategory()` itself was refactored to call the same shared helper rather than keeping its own separate copy.
- The chat meal-preview screen now shows a read-only "Already saved as: …" line above the categories input whenever the food matches an existing library entry, so the two screens show consistent state — previously the field was always blank regardless of what the item already had, which read as "the fix didn't work" even after the underlying data bug above was actually resolved.
- **Second, related bug found while testing the first fix**: adding or removing a category chip in the Library edit form called a full `renderLibrary()` — rebuilding the entire library list from scratch on every single tap, which wiped the CSS class keeping that item's edit form expanded. Removing several categories in a row silently bounced back to the collapsed card list after each one, with no way to see the running result without reopening the form each time. Fixed by patching just that item's chip container in place (new shared `renderCategoryChipsHtml()`) instead of a full rebuild — the form now stays open through multiple edits.
- **Two remaining gaps closed**: the ✏️ per-item edit form on the chat meal-preview screen (opened via the pencil icon on an individual item, distinct from the shared "Categories for Save only" field) had no categories field at all — added one, merged in at save time alongside the shared field rather than replacing it. Separately, a brand-new item (no existing library match) saved with no explicit `.categories` at all when both fields were left blank — auto-detection covered what was *displayed*, but nothing was actually stored on the item. New items now always get real, persisted categories from the moment they're created, seeded from auto-detection when nothing was typed, matching how the Library tab itself behaves.

## Gross-vs-Net Carbs — Widespread, Not Cosmetic

- **The single biggest finding of this session.** `getEffectiveCarbs()`/`getEffectiveCarbsForDay()` (net-of-polyols carbs, when Net Carbs mode is on) existed and was correct, but roughly 20 separate places across the app were still reading raw `totals.carbs` directly instead — not just display labels, but the actual adherence percentages and averages themselves. Found while investigating a single "still can't see the real number" report and kept expanding once the pattern became clear.
- Fixed in: the Reports tab's own headline adherence % (`renderReportSummary`), Weekly Summary and the printable clinical report (both their day-*counts*, having previously only had their *labels* fixed), Sleep-vs-Ketosis correlation (cards and narrative), the AI daily-insight prompt (which also had a second, separate bug — a flat always-standard ceiling ignoring Occasion/Holiday days entirely), `generateAIBrief`, the Trends carbs summary card, the actual Ketosis Adherence trend chart, a Period Comparison table, a carb-tier distribution breakdown, the Carb-Overage-Addressed status (feeds the weight chart's colour coding), a day-detail panel, a per-day AI-report breakdown, the weekly push notification's own wording, the caregiver "carer link" export, and the Compare Metrics "Carbs" overlay (a default first-selected metric, so a commonly-seen chart).
- **A specific, recurring failure pattern**: several instances were previously "fixed" only at the label level — the displayed word changed from "ketosis" to something condition-neutral, while the underlying number feeding that label was still computed from gross carbs. Four separate places had this exact shape (Sleep-Ketosis, the AI daily-insight, Reports summary, `generateAIBrief`) — each one had its adherence-% sibling already correct, with an "avg carbs" figure sitting right next to it in the same function still wrong, until a full re-check caught all four.
- Confirmed two related instances are correctly gross by design and left untouched: a calorie-macro-split pie chart (about total caloric contribution, not ketosis adherence) and a day-rollover deduplication check (raw-to-raw equality for data integrity, where display preference is irrelevant).

## Condition-Generalization — The Ketosis-Wording Bug Class

- **~20 fixes.** "Ketosis"/"in ketosis"/"GBM protocol" language was appearing unconditionally throughout the app regardless of the actual selected condition — accurate for GBM/Epilepsy/Strict Keto/Migraine/Cluster Headache (genuinely ketogenic protocols), meaningless or actively misleading for Diabetes/Body Recomposition/General Health, where "under your carb target" isn't a claim about ketosis at all.
- New shared `isKetogenicCondition()` (reuses `CONDITION_META`'s own protocol text rather than a second hardcoded list that could drift out of sync) — replaces several ad-hoc, inconsistent `isGBMorEpilepsy` checks found along the way, at least one of which only covered 2 of the 5 genuinely ketogenic conditions.
- Fixed: the main Today-tab badge (the single most-visible instance in the app — "KETOSIS ZONE"/"DEEP KETOSIS" → "ON TARGET"/"WELL UNDER TARGET"), its tap-through "Daily Carb Zones" tooltip (previously only checked GBM specifically, not the full ketogenic set — a non-keto user still saw GKI targets and "ketogenic protocol" framing; GKI now hides entirely rather than showing generic-but-still-irrelevant wording), the "Ketosis check" quick-prompt chip and its actual response text (`getKetosisStatus()` — only one line of it checked condition before this, every message branch talked about ketosis unconditionally), the 7/14/30/50/100/200/365-day streak-milestone celebrations (two full parallel message sets, not word-patched), the "What can I ask?" help response, four Trends chart labels/headings, Settings' Carb Ceilings heading, the macro-advice panel's "Fat % here is a ketosis requirement" claim (an unused `id` hint suggested this was meant to be dynamic but was never wired up), and the dashboard's fat-ratio "smart alert" (hidden entirely for non-keto conditions rather than reframed with still-irrelevant advice, since the concept itself — a 65% fat floor — doesn't apply outside a ketogenic protocol).
- Settings' fat-target advice (three hand-duplicated copies, all with the same unconditional ketosis wording) centralized into one shared `updateFatTargetAdvice()`.

## New: Balance My Macros

- New Log-tab chip, the deliberate opposite of Next Meal Idea: that one starts from what you fancy (pick categories yourself), this one starts from what today's macros still need — no picker, just tap it. Reuses the same library-only suggestion engine, so results are always real, loggable items, never invented.
- If there's genuinely too little budget left (<15% remaining) or it's past a reasonable hour, says so plainly first, then offers smaller snack-sized ideas instead of quietly padding out a "meal" that doesn't fit — this is by design specifically for this flow: unlike Next Meal Idea's category picker, there's no explicit composition being overridden, so a chocolate/sweet suggestion here is a legitimate need-driven answer, not the wrong-flow bug the same wording caused elsewhere.

## Saved Prompts — Scope Tagging, and Reports Now Genuinely Includes Today

- Every saved prompt can now be tagged **Today**, **History**, or **Both** — the Log tab and Reports tab each have their own "Browse saved prompts" list, filtered by tag, so a history-needing question can no longer be run through the tab that only ever sees today's data (the exact confusion that prompted this work: a saved ketosis-adherence question run from the Log tab correctly, if unhelpfully, said it couldn't see history).
- Live keyword-based scope suggestion as the question is typed ("today"/"remaining" → Today; "recent"/"trend"/"compare"/"week" → History; both → Both) — plain matching, not an AI call, since it needs to be instant and a wrong guess costs nothing (correcting it is the same single tap getting it right first would have been). Backs off permanently the moment a toggle is tapped manually.
- One-tap **🪄 Auto-classify** batch action for prompts saved before this feature existed, using the same keyword logic — appears automatically wherever unclassified prompts exist, disappears once none remain.
- Root cause of the "why couldn't the Log tab ever answer this" problem: `state.history` only ever contains *completed* days — today gets added at midnight rollover, never before. New shared `_historyIncludingToday()` merges today's live totals into Reports' full-history context, so "History" is now a genuine superset covering pure-historical, pure-today, and spans-both questions correctly. Wired into Ask AI/Full Summary and the oncology narrative; the GBM Summary (which shares a separate, date-range-respecting history function with the Trends charts) gets today merged in conditionally instead, only when it actually falls inside whatever range is currently selected.

## Library & Portion Parsing

- **Root cause of a library item silently failing to scale**: portion-parsing required an explicit unit suffix ("15g") everywhere — a bare numeric portion ("15", no unit) always failed silently, falling back to a 100g guess and never actually scaling regardless of the amount entered. Found via a specific repro (15g and 100g of the same item producing identical macros). The exact same broken pattern had been independently hand-copied across **8 separate call sites** (both Library LOG flows, the final log-confirm step, recipe import matching, both voice-add flows, the shared recipe-substitute/combo helper, and Refresh from Library) — centralized into one shared `_parsePortionGrams()` so the bug class can't reappear by being copied a 9th time.
- **Category comma-splitting**: adding a category to a library item never actually split on commas — typing "Baking, Sweet" produced one literal category containing a comma instead of two separate ones. Fixed, with the existing typo-detection ("did you mean 'dairy' not 'diary'?") generalized to work across a whole comma-separated batch at once. The same bug, independently duplicated, was also found and fixed in the Manage Categories keyword-to-category dictionary editor.
- Library search/filter/sort persistence (added this session) had a real side effect: a restored "Recipes only" filter hid the Ingredients/A-Z/Food sections entirely with no visual indication anything was filtered, looking exactly like data loss. The filter no longer persists across reloads (search and sort still do); a visible warning banner now appears whenever the filter is narrowed mid-session, placed specifically outside the sections it toggles so it can't hide itself.
- `buildMealImpactHtml`'s Carbs row was comparing gross-before against net-after (an apples-to-oranges mismatch that could show a carb total decreasing after adding a carb-containing item) — the root cause of "carbs have always been around 8 or 9, what's changed."
- "Verify across 3 AIs" extended to the Library edit form, Today/History simple edit forms, and the recipe manual-add form (previously only available on the initial preview).

## Supplements

- `_fuzzyMatchSupplement()` (voice check-off) compared two incompatible units directly against each other — a name's character length for an exact match, vs a small word-hit count for a fuzzy match — meaning one early exact match could permanently block a later, genuinely better fuzzy match from ever winning. Fixed with a proper two-tier comparison (exact always beats fuzzy, each tier compared using its own consistent unit).
- `toggleSupplementActive()` and `saveSupplementEdit()` only refreshed the Settings management list, not Today's checklist — toggling a supplement off, or editing its name/dose/periods, left Today showing stale info until something else happened to trigger a refresh. (Delete already did this correctly.)

## Wearable Import Pipeline

- **Silent data loss found**: the CSV import (`processCombinedText`) never mapped a `fat_g` column at all, despite the app's own export schema elsewhere explicitly including one — kcal/protein/carbs all had proper lookups, fat simply never did. Any imported nutrition data including dietary fat was dropped on every single import.
- `advRun`'s status-poll loop had no error handling at all, unlike the sibling `doSync()` poll — a dropped connection mid-run could throw uncaught inside the interval, silently skip that tick, and never call `clearInterval`, leaving it stuck polling indefinitely with no visible error. Now matches `doSync()`'s pattern.

## Trends

- The Steps summary card's status text, its colour, the "days over" count, and the bar chart's own colour-coding were all hardcoded to 10,000/7,000 steps, while the gauge on the same card already used the personalized Activity Level baseline from Settings — now consistent throughout the card. A separate, similar-looking instance in the Deep Dive drill panel was checked and confirmed to be a deliberate, already-reasoned design choice (universal 10k/5k benchmarks shown *alongside* a separately-labeled personal baseline, not replaced by it) and left alone.

---

# MaxedHealth Changelog — Phase 21 (v3.10.628 – v3.10.658)

## Compare Metrics — Real Root-Cause Bugs, Not Symptoms

- **The actual reason metrics randomly went missing or showed only one point**: `getTrendsData()` (shared by Trends and Compare Metrics) has a branch controlled by `trendsWindow`, a variable belonging entirely to the Trends page's own Today/multi-day toggle — defaulting to `'today'` on every fresh app load. Left there, it silently returned a single day regardless of whatever period Compare Metrics itself had selected. Explains exactly why "it works if Trends' own period was already changed first, breaks if changed only within Compare Metrics" — found via a precise repro (Body Fat % always worked because it never touches this function; everything routing through it was at the mercy of unrelated page state). Added a `forceFullHistory` bypass; Compare Metrics and the single-metric Deep Dive view now always use it, since both manage their own independent period filtering.
- **A second real bug found alongside it**: the earlier "merge today's totals into the existing row" fix was mutating `state.history`'s actual object directly (a shallow-copied array's elements are still the same references) — silently overwriting real saved data on every single render. Now clones before mutating.
- **Five color-collision groups** across the 16 metric pills — HRV/Sleep/Distance all shared purple, Protein/Ketosis Adherence/Muscle% all shared green, Calories/Steps shared blue, Weight/Carbs shared yellow, Hydration/Water shared light blue. All 16 now genuinely distinct.
- Added a render-generation guard (skips a stale/redundant re-render if a newer one has started) and a try/catch around the core render logic that logs any real failure to the JS Error Log instead of a silent blank canvas — both defensive improvements found worth keeping even after the real root cause was identified.
- `multiMetricScroll` was missing from the shared scroll-nav registry every other major view uses — Compare Metrics now has the same ▲▼ jump buttons as everywhere else.

## Compare Metrics — New Capabilities

- **Custom date range** added alongside 7D/30D/All (90D removed per request across all three standardized period selectors — see below). One shared date-range check per screen rather than scattering the logic across every place a period was already being filtered.
- **Pills grouped into categories** — Treatment, Exercise, Vitals & Sleep, Nutrition, Body Composition, Symptoms — top-level pills that expand/collapse to show their members, with a count shown when a group has active selections. Was a single flat list of 16+ pills before.
- **📦 Full Report Package** — bundles the chart image, a CSV of the underlying data, the text summary, and the most recent AI interpretation (if one's been asked for) into a single share action via the Web Share API where supported (native share sheet, pick WhatsApp/email/Drive/etc.), falling back honestly to a downloaded image + mailto with everything else inline in the body if multi-file sharing isn't supported on the device.

## Treatment Tracking — Substantial Extensions

- **Log a session for a PAST day** directly from History's Occasion Tags section — didn't exist before at all; sessions could only ever be logged for today.
- **Session-level notes** (optional, prompted at logging time) and **general per-tag day-level notes** (a 📝 icon on any active Occasion Tag, History and Today both) — two deliberately separate mechanisms, since a day can have several sessions each needing their own note, while a tag like "Illness" needs one note for the whole day. Stored in dedicated fields (`day.tagNotes`/session `.note`), never inside the comma-split `day.notes` tag list, which is parsed as discrete tags in over 20 places elsewhere.
- **Today dashboard card** — Treatment Tracking previously existed only in Settings and Reports; logging a session gave no visible confirmation anywhere you'd actually look afterward. New card matches the "How are you today?" card's style, with its own reorder/hide (▲▼, 📝) matching every other dashboard section — the same fix applied to the Symptoms card, which had the identical gap.
- **Reports → Treatment Sessions rebuilt for multi-select**: both treatments and comparison metrics are now pill-based (were single-select dropdowns), producing a treatment × metric cross-product of before/during/after blocks. New 📄 CSV export and 🤖 Send to AI for interpretation (drops a real summary into the chat input, ready to send or edit).
- **Custom tags now support a parent category** — "Resistance bands"/"Walking" auto-select "Exercise" (fixed mapping); a new custom tag prompts once for an optional parent and remembers the choice permanently. The parent is never auto-removed when the child tag is removed — it may still genuinely apply on its own.
- Occasion Tags' "Treatment" chip now shows the *specific* treatment name(s) logged that day, not just a generic checkmark — someone can have more than one treatment the same day, same as multiple exercises.

## Voice Input — Three Real, Separate Bugs

- **"done" required a manual tap that never actually happened.** The mic flow was built for multi-item food logging; saying "done" only showed a toast with a "Log it" action — nothing was ever auto-sent. Now auto-sends immediately.
- **A trailing "done" on a longer utterance was still missed.** The done-phrase detector required the *whole* utterance to be 5 words or fewer — fine for short ingredient names, not for full-sentence questions. If speech recognition merges a request and "done" into one long transcript (no long enough pause), it now still detects and strips a trailing done-phrase instead of failing the word-count check outright.
- **The deeper "arrow does nothing" cause**: nothing was ever written to the *visible* input box during voice capture — spoken words sat in an invisible variable with only a passing toast as feedback, so `sendChat()` correctly refused to send an empty box. The input box now fills in live as you speak, giving a real, editable, always-available manual fallback regardless of whether spoken "done" gets detected.

## Meal Logging — Real Bugs Found, Not Guessed

- **Numbered-suggestion selection losing context** — replying "1" or "yes, the X one" to a numbered list was either searched as literal text or re-opened a "recipe or quick log?" clarification, losing the specific suggestion entirely. Fixed by tracking any assistant message containing a real numbered list and replaying it as context with an explicit instruction on the next reply — later strengthened to also explicitly forbid the AI from calling a library-search tool instead of just logging the selected option, after a report showed a numbered reply hijacking into an unrelated "checking your library" flow with different suggestions entirely.
- **The actual root cause of "keto custard shows 0 uses" wasn't about recipes at all** — a deterministic keyword shortcut hijacks any short message containing "keto"/"ketosis" into a ketosis status readout instead of ever reaching food logging. A prior session had partially fixed this for one case (a photo + short product name) but left the plain-text case — an extremely common product-naming pattern (keto bread, keto custard, keto bar) — still broken. Now requires an actual status/question indicator (check, status, am i, how's, doing) alongside the word, not just the bare word under a length limit.
- **Recipe `useCount` moved to one real choke point.** Three separately-patched logging paths (direct Log button, custom-servings prompt, suggested-combo) all had their own explicit increment, but a recipe logged by describing it in a message never touched any of them — going straight into `logFoods()`, which had no matching logic at all. Moved the increment into `logFoods()` itself, matched by name against the logged text (exact, starts-with for the "(N servings)" suffix, or a gated fuzzy contains-match for free text) — covers every path, including ones added later, without needing to find and patch each one individually. Added a real diagnostic to the existing call-trace debug tool (Settings → Manage → Log Mutation Debug) showing exactly what text a match was attempted against and what it found.
- **The Most Used saga, resolved through three further rounds of real debug-trace data** (not guessing): (1) the name-match only ever checked whether the *logged* text contained/started with the *recipe* name — never the reverse, so a shortened version of a longer recipe name ("keto spaghetti" for a saved "Keto Spaghetti Bolognese") never matched in either direction; fixed with the missing reverse check. (2) The real, deeper cause turned out to live in `logSuggestedCombo`, which has two branches: one references a saved recipe directly (already worked), the other builds its combo from individual library items with no recipe reference anywhere in that code path at all — even when the AI's suggestion exactly matches a saved recipe's composition, there's no name to match against, just a join of separately-looked-up ingredient names. Added a genuinely different comparison as a fallback once name-matching has failed: the *set* of logged ingredient names against each saved recipe's own ingredient list, 75%+ overlap required (gated to recipes with 3+ ingredients to avoid coincidental matches). The debug trace now shows which method actually matched, name or ingredient overlap, with the real percentage.
- Recipe cards now show the real `useCount` ("used N×") when sorted by Most Used, so the sort can be verified directly against real data rather than guessed at.

## Period Selectors — Standardized

- Trends, Reports, and Compare Metrics now all use the same 7 days/30 days/All time/Custom set (90 days removed from all three per request). Trends alone keeps "Today" as an addition on top, since it's a genuinely different single-day view, not just a shorter period.

## Settings Reorganized

- **Data & Backup moved from Manage into the Import sub-tab**, which is renamed **"Data"** — covers import/export/sync/restore/onboarding under one sensible label. A real 📦 Export All Data button was also added directly to this section (previously only referenced by a tooltip pointing elsewhere).
- **Full site-search audit**: cross-checked every real collapsible section in the app (65 total) against the search index by script — found the *entire* Reports tab was unindexed (not just one button), plus 17 sections across Today/Library/Trends/Log. Then ran a second automated check comparing every entry's assumed scroll-target element against the real one — found and fixed 7 wrap-id mismatches, including 3 pre-existing ones unrelated to this session's work. Final state verified by script: 62 indexed sections, zero gaps, zero mismatches.
- **Query Builder** gained "Occasion Tag" as a queryable field — categorical match against real tag presence (with autocomplete), not forced into the existing numeric gt/lt/between controls built for metrics.

## PWA / Update Detection

- **New "a new version is ready" banner.** There was previously no way to know a new version had deployed while the app was open, and no active check when returning to it — a real report surfaced a device stuck three versions behind, silently, with several shipped fixes invisible the whole time. Detects a waiting service-worker update and prompts to reload; also explicitly checks for updates on load and whenever the tab regains focus.



## Notification & Data-Integrity Bugs — Real Causes Found, Not Guessed

- **Supplement/EOD/weekly/carb-alert notifications marked themselves "fired" the moment a send was attempted, not once it actually succeeded.** `sendLocalNotif` now returns a real success/failure result; all four notification types only mark themselves done on confirmed delivery, so a genuine failure (permission not truly granted, service worker not ready) correctly retries on the next check instead of going silent for the rest of the day. Added a live diagnostic (Settings → Notifications → "Test supplement reminder now") that reports each decision point instead of returning silently.
- **Fat sanitization was overwriting a deliberately-entered 0** — the "fill in missing fat" heuristics treated a stored `0` the same as "AI never filled this in," so a real correction (e.g. Tennent's Lager, genuinely 0g fat) kept reverting. Added `_fatUserEdited` tracking at all 4 places fat can actually be hand-edited. Separately found the *specific* Tennent's bug: alcohol's real calories (~7kcal/g) aren't captured by protein/carb/fat, and the "200+kcal with 0g fat is probably wrong" heuristic didn't know that — moved the existing `isAlcohol` exception (already used elsewhere) to also cover this block.
- **Device-precedence imports were silently permanently blocked** — every device-sourced field (steps, sleep, HRV, SpO2, HR, weight, body comp) used a "fill only if blank, never overwrite" rule, meaning a manual entry or an earlier import blocked every future import from updating that date's data, for that field, forever — regardless of configured device precedence. Now updates on every fresh import ("last import wins" for device data — true per-field precedence would need `combined.csv` to carry per-row source-device attribution, which the pipeline doesn't write).
- **The export button appeared to hang forever** — wasn't actually stuck; `exportAll()` returns almost instantly (it just schedules staggered downloads), but nothing ever reset the button text. Both the dashboard banner and the chat-bubble version now correctly revert/dismiss after the export window.
- **"Redo setup wizard" did nothing** — `checkOnboarding()` reads `.onboarded` from inside the `maxhealth_v1` state blob; the button only ever cleared two unrelated top-level keys. Fixed, plus a one-time force-flag so the "already has real data" escape hatch (which exists to stop nagging an established user) doesn't immediately undo the reset before the wizard even shows — exactly the situation anyone tapping that button is already in.

## Chart Style Picker, Zepp-Inspired Polish, Donut/Heatmap Views

- Line/bar/point style picker on all 15 Trends cards and per-metric in Compare Metrics (true mixed chart — one metric can show as bars while another shows as a line, simultaneously), remembered per tile.
- Two Chart.js plugins registered globally (today-highlight band, last-point data labels) — every chart gets them automatically. Threshold-aware amber coloring on HRV/SpO2. New horizontal gauge component (the one genuinely new element, not a restyle) on HR/HRV/SpO2/Steps/Sleep/Ketosis Adherence and the deep-dive screen.
- 🍩 donut added to Ketosis Adherence (days in/out of ceiling) and Calories (macro split); 📆 calendar heatmap added to Ketosis Adherence. Sleep's donut was attempted twice and never worked reliably despite real debugging effort — removed rather than keep chasing it; the same information is already visible via the existing sleep-timeline bar.
- A genuine regression during this work — a delegated click-listener fix for one broken icon accidentally disabled *every* chart-style icon on every tile (registered on the wrong event phase, which a `stopPropagation()` elsewhere silently defeated) — caught and fixed same-session via capture-phase registration.

## Body Composition Units, Patterns Overhaul

- Bone Mass/Hydration investigated properly (Settings → Body Comp Debug, real cache data, not guesswork) after appearing to show an alarming decline — resolved as correct data, misleading presentation: both are genuinely *improving* as % of body weight, but a ~24kg total weight change over the tracked period means the same % of a lighter body is fewer absolute kilograms. Both cards now show kg and % simultaneously, toggle for which drives the chart, defaults to %.
- **Patterns gained a second, genuinely different detection shape**: SPC-style early-warning checks (`checkSPCBreach`) using real individuals-control-chart methodology (Western Electric/Nelson rules — 2-of-3 beyond 2SD, 4-of-5 beyond 1SD, 8-in-a-row, baseline mean+SD from 20+ historical days excluding the test window) for Calories and Weight, on top of the existing group-comparison findings. Calories checked net of logged exercise credit, not raw intake — eating more on a day with more exercise logged isn't over-eating. Weight is direction-aware against the real configured target range.
- 6 new cross-metric group-comparison findings: fat vs ketosis adherence, HRV vs ketosis adherence (both directions), protein adherence vs muscle % trend (first-half/second-half, not a daily split — body composition doesn't move day to day), hydration vs HRV, same-night SpO2 vs sleep. Empty state now reports real day-counts per check instead of one generic "not enough data" message.

## Library: Auto-Categorize, Exercise Duplicates

- New 🏷️ Auto-Categorize button replaces the old copy-a-prompt-to-a-separate-Claude-session workflow. Auto-assigns only 'fat' and 'protein' directly, and only where the real macro ratio (Atwater calorie-split) genuinely supports it — everything else queues into a one-at-a-time review modal (same pattern as Find Duplicates) with a macro-based suggestion pre-selected, and picking meat/fish auto-checks protein alongside it (matching the hierarchy `DEFAULT_CATEGORY_MAP` already applies automatically to keyword matches).
- New exercise-name duplicate finder (Settings → Treatment Tracking) for Strength Log — same fuzzy-match-and-review pattern as Library's own Find Duplicates, relative edit-distance threshold so short names aren't wrongly merged. Merging renames across both logged history and any saved routines referencing the old name.

# MaxedHealth Changelog — Phase 20 (v3.10.599 – v3.10.627)

## Treatment Tracking — New System

- New user-extensible treatment definitions (name + optional explanation, e.g. PEMF) with real timestamped session logging — deliberately built on the Symptom Tracking pattern, not Exercise (checked first: Exercise/`state.strengthLog` is genuinely free-text with no structured definitions at all, so it wasn't the right model despite being the one initially suggested). Kept entirely separate from the pre-existing GBM "Treatment Analysis" (chemo/radiation, keyword-matched from notes) to avoid confusing two different systems with the same name — the new one is "Treatment Sessions."
- Treatment sessions now selectable as Compare Metrics pills (0/1 per day, same shape as Ketosis Adherence), with reorder/hide/chart-style all confirmed already working generically (traced directly: `isSymptom`/`isTreatment` are checked in exactly one place in the whole file, everywhere else is metric-agnostic).
- New "Treatment Sessions" report (Reports tab): pick a treatment and a comparison metric, see day-before/day-of/day-after averages, minimum 3 logged session days required.
- New Compare Metrics chart export (real PNG download, theme-aware background) and data-summary copy. New audience-agnostic "🎯 Custom" export mode — deliberately not locked to any one use-case (a PT-reporting example was raised during scoping but corrected mid-build to not become another hardcoded audience alongside the existing oncology-specific Clinical mode) — just writes up whatever's currently selected in Compare Metrics.

## Also Fixed Along the Way

- Global scroll-nav ↑/↓ buttons were obscuring the Log/Chat send button — `chatScroll` was in the same watch-list as every plain dashboard view, but it's the one view with its own docked compose bar in the same corner. Two separate places set the active-container state; the first fix only caught one of them.
- Sleep donut and one other feature hit the same inline-`onclick`-with-embedded-string parse-error bug class that had already bitten this app twice — the underlying pattern (data-attributes + delegated listener, immune regardless of what characters end up in the value) is now used for chart-style buttons and the library-picker replacement-search link specifically.
- Recipes are now sortable (A-Z / Most Used / Kcal/Protein/Fat/Carbs-per-serving / Recent) — checked first and confirmed they genuinely had no sort at all. "Most Used" needed real usage tracking added (recipes never had a `useCount`), incremented at both of the two independently-written logging code paths.
- Compare Metrics gained a kg/% toggle for Bone Mass/Hydration matching the Trends cards, sharing the same stored preference so the two screens never disagree.


# MaxedHealth Changelog — Phase 19 (v3.10.585 – v3.10.594)

**v3.10.564–584 not individually documented here** — same gap this file already flags for earlier phases (472–499, 13–14), now extended; this session picked up mid-testing at 585 with no summary of what landed in between.

## Compare Metrics — Multi-Line Overlay, Built and Then Actually Fixed

- **Single-metric drill chart and Your Journey both lost horizontal scroll** after 586's `touch-action:pan-x pan-y` fix — because the real blocker on both wasn't touch-action at all. The single-metric chart had a `touchmove` handler calling `preventDefault()` on every move to drive a floating tooltip/scrubber, which overrides touch-action CSS outright; Your Journey never had a scroll wrapper in the first place. Fixed both: floating tooltips replaced with tap-to-open info panels (✕ to dismiss) on both charts, same pattern the compare-metrics chart already used, which also removed the JS-level `preventDefault` that was the actual cause.
- **Selected metrics disappearing from the compare-metrics overlay** — not a selection bug (the array-based toggle was already correct), but `pointRadius` being computed once from the *combined* date range across every selected metric rather than per-dataset. Combined with `spanGaps:false`, any metric with its own gaps (sleep only synced some days, ketosis only computed on logged days) lost both its connecting line and its points on 90D/All views, leaving only continuously-synced metrics (Hydration) visible. Radius now decided per-dataset from that metric's own real data coverage.
- **Reorder + hide added at three levels**: individual legend cards, the three compare-metrics sections (Chart / Day-Period Info / Legend — reordered so Day/Period sits between Chart and Legend), and separately the 15 individual Trends metric cards — all using the same persisted-order-array pattern as the dashboard's own `moveDashboardSection`.
- **Real lockout bug shipped and then fixed same-session**: the ▲▼👁 controls lived inside each section/card's own header, so hiding a section also hid its own restore control — no way back in the UI. Fixed with a persistent restore strip, independent of any single section, applied to both the compare-metrics sections and the Trends cards from the start once the bug was found.
- **Reset button** added next to the metric picker — clears pill selection to empty (deliberately not back to the original 3-metric default; a genuine reset shouldn't reintroduce metrics that weren't asked for).
- **Day/period drill-down panel** — tapping a point shows real values for that day, or (toggle) an average over the currently-selected top period ending on that date. Confirmed this doesn't duplicate the top 7D/30D/90D/All selector: the top selector controls what the chart displays, the panel toggle is a rolling window of the same length ending wherever you tapped, independent of the chart's own visible range.

## Full Charts Section Removed, Then Substantially Rebuilt Inline

- **The old "Full Charts" collapsible (14 duplicate mini-charts at the foot of Trends) removed** as redundant now that Compare Metrics covers the same ground with proper scrolling — but this also silently deleted the only chart some metrics had, which wasn't the intent.
- **Restored properly**: all 9 metrics that already had a summary card (Weight, HR\*, SpO2, HRV, Steps, Sleep, Calories, Protein, Carbs) got their detailed chart moved back inline into their existing card, appearing with the rest of that metric's stats instead of behind a separate link. Ketosis Adherence (no card of its own) folded into the Carbs card, where its data was already being computed.
  - \*Heart Rate never had a detailed chart in the first place, before or after — nothing was removed there, there was never a `chartHR`.
- **6 metrics that only ever lived in the old Full Charts section got real cards built for them**: Water, Fat %, Muscle %, Bone Mass, Hydration, Distance — simpler than the other 9 (no sparkline, no multi-stat grid, since none of that machinery existed for them before) but same chart-in-card treatment, and now included in the same reorder/hide system as everything else.
- **`water` added to `DRILL_CONFIG`** — it had a card and a chart but no drill-down entry, so tapping it did nothing and it was invisible to Compare Metrics' own metric list. Consistent with the other 5 added in an earlier phase for the same reason (a real tappable UI element with no backing config entry).
- 9 direct `new Chart(document.getElementById(...))` calls (one per always-rendered metric) were guarded with an existence check before the HTML was fully restored — defensive, kept in place since it costs nothing and protects against the same class of bug if a canvas is ever conditionally absent again.

## Trends Page Reordered

- **Analysis period filter (Today/30/60/All) moved to the very top of the page and deliberately excluded from the hide system** — every chart and card on the page reads through this filter, so hiding it would strand everything else with no way to change what's showing.
- **Today's Wellness, Your Journey, and Patterns grouped together** immediately below the period filter, ahead of Compare Metrics and the metric card grid — previously interleaved with the filter and the Compare Metrics button in a less coherent order.

## Known Outstanding Items

- Health Connect bridge (Android) — still parked, not started.
- GitHub Releases page cleanup — not actioned this session.
- RingConn sleep backfill still only covers 19 Aug 2025 onward — older history not yet corrected.
- AI photo-reading occasional polyols misreads on certain label layouts — unchanged; needs a real failed example to fix safely rather than a blind prompt edit.
- Documentation (this file, README.md, TECHNICAL.md, user-guide.html, changelog.html) had drifted again — README was at v3.10.577, changelog.html and this file at v3.10.563, user-guide.html's footer at v3.10.471, while the app had reached v3.10.594. Caught up in this pass.

# MaxedHealth Changelog — Phase 18 (v3.10.510 – v3.10.563)

A long session spanning a full structural bug audit, a category system built from scratch, retiring Meals in favour of Recipes, and a real feature built twice — once wrong, once right — after testing against real data and real phrasing caught what isolated testing had missed both times.

## Category System — Built From Scratch

- **Real food-group categories replace ingredient-name-as-category.** Every library item now auto-categorizes into genuine groups (meat, fish, dairy, vegetable, fruit, fat, protein, grain, breakfast cereal, bread, sweet, savoury, herbs and spices, alcohol, salad) via `DEFAULT_CATEGORY_MAP`, a keyword→categories dictionary, with `getItemCategories()` as the single resolver (per-item manual override first, auto-detection fallback).
- **Split "cereal" into two genuinely different categories** — "grain" (pasta, rice, bread, oats) and "breakfast cereal" (cornflakes, weetabix, muesli, granola, cheerios), which had been conflated under one label. Real product-name detection added for the latter; none of those products were being auto-detected at all before, since their names never happened to contain the literal word "cereal."
- **Fully in-app editable** via a new Manage Categories modal — add/remove/edit any word→category mapping, per-item category overrides, a rename tool for fixing existing data in bulk (e.g. a stray "diary" → "dairy" typo across every affected item), typo protection using Damerau-Levenshtein distance (catches transpositions like diary/dairy that a standard Levenshtein implementation would miss), and scroll-to-top/bottom navigation matching Library's existing pattern.
- **Kept deliberately separate from `MEAT_TYPE_WORDS`**, the strict list `fuzzyFindInLibrary` uses to stop "Chicken Mince" fuzzy-matching "Beef Mince" — the browse-category system correctly groups both under meat/protein, but that's a different purpose from match-safety disqualification, and merging the two would have broken the safety property silently.
- **"Snack"/"snacks" — blocked as a category, then correctly reversed.** Originally blocked from per-item tagging on the reasoning that it would duplicate the picker's own pinned Snack button. That redundancy concern turned out to only actually apply *inside* the meal-suggestion picker itself — per-item tagging, the general browse view, and all four save-to-library paths had no such collision, so blocking it there was simply wrong. Reversed in all four places after being caught directly (a real Caramac bar wouldn't tag).
- **The snack-sizing instruction itself had a real semantic error, also since fixed**: "a small combo of separate savoury items" is tapas, not a snack. Rewritten using concrete real examples (crisps, chocolate, sweets, peperami, pork scratchings) instead of the wrong abstraction — peperami and pork scratchings turned out to be genuinely uncategorized in the map too, now fixed.
- **Bulk-tested against a real 219-item library export** — 93.6% auto-categorized correctly out of the box; fixed real gaps found in the process (bare "fish"/"meat"/"salad" weren't keys at all, only specific types like salmon/chicken were; rosemary, thyme, vodka, avocado, caramel, toffee, and baking powder were missing entirely). Coverage now 98.2%.

## Structured Meal Requests — "Meat and 3 Veg"

- **Built, shipped broken, then actually fixed.** The first version only ever reached `parseMultiCategoryRequest` from inside a gate requiring "idea"/"suggestion" to also be present in the message — a bare phrase like "protein and pasta" fell through to the AI's food-logging parser instead, which (correctly, from its own perspective) asked for clarifying detail rather than suggesting anything. The bug shipped because testing exercised the parser in isolation and the pinned button (which calls the suggestion function directly, bypassing the gate) — never the real path a bare typed phrase actually takes. Fixed with an independent check, guarded against genuine logging attempts (logging verbs, weight/volume quantities) via real counter-examples, not just the target phrase — "I had chicken and pasta for dinner" and "200g chicken and 100g pasta" both still correctly log rather than being misread as suggestion requests.
- **Also generalized beyond category names to real keywords** — "protein and pasta" now resolves "pasta" to the grain category via `CATEGORY_MAP`'s own keywords, not just formal category names, keeping the specific word for extra AI precision (prefer genuinely pasta, not just anything else grain-shaped).
- **Rebuilt entirely as a multi-select pill UI**, replacing the original single-tap-per-pill picker: tap-to-select category pills with an editable per-category count (hidden/0 until tapped, then 1 and editable), a Send button submitting the full selection as a composition array. The earlier pinned "Meat + 3 Veg" button is now redundant and removed — the general picker covers it directly, alongside anything else (protein + grain + salad, fish + 2 veg + a fat, etc).
- **Deterministic partial-match threshold**, not left entirely to the AI to notice: a 2+-category request needs at least 2 of those categories to have a real matching library item before it's worth sending to the AI at all — one matching category out of three requested isn't a genuine partial match. Verified against every example given, including the single-category exemption (no partial-match concept applies when only one category was ever requested).
- **AI-level partial-match instruction strengthened** to explicitly name which category came up short and why, rather than a vague general caveat, for the case where the threshold passes but individual counts still can't be fully met.

## Meals Retired in Favour of Recipes

- **"Save as meal" now creates a genuine recipe** with real per-item ingredients (available at save-time), not a flattened single-entry blob.
- **Existing meals convertible via an explicit, confirmed migration** — preserves exact total macros (individual item macros were never stored for meals in the first place, only the combined total, so a single-ingredient recipe carrying the real total, with the original component list kept as a note, is the honest ceiling of what's recoverable). Button since archived after Pete Spence confirmed the one-time migration was complete.
- **Logging a saved recipe now opens a real review step** — add, remove, or swap any ingredient (reusing the existing swap-search/scale/add/remove system already built for AI-suggested meals) before it hits the log, instead of logging directly with zero chance to check it.
- **"Refresh from Library"** added to the recipe builder — updates a recipe's ingredients if the underlying library item has since been corrected, rather than the recipe silently drifting out of sync forever. Confirmed via code inspection that this genuinely never happened automatically before, and that History being the same way (frozen snapshots, no retroactive rewrite) is correct, deliberate behaviour, not a related bug.
- **Meals section removed from the Library UI entirely.** A real regression was caught and fixed before shipping: `renderLibrary()` had an early-exit guard depending on the now-deleted Meals element, which would have blanked the entire Library tab, Ingredients included.

## Save-to-Library — Four Separate Paths, Same Category Gap

- **A comprehensive audit, not a single-instance fix.** The first report (the "Save only" button after a multi-AI verify) led to auditing every `lib.push()` call site in the codebase rather than patching just the one hit. Found a genuinely separate fourth save path (`saveFoodToLibraryFromPanel`, the database/barcode search results screen) that bypassed the shared save infrastructure entirely, with no category option at all. Voice Add and CSV wearable import confirmed unrelated or already-correct.
- **All four now support setting categories at save time**: the Add Food modal, the post-AI-log "Save to Library" modal, the "Save only" meal-preview bubble (shared across however many foods are in that batch), and the database-search amount panel. Left blank, every path still auto-detects normally.
- **Category browse view had no way to add a new item to it at all** — only LOG/EDIT on what already existed. Added an "+ Add [category] item" flow offering a real choice (Search online or Enter manually, matching the existing pattern used for unmatched recipe ingredients) rather than jumping straight to a blank form, with the category carried through automatically to whichever path is used.

## Fibre & Polyols — Editable At Last

- **Root cause of a real reported miss (Heylo Caramel Granola) wasn't the AI mis-reading a label** — it was that neither the Add Food form nor the library item edit form had a fibre/polyols field at all. Once an item was saved without them, there was no way to add them afterward short of deleting and re-adding the whole entry. Fixed on both forms.

## Site-Wide Search — Real Coverage Gaps

- **Recipes were never actually searched at all**, despite the section being labelled "Library & Recipes" — they live in a separate store from the library array and were silently excluded. Fixed and verified.
- Twelve settings entries had no search keywords whatsoever (only findable by typing the exact label) — Target Formulas covers BMR/TDEE/MET/walking pace/macro ratio and had none of it indexed. Fixed all twelve, plus one section (Data Preview & Validator) that was completely absent from the index despite existing in the UI.

## Past-Day Logging — Sticky-Flag Bug

- `window._logTargetDate`, set by History's "+ Add food" button, was a sticky mode only ever cleared by an explicit "Back to today" tap — nothing else reset it. If that banner went unnoticed, a later logging action genuinely meant for today would silently also land on the past day. Now auto-clears after every successful past-day log, making each entry a deliberate one-shot action.

## Smaller, Confirmed Fixes

- **Weight status labels now state their actual measurement period** ("Slight loss (last 14 days)"), not an unlabelled snapshot.
- **Hardcoded 7,500-step target** in two report views now reads the real configured baseline.
- **TTS keep-alive timer** made explicitly clearable from the read-aloud feature's own cancel path, rather than relying solely on `onend`/`onerror` firing reliably after a direct `.cancel()` call (not always guaranteed across browsers) — a defensive tightening found while investigating a battery-drain report, not a confirmed fix for an actual leak (none was found; the wake locks, camera scanner, sync polling, and service worker were all already correctly built).

## Investigated, No Code Change Needed

- **Activity Credit Balance's "reset" behaviour** — already a true rolling window (recalculated fresh from only the last N days), already goal-aware (different narrative text for maintain/gain/loss). Nothing accumulates forever; nothing needed fixing.
- **Meat/protein category overlap** — deliberately not redundant. "Protein" is a broader umbrella (also covers fish, eggs, whey) that "meat" doesn't. The multi-select picker already gives the "expanded choice" wanted by simply selecting both pills together.
- **Export reminder** — already existed from an earlier session (7-day nudge on the EOD summary, escalating to a 14-day dashboard banner), found while about to build a duplicate.
- **AI data flow** — the three everyday AI calls (logging, recipe building, meal suggestions) send name (if set), today's targets/totals, date, and library item names/macros, but not the specific condition/diagnosis label — that only appears in the GBM-specific features (Monthly Summary, Research Digest) where it's actually the point.

## Known Outstanding Items

- Health Connect bridge (Android) — still not started, deliberately parked.
- Backup/cloud vs local — discussed, not acted on beyond confirming the existing export-reminder system is genuinely sufficient for now; a full cloud migration remains a real, separate decision if ever wanted.
- Documentation (this file, README.md, TECHNICAL.md, user-guide.html, changelog.html) had fallen behind again by the time of this entry — all five were stuck at v3.10.510 while the app had reached v3.10.563. Caught up in this pass; the intent going forward is to keep documentation current per-session rather than letting the gap compound.

**Carried forward from Phase 17, still unresolved:**
- v3.10.472–499 not individually documented (gap predates this entry, not addressed here)
- RingConn sleep backfill only covers 19 Aug 2025 onward — older history not yet corrected
- Same-day multi-session dates (RingConn) silently keep only the later session
- A `bump_and_deploy.sh` version-revert was observed once in Phase 17 (deployed v3.10.508 briefly reverted to v3.10.499 in the working tree before the next deploy) — root cause never identified, not seen recurring since, not actively investigated this session either
- AI photo-reading occasionally misreading polyols rows on certain label layouts — the *manual* fibre/polyols entry gap this caused is now fixed (see Fibre & Polyols above), but the underlying AI vision-reading accuracy itself hasn't been revisited
# MaxedHealth Changelog — Phase 17, continued (v3.10.472 – v3.10.510)

**v3.10.472–499 were never individually documented here** — same gap this file already flags for Phase 13-14, now extended. What follows covers 500–510 in detail, plus a related RingConn pipeline fix and backfill that sit outside `maxhealth.html`'s own versioning entirely.

## Itemized Ingredient Editors — Today's Log + History

- **Real per-ingredient editing for multi-item log entries**, replacing an aggregate-only form that had no way to touch individual ingredients at all — add, remove, or edit any single item; totals are now *derived* from the items list on save rather than typed separately, closing a drift gap where the two could quietly disagree.
- **Extended to History**, which previously had zero awareness of itemized entries whatsoever — worse than Today's old single-item-only sync. Same contract, kept as a deliberately parallel implementation (keyed by day+entry index rather than merged with Today's id-based functions) rather than forcing a shared abstraction that wasn't worth the added indirection.
- **Amount-driven auto-scale** — editing an ingredient's Amount field rescales its macros proportionally from a captured baseline, the same pattern already used elsewhere in the app. A direct macro edit is treated as a manual override and doesn't reset that baseline, so a later Amount edit still scales from the original point, not from whatever was just hand-typed.
- **New: "Scale entire entry to X%"** — one input, one Apply, scales every ingredient in the entry at once (e.g. "I made a big batch but only ate 60% of it"). Deliberately scales from each item's stable baseline rather than its current on-screen value, so applying it twice with different percentages (50% then 70%) gives 70% of the *original* amounts, not 70% of the already-halved ones.
- **New-ingredient baseline gap, closed** — an ingredient added via "+ Add ingredient" had no baseline to scale from at all; typing an Amount did nothing until macros were also manually typed in, and if Amount was typed last, it silently did nothing even then. Now retroactively captures a baseline as fields get filled in, in either order, and locks it in only once a genuine rescale happens (a typed amount that actually differs from what's captured) — so it never freezes mid-entry with some fields still sitting at zero.
- **Pre-log preview editor** got the matching bare-number fix separately (see below) — same underlying gap, different screen.

## Library-Meal Portion Misparse — Critical Fix

- **Root cause of a genuinely alarming real incident**: a saved multi-item meal stores its portion as a string like `"1 serving"`. Re-matching it later via text search extracted the leading digit with a raw `parseFloat`, silently treating "1 serving" as **1 gram**. Reproduced directly: typing "creamy" matched a saved "Creamy Chicken and Veg" meal, the Amount box showed "1", and the resulting figures (2536kcal / 281g protein) looked like an entire day's macros crammed into one gram — correctly triggering the impossible-mass warning, which is what surfaced it.
- Fixed at all five call sites to use the existing strict gram/ml/kg/l-unit extractor instead of a raw `parseFloat`. Also un-conflated two previously-merged conditions: a "these are per-100g values" note that should only ever appear on genuine label-path items was showing on any item with no parseable size, meal-path included — and a hardcoded "100g" fallback in the accompanying warning now reads the real computed baseline instead.
- **Companion fix**: the itemized editors' own Amount field was, correctly, using that same strict extractor — but that meant a bare number like `"50"` (no unit) was rejected even though in this specific interactive context it unambiguously means grams. Added a local bare-number-means-grams fallback scoped to just this field, without loosening the shared extractor itself, which must stay strict everywhere else for exactly the "1 serving" ambiguity above.

## Photo/Label AI Pipeline Unification

- **Removed the manual Meal/Label toggle entirely** — the AI's general system prompt already had full photo-classification logic to self-detect labels vs. meals, making the toggle redundant. This also removed a pre-flight gram-check gate that only fired if the toggle had been manually set to "Label," which was the root cause of a real reported bug: forgetting to tap the toggle silently bypassed the AI's own portion-confirmation flow. ~140 lines of now-dead code removed alongside it.
- **Fibre/polyols visibility added to the single-item preview** — previously only shown after logging, not before.
- **New AI-assumed-amount detector** — flags when the AI filled in a gram figure but its own accompanying message was still asking a clarifying question (e.g. "assumed 28g — correct me if wrong"), so a genuine guess can't be mistaken for a confirmed value. Initially built for label-path items only; extended to meal-path (photos of food, not labels) after confirming the same gap existed there too.

## Dashboard Fixes

- **Weight trend staleness** — the 14-day trend classification was computed purely from finalized history, which excludes today's entry until midnight rollover, while the headline weight figure above it was already live. The trend label could describe yesterday's rate sitting directly under today's fresh number. Now folds today's live entry into the window whenever it's newer than history's.
- **Carb Zones tooltip made condition-aware** — was 100% static HTML with "GBM Protocol" and a metformin/MCT assumption hardcoded regardless of who's viewing it. A real cross-user bug: a second user on a different condition (e.g. Jill) would see Pete Spence's own diagnosis-specific framing presented as if it were theirs. Now swaps to generic wording based on the condition setting, matching the existing pattern already used for hiding the Monthly Summary/Research Digest sections from non-GBM users.

## Fibre/Polyols — Text Search vs. Barcode Parity

- **Traced from a real incident**: a product logged via name search showed no polyols figure at all, despite the physical label clearly listing 17g/100g. Initial suspicion was the AI vision label-reading pipeline (which already has a documented mandate, and a known-failure-mode note, for exactly this kind of miss) — but this item had actually come through Open Food Facts text search, a completely separate code path that never touches the AI at all.
- Root cause: OFF text search's results renderer never captured `fibre_100g`/`polyols_100g` into the result item's data attributes in the first place, unlike the barcode-scan path, which already handled both correctly. `selectFoodResult()` correspondingly had nothing to read back out.
- Fixed to match the barcode path's field coverage exactly, including switching the amount screen's per-100g line from `textContent` to the same styled 🍬 polyols callout the barcode path already renders via `innerHTML`.

## RingConn Sleep Date-Shift Bug — Found, Fixed, Backfilled

- **The bug**: `ringconn.py`'s sleep extractor deliberately shifted any session starting between midnight and 04:00 back to the previous calendar date, on the assumption that a late bedtime belongs to "last night." RingConn's own app doesn't apply this adjustment at all — it labels a session by the raw calendar date of its start time, full stop. Confirmed directly against a real side-by-side comparison: a 01:01 bedtime that RingConn's own app called "Aug 19" was landing in `combined.csv` under "Aug 18."
- **Scale**: checked against a full year's raw export — 173 of 348 sleep sessions (essentially half) had a pre-04:00 bedtime and were affected. 101 of those involved back-to-back affected nights, creating genuine multi-day cascades, not isolated one-off misdatings.
- **Fix**: the shift logic removed outright; the extractor now trusts RingConn's own raw date.
- **Backfill**: a plain pipeline re-run would *not* have corrected the already-wrong dates — the pipeline's field-level source-precedence merge only overwrites a field when a *higher-priority* source provides it, and RingConn re-processing its own already-top-priority field against a date already attributed to "ringconn" doesn't count as higher-priority, even though the underlying value had changed. Corrected instead via a standalone script working directly from the raw export as ground truth, covering all 272 real dates in that export's range: 110 had an actual value correction, 162 were re-confirmed already correct. Deliberately did not touch anything outside the sleep fields, and preserved a genuine, pre-existing, unrelated limitation found along the way — same-day dates with two independent full sleep sessions currently keep only the later one, silently dropping the earlier. Not caused by this bug, not something this backfill changed.
- **Not yet covered**: anything before the export's own range (19 Aug 2025). Older exports could extend the backfill further back if wanted.

## Inbox Retention Cleanup

- `data/inbox/old/` had no retention policy at all — every processed export accumulated indefinitely. Added an automatic 180-day trim, deliberately far longer than the 7-day backup rotation: these are raw source exports, the only way to re-derive history if a future extractor bug is ever found — exactly what made the RingConn backfill above possible at all. A short retention here would have made that impossible for anything older than the window.

## Known Outstanding Items
*(See the Phase 18 entry at the top of this file for the current list — the items below were resolved or carried forward there during this documentation pass, rather than duplicated in two places.)*

# MaxedHealth Changelog — Phase 17 (v3.10.466 – v3.10.471)

Continuation of the same session, spanning three threads: a genuinely useful debugging tool built specifically to solve a real, previously stuck device (Jill's), a long-standing structural bug finally caught by that same tool, and a substantial two-part feature (personalised walking effort, then real trend-based auto-adjustment) that grew out of what started as a simple question about pace classification.

## Remote Diagnostics — App Health Check + `/system-status`

- New server endpoint (`/system-status`) surfaces the real auto-update log, crontab contents, and whether `crond`/`server.py` are actually running — added specifically so a stuck device could be debugged **remotely**, without needing Termux command-line access on the affected phone at all.
- Wired into the existing "🩺 Run health check" button — one tap, then "📋 Copy all text" to send the output to whoever's helping debug.
- **This is what actually solved Jill's device.** Confirmed, end-to-end, on a real device that had been stuck for days: the health check first correctly showed `crond` wasn't running at all (root cause, not yet fixed at that point), then — after `crond` was restarted — showed the real log entries proving auto-update genuinely worked on its own at the very next scheduled tick, jumping five versions in one clean, unattended update.

## Long-Standing Div Balance Bug — Found by the Tool Above

- Building the health check's own version-sync check surfaced a real, pre-existing structural bug: a duplicate, prematurely-placed `</div><!-- /app-wrapper -->` closing the app's outermost wrapper in the *middle* of the document, with the correct matching close already existing at the true end. Different comment styles between the two suggest this had been sitting there for a while, silently — not something introduced this session.
- Found via a proper stack-based HTML parser after simpler counting methods (including the crude raw-text `grep` this project had been relying on) proved unreliable — a raw count happened to look "balanced" for a long time purely because HTML-shaped text sitting inside JS strings was being counted alongside real markup.
- **`bump_and_deploy.sh`'s own safety check had the identical blind spot** — it used the same unreliable raw-count method, meaning it could produce both false-positive aborts (blocking a genuinely correct fix, which is what actually happened) and, more concerningly, false-negative passes if JS-string content ever happened to mask a real imbalance. Fixed to use the same script-stripping method as the in-app Health Check, so the two can never disagree with each other again.
- Also fixed the exact two-places version drift `bump_and_deploy.sh`'s own header comment already warned about — the `APP_VERSION` const had gone stale independently of the display text it's supposed to stay in sync with, for reasons unrelated to the script (a file was shared before a manual edit was made).

## Setup Wizard & Advanced Tools Reorder Bug

- "Redo Setup Wizard" made hideable and reorderable, matching every other settings section — previously a standalone block using different, ad-hoc markup.
- **Found a real bug affecting three existing sections**: Log Mutation Debug, Save Debug Trace, and Settings Change Log were all genuinely, correctly positioned inside the fixed "⚠ Advanced — Troubleshooting Tools" box in the source HTML, but were missing from that box's reorder-exclusion list. The generic reorder system was picking them up and physically moving them out of Advanced Tools via `appendChild` — not hidden, just relocated somewhere nobody would think to look for a debug tool. All three now correctly excluded, matching their siblings.

## Personalised Walking Effort & Activity Level

- **Real research first**: confirmed there's no single correct universal walking-pace threshold for "brisk"/moderate effort — even the AHA (≥2.5mph) and CDC (≥3.5mph) officially disagree, explicitly because it depends on individual fitness. Multiple peer-reviewed studies warn fixed thresholds "may misclassify" intensity for exactly this reason.
- **Activity Level is now a genuine, persistent Profile setting** — previously it was asked once during onboarding, used for a single TDEE calculation, and then discarded entirely with no way to view or change it afterward.
- **New fitness-adjusted walking pace bands**, four tiers anchored on the real AHA/CDC figures rather than arbitrary numbers, replacing a single fixed scale that had the same "brisk" pace meaning completely different things depending who was walking.
- **Found and fixed a real internal inconsistency**: two separate, independently-maintained pace-classification systems existed in the code (one for auto-suggesting an effort label from a logged pace, one for the reverse) and had drifted to disagree with each other even before personalisation was added. Both — plus two further consumers found along the way — now read from one shared source.
- **Full Formulas & Technical Reference documentation** added, including an honest flag about one related thing *not* yet fixed: MET calorie values for walking aren't pace-adjusted the same way yet, so calorie estimates outside the "moderately active" tier may be very slightly off until that's addressed too.

## Activity Level Auto-Switch

- Directly building on the above: the app now detects **sustained, genuine change** in real step-count data and adjusts Activity Level automatically, rather than requiring it to be manually kept up to date as someone's real fitness changes.
- Reuses the app's own existing TDEE step-count thresholds (already closely aligned with the real, widely-cited Tudor-Locke & Bassett 2004 classification, independently confirmed via research) — one consistent definition of each tier, not a second one invented separately.
- **Deliberately more noise-resistant than the existing weight/goal auto-switch it's modelled on**: rather than requiring every single day in the check window to individually match (which a single low-step rest day would break even during genuine sustained improvement), it checks whether the smoothed 30-day rolling average, computed as of each of the last N days, has consistently agreed on a different tier throughout. Proven with real simulated tests: a genuinely noisy but sustained improvement correctly triggers; a stable match correctly doesn't; a short vacation-week spike correctly gets recognised as not sustained rather than falsely triggering a permanent change.
- Improvement gets a real celebration (matching the existing ketosis-streak-milestone pattern); a decline gets a plain, factual notification only — informed either way, celebrated only when it's genuinely something to celebrate, as specifically requested.
- New Activity Level History, mirroring the existing Condition History pattern exactly, so a later auto-switch (or manual change) never retroactively distorts how older logged days get interpreted by AI reports.
- **Two genuine pre-existing bugs found and fixed along the way**, unrelated to what was being built: `mh_notif_autoswitch` was being included in backups but never actually restored from one, and Condition History's own textarea was never populated when Settings first loaded — only ever got filled in as a side effect of something else happening first, meaning a fresh visit could show blank even with real history genuinely stored.

## Known Outstanding Items
- Health Connect bridge app (Kotlin) written but not yet built/run in Android Studio — first build pending
- Heylo crackerbread camera/photo logging reported as "hit and miss" — not yet investigated
- MET calorie values for walking are not yet pace-adjusted the same way the effort-label bands now are (see above)
- Phase 13 and 14 changelog entries were never written up in detail — the live version history has real gaps this file doesn't cover
- Garmin data quality comparison against RingConn/Withings not yet completed
- Coeliac disease and iron deficiency conditions researched and evidence-graded, but deliberately not added — would need ingredient-level allergen flagging and nutrient-timing features respectively, not just another dropdown entry

# MaxedHealth Changelog — Phase 16 (v3.10.451 – v3.10.465)

A single very long session covering three distinct threads: real bug fixes found through direct use (recipe substitution, the polyols/net-carbs feature end-to-end, several condition-aware calculation gaps), a genuinely new feature (site-wide search), and the start of Health Connect integration (server-side complete, native Android bridge app written and pending its first build).

## Recipe & Substitution Fixes

- **Substitute picker pre-fill bug** — tapping the swap icon on a flagged, unmatched ingredient pre-filled the search box with the entire raw label ("⚠️ mascarpone cheese — add nutrition") instead of just the food name, finding poor or no matches until manually retyped. Fixed, scoped specifically to flagged rows so ordinary resolved ingredients with their own parenthetical text aren't mangled by the same stripping.
- **Missing "+ add ingredient" button** — the recipe builder had no way to add a new ingredient to an already-created recipe, only during initial creation. Added, reusing the existing library-add mechanism.
- **Recipe ingredients/steps could silently blank out entirely** — a single malformed ingredient (missing its name field) threw an uncaught exception mid-render, and since the list only gets assigned to the page after the whole render completes, one bad item took the other eleven down with it with no visible error at all. Now wrapped so a broken item shows as a specific, diagnosable red error row while the rest of the list renders correctly — this is what actually caught and fixed the real corrupted ingredient (mascarpone) once deployed.
- **Library/substitute picker had no reachable way to cancel** — the Cancel button existed but sat below a potentially long, scrollable list with nothing visible above it. Added a sticky close button pinned to the top regardless of scroll position, plus tap-outside-to-close.

## Net Carbs & Polyols (UK/EU labelling)

- **Polyols now genuinely subtracted from net carbs**, not just fibre — matching UK/EU convention and directly relevant given how often ketogenic recipes lean on erythritol and similar sweeteners. Sourced only from real barcode/OpenFoodFacts data (`polyols_100g`), never AI-estimated from photos or descriptions, matching the same accuracy principle fibre already followed.
- Threaded through the full chain: barcode extraction → recipe ingredients → the actual logged entry (found and fixed a pre-existing gap here too — fibre itself was missing from the final logged object at one specific step).
- **Found eight separate places checking raw carbs directly** instead of the net-aware calculation once this was built out properly — most visibly the ketosis status badge itself, which could show "BORDERLINE" in gross mode and "DEEP KETOSIS" in net mode for the exact same day. Also fixed: the "Ketosis check" and "What's remaining?" saved prompts, the carb-ceiling-hit warning, a second separate remaining-carbs calculation, History tab's per-day compliance indicator, and two internal streak/pattern-compliance checks.
- Made polyols clearly visible at the moments that matter — barcode scan screen, save-to-library confirmation, logging confirmation, and a small icon on recipe ingredients that carry them — rather than buried as one more number in a long stats string.

## New Conditions: Migraine & Cluster Headache

- Added as full conditions alongside GBM/Epilepsy/Strict Ketosis, following real research: genuine RCT evidence for migraine (including a 74% vs 6% responder-rate trial), earlier-stage but real published evidence for cluster headache (open-label trials, a formal Italian expert consensus statement). Both explicitly framed as promising rather than established standard-of-care, unlike GBM/epilepsy's more settled evidence base.
- This required going well beyond the Settings dropdown — found and fixed **8 separate places** where GBM/epilepsy get special treatment for the shared "≥65% fat therapeutic ratio" trait, updating all consistently. One related spot was deliberately left untouched: an Insights panel that mixes the shared fat-ratio trait with claims specifically about *GBM tumour-outcome research*, which doesn't transfer to a headache condition and would have been actively misleading to extend.
- **Found `CONDITION_META` (the table that actually drives the AI's condition-awareness across Ask AI, AI Reports, and trends) was missing migraine, cluster headache, *and* `recomp`** — meaning AI advice was silently generic for all three despite the UI looking condition-aware. Fixed with real evidence citations for each.
- **Found a second, independently-hardcoded condition→ceiling mapping in onboarding** that only covered 2 of what are now 9 conditions — same class of drift bug as `CONDITION_META`, fixed by routing through the same shared function instead of a second copy.
- **Onboarding expanded from 4 to all 9 conditions** — previously only offered GBM, T2 Diabetes, Recomp, and General, meaning Epilepsy, Strict Keto, T1 Diabetes, Migraine, and Cluster Headache were only reachable by switching later via Settings, with no indication that was needed.
- Added `recomp` (Body Recomposition) to `CONDITION_META`, `strict_keto` and `recomp` to a few other spots — pre-existing gaps found while doing this work, not new to this session.

## Condition History & Period-Aware AI Reports

- New "Condition History" tracking, following the exact same proven pattern as the existing Weight Phase History feature — auto-logs on every genuine condition change (Settings and onboarding both), so a later condition change can't retroactively distort how old, already-logged days get judged.
- `buildPatientContext()` can now filter to a specific condition's real period(s) and judge those days against that period's own actual carb ceiling, rather than whatever's set today — while the default (no filter) behaviour stays exactly as it was, since that's the right choice for a whole-history report.
- Rather than a dropdown selector, **Ask AI and Full Summary are now period-aware automatically** — whenever more than one condition has genuinely been used, a real date-ranged "Condition Periods" block gets included in the prompt (silently absent otherwise), and the AI does its own grouping/comparison from the day-level data it already receives. Supports genuinely natural questions like "compare my general and migraine periods" without needing an explicit filter UI at all.
- Fixed a same-day correction bug (mis-clicking a condition and correcting it moments later created two spurious log entries for a period that never really existed) and a `NaN%` compliance bug that would have appeared for a condition-filtered period with zero logged days.

## Site-Wide Search

- New 🔍 icon in the header, always accessible, opens one search box covering Library, Recipes (the same underlying view, so genuinely one search), Saved Prompts, and a curated list of every real Settings section across all three sub-tabs (Manage/Customise/Import).
- First version missed the entire Import sub-tab and had two mislabelled settings entries, found and fixed once real search terms (Withings, Zepp, android) came back empty — added keyword synonyms for device/brand names so those terms correctly surface the right settings section even though the section's own display label doesn't contain them.
- Fixed collapsed sections being unreachable from search results — `scrollIntoView` on a `display:none` element does nothing, so a search result for a currently-collapsed section would silently appear to do nothing at all. Now expands the section first if needed.

## Health Connect (Android) — server-side complete, native app pending first build

- Researched and confirmed the real current Health Connect SDK (`androidx.health.connect:connect-client:1.2.0-alpha05`) — this only exists as a compiled native Android API, no web or shell-accessible path at all, confirmed before writing any code rather than assumed.
- **Server-side fully built and tested**: new `extractors/health_connect.py` (parses the bridge app's JSON export, same conventions as every other extractor), a `server.py` branch recognising the export filename with matching diagnostics for near-misses, and full registration in `update_health.py`'s device list and precedence tables — deliberately lowest priority in every list, since it's an aggregate of whatever a device's own more detailed export would already provide directly.
- **Native bridge app written** (Kotlin) — minimal by design per the explicit "invisible, no overhead" requirement: request Health Connect permission once, then a WorkManager background job syncs hourly with no further interaction needed. Reads steps (via aggregate, avoiding phone+watch double-counting), sleep, HRV, and weight; writes to the public Downloads folder via MediaStore, landing exactly where Termux's existing pipeline already looks.
- Confirmed (researched properly, not assumed): phone-based step counting flows into Health Connect automatically on Android 14+ with zero extra work, so this covers phone-only users for activity tracking without a separate code path. Sleep/HRV/SpO2 remain a genuine hardware limitation — no software approach changes that.
- **Not yet done**: the actual Android Studio build — written but never compiled, same status the Wear OS project reached before being discontinued. This needs laptop access to progress further.

## Other

- **Wear OS watchapp discontinued** — decided against building a second, separate watch interface given the existing Zepp/Amazfit one already does the job well. Kept as accurate historical record in this changelog rather than removed, since the work and its lessons (the same field-shape bug caught before being repeated) are still genuinely useful reference. GitHub repo archived, local project folder cleaned up.
- Investigated (properly researched, not guessed) nutritional evidence for four other candidate conditions — coeliac disease and iron deficiency both have very strong evidence but need a genuinely different kind of feature (allergen flagging, nutrient-timing) rather than fitting the carb-ceiling model, so both stay parked rather than force-fitted in.

## Known Outstanding Items
*(See the Phase 17 entry at the top of this file for the current list — the items below were carried forward there during this documentation pass, rather than duplicated in two places.)*

# MaxedHealth Changelog — Phase 15 (v3.10.273 – v3.10.450)

Phase 13 and 14's detailed entries were never written up (see Known Outstanding Items below) - this entry starts from where the live version history resumes. A genuinely large session spanning wearable development, several rounds of real-device bug hunting on both Pete Spence's and Jill's phones, and a fair amount of infrastructure most of which won't be visible as a feature but fixes something that was quietly wrong underneath.

## Wearable Development

**Zepp OS watchapp — first real working build**
- Found and corrected a run of wrong assumptions from earlier, undocumented sessions: a phantom `@zeppos/router` package that was never real, `@zeppos/ui` used instead of the actual runtime module `@zos/ui`, an `app.json` written against the wrong schema version, and a TypeScript codebase built against Zeus CLI, which only compiles plain JavaScript
- Converted the whole watchapp to plain JS, corrected `app.json` against the real v2 schema and the Amazfit Active 2's actual device data, and got a genuine first successful `.zab` build
- The `/pattern-signals` field shape assumed while building this (flat fields like `breakfastStart`) didn't match the real server response at all — corrected against a live `curl` test of the actual endpoint

**Wear OS data layer — same field-shape bug caught before it was repeated**
- Room database, repository, and sync manager built for the Galaxy Watch companion, then found to have the identical wrong-field-shape assumption as the Zepp side above
- Rebuilt to store the real response as a single JSON blob rather than modelling nested objects across flat SQL columns, since this cache is always read/written as a whole and never queried field-by-field
- Configurable phone IP added rather than hardcoded `127.0.0.1` — a watch and phone are separate devices, so localhost can never reach the phone's own server no matter how the earlier Zepp build had assumed it would
- UI (Compose, Material3, `TransformingLazyColumn`) built against verified current API samples rather than trained-memory assumptions, given how much the Wear Compose library has moved since
- **Subsequently discontinued** — decided against building a second, separate watch interface when the existing Zepp/Amazfit one already does the job well. This section is kept as an accurate record of the work and its lessons, not as a sign it's still planned.

**Pattern-learning backend actually deployed for the first time**
- `pattern_detector.py` and the `/pattern-signals` endpoint had been built and tested in prior chat sessions but never actually copied to the live device or wired into `server.py` — every real call had been silently returning "unknown endpoint" this whole time
- Deployed properly, confirmed live against real logged data
- Its hardcoded "Day 2" / "Day 5" framing replaced with honest reporting of what's actually available — a `signals_available` breakdown and a real day count computed from the real data span, rather than an assumption baked into the response regardless of how much history genuinely exists

## Nutrition & Recipe Accuracy

**Recipe totals — a million-kcal chicken breast**
- A library entry with `portion: "1g"` (should have been `"100g"`) caused a 1000× scaling error for any recipe using it — root cause was the portion-scaling math faithfully doing what it was told against a mislabelled portion, not a logic bug
- Fixed with a plausibility check (nothing real exceeds ~900 kcal per gram) that falls back to 100g and warns, and the scaling logic itself consolidated into one shared helper — previously triplicated across three separate save paths, which is exactly how a bug like this can exist in one place, get "fixed," and still be live in the other two

**Portion sizes missing from logged history**
- Multi-item meal entries never saved a portion size at the top level even though each individual food item carried its own — fixed at the source for new entries, and the history display now falls back to the item's own amount for anything logged before the fix, so old entries get portions too

**Ingredient substitution — built, then redesigned after a real near-miss**
- Full substitute system built across the recipe builder, Cook Mode, and suggested-meal combos, sharing one picker flow rather than three separate implementations
- First version auto-matched the closest library item and asked for confirmation — a fuzzy match suggested peanut butter as a substitute for dairy butter (100g vs 2,200+ kcal worth of fat, sharing only the word "butter"), which is a category of mistake a human choosing from a real list can't make regardless of how good the matching heuristic is
- Redesigned to open a genuine searchable picker instead of auto-matching, with an online-search fallback when nothing in the library fits
- Nut butters (peanut/almond/cashew) now correctly cross-match each other as reasonable substitutes, while cocoa butter and shea butter stay excluded — grouping every "___ butter" together would have just been a different flavour of the same mistake

**Save-to-library silent overwrite**
- Checking a box meant to save a new item could silently overwrite a completely different, differently-named existing item if it fuzzy-matched — the box defaulted unchecked with a small warning line, but ticking it without noticing the warning meant an unrelated library entry's real data got quietly replaced
- Routed through the same careful compare-and-choose modal the manual Add Food form already used (real side-by-side values, an explicit "same thing, overwrite" vs "different product, save separately" choice) rather than patching the separate, less careful mechanism that had grown up around meal logging specifically

## Data Import

**Withings import — the same hardcoded name existed in two separate files**
- `server.py`'s Download-folder scan and `extractors/withings.py`'s own detection both independently checked for the literal filename fragment `data_pet_` — Pete Spence's own name, from testing only ever against his own export
- Real Withings exports are named `data_{account name}_{timestamp}.zip`, so this silently rejected every other family member's genuinely correctly-formatted export
- Both fixed to match the real filename shape rather than any specific name; the in-app Sync log now also reports exactly what it found and why when nothing matches (name, size, whether it opens, whether it looks like a genuine export the pattern just missed) rather than a bare "nothing found"

## Auto-Update Infrastructure

**Devices could silently run stale code indefinitely**
- No mechanism existed for an installed device to ever catch up with GitHub on its own — every fix required someone to manually `git pull` on that specific device, which is exactly how one real device ended up running code from before several rounds of fixes without anyone realising until symptoms stopped making sense against what was supposedly already fixed
- New `mh_autoupdate.sh` checks GitHub every 30 minutes via cron, and once immediately on every boot — converges via `git reset --hard` rather than attempting a merge, appropriate for a pure end-user device that should never carry real local edits
- `mhstart` itself had a path bug — `cd`'d one directory too shallow, which silently failed and fell through to running from whatever directory the caller happened to already be in, rather than failing loudly. Fixed, and properly installed to `$PREFIX/bin` so it works from anywhere rather than only when someone happens to already be in the right folder
- All of the above folded into `setup.sh` itself, so every future fresh install gets working auto-update and a correct `mhstart` automatically, not just the devices patched by hand this session

## Accuracy & Consistency Fixes

**Vitals score contradicted the pattern-learning backend on the same data**
- Scored HRV against a fixed 80ms population target while the pattern-learning backend elsewhere correctly judged the same HRV reading as "Excellent" relative to the person's own baseline — the same number was being called both "Low" and "Excellent" in different parts of the same app
- Fixed to score HRV against the person's own recent baseline (last 30 readings), consistent with how the backend already treats it

**AI Reports — a fabricated fat target and a missing "today"**
- A hardcoded `247` was presented as a real personal fat target any time the actual target was missing — the combination it produced (247g fat, 1550kcal total) was internally impossible on its own, since 247g of fat alone is over 2,200kcal. Now reports honestly that the target isn't set rather than inventing a number
- Separately, this app only folds "today" into tracked history via a nightly rollover — so a question asked mid-afternoon about "today" had no way to see today's real entries at all, and silently answered using a multi-day average (or the most recent *completed* day) mislabelled as if it were today's actual total. Fixed with an explicit, clearly-labelled block pulled live from the same in-progress log the dashboard itself reads from

**Diabetes condition silently did nothing to nutrition targets**
- Onboarding saved the diabetes condition as `'t2d'` while every other check in the app looked for `'t2_diabetes'` — anyone selecting diabetes at onboarding got none of the diabetes-specific behaviour anywhere, permanently, from a string that simply never matched
- Separately, changing condition later via Settings never cascaded to update the carb ceiling at all, despite the dropdown's own label text explicitly promising a specific number ("Type 2 Diabetes — Low carb ≤100g")
- Both fixed; the ceiling-defaults mapping extracted into one shared function used by both onboarding and the Settings change handler, so the two can't drift apart from each other again the way they just had

**Patterns card's "not enough history" message was actively misleading**
- Fired regardless of *why* nothing was found, including against a 790-day total history — which said nothing about how many of those days also had paired wearable sync (sleep, steps), which is what these specific comparisons actually need
- Now reports the real counts for each requirement separately, so the actual bottleneck (usually wearable sync coverage, not total logging history) is visible rather than a generic message that looked wrong against a large total day count

## Saved Prompts Library

- Replaced two separate sets of hardcoded quick-question pills (the Log-tab chat bar and the Reports-tab Ask AI panel) with one unified, searchable, editable library — add, edit, delete, all shared between both locations rather than two systems that could drift apart
- Voice dictation added for typing new prompts, reusing the existing water-logging voice pattern rather than a new implementation
- Real usage tracking added — prompts sort by how often they're actually run, with visible sort controls (Most used / A–Z / Recently added) rather than an invisible default
- Went through a few rounds of direct revision based on real use: a pin/unpin mechanism was built, then replaced entirely by a single "Browse" entry point once it became clear that showing several pills in a row just competed for attention with everything else on screen — sometimes the simpler version is the right one, not the more configurable one

## Known Outstanding Items
*(See the Phase 16 entry at the top of this file for the current list — the items below were resolved or carried forward there during this documentation pass, rather than duplicated in two places.)*

# MaxedHealth Changelog — Phase 12 (v3.10.202 – v3.10.272)

The biggest single session in the app's history — roughly 70 versions. Most of it was infrastructure and reliability work that doesn't show up as a visible feature, but fixes a genuine, sometimes months-old bug underneath something that looked fine on the surface.

## New Features

**Log food to a past day**
- History → any day → "🍽 + Add food to this day" routes into the exact same AI-parsing pipeline used for today's logging (text, photo, barcode, library — all of it), with a persistent yellow banner making clear which day is being targeted
- Recalculates that day's totals from its full log automatically — no manual arithmetic
- Solves the recurring problem of a missed or mis-logged item on a previous day requiring the day's totals to be hand-adjusted

**Multi-AI consensus check**
- "🔍 Verify across 3 AIs" on any logged item — Claude, Gemini, and ChatGPT independently estimate the same food in parallel via the Cloudflare Worker, one round-trip
- Deliberately does not average or pick a winner by default — three estimates agreeing closely is a genuine reassurance signal; disagreeing by more than 25% on calories is flagged as "find a real label, don't trust any of these"
- Each provider's own numbers are checked for internal consistency (protein×4 + fat×9 + carbs×4 against its own stated kcal) — catches an estimate that's internally sloppy even before comparing it to the others
- Per-provider checkboxes let you exclude an outlier before applying an average to a single item; works per-item within a multi-item meal, not just on a whole plate at once
- Requires Gemini and OpenAI API keys configured as Worker secrets in addition to the existing Anthropic one — genuinely free on Gemini's tier for occasional use, small real cost on OpenAI (no persistent free tier)

**Activity Credit Balance**
- New card in Insights → Trends: rolling-window (default 14 days, adjustable) tracking of exercise calorie credit earned vs actually eaten back, built from real stored history (`day.exercises`, already precomputed), not an estimate
- Goal-aware interpretation — under 25% unclaimed is treated as noise regardless of goal; above that, framed differently for maintain (a real compounding deficit), gain (quietly eating into the intended surplus), and lose (expected in moderation, flagged if it's grown larger than intended)
- Exists because a single day running under an exercise-boosted target is genuinely harmless, but the same pattern repeating often compounds into something real without ever tripping a single day's warning

**Phase-aware calorie context**
- Remaining Today now distinguishes being under the exercise-boosted target (harmless unclaimed activity credit) from genuinely being under the base target (real under-eating) — the two were previously indistinguishable from the headline number alone
- Worded differently depending on the actual Goal/Phase setting (maintain/gain/lose), since "under the boosted number" means something different for each

**440ml Pint water preset**
- Added alongside Glass/Can/Bottle/Custom on the hydration bar

**find_orphans.py**
- Standalone maintenance script (not part of the app) — flags functions/variables that appear only at their own declaration and never anywhere else, plus duplicate function names, as a manual review checklist
- Deliberately a heuristic, not an auto-delete tool — a name showing up here can still be genuinely needed (a reserved feature, something called in a way static text-matching can't see)

## AI Infrastructure — found this session, most of it long-standing

**Cloudflare Worker was silently overriding every request**
- Hardcoded `claude-haiku-4-5` and `max_tokens: 500` regardless of what the app actually requested, for every proxy-routed call — meaning anyone without their own API key (the cloud version's default) had been running on a smaller model with a harder token cap than any individual feature was ever designed around
- Fixed to forward `model`/`max_tokens`/`tools` from the actual request, falling back to sensible defaults only if the client omits them

**Direct-API-key path was structurally broken since it was built**
- Missing the `anthropic-dangerous-direct-browser-access` header required for any direct browser call to Anthropic's API — without it, every direct-key request was silently blocked as a CORS violation, surfacing only as a generic, unhelpful "Failed to fetch"
- Separately, `callHealthAI()`'s direct-Claude branch had **no request body at all** in the fetch call — sending Anthropic a genuinely empty request every time a direct key was configured, which Anthropic reported back as "zero-length, empty document"
- Both fixed; this was likely the actual cause of "Check what fits from my library" failing intermittently for weeks, previously misdiagnosed as an exposed/invalid key several times over

**Wrong localStorage key bypassing the shared AI helper**
- Two functions (`suggestMealFromLibrary`, `_processLabelEstimate`) read `mh_api_key` (with an underscore) instead of the actual key name `mh_apikey`, so they always behaved as if no direct key was configured regardless of what was actually set — consolidated onto the same shared `callHealthAI()` helper every other AI call already used correctly

**App Health Check now tests the real function**
- The AI-connection live test was previously a separately hand-built request that happened to be constructed correctly — meaning it could never have caught the missing-body bug above, since it never actually exercised the buggy code path
- Now calls `callHealthAI()` directly, plus a new live multi-AI test section

**Gemini model — settled after two wrong guesses**
- First attempt (`gemini-3.5-flash`) hit genuine "high demand" 503s; switched to `gemini-2.5-flash` believing an older model would be more stable — turned out Google was actively restricting 2.5-flash for new API keys ahead of its official shutdown date
- Reverted to `gemini-3.5-flash` (confirmed current GA flagship, Google's own recommended replacement), with one automatic retry on a 503 after a short delay, matching Google's own documented guidance for this error class

## Data Pipeline

**Sleep data stalled at a fixed date for over a week**
- A folder restructure moved `server.py`/`maxhealth.html` a level deeper without updating the extractors path inside the copy of `update_health.py` that Sync Now actually calls — every sync silently found zero extractors and reported "no data" without ever touching the real ones
- A second, older, disconnected copy of `update_health.py` existed one level up, resolving `BASE` to a completely different (non-existent) data folder — deleted; one canonical script remains
- Amazfit/Zepp AES-256 decryption fixed — `zipfile` cannot decrypt AES regardless of password; `pyzipper` required. Password flows correctly through the existing CLI arg / `ZEPP_PASSWORD` env var plumbing once the decryption library itself was correct

**Cloud deployment found ~100 versions behind**
- `git push` had been silently failing with no error surfaced for an extended period — added explicit push verification to `bump_and_deploy.sh` (confirms local HEAD matches `origin/main` after pushing, not just that the command ran without throwing)
- `.gitignore` added for `__pycache__/`, backup files, and trash artifacts, which had been accumulating as noise in every `git status`

## Logging & Library

**Whole-item scaling bug**
- A food with a non-numeric amount (e.g. "1 can") defaulted its scaling baseline to 100g — correcting the displayed amount to the item's true size (e.g. 440ml) multiplied already-correct total values by the wrong factor instead of leaving them alone
- Fixed to also check the food's name for an embedded size before falling back to a guess, and to warn explicitly when no real size can be found anywhere rather than silently assuming one
- Live auto-scaling added to the per-ingredient edit modal separately — previously had zero connection between the amount field and the macro fields at all

**Fuzzy-match false positives, two distinct causes found**
- An unrecognized brand on one side let generic word overlap alone trigger a false match ("turkey sausage Asda" matched "Turkey Sausages x2 Oakhahen" on 2 of 3 words, missing only the brand) — now requires every word to match when one side's brand can't be identified at all, rather than falling back to a partial threshold
- Apostrophes broke matching entirely as raw text — "Tennents" (typed) never matched "Tennent's" (library) since the apostrophe interrupts the character sequence; affects any possessive brand name (McDonald's, Cadbury's, etc.), fixed by normalizing apostrophes out of both sides before comparing

**Fuzzy-match confirmation UI was hiding its own real choices**
- Both actual options ("Overwrite" and "save separately") existed in the code but sat behind an unlabeled tap-to-reveal step with nothing signalling it was interactive — looked exactly like only one action existed. Now shows both choices and the value comparison immediately

**Carb auto-correction wrongly zeroing processed meat products**
- Sausage, chorizo, black pudding, pâté and similar were being treated as "plain meat" (definitionally zero carbs) when they're compound products with real fillers/binders that do carry carbs — a turkey sausage's genuine 8.6g label carbs were being zeroed to 0g
- Added these to the exclusion list the correction already used for breaded/battered/sauced items

**"Haven't eaten this" wasn't actually being honoured**
- Tapping "Just add to library (haven't eaten this)" showed a toast reminder but still presented the normal Log It / Save / Cancel choice, relying on a second correct tap — one wrong tap logged food that was never eaten as if it had been
- Fixed: once that intent is declared, Log It is no longer offered at all for that preview, with a note explaining why

**Silent failure saving to library with no pending item**
- A completely silent early exit if the item hadn't finished loading when "save to library" was tapped — now shows a real message, plus diagnostic logging throughout the whole save path for any future case

**Impossible-mass warning now suggests a number**
- Previously flagged that protein+fat+carbs exceeded a food's stated weight without saying what the weight should actually be — now states the real minimum plausible weight, calculated from the same numbers already on screen

**Photo portion-estimation prompt rewritten**
- Now prioritises visible cutlery/glassware as a size reference over the plate itself (a fork is ~18-20cm almost universally; plates vary 23-32cm+ across venues)
- Explicit guidance to account for stacked/overlapping food (sliced meat, piled sides) rather than judging only the visible top-down area
- Asks the AI to flag its own estimates as approximate (~±20%) instead of stating them with false precision

**Raw JSON leaking into chat on AI self-correction**
- When the AI second-guessed itself mid-response (e.g. logging something as water, then catching that it has real calories and correcting to food), the existing JSON-recovery regex was greedy — it swallowed both JSON blocks *and* the English commentary between them into one invalid blob, which failed every repair attempt and fell back to dumping the raw text as-is
- Fixed with proper brace-depth-counted extraction of each complete JSON object individually, preferring the last valid one (since a self-correction means that one is the real answer)

## Dashboard & Activity

**Exercise credit banner disconnected from the real calculation**
- The "+Xkcal from activity" banner was a flat-rate guess based on tag text alone (+150 for any "cardio" tag, whether it represented a 10-minute walk or 3 hours) — completely different from the proper MET-based calculation (`MET × weight × hours`) already powering the dashboard's own total, which could show a wildly different, larger number for the same day
- Unified onto the same real calculation the dashboard already used, so the banner and the dashboard can no longer disagree

**Misleading "below baseline" headline**
- On a day with a substantial logged walk, the headline compared only the *incidental* (non-walk) step remainder against the daily baseline and phrased it as if it were a verdict on the whole day's activity — reworded to make clear it's only describing steps outside the logged walk when one exists

## Settings & Dashboard Polish

**Manage screen defaulting every section open**
- A collapse-by-default mechanism already existed but had every section wired to default open regardless — defeating the entire purpose and making Manage a wall of expanded cards on every visit
- Fixed to default closed except Profile; also found 3 sections missing from the list entirely, meaning they could never even remember a manually-collapsed state

**Dismissible dashboard warnings**
- Goal Check and the Ketosis Zone alert can now be dismissed — deliberately session-only (not persisted to localStorage), so a genuinely ongoing issue reappears next reload/day rather than being silenced forever by one dismissal

**Reset button text bleeding**
- Adding a 6th button (Pint) to the hydration row caused Reset's text to overflow past its own container — added overflow/ellipsis safety to the button style so this can't recur regardless of button count

**Demo Mode reachable from Settings**
- Previously only offered on first-run onboarding; added a link under Settings → About, confirmed safe to trigger mid-session (snapshots real state in memory, never touches localStorage during the swap)

## Website

**Donation messaging corrected to be actually honest**
- "It cost nothing to make it free" was simply false — real API and Claude subscription costs land on Pete Spence, not end users; corrected across `story.html`, and the donation ask on `why-free.html` reframed from "support my costs" to "keep the project running"

**Third-person self-reference converted to first person**
- Across `story.html` and the patient guide's narrative prose — structural elements (bylines, signatures, section headings, table-of-contents entries) deliberately left as-is, since those function as attribution/navigation rather than narrative voice

**Wearables list clarified**
- Was worded like a hard requirement list; now states these are the *tested* devices specifically, and the underlying pipeline works with any export giving one row per day

## Process

**Div-balance validation methodology corrected**
- Had been stripping `<script>` content before counting balance, which misses the vast majority of this app's actual HTML (built dynamically inside JavaScript template literals) — now validates the full file, matching what the deploy script itself checks, after this exact gap let a real deploy-blocking imbalance go undetected for one release

---



## New Features

**Ketosis impact preview**
- Every "Ready to log" screen now shows the actual effect of logging: calories/protein/fat as before → after against today's real targets, and a clear carb ceiling check — still within it, over by how much, and whether it would end a current streak
- Updates live as the portion amount is adjusted, without losing input focus

**Exercise Offset for carb overage**
- Off by default (Settings). Distinguishes a carb overage meaningfully addressed by that day's logged exercise from one left unaddressed
- Never hides or replaces the raw over-ceiling fact — a genuinely additional layer, not a replacement

**Dashboard traffic-light status dots**
- Small coloured indicators on Calories/Protein/Carbs/Fat
- Carbs uses ceiling logic (green under, red over); the other three use gaining-phase logic by default — under-eating is the real risk on a surplus protocol, not exceeding target

**Weight intention status**
- Derives intention from the actual Goal/Phase setting (not a separate, potentially-conflicting setting) and colours the 14-day trend by whether it's serving that goal
- No-consequence preview mode in Settings — see how the status would read under a different goal, using real weight/trend data, without changing anything real

**Your Journey (full-history view)**
- Weight across the entire tracked history, always, independent of the Today/30/60/All filter
- Points coloured by ketosis status; treatment days marked separately; third colour for exercise-addressed overage when that setting is enabled

**Treatment Analysis (merged with the former Chemo Cycle Analysis)**
- Nutrition, ketosis adherence, and weight compared on treatment days vs standard days
- Detected treatment cycles and a specific comparison against the immediate 7-day recovery window folded in from the old standalone section — same information, one coherent story instead of two overlapping ones

**Carb Pattern breakdown**
- % of days at Strict Keto / Keto / Low Carb — or neutral equivalent tiers for non-keto conditions, since "keto" framing isn't meaningful for diabetes management or general health goals
- Encouragement keyed to adherence against the user's own chosen ceiling, not a ranking against strict keto specifically

**GBM Research Digest**
- Persistent, dated, condition-gated home for real research findings, colour-coded Proven / Early Stage / Speculative matching Monthly Summary
- A "Research Now" live-search attempt was built, tested, and found unreliable (the app's AI calls have no real web search) — replaced with "Copy Research Request", a one-tap prompt to paste into a real chat conversation instead

**Formulas & Technical Reference**
- Every calculation the app uses — BMR, TDEE, MET-based exercise calories, macro ratios, carb ceiling logic — documented in plain language, in-app

**Voice logging, finished**
- One-tap "Log it" directly on the transcript rather than needing to find the separate send button
- Real, actionable error messages instead of raw error codes
- Subtle mic highlight on treatment-tagged days

**why-free.html reinstated**
- Rebuilt with the real JustGiving crowdfunding link, generic (non-itemised) donation framing, and a second option (Headcase Cancer Trust)

**Demo mode seeded with real anonymised data**
- Previously generic placeholder data; now a genuinely rich dataset built from real history — full 151-item library, 30 real days of nutrition/wearable history, real recipes/routines/strength sessions
- Sensitive specifics (weight, supplement names/doses, condition tags) fictionalised; food/exercise/recipe data kept as-is since it isn't personally sensitive
- Found and fixed: supplements had no demo-mode protection at all (no guard on load or save) — now matches the same safe pattern as every other dataset

**ℹ️ info-icon pattern**
- Reusable tap-to-reveal explanation component for features that could be confused with a similar one, without cluttering the screen by default

## AI Reliability

**Unified AI calling — one function instead of nine separate copies**
- Every AI call site (Ask AI, Full Summary, GBM Summary, Oncology narrative, portion estimation, health-context queries, both missed-day calculators, barcode reading) now shares one function
- Real errors surfaced (HTTP status, actual message) instead of a generic swallowed "Could not generate" — this is what made it possible to actually diagnose an Anthropic billing/credit issue instead of guessing at 9 separately "broken" features
- Image support added for vision calls (barcode reading), so that path could join the same shared function too
- Several paths previously always hit the shared proxy regardless of a configured personal API key — now correctly respect a configured key first

## Bug Fixes

**Flat carb-ceiling comparison — found in 8 separate places**
- Weekly Summary, Oncology Report, Report Summary, the ketosis streak counter, Treatment Analysis, GBM Stats, the AI Brief generator, and Sleep & Ketosis correlation were all comparing every day against a flat standard-only ceiling, regardless of that day's actual logged mode (occasion/holiday days incorrectly counted as failures)
- Each now judges a day against its own mode's ceiling
- The AI Brief generator specifically had a worse variant: `getTargets().carbs` doesn't exist on the object returned (it returns `{standard, occasion, holiday}`), so the comparison was always `undefined` and adherence was being reported as 0% unconditionally, every time, regardless of actual data

**Library fuzzy-matching — category-mismatch, found in 4 separate functions**
- Generic descriptor words ("white", "slices") were scoring as match evidence with no regard for whether the actual food category matched — "Warburtons white bread" could surface "white cheese" as a match purely on coincidental word overlap
- Fixed in the strict duplicate-check finder first; found the identical bug, unfixed, in three sibling functions (substitute suggestions, Add Food comparison, the duplicate scanner) — all four now share the same food-category disqualification check

**Onboarding: height/age/sex collected but never saved**
- Used for a live TDEE preview during setup but never actually written to the persistent profile keys anywhere in onboarding — a new user would enter this data, see it work, then have it silently discarded on completion
- Fixed at the step where it's collected, plus a defensive re-save in the final "Start Tracking" button

**Print/PDF silently failing in standalone PWA mode**
- `window.open()`-based printing has nowhere to open a new window into once the app is an installed standalone PWA — failed with zero visible error
- Replaced with a hidden-iframe approach that works identically in a normal browser tab or the installed app

**Clinical report buttons never appearing**
- The Clinical export mode was rendering into an old "backwards compatibility" placeholder div, not the real shared output container — Print/Copy/AI-summary buttons were never actually reachable, not just visually broken

**Multi-match library picker going dead after first selection**
- Picking any item cleared the state backing the whole picker before the resulting preview was even confirmed — cancelling that preview left a list that looked interactive but did nothing

**Dashboard/History layout overflow**
- Progress tiles and History day-summary rows switched from cramped single-row layouts to proper 2-column grids after longer text (added target comparisons, percentage figures) no longer fit

**History: no target comparison**
- Added actual/target for every macro on every day, using that day's own mode-aware ceiling — not previously visible at all, only raw totals

## Refactoring

- `updateDashboard`: 413 → 263 lines (4 self-contained blocks extracted, animation logic deduplicated)
- `renderTrends`: 563 → 477 lines (gap-detection extracted, two canvas helpers hoisted out of per-render redefinition, one genuinely dead function removed)
- `processMessage`: 603 → 543 lines (6 keyword-query handlers extracted to named functions)
- Deliberately did not touch the rollover logic, AI-parsing core, or library-matching core during any of the above — extracted only what was clearly safe and self-contained, left the delicate/central logic exactly as it was

## Documentation

- User guide updated with all of the above — two new sections (Dashboard intelligence, Smarter logging), Reports section extended, Demo Mode note added to Setup
- README and this changelog brought current
- Fixed a genuine pre-existing bug in the patient guide (a missing closing `</div>` on the opening-letter container, present since whenever that section was first written) while checking documentation more broadly

---

## New Features

**Library-aware meal suggestions ("📚 From my library")**
- Proposes real combinations of saved library items and Recipes (with proper per-serving math) against today's actual remaining macros — never invents values, only ever uses locked/stored data
- Shows each item's real portion size, not just names
- One-tap logging directly from the suggestion card
- Recipe suggestions reuse the exact same servings-scaling formula as the Recipe Builder itself

**Ingredient substitution flow**
- If a described food doesn't exactly match your library (e.g. wrong brand), offers real alternatives from what you actually have instead of silently falling through to a fresh AI guess
- Works both when no match is found at all, and when you explicitly decline a suggested match
- "Save as new item" option added to the duplicate-comparison screen, for when comparison reveals two genuinely different products rather than a real duplicate

**Ketosis streak milestones**
- One-time celebration messages at 7/14/30/50/100/200/365 consecutive days, shown as both a chat message and a toast (visible regardless of active tab)

**Dashboard & Library section reordering**
- Every section on the Today dashboard (Weight, Day Mode, Ketosis, Macros, Remaining, Macro Ratio, Goal Check, Steps, Activity, Water, Log, Guides & Docs) can be reordered via ▲▼ buttons
- Recipes vs Food Library sections in the Library tab reorderable the same way
- Reports, Manage, and Import tabs also fully reorderable — built as one generic, self-discovering system rather than hand-wiring dozens of sections individually

**Demo mode overhaul**
- "Try a demo first" now seeds realistic sample data across Library, Recipes, Routines, and Strength Training history — previously these sections were completely empty in demo mode, hiding most of what the app actually does
- Built via safe read/write redirection rather than temporarily overwriting real user data

**Library-only ingredient saving**
- New "📚 Just add to library (haven't eaten this)" option when reading a label, for cataloging an ingredient without logging it as eaten today

## Nutrition Logging Accuracy

**Four new sanity checks added to the existing meat-carbs and pure-fat plausibility checks:**
- Atwater kcal-consistency (a food's stated calories must roughly match protein×4 + carbs×4 + fat×9), with an explicit exception for alcohol
- Implausibly low carbs on fruit-named items (the inverse of the meat-carbs check)
- Implausible portion size (under 1g or over 2000g)
- Macro-mass plausibility — protein + fat + carbs in grams cannot physically exceed the food's own stated weight

**Fuzzy-match accuracy (library duplicate detection and substitution)**
- Brand names (Asda, Tesco, Sainsbury's, Lidl, etc.) now correctly disqualify a match when they genuinely differ between query and candidate — previously "double cream is Asda" and "double cream is Lidl" scored identically
- Meat/protein type (chicken vs beef vs pork etc.) now works the same way — previously a single shared generic word like "mince" could match two completely different meats
- Short 2-word queries now require both words to match, not just one — closes the gap where a single generic shared word inflated the match score

**Meal-photo reasoning text**
- AI no longer states its own rough sanity-check total in the message field — previously this could show a different number from the actual, more carefully-calculated logged total, creating a confusing self-contradiction

**Long-meal parsing safety net**
- A named item with every macro at zero is now excluded rather than silently logged — this pattern almost never represents a real food and more likely indicates a parsing failure somewhere in the AI response chain

**Today's summary — fixed missing fat**
- The "show today summary" conversational response was missing fat entirely from its output; now included alongside calories, protein, and carbs

## Data Safety

- "Export All Data" now includes recipes and routines in the JSON backup — previously silently missing
- Corrected misleading "downloads one zip" wording to accurately describe the several separate files actually produced
- Recipe deletion now requires confirmation — previously deleted instantly with no warning

## UX & Organization

- Settings grouped into clear categories (Your Targets, Data & Devices, App Info), with debug/diagnostic tools (Body Comp Debug, Rollover Debug Log) visually and functionally separated from everyday settings via a distinct "⚠ Advanced" warning box
- Recipes vs Meals naming confusion addressed with cross-referencing subtitles in each section, rather than a rename
- Fixed a focus-destroying bug where the reorder system's own render logic was silently kicking users out of text inputs (search box, Daily Steps, custom water amount) on every keystroke

## Donation / Fundraising Page

- Story, cover photo, and donation copy finalized for the JustGiving crowdfunding page and app-linked story page
- Subsequently removed personal fundraising link and photo from the app entirely per decision to direct support toward charity rather than personal fundraising

## Known Outstanding Items
*(See the Phase 15 entry at the top of this file for the current list — the items below were resolved or carried forward there during this documentation pass, rather than duplicated in two places.)*

# MaxedHealth Changelog

## v3.10.39 — Phase 9 (6 Jul 2026)
- **Added:** Goal change (Lose/Maintain/Gain) now automatically appends a timestamped entry to Weight Phase History. No manual entry needed except for historical backdating.

## v3.10.38 — Phase 9 (6 Jul 2026)
- **Added:** ⭐ Full Summary — dedicated one-tap button in Ask AI generating a comprehensive 9-section health analysis (nutrition, weight phases, ketosis quality, sleep, HRV, activity, best periods, areas to improve, protocol verdict). Phase-aware, condition-specific, nil days excluded.
- **Fixed:** Ask AI section title updated with ⭐ star status indicator.

## v3.10.37 — Phase 9 (6 Jul 2026)
- **Added:** Suggested Targets calculator in Settings → Profile. Calculates personalised TDEE (Mifflin-St Jeor × activity multiplier from real avg step count), phase-adjusted calories, protein (1.8g/kg GBM/Epilepsy, 1.6g/kg otherwise), and fat to fill remaining calories. Condition overlay checks ketogenic ratio for GBM/Epilepsy. "Apply these targets →" button applies in one tap. Recalculates when Settings opens or weight updates.

## v3.10.36 — Phase 9 (6 Jul 2026)
- **Added:** Weight Phase History field in Settings. Log intentional weight phases (loss/maintain/gain) with ISO dates, one per line. Used by all AI reports to correctly interpret weight trends — deliberate loss is never flagged as a concern.
- **Fixed:** `savePhaseHistory()` now calls `renderSuggestedTargets()` after saving.

## v3.10.35 — Phase 9 (6 Jul 2026)
- **Fixed:** Nil nutrition days (<100 kcal) now filtered from Ask AI raw data table, Monthly Summary calculations, and `buildPatientContext`. Gap days reported as "tracking gaps, not zero intake" in AI context.

## v3.10.34 — Phase 9 (6 Jul 2026)
- **Fixed:** Report streak now uses `calcKetosisStreak()` which includes today's logged data. Previously the report showed 0 streak even when today was compliant because today's log wasn't included in the history array.
- **Fixed:** Nil nutrition days excluded from protein misses, fat misses and best carbs calculations in report summary.

## v3.10.33 — Phase 9 (6 Jul 2026)
- **Fixed:** JS syntax error — `const trackedCarbs` declaration placed inside a chained expression, breaking all JavaScript. Node syntax check now run on every build before deploy.

## v3.10.32 — Phase 9 (5–6 Jul 2026)
- **Fixed:** File header comment corrected from stale "v2.1.9 Phase 7" to "v3.10.32 Phase 9". The comment was misleading but the file was always Phase 9.
- **Added:** Offline manual entry fallback — when AI is unreachable (flight mode, no network), a manual kcal/protein/fat/carbs form appears automatically instead of an error.
- **Added:** Weight carry-forward — dashboard shows last known weight when today has no reading, labelled "last known". Never writes to data.
- **Fixed:** Watchdog (`mh_watchdog.sh`) was starting server.py from wrong directory, causing `combined_exists: false`. Fixed `cd` path from `app/maxhealth` to `app`.

## v3.10.31 — Phase 9 (5 Jul 2026)
- **Fixed:** Tesco Double Cream fat=0 bug. Three-layer fix: (1) label-locked values (467kcal/50.5g F/1.5g P/1.6g C per 100g), (2) FAT_FLOOR_DB updated with label-confirmed 50.5g, added lamb/pork/single cream, (3) high-kcal backstop — any item >200kcal with 0g fat has fat back-calculated from `(kcal - protein×4 - carbs×4) ÷ 9`.
- **Fixed:** AI fat prompt updated with label-confirmed Tesco double cream values and explicit rule: never return 0g fat for cream/oil/dairy/nuts/eggs.

## v3.10.30 — Phase 9 (5 Jul 2026)
- **Fixed:** Report summary stats (best carbs, protein misses, fat misses) now exclude days with <100 kcal logged, preventing untracked days from skewing statistics.

## v3.10.29 — Phase 9 (2 Jul 2026)
- **Added:** Inline edit (✏) per component row in meal preview. Tap to edit name and gram amount; macros recalculate live from original per-100g base values. Save updates the preview; Cancel reverts.

## v3.10.28 — Phase 9 (2 Jul 2026)
- **Fixed:** story.html links in app used absolute GitHub Pages URL — now works correctly from both localhost and GitHub Pages.

## v3.10.27 — Phase 9 (2 Jul 2026)
- **Fixed:** story.html link path was `docs/story.html` (non-existent subfolder). Corrected to `story.html`.
- **Fixed:** History render — log entries whose description is a mode word ("standard", "holiday", "occasion") now filtered from display. These ghost entries were created by an old rollover bug.
- **Added:** HOL/OCC badge next to date in history header for holiday/occasion days.

## v3.10.26 — Phase 9 (2 Jul 2026)
- **Fixed:** Ghost mode-word log entries filtered from history display.
- **Added:** Day mode badge (HOL/OCC) in history header.

## v3.10.25 — Phase 9 (5 Jul 2026)
- **Fixed:** Carb zone gaps — dropdown labels now use contiguous ceiling values (≤20g / ≤50g / ≤100g / ≤150g). No gaps between zones.
- **Updated:** `CONDITION_META` protocol labels and carb ceilings hint text to match.

## v3.10.24 — Phase 9 (5 Jul 2026)
- **Fixed:** `carer.html` — title and all brand references corrected to "MaxedHealth". Hardcoded carb ceilings replaced with `data.ceilings` from payload. `generateCarerLink()` now embeds actual ceiling values from localStorage.

## v3.10.23 — Phase 9 (5 Jul 2026)
- **Added:** Condition/Protocol dropdown in Settings → Profile (GBM, Epilepsy, Strict Ketosis, Type 1 Diabetes, Type 2 Diabetes, General Health). All AI reports now adapt framing, evidence categorisation and thresholds to the user's condition.
- **Added:** `CONDITION_META` table with per-condition protocol label, evidence note and report framing.
- **Fixed:** `buildPatientContext` and `patientContextBlock` were hardcoded to GBM gaining phase. Now reads `mh_condition` and `mh_goal`.

## v3.10.22 — Phase 9 (5 Jul 2026)
- **Fixed:** Meal/Label toggle was hardcoded to Label as the active state in HTML despite JS defaulting to Meal.

## v3.10.21 — Phase 9 (4 Jul 2026)
- **Fixed:** Step 0 photo classification prompt was too broad. Tightened to binary yes/no: "does this photo show a printed nutrition panel with actual numbers?" Food on a plate is always MEAL PATH.

## v3.10.20 — Phase 9 (2 Jul 2026)
- **Added:** Delete button (✕) per component row in multi-item meal preview.
- **Added:** Step 0 photo classification — AI classifies photo as label or meal before any other reasoning fires.

## v3.10.19 — Phase 9 (2 Jul 2026)
- **Fixed:** When AI asks a clarification question about an ambiguous photo item, the next user reply is now correctly treated as the answer. Stored as `window._pendingClarification`.
- **Fixed:** Sauce double-counting — when a protein is logged "in sauce/curry", sauce is no longer also added as a separate line item.

## v3.10.18 — Phase 9 (2 Jul 2026)
- **Added:** Termux:Boot boot survival — `start-watchdog.sh` runs `termux-wake-lock` and immediately launches `mh_watchdog.sh` on boot.
- **Fixed:** GitHub Pages → localhost auto-redirect blocked by Chrome LNA policy. Removed dead WebSocket probe. Replaced with one-time toast pointing to localhost:5757 shortcut.
- **Fixed:** setup.sh (v3.2) now auto-installs `termux-api`, detects Termux:Boot/API, prompts only when missing.
- **Added:** `buildPatientContext` + `patientContextBlock` — all three report types receive full patient context.
- **Added:** Meal photo ambiguity rule — flags uncertain items and asks before logging.

## v3.10.17 — Phase 9 (27 Jun 2026)
- **Fixed:** Meal photo prompt — removed directional bias. Added Step 4 plate-weight sanity check.

## v3.10.16 — Phase 9 (27 Jun 2026)
- **Added:** `showLocalhostHint()`, `maybeShowHomeScreenTip()`, `offerLocalSwitchIfAvailable()` for post-LNA localhost shortcut guidance.

## v3.10.15 — Phase 9 (27 Jun 2026)
- **Fixed:** `amazfit.py` now uses `pyzipper.AESZipFile` for AES-encrypted Zepp exports.
- **Added:** `AMAZFIT_EXCLUSIVE` fields always overwrite on re-sync. `fix_amazfit_steps.py` one-off retroactive correction script.

## v3.10.14 — Phase 9 (26 Jun 2026)
- **Added:** Post-onboarding local server switch banner.

## v3.10.13 — Phase 9 (26 Jun 2026)
- **Fixed:** GitHub Pages → localhost redirect (first pass). setup.sh v3.2 Termux:Boot/API auto-detection.

- **Fixed:** GitHub Pages → localhost auto-redirect no longer works due to Chrome's
  Local Network Access (LNA) policy (enforced from Chrome ~142–149), which blocks
  cross-origin fetch/WebSocket requests from public HTTPS pages to localhost.
  Removed the now-dead `tryLocalhostRedirect()` WebSocket probe and the
  `checkServer()` auto-redirect; replaced with a one-time toast pointing users to
  their localhost:5757 shortcut instead.
- **Added:** setup.sh (v3.2) now auto-installs `termux-api`, detects whether
  Termux:Boot and Termux:API are already installed, and prompts for the one-time
  manual install only when missing (links open directly). New boot script
  (`start-watchdog.sh`) holds a wake-lock and launches the watchdog immediately
  on boot, alongside the existing cron-based boot script, to prevent Doze
  suspending background checks overnight.
- **Action required (existing installs):** re-pin your home screen shortcut to
  `http://localhost:5757` directly — the old shortcut pointing at the GitHub
  Pages URL will no longer auto-jump to local mode.

## v3.4.0 — Phase 9 (15 Jun 2026)
- Custom themed modals replace all browser confirm/alert/prompt dialogs
- Styled with app design system — dark/light theme aware, danger styling for deletions

## v3.3.9 — Phase 9 (15 Jun 2026)
- All activities deletable including Walking and Resistance
- Confirm dialog before deletion
- Activity types persist permanently — only duration/enabled clears at midnight

## v3.3.8 — Phase 9 (15 Jun 2026)
- Rollover guard prevents ghost duplicate lines in master.csv
- Each date can only roll over once — flag stored in localStorage

## v3.3.7 — Phase 9 (15 Jun 2026)
- Midnight rollover rebuilds full notes from occasion tags + activity state
- Chemotherapy, resistance bands etc now correctly written to master.csv

## v3.3.6 — Phase 9 (14 Jun 2026)
- Rollover date captured before state.lastDate changes — correct date in master.csv
- Water progress bar uses adjusted target (base + exercise)

## v3.3.5 — Phase 9 (14 Jun 2026)
- Duration input uses onchange/onblur — no more focus loss while typing
- dash-scroll overflow fix

## v3.3.4 — Phase 9 (14 Jun 2026)
- Activity row two-line layout — name+kcal on top, duration+effort below
- No more horizontal overflow on small screens

## v3.3.3 — Phase 9 (14 Jun 2026)
- Resistance bands → Resistance (shorter label)
- dash-scroll min-height fix

## v3.3.2 — Phase 9 (14 Jun 2026)
- overflow:hidden on views, subviews and app wrapper (bleeding fix attempt)

## v3.3.1 — Phase 9 (14 Jun 2026)
- Custom activity delete button fixed — uses index >= 2 check

## v3.3.0 — Phase 9 (14 Jun 2026)
- Smart emoji for custom exercises (🏊 swimming, 🚴 cycling, 🏃 running etc)
- Custom activity delete button fixed using custom_ ID prefix

## v3.2.9 — Phase 9 (14 Jun 2026)
- Descriptive effort labels per activity type
- Walking: Easy (<2mph) / Moderate (3–4mph) / Hard (4–5mph+)
- Resistance: Easy — light / Moderate — working hard / Hard — near max

## v3.2.8 — Phase 9 (14 Jun 2026)
### Added
- All macro targets adjust dynamically with exercise:
  - Calories — MET × weight × duration
  - Protein — +15g on resistance days
  - Water — +500ml per hour of activity
  - Carbs — stays fixed (therapeutic ceiling unchanged)
- Activity summary auto-saves to notes/history (e.g. "76min Walking, 45min Resistance")
- History shows exercise minutes as separate 🏃 line in accent colour
- Steps removed from Remaining Today (wearable is authoritative)

## v3.2.7 — Phase 9 (14 Jun 2026)
- GBM summary tokens 6000, concise prompt instruction

## v3.2.6 — Phase 9 (14 Jun 2026)
- Fixed wrong model name across all 15 AI calls (claude-sonnet-4-20250514 → claude-sonnet-4-6)
- This was breaking all AI features including meal logging

## v3.2.5 — Phase 9 (14 Jun 2026)
- GBM summary better error reporting (shows actual API error)

## v3.2.4 — Phase 9 (14 Jun 2026)
- Calorie tile updates dynamically when activities ticked
- Remaining calories recalculates against adjusted target

## v3.2.3 — Phase 9 (13 Jun 2026)
- Daily carb target removed — superseded by Carb Ceilings
- Carb Ceilings section has reference ranges in description
- saveCarbCeilings syncs mh_target_carbs for backwards compatibility

## v3.2.2 — Phase 9 (13 Jun 2026)
- GBM carb adherence fixed (getTargets().standard not getTargets())
- updateGBMStats fixed same way

## v3.2.1 — Phase 9 (13 Jun 2026)
- GBM summary tokens increased 900→4000

## v3.2.0 — Phase 9 (12 Jun 2026)
### Fixed
- Phase banner removed from dashboard
- Protein tile reads from settings (165g), updates dynamically
- Activity card moved just above water section
- Occasion tags preserved when switching to Standard
- History tag × delete fixed — uses data-tag attribute, deletes only tapped tag
- Carer link generates self-contained HTML blob (no missing carer.html)
- Carb ceilings set at onboarding (GBM: 50/75/100g, T2D: 100/150/200g)

## v3.1.9 — Phase 9 (12 Jun 2026)
### Added
- 🏃 Activity card — permanent on dashboard, any day mode
- Walking + Resistance defaults with duration and effort (Easy/Moderate/Hard)
- MET-based calorie calculation (MET × weight × hours)
- + Add exercise for custom activities with smart emoji detection
- Notes/Tags column in Reports query builder with text search
- Occasion tags cleaned — removed Walking/Resistance/Exercise/Birthday/Rest day
  (these moved to activity card)

## v3.1.8 — Phase 9 (11 Jun 2026)
- Steps field visible in Remaining Today
- Occasion button stays highlighted after selecting tags (dayMode sync fix)

## v3.1.7 — Phase 9 (11 Jun 2026)
- Steps labelled as informational — wearable takes precedence
- Walking tag confirmed present in occasion picker

## v3.1.6 — Phase 9 (11 Jun 2026)
- Steps moved to Remaining Today section — visible on any day mode

## v3.1.5 — Phase 9 (12 Jun 2026)
- Occasion button stays highlighted (updateDashboard syncs button state)
- Activity calorie nudge — ⚡ banner shows extra kcal from exercise tags
- Steps field in occasion picker

## v3.1.4 — Phase 9 (11 Jun 2026)
- 😴 Rest day added to occasion tags

## v3.1.3 — Phase 9 (12 Jun 2026)
- Occasion tags write correctly to master.csv
- Legacy values filtered, real tags pass through
- EOD, midnight rollover, sync all, backup all fixed

## v3.1.2 — Phase 9 (11 Jun 2026)
- Saved query card name now visible (accent colour, fallback text)

## v3.1.1 — Phase 9 (11 Jun 2026)
- Saved query card layout fixed — single row, ellipsis on long names

## v3.1.0 — Phase 9 milestone (11 Jun 2026)
- Removable tag pills in history edit — × button per tag
- Docs updated

## v3.0.9 — Phase 9 (11 Jun 2026)
### Added
- 🎤 Voice input — microphone button, Web Speech API
- 📷 Recently scanned — last 10 barcode items for quick re-log
- 📋 Oncology Team View — clinical PDF/text report (30/14/90/7 day periods)
- Custom occasion tag Add button fixed (settings-input class)

## v3.0.8 — Phase 9 (11 Jun 2026)
- Carb ceilings editable per day mode (Standard/Occasion/Holiday)
- Saved to localStorage, used in all adherence calculations

## v3.0.7 — Phase 9 (11 Jun 2026)
- Dark/Light/Auto theme fixed — body attribute, separate from visual theme
- Light theme correctly overrides all colour variables

## v3.0.6 — Phase 9 (11 Jun 2026)
- Weekly summary print — portrait A4, CSS variables resolved for PDF

## v3.0.5 — Phase 9 (11 Jun 2026)
- Dark/Light/Auto theme toggle in Settings → Customise → Appearance
- Weekly summary try/catch

## v3.0.4 — Phase 9 (11 Jun 2026)
### Added
- 📊 Weekly Summary export — day-by-day, print/copy
- Chemo days highlighted purple, treatment days called out

## v3.0.3 — Phase 9 (11 Jun 2026)
- Treatment Analysis in Reports — auto-detects chemo/treatment tags
- Compares calories, protein, fat, carbs on treatment vs standard days

## v3.0.2 — Phase 9 (11 Jun 2026)
- Long-press library card for instant log (600ms, vibrate)

## v3.0.1 — Phase 9 (11 Jun 2026)
- Long-press rebuilt — index from onclick, prevents browser context menu

## v3.0.0 — Phase 9 milestone (11 Jun 2026)
- Legacy notes filtered from tag display
- History shows only real occasion tags

## v2.9.x — Phase 8 (11 Jun 2026)
- Occasion picker multi-tag system
- Ketosis streak counter
- Weight trend prediction
- Swipe left to delete log entries
- Long-press library for instant log
- Save changes closes form
- GBM tile text cutoff fixed

## v2.8.x — Phase 8 (11 Jun 2026)
- Portion badge (↑200%/↓50%) on log entries
- Fat in history edit
- Midnight rollover fix
- History layout, weight card overflow

## v2.7.x — Phase 8 (10–11 Jun 2026)
- Recipe ingredient live scaling
- A-Z library nav, category filter
- Meal ingredients in library view
- 10+ item lists fixed

## v2.6.x — Phase 8 (10 Jun 2026)
- Library split Meals/Ingredients
- Inline amount scaler on LOG
- Fat in running totals

## v2.0.0 — Phase 6 (29 May 2026)
- 4-tab navigation, fat tracking, supplements
- Recipe builder, barcode scanner, missed day flow

## v1.9.0 — Phase 5 (late May 2026)
- Editable correction grid, long meal parallel requests

## v1.0.0 — Initial build (May 2026)
- Dashboard, AI meal logging, Cloudflare Worker proxy
- Python pipeline (Withings, RingConn, Amazfit)
