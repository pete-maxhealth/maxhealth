"""Persona 546: Settings > About has a "Keep it running" row (v3.10.1496, Pete 23 Nov): battery, autostart and Health Connect steps behind a "?", phone-only note,
found by Settings search ("autostart", "battery"), hidden in the Google Play build (no Termux there), same look as its neighbours in dark and light.
Neighbours: Health Connect sync row, System health, Version, Check for updates still present. NOT covered: a real phone, other languages."""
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
        ev("switchTab && switchTab('manage')"); pg.wait_for_timeout(500)
        ev("document.getElementById('set-about-wrap').scrollIntoView()"); pg.wait_for_timeout(300)
        r = ev("""(()=>{const w=document.getElementById('set-about-wrap');const row=w.querySelector('.mh-keeprunning-row');if(!row)return null;
          const h=document.getElementById('help-keeprunning');const labels=[...w.querySelectorAll('.settings-label')].map(e=>e.textContent.trim());
          const nb=w.querySelector('.settings-row:not(.mh-keeprunning-row)');
          return {vis:!!row.offsetParent,help:h&&h.textContent,hq:!!row.querySelector('span[onclick*="help-keeprunning"]'),labels,cls:row.className,nbcls:nb.className,w:row.getBoundingClientRect().width,sw:document.documentElement.scrollWidth}})()""")
        chk(r is not None, f'{th}: row missing')
        if r:
            chk(r['vis'], f'{th}: row not visible'); chk(r['hq'], f'{th}: no ? button'); chk(r['help'] and 'Unrestricted' in r['help'] and 'autostart' in r['help'].lower() and 'Health Connect' in r['help'], f'{th}: help text missing steps')
            chk(any('Version' in l for l in r['labels']) and any('System health' in l for l in r['labels']), f'{th}: neighbours gone {r["labels"]}')
            chk(r['sw'] <= 391, f'{th}: sideways scroll {r["sw"]}')
        # v3.10.1567: opened "?" text must keep a readable label (was one letter wide beside the long value)
        ev("document.querySelector('.mh-keeprunning-row span[onclick*=\"help-keeprunning\"]').click()"); pg.wait_for_timeout(300)
        lw = ev("(()=>{const r=document.querySelector('.mh-keeprunning-row');const l=r.querySelector('.settings-label');return [l.getBoundingClientRect().width,r.getBoundingClientRect().width,document.documentElement.scrollWidth]})()")
        chk(lw[0] >= lw[1] * 0.6, f'{th}: opened Keep it running label squeezed {lw}'); chk(lw[2] <= 391, f'{th}: sideways scroll when opened {lw}')
        pg.screenshot(path=f'/tmp/p546_open_{th}.png')
        chk(ev("(()=>{const a=document.getElementById('hcOpenBtn');return !!a&&a.offsetParent!==null&&a.getAttribute('href')==='maxedhealth-launcher://healthconnect'&&!!document.getElementById('help-hcopen')})()"), f'{th}: Health Connect Open row missing/wrong')
        chk(ev("!!document.getElementById('set-about-wrap').innerText.match(/Check for updates/i)"), f'{th}: update button gone')
        # search finds About for these words
        for q in ('autostart', 'battery'):
            res = ev(f"SITE_SEARCH_SETTINGS.filter(s=>(s.label.toLowerCase().includes('{q}')||(s.keywords||'').toLowerCase().includes('{q}'))).map(s=>s.key)")
            chk('set-about' in res, f'{th}: search "{q}" does not find About {res}')
        pg.screenshot(path=f'/tmp/p546_{th}.png')
        # Play build hides the row
        ev("localStorage.setItem('mh_play','1')"); pg.reload(); pg.wait_for_timeout(1200)
        ev("switchTab && switchTab('manage')"); pg.wait_for_timeout(500)
        chk(ev("[...document.querySelectorAll('.mh-keeprunning-row')].every(e=>!e.offsetParent)"), f'{th}: row shown in Play build')
    for e in errs: f.add('JS-exception', e)
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
