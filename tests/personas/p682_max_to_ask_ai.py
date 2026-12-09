"""Persona 682 (v3.10.1694): an open question Max cannot answer goes to Reports with the question in the Ask AI box; nothing is sent.
Commands and short nonsense still say 'did not catch'. NOT covered: a real AI answer (needs a key or licence)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(1500)
    Q = 'With my condition and my sleep being a bit short, how much does it matter?'
    say(Q)
    chk(ev("(document.getElementById('rptAskInput')||{}).value") == Q, '1: question is in the Ask AI box')
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'none', '2: Max sheet closed')
    chk(ev("document.getElementById('rptAskInput').offsetParent !== null"), '3: Ask box visible on Reports')
    chk('ask ai' in ev("document.body.innerText").lower() and 'premium' in ev("document.body.innerText").lower(), '4: message mentions Ask AI and Premium')
    ev("document.getElementById('rptAskInput').value=''")
    say('open the pod bay doors'); chk(ev("document.getElementById('rptAskInput').value") == '', '5: command-like phrase is not sent to Ask AI')
    say('purple monkey dishwasher'); chk('did not catch' in ev("document.getElementById('mhMaxOut').innerText").lower(), '6: short nonsense still falls through')
    ev("document.getElementById('rptAskInput').value=''")
    say('how is my protein average this week'); chk(ev("document.getElementById('rptAskInput').value") == '', '7: handled questions are not diverted')
    chk(not errs, '8: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
