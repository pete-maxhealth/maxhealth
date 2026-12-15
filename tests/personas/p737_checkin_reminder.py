"""Persona 737 (v3.10.1796): "log your treatments and symptoms" reminder + the 'On now' line in the Notifications card. Off by default, has a time (20:00); fires once, only when a treatment or symptom is set up AND nothing was logged today, not before its time, not when off; wording follows what exists (both / treatment / symptoms); the card names what is switched on; German text."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
INIT = """window.__notes = []; class N { constructor(t, o) { window.__notes.push([t, o && o.body]); } } N.permission = 'granted'; N.requestPermission = () => Promise.resolve('granted'); window.Notification = N;"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in [(360, 560), (412, 740)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block'); ctx.add_init_script(INIT); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        ev("switchTab('settings', document.getElementById('maintab-settings')); switchSubTab('settings','manage'); initNotifUI()"); pg.wait_for_timeout(300)
        chk(ev("document.getElementById('notif-checkin').checked") is False, f'{w}: off by default')
        chk('None switched on yet' in ev("document.getElementById('rpt-notif-status').textContent") or 'On now' in ev("document.getElementById('rpt-notif-status').textContent"), f'{w}: On now line present')
        ev("(() => { const g = i => document.getElementById(i); g('notif-checkin').checked = true; g('notif-checkin-time').value = '00:01'; saveNotifPrefs(); })()"); pg.wait_for_timeout(200)
        chk('treatments and symptoms' in ev("document.getElementById('rpt-notif-status').textContent"), f"{w}: On now names it")
        note = lambda: [x for x in ev("window.__notes") if 'Time to log' in (x[1] or '')]
        def run():
            ev("Object.keys(localStorage).filter(k => k.startsWith('mh_notif_checkin_')).forEach(k => localStorage.removeItem(k)); window.__notes = []"); ev("checkNotifications()"); pg.wait_for_timeout(400); ev("checkNotifications()"); pg.wait_for_timeout(400); return note()
        ev("saveTreatmentDefs([]); saveSymptomDefs([]); saveSymptomLog({date: todayStr()}); localStorage.setItem('mh_treatment_log','[]')")
        chk(not run(), f'{w}: nothing set up -> no reminder')
        ev("saveTreatmentDefs([{id:'t1',name:'Acupuncture',active:true}]); saveSymptomDefs([{id:'s1',name:'Headache',active:true}])")
        n = run(); chk(len(n) == 1 and 'treatments and symptoms' in n[0][1], f'{w}: both set up, once: {n}')
        ev("saveSymptomDefs([])"); n = run(); chk(len(n) == 1 and n[0][1] == 'Time to log your treatment.', f'{w}: treatment only: {n}')
        ev("saveTreatmentDefs([]); saveSymptomDefs([{id:'s1',name:'Headache',active:true}])"); n = run(); chk(len(n) == 1 and n[0][1] == 'Time to log your symptoms.', f'{w}: symptoms only: {n}')
        ev("saveSymptomLog({date: todayStr(), s1: 3})"); chk(not run(), f'{w}: already logged a symptom today -> no reminder')
        ev("saveSymptomLog({date: todayStr()}); saveTreatmentDefs([{id:'t1',name:'Acupuncture',active:true}]); localStorage.setItem('mh_treatment_log', JSON.stringify([{treatmentId:'t1', date: todayStr()}]))")
        chk(not run(), f'{w}: already logged a treatment today -> no reminder')
        ev("localStorage.setItem('mh_treatment_log','[]'); (() => { const p = getNotifPrefs(); p.checkinTime = '23:59'; localStorage.setItem('mh_notif_prefs', JSON.stringify(p)); })()")
        chk(ev("new Date().getHours()*60+new Date().getMinutes()") >= 1439 or not run(), f'{w}: not before its time')
        ev("(() => { const p = getNotifPrefs(); p.checkinTime = '00:01'; p.checkin = false; localStorage.setItem('mh_notif_prefs', JSON.stringify(p)); })()")
        chk(not run(), f'{w}: nothing when off')
        de = json.load(open('lang/de.json')); pg.evaluate("d => { MH_L.dict = Object.assign(MH_L.dict || {}, d); MH_L.code = 'de'; }", de)
        chk('Symptome' in ev("mhLangT('Time to log your symptoms.')"), f'{w}: German text')
        ctx.close()
    chk(not errs, f'page errors: {errs[:3]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
