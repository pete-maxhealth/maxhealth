# Drinks, cocktails and recipe swaps: build spec (7 Dec 2026, Pete OK'd 09:26)
Roadmap ids: drinks, cocktails, recipe-swaps (internal until Pete OKs public wording). Design answers are in roadmap.json.

## What already exists (checked 7 Dec)
- Food category 'alcohol' already exists (DEFAULT_CATEGORY_MAP: lager, wine, rum, beer, vodka ...; shop aisle 'alcohol'; CATEGORY_REVIEW_OPTIONS). Drinks logged as foods are therefore already recognisable by name.
- No drinks card, no ABV/volume, no alcohol grams, no drinks row in Trends or Compare Two Periods.
- Water has its own tracker; sugar alcohols are handled for carbs only.
- Like-for-like swaps: MH_SWAP_GROUPS + mhSwapFor (Plan my week, My cupboards). Recipe builder: openRecipeBuilder (no swap suggestions today).

## Rules (Pete's standing rules applied)
- Never guess nutrition. Alcohol energy = 7 kcal per gram of alcohol, worked out from the person's own ABV and volume (grams = ml x ABV% x 0.789 / 100), shown as "worked out", never as a label value. A drink with no figures stays missing until added by label, barcode, photo, online search or AI (labelled estimate + Verify).
- A drink affects My cupboards stock only if switched on for that drink (default off for pub and restaurant drinks).
- Every new card: show/hide, reorder, Filter pill, "?", standard date range, Settings entry, search entry, AI context, reports, History, backup/export, opt-in share, language strings, demo persona sample data, guide, videos, persona test.

## Build order
1. Drinks v1 (v3.10.1627+): a quick-log Drinks row in Log (recent drinks, picked from the library), per-drink ABV and volume fields on library items (optional), alcohol grams and drink kcal on the day, a Drinks card in Trends (weekly drink kcal and alcohol units/grams) and a drinks row in Compare Two Periods; Settings tile; retro: past days recognised by name, nothing rewritten; share item (off by default).
2. Recipe swaps: reuse the swap engine on the recipe builder, "Use what I've got" first, goal picker (carbs, fat, protein or a chosen nutrient), before/after for the meal shown before accepting; Premium "Ask AI" button with links to tried-and-tested sources.
3. Cocktails: recipes of drink ingredients plus lighter swaps (new drink swap groups), same engine.

## Open decisions for Pete
- UK units: show "units" (1 unit = 10 ml / 8 g pure alcohol) as well as grams? (Recommended: units primary for UK users, grams in detail.)
- Names of the things people will see on videos: "Drinks", "Cocktails and lighter swaps", "Swap for my goal".
