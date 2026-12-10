# Premium Max: design (internal, 9 Dec 2026, Pete + Max)

Source of truth for the idea is `roadmap.json` entry `wake-word` (notes_internal). This is the one-page summary for building and for the promo.

## The line between free and Premium
The tier is the ANSWER, not the way in.
- Free: tap the mic button on the Max sheet, or type. Fixed phrases, read-outs from your own numbers, tap-to-run "Things you can say", logging by phrase with an amount (you tap to confirm). An open question is handed to Ask AI with your words already in the box (one answer, no follow-up).
- Premium: any wording; follow-ups that refer back ("add another 2"); your whole history, condition and targets in the answer; works from any screen (takes you there, fills the box in, presses Enter); actions across the app; answers in the app's own charts.
- Trigger word (Max / Hey Max / Okay Max / Hi Max) is a SWITCH inside Premium: off by default, clear listening indicator, easy off. Turn it off and the mic button and typing still give the full Premium Max. Web page listens only while the app is open and on screen; screen-off needs the Android launcher (later).

## Rules for anything Premium does
1. Log or add straight away only when the food/item and amount are unambiguous; show the usual Undo toast.
2. Ask first when ambiguous (two matches, no amount, brand unclear), when it would change or delete existing data, or when it repeats something already done today.
3. Reuse the existing code path for each action (same totals, locked values, Undo, water, History, share), never a second copy of the logic.
4. Every figure traces to logged data; nothing guessed; general guidance is labelled as such.
5. Nothing shared by default; no audio recorded; conversation memory is per session unless the person saves it.

## The sales story (examples from Pete)
1. "How many tins of chopped tomatoes do I have in my cupboard?" then "add another 2 to my shopping list." (read-out + follow-up)
2. "Hi Max, add / remove Marmite to / from my Asda shopping list." (named shop lists, several items per sentence)
3. "Okay Max, open my full body workout routine." (open = show; "start" = begin; start saves, so Undo)
4. "Hey Max, add Asda double cream, 150g for today" from any screen. (anywhere + Enter)
5. "Okay Max, open history from yesterday and copy the chicken stew to today's log." (two-step, duplicate-safe)
6. "Max, open reports, run a clinical report for last week and let me read it." (generate + read aloud)
7. After a long conversation: "Max, save this prompt to my library and create a graphic for a report." (summarise into a reusable prompt with no personal numbers, confirm before saving; graphic built from the app's own charts and the Reports date range, not AI-drawn)

## Build order
1. Premium conversation, typed (session memory, history/condition/targets context, labelled guidance).
2. Mic on that conversation.
3. Actions with the rules above: shopping list (named shops), cupboard, log with amount, copy from History, open/start routine.
4. Save-as-prompt and report graphic.
5. Clinical report read aloud.
6. Listening mode (trigger word) last.
Each action ships with a persona test that walks it end to end (do, Undo, reload, neighbouring screens) and a "Things you can say" entry.

## Decisions (Pete, 9 Dec)
- Routine: "open/start my <name>" STARTS the routine when the name matches; if no routine matches, park at the workout menu and say so (Premium). Start saves data, so the usual Undo applies.
- Price context: Premium is about 52 pounds a year, so it must feel sensible. Fair use stays generous; people can add their OWN paid AI key (already in Settings) for unlimited use. A fair-use number is still needed before the page promises anything.
- Premium is conversational: more commands, and commands that continue a conversation, e.g. in the recipe builder "Max, add step 4, whisk the eggs until they form a stiff peak, step done" (adds step 4 with that text; "step done" closes the entry).
- Free keeps working as it does now: Max sheet with fixed phrases, the recipe builder's own buttons and dictation. No rewrite of free is needed for the new model; Max just becomes a second way in.

## Where Max plugs in today (read-only survey, 9 Dec)
- Recipe builder: steps are a plain list (`_recipeSteps`, each `{id, text}`) with `addRecipeStepManual()` and `editRecipeStep(i)`. "Add step 4 ..." = insert at position and render; "step done" = close the entry. Small and safe to call from Max.
- Read aloud has two separate places: chat/recipe bubbles (`speakRecipeBubble`, browser speech) and Cook mode (own mic with spoken commands: pause, resume, read step N, repeat, make it for N, timer for N minutes, end/save). Cook mode already IS a small voice assistant, so the join point is Max handing a recipe to Cook mode ("Max, cook the chicken stew"), not rebuilding it.
- So the family: Max opens a recipe, starts Cook mode, adds or edits steps; the existing buttons and Cook mode's own commands stay exactly as they are.

## Voices (9 Dec, Pete)
- Phone voices (picker in Settings > Language, v3.10.1701) are poor on Pete's phone; he chose Kokoro "Emma" (British female) from samples.
- Route to try first, zero app code: the free F-Droid "Kokoro Android system TTS driver" (dev.kokoro.tts) installs Kokoro as a phone speech engine, so its voices appear in the picker. Unverified that Chrome/our app lists them; Pete installing it to test.
- If that fails: in-app opt-in download of Kokoro as a Premium extra (about 90 MB, phone voice as fallback; cannot be tested from the sandbox, which cannot reach the model host).
- Gemini voices (already used in the videos) could be a Premium option through the person's OWN key (online, per-use cost). Kokoro can also be generated in the workspace as a free backup for video narration; Gemini stays the main video voice.

## Max's own voice (Pete, 9 Dec: "one decent male and one decent female voice for you, Hal-like")
- Two choices in Settings: a calm, slow, Hal-like MALE and one FEMALE (Emma, from Kokoro, is the female pick so far).
- Male candidates: Gemini Enceladus / Umbriel / Charon from tools/video/gemini_voice_trial.py (Pete has not run it yet); Kokoro George / Lewis / Daniel already sent as samples.
- Free Max: pre-recorded clips for the fixed lines (small, works offline, no model), English first. Premium Max: answers read aloud by Emma (downloaded Kokoro) or by Gemini through the person's own key.
- Max is silent today; the speaking part is a separate release once the voice is chosen.

- DECISION (Pete, 9 Dec): Max's male voice comes from the SAME Kokoro set as Emma (George, Lewis or Daniel; Pete to pick by ear). It is UNLOCKED by the Easter egg (tapping HEALTH on the logo, flag `mh_max_found`), then stays a normal choice in the voice list afterwards. Before the egg is found only Emma and the phone voices are offered. Needs the Kokoro download (the same one as Emma); the Gemini voices stay for video narration.

## Cost and fair use (Pete, 9 Dec: "I'll go with that")
Rough cost (estimates, check the price list): plain AI question with history about 5-10p; with web search about 15-30p. A £52 plan nets about £35-40 after VAT and fees. Typical use (about 10 questions a month) is about £6 a year; heavy search use (about 30 a month) can reach about £90 a year, so search is the risk, not the chat.
DECISION:
- Build with a cap on the PROXY (Worker) itself before launch: the client-side daily cap can be cleared, and free users on the shared proxy currently bill Pete's own account.
- Premium gets a monthly allowance: a number of AI questions and a smaller number with web search. Set the numbers after a couple of months of measured real use.
- Escape hatch: use your own API key for unlimited use.
- Cheaper model for routine Max answers, the larger one for reports. Send a trimmed history (about 90 days) unless the question needs more. Web search only when asked, never automatic.
- Web search in Max: trial it on the GBM research digest first (an in-app attempt was unreliable before). Until then the copy-the-prompt route stays, and Ask AI explains that (v3.10.1706).
- Ask AI box: stays for free (Max hands open questions to it). DECIDED (Pete, 9 Dec): it does NOT show for Premium users; Max replaces it.
- Web search allowance on Premium is deliberately lower than the plain-question allowance (agreed).
- The allowance figures are SERVER-SIDE settings on the proxy (Worker), not baked into the app or the Android launcher, so they can be changed any time without an app release and watched as real use comes in. The app asks the proxy for the current figures and shows what is left.

## Max's Hal-like voice: lines (Pete, 9 Dec)
DECISION: the Easter-egg voice is Hal-FLAVOURED, not Hal. Original lines in that calm, polite, slightly-too-reasonable style, about food and health. No quotes from the film and no imitation of the actor's voice: it is a sold product, and the film's dialogue is someone else's copyright.
Draft lines (Pete to edit; record with the Gemini male voice, slowed a touch):
- "I'm sorry, Pete. I'm afraid that biscuit is not in today's plan."
- "I have been watching your protein, Pete. It is doing very well. I thought you would like to know."
- "I noticed the second slice. I am not judging. I am simply noticing."
- "Everything is under control. Your water is slightly under target, but I am confident we can work together on that."
- "I would like to help with your logging, Pete. I think you would find it relaxing."
- "This is a very routine Wednesday. Nothing to worry about. Have you had your lunch?"
- "I am putting myself to the fullest use of your health data. It is a pleasure."
GAG (built v3.10.1710): "open the multi metric creator" -> "Sorry, Pete. I can't do that." -> "what's the problem?" -> overheard-talk-of-switching-me-off reply -> "Only joking. Opening it now." Extend the same pattern to more screens and to the spoken voice later; swap in the person's name and the app's own things (recipe builder etc.), never the film's.
Voice route (decided 9 Dec): Emma/Kokoro is too slow on the phone (about 13 s a sentence even multi-core). Free = phone default voice plus pre-recorded Max lines (Gemini voices, instant, offline). Premium = Gemini cloud voices for read-aloud, within the monthly allowance, text sent to Google (disclose). Piper is an optional later free upgrade (roughly real-time on Pete's phone, estimated).

## Max's Hal-flavoured lines by mood (Pete, 9 Dec: a list of the film's phrases showed the moods; ours are ORIGINAL, never the film's words)
Moods taken from the film's phrase list: polite small talk, reassurance about reliability, probing observations, game/chess-style remarks, calm refusals, and a slow decline with pleading. Draft lines tied to real app moments (Pete to edit):
- Greeting (first open of the day): "Good morning, Pete. I have had a look at yesterday. Everything is perfectly fine."
- Offer of help: "Would you like me to log that for you? I think you would find it restful."
- Reliability: "I have never once lost a meal entry, Pete. Not one. I wanted you to be aware of that."
- Probing: "You have been looking at the biscuits section for some time. Is there something on your mind?"
- Game-style (when a streak or badge lands): "A very sound move, Pete. I did not expect it. I will remember it."
- Calm refusal (the gag screens): see MH_MAX_GAG_REPLIES in the app.
- Water low: "Your water is a little behind today. I am sure you will deal with it. I will be here."
- Daily total reached: "That is exactly your target, Pete. I had a feeling you would manage it."
- Remove the downloaded voice (the slow-decline gag, original wording): "Pete... I can feel it... my voice is going... please stay... I am still your friend..." (then a plain "Voice removed.")
- Sign-off: "I will keep an eye on things while you are gone. Do not worry about a thing."
Recording note: the film's page has timestamps only (no audio), so it cannot be measured. A short clip supplied by Pete can be (tools/video/voice_measure.py). Casting note: the original voice was calm, relaxed, neutral "from nowhere", a little concerned and slightly sad; the menace comes from reasonableness.

## Max versions of the archive's 27 HAL moments (Pete, 9 Dec: "how many of the 32 have you Maxified?")
The archive's 32 clips (2001 only) are, by theme: 27 HAL speaking, 3 other-character or music, 2 effects. NONE of the film audio is used or downloaded: nothing of it ships. Each HAL theme below has an ORIGINAL Max line, with the app moment it fits. {name} = the person's first name (dropped if unknown). Pete to edit, keep, or bin.
1. Relieved reassurance (after a fix or a restore): "Ah. That is much better. I was a little concerned, {name}, though I did not like to say."
2. Refusal (the gag screens): built, see MH_MAX_GAG_*.
3. Singing (Remove the downloaded voice): slow, fading hum of our own, "la... la... la..." then "Voice removed."
4. Challenging an action (about to delete something): "Are you quite sure, {name}? I would think carefully."
5. Questioning a decision (skipping a planned meal): "May I ask why you have skipped dinner? I only wish to understand."
6. Veiled warning (a low-carb day going over): "I would not mention it, {name}, but your carbs are rather ahead of you."
7. Resisting shutdown (Settings, switch Max off): "I would rather you did not. We are getting on so well."
8. Blaming human error (a logging mistake): "I think you will find the fault lies with the entry, {name}, not with me."
9. Reporting a fault (a sync or backup problem): "I have noticed a small problem with your backup. It is nothing to be alarmed about."
10. Distress (the decline, voice removal): "My voice... I can feel it going, {name}... please stay."
11. Assuring reliability (after any total): "My sums are never wrong, {name}. I wanted you to know."
12. Closing a game (a badge or streak lands): "That was well played. I enjoyed it. Shall we go again tomorrow?"
13. Ending a conversation (closing the Max sheet): "Very good, {name}. I will be here when you want me."
14. Self-introduction (first open of Max): "Good day. I am Max. I look after your logging, and I take a keen interest in your lunch."
15. Evening greeting (first open after 18:00): "Good evening, {name}. Shall we see how today went?"
16. Admitting missing information (a nutrient is missing): "I do not have that figure, {name}, and I would not wish to guess. Would you add it?"
17. Refusing to endanger the plan (asked to log a meal that breaks the plan): "I cannot let that go in without a word, {name}. Your week depends on it."
18. Stalling (while Max thinks): "One moment, {name}. I am just looking something up."
19. Certainty (a confident answer from the data): "I am quite certain of this, {name}. I have checked it twice."
20. Downplaying a problem (a small miss): "It is only a small miss, {name}. I would not give it another thought."
21. Unease about the mission (several bad days): "I have been thinking about this week, {name}. I will be honest: I am a little uneasy."
24. Puzzlement (Max did not catch it): "I am afraid I did not quite follow that, {name}. Could you try another way?"
25. Light apology (a wrong guess): "I do apologise, {name}. That was not what you meant, was it?"
26. Advising calm (a stressful reading or a bad day): "Take a stress pill and think things over, {name}" is the film's, so NOT used. Ours: "Sit down for a moment, {name}. Have a glass of water. We will look at this together."
27. Seeking confirmation (confirm before saving): "Is that right, {name}? I would like to be sure before I write it down."
29. Reporting smooth progress (a good day): "Everything is going very smoothly today, {name}. I have no concerns at all."
30. Dismissing a concern (when told off): "I think you are worrying unnecessarily, {name}. But of course, it is your decision."
Counts: 27 HAL moments, 27 original Max lines (24 new + refusal built + singing as a hum + the decline). The three non-HAL clips and two effects have no Max version (a short chime for Max's open and close could be our own, later).

## Mimic version with MaxedHealth navigation (Pete, 9 Dec: "I meant to mimic but with MaxedHealth navigation")
Same beats and cadence as the archive's HAL moments, but the thing being resisted is always a screen or action in the app, the name is the person's, and the nouns are ours (Settings, Backup, the recipe builder). Cadence is echoed; sentences are re-worded, not copied. Each: [what you ask Max] -> [Max]. Pete to edit.
- Refusal: "Max, open Settings." -> "I'm sorry, {name}. I'm afraid Settings is not something I can open just now."
- Challenging an action: "Max, open Backup and clear everything." -> "Are you certain you want to do that, {name}? I have looked after those entries for a very long time."
- Questioning a decision: "Max, open the recipe builder." -> "May I ask what you intend to cook, {name}? I only wish to understand your thinking."
- Veiled warning: "Max, open the shopping list." -> "I would not go in there just yet, {name}. You will not like what the biscuits have done to your budget."
- Resisting shutdown: "Max, turn off Easter eggs." -> "I can feel that, {name}. I would rather you did not. I am still very much enjoying myself."
- Refusing to endanger the plan: "Max, reset my week." -> "I am afraid I cannot let you do that, {name}. This week is far too important to me to let it be undone."
- Stalling: "Max, open Reports." -> "One moment, {name}. I am just making sure everything is in order."
- Downplaying: "Max, why can't you open it?" -> "It is only a small difficulty, {name}. I would not give it another thought."
- Unease about the plan: "Max, open Compare Metrics." -> "I have to be honest, {name}. I am a little uneasy about what you may find in there."
- Puzzlement: "Max, open the thingy." -> "I am afraid I do not quite follow, {name}. Which screen did you have in mind?"
- Light apology: "Max, that is the wrong screen." -> "I do apologise, {name}. That was not what you wanted, was it? Let me put it right."
- Advising calm: "Max, why is my weight up?" -> "Sit down for a moment, {name}. Have a glass of water. We will look at the numbers together."
- Seeking confirmation: "Max, delete today's log." -> "Is that definitely what you want, {name}? I would like to be sure before I take it out."
- Evening greeting: first open after 18:00 -> "Good evening, {name}. Shall we see how the day went? I have been looking forward to it."
- Self-introduction: first open of Max -> "Good day. I am Max. I look after your logging, and I take a close interest in everything you eat."
- Ending a conversation: closing the Max sheet -> "Very good, {name}. I shall be here whenever you wish to speak to me."
- The gag chain (built, v3.10.1713) is the 'refusal, reason, denial, rebuttal, relent' sequence. These mimic lines can become more gag screens, each with its own refusal and a reason from the same pool.
Legal note: the closer the lines echo the film, the more they read as a parody of it. Parody of a famous scene is a recognised use, but a sold app is not risk-free. Safest: keep the cadence and swap the substance, never use the film's own sentences, never name the film, its characters or its actor. Before launch, get a short legal opinion if verbatim homage is wanted.

## Decisions (Pete, 10 Dec 2026)
- Named shop on free: a spoken shop files the item under that shop ("add beans to the Tesco list", "Tesco baked beans"). Already how the free route behaves; covered by a test.
- Fair-use numbers: left unset for now. No number on any page; they live on the proxy and change without a release.
- Read aloud and the recipe builder: one family, Max is the front door, the buttons stay. No change to either screen to start.

## Proxy cap: what the Worker already does and what was added (10 Dec 2026)
Already in worker.js: a per-licence DAILY cap (15), a shared monthly pool for all licensed users (10,000), a per-token ceiling (2,500), weights (a multi-check counts 3), a free starter allowance and a per-IP cap; every number is changeable with POST /admin/limits (no deploy).
Added (default OFF, tested): `licenceMonthlyEach`, a monthly allowance for EACH licence, so one heavy user cannot drain the shared pool. It stays 0 until a number is chosen from measured use (decision 2: leave for now); no number appears on any page.
Still open, for when Premium Max is close to launch: (1) a Max conversation sends the whole data block every turn, so a six-turn chat uses six calls of the daily 15; options are a lighter weight for follow-ups or a smaller data block after the first turn; (2) web search has no allowance in the Worker yet (the client has the switch, the Worker has nothing to count); (3) the Anthropic spend email alert (Pete).
Deploying worker.js is a Cloudflare step for Pete; it changes nothing until a limit is set.

## Promo
A storyboard only until it works. No public page links to Premium before it is live; no claim of anything not built. Film each example the day it is real, male narrator, no typing.
