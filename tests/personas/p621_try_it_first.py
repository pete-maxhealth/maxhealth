"""Persona 621: "Try it first" box inside a tile's "?" (Pete, 4 Dec 2026). The digest tile's help ends with a separately coloured box: demo + guide (no video link while the clip id is empty);
the demo link opens the demo on Trends and Exit demo brings the real data back untouched. Demo persona + a real-looking test profile with invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("localStorage.setItem('mh_name','Test Person'); localStorage.setItem('mh_target_kcal','1850')")
    ev("document.getElementById('onboardingOverlay') && (document.getElementById('onboardingOverlay').style.display='none')")
    # 1: box present in the digest help; contains demo and guide, not a video (id empty)
    h = ev("mhTryItBox('digest')")
    if 'Try it first' not in h or 'Try it in the demo' not in h or 'Read how it works' not in h: f.add('BUG', f'1: box missing parts: {h[:200]}')
    if 'watch?v=C79jy2aBk3w' not in h or 'Watch it on video' not in h: f.add('BUG', '2: online, the digest box has no link to its public clip (v3.10.1601)')
    ev("Object.defineProperty(navigator,'onLine',{get:()=>false,configurable:true})")
    if 'youtube' in ev("mhTryItBox('digest')").lower(): f.add('BUG', '2b: a YouTube link shows while offline')
    ev("Object.defineProperty(navigator,'onLine',{get:()=>true,configurable:true})")
    if ev("mhTryItBox('nosuchtile')") != '': f.add('BUG', '3: a tile with no entry shows a box')
    # 2: the help text really contains it (digest card renders on Trends)
    ev("switchTabById('trends')"); page.wait_for_timeout(1200)
    help_html = ev("(document.getElementById('help-digest')||{}).innerHTML || ''")
    if help_html and 'mh-tryit' not in help_html: f.add('BUG', '4: digest help has no Try it first box')
    # 3: open the demo from the box, land on Trends, then exit and get the real data back
    ev("mhTryItDemo('doris','trends')"); page.wait_for_timeout(3500)
    if not ev("_demoMode"): f.add('BUG', '5: demo did not open')
    if ev("document.getElementById('maintab-insights').classList.contains('active')") is False: f.add('BUG', '6: did not land on Insights')
    ev("exitDemoMode()"); page.wait_for_timeout(1500)
    if ev("_demoMode"): f.add('BUG', '7: still in demo after Exit')
    if ev("localStorage.getItem('mh_name')") != 'Test Person' or ev("localStorage.getItem('mh_target_kcal')") != '1850': f.add('BUG', '8: real data not restored after the demo')
    # 4 (v3.10.1600): the four labels are in every language pack
    import json, glob
    for lp in sorted(glob.glob('lang/*.json')):
        d = json.load(open(lp, encoding='utf-8'))
        for k in ('Try it first', 'Try it in the demo', 'Watch it on video', 'Read how it works', 'More videos on YouTube'):
            if not d.get(k): f.add('BUG', '9: ' + lp + ' has no translation for ' + k)
    # 5 (v3.10.1602): every tile entry with a clip links to it online, and only to it
    for k, vid in {'carerclinician':'GH2FIpg9S2Y','tableware':'H_VuCBParPs','statsintro':'fY2eo6Wta5E','xfer':'SeZhkDB8ol4','impqr':'SeZhkDB8ol4','xfercode':'M0t8QjvM83U','langnote':'opGG-3lMYHU','hcopen':'FuIRddFKg3U','stepsplan':'78NvyX4psrA','nutrientcover':'ZMMc59sKg1A','recipesexplainer':'UxdrxP2huFw'}.items():
        b = ev("mhTryItBox('%s')" % k)
        if 'watch?v=' + vid not in b: f.add('BUG', '10: ' + k + ' does not link to its clip')
        if 'youtube.com/@petespence8577' not in b or 'More videos on YouTube' not in b: f.add('BUG', '13: ' + k + ' has no channel link')
        if ('Try it in the demo' in b) != (k in ('statsintro','carerclinician','hcopen','stepsplan','tableware','langnote','recipesexplainer')): f.add('BUG', '11: ' + k + ' offers a demo that is not set up')
    # 6 (v3.10.1608): guide links on the send/receive and nutrient-cover tiles point at anchors that exist in the guide
    guide = open('docs/user-guide.html', encoding='utf-8').read()
    for k, g in {'xfer':'g-xfer','impqr':'g-xfer','xfercode':'g-xfercode','nutrientcover':'g-nutrientcover','digest':'g-digest'}.items():
        b = ev("mhTryItBox('%s')" % k)
        if 'user-guide.html#' + g not in b or 'Read how it works' not in b: f.add('BUG', '14: ' + k + ' has no guide link to ' + g)
        if 'id="' + g + '"' not in guide: f.add('BUG', '15: guide has no anchor ' + g)
    # the box really shows inside a live help (Settings > Data > Move files out)
    ev("switchTab('settings')"); page.wait_for_timeout(600); ev("document.getElementById('settingstab-import') && document.getElementById('settingstab-import').click()"); page.wait_for_timeout(800)
    if 'mh-tryit' not in ev("(document.getElementById('help-impqr')||{}).innerHTML || ''"): f.add('BUG', '12: Move files out help has no Try it first box')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
