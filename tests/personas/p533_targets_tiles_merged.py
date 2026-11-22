"""Persona 533: Settings target tiles combined. Water Target + Fibre Target are one 'Daily targets' tile; Exercise Offset for Carb Overage sits inside Carb Ceilings (it only concerns carb overage), no longer in Advanced.
Covers: both controls of each still work and save, survive a reload, search finds each by its old words, retired tiles gone from registries, fold survives reload, an old saved order naming the retired tiles is harmless, no page errors. NOT covered: the phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200)
    ev("localStorage.setItem('mh_reorder_manage', JSON.stringify(['set-profile','set-exoffset','set-fibre','set-water','set-carbceilings'])); state.onboarded=true; saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}"); pg.wait_for_timeout(800)
    chk(not ev("!!document.getElementById('title-set-fibre') || !!document.getElementById('title-set-exoffset')"), 'retired headings still present')
    chk(ev("document.getElementById('title-set-water').innerText.trim().startsWith('Daily targets')"), 'Daily targets title')
    chk(ev("!!document.querySelector('#set-water-wrap #settingWaterTarget') && !!document.querySelector('#set-water-wrap #settingFibreTarget')"), 'water and fibre in one tile')
    chk(ev("!!document.querySelector('#set-carbceilings-wrap #exOffsetPct') && !!document.querySelector('#set-carbceilings-wrap #exOffsetBtn-on') && !!document.querySelector('#set-carbceilings-wrap #ceilStandard')"), 'exercise offset inside Carb Ceilings')
    chk('exoffset' not in ev("JSON.stringify(MH_TOPIC_SCOPES.manage.groups)") and 'fibre' not in ev("JSON.stringify(MH_TOPIC_SCOPES.manage.groups)"), 'retired keys gone from groups')
    # controls save
    ev("document.getElementById('settingWaterTarget').value='2500'; document.getElementById('settingWaterTarget').dispatchEvent(new Event('change'))")
    ev("document.getElementById('settingFibreTarget').value='28'; document.getElementById('settingFibreTarget').dispatchEvent(new Event('change'))")
    ev("setExerciseOffsetEnabled(true)"); ev("document.getElementById('exOffsetPct').value='150'; document.getElementById('exOffsetPct').dispatchEvent(new Event('change'))")
    ev("document.getElementById('ceilStandard').value='40'; document.getElementById('ceilStandard').dispatchEvent(new Event('change'))")
    pg.reload(); pg.wait_for_timeout(1500); ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}"); pg.wait_for_timeout(800)
    chk(ev("document.getElementById('settingWaterTarget').value")=='2500', 'water survives reload: ' + str(ev("document.getElementById('settingWaterTarget').value")))
    chk(ev("document.getElementById('settingFibreTarget').value")=='28', 'fibre survives reload')
    chk(ev("document.getElementById('exOffsetPct').value")=='150', 'offset % survives reload'); chk(ev("document.getElementById('ceilStandard').value")=='40', 'ceiling survives reload')
    # search by old words
    for key, words in (('set-water', ('water', 'fibre', 'hydration')), ('set-carbceilings', ('carb ceilings', 'exercise offset', 'overage'))):
        for w in words: chk(ev("SITE_SEARCH_SETTINGS.some(s=>s.key==='%s' && (String(s.label)+' '+s.keywords).toLowerCase().includes('%s'))" % (key, w)), f'search finds {key} by {w}')
    chk(not ev("SITE_SEARCH_SETTINGS.some(s=>['set-fibre','set-exoffset'].includes(s.key))"), 'retired search entries gone')
    ev("toggleSection('set-water','set-water-wrap','set-water-icon')"); st = ev("document.getElementById('set-water-wrap').style.display")
    pg.reload(); pg.wait_for_timeout(1500); ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}"); pg.wait_for_timeout(800)
    chk(ev("document.getElementById('set-water-wrap').style.display")==st, 'fold survives reload')
    ev("document.getElementById('set-water-wrap').style.display='block'; document.getElementById('title-set-water').scrollIntoView()"); pg.wait_for_timeout(200); pg.screenshot(path='/tmp/p533_water.png')
    ev("document.getElementById('set-carbceilings-wrap').style.display='block'; document.getElementById('title-set-carbceilings').scrollIntoView()"); pg.wait_for_timeout(200); pg.screenshot(path='/tmp/p533_carb.png')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
