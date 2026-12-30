"""Persona 845 (v3.10.1957): the lines Pete's not-heard list showed on 30 Dec are now understood: joined wake word, "watercard", a mishearing of "show", carbs last week, water reminder on/off, "for slices of ..." with a did-you-mean."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block', permissions=['notifications']); page = ctx.new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("""state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none';
      localStorage.setItem(LIBRARY_KEY, JSON.stringify([{id:'3',name:'Heylo Seeded Bread',portion:'1 slice',kcal:60,protein:5,fat:2,carbs:2}])); 0""")
    say = lambda t: ev("t=>{const r=mhMaxRoute(t); return {h:r.handled, rows:r.rows||[], t:(r.bubbles||[]).map(b=>b.text).join(' / ')}}", t)
    for p, want in [('hey Max had the watercard', 'Showing the water card'), ('IMAX short the watercard', 'Showing the water card'), ("I'm in a carbs that I have last week", 'week'), ('how much protein did i have last week', 'week')]:
        r = say(p)
        if not r['h'] or want not in r['t'] and 'no logged days' not in r['t']: f.add('BUG', f'{p!r}: {r}')
    r = say('hey Max ad for slices of Halo seated red')
    if r['rows'] != ['Heylo Seeded Bread']: f.add('BUG', f'bread: {r}')
    r = say('turn water notification reminder on')
    perm = ev("Notification.permission")
    on = ev("getNotifPrefs().water")
    if perm == 'granted' and on is not True: f.add('BUG', f'reminder not on: {r}')
    if perm != 'granted' and 'not allowed' not in r['t']: f.add('BUG', f'no permission message: {r}')
    r = say('turn water reminder off')
    if ev("getNotifPrefs().water") is not False or 'off' not in r['t']: f.add('BUG', f'reminder not off: {r}')
    r = say('add 2 slices of ham to my shopping list')
    if 'shopping list' not in r['t']: f.add('BUG', f'shopping phrase caught by the slices rule: {r}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
