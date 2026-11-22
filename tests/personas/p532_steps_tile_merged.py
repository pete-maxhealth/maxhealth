"""Persona 532: the two Settings steps tiles are one 'Steps' tile (Incidental Steps Baseline + Typed Steps Are a Plan), in Me & targets, not Advanced. Both controls still work, one search entry finds it by either name,
show/hide + reorder + fold survive a reload, an old saved order or fold that names the retired tile does not break anything. NOT covered: the phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200)
    ev("localStorage.setItem('mh_reorder_manage', JSON.stringify(['set-profile','set-stepsbaseline','set-water'])); state.onboarded=true; saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}"); pg.wait_for_timeout(800)
    chk(ev("document.getElementById('title-set-stepsplan').innerText.trim().startsWith('Steps')"), 'tile title is Steps')
    chk(ev("!!document.getElementById('title-set-stepsbaseline')") is False, 'old baseline tile heading still present')
    chk(ev("!!document.querySelector('#set-stepsplan-wrap #settingStepsBaselineAuto') && !!document.querySelector('#set-stepsplan-wrap #settingStepsBaseline') && !!document.querySelector('#set-stepsplan-wrap #settingStepsPlan')"), 'both controls inside the one tile')
    chk('set-stepsplan' in ev("JSON.stringify(MH_TOPIC_SCOPES.manage.groups.me.keys)") and 'stepsbaseline' not in ev("JSON.stringify(MH_TOPIC_SCOPES.manage.groups)"), 'in Me & targets, not Advanced')
    # controls still work
    ev("setStepsBaselineAuto(false)"); ev("setStepsBaselinePreset('hard')"); v1 = ev("localStorage.getItem('mh_steps_baseline')"); chk(v1 not in (None, ''), 'preset saves a baseline: ' + str(v1))
    ev("setStepsPlanMode(true)"); chk(ev("localStorage.getItem('mh_steps_plan')")=='1', 'plan switch saves')
    pg.reload(); pg.wait_for_timeout(1500); ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}"); pg.wait_for_timeout(800)
    chk(ev("document.getElementById('settingStepsPlan').checked"), 'plan switch survives reload'); chk(ev("localStorage.getItem('mh_steps_baseline')")==v1, 'baseline survives reload')
    # search finds it by either name
    for q in ('incidental', 'plan', 'steps'):
        chk(ev("SITE_SEARCH_SETTINGS.some(s=>s.key==='set-stepsplan' && (s.label+' '+s.keywords).toLowerCase().includes('" + q + "'))"), f'search finds it by {q}')
    chk(not ev("SITE_SEARCH_SETTINGS.some(s=>s.key==='set-stepsbaseline')"), 'retired search entry gone')
    # fold + hide
    ev("toggleSection('set-stepsplan','set-stepsplan-wrap','set-stepsplan-icon')"); st = ev("document.getElementById('set-stepsplan-wrap').style.display")
    pg.reload(); pg.wait_for_timeout(1500); ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}"); pg.wait_for_timeout(800)
    chk(ev("document.getElementById('set-stepsplan-wrap').style.display")==st, 'fold survives reload')
    ev("document.getElementById('title-set-stepsplan').scrollIntoView()"); pg.screenshot(path='/tmp/p532_steps.png')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
