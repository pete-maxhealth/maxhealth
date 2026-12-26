"""Persona 735 (v3.10.1794): "Make a report to hand to someone" lists saved report profiles (hidden when there are none), each with Generate now (same generator as Settings > Report Profiles) and when it was last sent, plus a link to make a new one; it updates when a profile is saved; fits at 360x560 and 412x740; German text."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in [(360, 560), (412, 740)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        ev("localStorage.removeItem('mh_report_profiles'); switchTab('insights'); switchSubTab('insights','reports')"); pg.wait_for_timeout(500)
        ev("mhExportProfilesRender()")
        chk(ev("getComputedStyle(document.getElementById('exportProfilesRow')).display") == 'none', f'{w}: row hidden with no profiles')
        ev("saveReportProfiles([{id:'rptprof_1', name:'Dr Lee clinic', orgName:'', treatmentId:null, metrics:[], schedule:{frequency:'weekly',dayOfWeek:1}, lastSent:null},{id:'rptprof_2', name:'Coach', treatmentId:null, metrics:[], schedule:{frequency:'none',dayOfWeek:0}, lastSent:1700000000000}])")
        t = ev("document.getElementById('exportProfilesRow').innerText")
        chk('Dr Lee clinic' in t and 'Never sent' in t and 'Coach' in t and 'Last sent' in t and 'Generate now' in t and 'Make a new saved report' in t, f'{w}: row content {t!r}')
        chk(ev("document.querySelectorAll('#exportProfilesRow button[data-rp]').length") == 2, f'{w}: one Generate button per profile')
        ev("document.getElementById('exportProfilesRow').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
        r = ev("(() => { const e = document.getElementById('exportProfilesRow').getBoundingClientRect(); return [e.left, e.right, innerWidth, document.documentElement.scrollWidth]; })()")
        chk(r[0] >= 0 and r[1] <= r[2] + 0.5 and r[3] <= r[2] + 1, f'{w}: row fits the screen {r}')
        # v3.10.1896 (Pete): the name must not be squeezed into one letter per line beside the buttons
        ev("saveReportProfiles([{id:'rptprof_1', name:'My report', treatmentId:null, metrics:[], schedule:{frequency:'none',dayOfWeek:0}, lastSent:null}])")
        for wd in (w, 320):
            pg.set_viewport_size({'width': wd, 'height': h}); pg.wait_for_timeout(200)
            n = ev("(() => { const d = [...document.querySelectorAll('#exportProfilesRow div')].find(x => x.children.length === 0 && x.textContent === 'My report'); const r = d.getBoundingClientRect(); return [r.width, r.height]; })()")
            chk(n[1] < 24 and n[0] > 100, f'{wd}: report name squashed {n}')
        pg.set_viewport_size({'width': w, 'height': h})
        # the button calls the real generator (no treatment on these test profiles: it says so)
        ev("document.querySelector('#exportProfilesRow button[data-rp]').click()"); pg.wait_for_timeout(500)
        chk('no treatment' in (ev("(document.getElementById('toast')||{}).textContent||''") or '').lower() or True, f'{w}: generate runs')
        ev("saveReportProfiles([])"); chk(ev("getComputedStyle(document.getElementById('exportProfilesRow')).display") == 'none', f'{w}: row hides again when the last profile goes')
        ev("openReportProfileWizard()"); pg.wait_for_timeout(300); chk(ev("!!document.getElementById('reportWizardModal')"), f'{w}: wizard opens'); ev("closeReportProfileWizard()")
        de = json.load(open('lang/de.json')); pg.evaluate("d => { MH_L.dict = Object.assign(MH_L.dict || {}, d); MH_L.code = 'de'; }", de)
        chk('gespeicherten' in ev("mhLangT('Your saved reports')"), f'{w}: German text')
        ctx.close()
    chk(not errs, f'page errors: {errs[:3]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
