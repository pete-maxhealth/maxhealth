"""Persona 624 (v3.10.1610): the YouTube-logo channel link sits with the guide links (welcome card and Guides row on Today), shows only online, points at the channel, and the Try it first box uses the same logo. Invented data only."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    ctx = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, device_scale_factor=2, service_workers='block'); page = ctx.new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/?demo=doris'); page.wait_for_timeout(2500)
    ev("mhYtPills()")
    n = ev("[...document.querySelectorAll('a[data-mh-yt]')].length")
    if n != 2: f.add('BUG', f'1: expected 2 YouTube pills (welcome, Guides row), found {n}')
    vis = ev("[...document.querySelectorAll('a[data-mh-yt]')].map(a=>[a.style.display,a.getAttribute('href'),a.textContent.trim(),!!a.querySelector('svg')])")
    for d, h, t, sv in vis:
        if d != 'inline-flex' or h != 'https://www.youtube.com/@petespence8577' or t not in ('More videos on YouTube', 'Videos') or not sv: f.add('BUG', f'2: pill wrong online: {[d,h,t,sv]}')
    # sits in the same row as the other guide links
    same = ev("[...document.querySelectorAll('a[data-mh-yt]')].map(a=>!!a.parentElement.querySelector('a[href=\"docs/user-guide.html\"]'))")
    if not all(same): f.add('BUG', f'3: pill not in the same row as the How it works link: {same}')
    ctx.set_offline(True); page.wait_for_timeout(500); ev("window.dispatchEvent(new Event('offline'))")
    off = ev("[...document.querySelectorAll('a[data-mh-yt]')].map(a=>a.style.display)")
    if any(d != 'none' for d in off): f.add('BUG', f'4: pills still shown offline: {off}')
    ctx.set_offline(False); ev("window.dispatchEvent(new Event('online'))")
    on = ev("[...document.querySelectorAll('a[data-mh-yt]')].map(a=>a.style.display)")
    if any(d != 'inline-flex' for d in on): f.add('BUG', f'5: pills not back online: {on}')
    box = ev("mhTryItBox('statsintro')")
    if 'M9.6 4.8' not in box or 'More videos on YouTube' not in box or '📺' in box: f.add('BUG', '6: Try it first box does not use the logo')
    # look: screenshot the Guides row light and dark
    ev("var e=document.getElementById('dashSection-guides'); e && e.scrollIntoView({block:'center'})"); page.wait_for_timeout(400)
    for th in ('light', 'dark'):
        ev("document.documentElement.setAttribute('data-theme','%s')" % th); page.wait_for_timeout(300)
        el = page.locator('#dashSection-guides'); el.screenshot(path='/tmp/claude-0/yt_%s.png' % th)
        w = ev("(()=>{const r=document.querySelector('#dashSection-guides').getBoundingClientRect();return [r.right<=innerWidth+1]})()")
        if not w[0]: f.add('BUG', f'7: guides row runs off the right edge in {th}')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
