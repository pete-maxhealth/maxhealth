"""Persona 666 (v3.10.1670): optional streak badges. Off until switched on (card hidden by default), switching on works out what is already earned from history with ONE summary pop-up,
the Today card shows earned levels and how far to the next, a level once earned is kept when the run breaks (only the current run restarts, the best is kept), a new level earned later pops up once,
it survives a reload, switching off hides the card without losing anything, and Settings and search know about it."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
SEED = """(n, gapAt) => { const out = []; for (let i = 1; i <= n; i++) { const miss = gapAt && i === gapAt; const d = new Date(); d.setDate(d.getDate() - i);
  const dd = String(d.getDate()).padStart(2,'0'), mm = String(d.getMonth()+1).padStart(2,'0'), yy = String(d.getFullYear()).slice(2);
  out.push({ date: dd + '/' + mm + '/' + yy, totals: { kcal: miss ? 0 : 2000, protein: 100, carbs: 50, fat: 100 }, entries: [] }); } state.history = out; saveState(); }"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    vis = lambda i: ev("(()=>{const e=document.getElementById('%s');return !!e && e.offsetParent!==null})()" % i)
    shown = lambda i: ev("(()=>{const e=document.getElementById('%s');return !!e && getComputedStyle(e).display!=='none'})()" % i)
    txt = lambda i: ev("(document.getElementById('%s')||{}).innerText||''" % i)
    ev("switchTabById('today')"); page.wait_for_timeout(600)
    if vis('dashSection-badges'): f.add('BUG', '1: the Badges card is hidden until badges are switched on')
    if ev("mhBadgesOn()"): f.add('BUG', '1b: off by default')
    ev(SEED.replace('(n, gapAt) =>', '(a) =>').replace('{ const out', '{ const n = a[0], gapAt = a[1]; const out', 1) if False else "(" + SEED + ")(40, 0)")
    ev("mhBadgesSet(true)"); page.wait_for_timeout(600)
    if not shown('mhBadgeOverlay') or 'already earned' not in txt('mhBadgeOverlay'): f.add('BUG', '2: switching on shows one summary pop-up of what is already earned')
    if ev("document.querySelectorAll('#mhBadgeOverlay').length") != 1: f.add('BUG', '2b: exactly one pop-up')
    ev("document.getElementById('mhBadgeOverlay')?.remove()")
    if not vis('dashSection-badges'): f.add('BUG', '3: switching on shows the card')
    t = txt('badgesRows')
    for lv in ('7', '14', '30'):
        if ('📝 ' + lv) not in t: f.add('BUG', f'4: level {lv} earned from a 40 day history ({t[:120]!r})')
    if '📝 60' in t or '20 to go for the 60 day badge' not in t: f.add('BUG', f'5: progress to the next level ({t[:160]!r})')
    # break the run: a gap 3 days ago; only the current run restarts, earned levels and best stay
    ev("(" + SEED + ")(40, 3)"); ev("mhBadgesRefresh(true)")
    t = txt('badgesRows')
    for lv in ('7', '14', '30'):
        if ('📝 ' + lv) not in t: f.add('BUG', f'6: level {lv} is kept after the run breaks ({t[:160]!r})')
    if '2 now' not in t or 'best 40' not in t: f.add('BUG', f'7: current run restarts and the best is kept ({t[:160]!r})')
    # a new level later pops up once
    ev("(" + SEED + ")(61, 0)"); ev("mhBadgesRefresh(false)"); page.wait_for_timeout(400)
    if not shown('mhBadgeOverlay') or '60 days' not in txt('mhBadgeOverlay') or 'already earned' in txt('mhBadgeOverlay'): f.add('BUG', '8: earning the 60 day level pops up once')
    ev("document.getElementById('mhBadgeOverlay')?.remove()"); ev("mhBadgesRefresh(false)")
    if shown('mhBadgeOverlay'): f.add('BUG', '9: the same level does not pop up again')
    page.reload(); page.wait_for_timeout(1800); ev("document.getElementById('onboardingOverlay')?.remove()"); ev("switchTabById('today')"); page.wait_for_timeout(800)
    if not vis('dashSection-badges') or '📝 60' not in txt('badgesRows'): f.add('BUG', '10: still on, with the earned levels, after a reload')
    ev("mhBadgesSet(false)"); page.wait_for_timeout(300)
    if vis('dashSection-badges'): f.add('BUG', '11: switching off hides the card')
    ev("mhBadgesSet(true)"); page.wait_for_timeout(300)
    if shown('mhBadgeOverlay') or '📝 60' not in txt('badgesRows'): f.add('BUG', '12: switching back on keeps everything earned and does not pop up again')
    ev("document.getElementById('mhBadgeOverlay')?.remove()")
    ev("switchTabById('settings')"); page.wait_for_timeout(500)
    if ev("document.getElementById('settingBadgesOn').checked") is not True: f.add('BUG', '13: the Settings switch shows the state')
    idx = ev("(typeof SETTINGS_SEARCH_INDEX!=='undefined'?SETTINGS_SEARCH_INDEX:[]).filter(x=>x.key==='set-badges'||x.key==='dash-badges').length") if ev("typeof SETTINGS_SEARCH_INDEX") != 'undefined' else None
    if idx is not None and idx != 2: f.add('BUG', f'14: both search entries ({idx})')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
