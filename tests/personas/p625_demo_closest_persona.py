"""Persona 625 (v3.10.1611): 'Try it in the demo' opens the demo person closest to the user's own profile. Checks the matching rule, that the box names the person, and that every person the rule can pick actually
shows each demo tile's help in the demo (so the button never lands on an empty screen). Invented profiles only."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
def setp(ev, cond, goal, sex, age):
    ev("(a=>{const [c,g,s,y]=a; for (const [k,v] of [['mh_condition',c],['mh_goal',g],['mh_sex',s],['mh_age',y]]) { if (v==null) localStorage.removeItem(k); else localStorage.setItem(k,String(v)); }})", [cond, goal, sex, age])
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState()")
    setp(ev, None, None, None, None)
    if ev("mhDemoPersonaFor('doris')") != 'doris': f.add('BUG', '1: no profile should use the tile default')
    for args, want in [(('gbm','maintain','female',44),'maria'), (('strict_keto','lose','female',26),'sam'), (('epilepsy','maintain','male',34),'raj'), (('t2_diabetes','lose','male',47),'john'), (('general','lose','female',58),'doris')]:
        setp(ev, *args); got = ev("mhDemoPersonaFor('doris')")
        if got != want: f.add('BUG', f'2: profile {args} should pick {want}, got {got}')
    setp(ev, 'general', 'lose', 'male', 62); got = ev("mhDemoPersonaFor('doris')")
    if got != 'frank': f.add('BUG', f'3: general/lose/male/62 should pick frank (nearest age), got {got}')
    box = ev("mhTryItBox('statsintro')")
    if 'Demo person closest to you: Frank, 62' not in box or "mhTryItDemo('frank'" not in box: f.add('BUG', '4: box does not name or open Frank')
    # every person the rule can pick, across a grid of profiles, must show each demo tile's help in the demo
    keys = ev("Object.entries(MH_TRY_IT).filter(([k,v])=>v.demo).map(([k,v])=>[k,v.demo.go])")
    winners = set(ev("""(()=>{const out=[];for (const c of ['general','t2_diabetes','t1_diabetes','gbm','epilepsy','strict_keto','migraine','cluster_headache','recomp'])for (const g of ['lose','maintain','gain'])for (const s of ['male','female'])for (const a of [25,35,45,55,65,75]){localStorage.setItem('mh_condition',c);localStorage.setItem('mh_goal',g);localStorage.setItem('mh_sex',s);localStorage.setItem('mh_age',a);out.push(mhDemoPersonaFor('doris'));}return [...new Set(out)];})()"""))
    print('reachable persons:', sorted(winners))
    for pid in sorted(winners):
        page.goto('http://localhost:5757/?demo=' + pid); page.wait_for_timeout(2200)
        for k, go in keys:
            ev("switchTabById('%s')" % go); page.wait_for_timeout(250)
            if not ev("!!(document.getElementById('help-%s')||document.querySelector('.help-slot[data-id=\"%s\"]'))" % (k, k)): f.add('BUG', f'5: {pid} has no "{k}" help on the {go} screen: the demo button would land on a screen without that tile')
    # guided tour: the tile card shows real, clickable links (not flattened text) and the box text is not repeated in the body
    page.goto('http://localhost:5757/?demo=doris'); page.wait_for_timeout(2500); ev("switchTabById('manage')"); page.wait_for_timeout(1500)
    ev("mhGuideTourStart()"); page.wait_for_timeout(600)
    seen = {'tryit': 0, 'generic': 0}
    for _ in range(60):
        info = ev("(()=>{const g=document.getElementById('mhGuide'); if(!g) return null; const a=[...g.querySelectorAll('.mh-tryit a')]; return {n:a.length, hrefs:a.map(x=>x.getAttribute('href')), body:(g.querySelector('.mh-guide-body')||{}).textContent||''}})()")
        if not info: break
        if info['n'] == 0: f.add('BUG', '6: a tour tile has no links')
        if 'Try it first' in info['body'] or 'Watch it on video' in info['body']: f.add('BUG', '6: Try it first text is flattened into the tour body')
        seen['tryit' if any('youtube.com/watch' in (h or '') or (h or '').startswith('#') for h in info['hrefs']) else 'generic'] += 1
        if not ev("!!document.getElementById('mhGuideNext')") : break
        if ev("document.getElementById('mhGuideNext').textContent.includes('Done')"): break
        ev("document.getElementById('mhGuideNext').click()"); page.wait_for_timeout(120)
    print('tour tiles with own links / generic links:', seen)
    if seen['tryit'] == 0: f.add('BUG', '6: no tour tile showed its own Try it first links on the manage screen')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
