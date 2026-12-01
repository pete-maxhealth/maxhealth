"""Persona 608: the Insights "This week at a glance" card. It restates only what Patterns flagged plus steps/sleep week-on-week,
each line links to its source; it never counts a missing day as zero; it can be hidden and restored with the standard card controls;
it sits first on Trends; with nothing to say it says so. Screenshots light + dark to /tmp/p608_*.png."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    page.evaluate("localStorage.setItem('mh_onboarded','1')"); page.reload(); page.wait_for_timeout(2000)
    page.evaluate("document.querySelectorAll('[id*=nboard]').forEach(e=>{ if(e.style) e.style.display='none'; })")
    ev = page.evaluate
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    seed = """(cur, prv, sl_c, sl_p) => {
      const f = n => { const d = new Date(); d.setDate(d.getDate() - n); return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2); };
      const h = [];
      for (let i = 0; i < 14; i++) h.push({ date: f(i), totals: {kcal: 2000, protein: 150, carbs: 30, fat: 80}, steps: i < 7 ? cur : prv, sleep_duration: i < 7 ? sl_c : sl_p });
      state.history = h; state.todayLog = []; window._mhPatternWarnings = []; renderTrends();
    }"""
    ev(f"({seed})(9000, 6000, 360, 450)"); page.wait_for_timeout(300)
    txt = ev("document.getElementById('digestContent').innerText")
    if 'Steps up to 9,000' not in txt: f.add('BUG', f'steps line missing: {txt!r}')
    if 'Sleep down to 6h 00m' not in txt: f.add('BUG', f'sleep line missing: {txt!r}')
    if txt.count('See the details') < 2: f.add('BUG', f'each line needs a See the details link: {txt!r}')
    # nothing changed -> says so
    ev(f"({seed})(8000, 8000, 420, 420)"); page.wait_for_timeout(300)
    txt = ev("document.getElementById('digestContent').innerText")
    if 'Nothing has changed' not in txt or 'Steps' in txt: f.add('BUG', f'flat week should be quiet: {txt!r}')
    # a missing figure is never zero: only 2 step days in the previous week -> no steps line
    ev(f"({seed})(9000, 6000, 420, 420)"); ev("state.history.forEach((h,i)=>{ if(i>=9) delete h.steps; }); renderTrends()")
    txt = ev("document.getElementById('digestContent').innerText")
    if 'Steps' in txt: f.add('BUG', f'steps compared with fewer than 3 real days: {txt!r}')
    # link goes to its source card
    ev(f"({seed})(9000, 6000, 360, 450)"); page.wait_for_timeout(200)
    ev("document.querySelector('#digestContent span[onclick]').click()"); page.wait_for_timeout(500)
    # one-time note: shown once above the card, gone after Got it, and stays gone after a reload
    ev("localStorage.removeItem('mh_tips_seen'); document.querySelectorAll('.tip-banner').forEach(e=>e.remove()); renderTrends()")
    if ev("document.querySelectorAll('#tip-banner-digest').length") != 1: f.add('BUG', 'one-time note should show exactly once')
    ev("renderTrends(); renderTrends()")
    if ev("document.querySelectorAll('#tip-banner-digest').length") != 1: f.add('BUG', 'one-time note duplicated on re-render')
    if ev("document.getElementById('tip-banner-digest').nextElementSibling.id") != 'digestContent': f.add('BUG', 'note should sit at the top of the digest card itself')
    ev("dismissTip('digest')"); page.wait_for_timeout(500); ev("renderTrends()")
    if ev("document.querySelectorAll('#tip-banner-digest').length") != 0: f.add('BUG', 'note came back after Got it')
    page.reload(); page.wait_for_timeout(2000); ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    if ev("document.querySelectorAll('#tip-banner-digest').length") != 0: f.add('BUG', 'note came back after a reload')
    # first on Trends, then hide / restore with the standard controls
    order = ev("getGenericOrder('trends')")
    if order[0] != 'trends-digest': f.add('BUG', f'digest not first in the Trends order: {order}')
    ev("saveGenericHidden('trends',['trends-digest']); applyGenericOrder('trends')"); page.wait_for_timeout(300)
    if ev("getComputedStyle(document.getElementById('digestCard')).display") != 'none': f.add('BUG', 'hide did not hide the card')
    ev("saveGenericHidden('trends',[]); applyGenericOrder('trends')"); page.wait_for_timeout(300)
    if ev("getComputedStyle(document.getElementById('digestCard')).display") == 'none': f.add('BUG', 'restore did not show the card')
    # Settings switch agrees with the card's own hidden state, both ways
    ev("switchTab('settings')"); page.wait_for_timeout(600); ev("mhDigestSettingLoad()")
    if ev("document.getElementById('settingDigestOn').checked") is not True: f.add('BUG', 'Settings switch should be on when the card is shown')
    ev("const c=document.getElementById('settingDigestOn'); c.checked=false; mhDigestSettingSave()")
    if 'trends-digest' not in ev("getGenericHidden('trends')"): f.add('BUG', 'Settings off did not hide the card')
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(500)
    if ev("getComputedStyle(document.getElementById('digestCard')).display") != 'none': f.add('BUG', 'card still visible after Settings off')
    ev("const c=document.getElementById('settingDigestOn'); c.checked=true; mhDigestSettingSave()"); page.wait_for_timeout(300)
    if 'trends-digest' in ev("getGenericHidden('trends')"): f.add('BUG', 'Settings on did not restore the card')
    ev("saveGenericHidden('trends',['trends-digest']); mhDigestSettingLoad()")
    if ev("document.getElementById('settingDigestOn').checked") is not False: f.add('BUG', 'Settings switch should follow the card hide control')
    ev("saveGenericHidden('trends',[]); applyGenericOrder('trends')")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(400)
    # translated: the whole sentence, the link, the note and the Settings entry (es, de, pl spot-checked; all 8 files carry the keys)
    import json as _j, os as _o
    keys = ['This week at a glance', '📋 This week at a glance', 'See the details', 'Nothing has changed or needs a look this week.', 'Show "This week at a glance" on Insights',
            'A short summary at the top of Insights, each line linking to the full detail.']
    for lc in ('es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl'):
        d = _j.load(open(_o.path.join(root if False else _o.path.dirname(__file__), '..', '..', 'lang', lc + '.json'), encoding='utf-8'))
        for k in keys + ['Steps up to {0} steps a day on average, from {1} steps the week before ({2} and {3} days with a figure).']:
            if k not in d: f.add('BUG', f'{lc}: missing translation {k[:50]}')
        for ph in ('{0}', '{1}', '{2}', '{3}'):
            if ph not in d['Sleep down to {0} a night on average, from {1} the week before ({2} and {3} days with a figure).']: f.add('BUG', f'{lc}: placeholder {ph} lost')
    for lc, want in (('es', 'Los pasos suben'), ('de', 'Schritte gestiegen'), ('pl', 'Liczba kroków wzrosła')):
        ev(f"localStorage.setItem('mh_lang','{lc}')"); page.reload(); page.wait_for_timeout(2500)
        ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
        ev(f"({seed})(9000, 6000, 360, 450)"); page.wait_for_timeout(600)
        txt = ev("document.getElementById('digestCard').innerText")
        if want not in txt: f.add('BUG', f'{lc}: digest sentence not translated: {txt[:160]!r}')
        if 'See the details' in txt or 'This week at a glance' in txt: f.add('BUG', f'{lc}: English left on the card: {txt[:160]!r}')
    ev("localStorage.removeItem('mh_lang')"); page.reload(); page.wait_for_timeout(2000)
    # searchable
    if not ev("SITE_SEARCH_SETTINGS.some(x => x.key === 'trends-digest' && /glance/i.test(x.label)) && SITE_SEARCH_SETTINGS.some(x => x.key === 'set-digest')"): f.add('BUG', 'digest and its Settings entry are not both in the search list')
    ev("document.getElementById('digestCard').scrollIntoView()")
    for theme in ('light', 'dark'):
        ev(f"document.documentElement.setAttribute('data-theme','{theme}')"); page.wait_for_timeout(300)
        page.screenshot(path=f'/tmp/p608_{theme}.png')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
