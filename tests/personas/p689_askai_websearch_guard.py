"""Persona 689 (v3.10.1706): a prompt that asks for live web search (GBM trial watch) is not sent from Ask AI; it is explained and copied. A normal question still goes to the AI."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
P = "Please run a clinical trial watch for GBM as of 9 December 2026. Search ClinicalTrials.gov and the ISRCTN registry. Use real web search, don't invent studies."
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(3000)
    ev("window._sent = 0; const o = window.callHealthAI; window.callHealthAI = function(){ window._sent++; return Promise.resolve({ok:true, text:'fake answer'}); }")
    ev('window._sent = 0'); ev(f"document.getElementById('rptAskInput').value = {P!r}; askReportsAI()"); pg.wait_for_timeout(800)
    t = ev("document.getElementById('rpt-ask-text').textContent")
    chk('web search' in t and 'Nothing was sent' in t, '1: explains: ' + t[:120])
    chk(ev("window._sent") == 0, '2: nothing sent to the AI')
    chk(ev("document.getElementById('rptAskBtn').disabled") is False, '3: button not stuck')
    ev("document.getElementById('rptAskInput').value = 'How has my protein average moved this month?'; askReportsAI()"); pg.wait_for_timeout(1500)
    chk(ev("window._sent") >= 1, '4: normal question still goes to the AI')
    chk(not errs, '5: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
