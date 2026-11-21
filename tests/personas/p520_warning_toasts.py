"""Persona 520: warnings that appear as a toast are noticed (Pete 21 Nov). A refusal or failure shows in the red wash with a warning mark, stays up longer and a tap dismisses it; ordinary confirmations (Saved, Undo offers, Error log cleared)
stay as they were. Checks the real red token in both themes, the text is unchanged (translation still matches), the classifier against real messages from the app, and an Undo toast is never turned red. NOT covered: every call site on the phone."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
src = open('maxhealth.html', encoding='utf-8').read()
msgs = sorted({a or b for a, b in re.findall(r"showToast\(\s*(?:'([^'\n]{3,140})'|\"([^\"\n]{3,140})\")", src)})
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for th in ('dark', 'light'):
        pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1000)
        ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()")
        if th == 'light': ev("document.documentElement.setAttribute('data-theme','light')")
        ev("showToast('That passphrase is too short. Use at least 8 characters.')"); pg.wait_for_timeout(500)
        r = ev("""(()=>{const t=document.getElementById('toast'),cs=getComputedStyle(t),p=document.createElement('i');p.style.color=getComputedStyle(document.documentElement).getPropertyValue('--red');document.body.appendChild(p);const red=getComputedStyle(p).color;p.remove();
          return {bad:t.classList.contains('toast-bad'),col:cs.color===red,bord:cs.borderTopColor===red,txt:t.innerText,mark:getComputedStyle(t.firstChild,'::before').content,role:t.getAttribute('role')}})()""")
        chk(r['bad'] and r['col'] and r['bord'], f'{th}: warning toast is not red: {r}'); chk(r['mark'].strip('"') == '⚠ ', f'{th}: no warning mark: {r}')
        chk(r['txt'].strip() == 'That passphrase is too short. Use at least 8 characters.', f'{th}: text changed: {r["txt"]!r}')
        ev("showToast('Saved ✓')"); pg.wait_for_timeout(400); chk(not ev("document.getElementById('toast').classList.contains('toast-bad')"), f'{th}: a plain confirmation turned red')
        ev("showToast('Saved ✓')"); pg.wait_for_timeout(300)
        g = ev("(()=>{const t=document.getElementById('toast'),cs=getComputedStyle(t),p=document.createElement('i');p.style.color=getComputedStyle(document.documentElement).getPropertyValue('--accent');document.body.appendChild(p);const a=getComputedStyle(p).color;p.remove();return {good:t.classList.contains('toast-good'),bord:cs.borderTopColor===a,mark:getComputedStyle(t.firstChild,'::before').content}})()")
        chk(g['good'] and g['bord'], f'{th}: Saved toast not green: {g}'); chk(g['mark'] in ('none', 'normal', '""'), f'{th}: double tick on a message that has one: {g}')
        ev("showToast('Added to shopping list')"); pg.wait_for_timeout(300)
        chk(ev("document.getElementById('toast').classList.contains('toast-good')") and ev("getComputedStyle(document.getElementById('toast').firstChild,'::before').content").strip('"') == '✓ ', f'{th}: plain success lacks a tick')
        ev("showToast('Could not save: name needed')"); chk(not ev("document.getElementById('toast').classList.contains('toast-good')"), f'{th}: a warning went green')
        ev("showToast('Deleted', 'Undo', ()=>{})"); chk(not ev("document.getElementById('toast').classList.contains('toast-bad')"), f'{th}: an Undo toast turned red')
        ev("showToast('Copy failed — try again')"); chk(ev("document.getElementById('toast').classList.contains('toast-bad')"), f'{th}: Copy failed not red')
        pg.click('#toast'); pg.wait_for_timeout(500); chk(not ev("document.getElementById('toast').classList.contains('show')"), f'{th}: a tap did not dismiss the warning')
    ev("showToast('Could not reach the server to list backups')"); pg.wait_for_timeout(5200)
    chk(ev("document.getElementById('toast').classList.contains('show')"), 'a warning disappeared before it could be read (2 s)')
    bad = [m for m in msgs if ev("(m)=>mhToastIsBad(m)", m)]
    chk(100 <= len(bad) <= 125, f'classifier flags {len(bad)} of {len(msgs)} real messages (expected about 104)')
    for ok in ('Error log cleared', 'Nothing uncategorized right now ✓', 'Saved ✓', 'Added to shopping list'): chk(not ev("(m)=>mhToastIsBad(m)", ok), f'wrongly flagged: {ok}')
    for w in ('Tick at least one thing to share', 'Nothing to send yet', 'Sync failed — server error', 'Invalid weight'): chk(ev("(m)=>mhToastIsBad(m)", w), f'missed warning: {w}')
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
