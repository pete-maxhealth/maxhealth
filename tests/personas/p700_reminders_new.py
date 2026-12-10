"""Persona 700 (v3.10.1738): water, what's-left and badge reminders in the Notifications card. Settings show them with times, saved in mh_notif_prefs; water fires once a day only when under half the goal; what's-left fires once with kcal and protein to go; neither fires before its time; badge earned mirrors as a notification only when the app is in the background; German text."""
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
        for i in ['notif-water', 'notif-water-time', 'notif-macros', 'notif-macros-time', 'notif-badge']:
            chk(ev("!!document.getElementById('%s')" % i), f'{w}: {i} present')
        chk(ev("getComputedStyle(document.getElementById('rpt-notif-settings')).display") == 'flex', f'{w}: settings visible when permission granted')
        ev("""(() => { const g = i => document.getElementById(i); g('notif-water').checked = true; g('notif-water-time').value = '00:01'; g('notif-macros').checked = true; g('notif-macros-time').value = '00:01'; g('notif-badge').checked = true; saveNotifPrefs(); })()""")
        p = ev("getNotifPrefs()")
        chk(p.get('water') and p.get('macros') and p.get('badge') and p.get('waterTime') == '00:01' and p.get('macrosTime') == '00:01', f'{w}: prefs saved ({p})')
        # water under half: fires once
        ev("state.waterToday = 300"); ev("localStorage.setItem('mh_target_water','2000')")
        ev("window.__notes = []"); ev("checkNotifications()"); pg.wait_for_timeout(300); ev("checkNotifications()"); pg.wait_for_timeout(300)
        n = ev("window.__notes"); water = [x for x in n if 'Water so far' in (x[1] or '')]
        chk(len(water) == 1 and '300 of 2000' in water[0][1], f'{w}: water reminder fires once with the amounts ({n})')
        # water above half: no reminder
        ev("Object.keys(localStorage).filter(k => k.startsWith('mh_notif_water_')).forEach(k => localStorage.removeItem(k))"); ev("state.waterToday = 1500"); ev("window.__notes = []"); ev("checkNotifications()"); pg.wait_for_timeout(300)
        chk(not [x for x in ev("window.__notes") if 'Water so far' in (x[1] or '')], f'{w}: no water reminder when over half the goal')
        # what's left: needs something logged and room left
        ev("(() => { const t = getTargets().standard; })()")
        n = ev("window.__notes"); left = [x for x in n if 'Left today' in (x[1] or '')]
        chk(len(left) <= 1, f'{w}: what is left fires at most once')
        ev("Object.keys(localStorage).filter(k => k.startsWith('mh_notif_macros_')).forEach(k => localStorage.removeItem(k))")
        ev("state.todayLog = state.todayLog && state.todayLog.length ? state.todayLog : [{ name: 'Egg', kcal: 70, protein: 6, carbs: 0.5, fat: 5, qty: 1, grams: 50, meal: 'Breakfast' }]")
        ev("window.__notes = []"); ev("checkNotifications()"); pg.wait_for_timeout(300)
        left = [x for x in ev("window.__notes") if 'Left today' in (x[1] or '')]
        chk(len(left) == 1 and 'kcal' in left[0][1] and 'g protein' in left[0][1], f'{w}: what is left shows kcal and protein ({ev("window.__notes")})')
        # not before time
        ev("(() => { const p = getNotifPrefs(); p.waterTime = '23:59'; p.macrosTime = '23:59'; localStorage.setItem('mh_notif_prefs', JSON.stringify(p)); Object.keys(localStorage).filter(k => /^mh_notif_(water|macros)_/.test(k)).forEach(k => localStorage.removeItem(k)); window.__notes = []; })()")
        ev("state.waterToday = 100"); ev("checkNotifications()"); pg.wait_for_timeout(300)
        nn = ev("window.__notes")
        chk(ev("new Date().getHours() * 60 + new Date().getMinutes()") >= 1439 or not nn, f'{w}: nothing before its time ({nn})')
        # badge mirror only when hidden
        ev("(() => { const p = getNotifPrefs(); p.badge = true; localStorage.setItem('mh_notif_prefs', JSON.stringify(p)); })()")
        ev("window.__notes = []"); ev("Object.defineProperty(document, 'hidden', { configurable: true, get: () => true })")
        ev("(async () => { const o = mhBadgesLoad(); o.on = true; o.custom = [{ id: 'cbt', name: 'Tester', emoji: '🎯', measure: 'protein', dir: 'min', target: 20, mode: 'streak', levels: [1], since: '' }]; o.items = {}; mhBadgesSave(o); mhBadgesRefresh(false); })()"); pg.wait_for_timeout(400)
        chk(any('🏅' in (x[1] or '') for x in ev("window.__notes")), f'{w}: badge earned also notifies when the app is in the background ({ev("window.__notes")})')
        de = json.load(open('lang/de.json')); pg.evaluate("d => { MH_L.dict = Object.assign(MH_L.dict || {}, d); MH_L.code = 'de'; }", de)
        chk('Wasser bisher' in ev("mhLangF('Water so far: {0} of {1} ml. A glass now?', 1, 2)") and 'Heute übrig' in ev("mhLangF('Left today: {0} kcal and {1} g protein.', 1, 2)"), f'{w}: German texts')
        ctx.close()
    chk(not errs, f'page errors: {errs[:3]}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
