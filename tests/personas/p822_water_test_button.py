"""Persona 822 (v3.10.1936): the Notifications card says reminders need the app open and has a Test water reminder button. The test sends at once whatever the time or amount, does not use up today's reminder, and reports plainly if it cannot send."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
INIT = """window.__notes = []; class N { constructor(t, o) { window.__notes.push([t, o && o.body]); } } N.permission = 'granted'; N.requestPermission = () => Promise.resolve('granted'); window.Notification = N;"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h, theme in [(360, 560, 'light'), (412, 740, 'dark')]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block', color_scheme=theme); ctx.add_init_script(INIT); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        ev("applyTheme('%s')" % theme)
        ev("switchTab('settings', document.getElementById('maintab-settings'))"); ev("switchSubTab('settings','manage')"); ev("initNotifUI()"); pg.wait_for_timeout(300)
        ev("(() => { const w = document.getElementById('set-notifications-wrap'); if (getComputedStyle(w).display === 'none') document.getElementById('title-set-notifications').click(); })()"); pg.wait_for_timeout(300)
        chk(pg.is_visible('#notifOpenNote'), f'{w}: open-app note shown')
        chk(pg.is_visible('#waterTestBtn'), f'{w}: test button shown')
        ev("state.waterToday = 1900; window.__notes = []; Object.keys(localStorage).filter(k => k.startsWith('mh_notif_water_')).forEach(k => localStorage.removeItem(k))")
        pg.click('#waterTestBtn'); pg.wait_for_timeout(300)
        n = ev("window.__notes")
        chk(len(n) == 1 and '1900 of' in n[0][1], f'{w}: sends at once even over half the goal ({n})')
        chk('Sent.' in pg.inner_text('#waterTestResult'), f'{w}: says it was sent')
        chk(ev("Object.keys(localStorage).filter(k => k.startsWith('mh_notif_water_')).length") == 0, f'{w}: does not use up the day')
        pg.click('#waterTestBtn'); pg.wait_for_timeout(300)
        chk(len(ev("window.__notes")) == 2, f'{w}: can be repeated')
        ev("Notification.permission = 'denied'; window.__notes = []"); ev("testWaterReminder()"); pg.wait_for_timeout(300)
        chk('Could not send' in pg.inner_text('#waterTestResult') and not ev("window.__notes"), f'{w}: plain message when it cannot send')
        ev("Notification.permission = 'granted'"); pg.click('#waterTestBtn'); pg.wait_for_timeout(300)
        pg.locator('#notifOpenNote').scroll_into_view_if_needed(); pg.screenshot(path=f'/tmp/p822_{theme}.png')
        ctx.close()
    chk(not errs, f'page errors: {errs[:3]}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
