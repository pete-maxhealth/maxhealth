"""Persona 614: icon-only controls get a spoken name (aria-label), role=button and keyboard focus; controls with words, or that already had a label, are left alone; Enter works; Spanish labels; a count of what is still unlabelled."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
JS_UNL = """() => [...document.querySelectorAll('[onclick]')].filter(el => !['INPUT','SELECT','TEXTAREA','A'].includes(el.tagName) && !el.getAttribute('aria-label') && !el.getAttribute('title') && el.offsetParent !== null).filter(el => { const t = (el.textContent||'').replace(/[\\uFE0F\\u200D\\s]/g,''); return t && t.length <= 3 && !/[A-Za-z0-9\\u00C0-\\u024F]{2,}/.test(t); }).map(el => (el.textContent||'').trim() + ' | ' + (el.getAttribute('onclick')||'').slice(0,40))"""
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/?demo=maria'); page.wait_for_timeout(2500)
    page.evaluate("localStorage.setItem('mh_onboarded','1')")
    ev = page.evaluate
    left = {}
    for name, js in [('today', "switchTab('dashboard')"), ('shop', "switchTab('log'); switchSubTab('log','shop')"), ('library', "switchTab('log'); switchSubTab('log','library')"), ('settings', "switchTab('settings')"), ('trends', "switchTab('insights')")]:
        ev(js); page.wait_for_timeout(900)
        left[name] = ev(JS_UNL)
    ev("switchTab('log'); switchSubTab('log','shop')"); page.wait_for_timeout(700)
    ev("(() => { const s = mhShopLoad(); mhShopSetAdd(s, 'Zzq Heylo', 'own', '', null); mhShopSave(s); mhShopRender(); })()"); page.wait_for_timeout(800)
    labelled = ev("[...document.querySelectorAll('[data-a11y=\"1\"]')].map(e => e.getAttribute('aria-label'))")
    if len(labelled) < 3: f.add('BUG', f'few icon controls got a spoken name: {labelled}')
    bad = ev("[...document.querySelectorAll('[data-a11y=\"1\"]')].filter(e => e.tagName !== 'BUTTON' && (e.getAttribute('role') !== 'button' || e.getAttribute('tabindex') !== '0')).length")
    if bad: f.add('BUG', f'{bad} labelled non-buttons lack role/tabindex')
    if ev("document.querySelectorAll('[data-a11y=\"1\"][aria-label=\"\"]').length"): f.add('BUG', 'empty label')
    # words are left alone
    if ev("[...document.querySelectorAll('button')].filter(b => /Copy list/.test(b.textContent) && b.getAttribute('data-a11y') === '1').length"): f.add('BUG', 'a control with words was relabelled')
    # existing aria-label kept
    ev("document.body.insertAdjacentHTML('beforeend', '<span id=\"zq\" onclick=\"window._zq=1\" aria-label=\"Mine\">✕</span><span id=\"zr\" onclick=\"window._zr=(window._zr||0)+1\">✕</span>')"); page.wait_for_timeout(900)
    if ev("document.getElementById('zq').getAttribute('aria-label')") != 'Mine': f.add('BUG', 'existing aria-label replaced')
    if ev("document.getElementById('zr').getAttribute('aria-label')") != 'Close': f.add('BUG', 'x label should be Close')
    ev("document.getElementById('zr').focus()"); page.keyboard.press('Enter'); page.wait_for_timeout(100)
    if ev("window._zr") != 1: f.add('BUG', 'Enter should click a labelled icon control')
    # a search box's ✕ empties the box, so it must not be read out as Close
    ev("openFoodSearch()"); page.wait_for_timeout(900)
    names = ev("[...document.querySelectorAll('#foodSearchOverlay .mh-x, #foodSearchOverlay .mh-x-close')].filter(e => e.offsetParent !== null).map(e => e.getAttribute('aria-label'))")
    if names != ['Clear', 'Close']: f.add('BUG', f'food search clear/close names wrong: {names}')
    ev("closeFoodSearch()")
    # Spanish
    ev("mhLangSet('es')"); page.wait_for_timeout(3500); ev("localStorage.setItem('mh_onboarded','1')")
    ev("document.body.insertAdjacentHTML('beforeend', '<span id=\"zs\" onclick=\"0\">✕</span>')"); page.wait_for_timeout(900)
    if ev("document.getElementById('zs').getAttribute('aria-label')") != 'Cerrar': f.add('BUG', 'Spanish label missing')
    print('UNLABELLED', {k: len(v) for k, v in left.items()}, [x for v in left.values() for x in v][:14])
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', f.items if hasattr(f, 'items') else f)
