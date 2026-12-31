"""Persona 848 (30/12/2026): every example Ask Max offers must be understood; Smart warmth on Trends rows, Guide me and the off cupboard."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
import sys

def walk(page, errors, f):
    page.wait_for_function("typeof mhMaxRoute === 'function'")
    page.evaluate("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(1800)
    bad = []
    phrases = ['how much protein', 'how much carbs', 'how much fat', 'how much fibre', 'how much sugar', 'how much salt', 'how many calories', 'how many carbs',
               'How much have I had today?', 'What do I still need today?', 'What is my weight trend?', 'What can I ask?', 'add milk to the shop', 'add eggs to my shopping list']
    phrases += page.evaluate("mhMaxVerbs().flatMap(v => (v.slots || []).map(x => x[1])).filter(x => /^How much/.test(x))")
    for q in phrases:
        rw = page.evaluate("q => mhMaxRewrite(q.toLowerCase().replace(/[?.!]+$/,''))", q)
        page.evaluate("q => { mhMaxClose(); switchTab('today'); document.getElementById('mhMaxOut').innerHTML=''; mhMaxOpen(); mhMaxSay(q); }", q); page.wait_for_timeout(900)
        txt = page.evaluate("document.getElementById('mhMaxOut').innerText")
        if 'I did not catch' in txt or 'could not find' in txt.lower() or 'Ask AI' in txt: bad.append((q, rw, txt[:80]))
    page.evaluate("mhMaxClose(); 0")
    if bad: f.add("BUG", f"Ask Max examples not understood: {bad}")
    if not page.evaluate("JSON.stringify(state.shoppingList||JSON.stringify(localStorage)).toLowerCase().includes('milk')"): f.add("BUG", "milk not on the shopping list")
    page.evaluate("setVisualTheme('smart'); switchTab('insights')"); page.wait_for_timeout(1800)
    a = page.evaluate("[document.querySelectorAll('#dv-activity-wrap .mh-row-ico').length, getComputedStyle(document.querySelector('#dv-activity-wrap .mh-wiz-emo')).display]")
    if a != [8, "none"]: f.add("BUG", f"Smart Trends rows: {a}")
    page.evaluate("setVisualTheme('clinical') "); page.wait_for_timeout(300)
    b = page.evaluate("[getComputedStyle(document.querySelector('#dv-activity-wrap .mh-row-ico')).display, getComputedStyle(document.querySelector('#dv-activity-wrap .mh-wiz-emo')).display]")
    if b[0] != "none" or b[1] == "none": f.add("BUG", f"other styles should keep the emoji: {b}")
    page.evaluate("setVisualTheme('smart'); switchTab('log'); switchSubTab('log','shop'); mhShopPaneSet('stock')"); page.wait_for_timeout(900)
    page.evaluate("switchTab('insights'); mhMaxOpen(); mhMaxWizOpen()"); page.wait_for_timeout(900)
    n = page.evaluate("[...document.querySelectorAll('.mh-wiz-ico:not(.mh-row-ico)')].filter(e => e.offsetWidth > 20).length")
    if n != 5: f.add("BUG", f"Guide me round icons: {n}")
    if errors: f.add("BUG", f"page errors {errors[:3]}")

f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 780}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    walk(page, errs, f)
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
