"""Persona 631: the live Coach (Premium licence). The prompt carries the stitched data (daily table, measured meal times and gaps, overnight fast,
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
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev = page.evaluate
    ev("localStorage.setItem('mh_onboarded','1')")
    # free user: preview only
    page.reload(); page.wait_for_timeout(2000); ev("var o=document.getElementById('onboardingOverlay'); if(o) o.remove()")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    if ev("getComputedStyle(document.getElementById('coachLive')).display") != 'none': f.add('BUG', 'free user must not see the live Coach')
    if ev("getComputedStyle(document.getElementById('coachPreview')).display") == 'none': f.add('BUG', 'free user should see the preview')
    # premium
    ev(LIC); page.reload(); page.wait_for_timeout(2000); ev("var o=document.getElementById('onboardingOverlay'); if(o) o.remove()")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    if ev("getComputedStyle(document.getElementById('coachLive')).display") == 'none': f.add('BUG', 'premium user should see the live Coach')
    if '🧭 Coach' != ev("document.getElementById('coachTitleTxt').textContent"): f.add('BUG', f"title should be just Coach: {ev('document.getElementById(\"coachTitleTxt\").textContent')!r}")
    # too little data: refused, AI not called
    ev("state.history = []; state.todayLog = []; window._coachCalls = 0; window.callHealthAI = async (p) => { if (/personal health coach/.test(p)) window._coachCalls++; return { ok: true, text: 'x' }; }")
    ev("mhCoachRun()"); page.wait_for_timeout(300)
    if 'at least 3 days' not in ev("document.getElementById('coachOut').innerText"): f.add('BUG', 'too little data should say so')
    if ev("window._coachCalls") != 0: f.add('BUG', 'AI was called with too little data')
    # full run with a stubbed AI
    ev(f"({SEED})()")
    ev("window._coachPrompt = ''; window.callHealthAI = async (p) => { if (!/personal health coach/.test(p)) return { ok: true, text: 'x' }; window._coachPrompt = p; window._coachCalls++; return { ok: true, text: '##1 What went well\\nProtein was steady at 140g.\\n##2 What drifted\\nSleep is missing on one day.\\n##3 A pattern worth knowing\\nDinner at 19:11 matched the longest sleeps.\\n##4 One thing to try this week\\nFinish dinner by 7pm on three nights.' }; }")
    ev("mhCoachRun()"); page.wait_for_timeout(600)
    pr = ev("window._coachPrompt")
    for want in ('When the person ate, from logged meal times', 'first_meal,last_meal', '08:30', 'Coverage: of 7 days, 6 have logged meal times', 'have sleep', 'never guess'):
        if want not in pr: f.add('BUG', f'prompt missing {want!r}')
    if ev("window._coachCalls") != 1: f.add('BUG', f'expected exactly one AI call, got {ev("window._coachCalls")}')
    txt = ev("document.getElementById('coachOut').innerText")
    for want in ('What went well', 'Protein was steady', 'What drifted', 'A pattern worth knowing', 'One thing to try this week', 'Finish dinner by 7pm', 'It read 7 days', 'Meal times on 6', 'Not medical advice', 'See meal times'):
        if want not in txt: f.add('BUG', f'note missing {want!r}: {txt[:300]!r}')
    if '##' in txt: f.add('BUG', 'markers leaked into the note')
    # 28 days chip persists and a saved note comes back after a reload
    ev("mhCoachSetDays(28)"); page.wait_for_timeout(200)
    if ev("localStorage.getItem('mh_coach_days')") != '28': f.add('BUG', '28-day choice not kept')
    ev("mhCoachSetDays(7)")
    page.reload(); page.wait_for_timeout(2000); ev("var o=document.getElementById('onboardingOverlay'); if(o) o.remove()")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    if 'Protein was steady' not in ev("document.getElementById('coachOut').innerText"): f.add('BUG', 'saved note lost after a reload')
    # AI failure is shown, not swallowed
    ev("window.callHealthAI = async () => ({ ok: false, error: 'No connection' })"); ev("document.getElementById('coachOut').textContent=''"); ev(f"({SEED})()"); ev("mhCoachRun()"); page.wait_for_timeout(400)
    if 'No connection' not in ev("document.getElementById('coachOut').innerText"): f.add('BUG', 'AI error not shown')
    if ev("document.getElementById('coachGo').disabled"): f.add('BUG', 'button left disabled after an error')
    # demo mode: labelled sample, no AI
    ev("window._coachCalls = 0; window.callHealthAI = async (p) => { if (/personal health coach/.test(p)) window._coachCalls++; return { ok: true, text: 'x' }; }; _demoMode = true; document.getElementById('coachOut').textContent=''; mhCoachRun()"); page.wait_for_timeout(300)
    t = ev("document.getElementById('coachOut').innerText")
    if 'SAMPLE NOTE (DEMO DATA, NOT AI)' not in t: f.add('BUG', f'demo note must be labelled: {t[:160]!r}')
    if ev("window._coachCalls") != 0: f.add('BUG', 'demo mode must not call the AI')
    ev("_demoMode = false")
    # translated headings
    ev("localStorage.setItem('mh_lang','de')"); page.reload(); page.wait_for_timeout(2500); ev("var o=document.getElementById('onboardingOverlay'); if(o) o.remove()")
    ev("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(800)
    t = ev("document.getElementById('coachCard').innerText")
    for eng in ('Generate my Coach note', 'Last 7 days', 'What went well', 'Not medical advice', 'It read'):
        if eng in t: f.add('BUG', f'de: English left on the Coach card: {eng!r}')
    ev("localStorage.removeItem('mh_lang')")
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
