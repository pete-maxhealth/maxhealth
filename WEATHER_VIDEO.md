# Weather tile video: "More than the weather" (script v1, 7 Dec 2026)

Why: Pete's brother switched the tile off without realising it feeds his exercise advice. The video must say what the tile does for you in the first ten seconds. Male narrator (new videos). Taps only, no typing. About 60 to 75 seconds.

Needs before filming: a demo persona with a weather location and a mocked forecast (Open-Meteo routed in the clip harness as p446/p637 do: a wet morning, a dry evening), and "My exercise" set up in the demo (Walking not after 19:00, Outdoor swimming, Gym).

1. Today, weather tile. "This is not just a weather report. It tells you what the day means for the exercise you actually do."
2. Open "Tell me what exercise you do". Tick Walking, Outdoor swimming, Gym. Set Walking to not after seven. "Tell it what you do, once."
3. The tile now shows a line each. "A wet morning: the walk waits for the dry hours, the swim goes ahead because rain does not matter in the water, and the gym does not care at all."
4. Show the hour strip and best time. "Heat, wind, daylight and your finish time all feed in."
5. Show the water target note. "On a hot day it also raises your water target and eases the suggested effort."
6. Tap "Not right? Adjust". "Forecast wrong? Your word wins."
7. Tap the hide eye: the confirmation appears. "Switch it off and you lose all of that, so it asks first. It is advice only. Ignore it whenever you like."
Playlist: Move. Not medical advice line not needed (exercise comfort advice, no health claims).

## Demo forecast and the four seasons (Pete, 7 Dec 2026)
Tongue in cheek: each week is "as near to a UK weekly forecast range as you could get": heatwave, hail, gale, frost and a named storm in the same seven days, with two or three ordinary days between. Narrator can joke about it once ("Yes, this is a normal British week.").
Mock: `tools/video/demo_weather.py` (`week('spring'|'summer'|'autumn'|'winter')`, `SEASONS[s]` gives the date, London, and the clock to set). Sunrise and sunset come from the phone's own calculation, so set the clip's clock to the season date (Playwright `page.clock.install`).
Daylight in London on those dates: spring 06:13-19:49, summer 04:56-21:15, autumn 07:15-18:18, winter 07:57-16:23. With Walking set to "daylight only" the tile's walk window ends about 20:00 / 22:00 / 19:00 / 17:00, which is the shot: same person, same settings, four different days. Summer also moves a walk to 15:00 onwards (strong midday UV).
Test: p640 (renders in all four seasons, week range wide enough, a couple of ordinary days, window ends later as days lengthen).

## Update (7 Dec 2026, later): script changes now the tile is on Move
- Start on Move, not Today: the tile now sits just under the Steps card. First line: "Find it on Move, next to your exercise."
- New beat after the hour strip: go to Today, tap "+500ml heat" in the Water headline: "On a hot day your water target rises, and one tap tells you why." Then See weather returns to Move.
- Season sequence (see above): same setup, four dates; show the walking window shrink from 22:00 in July to 17:00 in January.
- Joke line once: "Yes, this is a normal British week."
