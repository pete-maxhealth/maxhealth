"""Persona 696 (v3.10.1726): search History. Type a word: only days with a matching meal, ingredient or note stay, matches are marked and the days open; ✕ clears; the range still applies with a link to search all; undo (clear) restores the list; survives reload of the list; Max 'find X in my history' opens it."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in [(360, 560), (412, 740)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        ev("switchTab('log',document.getElementById('maintab-log')); switchSubTab('log','hist'); setHistFilter('all', document.querySelector('.hist-filter-btn:last-child'))"); pg.wait_for_timeout(400)
        full = ev("document.querySelectorAll('#histEntries .hist-day').length")
        chk(full > 2, f'{w}: demo has history days ({full})')
        word = ev("""(() => { for (const d of state.history) for (const e of (d.log||[])) { const t = String(e.description||'').split(/\\s+/).find(x => x.length > 4 && /^[a-z]+$/i.test(x)); if (t) return t.toLowerCase(); } return ''; })()""")
        chk(bool(word), f'{w}: a word to search for')
        pg.fill('#histSearch', word); pg.wait_for_timeout(300)
        r = ev("({days: document.querySelectorAll('#histEntries .hist-day').length, hits: document.querySelectorAll('.hist-entry.hist-hit').length, open: document.querySelectorAll('.hist-day-body.open').length, cnt: document.getElementById('histSearchCount').textContent})")
        chk(0 < r['days'] <= full and r['hits'] > 0 and r['open'] == r['days'], f'{w}: search "{word}": {r}')
        chk(ev("[...document.querySelectorAll('.hist-entry.hist-hit')].every(e => e.textContent.toLowerCase().includes(%r))" % word), f'{w}: marked lines contain the word')
        pg.fill('#histSearch', 'zzzqqq'); pg.wait_for_timeout(200)
        chk('Nothing in History matches your search' in ev("document.getElementById('histEntries').textContent"), f'{w}: no-match message')
        ev("histSetQuery(%r)" % word); ev("setHistFilter('week', document.querySelector('.hist-filter-btn'))"); pg.wait_for_timeout(200)
        chk('Search all history' in ev("document.getElementById('histSearchInfo').textContent"), f'{w}: range note with a Search all link')
        ev("document.querySelector('#histSearchInfo span[onclick]').click()"); pg.wait_for_timeout(200)
        chk(ev("document.querySelector('.hist-filter-btn.active').textContent.trim()") == 'All' and ev("document.getElementById('histSearchInfo').textContent") == '', f'{w}: Search all link switches range to All')
        ev("histSetQuery('')"); pg.wait_for_timeout(200)
        chk(ev("document.getElementById('histSearch').value") == '' and ev("document.querySelectorAll('.hist-entry.hist-hit').length") == 0, f'{w}: clear removes marks')
        ev("setHistFilter('all', document.querySelector('.hist-filter-btn:last-child'))"); pg.wait_for_timeout(200)
        chk(ev("document.querySelectorAll('#histEntries .hist-day').length") == full, f'{w}: list restored after clearing')
        ev("switchSubTab('log','log')"); ev("MH_MAX_GAGS.find(g => g.k === 'find').go(['', %r, 'history'])" % word); pg.wait_for_timeout(900)
        chk(ev("document.getElementById('histSearch').value") == word and ev("document.getElementById('view-hist').classList.contains('active')"), f'{w}: Max find in my history opens History with the word')
        ctx.close()
    chk(not errs, 'page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
