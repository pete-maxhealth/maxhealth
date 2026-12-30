"""Persona 835 (v3.10.1949): with the Smart pack, emoji at the start of worded buttons become coloured drawings everywhere; other packs get the emoji back; works in another language."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()")
    def go(js='0'):
        ev("const o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; " + js + "; 0"); page.wait_for_timeout(1000)
    words = "()=>[...document.querySelectorAll('button')].filter(b=>b.offsetHeight).map(b=>b.textContent.trim())"
    go("switchTab('dashboard')"); before = ev(words)
    go("setIconPack('smart')"); after = ev(words)
    if not ev("!!document.querySelector('.mh-sb')"): f.add('BUG', 'no buttons changed')
    if len(before) != len(after): f.add('BUG', 'button count changed')
    left = ev("[...document.querySelectorAll('button')].filter(b=>b.offsetHeight && !b.querySelector('.mh-sb') && (m=>m&&MH_SB[m[2]])([...b.childNodes].filter(n=>n.nodeType===3&&n.nodeValue.trim()).map(n=>n.nodeValue.match(MH_SB_RE))[0])).map(b=>b.textContent.trim().slice(0,30))")
    if left: f.add('BUG', f'missed: {left[:5]}')
    page.screenshot(path='/tmp/lay/sb_today.png')
    go("switchTab('log'); switchSubTab('log','library')"); page.screenshot(path='/tmp/lay/sb_lib.png')
    go("switchTab('insights'); switchSubTab('insights','reports')"); page.screenshot(path='/tmp/lay/sb_rep.png')
    go("switchTab('dashboard')"); go("setIconPack('classic')"); back = ev(words)
    if ev("!!document.querySelector('.mh-sb')"): f.add('BUG', 'drawings left after leaving Smart')
    strip = lambda l: [' '.join(x.split()) for x in l if x != '←']
    if strip(back) != strip(before): f.add('BUG', f'words not restored: {[x for x in strip(back) if x not in strip(before)][:4]}')
    go("setIconPack('smart')"); ev("mhLangSet('es'); 0"); page.wait_for_timeout(3000); go("switchTab('dashboard')")
    es = ' | '.join(ev(words))
    if 'Export now' in es or 'How it works' in es: f.add('BUG', f'not translated with Smart: {es[:200]}')
    if not ev("!!document.querySelector('.mh-sb')"): f.add('BUG', 'no drawings in Spanish')
    page.screenshot(path='/tmp/lay/sb_es.png')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
