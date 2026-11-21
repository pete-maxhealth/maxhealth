"""Persona 525 (Pete 21 Nov): "My typed steps are a plan: my watch replaces them" switch for Daily Steps (default OFF = today's floor rule, unchanged).
Server merge: plan fills only a gap, first device figure replaces it even if LOWER, Health Connect too, on any date, re-run is stable, floor rule untouched when not a plan.
App: switch in Settings (own card, hide/reorder entry, searchable), typed total saved with plan flag, card says waiting for the watch, off restores the floor wording, reload keeps it.
NOT covered: the phone and a real watch."""
import sys, os, json, time; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
from datetime import date
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import update_health as U
prec = {'steps': ['manual', 'garmin', 'withings', 'ringconn', 'amazfit', 'health_connect']}; U.METRIC_FIELDS['steps'] = ['steps']
D = '2026-10-11'
def merge(existing, srcs, today=D, fs=None, plan=True):
    fs = {} if fs is None else {d: dict(v) for d, v in fs.items()}
    return U.merge_with_precedence({k: dict(v) for k, v in existing.items()}, srcs, prec, fs, provisional={D: {'steps'}}, today_iso=today, plan={D: {'steps'}} if plan else None)
man = {'manual': {D: {'date': D, 'steps': '10000'}}}
r, fs = merge({}, man)
chk(r[D]['steps'] == '10000', f'plan alone should show while nothing else reports: {r[D]}')
r2, fs2 = merge(r, {**man, 'amazfit': {D: {'date': D, 'steps': '6200'}}}, fs=fs)
chk(r2[D]['steps'] == '6200' and fs2[D]['steps'] == 'amazfit', f'device LOWER than the plan must replace it: {r2[D]} {fs2[D]}')
r3, fs3 = merge(r, {**man, 'amazfit': {D: {'date': D, 'steps': '12000'}}}, fs=fs)
chk(r3[D]['steps'] == '12000', f'device higher replaces: {r3[D]}')
r4, _ = merge(r, {**man, 'health_connect': {D: {'date': D, 'steps': '5000'}}}, fs=fs)
chk(r4[D]['steps'] == '5000', f'today Health Connect lower replaces a plan: {r4[D]}')
r5, fs5 = merge({D: {'date': D, 'steps': '6200'}}, {**man, 'amazfit': {D: {'date': D, 'steps': '6200'}}}, today='2026-10-12', fs={D: {'steps': 'amazfit'}})
chk(r5[D]['steps'] == '6200', f'next day: a plan never beats the device: {r5[D]}')
r6, fs6 = merge(r2, man, fs=fs2)                       # the pipeline re-reads the same plan: stays replaced
chk(r6[D]['steps'] == '6200', f're-run brought the plan back over the device figure: {r6[D]}')
r7, _ = merge({D: {'date': D, 'steps': '4277'}}, man, fs={D: {'steps': 'amazfit'}})
chk(r7[D]['steps'] == '4277', f'a plan must not override an existing device figure: {r7[D]}')
# not a plan: the old floor rule is unchanged
fl, _ = merge({D: {'date': D, 'steps': '4277'}}, man, fs={D: {'steps': 'amazfit'}}, plan=False)
chk(fl[D]['steps'] == '10000', f'floor rule changed when not a plan: {fl[D]}')
fl2, _ = merge(fl, {**man, 'amazfit': {D: {'date': D, 'steps': '6200'}}}, fs={D: {'steps': 'manual'}}, plan=False)
chk(fl2[D]['steps'] == '10000', f'floor: lower device must not win today: {fl2[D]}')

with fresh_server() as root, sync_playwright() as pw:
    iso = date.today().isoformat(); errs = []
    os.makedirs(os.path.join(root, 'data', 'tables'), exist_ok=True)
    b = pw.chromium.launch(); pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); ev("localStorage.setItem('mh_onboarded','1')"); pg.reload(); pg.wait_for_timeout(2500)
    chk(ev("mhStepsPlanMode()") is False, 'plan mode should default OFF')
    chk(ev("!!document.getElementById('settingStepsPlan') && !!document.getElementById('title-set-stepsplan')"), 'Settings card missing')
    chk("key: 'set-stepsplan'" in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'maxhealth.html'), encoding='utf-8').read(), 'not in the settings search list')
    ev("setStepsPlanMode(true)"); pg.wait_for_timeout(300)
    chk(ev("localStorage.getItem('mh_steps_plan')") == '1' and ev("mhStepsPlanMode()"), 'switch did not turn on')
    ev("saveDailySteps('10k')"); pg.wait_for_timeout(800)
    mf = os.path.join(root, 'data', 'inbox', 'manual_entry.json'); ok = False
    for _ in range(20):
        if os.path.exists(mf):
            e = [x for x in json.load(open(mf)) if x.get('date') == iso]
            if e and e[0].get('plan') == ['steps'] and e[0].get('provisional') == ['steps']: ok = True; break
        time.sleep(1)
    chk(ok, 'typed total not saved to the server as a plan')
    ev("updateDashboard(); renderDailyStepsHeadline()")
    chk(ev("mhHasStepsDevice()") is False, 'fresh phone should have no device steps')
    chk(ev("getComputedStyle(document.getElementById('stepsPlanNoDev')).display") == 'block' and ev("getComputedStyle(document.getElementById('stepsPlanNote')).display") == 'none', 'no-device phone: card should say the plan stays as the number')
    ev("initSettings()"); chk(ev("getComputedStyle(document.getElementById('stepsPlanDevNote')).display") == 'block', 'no-device warning missing in Settings')
    ev("state.history=[{date:'01/01/20',steps:6500,log:[],totals:{kcal:0}}].concat(state.history||[]); renderDailyStepsHeadline(); initSettings()")
    chk(ev("mhHasStepsDevice()") and ev("getComputedStyle(document.getElementById('stepsPlanNote')).display") == 'block', 'device phone: card should say waiting for the watch')
    chk(ev("getComputedStyle(document.getElementById('stepsPlanDevNote')).display") == 'none', 'no-device warning shown despite device steps')
    chk(ev("mhStepsRetireTyped(0)") is False and ev("!!localStorage.getItem('mh_steps_today')"), 'plan retired with no device figure')
    chk(ev("mhStepsRetireTyped(6200)") is True and not ev("localStorage.getItem('mh_steps_today')"), 'device figure (lower) did not retire the plan')
    ev("localStorage.setItem('mh_steps_today','10000'); renderDailyStepsHeadline()")
    ev("setStepsPlanMode(false)"); ev("renderDailyStepsHeadline()")
    chk(ev("getComputedStyle(document.getElementById('stepsPlanNote')).display") == 'none', 'waiting note stays after switching off')
    chk(ev("mhStepsRetireTyped(6200)") is False, 'floor rule: a lower device figure retired a typed total')
    ev("setStepsPlanMode(true)"); pg.reload(); pg.wait_for_timeout(2000)
    ev('initSettings()'); chk(ev("mhStepsPlanMode()") and ev("document.getElementById('settingStepsPlan').checked"), 'switch lost on reload')
    for th in ('dark', 'light'):
        ev(f"document.documentElement.setAttribute('data-theme','{th}')")
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
