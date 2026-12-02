# Video re-make queue (27 Nov 2026, Pete: "make the decision, flashy, variety, show off ALL features")

Decision: 11 old Shorts that the new 23-clip set replaces were set Private on 27 Nov (log from library x2, three letters, coach/carer x2, when you eat x2, recipe steps, statistics, move, phone to phone, Voice) plus the six Alba clips earlier. 63 older Shorts stay public for now because the new set does not cover them; they are re-made in batches, each re-made clip replaces its old one (old set Private).

Rules for every re-make: male/Gemini narrator voices spread evenly (narr.py); music = finish_clips.py (tracks 1-5 rotating, no neighbours the same); low typing, features shown working; a different logging route and a different Trends view in each demo persona; features Max cannot film (barcode, label, photo, AI) are named in the narration; narrator says when a deeper demo exists; end gently, no frozen screens. Voice needs Pete's phone (gemini_narration_make.py) once the scripts exist.

## Batch 0 (first): re-make "Everything this free app does in 45 seconds" (UNVFZidkPck, 37 views, Pete 30 Nov 2026: "update it, make sure all killer features are covered, extend if needed")
Plan: about 60 seconds, male narrator (the voice rotation gives the new second male voice its share), music from the extra tunes once added. Keep the same YouTube video so the 37 views and the link stay: Pete replaces the file in Studio ("Replace video" is not offered for public videos, so if Studio refuses, upload as new, then set the old one Private and put the new one first in the Start here playlist).
Killer features to show working (one beat each, a few seconds, nothing typed but a few letters): log by voice | log from the library (a few letters) | fill the gaps (fibre, iron) | Nutrients card | Plan my week + choose your own meals | shopping list and cupboards that count themselves | receipt photo to stock | recipe ideas (say it, ask for it, whiteboard) | Statistics, Trends and Compare | sleep, weight and exercise in one place (Move, Workouts, steps plan) | carer view (you choose what is shared) | When you eat / fasting | ask your data (saved prompts) | private on your device, nine languages, free.
Lead clip decision (Pete, 30 Nov 2026): the re-made overview is the channel's lead clip. In the Start here playlist the order is: 1 overview, 2 "One walk, three answers" (the flagship, deeper second), 3 Guided start, then Use MaxedHealth on your PC. Whenever the overview changes, rebuild with c_overview.py and keep it first.
Script is written once the clip file c_overview.py exists (model on c_flagship.py). Voice needs Pete's phone (gemini_narration_make.py).

## Batch A: kitchen (nothing in the new set)
Cupboards count themselves + stock counts down as you log | Use up what is about to go | Portions, leftovers and stock | Your own plates and bowls | Shopping list: tap foods, several shops, saved lists | Move cupboards and list to a new phone
## Batch B: receipts and new foods
Photograph a receipt | Bring in a receipt file | Paste a receipt | Swap an ingredient: library, barcode, label, AI | A meal photo plus a few words | Copy a meal / copy History lines to Today
## Batch C: recipes
Build a recipe from your own foods | Say a recipe | Ask for any recipe | Change a recipe before you log it | Whiteboard photo becomes a recipe | Meal planner "did you eat this?"
## Batch D: coach and checks
Coach Full Summary and phases | Timing suggestions (12 Nov, research) | Ketosis badge | Sanity checks on every meal | Water target and weather | Fasting times itself | Daily supplements | Three AIs check a meal | Saved prompts | Read aloud | Offline logging
## Batch E: setup, settings, people
Set it up once | Settings: filter by topic | Make it yours | Me and targets | AI, language and alerts | About and troubleshooting | Health check | Starter packs | A day with Alex / Bill / Doris / John / Raj (one clip each, different logging route and Trends view)
## Batch F: insights and data
Trends | Compare | Compare Metrics (after Foods) | Charts your way / One number, many shapes | Reports across days weeks months | Ask your data then take it to your appointment | Share with your appointment | Which device wins | Your data, your file | Health tracking | Plan, tag, ask | Shopping idea to plate | Why this is not just a chatbot | What is coming | What shall I eat? (2:23 overview)

Cleanup rule when a batch is up: set the replaced old clips Private, update pinned comments and playlists, add to the tour.

## Re-voice batch plan (30 Nov 2026, Pete)
- Step 1 (Pete's phone): `python3 tools/video/voice_audition.py` makes six short samples (Achird for comparison, Charon, Orus, Iapetus, Sadaltager, Algieba) in Download/voice_audition. Pete picks one new male voice by ear.
- Step 2: add 3 to 5 more Pixabay background tracks of the same kind (Pete downloads, the sandbox cannot reach Pixabay), put in /home/claude/voice/music as 6_*.mp3 ...
- Step 3: rebalance so every voice (male, new male, Sulafat, Kore, Vindemiatrix) and every tune narrates/plays under about the same number of clips; narr.py hash picks are overridden per clip like the 26/28 Nov balances.
- Step 4: re-make the clips on the VIDEO_QUEUE re-make list with the new voice and tunes in that order.

- DECIDED 30 Nov (Pete picked Charon and Iapetus as the two new male voices): narr.py now spreads the 50 clips Achird 8, Charon 8, Iapetus 8, Kore 8, Sulafat 9, Vindemiatrix 9 (MALE_NARRATOR). Achird keeps the 8 approved clips in the full tour. 16 clips need new audio and a re-mix: coach_summary day_alex day_john fill_gaps insights_tour ketosis_carbs on_your_pc photo_words swap_ingredient code_transfer compare_periods shopping_list stock_move use_up move steps_plan (the last 7 were female-narrated and are now male-narrated with the clip's own female voice speaking to the app). Run on the phone: `python3 tools/video/gemini_narration_make.py` makes only the missing lines.
- Tunes: still to do, needs 3 to 5 more Pixabay tracks from Pete; then spread every track over the same number of clips.

## Tunes (30 Nov 2026, Pete)
11 tunes now in /home/claude/voice/music (5 old + 6 new). `music.track_for(clip)` gives each of the 50 clips a track in alphabetical rotation: 4 or 5 clips per tune. Use it with `music.add(..., track=music.track_for(name))` when re-mixing. The 30 s "tech explainer loop" repeats under clips; the other Ivan_Luzan "Tech" tune was not in the zip.

## Re-voice status (1 Dec 2026)
- DONE and live (public, 1 Dec): move, steps_plan, code_transfer, on_your_pc (landscape), compare_periods, shopping_list, stock_move, swap_ingredient, photo_words, ketosis_carbs, coach_summary, day_alex, day_john, insights_tour, fill_gaps. Old copies deleted (views reset). Clips were checked for size, duration and loudness only, not listened to.
- Playlist re-adds are a GUESS (old memberships were lost with the deletes): stock_move in Your data and Your kitchen; coach_summary in Insights; ketosis_carbs and fill_gaps in Logging your food. Pete to correct.
- BUILT 1 Dec: use_up has all 6 Gemini lines (Iapetus) and is built (57.7 s, -16 LUFS, no music yet). Next: add music (`python3 tools/video/music.py <in> <out> --track 2`, needs the 11 tunes), upload, delete old, add to Your kitchen. c_use_up.py now opens the Use soon list first (My cupboards opens closed since v3.10.1559).
- The full tour (tour4) still has the old-voice clips inside.

## Tune retired (1 Dec 2026, Pete)
"Science Tech Corporate Full" (SoundGuru48, file 2_science_tech_corporate.mp3) got a copyright claim, "Blocked globally", on the overview video. Moved to /home/claude/voice/music_retired; 10 tunes remain (music.py finds the 30 s loop by name now). Overview re-mixed with a_encouraging_motivational_corporate (final9/overview.mp4), waiting to replace the live one. Every other clip that used that tune needs the same treatment: day_alex (today's batch, old index 1) is one; the 28 Nov batch used tracks 1-5 so about a fifth of those did too. Check Notices in Studio and re-mix each.

## Tunes update (2 Dec 2026)
- Studio claims on the 30 Nov full tour now: "Science Tech Corporate Full" (SoundGuru48, already retired) and "Tech Corporate Explainer Video" (Birthday PAPA). The Ivan Luzan "Tech" claim has gone.
- Best guess for the Birthday PAPA claim is 1_corporate_explainer.mp3 (no tags to confirm); moved to /home/claude/voice/music_retired. If the claim survives a re-mix, look at 6_ and b_ next.
- Added six YouTube Audio Library tunes (c1_static, c2_rain_over_kyoto_station, c3_the_theme, c4_after_sunset, c5_intergalactic, c6_van_life_rager). Survival Mode rejected by Pete. 15 tunes in rotation. Rain over Kyoto is calm: best under the long Settings video.
- Audio Library licence covering Facebook not yet confirmed.
