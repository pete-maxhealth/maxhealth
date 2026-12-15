"""Shared contrast sweep (v3.10.1789, Pete Spence 15 Dec 2026: "contrast must be accessible every time").
run_contrast(themes, visual_themes) opens the main screens of the demo persona at 390 px in each base theme x visual theme and measures every visible piece of text
against the colour it really sits on (translucent layers blended, opacity applied): 4.5:1 for normal text, 3:1 for large text (24 px, or 18.66 px bold).
Not measured: emoji-only text, text over a gradient or image, canvas charts, disabled/inactive controls (anything dimmed below 60% opacity: WCAG 1.4.3 exempts them), non-text graphics (bars, icons)."""
import sys, collections
from harness import *
from playwright.sync_api import sync_playwright
JS = r"""()=>{
 const P=c=>{const m=c.match(/[\d.]+/g)||[];return {r:+m[0],g:+m[1],b:+m[2],a:m[3]===undefined?1:+m[3]}};
 const L=({r,g,b})=>{const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)};
 const over=(t,b)=>({r:t.r*t.a+b.r*(1-t.a),g:t.g*t.a+b.g*(1-t.a),b:t.b*t.a+b.b*(1-t.a),a:1});
 const bgOf=e=>{const chain=[];let n=e,unknown=false;while(n){const cs=getComputedStyle(n);if(cs.backgroundImage!=='none')unknown=true;
   const c=P(cs.backgroundColor);if(c.a>0)chain.push(c);if(c.a>=1)break;n=n.parentElement}
   let base={r:255,g:255,b:255,a:1}; const bb=P(getComputedStyle(document.body).backgroundColor); if(bb.a>0) base=bb.a>=1?bb:over(bb,base);
   let cur=chain.length&&chain[chain.length-1].a>=1?chain.pop():base; while(chain.length)cur=over(chain.pop(),cur); return {c:cur,unknown}};
 const out=[];
 document.querySelectorAll('body *').forEach(e=>{
  if(['SCRIPT','STYLE','SVG','PATH','OPTION'].includes(e.tagName.toUpperCase()))return;
  const own=[...e.childNodes].some(n=>n.nodeType===3&&/[A-Za-z0-9]/.test(n.textContent)); if(!own)return;
  const r=e.getBoundingClientRect(); if(r.width<2||r.height<2)return;
  const cs=getComputedStyle(e); if(cs.visibility==='hidden'||cs.display==='none')return;
  let op=1,n=e;while(n){op*=parseFloat(getComputedStyle(n).opacity);n=n.parentElement} if(op<0.6)return;
  const bg=bgOf(e); if(bg.unknown)return;
  let fg=P(cs.color); fg.a*=op; const f=over(fg,bg.c);
  const l1=L(f),l2=L(bg.c),cr=(Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);
  const fs=parseFloat(cs.fontSize),fw=parseInt(cs.fontWeight)||400,large=fs>=24||(fs>=18.66&&fw>=700);
  const need=large?3:4.5; if(cr<need) out.push({t:e.textContent.trim().slice(0,28),cr:Math.round(cr*100)/100,need,col:cs.color,bg:`rgb(${Math.round(bg.c.r)},${Math.round(bg.c.g)},${Math.round(bg.c.b)})`,key:e.tagName.toLowerCase()+'.'+(typeof e.className==='string'?e.className.split(' ').slice(0,2).join('.'):'')+(e.id?'#'+e.id:'')});
 }); return out}"""
SCREENS = [('Today', "switchTabById('dash')"), ('Log foods', "switchTab('log'); switchSubTab('log','foods')"), ('Library', "switchTab('log'); switchSubTab('log','library')"), ('Recipes', "switchTab('log'); switchSubTab('log','recipes')"),
 ('Reports', "switchTabById('reports')"), ('Manage', "switchTabById('manage')"), ('Settings Data', "switchTabById('import')"), ('Move', "switchTabById('move')"),
 ('Trends', "switchTab('insights'); switchSubTab('insights','trends')"), ('Statistics', "switchTab('insights'); switchSubTab('insights','statistics')"),
 ('Max sheet', "mhMaxOpen(); document.getElementById('mhMaxInput').value='nonsense'; mhMaxSubmit()")]
def run_contrast(themes, vts, f, wait=420):
    res = collections.defaultdict(lambda: {'n': 0, 'min': 99, 'ex': '', 'screens': set(), 'need': 4.5})
    with fresh_server() as root, sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
        pg.on('dialog', lambda d: d.dismiss()); pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500)
        ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); pg.wait_for_timeout(1800)
        for th in themes:
            for vt in vts:
                # the demo persona pins its own accent; clear it so the theme's own accent is what is measured
                ev("(()=>{const st=document.documentElement.style; [...st].filter(k=>k.startsWith('--')&&k!=='--mh-zoom').forEach(k=>st.removeProperty(k))})()")
                ev("(a)=>{if(a[0]==='midnight')document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme',a[0]); if(a[1]==='none') document.documentElement.removeAttribute('data-visual-theme'); else document.documentElement.setAttribute('data-visual-theme',a[1])}", [th, vt]); pg.wait_for_timeout(200)
                for name, js in SCREENS:
                    try:
                        ev("try{mhMaxClose()}catch(e){}"); ev(js); pg.wait_for_timeout(wait)
                        for x in ev(JS):
                            d = res[(th + '/' + vt, x['key'], x['col'], x['bg'])]; d['n'] += 1; d['screens'].add(name); d['need'] = x['need']
                            if x['cr'] < d['min']: d['min'] = x['cr']; d['ex'] = x['t']
                    except Exception as ex: f.add('NOTE', f'{th}/{vt} {name}: could not open ({str(ex)[:60]})')
        b.close()
    for (t, key, col, bg), v in sorted(res.items(), key=lambda kv: (kv[0][0], kv[1]['min']))[:40]:
        f.add('BUG', f"{t} {v['min']}:1 (needs {v['need']}) x{v['n']} {key[:40]} {col} on {bg} '{v['ex']}' [{','.join(sorted(v['screens']))[:40]}]")
    if res: f.add('BUG', f'{len(res)} failing combinations, {sum(v["n"] for v in res.values())} elements in total (first 40 listed)')
