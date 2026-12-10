"""Persona 709 (Premium Max, 10 Dec 2026, sales story 6): "run a clinical report for last week and let me read it": free Max keeps its old reply (opens Reports, says it is Premium); Premium builds the same clinical report as Reports > Export from saved data, picks the nearest period (7/14/30/90), shows it in the Max sheet with a Read aloud button that starts and stops speech; no logged days says so; nothing is shared or sent.
NOT covered: the real voice, the microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{window._spoken=[]; window.speechSynthesis.speak=u=>{window._spoken.push(u.text); if(u.onend) setTimeout(u.onend,10)}})()")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(1200)
    out = lambda: ev("document.getElementById('mhMaxOut').innerText")
    fetches = []; pg.on('request', lambda r: fetches.append(r.url) if 'workers.dev' in r.url or 'anthropic' in r.url else None)
    say('run a clinical report for last week and let me read it'); chk('premium' in out().lower() and not ev("!!document.getElementById('mhMaxReportCard')"), '1: free keeps the old reply: ' + out()[:140])
    ev("localStorage.setItem('mh_premium_preview','1')")
    say('run a clinical report for last week and let me read it')
    chk(ev("!!document.getElementById('mhMaxReportCard')") and 'Nutrition Report' in out() and 'last 7 days' in out(), '2: premium shows the report for 7 days: ' + out()[:200])
    chk(ev("document.getElementById('oncologyPeriod').value") == '7', '2b: period 7')
    ev("document.getElementById('mhMaxReportRead').click()"); pg.wait_for_timeout(400)
    chk(len(ev("window._spoken")) >= 1 and any(w in ev("window._spoken.join(' ')") for w in ('eating occasions','protein','kcal','carbs')), '3: Read aloud should speak the report: ' + str(ev("window._spoken"))[:120])
    say('write me a clinical report for the last 3 months'); chk('last 90 days' in out(), '4: 3 months -> 90 days: ' + out()[:120])
    say('generate a doctor report for the past two weeks'); chk('last 14 days' in out() or 'last 7 days' in out(), '4b: two weeks nearest option: ' + out()[:120])
    ev("state.history=[]; state.todayLog=[]"); say('run a clinical report for last week')
    chk('no logged days' in out().lower() and not ev("!!document.getElementById('mhMaxReportCard')"), '5: no data says so: ' + out()[:120])
    chk(not fetches, '6: nothing should be sent anywhere: ' + str(fetches[:2]))
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
