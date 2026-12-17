"""Persona 772 (v3.10.1862): saying just a food's name to Max ("Peperami", no "log") finds it in the library and opens the amount screen / lists the matches (nothing is logged);
a name that is not in the library is still "I did not catch that" and goes on the missed list; commands and words other handlers own are not taken over; the comparison phrase Pete had on his missed list works.
NOT covered: the phone's speech recognition itself (what the microphone hears), a real phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m); J = json.dumps
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); ev = pg.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()")
    L = lambda i, n: {'id': i, 'name': n, 'kcal': 100, 'protein': 5, 'carbs': 1, 'fat': 8, 'portion': '1 stick'}
    ev("saveLibrary(%s)" % J([L('p1', 'Peperami Original'), L('p2', 'Greek Yoghurt'), L('p3', 'Protein Bar'), L('p4', 'Peperami Hot'), L('p5', 'Water')]))
    route = lambda t: ev("t=>{const o=mhMaxRoute(t); return {h:o.handled, pick:o.pick||null, rows:o.rows||null, b:(o.bubbles||[]).map(x=>x.text)};}", t)
    r = route('Peperami'); chk(r['h'] and r['rows'] and set(r['rows']) == {'Peperami Original', 'Peperami Hot'}, f'1: bare name with two matches should list them {r}')
    chk('Which one' in ' '.join(r['b']), f'2: wording {r["b"]}')
    r = route('greek yoghurt'); chk(r['h'] and r['pick'] == 'Greek Yoghurt', f'3: one match should open its amount screen {r}')
    r = route('log peperami'); chk(r['h'] and r['rows'] and len(r['rows']) == 2, f'4: "log peperami" must still work {r}')
    # not in the library: unchanged, and noted on the missed list
    ev("localStorage.removeItem('mh_max_missed')"); r = route('Kitkat'); chk(not r['h'] and 'did not catch' in ' '.join(r['b']), f'5: unknown name should stay not-caught {r}')
    # nothing was logged by any of this
    chk(ev("(state.todayLog||[]).length") == 0, '6: something was logged without confirming')
    # other commands are not taken over by a food of the same word
    for t, want in (('help', 'Tap any phrase'), ('what can i say', 'Tap any phrase')):
        r = route(t); chk(r['h'] and want in ' '.join(r['b']), f'7: "{t}" was taken over {r}')
    for t in ('protein', 'water'):
        ev("window._x=1"); r = route(t); chk(r['h'], f'8: "{t}" (also a food word) must still get an answer {r}')
    # the comparison phrase from the missed list
    r = route('Ask AI to read this comparison and timing advice'); chk(r['h'] and 'Reading your comparison' in ' '.join(r['b']), f'9: comparison phrase {r}')
    # "add" heard as "had" / "ad" / "and" in front of a shopping-list phrase (Pete's screenshot: "had tea bags to my shopping list")
    ev("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s);})()")
    for t in ('had tea bags to my shopping list', 'ad 2 tea bags to my shopping list', 'and tea bags to my shopping list'):
        ev("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s);})()"); r = route(t); names = ev("mhShopLoad().items.map(i=>i.name.toLowerCase())")
        chk(r['h'] and any('tea bags' in n for n in names), f'11: "{t}" did not add tea bags {r} {names}')
    ev("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s);})()"); r = route('had a lovely day'); chk(not ev("mhShopLoad().items.length"), '12: an unrelated sentence starting with "had" put something on the list')
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
