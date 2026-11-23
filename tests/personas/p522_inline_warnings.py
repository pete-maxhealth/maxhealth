"""Persona 522: inline warning lines are noticed (Pete 21 Nov). Red/amber warning lines (⚠ text, known error slots) become a visible box with role=alert,
in dark and light, text unchanged; ordinary red text (a "g over" span, a Delete button, a metric value) is NOT boxed; a slot filled later is boxed too.
Neighbours: stock form, shopping list, combo suggestions. NOT covered: every call site on the phone."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for th in ('dark', 'light'):
        pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(1200)
        ev("state.onboarded=true;saveState();document.getElementById('onboardingOverlay')?.remove()")
        if th == 'light': ev("document.documentElement.setAttribute('data-theme','light')")
        ev("""(()=>{const h=document.createElement('div');h.id='t522';h.style.cssText='position:fixed;inset:0;z-index:99999;background:var(--bg);padding:12px;overflow:auto';
          h.innerHTML=`<div id="w1" style="font-size:12px;color:var(--red);margin-top:4px;">⚠ Name needed before saving</div>
          <div id="w2" style="font-size:11px;color:var(--yellow);">⚠ Careful: this replaces the stock</div>
          <div id="w3" data-err style="font-size:12px;color:var(--red);display:none;"></div>
          <div id="n1" style="font-size:13px;color:var(--red);">12g over your 20g ceiling</div>
          <button id="n2" style="color:var(--red);">Delete</button>
          <div id="n3" style="font-size:20px;color:var(--red);">42</div>`;document.body.appendChild(h)})()""")
        pg.wait_for_timeout(300)
        cl = lambda i: ev(f"document.getElementById('{i}').className")
        chk('mh-warnbox' in cl('w1'), f'{th}: red warning not boxed'); chk('mh-warn-amber' in cl('w2'), f'{th}: amber warning not amber')
        for n in ('n1', 'n2', 'n3'): chk('mh-warnbox' not in cl(n), f'{th}: ordinary red text {n} boxed')
        ev("const e=document.getElementById('w3');e.textContent='Enter a number';e.style.display='block'"); pg.wait_for_timeout(300)
        chk('mh-warnbox' in cl('w3'), f'{th}: late-filled error slot not boxed')
        r = ev("""(()=>{const e=document.getElementById('w1'),c=getComputedStyle(e),p=document.createElement('i');p.style.color=getComputedStyle(document.documentElement).getPropertyValue('--red');document.body.appendChild(p);const red=getComputedStyle(p).color;p.remove();
          return {col:c.color===red,bord:c.borderTopColor===red,fs:c.fontSize,txt:e.textContent,role:e.getAttribute('role')}})()""")
        chk(r['col'] and r['bord'], f'{th}: not red: {r}'); chk(r['fs'] == '14px' and r['role'] == 'alert', f'{th}: size/role {r}'); chk(r['txt'] == '⚠ Name needed before saving', f'{th}: text changed')
        # error text put into a screen by code is boxed, and un-boxed when the same element shows a real answer
        ev("const o=document.createElement('div');o.id='e1';document.getElementById('t522').appendChild(o)")
        ev("document.getElementById('e1').textContent=\"Couldn't generate summary: Not allowed\""); pg.wait_for_timeout(300)
        chk('mh-warnbox' in cl('e1'), f'{th}: error text not boxed')
        ev("document.getElementById('e1').textContent='Your month looked steady, with protein on target.'"); pg.wait_for_timeout(300)
        chk('mh-warnbox' not in cl('e1'), f'{th}: real answer left boxed')
        ev("document.getElementById('e1').textContent='Error handling in the kitchen: a long, real answer that merely starts with a word. '.repeat(8)"); pg.wait_for_timeout(300)
        chk('mh-warnbox' not in cl('e1'), f'{th}: long answer boxed')
        for txt, want in (('Enter a keyword to search.', True), ('Enter both values for between.', True), ('An AI provider (Claude or OpenAI) is required to inspect device files. Configure one in Settings.', True), ('Enter amount above', False)):
            ev("document.getElementById('e1').textContent=" + __import__('json').dumps(txt)); pg.wait_for_timeout(300)
            chk(('mh-warnbox' in cl('e1')) == want, f'{th}: validation text {txt[:24]!r} boxed={not want}')
        pg.screenshot(path=f'/tmp/p522_{th}.png')
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
