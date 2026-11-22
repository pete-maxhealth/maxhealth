"""Persona 544: Treatment Analysis & Sessions intro text is one short line with the detail behind a "?" (v3.10.1493, Pete 22 Nov: a four-line explanation was too much to digest). Covers: both intro lines short (<= 80 chars visible), each has a "?" that opens the full explanation and closes again, the explanation names Settings -> Treatment Tracking, the tile's own controls still work. NOT covered: the phone."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()")
    ev("document.getElementById('rpt-treatmentcard').style.display='block'; document.getElementById('treatment-sessions-section').style.display='block'; document.getElementById('treatment-analysis-section').style.display='block'; initHelpSlots()")
    for sec in ('treatment-sessions-section', 'treatment-analysis-section'):
        intro = ev("(()=>{const d=document.querySelector('#%s .settings-card > div'); return d? d.cloneNode(true) && (()=>{const c=d.cloneNode(true); c.querySelectorAll('[id^=help-]').forEach(x=>x.remove()); return c.innerText.trim()})() : ''})()" % sec)
        chk(intro and len(intro) <= 80, f'{sec} intro too long ({len(intro)}): {intro}')
        hid = ev("(()=>{const h=document.querySelector('#%s .settings-card [id^=help-]'); return h? h.id : ''})()" % sec)
        chk(hid, f'{sec}: no ? help'); 
        if hid:
            chk(ev("getComputedStyle(document.getElementById('%s')).display" % hid) == 'none', 'help starts closed')
            ev("document.querySelector('#%s .settings-card span[onclick*=help-]').click()" % sec)
            chk(ev("getComputedStyle(document.getElementById('%s')).display" % hid) != 'none', 'help opens')
            if 'sessions' in sec: chk('Treatment Tracking' in ev("document.getElementById('%s').innerText" % hid), 'sessions help names Treatment Tracking')
            ev("document.querySelector('#%s .settings-card span[onclick*=help-]').click()" % sec)
            chk(ev("getComputedStyle(document.getElementById('%s')).display" % hid) == 'none', 'help closes')
    ev("renderTreatmentSessionsPicker()"); chk(ev("document.getElementById('treatment-sessions-content').innerText.length")>0, 'picker still renders')
    for hid, word in (('help-trsess-treat', 'chosen'), ('help-trsess-metric', 'several')):
        chk(ev("!!document.getElementById('%s')" % hid), hid + ' missing')
        chk(ev("getComputedStyle(document.getElementById('%s')).display" % hid) == 'none', hid + ' starts closed')
        ev("document.getElementById('%s').previousElementSibling.click()" % hid); chk(word in ev("document.getElementById('%s').innerText" % hid) and ev("getComputedStyle(document.getElementById('%s')).display" % hid) != 'none', hid + ' opens')
        ev("document.getElementById('%s').previousElementSibling.click()" % hid); chk(ev("getComputedStyle(document.getElementById('%s')).display" % hid) == 'none', hid + ' closes')
    ev("document.querySelector('#treatment-sessions-content button').click()"); chk(ev("document.getElementById('treatment-sessions-content').innerText.length")>0, 'chips still work after help')
    pg.screenshot(path='/tmp/p544.png')
    chk(not errs, f'page errors {errs[:2]}')
print('findings', len(f)); sys.exit(1 if f else 0)
