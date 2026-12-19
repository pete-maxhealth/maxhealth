# p794 (19 Dec 2026): History "Select days": tick several past days (not next to each other) and give them all one day type and tags. Existing tags stay, unticked days are untouched, Undo restores, it survives a reload, and guards are loud.
import sys; sys.path.insert(0, 'tests/personas')
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
def chk(c, m):
    if not c: f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200)
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay').style.display='none'"); page.reload(); page.wait_for_timeout(1200)
    ev("""(() => { const p = n => String(n).padStart(2,'0'), ds = [];
      for (let k = 1; k <= 6; k++) { const d = new Date(Date.now() - k * 864e5); ds.push(p(d.getDate()) + '/' + p(d.getMonth()+1) + '/' + String(d.getFullYear()).slice(2)); }
      state.history = ds.map((date, k) => ({ date, log: [{ id: 8000000 + k, description: 'Meal ' + k, amount: '100g', kcal: 500, protein: 30, carbs: 5, fat: 30, time: '12:00' }], totals: { kcal: 500, protein: 30, carbs: 5, fat: 30 }, notes: k === 1 ? 'Illness' : '' }));
      state.todayLog = []; saveState(); window._ds = ds; })()""")
    ds = ev("window._ds")
    ev("histFilter='all'; switchTabById('hist')"); page.wait_for_timeout(400); ev("renderHistory()"); page.wait_for_timeout(300)
    chk('Select days' in ev("document.getElementById('histSelectRow').textContent"), 'no "Select days" link on History')
    ev("toggleHistDayMode()"); page.wait_for_timeout(200)
    chk(ev("getComputedStyle(document.querySelector('.hist-day-cb')).display") != 'none', 'day tick boxes not shown in Select days mode')
    # guards first
    ev("histBulkApply()"); chk('Tick at least one day' in ev("document.getElementById('histSelectRow').textContent"), 'no message when applying with no days ticked')
    # tick days 1, 2 (adjacent) and 5 (not adjacent) by tapping the day header
    for d in (ds[1], ds[2], ds[5]): ev(f"histHeaderTap(0,'{d}')")
    chk(ev("_histDaySel.size") == 3, 'tapping a day header in Select days mode did not tick it')
    chk(not ev("document.querySelector('#histBody0').classList.contains('open')"), 'tapping a header opened the day instead of ticking it')
    ev("histBulkApply()"); chk('Choose a day type or at least one tag' in ev("document.getElementById('histSelectRow').textContent"), 'no message when nothing chosen')
    chk(ev("!!document.querySelector('#histSelectRow [role=alert]')"), 'the warning is not a prominent alert')
    ev("histBulkType('occasion'); histBulkTag('Treatment'); histBulkTag('Travel')")
    ev("histBulkApply()"); page.wait_for_timeout(300)
    page.get_by_text('Apply', exact=True).last.click(); page.wait_for_timeout(500)
    def day(d): return ev(f"(() => {{ const x = state.history.find(h => h.date === '{d}'); return {{ mode: x.mode || null, notes: x.notes || '' }}; }})()")
    for d in (ds[1], ds[2], ds[5]):
        x = day(d); chk(x['mode'] == 'occasion' and 'Treatment' in x['notes'] and 'Travel' in x['notes'], f'{d} not updated: {x}')
    chk('Illness' in day(ds[1])['notes'], 'the existing Illness tag was removed from a day')
    for d in (ds[0], ds[3], ds[4]):
        x = day(d); chk(x['notes'] == '' and x['mode'] in (None, 'standard'), f'unticked day {d} was changed: {x}')
    chk(not ev("_histDayMode"), 'Select days mode stayed on after applying')
    # reload persists
    page.reload(); page.wait_for_timeout(1500)
    chk('Treatment' in day(ds[5])['notes'], 'change lost after reload')
    # tags only (no type): day stays standard/occasion by tag rules; holiday type keeps tags
    ev("switchTabById('hist'); histFilter='all'; renderHistory()"); page.wait_for_timeout(300)
    ev("toggleHistDayMode(); histDayToggle('%s', true); histBulkType('holiday'); histBulkApply()" % ds[3]); page.wait_for_timeout(300)
    page.get_by_text('Apply', exact=True).last.click(); page.wait_for_timeout(500)
    x = day(ds[3]); chk(x['mode'] == 'holiday' and x['notes'].startswith('holiday'), f'holiday not set: {x}')
    # undo
    page.get_by_text('Undo', exact=True).last.click(); page.wait_for_timeout(400)
    x = day(ds[3]); chk(x['mode'] in (None, 'standard') and x['notes'] == '', f'Undo did not restore the day: {x}')
    # cancel clears
    ev("toggleHistDayMode(); histDayToggle('%s', true)" % ds[0]); ev("toggleHistDayMode()")
    chk(ev("_histDaySel.size") == 0 and not ev("_histDayMode"), 'Cancel did not clear the selection')
    # the older entry select mode still works
    ev("toggleHistSelectMode()"); chk(ev("document.getElementById('histEntries').classList.contains('hist-selecting')") and not ev("_histDayMode"), 'entry Select mode broken')
    # German: the panel text is translated, not English
    import json as _j
    de = _j.load(open('lang/de.json', encoding='utf-8'))
    ev("localStorage.setItem('mh_lang','de')"); page.reload(); page.wait_for_timeout(2500)
    ev("switchTabById('hist'); histFilter='all'; renderHistory(); toggleHistDayMode(); histDayToggle('%s', true)" % ds[0]); page.wait_for_timeout(1200)
    txt = ev("document.getElementById('histSelectRow').textContent")
    for k in ('Select all shown', 'Add tags (the days keep the tags they already have)'):
        chk(de[k] in txt, 'not translated in German: ' + k)
    chk('Auf 1 Tag anwenden' in txt, 'Apply button not translated in German')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
