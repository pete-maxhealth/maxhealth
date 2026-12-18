"""p791 (18 Dec 2026): the phone-to-phone code transfer screen (intro line, long help, the 'Sharing' list of what is shared) shows translated in all eight packs, not English."""
import sys, json, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
INTRO = 'Free. One phone shows codes, the other scans them. You see a preview first.'
LAB = ['🥫 Cupboards & stock', '🛒 Shopping list', '🍲 Recipes', '📚 Food library', '📅 Meals, weight & exercise history', '🏋️ Routines', '💊 Supplements', '🩺 Symptoms', '🧴 Treatments & sessions', '🧪 Lab results', '⚙️ Settings & profile']
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/?xfer=1'); page.wait_for_timeout(2500); ev = page.evaluate
    for code in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        d = json.load(open(f'{root_dir}/lang/{code}.json', encoding='utf-8'))
        ev(f"localStorage.setItem('mh_lang','{code}');0"); page.goto('http://localhost:5757/?xfer=1'); page.wait_for_timeout(3500)
        ev("mhxOpen()"); page.wait_for_timeout(600)
        ev("MHX_SCOPES.forEach(s=>{_mhx.sel[s[0]]=true}); _mhx.showSel=false; mhxRender()"); page.wait_for_timeout(1200)
        txt = ev("document.getElementById('mhXferOverlay').textContent")
        if d.get(INTRO, INTRO) not in txt or INTRO in txt: f.add('BUG', f'{code}: intro not translated')
        h = ev("(()=>{const e=document.getElementById('help-xfer');return e?e.textContent:null})()")
        if not h or 'No internet and no file' in h or 'Nothing is removed' in h: f.add('BUG', f'{code}: long help still English: {(h or "")[:50]!r}')
        for k in LAB:
            if k not in d: f.add('BUG', f'{code}: no label {k}'); continue
            if d[k] not in txt and d[k] != k: f.add('BUG', f'{code}: label not shown translated {k}')
        if 'Cupboards & stock' in txt or 'Lab results' in txt: f.add('BUG', f'{code}: English label left on the transfer screen')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
