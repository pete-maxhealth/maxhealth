"""Persona 665 (v3.10.1667): the two Log chips (What next?, Saved prompts) can each be hidden in Settings > Log chips; nothing is deleted, it survives a reload, and the row disappears when both are hidden. Invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    vis = lambda i: ev("(()=>{const e=document.getElementById('%s');return !!e && e.offsetParent!==null})()" % i)
    ev("switchTabById('chat')"); page.wait_for_timeout(500)
    if not vis('treatChip') or not vis('savedPromptsChip'): f.add('BUG', '1: both chips show by default')
    ev("mhLogChipSet('whatnext', false)")
    if vis('treatChip') or not vis('savedPromptsChip'): f.add('BUG', '2: hiding What next? leaves Saved prompts')
    ev("mhLogChipSet('saved', false)")
    if vis('savedPromptsChip') or ev("document.getElementById('quickBtnsLog').style.display") != 'none': f.add('BUG', '3: both hidden, the row goes too')
    page.reload(); page.wait_for_timeout(1800); ev("switchTabById('chat')"); page.wait_for_timeout(600)
    if vis('treatChip') or vis('savedPromptsChip'): f.add('BUG', '4: hidden stays hidden after a reload')
    ev("mhLogChipSet('whatnext', true); mhLogChipSet('saved', true)")
    if not vis('treatChip') or not vis('savedPromptsChip'): f.add('BUG', '5: showing them again brings both back')
    ev("switchTabById('settings')"); page.wait_for_timeout(500)
    ev("mhLogChipSet('saved', false)")
    if ev("document.getElementById('settingChipSaved').checked") is not False or ev("document.getElementById('settingChipWhatNext').checked") is not True: f.add('BUG', '6: the Settings switches show the state')
    hits = ev("(typeof SETTINGS_SEARCH_INDEX!=='undefined'?SETTINGS_SEARCH_INDEX:[]).filter(x=>x.key==='set-logchips').length") if ev("typeof SETTINGS_SEARCH_INDEX") != 'undefined' else None
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
