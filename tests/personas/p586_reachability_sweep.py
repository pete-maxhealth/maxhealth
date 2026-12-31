"""Persona 586 (v3.10.1544): REACHABILITY SWEEP, part of the nightly run. Pete 27 Nov: "bottom missing off the screen" has now happened five times (Library header, recipe Save, amount sheet buttons, Calories drill ...).
Two layers: (1) source lint: no height:100vh scroll boxes, no vh cap without a dvh partner (the root cause each time); (2) at three phone heights, open each main screen/sheet in the demo persona, scroll every scroll box to its end and fail if any content or button is still below the visible area, or if a full-screen overlay/sheet itself extends past the screen. Add new screens to SCREENS below when a new sheet is built. Invented data, demo persona."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
html = open(os.path.join(REPO, 'maxhealth.html')).read()
for pat, why in ((r'(?<![-\w])height:\s*100vh', 'height:100vh (use 100% or dvh)'), (r'(?<!min-)height:\s*\d+vh;(?!\s*(?:max-)?height:\s*\d+dvh)', 'height in vh with no dvh partner'), (r'max-height:\s*\d+vh;(?!\s*max-height:\s*\d+dvh)', 'max-height in vh with no dvh partner')):
    bad = [m.group(0) for m in re.finditer(pat, html) if 'min-height' not in html[max(0, m.start() - 4):m.start()]]
    # CSS rules that already carry a dvh partner on the following declaration are allowed (checked by the lookahead above)
    if bad: f.add('BUG', f'source lint: {len(bad)} x {why}, e.g. {bad[:2]}')
CHECK = """(()=>{
 const H=innerHeight, probs=[], vis=e=>{const cs=getComputedStyle(e);if(e.closest('details:not([open])')&&!e.closest('summary'))return false;if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
 // 1. fixed overlays and sheets must sit inside the screen
 for(const e of document.querySelectorAll('body *')){const cs=getComputedStyle(e); if(cs.position!=='fixed'||!vis(e))continue; const r=e.getBoundingClientRect(); if(r.width*r.height<0.25*innerWidth*H)continue; if(r.bottom>H+2||r.top<-2) probs.push('overlay '+(e.id||e.className||e.tagName)+' spans '+Math.round(r.top)+'..'+Math.round(r.bottom)+' of '+H)}
 // 2. every scroll box: scroll to the end, nothing may stay below its visible bottom
 const boxes=[...document.querySelectorAll('body *')].filter(e=>{const cs=getComputedStyle(e);return (cs.overflowY==='auto'||cs.overflowY==='scroll')&&e.scrollHeight>e.clientHeight+4&&vis(e)&&!e.classList.contains('mh-out-long')});   // mh-out-long (v3.10.1814): a very long read-out that scrolls inside itself, sitting in the page flow: the page scrolls to it, so it is not a sheet whose end must fit the screen
 for(const b of boxes){b.scrollTop=b.scrollHeight; const br=b.getBoundingClientRect(), lim=Math.min(br.bottom,H)+3; let low=0,who='';
   for(const e of b.querySelectorAll('*')){if(!vis(e)||e.children.length)continue; const cs=getComputedStyle(e); if(cs.position==='fixed')continue; const r=e.getBoundingClientRect(); if(r.height<3)continue; if(r.bottom>low){low=r.bottom;who=(e.id||e.className||e.tagName)+':'+(e.textContent||'').trim().slice(0,24)}}
   if(low>lim) probs.push('scroll box '+(b.id||b.className.toString().slice(0,30))+' still has content below the screen at its end ('+who+' at '+Math.round(low)+' > '+Math.round(lim)+')')}
 // 3. nothing may be pushed past the right edge (header buttons wrapping off the screen, Pete's Library header), unless inside its own sideways scroller
 const seen=new Set(); for(const e of document.querySelectorAll('body button, body input, body select, body [onclick], body span')){ if(!vis(e)||e.classList.contains('mh-tuck'))continue;   // the tucked mic peeks from the edge on purpose const r=e.getBoundingClientRect(); if(r.right<=innerWidth+2&&r.left>=-2)continue; let a=e.parentElement,inScroll=false; while(a&&a!==document.body){const cs=getComputedStyle(a); if((cs.overflowX==='auto'||cs.overflowX==='scroll')&&a.getBoundingClientRect().width<innerWidth-6&&a.getBoundingClientRect().right<=innerWidth+2){inScroll=true;break} if(getComputedStyle(a).position==='fixed'&&a.getBoundingClientRect().left>=innerWidth){inScroll=true;break} a=a.parentElement} if(inScroll)continue; if(r.left>=innerWidth||r.right<=0)continue; const k=(e.id||e.className||e.tagName).toString().slice(0,30); if(seen.has(k))continue; seen.add(k); probs.push('control '+k+':'+(e.textContent||'').trim().slice(0,20)+' runs off the side ('+Math.round(r.left)+'..'+Math.round(r.right)+' of '+innerWidth+')')}
 // 4. v3.10.1567 (Pete 30 Nov, Settings > About > Keep it running): text squeezed into a sliver one letter wide beside a long neighbour
 for(const e of document.querySelectorAll('body *')){ if(!vis(e)||e.children.length)continue; const tx=(e.textContent||'').trim(); if(tx.length<8)continue; const cs=getComputedStyle(e); if(cs.display==='inline'&&!e.closest('.settings-label'))continue; const r=e.getBoundingClientRect(); const lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.3; if(r.width<70&&r.height>lh*3.5) probs.push('squeezed text ('+Math.round(r.width)+'px wide, '+Math.round(r.height/lh)+' lines): '+tx.slice(0,40)) }
 // 5. v3.10.1649 (Pete 7 Dec, Add a drink): a bottom sheet taller than the screen ran off the TOP, hiding the title and name field
 for(const e of document.querySelectorAll('.save-modal, .app-modal')){ if(!vis(e))continue; const r=e.getBoundingClientRect(); if(r.top<-1) probs.push('sheet '+(e.className.toString().slice(0,24))+' runs off the top of the screen ('+Math.round(r.top)+')'); }
 return probs})()"""
OPENHELP = "[...document.querySelectorAll('span[onclick*=\"help-\"]')].forEach(q=>{try{q.click()}catch(e){}})"
SCREENS = [
 ('Missed day: Work it out', "openMissedDayModal()"), ('Missed day: Enter totals', "openMissedDayModal(); setMissedMode('manual')"),
 ('Lab check screen', "_labShot={rows:Array.from({length:8},(_,i)=>({id:null,name:'Made up result '+i,unit:'mmol/L',value:1,sign:'',date:'2026-03-02',flag:'in',on:true})),err:''}; labShotRender(); document.getElementById('labPanelModal').classList.add('open')"),
 ('All help open: Manage', "switchTabById('manage'); "+OPENHELP), ('All help open: Customise', "switchTabById('manage'); switchSubTab('settings','customise'); "+OPENHELP), ('All help open: Settings Data', "switchTabById('manage'); switchSubTab('settings','import'); "+OPENHELP),
 ('All help open: Today', "switchTabById('dash'); "+OPENHELP), ('All help open: Move', "switchTabById('move'); "+OPENHELP), ('All help open: Reports', "switchTabById('reports'); "+OPENHELP),
 ('All help open: Log', "switchTab('log'); switchSubTab('log','foods'); "+OPENHELP),
 ('Today', "switchTabById('dash')"), ('Library list', "switchTab('log'); switchSubTab('log','library')"), ('Recipes list', "switchTab('log'); switchSubTab('log','recipes')"), ('Log foods', "switchTab('log'); switchSubTab('log','foods')"), ('Log', "switchTabById('chat')"), ('Library', "switchTabById('library')"), ('Shop', "switchTabById('shop')"),
 ('Reports', "switchTabById('reports')"), ('Manage', "switchTabById('manage')"), ('Settings Data', "switchTabById('import')"), ('Move', "switchTabById('move')"),
 ('Badges pop-up', "mhBadgePopup([{def: MH_BADGE_DEFS[0], level: 7, date: ''}, {def: MH_BADGE_DEFS[0], level: 14, date: ''}, {def: MH_BADGE_DEFS[0], level: 30, date: ''}], true)"),
 ('Calories drill', "openMetricDrill('calories')"), ('Protein drill', "openMetricDrill('protein')"), ('Weight drill', "openMetricDrill('weight')"), ('Compare', "openMultiMetricOverlay()"),
 ('Amount sheet', """openFoodSearch(); document.getElementById('foodResults').innerHTML='<div class="food-result-item" data-name="Oats" data-brand="" data-kcal="380" data-prot="11" data-carb="60" data-fat="7" data-fibre="9" data-sugars="1" data-satfat="1" data-salt="0.01" data-polyols="0" data-ing="oats"></div>'; selectFoodResult(0)"""),
 ('Recipe builder', "openRecipeBuilder()"), ('Weight entry', "openWeightModal()"), ('Manage categories', "openManageCategoriesModal()"), ('Send/receive', "mhxOpen()"), ('Household sharing', "localStorage.setItem('mh_household_on','1'); localStorage.setItem('mh_household', JSON.stringify({hid:'h',mid:'m1',auth:'a',key:'k',seen:{},sent:'',at:0,members:Array.from({length:5},(_,i)=>({id:'m'+(i+1),name:'Made up phone '+i,me:!i,owner:!i}))})); mhxOpen(); mhHhOpen()"),
 ('Manage help open', "switchTabById('manage'); [...document.querySelectorAll('.settings-label')].filter(l=>l.querySelector('[id^=help-]')).forEach(l=>{const q=l.querySelector('[onclick]');q&&q.click()})"),
 ('Add a drink', "openAddDrink()"), ('Add food', "openAddFoodModal()"), ('My treats', "mhTreatChoose()"),
 ('Plan my week', "mhWeekStart()"), ('Breakfast foods', "mhBreakfastTagOpen()"), ('Nutrient audit', "mhNutrientAudit()"),
 ('Max sheet', "mhMaxOpen(); document.getElementById('mhMaxInput').value='nonsense words'; mhMaxSubmit()"),
]
CLOSERS = "try{mhMaxClose()}catch(e){}; try{document.getElementById('addFoodModal').classList.remove('open')}catch(e){}; ['closeFoodSearch','closeMetricDrill','closeMultiMetricOverlay','closeRecipeBuilder','mhxClose','closeWeightModal'].forEach(n=>{try{typeof window[n]==='function'&&window[n]()}catch(e){}}); ['mhTreatOverlay','mhWeekModal','mhBfModal','mhWeekConfirm','mhWeekRefit'].forEach(i=>{const x=document.getElementById(i);x&&x.remove()}); document.querySelectorAll('.modal-overlay.open,.modal-bg').forEach(e=>{try{e.remove()}catch(_){}});"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch()
    for (w, h) in ((360, 560), (360, 640), (412, 740)):
        page = b.new_context(viewport={'width': w, 'height': h}, service_workers='block').new_page(); errs = []
        page.on('pageerror', lambda e: errs.append(str(e)[:120])); page.on('dialog', lambda d: d.dismiss())
        page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
        ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(1800)
        for name, js in SCREENS:
            try:
                ev(CLOSERS); ev(js); page.wait_for_timeout(700)
                for p in ev(CHECK): f.add('BUG', f'{w}x{h} {name}: {p}')
            except Exception as ex:
                f.add('NOTE', f'{w}x{h} {name}: could not open ({str(ex)[:80]})')
        if errs: f.add('BUG', f'{w}x{h} page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
