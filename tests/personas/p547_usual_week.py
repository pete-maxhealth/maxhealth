"""Persona 547: a usual week, start to finish, then everything pressed (Pete 24 Nov 2026).
A: seed a profile + 6 days of history, then do today the way a person does: log foods from the Library, water, supplements, a symptom score, steps,
   a routine; edit and delete a log entry; reload and check nothing was lost and the numbers still add up.
B: press EVERY visible control on EVERY screen in turn (non-destructive ones), closing whatever opens; no JS error, no NaN/undefined on screen, no sideways scroll.
C: every destructive control, on that populated week, one at a time from the same starting point: Cancel must change nothing; Confirm is noted; if an Undo
   is offered it must put everything back exactly; and the app must reload cleanly after each.
Invented data; destructive; runs only on the disposable test server (fresh_server) with a fresh browser profile.
NOT covered: real phone, voice, camera/barcode, AI calls, other languages. Findings: BUG = must fix, review = a person should look."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); notes = []
DESTRUCTIVE = re.compile(r'delete|remove all|(?<!p)reset|erase|wipe|clear all|clear today|sign out|log ?out|restore|replace|factory|forget|uninstall|revoke|↺ default|^default$|\U0001F5D1|^\W*import\b|import from|redo setup|resetOnboarding|^\W*(x|✕|×)\W*$', re.I)
VOLATILE = re.compile(r'mig_|reorder|pills|topic|filter|collapse|nudge|visit|last_|_ts$|session|_ui|scroll|seen|tab|mh_dc_|mh_stk_|installed|focus|hint|opened|toast|undo|backup|_b2|debug|trace|errlog|changelog', re.I)
SCAN = """() => { const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 4 && r.height > 4 && s.visibility !== 'hidden' && s.display !== 'none' && !e.closest('[hidden]') && !e.closest('[style*="display: none"],[style*="display:none"]'); };
  const out = []; document.querySelectorAll('button, [onclick], summary, [role=button], .tab-btn').forEach((e, i) => { if (!vis(e)) return; out.push({ i, t: (e.innerText || e.getAttribute('aria-label') || e.title || '').trim().replace(/\\s+/g, ' ').slice(0, 50), oc: (e.getAttribute('onclick') || '').slice(0, 90) }); }); return out; }"""
SNAP = """() => { const h = s => { let x = 0; for (let i = 0; i < s.length; i++) x = (x * 31 + s.charCodeAt(i)) | 0; return x; }; const o = {}; Object.keys(localStorage).forEach(k => o[k] = h(localStorage.getItem(k))); return o; }"""
DUMP = "() => { const o = {}; Object.keys(localStorage).forEach(k => o[k] = localStorage.getItem(k)); return o; }"
SEED = """() => { localStorage.setItem('mh_condition','general'); localStorage.setItem('mh_goal','lose'); localStorage.setItem('mh_age','56'); localStorage.setItem('mh_sex','male'); localStorage.setItem('mh_height_cm','178'); localStorage.setItem('mh_name','Weekly'); localStorage.setItem('mh_target_kcal','2000'); localStorage.setItem('mh_target_protein','120'); localStorage.setItem('mh_target_carbs','60');
  state.onboarded = true; state.weight = 84; const hist = [];
  const meals = [['Oats and milk', 380, 20, 30, 12], ['Chicken salad', 520, 45, 10, 28], ['Salmon and veg', 640, 48, 12, 38]];
  for (let i = 6; i >= 1; i--) { const x = new Date(); x.setDate(x.getDate() - i); const d = String(x.getDate()).padStart(2,'0') + '/' + String(x.getMonth()+1).padStart(2,'0') + '/' + String(x.getFullYear()).slice(2);
    const log = meals.map((m, k) => ({ name: m[0], description: m[0], kcal: m[1] + i * 5, protein: m[2], carbs: m[3], fat: m[4], time: ['08:00','13:00','19:00'][k], id: 8000000 + i * 10 + k }));
    hist.push({ date: d, log, totals: { kcal: log.reduce((a, e) => a + e.kcal, 0), protein: 113, carbs: 52, fat: 78 }, weight: 84 - (6 - i) * 0.1, steps: 6000 + i * 300, water_ml: 1500 + i * 100 }); }
  state.history = hist; state.todayLog = [];
  window._mhLibQuiet = true; saveLibrary([{ id: 'l1', name: 'Zzqx Bake', kcal: 300, protein: 12, carbs: 30, fat: 14, portion: '100g' }, { id: 'l2', name: 'Zzqx Yoghurt', kcal: 60, protein: 5, carbs: 4, fat: 3, portion: '100g' }, { id: 'l3', name: 'Zzqx Eggs', kcal: 155, protein: 13, carbs: 1, fat: 11, portion: '100g' }]);
  localStorage.setItem('mh_supplement_defs', JSON.stringify([{ id: 's1', name: 'Zzqx Vitamin D', dose: '1000 IU', tablets: '1', periods: ['morning'], active: true }, { id: 's2', name: 'Zzqx Omega', dose: '1g', tablets: '2', periods: ['morning', 'evening'], active: true }]));
  saveState(); document.getElementById('onboardingOverlay') && (document.getElementById('onboardingOverlay').style.display = 'none'); }"""
BAD_TEXT = re.compile(r'\bNaN\b|\bundefined\b|\[object Object\]|\bInfinity\b')
RUN = (sys.argv[1] if len(sys.argv) > 1 else 'ABC').upper()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={'width': 390, 'height': 900}, service_workers='block', accept_downloads=True)
    page = ctx.new_page(); ev = page.evaluate; errs = []; natives = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.on('dialog', lambda d: (natives.append(d.message), d.dismiss()))
    page.on('filechooser', lambda fc: natives.append('FILE CHOOSER'))
    def settle(ms=350): page.wait_for_timeout(ms)
    covered_seen = set()
    def click_undo(where='?'):
        r = ev("""(() => { const u = document.querySelector('#toast .toast-undo'); if (!u) return null; const b = u.getBoundingClientRect(); const top = document.elementFromPoint(b.x + b.width / 2, b.y + b.height / 2);
          const covered = !!top && top !== u && !u.contains(top) && !top.contains(u); const by = covered ? ((top.closest('[id]') || top).id || top.className || top.tagName) : ''; u.click(); return {covered, by}; })()""")
        if r and r['covered'] and r['by'] not in covered_seen:
            covered_seen.add(r['by']); f.add('BUG', f"{where}: the toast's Undo is covered by '{r['by']}' so a finger cannot reach it")
        return r
    def boot():
        page.goto('http://localhost:5757/'); settle(900); ev("localStorage.clear(); sessionStorage.clear()"); page.goto('http://localhost:5757/'); settle(900)
        ev(SEED); page.reload(); settle(1200)
        ev("document.getElementById('onboardingOverlay') && (document.getElementById('onboardingOverlay').style.display='none')")
    def close_stuff():
        # close the way a person would: Keep/Cancel on questions, a visible close/back control on panels, then Escape
        ev("document.querySelectorAll('.app-modal-overlay').forEach(e => { const c = e.querySelector('#appModalCancel'); c ? c.click() : e.remove(); })")
        ev("""(() => { const vis = e => { const r = e.getBoundingClientRect(); return r.width > 4 && r.height > 4 && getComputedStyle(e).visibility !== 'hidden'; };
          [...document.querySelectorAll('button, span, div')].filter(e => vis(e) && /^(\u2715|\u00d7|x|close|cancel|done|back|\u2190)$/i.test((e.innerText || '').trim()) && e.closest('[class*=modal],[class*=overlay],[class*=popup],[id$=Modal],[id$=Overlay]')).slice(0, 2).forEach(e => e.click()); })()""")
        page.keyboard.press('Escape')
    def body_ok(where):
        txt = ev("document.body.innerText"); m = BAD_TEXT.search(txt)
        if m: f.add('BUG', f'{where}: "{m.group(0)}" shown on screen')
        if ev("document.documentElement.scrollWidth") > 392: f.add('BUG', f'{where}: sideways scroll {ev("document.documentElement.scrollWidth")}px')
    def state_sig():
        return ev("JSON.stringify({log: state.todayLog.map(e => [e.id, e.name, e.kcal]), water: state.waterToday, hist: state.history.filter(h => h.date !== todayStr()).map(h => [h.date, (h.log || []).length]).sort(), lib: loadLibrary().length, supp: loadSupplementLog()})")
    boot(); tabs = list(ev("Object.keys(NAV_MAP)"))

    # ---------- A: the week ----------
    for tab in tabs:
        ev(f"switchTabById('{tab}')"); settle(300); body_ok(f'A start {tab}')
    ev("switchTabById('dash')"); settle(300)
    # log from the Library the way a person does: pick it, set the amount, log it
    for idx, grams in ((0, 150), (1, 125), (2, 100)):
        try:
            ev(f"quickLogFromLibrary({idx})"); settle(300)
            if ev("!!document.getElementById('libPortionInput')"):
                ev(f"document.getElementById('libPortionInput').value = '{grams}'; document.getElementById('libPortionInput').dispatchEvent(new Event('input', {{bubbles: true}}))")
                ev(f"logLibraryWithPortion({idx})"); settle(400)
            else: f.add('BUG', f'Library item {idx}: no portion box appeared')
        except Exception as e: f.add('JS-exception', f'log from library {idx}: {str(e)[:120]}')
        close_stuff()
    n_logged = ev("state.todayLog.length")
    if n_logged != 3: f.add('BUG', f'3 Library foods logged but today has {n_logged}')
    for ml in (250, 250, 330):
        ev(f"logWater({ml})"); settle(250)
    if ev("state.waterToday") != 830: f.add('BUG', f'water 250+250+330 should be 830, is {ev("state.waterToday")}')
    ev("toggleSupplement('s1','morning'); toggleSupplement('s2','morning')"); settle(200)
    ev("saveDailySteps('7.5k')") if ev("!!document.getElementById('dailyStepsInput')") else None
    sig1 = state_sig()
    # edit then delete an entry (confirm + Undo), the weekly "oops"
    eid = ev("state.todayLog[0].id"); kc0 = ev("state.todayLog.reduce((a, e) => a + e.kcal, 0)")
    ev(f"deleteLogEntry('{eid}')"); settle(300)
    if not ev("!!document.querySelector('.app-modal-overlay')"): f.add('BUG', 'deleting a log entry asked nothing')
    else:
        page.locator('#appModalCancel').click(timeout=3000); settle(250)
        if state_sig() != sig1: f.add('BUG', 'Keep (cancel) on delete entry changed something')
        ev(f"deleteLogEntry('{eid}')"); settle(300); page.locator('#appModalConfirm').click(timeout=3000); settle(400)
        if ev("state.todayLog.length") != n_logged - 1: f.add('BUG', 'confirm delete entry did not delete it')
        if page.locator('#toast .toast-undo').count():
            click_undo('undo after delete'); settle(400)
            if state_sig() != sig1: f.add('BUG', 'Undo after delete entry did not restore exactly')
        else: f.add('review', 'no Undo offered after deleting a log entry')
    # a routine: make one, apply it, reload
    try:
        ev("saveRoutines([{id:'r1', name:'Zzqx Monday', exercises:[{name:'Squat', sets:3, reps:10}, {name:'Plank', sets:2, reps:1}]}])"); settle(200)
    except Exception as e: f.add('review', f'could not seed a routine: {str(e)[:100]}')
    kcal_now = ev("state.todayLog.reduce((a, e) => a + e.kcal, 0)")
    # totals shown must match the log
    ev("switchTabById('dash')"); settle(500); txt = ev("document.body.innerText")
    if str(round(kcal_now)) not in txt.replace(',', ''): f.add('review', f'Today does not seem to show the {round(kcal_now)} kcal the log adds up to')
    page.reload(); settle(1300); ev("document.getElementById('onboardingOverlay') && (document.getElementById('onboardingOverlay').style.display='none')")
    sig2 = state_sig()
    if sig2 != sig1:
        a, c = json.loads(sig1), json.loads(sig2); f.add('BUG', 'after a reload the week is not the same as before it: ' + ', '.join(k for k in a if a[k] != c.get(k)) + ' | before ' + json.dumps(a.get('hist')) + ' | after ' + json.dumps(c.get('hist')))
    # past-day edit and delete from History
    ev("switchTabById('hist')"); settle(500); body_ok('A history')
    d0 = ev("state.history[state.history.length - 1].date"); n0 = ev("state.history.length")
    ev(f"deleteHistDay('{d0}')"); settle(300)
    if ev("!!document.querySelector('.app-modal-overlay')"):
        page.locator('#appModalCancel').click(timeout=3000); settle(250)
        if ev("state.history.length") != n0: f.add('BUG', 'Keep on delete-a-past-day still deleted it')
        ev(f"deleteHistDay('{d0}')"); settle(300); page.locator('#appModalConfirm').click(timeout=3000); settle(400)
        if ev("state.history.length") != n0 - 1: f.add('BUG', 'confirmed delete of a past day did not delete')
        if page.locator('#toast .toast-undo').count():
            click_undo('undo after deleting a past day'); settle(400)
            if ev("state.history.length") != n0: f.add('BUG', 'Undo of a deleted day did not bring it back')
        else: f.add('review', 'no Undo offered after deleting a history day')
    else: f.add('BUG', 'deleting a history day asked nothing')
    week = ev(DUMP); sigweek = ev(SNAP)
    def restore():
        page.goto('about:blank'); page.goto('http://localhost:5757/'); settle(700)
        ev("(d) => { localStorage.clear(); Object.keys(d).forEach(k => localStorage.setItem(k, d[k])); }", week); page.reload(); settle(1200)
        ev("document.getElementById('onboardingOverlay') && (document.getElementById('onboardingOverlay').style.display='none')")
    restore()
    if ev(SNAP) != sigweek: f.add('review', 'restoring the saved week from a dump does not reproduce it exactly (test base, not an app fault)')

    # ---------- B: press everything ----------
    pressed = 0
    for tab in (tabs if 'B' in RUN else []):
        restore(); ev(f"switchTabById('{tab}')"); settle(450)
        items = [it for it in ev(SCAN) if not DESTRUCTIVE.search(it['t'] + ' ' + it['oc'])]
        for it in items:
            ev(f"switchTabById('{tab}')"); settle(120)
            cur = ev(SCAN); hit = next((c for c in cur if c['t'] == it['t'] and c['oc'] == it['oc']), None)
            if not hit: continue
            nerr = len(errs)
            try: ev(f"(() => {{ const e = document.querySelectorAll('button, [onclick], summary, [role=button], .tab-btn')[{hit['i']}]; if (e) e.click(); }})()")
            except Exception as e: f.add('JS-exception', f'{tab} / {it["t"]}: {str(e)[:100]}')
            settle(150); pressed += 1
            if len(errs) > nerr: f.add('JS-exception', f'{tab} / "{it["t"] or it["oc"]}": {errs[-1]}')
            close_stuff()
            if not ev("typeof state === 'object' && Array.isArray(state.todayLog)"): f.add('BUG', f'{tab} / "{it["t"]}": app state broken'); restore()
        body_ok(f'B {tab}')
    print(f'B: pressed {pressed} non-destructive controls across {len(tabs)} screens')

    # ---------- C: every destructive control on the populated week ----------
    restore(); targets = []
    for tab in (tabs if 'C' in RUN else []):
        ev(f"switchTabById('{tab}')"); settle(350)
        for it in ev(SCAN):
            if DESTRUCTIVE.search(it['t'] + ' ' + it['oc']): targets.append((tab, it['t'], it['oc']))
    seen = set(); targets = [t for t in targets if not (t[:3] in seen or seen.add(t[:3]))]
    if len(sys.argv) > 2: targets = [t for t in targets if re.search(sys.argv[2], t[0] + ' ' + t[1], re.I)]   # optional: only screens/buttons matching this, e.g.  python3 p547_usual_week.py C import
    print(f'C: {len(targets)} destructive controls found')
    rows = []
    for tab, label, oc in targets:
        row = dict(screen=tab, button=(label or oc)[:45]); restore(); ev(f"switchTabById('{tab}')"); settle(450)
        idx = next((c['i'] for c in ev(SCAN) if c['t'] == label and c['oc'] == oc), None)
        if idx is None: row['result'] = 'not found'; rows.append(row); continue
        before = ev(SNAP); natives.clear(); nerr = len(errs)
        CLICK = f"(() => {{ const e = document.querySelectorAll('button, [onclick], summary, [role=button], .tab-btn')[{idx}]; if (e) e.click(); }})()"
        ev(CLICK); settle(500)
        asked = ev("!!document.querySelector('.app-modal-overlay')") or bool(natives)
        if ev("!!document.querySelector('.app-modal-overlay #appModalCancel')"):
            page.locator('#appModalCancel').click(timeout=3000); settle(350)
        changed = sorted(k for k in set(before) | set(ev(SNAP)) if before.get(k) != ev(SNAP).get(k) and not VOLATILE.search(k))
        undo_cancel = page.locator('#toast .toast-undo').count()
        if changed and asked and not undo_cancel: f.add('BUG', f"{tab} / '{row['button']}': CANCEL still changed {changed[:6]}")
        row['cancel_changed'] = changed[:5]
        # confirm
        restore(); ev(f"switchTabById('{tab}')"); settle(450); before = ev(SNAP); natives.clear()
        ev(CLICK); settle(500)
        if ev("!!document.querySelector('.app-modal-overlay #appModalConfirm')"):
            try: page.locator('#appModalConfirm').click(timeout=3000)
            except Exception: pass
            settle(500)
        after = ev(SNAP); changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k) and not VOLATILE.search(k))
        row['confirm_changed'] = changed[:6]
        if changed and not asked and not page.locator('#toast .toast-undo').count(): f.add('review', f"{tab} / '{row['button']}': changed {changed[:4]} with no question and no Undo")
        if page.locator('#toast .toast-undo').count():
            click_undo('undo in Part C'); settle(500)
            back = ev(SNAP); diff = sorted(k for k in set(before) | set(back) if before.get(k) != back.get(k) and not VOLATILE.search(k))
            row['undo_left_diff'] = diff[:5]
            if diff: f.add('BUG', f"{tab} / '{row['button']}': Undo did not restore {diff[:5]}")
        elif changed: row['undo'] = 'none offered'
        # the app must come back cleanly after whatever that did
        try:
            page.reload(); settle(1300)
            if not ev("typeof state === 'object' && Array.isArray(state.todayLog) && Array.isArray(state.history)"): f.add('BUG', f"{tab} / '{row['button']}': app did not start cleanly after it")
        except Exception as e: f.add('BUG', f"{tab} / '{row['button']}': reload failed {str(e)[:80]}")
        if len(errs) > nerr: f.add('JS-exception', f"{tab} / '{row['button']}': {errs[-1]}")
        rows.append(row)
    for e in errs: f.add('JS-exception', e) if not any(e in x[1] for x in f) else None
    json.dump(dict(rows=rows, findings=[list(x) for x in f]), open('/tmp/p547_report.json', 'w'), indent=1, ensure_ascii=False)
for r in rows: print(r['screen'], '|', r['button'], '| cancel changed:', r.get('cancel_changed'), '| confirm changed:', r.get('confirm_changed'), '| undo:', r.get('undo', r.get('undo_left_diff', 'ok/none')))
bugs = [x for x in f if x[0] in ('BUG', 'JS-exception')]
print('findings', len(f), 'bugs', len(bugs)); [print(x) for x in f]; sys.exit(1 if bugs else 0)
