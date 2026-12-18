# Link counter (go-worker.js), set up 18 Dec 2026 (Pete: count link clicks, no in-app tracking; revisit if we need proper measuring)
Counts clicks on links we put in video comments/descriptions. Nothing in the app. No IP, no user agent, no cookie stored: a count per tag per day.
Links: `https://maxhealth-go.bogginsuk.workers.dev/app?v=<tag>` (free app) and `.../reg?v=<tag>` (Tally register interest). LIVE 18 Dec 2026. `<tag>` = short video name, e.g. `overview`.
Stats: `.../stats?key=<STATS_KEY>` (secret kept by Pete only).
Setup steps (Pete, one at a time, in the Cloudflare dashboard): 1) Workers KV > Create namespace `maxhealth-go`. 2) Workers & Pages > Create > Worker named `maxhealth-go`, paste go-worker.js, Deploy. 3) Worker > Settings > Bindings > add KV binding `GO_KV` = maxhealth-go. 4) Settings > Variables and Secrets > add secret `STATS_KEY` (Pete types it). 5) Test `/app?v=test` redirects to the app and `/stats?key=...` shows `app:test`.
Test: `node tests/worker/go_worker.test.mjs` (shown to fail with the bot filter removed).
Public wording stays true: the app itself has no analytics. If we ever need proper measuring, revisit story.html, the Play listing and legal text first.
