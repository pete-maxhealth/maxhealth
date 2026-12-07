"""Persona 659 (v3.10.1659): 'Saved prompts' is a chip in the Log chip row, second after 'What next?', orange border, no 'Browse'; the old separate pill under the row is gone; it still opens the prompts manager; survives a re-render without duplicating; row fits at 360px."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 640}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("switchTab&&switchTab('log')"); page.wait_for_timeout(400)
    chips = ev("[...document.querySelectorAll('#quickBtnsLog .quick-btn')].map(c=>c.innerText)")
    if len(chips) < 2 or chips[0] != 'What next?' or chips[1] != '🔍 Saved prompts' or len(chips) != 2: f.add('BUG', f'1: chips should be What next? then Saved prompts only: {chips}')
    if 'Browse' in ev("document.body.innerText"): f.add('BUG', '2: the word Browse is still on screen')
    if ev("getComputedStyle(document.getElementById('savedPromptsChip')).borderTopColor") != 'rgb(249, 115, 22)': f.add('BUG', '3: border colour')
    if ev("document.getElementById('quickBtnsQuery').children.length") != 0: f.add('BUG', '4: old pill still under the row')
    ev("renderSavedPromptPills('quickBtnsQuery','quickPrompt'); renderSavedPromptPills('quickBtnsQuery','quickPrompt')")
    if ev("document.querySelectorAll('#savedPromptsChip').length") != 1: f.add('BUG', '5: duplicated on re-render')
    if ev("(()=>{const r=document.getElementById('quickBtnsLog').getBoundingClientRect();return [...document.querySelectorAll('#quickBtnsLog .quick-btn')].some(c=>{const b=c.getBoundingClientRect();return b.right>r.right+1||b.left<r.left-1})})()"): f.add('BUG', '6: a chip is cut off at 360px')
    if ev("document.getElementById('quickBtnsLog').getBoundingClientRect().height") > 100: f.add('BUG', '6b: chips take more than two lines')
    ev("document.getElementById('savedPromptsChip').click()"); page.wait_for_timeout(400)
    if not ev("[...document.querySelectorAll('.app-modal-overlay,.save-modal,.modal-overlay')].some(e=>e.offsetParent!==null || getComputedStyle(e).display!=='none')"): f.add('BUG', '7: manager did not open')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
