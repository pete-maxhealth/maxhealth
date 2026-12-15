# Free vs Premium: the master comparison (draft 5 Dec 2026, for Pete to correct)
Source for the sales-pitch videos (see OUTSTANDING.md). Sources: tools/works_on.py (FREE and PREMIUM lists), roadmap.json (premium-* and switch-device), BACKLOG.md (code transfer, family licence, AI allowance), Pete's rulings 5 Dec.
Status key: LIVE = works today, film it for real. CONCEPT = not built, shown only in the closing "Coming soon" segment as a labelled concept animation with narration and bullets. CHECK = a figure or detail to confirm before it appears on screen.

## Free (all LIVE): "free is good and gets the job done"
Logging (library search, recipes, cupboards, shopping list, 27 starter packs, voice, barcode, label photo, AI food search, read aloud, manual entry), Insight (Trends, patterns, compare periods, reports, PDF, Ask AI, fasting, water, fibre, supplements, symptoms, treatments, labs, exercise, steps, body composition, wearable files by hand, bulk CSV), Yours (8 languages, themes, show/hide and reorder, 29 demo people, opt-in carer/family share, offline, reminders), Data (manual backup and restore by file, phone-to-phone QR with no internet), Plan my week, nutrient fill from a public database, usual portions, workouts merged from imported files. Free AI: starter allowance or your own key.

## Premium, LIVE (film for real; persona temporarily on a Premium licence is fine)
| Feature | Free way | Premium way | Notes |
|---|---|---|---|
| Wearable sync | Import a file or type it | Syncs by itself: 3 sources live, a 4th tested with false data; watches, phones, rings, smart scales | Pete: confident to promote |
| Device ranking | n/a | When two devices disagree, picks the more trustworthy per measure and says which | |
| Self-checks | n/a | Daily check of the data pipeline, plain-words result | Pete: mock-up plus explanation. CHECK what "logs" should cover (check log? backup log?) |
| Your routine | n/a | Usual meal times, sleep, steps, HRV; when this week differs, against your own history | Reads the phone's local server |
| Automatic daily backup | Manual backup by file | Done for you on the phone | works_on.py: launcher automates it |
| Send by code | QR only (send); can RECEIVE by code | Send and receive over the internet, any phone or PC | End-to-end encrypted: key from second half of the code, never sent; locked copy kept 10 minutes, collected once; preview then add, with Undo |
| Locked file | n/a | File locked with your own passphrase, send any way you like | |
| Auto-update | Update by hand | Arrives by itself | |
| Bigger AI allowance | Starter allowance or own key | Larger daily allowance with the licence | Pete confirmed 5 Dec. CHECK the exact numbers before showing any |
| Family licence | n/a | Up to 5 devices per key (configurable on Pete's side) | |
| Support, updates, setup help | Community and guide | Real help | |
| Max conversation (added 15 Dec audit) | The Max button answers fixed phrases from your own numbers, no AI | Real conversation with follow-ups, answers stream in, can read aloud in a chosen voice and listen hands-free ("Hey Max"). IN PREVIEW (Settings > Max button > Preview Premium Max), not sold yet | The headline difference: say it first |
| One door (added 15 Dec) | Tiles keep their own Ask AI / Explain boxes | Tiles (Explain, What moves what, Compare, Timing advice, Coach, Reports question, Monthly Summary) hand their question to Max, so there is one place to ask and follow up | Ask AI and Ask Max names stay (Pete 15 Dec) |
| See your allowance (added 15 Dec) | Your allowances card: AI answers and spoken answers left | Same card, larger daily amounts | Live counts need the new Worker deployed. Numbers: free 60 starter + 5 a day; Premium 15 a day; spoken 20 free / 60 Premium a day, 1,000 a month overall. CHECK before showing |
| Report due nudge (added 15 Dec) | Reminder when a scheduled report is due | Same | Free |

## THREE TIERS in the closing segment (Pete 5 Dec): Working now / Coming soon (planned) / Under investigation (exploring, 'direction and intention, not a promise'). Keep in step is EXPLORING in roadmap.json (switch-device), so it goes under Under investigation, not Coming soon. Public wording for the third tier is new: roadmap.json 'exploring' items are not public today, so choose which ones to name with Pete.

## Premium, CONCEPT ("Coming soon" closing segment, animated, tagged "Concept")
| Feature | Idea | Honest detail to keep |
|---|---|---|
| Keep in step | Laptop, phones and tablet share the same data; change on one, the others update | Local-first, no cloud in the middle; an unreachable device queues and catches up; per-person switch. iPhone included? OPEN (preview says Android only for now) |
| Backup that follows you to a new phone | Old phone's data flows to the new one | Encrypted, only you hold the key |
| AI week plan | Cupboards, targets, preferences become a week of meals | Adjustable before adding; Undo |
| AI digest | Plain-words summary joining sleep, steps, meals, symptoms, treatments | Patterns in your own data only |
| AI safety net | Catches impossible values, missed meals, odd portions; offers the likely fix in one tap | |
| Monthly report | A one-page month for your clinician, sent when you choose | |
| Expiring carer link | Share what you choose, for as long as you choose | Nothing shared unless switched on. Basic opt-in share is already FREE |

## Rules for every frame
No price on screen unless Pete says (working prices exist in BACKLOG). No link to the Premium page: Register interest only. "Coming soon", never "available". Backup and recovery gets its own beat (chain 8).

## What other paid trackers charge (checked 5 Dec 2026, from third-party comparison pages, US dollars a year; verify on each company's own page before anything is published)
YAZIO Pro 29.99 (promos from 23.90) | Carb Manager 39.99 to 49.99 | Cronometer Gold 49.99 to 59.99 | Lose It Premium 69.99 to 79.99 | MacroFactor 71.99 | MyFitnessPal Premium 79.99 (Premium+ with meal plans and grocery lists 99.99) | Noom about 209 (coaching).
Typical range for the mainstream paid food trackers: roughly $30 to $80 a year, most near $50 to $80. Monthly plans are $7 to $20.
Sources: nutrola.app pricing breakdown (10 Mar 2026), nutriscan.app cheapest-app table (verified 30 Oct 2026), truecal.com MyFitnessPal page (18 Oct 2026).
Not verified: the claim that these apps "cover less" than Premium. None of them was checked feature by feature (MyFitnessPal Premium+ does include meal plans and grocery lists). On screen say "most paid food trackers" and give the range, no brand names, dated, "US prices".
Pete's working prices (BACKLOG, 19 Nov): GBP 4 a month, GBP 35 a year, founding member GBP 24 a year kept while subscribed. Pricing decision still open; no price on screen until Pete sets it.

## On-screen pricing rules (Pete, 5 Dec)
Say only that Premium "will be priced competitively"; no Premium price. Competitor range shown in GBP first with the dollar figure in brackets, converted from the GBP. Rate used: 1 GBP = 1.2963 USD (OFX, 3 Dec 2026). Line: "Most paid food trackers charge around £40 to £60 a year ($52 to $78)" with "approximate, converted December 2026" underneath (US prices of $50 to $80 are about £39 to £62). Language-pack versions show their own currency in the brackets instead of $ (rates to be fetched per currency when those versions are made, kept in one place and refreshed with the monthly competitor sweep). No brand names.

## CORRECTION 5 Dec (Pete: "the app uses these already ... you might need a refresher"): the 'coming soon' items already exist in the app in some form
Checked against README.md, CHANGELOG.md and the code. The roadmap premium-* entries were the NEXT-LEVEL versions, not the first versions. Proposed split (Pete to confirm): free = you open it and press the button; Premium = it happens by itself, the AI writes it, bigger allowance.
| Item | Already in the app (free) | Premium would add (to confirm with Pete) |
|---|---|---|
| Digest | Simple digest (what changed, what needs a look), weekly summary, Monthly Summary, "What does this mean for me?" | Arrives by itself, joins sleep, steps, meals, symptoms, treatments in plain words with the larger AI allowance |
| Monthly report | Monthly Summary, Clinical report, Full Report Package with clinical narrative, PDF | Prepared automatically each month, ready to send when you choose |
| AI planning | Plan my week (rule-based, swaps, Another idea), Next meal idea, Balance my macros, chat meal ideas, Ask AI (my foods) | AI writes the whole week from cupboards, targets and preferences |
| Safety net | Impossible device values (5,000 kg, negative sleep, 300 bpm) blanked before History; one de-duplicate rule on every merge; Missing Data card; "if the app knows the fix, offer it" rule | Checks every entry as you make it (missed meals, odd portions) and offers the likely fix in one tap |
| Carer link | You choose what a carer or clinician sees, nothing shared by default, preview before sending, carer page | A link that expires |
| Backup | Export, import and backup by file, Restore, phone-to-phone QR carrying all your data | Automatic daily backup on the phone (built in the launcher); a backup that follows you to a new phone (planned) |
| Keep in step | QR and manual backup | Under investigation |
So the film shows each free version for real, then the Premium step as "and it does this for you". That is a stronger and more honest story than a coming-soon list.

## Pete's price idea (5 Dec): GBP 52 a year ("a pound a week"); first 50 Premium users about GBP 35 (replaces the older GBP 35 / 24 working prices; not yet decided or public)
Checked: the AI cap is per LICENCE (worker.js key lic:<id>:<day>), not per device, so a 5-device family shares one 15-calls-a-day pool and costs the same worst case as one person.
Worst case AI per year: 15 calls x 365 x $0.006 = about $33 = about GBP 25. Margin after Google's 15% fee: GBP 52 -> 44.20 -> 19; GBP 35 -> 29.75 -> 5. If the Play price is VAT-inclusive (20%) and VAT comes off first (confirm in Play Console): GBP 52 -> 43.33 -> 36.83 -> about 12; GBP 35 -> 29.17 -> 24.79 -> about 0 at the absolute worst case. Typical use is a fraction of the cap.
GBP 52 is about $67: between Cronometer Gold ($60) and MacroFactor ($72), under MyFitnessPal ($80), far under the bought-separately stack (about $155). First 50 at GBP 35 matches the go-live trigger (50 registered). Forgone revenue about GBP 850 a year.

## LOCKED 5 Dec by Pete: GBP 52 a year, GBP 5.99 a month, first 50 about GBP 35 in year one, year two a reduction from full price (figure to set). Still say only 'priced competitively' on screen until launch.

## Comparison tone (Pete, 5 Dec): never rubbish another product. Where we do not know, show "?"; otherwise state only what our research found, with source and date ("not listed on their page, checked Dec 2026"). Say where the big paid food libraries are bigger than ours. Layer 1 on screen: categories and price ranges, no brand names; layer 2 in the description or a web page: named, sourced, dated table; check with CAP Copy Advice (free) before publishing named comparisons.
