"""Persona 630: the Insights "Coach (Premium, coming soon)" preview card. It sits second on Trends (after "This week at a glance"),
says plainly it is an example not the user's data, links only to Register interest (never the Premium page), can be hidden and restored
with the standard controls and from Settings, survives a reload, is in the Filter's Patterns group and in search. Screenshots /tmp/p630_*.png."""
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
    txt = ev("document.getElementById('coachCard').textContent")
    for want in ('Coach (Premium, coming soon)', 'do not have access to a human one', 'EXAMPLE NOTE (NOT YOUR DATA)', 'Register interest'):
        if want not in txt: f.add('BUG', f'card text missing {want!r}: {txt[:200]!r}')
    hrefs = ev("[...document.querySelectorAll('#coachCard a')].map(a=>a.href)")
    if hrefs != ['https://tally.so/r/Dq2AQ5']: f.add('BUG', f'only the Register interest link is allowed: {hrefs}')
    if ev("/premium\\.html/.test(document.getElementById('coachCard').innerHTML)"): f.add('BUG', 'card must not link to the Premium page')
    order = ev("getGenericOrder('trends')")
    if order[:2] != ['trends-digest', 'trends-coach']: f.add('BUG', f'Coach should be second on Trends: {order}')
    # hide / restore with the standard hidden list
    ev("saveGenericHidden('trends',['trends-coach']); applyGenericOrder('trends')"); page.wait_for_timeout(300)
    if ev("getComputedStyle(document.getElementById('coachCard')).display") != 'none': f.add('BUG', 'hide did not hide the card')
    if ev("getComputedStyle(document.getElementById('digestCard')).display") == 'none': f.add('BUG', 'hiding Coach hid the digest too')
    ev("saveGenericHidden('trends',[]); applyGenericOrder('trends')"); page.wait_for_timeout(300)
    if ev("getComputedStyle(document.getElementById('coachCard')).display") == 'none': f.add('BUG', 'restore did not show the card')
    # Settings switch both ways, and it survives a reload
    ev("switchTab('settings')"); page.wait_for_timeout(600); ev("mhDigestSettingLoad()")
    if ev("document.getElementById('settingCoachOn').checked") is not True: f.add('BUG', 'Settings switch should be on when the card is shown')
    ev("const c=document.getElementById('settingCoachOn'); c.checked=false; mhCoachSettingSave()")
    if 'trends-coach' not in ev("getGenericHidden('trends')"): f.add('BUG', 'Settings off did not hide the card')
    page.reload(); page.wait_for_timeout(2000); ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(600)
    if ev("getComputedStyle(document.getElementById('coachCard')).display") != 'none': f.add('BUG', 'hidden state lost after a reload')
    ev("switchTab('settings')"); page.wait_for_timeout(600); ev("mhDigestSettingLoad()")
    if ev("document.getElementById('settingCoachOn').checked") is not False: f.add('BUG', 'Settings switch should be off after reload when hidden')
    ev("const c=document.getElementById('settingCoachOn'); c.checked=true; mhCoachSettingSave()")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(500)
    if ev("getComputedStyle(document.getElementById('coachCard')).display") == 'none': f.add('BUG', 'Settings on did not show the card')
    # Filter group + search
    if 'coachCard' not in ev("mhTrendsGroupDefs().patterns.ids"): f.add('BUG', 'Coach not in the Patterns filter group')
    if not ev("SITE_SEARCH_SETTINGS.some(x => x.key === 'trends-coach' && /coach/i.test(x.label))"): f.add('BUG', 'Coach not searchable')
    # translated, with no English left on the card
    for lc, want in (('de', 'Coach (Premium, bald verfügbar)'), ('fr', 'Coach (Premium, bientôt disponible)'), ('tr', 'Koç (Premium, yakında)')):
        ev(f"localStorage.setItem('mh_lang','{lc}')"); page.reload(); page.wait_for_timeout(2500)
        ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
        t = ev("document.getElementById('coachCard').textContent")
        if want not in t: f.add('BUG', f'{lc}: title not translated: {t[:120]!r}')
        if 'EXAMPLE NOTE' in t or 'What the Coach will read' in t or 'Register interest' in t: f.add('BUG', f'{lc}: English left on the card: {t[:200]!r}')
    ev("localStorage.removeItem('mh_lang')"); page.reload(); page.wait_for_timeout(2000)
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(600)
    # no card is wider than the screen
    if ev("document.getElementById('coachCard').scrollWidth > document.getElementById('coachCard').clientWidth + 1"): f.add('BUG', 'Coach card overflows sideways')
    ev("document.getElementById('coachCard').scrollIntoView()")
    for theme in ('light', 'dark'):
        ev(f"document.documentElement.setAttribute('data-theme','{theme}')"); page.wait_for_timeout(300)
        page.screenshot(path=f'/tmp/p630_{theme}.png')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
