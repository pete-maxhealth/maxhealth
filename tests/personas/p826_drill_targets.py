"""Persona 826 (v3.10.1940): Calories, Protein and Carbs detail screens and the carb warning use the person's own targets, not built-in defaults."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'")
    ev("localStorage.setItem('mh_target_kcal','1777'); localStorage.setItem('mh_target_protein','111'); localStorage.setItem('mh_target_carbs','88'); localStorage.removeItem('mh_ceil_standard')")
    ev("(()=>{const h=[]; for(let i=1;i<=5;i++){const d=new Date(); d.setDate(d.getDate()-i); h.push({date:localISODate(d),totals:{kcal:1750,protein:115,carbs:60,fat:50},dayMode:'standard',log:[]})} state.history=h; saveState()})()")
    for metric, want in (('calories', '1,777 kcal'), ('protein', '111g'), ('carbs', '88g')):
        ev(f"switchTabById('dash'); openMetricDrill('{metric}')"); page.wait_for_timeout(900)
        txt = ev("[...document.querySelectorAll('.drill-section')].map(e=>e.innerText).join(' ')")
        if want not in txt: f.add('BUG', f'{metric} detail does not show your target {want}: {txt[:160]!r}')
        ev("closeMetricDrill()")
    got = ev("""(()=>{const sent=[]; window.Notification={permission:'granted'}; window.getNotifPrefs=()=>({carb:true}); window.sendMHNotification=(t,b)=>{sent.push(b);return Promise.resolve(true)};
      const src=checkCarbCeilingNotif.toString(); Object.keys(localStorage).filter(k=>k.startsWith('mh_carb_notif_')).forEach(k=>localStorage.removeItem(k));
      const m=/(\\w+)\\(\\s*['"`]/.exec(src.slice(src.indexOf('threshold')+20)); if(m) window[m[1]]=(t,b)=>{sent.push(b);return Promise.resolve(true)};
      checkCarbCeilingNotif(80); return sent})()""")
    if not any('88' in str(x) or '8g' in str(x) for x in got): f.add('BUG', f'carb warning did not use the 88g ceiling: {got}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
