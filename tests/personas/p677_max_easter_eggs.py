"""Persona 677 (v3.10.1683, defaults changed to OFF in v3.10.1685): Max's two switches (Playful replies, Easter eggs) in Settings and Settings search; "open the pod bay doors" gets a joke reply then carries on; "open the shopping cart" jokes then opens Shop; name only with Playful on and a name set; Easter eggs off = plain behaviour (no joke, shopping cart still opens Shop); nothing blocked or changed; choices survive reload and are in the backup settings.
NOT covered: the logo shortcut (not built), other languages, a real phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(500)
        return ev("document.getElementById('mhMaxOut').innerText")
    ev("localStorage.setItem('mh_name','Pete Spence')")
    n0 = ev("state.todayLog.length")
    chk(ev("!mhMaxPrefs().playful && !mhMaxPrefs().eggs"), '1: both should default OFF')
    o0 = say('Max, open the pod bay doors'); chk('did not catch' in o0.lower() and 'Joking' not in o0, '1b: with the default (off) the phrase must not get a joke: ' + o0[:120])
    ev("localStorage.setItem('mh_max_playful','1'); localStorage.setItem('mh_max_eggs','1')")
    chk(ev("SITE_SEARCH_SETTINGS.some(x => x.key === 'set-max' && /playful/i.test(x.label))"), '2: not in search list')
    chk(ev("!!document.getElementById('settingMaxPlayful') && !!document.getElementById('settingMaxEggs') && !!document.getElementById('title-set-max')"), '3: Settings tile missing')
    o = say('Max, open the pod bay doors')
    chk("Pete" in o and 'staying shut' in o and 'Joking, of course' in o, '4: pod bay reply with name: ' + o[:200])
    chk('Spence' not in o, '5: only the first name should be used')
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '6: sheet should stay open')
    ev("localStorage.setItem('mh_max_playful','0')"); o = say('open the pod bay doors')
    chk('Pete' not in o and 'Joking, of course' in o, '7: Playful off must drop the name: ' + o[:200])
    ev("localStorage.setItem('mh_max_playful','1'); localStorage.removeItem('mh_name')"); o = say('hey max open the pod bay doors')
    chk('sorry' not in o.lower().replace('sorry. those', '') and 'staying shut' in o, '8: no name set, no name used: ' + o[:200])
    ev("localStorage.setItem('mh_name','Pete')")
    say('Max, open the shopping cart')
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-log', '9: shopping cart did not open Log/Shop')
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'none', '10: sheet should close after the cart joke')
    chk('can\'t do that' in ev("document.body.innerText") and 'Pete' in ev("document.body.innerText"), '11: cart joke toast with name not shown')
    ev("localStorage.setItem('mh_max_eggs','0'); switchTab('today', document.getElementById('maintab-today'))")
    o = say('open the pod bay doors'); chk('did not catch' in o.lower() and 'Joking' not in o, '12: Easter eggs off must give no joke: ' + o[:120])
    say('open the shopping cart')
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-log', '13: with eggs off, shopping cart should still open Shop plainly')
    chk(ev("state.todayLog.length") == n0, '14: data changed')
    # Settings switches work and persist
    ev("switchTab('settings', document.getElementById('maintab-settings')); mhMaxPrefLoad()")
    chk(ev("document.getElementById('settingMaxEggs').checked") is False, '15: switch should show eggs off')
    ev("document.getElementById('settingMaxEggs').checked = true; document.getElementById('settingMaxPlayful').checked = false; mhMaxPrefSave()")
    chk(ev("localStorage.getItem('mh_max_eggs')") == '1' and ev("localStorage.getItem('mh_max_playful')") == '0', '16: switches did not save')
    chk(ev("(()=>{const s=_collectBackupSettings();return s.mh_max_eggs==='1'&&s.mh_max_playful==='0'})()"), '17: not in backup settings')
    pg.reload(); pg.wait_for_timeout(3000)
    ev("mhMaxPrefLoad()"); chk(ev("mhMaxPrefs().eggs === true && mhMaxPrefs().playful === false"), '18: lost on reload')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
