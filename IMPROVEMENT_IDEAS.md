# Improvement ideas, collated (14 Dec 2026)
Sources: Pete's notes of 14 Dec (two attachments), the Gemini YouTube analysis, the voice screenshots, and what the code already does. Nothing here is built unless marked DONE. Pete asked to talk these through in the afternoon, so each one is a proposal, not a decision.

## A. Ask Max as the one front door (the big idea)
Pete: Ask AI, Ask Max, Saved Prompts (Log), Statistics library and Reports query builder overlap. Ask Max is the obvious home; a wizard walks a user to the information they want; everything created can be shown as chart / report / statistic and saved to the prompt library. Stacked follow-ups are the Premium feature. Leave to the very beginning or the end if it needs more thought.
- A1. DONE (AUDIT_ADVICE_SURFACES.md, 14 Dec): audit table of every tile / report / advice box and what it duplicates (Pattern, This week at a glance, Coach, full AI report, What moves what, Today goal check, timing advice, run query). 
- A2. Query builder in plain words: choose metric, group by, filter, order, distinct, having, containing. Output as chart / report / stats. Saved to the prompt library. NOT started. Worth checking it for demand first; "I believe no mainstream food tracker does this" is unproven.
- A3. Wizard: goals, then metrics, then report, then schedule. NOT started.
- A4. Ask AI vs Ask Max: a user cannot tell which is which. Proposal: one name, Ask Max; Ask AI becomes "full report" inside it.
- A5. Statistics "Explain" drives one dynamic advice box that changes with the chosen metrics (with limits so it cannot be abused). Retire duplicated advice boxes. NOT started.
- A6. Report links open the multi-metric builder showing how the report was built, so users can "roll their own". NOT started.
- A7. Ask Max looks smarter; recipe builder joins the same family. NOT started.

## B. Max voice (the part that is working or broken today)
- B1. DONE v3.10.1770: screens open however said ("opened my library", "statistics", "library please").
- B2. DONE v3.10.1771: same food in any word order / shop name / glued digits; voice shopping duplicate check ("add it anyway").
- B3. DONE v3.10.1772: "could not find" offers Add as a new food (standard routes).
- B4. DONE v3.10.1770: labelled Premium "Ask anything" block with ? (instructions and examples).
- B5. DONE in v3.10.1773 (nightly note Max section still to do): "Max missed this" local, opt-in list of phrases answered with "I did not catch that"; exported into tests/voice/heard_cases.json; nightly note gets a Max section (pass rate, new failures, newly working).
- B6. Phone checks still needed: Hey Max wake words, spoken answers (Gemini voice), latency, Try buttons.
- B7. **Live conversation with Max, "like talking to a person"** (Pete 14 Dec: "if this app takes off, it could be a premium feature"). Today is walkie-talkie: one sentence per mic press, Max waits for the whole AI answer, you cannot interrupt. Three stages: (1) stream the AI reply and speak it sentence by sentence (needs worker streaming; no extra cost); (2) conversation mode: mic stays open between turns, speaking over Max stops it, "thanks" or silence ends it (includes the stop-speaking button); (3) Gemini Live (continuous speech in and out, per-minute Google billing, new worker route, Premium only). Stages 1-2 first; stage 3 is a cost decision for Pete and only worth it if Premium takes off. Stage 2 (Stop speaking button, "stop" / "thanks" / "that's all") DONE in v3.10.1782; barge-in is not possible on many Androids (speaker is silent while the mic is open). Stage 1 needs Worker streaming + a Worker redeploy by Pete. Stage 3 not started.

## C. Layout and navigation
- C1. Video link under every (?): AUDIT PARTLY DONE 15 Dec. 122 help (?) ids found in the source (98 static help-slots + 24 helpToggle); only 12 have a MH_TRY_IT entry (demo and/or video). The other ~110 have no link. To wire more, a list of the channel's video ids and titles is needed: the repo does not keep it (only the 12 ids in MH_TRY_IT), and the browser pane loaded just 5 of 95 videos from the channel page while hidden, so the ids need harvesting from YouTube Studio's content list (Pete's laptop, pane visible) before matching clips to help ids. NOT wired.
- C2. Every new screen scrollable with the quick up/down arrows (reachability test p586 covers main screens; extend to new ones).
- C3. Water and drinks sit together but stay separately controlled; Nutrients grouped with calories and macros (a layer behind the title, closed with a close button).
- C4. Layers and drill-down instead of vertical stacking, as the Trends graphs do. Search opens a minimised / filtered tile and gives a back/undo arrow.
- C5. GBM research output (and every condition) needs hide / minimise / scroll controls.
- C6. Tile relevance check on Reports and Trends. If a headline (e.g. keto adherence 7/30/90 days) is only a headline, put it behind a "?" or a couple of lines.

## D. YouTube / engagement (Gemini analysis, plus what the app can do)
- D1. One lead wedge: the kitchen-to-plate loop (plan, aisle list, receipt tops up cupboards, logging deducts stock), free and private.
- D2. A single 60-90 second hook video, pinned, opening with the pain point (paying about 50 pounds a year to type every meal while food goes off). Replace the 59-minute tour as the main link.
- D3. 1m47s anchor video: trim to the 6.07 km vs 6.41 km walk arc; separate "try the free app" from "coming soon".
- D4. End every post and description with one low-effort question.
- D5. Soften the "DEMO MODE, nothing is saved" and Premium-coming-soon banners for cold visitors (one click to start with own data).
- D6. Do not pitch every persona at once; one persona per video.
- D7. Flagship film: Ask Max scene added to the script (DONE, script only); needs Gemini voice files for 6 new lines, re-render, upload, delete the old version.
- D8. A Premium advert showing Ask Max stacked conversation and what extra tokens are used for (own API key vs Premium).
Test of D: Pete has the laptop, so he can edit titles, pin the hook video and change descriptions on YouTube; measure over 2 weeks with views, average view duration and comments.

## Suggested order
1. B5 (Max learns from misses). 2. A1 audit table. 3. C1 video-link audit. 4. D2/D4 (no code). 5. Decide A together; build A2/A3 later.
