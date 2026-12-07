"""Persona 633: saved Coach notes (kept in state so backups carry them): two runs give two notes, a reload keeps both, tapping an earlier one shows it, the old single-note key migrates, cap 26. Based on p631 setup. The live Coach (Premium licence). The prompt carries the stitched data (daily table, measured meal times and gaps, overnight fast,
coverage counts incl. missing days); the answer is split into the four parts under translated headings; a note is saved and comes back after a reload;
too little data is refused without calling the AI; demo mode shows a labelled sample and calls no AI; free users still see the preview."""
import sys, json, base64, time; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
pay = base64.urlsafe_b64encode(json.dumps({'tier': 'premium', 'exp': int(time.time()) + 86400 * 365}).encode()).decode().rstrip('=')
LIC = f"localStorage.setItem('mh_licence','{pay}.t')"
SEED = """() => {
  const f = n => { const d = new Date(); d.setDate(d.getDate() - n); return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2); };
  const h = [];
  for (let i = 1; i <= 8; i++) h.push({ date: f(i), totals: {kcal: 1900, protein: 140, carbs: 40, fat: 90}, steps: 7000 + i * 100, sleep_duration: i === 3 ? undefined : 400,
    log: i === 5 ? [] : [{ time: '08:30', protein: 30, carbs: 10, fat: 20, description: 'eggs' }, { time: '13:00', protein: 50, carbs: 15, fat: 30, description: 'chicken' }, { time: '19:' + String(10 + i).padStart(2,'0'), protein: 60, carbs: 15, fat: 40, description: 'steak' }] });
  state.history = h; state.todayLog = [];
}"""
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("localStorage.setItem('mh_onboarded','1')"); ev(LIC); page.reload(); page.wait_for_timeout(2000)
    ev("var o=document.getElementById('onboardingOverlay'); if(o) o.remove()")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    ev(f"({SEED})()")
    ev("window._n = 0; window.callHealthAI = async (p) => { if (!/personal health coach/.test(p)) return { ok: true, text: 'x' }; window._n++; return { ok: true, text: '##1 What went well\\nRun ' + window._n + ' good.\\n##2 What drifted\\na\\n##3 A pattern worth knowing\\nb\\n##4 One thing to try this week\\nc' }; }")
    if ev("document.getElementById('coachEarlier').children.length") != 0: f.add('BUG', 'no earlier-notes section before any note')
    ev("mhCoachRun()"); page.wait_for_timeout(500)
    if ev("document.getElementById('coachEarlier').children.length") != 0: f.add('BUG', 'one note should not show an earlier list')
    ev("mhCoachRun()"); page.wait_for_timeout(500)
    if 'Earlier notes (2)' not in ev("document.getElementById('coachEarlier').innerText"): f.add('BUG', 'two notes should show Earlier notes (2)')
    if 'Run 2' not in ev("document.getElementById('coachOut').innerText"): f.add('BUG', 'newest note should be shown')
    if ev("state.coachNotes.length") != 2: f.add('BUG', 'state should hold 2 notes')
    if '"coachNotes"' not in ev("localStorage.getItem('maxhealth_v1')"): f.add('BUG', 'notes must be in the saved state (backup/export carry them)')
    page.reload(); page.wait_for_timeout(2000); ev("var o=document.getElementById('onboardingOverlay'); if(o) o.remove()")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    if 'Run 2' not in ev("document.getElementById('coachOut').innerText"): f.add('BUG', 'newest note should come back after reload')
    ev("document.querySelectorAll('#coachEarlier button')[1].click()"); page.wait_for_timeout(200)
    if 'Run 1' not in ev("document.getElementById('coachOut').innerText"): f.add('BUG', 'tapping the older date should show the older note')
    # cap
    ev("for (let i = 0; i < 30; i++) mhCoachSave({ t: Date.now() - i, parts: ['x'] })")
    if ev("state.coachNotes.length") != 26: f.add('BUG', 'cap of 26 notes')
    # migration of the single note kept before v3.10.1625
    ev("state.coachNotes = []; localStorage.setItem('mh_coach_note', JSON.stringify({ t: 1700000000000, parts: ['old', 'b', 'c', 'd'] }))")
    if ev("mhCoachNotes().length") != 1 or ev("localStorage.getItem('mh_coach_note')") is not None: f.add('BUG', 'old single note should migrate into the list')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
