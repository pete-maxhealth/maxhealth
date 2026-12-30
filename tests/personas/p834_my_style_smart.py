"""Persona 834 (v3.10.1948): Smart icon pack for the menu and buttons; save my own style, try others, get back in one tap; offered only after a change."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    def go_appearance():
        ev("const o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; switchTab('settings'); switchSubTab('settings','customise'); 0"); page.wait_for_timeout(1000)
        ev("(()=>{const w=document.getElementById('set-appearance-wrap'); if(!w.offsetHeight) toggleSection('set-appearance','set-appearance-wrap','set-appearance-icon')})()"); page.wait_for_timeout(1200)
    vis = lambda sel: ev(f"(()=>{{const e=document.querySelector('{sel}'); return !!(e&&e.offsetHeight)}})()")
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState()"); go_appearance()
    if vis('#mhStyleBar'): f.add('BUG', 'offered before anything changed')
    page.click('#ip-smart'); page.wait_for_timeout(700)
    if not vis('#mainTabRow .mh-smart'): f.add('BUG', 'Smart pack not on the top menu')
    if ev("['photoBtn','galleryBtn','searchBtn','pasteMealBtn','voiceBtn','barcodeBtn'].some(i=>!document.querySelector('#'+i+' .mh-smart'))"): f.add('BUG', 'Smart pack not on all six bottom buttons')
    if not vis('#mhStyleBar'): f.add('BUG', 'no offer to keep the style')
    page.click('#mhStyleBar >> text=Save'); page.wait_for_timeout(500)
    if vis('#mhStyleBar') or ev("(mhStyleMine()||{}).mh_icon_pack") != 'smart': f.add('BUG', 'not saved')
    ev("applyTheme('light'); setVisualTheme('forge'); applyCustomAccent('#a78bfa'); mhCardDesignSet('weight','big',true); mhStyleRender()"); page.wait_for_timeout(500)
    if 'Back to my style' not in ev("document.getElementById('mhMyStyle').innerText"): f.add('BUG', 'no way back offered')
    if ev("!!document.querySelector('#barcodeBtn .mh-smart')"): f.add('BUG', 'another style keeps the Smart buttons')
    page.click('#mhMyStyle >> text=Back to my style'); page.wait_for_timeout(900)
    r = ev("[localStorage.getItem('mh_visual_theme'), localStorage.getItem('mh_icon_pack'), localStorage.getItem('mh_custom_accent'), mhCardDesign('weight'), !!document.querySelector('#barcodeBtn .mh-smart')]")
    if r != ['none', 'smart', None, 'classic', True]: f.add('BUG', f'style not restored: {r}')
    page.reload(); page.wait_for_timeout(2000); go_appearance()
    if not vis('#mainTabRow .mh-smart') or not vis('#barcodeBtn .mh-smart') and ev("!document.querySelector('#barcodeBtn .mh-smart')"): f.add('BUG', 'Smart pack lost on reload')
    page.click('#ip-classic'); page.wait_for_timeout(700)
    if ev("!!document.querySelector('#voiceBtn .mh-smart')") or ev("!document.querySelector('#voiceBtn svg')"): f.add('BUG', 'leaving Smart does not restore the old mic')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
    page.click('#ip-smart'); page.wait_for_timeout(600); page.screenshot(path='/tmp/lay/mystyle.png')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
