"""Persona 831 (v3.10.1945): card design in Settings and search; own sleep target used by the card and the chart; cards readable in all four visual styles."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("switchTabById('dash'); 0"); page.wait_for_timeout(1200)
    ev("mhCardDesignSet('weight','bars',true); mhSleepGoalSet(8)"); page.wait_for_timeout(900)
    t = ev("document.getElementById('mhDesign-dsleep').innerText")
    if 'Target 8h 00m' not in t: f.add('BUG', f'own sleep target not on card: {t}')
    if ev("getDrillConfig('sleep').ref[0]") != 8: f.add('BUG', 'own sleep target not used by the chart')
    ev("mhSleepGoalSet(0)"); page.wait_for_timeout(600)
    if ev("getDrillConfig('sleep').ref[0]") != 7: f.add('BUG', 'recommended does not come back')
    n = 0
    for vt in ('none', 'vital', 'pulse', 'forge'):
        for th in ('light', 'midnight'):
            ev(f"applyTheme('{th}'); setVisualTheme('{vt}'); mhCardDesignSet('weight','rings',true)"); page.wait_for_timeout(900)
            bad = ev("""(()=>{const out=[]; const bg=e=>{const c=getComputedStyle(e.closest('.water-card,.weight-card,#dashSection-macros')||document.body).backgroundColor; return c};
              const L=s=>{const m=s.match(/[\\d.]+/g); if(!m||(m.length>3&&+m[3]===0)) return null; const f=v=>{v/=255; return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)}; return .2126*f(+m[0])+.7152*f(+m[1])+.0722*f(+m[2])};
              document.querySelectorAll('.mh-design .mh-d-num, .mh-design .mh-d-txt').forEach(e=>{ if(!e.offsetHeight||!e.textContent.trim()) return; const a=L(getComputedStyle(e).color); let b=L(bg(e)); if(b===null) b=L(getComputedStyle(document.body).backgroundColor); const r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05); if(r<4.5) out.push(e.textContent.slice(0,30)+' '+r.toFixed(2)); }); return out})()""")
            if bad: f.add('BUG', f'{vt}/{th}: low contrast {bad[:3]}')
            if ev("[...document.querySelectorAll('.mh-design')].some(e=>e.scrollWidth>e.clientWidth+1)"): f.add('BUG', f'{vt}/{th}: off the side')
            page.locator('#dashSection-dsleep').screenshot(path=f'/tmp/lay/st_{vt}_{th}.png'); n += 1
    ev("setVisualTheme('none'); switchTab('settings'); switchSubTab('settings','customise'); 0"); page.wait_for_timeout(900)
    ev("(()=>{const w=document.getElementById('set-appearance-wrap'); if(w&&!w.offsetHeight) toggleSection('set-appearance','set-appearance-wrap','set-appearance-icon')})()"); page.wait_for_timeout(1200)
    if ev("document.querySelectorAll('#mhDesignAll .hist-filter-btn').length") != 4: f.add('BUG', 'no card design choice in Appearance')
    elif not ev("!!document.getElementById('mhDesignAll').offsetHeight"): f.add('BUG', 'card design choice not visible')
    else:
        page.click('#mhDesignAll .hist-filter-btn >> text=Big numbers')
        if ev("['weight','macros','dsleep','dsteps'].map(mhCardDesign).join()") != 'big,big,big,big': f.add('BUG', 'Settings choice does not set all four')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
