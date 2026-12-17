"""Persona 764 (v3.10.1854): the "Listening for Hey Max" note is one line, never wider than the screen and never two lines deep (Pete, 17 Dec: a black band over the Weight card); what the phone heard shows for 6 seconds and then the note drops back to just "Listening".
NOT covered: a real microphone; real phone."""
import sys, json, base64, time; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    long = 'I think we are not sure now to glass of Kentucky and then some more words about nothing at all really ' * 2
    ev("mhMaxListenNote(true)"); ev("window._mhListenLast=%s; window._mhListenLastAt=Date.now(); mhMaxListenNote(true)" % json.dumps(long)); pg.wait_for_timeout(200)
    r = ev("(()=>{const e=document.getElementById('mhListenNote').getBoundingClientRect(); return {w:e.width,h:e.height,right:e.right,txt:document.getElementById('mhListenNote').textContent}})()")
    chk(r['h'] < 34, f'1: the note is more than one line deep ({r["h"]}px)')
    chk(r['right'] <= 360 - 90, f'2: the note runs too far right ({r["right"]}px of 360)')
    chk('heard' in r['txt'], '3: the heard text is not shown straight after a phrase')
    pg.wait_for_timeout(6600)
    txt = ev("document.getElementById('mhListenNote').textContent"); chk('heard' not in txt and 'Listening' in txt, f'4: the heard text did not clear after 6 s: {txt[:60]!r}')
    chk(not errs, f'5: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
