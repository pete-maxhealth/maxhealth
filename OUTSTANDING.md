# Outstanding work (kept by Max; tick and delete as cleared). Last updated 4 Dec 2026.

## Current list (4 Dec 2026, supersedes the older notes below where they clash)
### Needs Pete
- [x] Own backup to-dos: ALL DONE 5 Dec (Pete: checklist blanks, two keystore copies, Jill's phone backup). Earlier detail: (ACCOUNTS_CHECKLIST.md blanks DONE by Pete 5 Dec) confirm two keystore copies, Jill's phone backup if wanted. DONE 5 Dec 00:36 (Pete): phone_backup.sh run, KV export of both namespaces (6 and 34 keys, 0 failures), Cloudflare token deleted, Termux token cleared, files copied to laptop/offline. Kit copy also on Drive. Tally export is by hand.
- [x] 4 Dec: channel address confirmed by Pete: https://www.youtube.com/@petespence8577 (set in MH_YT_CHANNEL, ships with the next release; nothing reads it yet, the channel icon is still to build). Google Play check DONE 5 Dec: the Health apps policy page has no rule against links to a YouTube channel or videos; it does require a public privacy-policy link (in Play Console and in the app), a store description saying the app is not a medical device and does not diagnose, treat, cure or prevent any condition, and a reminder to consult a healthcare professional. Worth confirming the Play listing text has these (Pete, when he does the listing).
### Max, in progress or next
- [x] 4 Dec: v3.10.1598 recipe variation wording + guide released; copyright claim sorted by Pete; Insights playlist confirmed; cook-for-4 beat covered by the Plan my week clip; Restore and Health Connect clips voiced and published.
- [x] 4 Dec: recipe variation, Language packs and Sold at clips published (public).
- [x] Try it first: 12 tiles have entries; demo links on Statistics, Carer/clinician, Health Connect, Steps, Tableware, Language, Recipes (v3.10.1603-1606); channel link added (v3.10.1605). Dropped: Settings search entry (Try it first is a box inside '?' helps, not a tile). Left video-only: xfer, impqr, xfercode (pop-up sheets), nutrientcover (built screen). Guide sections for the video-only tiles still optional.
- [x] 4 Dec evening: shop_other_phone (nsiDQzUSZIA, Your kitchen), breakfast_tags (VtYcotOjV7w, Logging your food), digest (C79jy2aBk3w, Insights) published public; digest id in MH_TRY_IT (v3.10.1601).
- [x] 4 Dec: v3.10.1599 (3rd photo label) and v3.10.1600 (Try it first translations) released.
- [ ] Clips still to decide/build: voice multi-item logging (checked 4 Dec: the app takes items one at a time or in one sentence and the existing clip already says 'say each item, then done'; no new clip needed), planned-meal reminder (ANSWERED 5 Dec: the app already has the Meal plan card with 'Trust my plan: log it automatically at the time'; no notification exists. Pete chose: in-app reminders free, background push Premium only if people ask. Entry 'reminders' added to roadmap.json, exploring, not public. Max still to check whether the existing Meal plan clip mentions Trust my plan, and add it to the narration if not), chains 1-8 (DEFINED 5 Dec by Pete: eight processes strung together from various parts of the app, each feeding the next, with example outputs; Max to propose the eight for Pete's approval before building). Covered already, dropped: two-person recipe export/import (travels via the Phone to phone clips), FIT import (the GPS workout file clip).
- [ ] 5 Dec, Pete: SALES PITCH. Two strands from one set of footage. Strand 1: eight chains as free-only Shorts (1 Idea to plate, 2 Receipt to nutrition, 3 Photo to Trends, 4 Voice to insight, 5 Watch to Today, 6 Cook once eat twice, 7 A week to a conversation, 8 Safe in your pocket); pilot chain 1 first, show Pete, then the rest. Strand 2: flagship split screen, Persona A free vs Persona B Premium, same eight chains, with a free-vs-Premium comparison table (works / preview / planned) written first for Pete to correct. Pete's rulings: wearable sync is REAL (3 devices live, 4th tested with false data; watches, phones, rings, scales) so promote it as working; self-checks = mock-up plus explanation; a persona temporarily bumped to a Premium licence is fine for sample data; caption 'Premium preview, coming soon' only for what is not built (AI week plan, AI digest, AI safety net, monthly report, carer link, Keep in step, automatic backup to a new phone). LENGTH (Pete 5 Dec): no length caps; every chain and concept animation runs as long as it needs (backup AND recovery, both directions, in full). Shorts run up to 3 minutes; anything longer is a normal 16:9 video. Pete's answers 5 Dec: iPhone = manual CSV for wearables, no barcode scan, but QR and code transfer expected to work both ways (iPhone QR receive UNTESTED on a real iPhone, works_on.py says reading needs Chrome; code transfer needs no camera); show a 'counted once, never double booked' proof (before/after totals) in the pitch; AI allowance shown with a '?' giving the live figures from the config (worker: starter 60 then 5 a day, Premium 15 a day, own key unlimited) with Pete's note that he absorbs the cost, so a figure that is generous, and a key mitigates it. Needs a small public read-only limits endpoint in worker.js (Pete deploys) with built-in fallback figures. Still to confirm before it is shown as fact: that a licence really gives a bigger AI allowance than the free starter one.
- [x] 4 Dec: channel trailer checked (flagship id is D1fopFiKPcs, not RLXgY6jHeEY: that id in older notes is wrong); flagship description now links the full tour and the playlists page. 4 Dec: pinned comments added on the six clips from 4 Dec (shop_other_phone, breakfast_tags, digest, sold_at, language_packs, recipe_variation). Full tour (kCDiuV5xnHU) also pinned 4 Dec (it had none). The ~60 older Shorts: not checked one by one; Pete to say if he wants a pinned comment on every one. Playlist counts checked 4 Dec 21:45 (public): Insights 10, Move and body 26, Your data 7, Health and sharing 3, Recipes and cooking 6, Logging your food 18, Full walkthrough 2, Make it yours 5, Your health data 3, Your kitchen 13, Start here 9. No 'What's new' playlist exists on the channel (older notes list one): create it only if Pete wants it.
- [ ] Switch device (Premium): last in the queue. 5 Dec: read-only audit done (SWITCH_DEVICE_AUDIT.md): nothing has an edited-time or durable deletion record yet, and daily log entries have no id at all. Step 1 DONE v3.10.1607 (helpers mhSyncStamp/mhTomb*/mhSyncLegacyId, unused, test p623). Step 2 REVISED (Max, 5 Dec): do NOT write ids into saved data yet (every device would change its backups with nothing using them). Instead derive ids on read (same idea as mhSyncLegacyId) and only stamp on create/edit once the merge engine exists. Needs Pete's say only if he wants it otherwise.
- [x] v3.10.1617 (5 Dec): Premium wording done with Pete (card, preview, 8 languages, p132). Closed by Pete: Extended fast rename, non-nutritional picker skip, DR credentials. Recipe-builder usual pills: Library and Log tab done, builder left unless Pete asks. 'From Zepp' label dropped. Fill everything help '?' and playlist: my call, still to do.
- [x] 4 Dec: six clips published (usual portions, move deep-dive, more insights, help and macros, settings records, settings setup); v3.10.1595-1597 released; restore_backup and health_connect built (unvoiced).

## Older notes (26 Nov, partly stale)

## Videos to upload (need the laptop or Pete dragging files in)
- [x] Tour v8 titled, described and in quick tours; old v6 duplicate set Private (26 Nov, Max via Studio).
- [x] Logging by voice clip (Doris + male narrator) titled, described, in Logging your food; older "Log a meal by voice" set Private (26 Nov).
- [x] Workouts v2, Two photos v2, Compare Foods v2 published 26 Nov with their old versions set Private (Max via Studio, Pete dragged the files in).
- Files for the three clips are already in Pete's laptop Videos folder (workouts_v2, two_photos_v2, compare_foods_v2). The browser file picker cannot be driven from here: Pete drags them into Studio, then Max sets titles, descriptions, playlists.
- Playlist check: the three new clips went into Move and body / Logging your food / Insights; confirm each playlist shows them once.

## Videos: all 49 clips uploaded by Pete (28 Nov 2026 13:42) as drafts; ALL 49 PUBLISHED with titles/descriptions (28 Nov); 59 old versions deleted at Pete's OK (replaced Shorts + old private PC clip). Still to do: channel trailer (old flagship D1fopFiKPcs was deleted: set the new 'One walk, three answers' as trailer), playlists, tour floors, pinned comments; 20-min tour private, 70-min tour private and 3:07 Stats private left in place
- 17 new clips (33-49, /home/claude/voice/final6, Gemini voices + music, ~1 min each) sent to Pete: build_recipe recipe_ideas meal_plan daily_habits ketosis_carbs coach_summary verify_foods settings_topics make_it_yours data_tour day_alex day_doris day_john day_raj insights_tour reports_share health_setup. Next: Pete reviews; then Max uploads them as drafts in Studio (titles/descriptions "... | MaxedHealth"), adds tour floors, playlists, pinned comments, and sets replaced old videos Private.
- Not made: Bill's "A day with" (PEMFit-branded persona, partner branding not agreed), read aloud, offline logging, weather, Which device wins, What is coming, What shall I eat (covered in part by the clips above).

## Videos to adjust
- Compare Metrics narration should mention line / bar / point styles (new voice files, made on Pete's phone).
- Vary chart styles in other clips that show Compare Metrics.
- [x] Re-voice (1 Dec): 15 clips re-voiced and live, old deleted; use_up is built (1 Dec, 6 Iapetus lines); still needs music + upload + Your kitchen playlist. Playlist placement is a guess, see VIDEO_QUEUE.md.
- Check other clips for the Doris/narrator voice mix-up.

## Old videos to update
- Read-only audit of the channel and playlists first.
- Still Alba-voiced and private: the 1:10 (70-minute) full tour and the 3:07 Stats video; the PC clip is being replaced (new male-voice version built, upload next).

## Week plan sources: built (v3.10.1515); left over
- Choose individual shops for the shopping-list source; day type per day; roles stored per library ingredient (salad base/extra list needs Pete's OK); weight goal is not part of getTargets(); video floor + clip (male narrator). Details in BACKLOG.md.

## To locate / test on a real phone
- Two photos button at the top of food search (long Recently used list); Add 2nd photo in Log chat.
- Plan my week: the three chips (cupboards / + shopping list / swap), Another idea, Day before/after, and the re-fit after changing a target.
- Compare Metrics: compact header, up/down arrows.
- Workouts analysis: re-import the real walk from its original file (needs the new track data).

## Previous work to assess / later
- (Calendar workout dots shipped v3.10.1526.) (Weekly workouts Trends card shipped v3.10.1525; still to do: video floor + clip, light-theme/phone look.)
- Translations: checked 26 Nov: every translatable Workouts string and the Workouts "?" are in all eight packs. Saved-prompt names/texts stay English on purpose (their text is what routes to the AI and to commands). Open: Reports block and History line wording once the demo shows them.
- Parked: near-match hint, RingConn backfill, launcher stays 14 days.
- FIT parsing needs `fitdecode` on the server; check data/exercise_files.json is in the server backup; gradle-wrapper.jar missing from launcher zips.

## Older carry-overs
- Play closed test. AI cost decision. iPhone check.

## Video polish standard (Pete, 26 Nov 2026: "varied, professional, polished and spectacular, down to the final details")
Every clip passes this before Pete sees it; tick per clip, not in bulk.
- Variety: different persona, logging route, chart style (line / bar / point), screen and opening from the clips next to it; no two clips in a playlist open the same way.
- Voices: new videos use the male narrator; a few existing ones re-voiced male; Doris (female) only where she speaks to the app; no Alba anywhere; speaking-to-the-app voice sits at 65-70% of the narrator.
- Picture: current app version only (no old menus), light and dark theme chosen on purpose, nothing cropped or under the status bar, no frozen screen while the voice implies action, no typing nutrition values, little typing overall.
- Sound: narration never repeats a line, music under it at a steady quiet level, no clipping, gentle fade in and out, no abrupt ending.
- Content: features that cannot be filmed (barcode, label, photo, AI) are still mentioned; says when a subject has a deeper second demo; evidence labels and "sample data, not medical advice" where relevant.
- Finish: title card and end card in the same style, chapter list, accurate title and description, thumbnail, right playlist, old version Private; played through start to finish once after upload.
- Check method: Max extracts frames at the start, middle and end and every scene change, and measure loudness, before delivery; Pete does the final taste check on a few clips.

## Voice design (Pete, 26 Nov 2026)
- Narrator: Achird (male) on all new videos and a few re-voiced existing ones.
- Person speaking to the app: more than one voice, e.g. Doris (female, Kore/Sulafat/Vindemiatrix family) and at least one other; the narrator voice is never also the speaker in the same clip.
- App / AI reply (read-aloud): the standard computerised device voice, because that is what users get. Made locally with Piper (flat, no expression) for now; ideal later: record the real Android read-aloud on Pete's phone.
- Typical clip with all three: someone adds a recipe item or asks the AI by voice, the app answers in the device voice, the narrator explains.
- Needs the phone for the Gemini voices (narrator and speakers); the device voice does not.

## Voices batch (done 26 Nov 2026)
- 39 male-narrator lines made on the phone and merged. Rebuilt with music: sleep, statistics, workouts, nutrient cover, plan my week, flagship draft (1:56) and the full tour (14:57, tour v9). Files are in the laptop Videos folder (MaxedHealth_*_v3 / _v1 / _draft / tour_v9_malevoice). Waiting for Pete to watch and approve; then upload and set the old versions Private (Alba 1:10 tour, 3:07 Stats, 0:50 PC).
- [x] Flagship v2 "One walk, three answers" (D1fopFiKPcs, https://youtu.be/D1fopFiKPcs; Pete confirmed 4 Dec) Public 26 Nov: first in "Start here", set as the channel trailer (replaced the whiteboard-recipe clip as trailer; it is still on the channel). Leftover "[Deleted video]" placeholders in Start here are cosmetic (viewers do not see them).
- Not decided: whether the flagship should include a canned AI answer (would be sample data, must say so) or only show the saved prompts list.

- [ ] Pete's walk (26 Nov): recorded on Amazfit (Zepp) and RingConn. After it syncs, import both (originals needed for track/analysis); they should merge into one Workouts entry, with Sources differ if more than 5% apart. Check it appears and the route/analysis show.
- [ ] Guided start (v1518): check on the phone: it shows on first open; arrows land on the right tabs; Turn guide off and Settings > Guided start work. Then a video floor + clip.

- [x] Tour v10 (26 Nov, 20:24, 21 chapters, new male voices + music) is Public (ZVscuSujF_A); old tour 8jXuuzS-yG0 and incomplete v9 CgEy4VQcVc0 set Private.
- [x] Five new clips published (26 Nov): workouts yry5-BqAA-Y, nutrient cover cVb9YhwUMlY, plan my week t9cWkwHk3SI, sleep yFJW4meE_Lw, statistics L7Vku7BusKo. Old versions set Private: workouts jgijeDuX7HI, plan 3FRBbPTQY3U, nutrient bCbfJ2rNtB0, statistics FAYWVnpLnok.
- [x] Set Private (26 Nov, Pete said yes): Sleep on the Trends screen TafLF-Xf8FM, 3:07 Stats overview VvIkk4NCCk8, 0:50 PC QU70TQQLviY, old 1:10 full tour Wx-rT0z2pMU. The four stray Shorts drafts were deleted.
- [x] Voice replace batch, tour v11 and 12 new Shorts published, old versions Private (26 Nov).
- [x] YouTube clean-up done 26 Nov (Pete OK): 4 private long tours, 1 draft and 21 private Shorts deleted. Kept private: 70-min full tour, PC clip (0:50), 3:07 Stats, and the Short "Sleep on the Trends screen" (no clear public twin).
- [ ] Guided start clip (23_guided_start.mp4) and Compare foods v2 (04_compare_foods.mp4) built with the new voice lines and music, in /home/claude/voice/final3 and sent in chat; laptop was offline so NOT yet copied to Videos. Tour v12 (Guided start as chapter 1, 21.6 min, 120 MB) is built at /home/claude/voice/clip/tour7/MaxedHealth_tour_whats_new_v12.mp4 with chapters.txt, not yet on the laptop or YouTube. Still to do: copy to laptop, upload tour v12 and both clips to YouTube (replace old Compare foods; Guided start into Start here).
- [ ] PC video v2 (0:58, male voice, music) built and in laptop Videos as MaxedHealth_on_your_pc_v2.mp4: Pete to drag into Studio, then Max titles it, replaces the old private PC clip, playlists. Still to make: a Guided start clip + tour floor.
- [ ] Premium page (30 Nov): GoDaddy Airo publish judged far too expensive (Pete), so DON'T publish it. Free static page built instead: docs/premium.html (logo, Tally + free app buttons), live at https://pete-maxhealth.github.io/maxhealth/docs/premium.html once pushed. Optional: point a pspence.co.uk subdomain at it via GoDaddy DNS CNAME (free). Nothing public links to it yet (no ad links to Premium until live; this is the coming-soon page). Airo draft left unpublished (can ignore).
- [x] 27 Nov: Guided start, Compare foods (as "Compare your foods against any other measure", Insights) and tour v12 (with chapters, quick tours; old v11 set Private) are all Public.
- [ ] Accessibility pass, what is left (2 Dec): pinch-zoom switch (1546), in-app text size and spoken labels for icon buttons (1584, p614) are DONE. Contrast of caption text DONE (1585); light-theme accent/yellow text contrast still needs Pete's design call. Open: clipping at large text, TalkBack check on the phone.
- [x] Confirm on a real phone: zoom chip now fits the screen (v3.10.1538). Confirmed working on Pete's phone 27 Nov.
- [x] 27 Nov: Guided start, Compare foods v2 and tour v12 (+ chapters txt) copied to the laptop Videos folder.
- [ ] Upload those three to YouTube (Pete drags into Studio; Max then sets titles, descriptions, playlists: Compare foods replaces the old one, Guided start goes in Start here, tour v12 uses MaxedHealth_tour_whats_new_v12_chapters.txt for chapters).

## Music spread and multi-voice clips (27 Nov 2026)
- [ ] Music re-mixed with tracks 1-5 in playlist order (no neighbours the same) for 21 of 23 clips: new files in /home/claude/voice/final3 (old set kept in final3_before_music_shuffle). Voice-logging (02) and Two photos (20) keep their old track (no pre-music source). YouTube cannot swap the file of a live video, so each changed clip would be a new upload + old set Private: Pete to say whether it is worth it, or whether to apply it only to future clips (tools/video/finish_clips.py now does this by itself).
- Clips needing more than one voice: only Logging by voice (narrator man, woman speaking to the app, flat device voice for the app's reply). Persona demos with no speech (pep logging, two photos, on your PC, flagship, guided start) need the narrator only. Narrators now: man 9 clips, Kore 5, Vindemiatrix 5, Sulafat 4.
- [x] Six old Alba Shorts (19-20 Nov) set Private 27 Nov.
- [ ] Channel audit (27 Nov, all 110 Shorts read): 74 older Shorts are still Public from 26 Oct to 19 Nov (29 Oct 27, 3 Nov 31, 10-12 Nov 9, 4 Nov 3, 19 Nov 3, 26 Oct 1), all made before the male/Gemini voices and with music only on the 26-27 Nov set; many show the earlier app layout. Needs Pete's rule call (29 Oct curation rule: keep same-feature-different-example, drop repeats and old layouts) before any are set Private.

- [ ] Video re-make queue (27 Nov, Pete: Max decides, flashy, show ALL features): see VIDEO_QUEUE.md. 11 replaced Shorts set Private; 63 older Shorts stay public until re-made in batches A-F. Needs Pete's phone for Gemini narration of each batch.
- [x] Batch A clip 1 (cupboards and stock) published 27 Nov; old 'Your cupboards count themselves' and 'Stock counts down as you log' set Private. Clip 2 c_shopping_list.py scripted and recorded (waiting for its Gemini audio from Pete's phone).
- 28 Nov: batch B clips 29-32 built with Gemini voices + music, in /home/claude/voice/final5 and sent to Pete. Next: Pete approves, then upload to YouTube (Pete or via Studio), publish, set old batch B clips Private (receipt clips, swap ingredient, meal photo plus words, copy meal). Then batch C.

## Fill missing figures (v3.10.1551/1552, 28 Nov)
- [ ] Video 'fill_gaps' (c_fill_gaps.py, male narrator): visuals recorded and checked; needs Pete to run on the phone: `bash ~/mh_autoupdate.sh` then `python3 tools/video/gemini_narration_make.py fill_gaps`, zip and send. Then Max builds with music, Pete reviews, Max uploads.
- [ ] Translations (2 Dec, v3.10.1578): audit screen done in 8 languages. STILL English: the long Settings help paragraphs, toasts, 'Margin of error...', 'Use N as my TDEE', '90 Days'. 1579 did the plural lines. Next: the Settings paragraphs.
- [ ] Phone check: audit screen fill, Library verify badge, toasts on log/shop/import.
- [x] Channel trailer set to the new flagship (28 Nov, done). Playlists done 28 Nov (all new clips added: Start here, Logging your food, Your kitchen, Move and body, Insights, Health and sharing, Your health data, Your data, Make it yours, Recipes and cooking). Still: tour floors, pinned comments; the stale playlist counts on the channel page include deleted videos and will settle by themselves.

## v3.10.1553-1555 (28-30 Nov): one automatic fill (1553 and 1554 live on Pete's phone; 1555 Fill everything built and tested here, patch for Pete to push)
- [ ] Pete to push the patch from Termux, then check on the phone: Library > Auto-Categorize, a card's "category set from" badge, Settings > Fill and check missing nutrient figures (Past days card, Left for you list), Shopping > Check the cupboards count.
- [x] Cupboards: decided with Pete 28 Nov, no list and no question: the Check the cupboards tile is gone (v3.10.1554); uncounted foods are just not counted.
- [ ] Clips re-checked 5 Dec against v3.10.1608 (re-rendered, contact sheets looked at): cupboards, dup_check, stock_move, swap_ingredient, use_up all show the current layouts, no old-version screens (the double image at 22.9 s in use_up is just the cross-fade between screens). fill_gaps was checked earlier. Clips try_it_first (fJz8H02BGno, playlist Start here) and fill_everything (hR0hYJLHxQk, playlist Logging your food; no 'Nutrition and food' playlist exists on the channel, Pete to say if he wants another) UPLOADED by Pete 5 Dec, final titles/descriptions set and pinned comments posted by Max 5 Dec 10:xx. No tile's Try it first box uses either (statsintro already has its own video; the audit modal has no help slot), so no app change.

## Pete's notes and screenshots, 30 Nov 2026 (triaged; tick or remove as cleared)
- [x] v3.10.1556: Save-food warning (Dijon mustard screenshot): button said Delete for "Save anyway?", and "1 tablespoon (15g)" was read as 1 g. Fixed, test p596.
- [x] Audit every other appConfirm(..., true) whose question is not a delete (danger mode defaults its button to "Delete"); give each a label that says what it does. Found so far: only the Save-food warning; stock import already has its own labels. Done v3.10.1565.
- [x] Settings > Manage > About & setup: "Keep it running" text runs off the right edge ("choose Unrestric…") and the page scrolls sideways (screenshots 7:47). Reproduce at 360/390 wide, fix wrapping, add to p586 SCREENS. Done v3.10.1565 (label could not shrink; p586 now opens every Settings help).
- [x] Fibre card still its own card on Today (screenshot 7:59): fold it into the Nutrition information card (consolidation, same as fill-gaps); keep show/hide and reorder on the merged card. Done v3.10.1561 (Nutrients card, nine tiles, own controls).
- [x] Reports > Timing advice / When you eat (two screenshots 8:13): speculative advice should sit with the timing suggestions, above them; all three parts moveable; the whole When you eat block has no move, hide or reorder controls (every card needs them). Done v3.10.1562.
- [x] Saved shopping lists (screenshot 7:51): no preview of a saved list's items and no way to edit its items; only Use, rename pencil and X. Add a preview and item edit. Done v3.10.1563.
- [x] My cupboards: one button to minimise to the compact view (Pete's screenshot 28 Nov 21:39 shows the Shopping > Filtered (76) list with every aisle shut). Close all / Open all exists only inside the aisle list and only when a tab has more than 8 items; add one button on the card header that shuts every section, including Use soon and Filtered.
- [x] White sourdough bread (Needs a category screenshot 28 Nov 16:46): the category pills have no Breakfast (food types only; Breakfast Cereal exists). The old queue is now mostly automatic (1553 would set bread + grain from the database). Decide: add a Breakfast meal-time tag, as the week planner already has Breakfast / Light lunch / Main roles. Done v3.10.1560 (Meal type row, same control as the library form).
- [x] Planned meals: let Pete choose his own meals as well as the suggestions (Plan my week). Done v3.10.1564.
- [x] v3.10.1557: second photo now has Take and Choose buttons (it only opened the camera). 
- [ ] YouTube: 80 Alba videos made private; some playlists do not play in sequence automatically (set playlist order/autoplay in Studio).
- [ ] RingConn sleep debt, their newest paid addition: RingConn's own pages (guide, app-features) do not describe a Sleep Debt feature or its price; need Pete's screenshot of it in their app, or the support centre, before deciding anything.
- [ ] DESIGN (Pete, leave to the very start or very end of a session): one digest of what is right, wrong and could improve, plus one ask-AI chat over everything with a visible prompt; Reports/Trends keep only data too complex for queries; "Explain" and the advice under graphs gathered into generated advice on the multi-metric screen, text changing with what is chosen and restricted so it cannot be abused; fasting and When you eat stay as reports but link into the multi-metric/statistics generator so people can see how it was built and roll their own; fold duplicated adherence boxes behind "?". Needs a design pass and roadmap entry before any build.
- [ ] DESIGN update (1 Dec): roadmap.json entry 'simple-digest' written (status exploring, not public): rule-based summary at the top of Insights with a 'More' link into the multi-metric screen and the existing Deep Dive; every line links to its chart; AI only as optional ask-me chat. Open: dismiss/pin vs app-chosen lines; name 'More'. Needs Pete and his brother to react to a three-layer sketch before any build.
- [x] v3.10.1558: PDFs accepted by the Log bar Choose buttons (pages drawn as photos, up to 3). Still to do for it: clip c_pdf_as_photo.py (tour floor + Logging your food playlist), translations of the new button text, and the other photo pickers (Library label photo, recipe photo) which still take images only (offer the same?).
- [x] My cupboards (Pete confirmed 30 Nov): one Close all button on the card header that shuts every section (Use soon, aisles, Filtered), and the card opens fully closed each time he visits it ("only needs to be open for checking"). Done v3.10.1559.

- [ ] Videos 30 Nov: overview re-made (Gemini male voice, music, Nutrients filled; 102 s, Pete: "excellent"), file /home/claude/voice/final3/overview.mp4 sent to Pete; UPLOADED, public, first in Start here (30 Nov); the old private Alba-era clips (all 32 private Shorts incl. the old 45-second one, plus the 3 min "Stats, trends and reports") were deleted on Pete's word, only the private 70-minute full tour is kept; the re-make list stays in VIDEO_QUEUE.md; add more background tunes and a second male voice at re-voicing, equal exposure each (Pete 30 Nov); recheck playlists for dead entries (scheduled for 1 Dec); decide "A day with Bill" (private, still in Logging your food).
- [x] Start here order done 30 Nov: overview, One walk three answers, Guided start, On your PC.

- [ ] New full tour (25 min, 24 chapters) uploaded 30/11, published, in "full walkthrough" playlist; once public and playing, delete the old private 70-min Alba tour (Wx-rT0z2pMU). Build: /home/claude/voice/clip/tour4/build.py

- [ ] Support email (30 Nov): mhsupport@ and maxedhealth@pspence.co.uk forward to Pete's inbox (GoDaddy Email Forwarding, free). Public contact now mhsupport@ (LICENSE, legal pages). Replying as mhsupport@ NOT set up: domain has DMARC p=reject with GoDaddy-only SPF, Gmail send-as would fail; Brevo and SMTP2GO both want a postal address (Pete declined). Half-made Brevo and SMTP2GO accounts exist, nothing attached (delete if wanted). Still personal: Play Console contact email, workers.dev names carry the Gmail name.

- [x] Playlists (1 Dec): cause was ~65 dead [Deleted video] entries across 8 playlists; all removed in Studio 1 Dec. Start here still has 1 hidden = the copyright-Blocked overview (goes when the new overview replaces it). Recheck public pages tomorrow that Play all works on each.
- [ ] Simple digest RELEASED v3.10.1573 (1 Dec evening): card, Settings switch, note, 8 languages, share item, guide/CHANGELOG/BACKLOG/roadmap all done; gate tests passed. STILL TO DO: ONE short video (a new "floor" in the tour + place in the Insights and reports playlist), a phone check by Pete, and the exercise timeline build. Rollback: branch backup/pre-v3.10.1573.

- [x] 1 Dec evening: new overview (v2, new tune) uploaded by Pete, titled, described, Public, first in Start here (video YXVTvLPu44k). use_up clip is live in Your kitchen.
- [x] 1 Dec: new overview (YXVTvLPu44k) un-blocked after Replace song, Public, first in Start here; Alex and Log by voice also clear; old blocked overview oUhQOb5IOv8 deleted forever. Start here still says "1 unavailable video is hidden": recheck tomorrow.
- [x] 1 Dec: older duplicate Use up clip (wxCGx2THOns) deleted, hmbpsJ6Qw-s kept.
- [x] 5 Dec: Log by voice Short rebuilt (Gemini voices + 9_app_explainer_tech_minimal), uploaded by Pete, copyright check clean, published Public as https://youtube.com/shorts/xxJlsEtTmlc in Logging your food, standard comment pinned, old tZnCfYPD0Wk set Private (kept, not deleted).
- [x] 5 Dec: audited all 76 Shorts and the 3 long videos in Studio (Notices column). Retired-tune claims are gone from "A day with Alex" and all others. ONE notice left: "Keep a second phone's shopping list and cupboards in step with QR codes" (nsiDQzUSZIA, 4 Dec): copyright claim on audio "Positive Pop Motivation Upbeat" by modulesound. No impact on reach or channel, no strike (Studio says so). Optional: remix with a different track (probably 'a_encouraging_motivational_corporate' index 7; mp3 files carry no tags so unconfirmed) and re-upload, or leave. Also: two Shorts have NO description: "A meal photo plus a few words" (1 Dec) and "Copy a meal, or copy History lines to Today" (28 Nov); the older 28 Nov "Log by voice" upload is Private.

## 5 Dec (afternoon)
- [x] Pinned standard comment on every older Short and both long videos: done and spot-checked.
- [x] v3.10.1614: switch a Library item to Non-nutritional (Library edit form, filter, no LOG button). Not done: roadmap.json entry, soap item in demo personas, light-theme check; recipe builder picker still offers non-nutritional items (Pete to say).
- [x] v3.10.1615: Log tab preview of a library food now has usual-portion pills + "Save 40g" (test p628).
- [x] YouTube-logo link on the guide card: @petespence8577 opens Pete's channel (checked 5 Dec).
- [x] v3.10.1616: Settings help translations: only 3 sentences were still missing (the rest were done by earlier releases); added in all 8 languages (test p629). The long AI-privacy paragraph is deliberately left English (Pete's call, 5 Dec).

