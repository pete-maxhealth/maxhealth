"""Persona 734 (v3.10.1792): "A report is due to send" notification. A report profile with a weekly / fortnightly / monthly schedule on its weekday notifies once that day at the set time, not before, not when sent recently or just created, never for 'none'; the setting sits in the Notifications card with a time; sharing the report (lastSent) stops it; German text exists."""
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
        ev("switchTab('settings', document.getElementById('maintab-settings'))"); ev("switchSubTab('settings','manage')"); ev("initNotifUI()"); pg.wait_for_timeout(300)
        chk(ev("!!document.getElementById('notif-reportdue') && !!document.getElementById('notif-reportdue-time')"), f'{w}: report-due setting and time present')
        ev("(() => { const g = i => document.getElementById(i); g('notif-reportdue').checked = true; g('notif-reportdue-time').value = '00:01'; saveNotifPrefs(); })()")
        p = ev("getNotifPrefs()"); chk(p.get('reportdue') and p.get('reportdueTime') == '00:01', f'{w}: prefs saved {p}')
        old = "Date.now() - 40*86400000"
        ev("""(() => { const d = new Date().getDay(), t = Date.now() - 40*86400000;
          localStorage.setItem('mh_report_profiles', JSON.stringify([
            { id: 'rptprof_' + t, name: 'Dr Lee', schedule: { frequency: 'weekly', dayOfWeek: d }, lastSent: null },
            { id: 'rptprof_' + (t+1), name: 'Coach', schedule: { frequency: 'weekly', dayOfWeek: (d + 1) % 7 }, lastSent: null },
            { id: 'rptprof_' + (t+2), name: 'Nobody', schedule: { frequency: 'none', dayOfWeek: d }, lastSent: null },
            { id: 'rptprof_' + (t+3), name: 'Sent lately', schedule: { frequency: 'weekly', dayOfWeek: d }, lastSent: Date.now() - 2*86400000 },
            { id: 'rptprof_' + (t+4), name: 'Fortnight', schedule: { frequency: 'fortnightly', dayOfWeek: d }, lastSent: Date.now() - 10*86400000 },
            { id: 'rptprof_' + (t+5), name: 'Brand new', schedule: { frequency: 'weekly', dayOfWeek: d }, lastSent: null },
            { id: 'rptprof_' + Date.now(), name: 'Just made', schedule: { frequency: 'weekly', dayOfWeek: d }, lastSent: null },
            { id: 'rptprof_' + (t+6), name: 'Monthly one', schedule: { frequency: 'monthly', dayOfWeek: d }, lastSent: Date.now() - 30*86400000 }
          ])); })()""")
        due = ev("mhReportsDue(new Date()).map(p => p.name)")
        chk(sorted(due) == sorted(['Dr Lee', 'Brand new', 'Monthly one']), f'{w}: due list wrong {due}')
        ev("window.__notes = []"); ev("checkNotifications()"); pg.wait_for_timeout(400); ev("checkNotifications()"); pg.wait_for_timeout(400)
        n = [x for x in ev("window.__notes") if 'report for' in (x[1] or '')]
        chk(len(n) == 3 and any('Dr Lee' in x[1] and 'weekly' in x[1] for x in n), f'{w}: three notifications once each, naming the report ({n})')
        # sharing sets lastSent: no longer due
        ev("(() => { const ps = loadReportProfiles(); ps.forEach(x => { if (x.name === 'Dr Lee') x.lastSent = Date.now(); }); saveReportProfiles(ps); })()")
        chk('Dr Lee' not in ev("mhReportsDue(new Date()).map(p => p.name)"), f'{w}: sent report is no longer due')
        # not before its time / off
        ev("Object.keys(localStorage).filter(k => k.startsWith('mh_notif_rpt_')).forEach(k => localStorage.removeItem(k))")
        ev("(() => { const p = getNotifPrefs(); p.reportdueTime = '23:59'; localStorage.setItem('mh_notif_prefs', JSON.stringify(p)); })()")
        ev("window.__notes = []"); ev("checkNotifications()"); pg.wait_for_timeout(400)
        chk(ev("new Date().getHours() * 60 + new Date().getMinutes()") >= 1439 or not [x for x in ev("window.__notes") if 'report for' in (x[1] or '')], f'{w}: nothing before its time')
        ev("(() => { const p = getNotifPrefs(); p.reportdue = false; p.reportdueTime = '00:01'; localStorage.setItem('mh_notif_prefs', JSON.stringify(p)); })()")
        ev("window.__notes = []"); ev("checkNotifications()"); pg.wait_for_timeout(400)
        chk(not [x for x in ev("window.__notes") if 'report for' in (x[1] or '')], f'{w}: nothing when the setting is off')
        de = json.load(open('lang/de.json')); pg.evaluate("d => { MH_L.dict = Object.assign(MH_L.dict || {}, d); MH_L.code = 'de'; }", de)
        chk('Bericht' in ev("mhLangF('Your {0} report for {1} is ready to send.', 'x', 'y')"), f'{w}: German text')
        ctx.close()
    chk(not errs, f'page errors: {errs[:3]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
