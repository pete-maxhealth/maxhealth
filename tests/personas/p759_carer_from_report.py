"""p759 (v3.10.1834): saved report > Carer link ticks only what the report covers, says what a link cannot show, makes nothing by itself,
Undo restores the earlier ticks, and the made link carries just those items. NOT covered: the phone layout on a real device."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 360, 'height': 760}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("localStorage.setItem('mh_share_prefs', JSON.stringify({role:'',items:{weight:false,sleep:false,meals:true,supps:true}})); saveReportProfiles([{id:'r1',name:'GP <b>',metrics:['calories','weight','sleep','hr','meal_n'],symptomIds:[],schedule:{frequency:'none'}}])")
    before = ev("localStorage.getItem('mh_share_prefs')")
    ev("switchTab('settings'); switchSubTab('settings','manage'); renderReportProfileList(); mhExportProfilesRender()")
    chk(ev("document.querySelectorAll('[data-carerlink=r1]').length") == 2, '1: button not on both lists')
    ev("document.querySelector('#reportProfileListInner [data-carerlink]').click()"); pg.wait_for_timeout(1400)
    items = ev("mhSharePrefs().items"); on = sorted(k for k, v in items.items() if v)
    chk(on == ['sleep', 'timing', 'totals', 'weight'], f'2: wrong ticks {on}')
    boxes = sorted(ev("[...document.querySelectorAll('#shareItems input')].filter(i=>i.checked).map(i=>i.dataset.k)")); chk(boxes == on, f'2b: boxes differ {boxes}')
    ban = ev("document.getElementById('shareFromReport').innerText")
    chk('GP <b>' in ban and 'Nothing is sent' in ban and 'Heart Rate' in ban, f'3: banner {ban!r}')
    chk(ev("!window._carerLastUrl && getComputedStyle(document.getElementById('carerLinkOutput')).display==='none'"), '4: a link was made by itself')
    chk(ev("(()=>{const r=document.getElementById('shareFromReport').getBoundingClientRect();return r.height>0&&r.top>=0&&r.bottom<=innerHeight})()"), '5: did not land on the ticks')
    ev("generateCarerLink()"); pg.wait_for_timeout(300)
    import base64
    d = json.loads(base64.b64decode(ev("window._carerLastUrl").split('#')[1]).decode('utf-8'))
    chk(sorted(d['shared']) == on and 'supps' not in d and not any('meals' in x for x in d['history']), f"6: link carries {d['shared']}")
    ev("document.getElementById('shareFromUndo').click()"); pg.wait_for_timeout(300)
    chk(ev("localStorage.getItem('mh_share_prefs')") == before, '7: Undo did not restore')
    chk(ev("getComputedStyle(document.getElementById('shareFromReport')).display") == 'none' and ev("!window._carerLastUrl"), '8: banner or old link left after Undo')
    pg.reload(); pg.wait_for_timeout(2500)
    chk(ev("!window._mhShareFrom"), '9: banner state survived reload')
    chk(not errs, f'10: page errors {errs[:2]}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
