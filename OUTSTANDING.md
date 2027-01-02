# Outstanding (tidied 27 Dec 2026)
The short, live list. Everything older is kept word for word in OUTSTANDING_ARCHIVE.md: look there for detail. Tick or remove items here as they are cleared.

## Needs Pete
- [ ] PLAY TESTERS (1 Jan ~18:05): switched Alpha testers from the email list (24, still saved) to Google Group testerbee@googlegroups.com, opened all countries, feedback mhsupport@; SENT FOR REVIEW. NEXT: when Google publishes it, Pete pays $14.99 on TesterBee (form at testerbee.com/dashboard/apps/create). 14 days restarts when the new 12 opt in; re-apply about 16-18 Jan, not 12 Jan. (2 Jan 14:10: Google PUBLISHED the change on 1 Jan; TesterBee form filled, Pete adding icon and paying $14.99.) (2 Jan 14:24: PAID, TesterBee setup finished, awaiting their review; campaign testerbee.com/dashboard/apps/INmA7OrIv6o2XDs1b4kl; check 3 Jan.)
- [ ] Weekly locked backup: tools/weekly_backup.sh built 31 Dec (p853). NEEDS PETE: run --setup on the phone, then choose how the folder MaxedHealthBackups reaches Drive. Keystore and Cloudflare secrets still need their own offline copy.
- [ ] DECIDE BEFORE SELLING: Google Play shows a personal account holder's full address once the account monetises (Play Console Help 13628312). Look at: organisation account with a business address, or selling Premium outside Play (check payments policy first). Also check what a website seller must show. Options worked 31 Dec: (A) Play app free with no purchase links, sell Premium on the web via a merchant of record, licence key unlocks; (B) limited company + organisation Play account. Do NOT answer yes to monetising in Play Console or set up a merchant payments profile until decided.
- [ ] Smart style on every screen (v3.10.1954, 30 Dec): update the phone, choose Settings > Appearance > Smart, send a screenshot of anything still plain.
- DR: offline copy done (28 Dec, Pete), Google Drive copy in MaxHealth/DR281226. Cloudflare KV export done 29 Dec 22:04 on the phone (kv_export/2026-12-29_2204, 4 stores, 0 failures; maxhealth-data empty, as on 17 Dec): keep offline. Still: a restore drill. Next refresh about 28 Jan.
- [ ] Watch notifications (missed from the 28 Dec list): on the phone, turn on the water reminder in Notifications (built v3.10.1738) and see whether it reaches the watch. 29 Dec 21:27: Pete tried it, did not work; find out whether it showed on the phone. 29 Dec 22:08: no watch reminder. Found in code: reminders are only checked 3s after the app opens and every 20 min while it is open, never when closed; water is marked done for the day if already at half goal. v3.10.1936: card says the app must be open, and has a Test water reminder button. 30 Dec: Pete to tap it and check phone then watch. Reminders while closed would need push (decision for Pete). 30 Dec 09:51: test reached the phone (sound, no vibration), not the watch; next: allow the app in the watch app's notification list. Parked for later (Pete).
- [x] 29 Dec: real recipe said to Max on the phone, works (Pete).
- [x] 28 Dec: both Facebook videos with old links moved to counted links (fb-hands-busy, fb-everyday-voice).
- [x] 28 Dec: 12 Facebook reels scheduled by Max, one a day 6pm, 28 Dec to 8 Jan (seen on the Scheduled tab; counted links fb-...).
- [x] Stats key for the link counter: sorted (Pete, 28 Dec).
- [ ] **Play production: refused 29 Dec 16:05** (more testing needed). Keep 12+ testers opted in for 14 more days from 29 Dec, get real tester comments, then re-apply from about 12 Jan.
- [x] 29 Dec: email asking for two more weeks and feedback sent to all testers (Pete).
- [x] Phone checks: named Cook Mode timers, nutrient cover card, Library Auto-Categorize, History Select days: all checked (Pete, 28 Dec).
- [ ] Voice run (tests/voice/VOICE_TEST_SCRIPT.md): 28 Dec, free commands and recipe builder voice passed. Premium: "last week" answer had wrong dates (fixed v3.10.1907, checked accurate on the phone 28 Dec); cloud voice slow to start (v3.10.1908: phone voice steps in after 4 seconds, needs phone check); follow-up missed (mic is closed until Max finishes speaking); Max recipe: he could not get a word in, spoken replies shortened in v3.10.1909, needs phone check.

## Max can do
- [x] Videos for cocktails and practice mode: published by Pete 31 Dec 01:18 (first versions set Private). From now on uploads include "please like and subscribe" in the video, description and pinned comment.
- [ ] Household sharing (approved 31 Dec; leaver keeps a copy, routines later, 10-minute code, sync on open + Sync now). Built hidden in v3.10.1967 (?house=1), server code written, NOT deployed. NEEDS PETE: Cloudflare deploy of licence-worker.js (step by step), then a test with two phones. Before release: translations, ? help, guide, Settings search, demo data, succession, video.
- [x] Approved 30 Dec 21:15 (Pete): (1) join watch and typed exercise from today onwards, with Undo, past days unchanged; (2) cocktails DONE v3.10.1963 (exercise join DONE v3.10.1962); (3) practice mode DONE v3.10.1964; (4) sync groundwork: found already built (v3.10.1607 to 1861), its tests re-run 30 Dec and pass. Cupboards and library removals DONE v3.10.1965 (approved 30 Dec 22:50). Next: pairing and linked devices (not approved; needs decisions).
- [ ] Android 1.0.2 (code 3, icon shortcuts and Share to MaxedHealth) sent for review to the closed test 29 Dec. When approved: update from Play and check both on the phone.
- [ ] Rate on Google Play link: build when the app is live in production.
- [ ] Widget and Health Connect: roadmap only, needs native Android code.
- [x] Premium family licence: every paid key covers 5 devices; licence worker deployed 29 Dec (version 58d113e5, previous 0b62363e) and checked live. `set_max` changes one key. Nothing else to do until Premium sells.
- [ ] Play notifications: 1.0.1 approved (available 28 Dec 19:12). On the test phone, update from Play and check a reminder reaches phone and watch.
- [ ] Occasions clip is published (27 Dec, replaces Social mode). Tour mentions still to update in the long tour.
- [x] 28 Dec: pinned comment with counted link on all ten new videos; two older comments (Reports and sharing, Everything this free app does) moved to the counted links.
- [x] 28 Dec: YouTube comments and channel page links swapped to the counted links.
- [x] Missed day estimate: labels everywhere (v3.10.1905-1910) and demo sample day (v3.10.1914), 28 Dec.
- [x] Long tour v7 published 28 Dec (youtu.be/ON2r5uO3wyU). Old 3 Dec tour and 12 replaced private Shorts permanently deleted 28 Dec (Pete approved).
- [x] Coach summary re-filmed and published Public 28 Dec (youtube.com/shorts/eViqlx_4yfI); old private one deleted (Pete approved).
- [ ] Long tour v7 still holds the old Coach summary clip: swap it at the next tour rebuild.
- [x] Guided start Short retitled 'Guided start: find your way round MaxedHealth' 28 Dec. Phone updated and tested (Pete, 28 Dec).

## Decide when you like
- [ ] Older public Shorts showing earlier layouts: keep or set Private.
- [ ] Premium-only clips that need live AI: film on the phone, or drop.
- [ ] Old Reports query builder leftovers ("distinct", notes "containing", odd saved-query label).
- [ ] Facebook groups: the pending requests.
- [ ] 28 Dec reminder to pull link counts: set it again or not.

## Parked (ideas and design, no action): the full list is OPEN_IDEAS.md, one line each
Drinks extras and video; hero film and positioning; simple digest video; Max redesign leftovers; Trends and Reports overlap; switch device merge; family pantry share and succession; translations native check; YouTube subtitles; outreach list.
- [x] 28 Dec: all public YouTube descriptions now use the counted links (app and register); links without a tag count as "none".
- [x] Lab screenshot clip published 30 Dec: https://youtube.com/shorts/--edIJC151M (Health and sharing playlist). Facebook page: not yet.

- [x] Roadmap labels corrected (30 Dec): the public Coming soon page was already right; only internal labels were stale.
- [x] p567 fixed in v3.10.1961: the Sleep and Steps tiles had no use line.
