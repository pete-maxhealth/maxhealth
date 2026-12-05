# Fair competitor comparison (first pass, 5 Dec 2026)
Method: each company's own page or store listing where I could open it (Cronometer Gold page, MacroFactor App Store listing, Bearable Play listing), plus Fitia's comparison article for the rest (Fitia is itself a competitor, so its claims about itself are marketing). "Not listed" means NOT ON THE PAGE I READ, which is not proof the feature is missing. Before anything goes on screen, check each company's own current site, and never write "they don't have X", only "X isn't listed on their pricing page" or leave it out.

| App | Annual US$ | Shopping list | Pantry / stock counts down | Meal plan | Recipe building | Reports, charts, print for a clinician | Wearables | Symptoms / treatments / labs with food |
|---|---|---|---|---|---|---|---|---|
| Cronometer Gold | 59.99 | not listed | not listed | not listed | custom recipes, recipe importer | YES: charts, custom charts, print reports "to share with health professionals", encrypted data | "sync with apps and devices" | custom biometrics and notes only |
| MacroFactor | 71.99 | not listed | not listed | not listed (adaptive coach) | AI recipe import (v5.7.6 note) | "data insights and visualization" only | "integrations" (unnamed) | no |
| MyFitnessPal | 79.99 (Premium+ 99.99) | Premium+ grocery lists | not listed | Premium+ meal plan builder | recipe calculator | export (Premium) | 35+ devices | no |
| Fitia | not checked | YES, generated from plan | not listed | YES (AI weekly plans) | custom foods and recipes | nutrient charts, PDF export | Apple Health, Health Connect, Garmin | not listed |
| Carb Manager | 39.99 to 49.99 | not listed | not listed | Premium | recipe library | not listed | "multiple platforms" | no |
| Bearable | free + paid (price not on page) | no | no | no | no | YES: reports and timelines to share with doctors | "sync health data" (unnamed) | symptoms, mood, medication, correlations; FOOD not listed |
| Eat This Much | 60 (Premium 5 a month billed yearly; free tier has food tracking and custom recipes) | YES (Premium, automatic) | pantry listed as a feature (tier not stated) | YES | recipes, custom recipes | not listed | not listed | no |
| Mealime | not checked | YES | no | YES | recipes, not a builder | not listed | not listed | no |
| MaxedHealth free | 0 | YES (from plan, by shop and aisle, saved lists) | YES (cupboards and stock, counted down as you log, low items back on the list) | YES (Plan my week) | YES (recipes, variations, usual portions) | YES (reports, PDF, share, statistics, trends, compare periods) | files by hand | YES (symptoms, treatments, labs, supplements, fasting) |
| MaxedHealth Premium | coming | same | same | + AI plan (coming) | same | + digest, monthly report (coming) | automatic sync, device ranking, self-checks | same |

## What this honestly says
1. Joined-up breadth is the real difference: in this sample no food tracker lists shopping, stock counting, meal plans, symptoms, treatments and labs together. Meal planners have lists but not tracking; Bearable has symptoms and doctor reports but not food (per its Play listing).
2. Wearable sync is NOT unique. MyFitnessPal (35+ devices), Fitia (Apple Health, Health Connect, Garmin) and others sync. What to claim for Premium: ranking when devices disagree, daily self-checks, never double counting. Not "we sync".
3. Clinical plus everyday: of the 12 mainstream trackers in Fitia's article none is described as clinical; Cronometer targets professionals and prints reports; Noom has optional GLP-1 access. Oncology symptom diaries exist (My Chemo Diary, Cancer Tracker, OncoTrack, NutriLiv, DietSensor Oncology, Enna Health): NOT yet opened, so no claim about them.
4. CORRECTED 5 Dec (Pete: 'ours does all 3'): the 'behind' rows came from a stale competitor map in ROADMAP_WORK.md. Checked against CHANGELOG.md: (a) two photos, pack plus label, SHIPPED (Add 2nd photo, Two photos button; roadmap id photo-new-food still says exploring: stale); (b) What you really burn SHIPPED as an early estimate under TDEE in Settings > Profile, fed to the AI, labelled early (roadmap id real-burn still says planned: stale); it sits beside Suggested Targets and does not auto-adjust them, MacroFactor's coach does; (c) Plan my week SHIPPED free and rule-based from your library and cupboards, with swaps and Another idea; what is still Premium and planned is an AI that WRITES the week (premium-ai-plan). So: level on (a), level on the estimate in (b) but not on automatic target adjustment, level on the job in (c) but not on AI-written plans. Open: roadmap.json statuses and the competitor map need updating; flipping them to shipped would show old features as Just shipped on the public Coming soon page, so Pete decides.
5. Pricing: Premium bundles what others sell as separate products. Cronometer Gold $60 + a meal planner such as Eat This Much $60 + a symptom app (Bearable paid, price not found) is over $120 a year before wearables. Working price GBP 35 (about $45) is below every food tracker listed here except YAZIO and Carb Manager. Decision is Pete's; considerations are in the reply of 5 Dec.
Sources: cronometer.com/gold; apps.apple.com/gb/app/id1553503471; play.google.com/store/apps/details?id=com.bearable; fitia.app/en/learn/article/top-12-nutrition-tracking-apps-2026; nutrola.app, nutriscan.app, truecal.com (prices).


## Second pass (5 Dec, evening): clinical and oncology apps, read from their own store listings
| App | Price | Food | Symptoms / side effects | Treatments | Labs / records | Clinician report | Wearables | Shopping / plan |
|---|---|---|---|---|---|---|---|---|
| DietSensor Oncology | subscription required; listing shows 1 month $39.99, 1 year $99.99 (entries inconsistent) | logging, portions | about 15 side effects with food strategies | no | no | not listed | Apple Health weight and exercise | recipes, menus, shopping lists; dietitian chat |
| NutriLiv | $79.99 a year, $19.99 a month | logging | not listed | no | no | not listed | not listed | meal plan from diagnosis and treatment, shopping list, 4,000+ recipes |
| Cancer Tracker | in-app, about $35 to $40 a year (listing unlabelled) | meals and fluids | YES, sliders | chemo, radiation, meds, supplements | symptoms, test results in one record | PDF or CSV | Apple Health | no |
| My Chemo Diary | free | meals with appetite, photo analysis | YES | schedule timeline | lab and document storage, OCR | 7 or 30 day PDF | not listed | no |
| OncoTrack (+ CareGiver app) | free | not listed | YES, plus caregiver alerts | appointments, chemo cycle tags | no | text, CSV, PDF | not listed | no |
| Enna Health | free, Pro free after 30 days | nutrition, hydration | YES | treatment dates | no | PDF (Pro) | not listed | no |
| Bearable | free, optional $6.99 a month or $34.99 a year (often 18.99) | not listed | YES | medication | no | YES | unnamed | no; has a sponsorship scheme for people who cannot afford it |
| MaxedHealth | free; Premium TBC | YES | YES | YES | YES | YES | files (free), automatic (Premium) | YES |

Reading: clinical apps are narrow (symptoms, or nutrition, rarely both) and cheap or free (about $0 to $40 a year); the nutrition-led cancer apps charge about $80 to $100 a year; none seen combines food, stock, plan, symptoms, treatments, labs and wearables.
Other prices: Fitia Premium $59.99 a year ($89.99 family); Eat This Much Premium about $60 a year; Bearable $34.99.

## Price thinking (estimate, Pete decides)
Stack a user would otherwise buy: Cronometer Gold $60 + Fitia or Eat This Much $60 + Bearable $35 = about $155 a year (about GBP 120), without wearable sync or self-checks. Single products sit at $30 to $100.
Cost floor: worker comments price a call at about $0.006; at the Premium cap of 15 calls a day, worst case is about $2.70 a month, about $32 a year, about GBP 25. Google takes 15% of the subscription. At GBP 35 a year that leaves about GBP 30, so a heavy AI user would take most of it. Typical users use far less, but the worst case is why the allowance sits at 15.
Working estimate: GBP 45 to 70 a year for one person (about $58 to $91), roughly GBP 4.50 to 7 a month, with a limited founding price below it, and family up to 5 devices at about 1.5 times. That sits inside the range of single competitors while being well under the stack. Needs Pete's judgement of his audience (many ill or retired) and of how he wants to be seen.

## The full AI review (Pete, 5 Dec: "gives you absolutely everything")
Checked in the app (demo persona Maria, buildPatientContext): the review is built from about 15 blocks (patient and protocol, targets, carb compliance and day types, streak, weight and trend, body composition incl. fat, muscle, visceral fat, vascular and metabolic age, sleep, activity, ketones (GKI), fasting, when you eat, nutrient cover, exercise, outcomes, saved statistics, lab panels and trends, TDEE and BMR) plus treatment and condition context. Blocks with no data say so ("needs a wearable that tracks sleep") instead of guessing.
Competitor AI exists but is food-led: Cronometer's Crono Coach and ChatGPT plugin, MacroFactor's adaptive coach, Fitia Coach chat. "No one else does it" cannot be proven. Safe wording: "reads everything you track together: food, weight, body composition, sleep, ketones, fasting, exercise, labs and treatments", and let the on-screen list do the proving. Before filming, get an exact checked list from a persona with all data present.
