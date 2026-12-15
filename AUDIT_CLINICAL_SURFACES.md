# Audit: reports, treatment, symptoms, clinical and notifications (15 Dec 2026, read-only first pass, for Pete to correct)

Method: read the code and Settings/Reports sections; nothing here has been rendered or tested yet. Same format as AUDIT_ADVICE_SURFACES.md.

## What exists today
| Piece | Where | What it does |
|---|---|---|
| Report profiles (the template) | Settings > Report Profiles, wizard | Recipient name, colour, linked treatment, metric list, symptom list, schedule (none / weekly / fortnightly / monthly + weekday), lastSent. Reusable. |
| Make a report to hand to someone | Reports > Export & Share (rpt-export) | One-off report/package, Clinical narrative text (Full Report Package). |
| Monthly Summary (rpt-gbm) | Reports | System-written summary; Premium: "Talk this through with Max". |
| Period summary, Insights, Nutrient cover etc. | Reports | Computed tiles. |
| Treatment tracking, Symptom tracking | Settings | Defined there, logged elsewhere; symptoms and treatment can be attached to a profile. |
| Carer & Clinician link | Settings | Opt-in share of chosen items. |
| Notifications | Settings > Notifications + launcher | End-of-day, weekly summary, water, what's left, badges (v3.10.1738). One engine: `mhCheckNewReminders` with a per-day key. |

## Findings (overlap or gap)
1. **Schedules are stored but never prompt.** A profile can say "weekly, Sunday" but nothing reminds you or tells the recipient side. lastSent is only set when you share by hand. Fix: a "report due" notification through the existing engine (one per profile per due day), tapping it opens that profile's report ready to share. Same card, same wording style as the water reminder.
2. **Two ways to make a report, unconnected.** Export & Share (one-off) and Report Profiles (reusable) do the same job with different controls. Proposal: Export & Share becomes "Choose a profile or make a quick one", so the one-off is just an unsaved profile and everything shares one builder.
3. **System-generated part is not in the profile.** Profiles list metrics only. The Monthly Summary text, Clinical narrative and (Premium) Max write-up are separate. Proposal: a profile has a "written summary" switch (system narrative on, Premium adds Max's write-up), so the template engine covers numbers plus words.
4. **Treatment and symptom reminders.** Treatments and symptoms can be logged, but no reminder exists to take or log them. Proposal: optional per-treatment time (uses the same engine; opt-in; no medical advice wording).
5. **Notifications have no single list.** Reminders are spread across Notifications, Water, Fasting and badges. Proposal: one "What can notify me" card listing every notifier with an on/off and time, and the closed-phone push marked Premium/coming.
6. **Carer link vs profiles.** The Carer & Clinician link and the report profiles both choose "what to share". Proposal: a profile can be used as the carer link's share list (opt-in, nothing shared by default).
7. **Ask Max.** Premium hand-offs exist for Monthly Summary, Explain and What moves what; none yet for a profile report ("explain this report to my GP in plain words"). Candidate step.

## Order I would build (each ships with tests, per CLAUDE.md)
A. Report due notification (finding 1) - smallest, uses existing engine.
B. One builder for Export & Share and profiles (2) and the written-summary switch (3).
C. Treatment/symptom reminders (4) and the "What can notify me" list (5).
D. Carer link using a profile (6); Max hand-off (7).

## Needs Pete
- Closed-phone push (app shut) stays Premium and needs the launcher or a push service: not started.
- Any wording that could read as medical advice in reminders: keep to "Time to log X", never dose guidance.

## Audit 2 result (15 Dec, "new food" routes), read-only
Checked every place a food can be created. Add Food modal, Library category add, flagged recipe ingredient, shopping "create new" and My cupboards new food all offer Search online / Try AI / Scan barcode / Read a label with typing last (tests p399, p494, p495, p501). The recipe builder's "Add ingredient" row shows My Foods, Online Search, Barcode, Manual and Voice; its Online Search opens the same food search panel, which carries Try AI and Photo of label, so all routes are reachable but only behind the button called "Online Search". Verdict: no missing route. Optional polish: rename that button "Find food" so the AI and label routes are not hidden (Pete's call). Typed-macro forms that remain are meal-level or last-resort (AI unavailable fallback, Manual).

## Audit 3 result (15 Dec, free v Premium wording), docs side
- PREMIUM_COMPARE.md lacked Premium Max, the one-door hand-offs, the allowances card and the report-due nudge: added (marked "CHECK before showing" for numbers).
- docs/user-guide.html described Talk to Max (free) and "coming soon" Premium Max (correct publicly) but had nothing on Your allowances or the report-due notification: added two feature blocks. p126 (public docs match the model) and p492 pass.
- In-app: Ask AI stays on free tiles and Premium hands to Max (decided 15 Dec). No wording clash found in the card texts read; the Max sheet's "Premium Max coming soon" text stays until Premium is live.
- Not checked: videos (see the 15 Dec video list in OUTSTANDING.md), the Premium page, Play listing text.
