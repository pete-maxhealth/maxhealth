"""Persona 710 (Premium Max, 10 Dec 2026, sales story 7, graphic half): "create a graphic of my weight and carbs for the last 30 days" opens Compare Metrics with those metrics and that period (the app's own chart, not AI-drawn); the nearest period button is used; unknown words fall through; free Max explains and opens nothing; at most 4 metrics.
NOT covered: the image download itself (existing Export chart image button), the microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(1200)
    out = lambda: ev("document.getElementById('mhMaxOut').innerText")
    shown = lambda: ev("getComputedStyle(document.getElementById('multiMetricOverlay')).display") != 'none'
    act = lambda: ev("[...document.querySelectorAll('#mmPeriodBtns .trends-filter-btn.active')].map(b=>b.textContent.trim())")
    say('create a graphic of my weight and carbs for the last 30 days'); chk('premium' in out().lower() and not shown(), '1: free should explain and open nothing: ' + out()[:120])
    ev("localStorage.setItem('mh_premium_preview','1')")
    say('create a graphic of my weight and carbs for the last 30 days')
    chk(shown() and ev("_mmSelectedMetrics") == ['weight', 'carbs'] and act() == ['30 Days'], '2: premium opens Compare Metrics: ' + str(ev("_mmSelectedMetrics")) + str(act()) + str(shown()))
    chk(ev("!!_mmChart"), '2b: a chart is drawn')
    ev("document.getElementById('multiMetricOverlay').style.display='none'")
    say('make a chart of protein, steps and sleep for the last week')
    chk(shown() and ev("_mmSelectedMetrics") == ['protein', 'steps', 'sleep'] and act() == ['7 Days'], '3: week: ' + str(ev("_mmSelectedMetrics")) + str(act()))
    ev("document.getElementById('multiMetricOverlay').style.display='none'")
    say('make a chart of weight over the last 3 months'); chk(act() == ['90 Days'] and ev("_mmSelectedMetrics") == ['weight'], '4: 3 months -> 90 Days: ' + str(act()))
    ev("document.getElementById('multiMetricOverlay').style.display='none'")
    say('create a graphic of my weight and carbs and protein and steps and sleep for last month'); chk(len(ev("_mmSelectedMetrics")) == 4, '5: capped at 4 metrics: ' + str(ev("_mmSelectedMetrics")))
    ev("document.getElementById('multiMetricOverlay').style.display='none'")
    say('create a graphic of my feelings'); chk(not shown(), '6: unknown words open nothing')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
