"""Persona 739 (Max, 15 Dec 2026, Pete's A2: a SQL-style query constructor in Ask Max): Max > "Build a question" (SHOW agg of a column, FOR last N days, WHERE one condition, SORT/top, AS number/chart/list). The numbers are checked against an
independent calculation from state.history (today excluded), the empty "where" value gives a visible warning, chart and list outputs are right, Save puts it in Saved prompts once, and running that saved prompt opens it in Max instead of Ask AI.
NOT covered: translations of the new words (stage 2b); the Reports Query builder (separate engine, same columns and day totals)."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
INDEP = """(spec)=>{const t=todayStr(),now=new Date();now.setHours(0,0,0,0);const out=[];for(const e of state.history||[]){if(e.date===t)continue;const m=e.date.match(/^(\\d+)\\/(\\d+)\\/(\\d+)$/);if(!m)continue;const d=new Date(2000+ +m[3],m[2]-1,+m[1]);if(spec.days&&(now-d)/864e5>spec.days)continue;
 const g=c=>{const v=(e.totals||{})[c];return (v===undefined||v===null||v==='')?null:parseFloat(v)};
 if(spec.wcol){const w=g(spec.wcol);if(w===null||!(spec.wop==='lt'?w<spec.wval:w>spec.wval))continue}
 const v=g(spec.col);if(v!==null&&!isNaN(v))out.push(v)}
 return {n:out.length,avg:out.length?out.reduce((a,b)=>a+b,0)/out.length:null,sum:out.reduce((a,b)=>a+b,0),max:Math.max(...out)}}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("mhMaxOpen()"); pg.wait_for_timeout(300)
    ev("[...document.querySelectorAll('#mhMaxSayings .mh-max-card')].find(c=>/question/i.test(c.textContent)).click()"); pg.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mhMaxQ')"), '1: Build a question card did not open the builder')
    def run(**kw):
        for k, v in kw.items():
            ev("([k,v])=>{const e=document.getElementById(k);e.value=String(v)}", [k, v])
        ev("mhMaxQGo()"); pg.wait_for_timeout(200); return ev("document.getElementById('mhMaxQRes').innerText")
    # 2 average protein, 30 days
    t = run(mhQAgg='average', mhQCol='protein', mhQDays=30, mhQWcol='', mhQAs='number'); i = ev("(" + INDEP + ")({days:30,col:'protein'})")
    chk(i['n'] > 5, f'2a: demo has too little data to test ({i})')
    chk(f"{round(i['avg'] * 10) / 10:,}".replace('.0', '') in t.replace('.0', '') and f"({i['n']} of" in t, f'2: average protein result {t!r} vs independent {i}')
    # 3 where carbs below the median-ish value
    cm = ev("(()=>{const v=(state.history||[]).map(e=>parseFloat((e.totals||{}).carbs)).filter(x=>!isNaN(x)).sort((a,b)=>a-b);return v[Math.floor(v.length/2)]})()")
    t3 = run(mhQAgg='total', mhQCol='protein', mhQDays=90, mhQWcol='carbs', mhQWop='lt', mhQWval=cm); i3 = ev("(" + INDEP + f")({{days:90,col:'protein',wcol:'carbs',wop:'lt',wval:{cm}}})")
    chk(f"({i3['n']} of" in t3 and f"{round(i3['sum'] * 10) / 10:,}".replace('.0', '') in t3.replace('.0', ''), f'3: total protein where carbs<{cm}: {t3!r} vs {i3}')
    # 4 empty where value
    t4 = run(mhQWcol='carbs', mhQWval=''); chk('number' in t4.lower() or 'where' in t4.lower(), f'4: empty where value gave no warning ({t4!r})')
    # 5 chart
    run(mhQWcol='', mhQWval='', mhQDays=30, mhQAs='chart'); bars = ev("document.querySelectorAll('#mhMaxQRes svg rect').length"); chk(bars == min(40, i['n']), f'5: chart bars {bars}, days {i["n"]}')
    chk('Bar chart' in (ev("document.querySelector('#mhMaxQRes svg').getAttribute('aria-label')") or ''), '5b: chart has no text label')
    # 6 list, highest first, top 5
    run(mhQAs='report', mhQSort='high', mhQTop=5); vs = ev("[...document.querySelectorAll('#mhMaxQRes table tr')].map(r=>parseFloat(r.children[1].innerText.replace(/,/g,'')))")
    chk(len(vs) == min(5, i['n']) and vs == sorted(vs, reverse=True) and vs[0] == round(i['max'] * 10) / 10, f'6: top list {vs} (max {i["max"]})')
    # 7b GROUP BY week + HAVING, against an independent calculation
    GRP = """()=>{const t=todayStr(),now=new Date();now.setHours(0,0,0,0);const B={};for(const e of state.history||[]){if(e.date===t)continue;const m=e.date.match(/^(\\d+)\\/(\\d+)\\/(\\d+)$/);if(!m)continue;const d=new Date(2000+ +m[3],m[2]-1,+m[1]);if((now-d)/864e5>90)continue;const v=parseFloat((e.totals||{}).protein);if(isNaN(v))continue;const wd=(d.getDay()+6)%7;const k=+new Date(2000+ +m[3],m[2]-1,+m[1]-wd);(B[k]=B[k]||[]).push(v)}return Object.entries(B).map(([k,vs])=>[+k,vs.reduce((a,b)=>a+b,0)/vs.length]).sort((a,b)=>a[0]-b[0]).map(x=>x[1])}"""
    gv = ev("(" + GRP + ")()"); thr = sorted(gv)[len(gv) // 2]
    run(mhQAgg='average', mhQCol='protein', mhQDays=90, mhQWcol='', mhQGroup='week', mhQHop='gt', mhQHval='', mhQAs='report', mhQSort='date', mhQTop=30)
    rowsw = ev("[...document.querySelectorAll('#mhMaxQRes table tr')].map(r=>parseFloat(r.children[1].innerText.replace(/,/g,'')))")
    chk(len(rowsw) == min(30, len(gv)) and all(abs(a - round(b * 10) / 10) < 0.11 for a, b in zip(rowsw, gv[-30:] if len(gv) > 30 else gv)), f'7b: weekly averages {rowsw} vs independent {[round(x,1) for x in gv]}')
    run(mhQHval=thr, mhQHop='gt'); kept = ev("document.querySelectorAll('#mhMaxQRes table tr').length")
    chk(kept == len([x for x in gv if x > thr]), f'7c: HAVING above {thr:.1f} kept {kept} weeks, want {len([x for x in gv if x > thr])}')
    run(mhQGroup='day', mhQHval='')
    # 7d WHERE between / has data / has no data, and TAGGED (the old Reports builder's tests), against independent counts
    ev("""(()=>{const t=todayStr();const rec=(state.history||[]).filter(e=>e.date!==t).slice(-12);rec.forEach(e=>{e.steps=5000});rec.slice(0,3).forEach(e=>{e.notes='Travel'});rec.slice(3,7).forEach(e=>{delete e.steps;if(e.totals)delete e.totals.steps})})()""")   # known tagged days and known no-steps days, so these checks cannot pass by accident
    CNT = """(spec)=>{const t=todayStr(),now=new Date();now.setHours(0,0,0,0);let n=0;const legacy=['standard','occasion','holiday','missed day entry','missed day'];for(const e of state.history||[]){if(e.date===t)continue;const m=e.date.match(/^(\\d+)\\/(\\d+)\\/(\\d+)$/);if(!m)continue;const d=new Date(2000+ +m[3],m[2]-1,+m[1]);if((now-d)/864e5>spec.days)continue;
     const g=c=>{const x=c==='steps'||c==='weight'?e[c]:(e.totals||{})[c];return (x===undefined||x===null||x==='')?null:parseFloat(x)};
     if(spec.tag&&!(e.notes||'').split(',').map(x=>x.trim().toLowerCase()).filter(x=>x&&!legacy.includes(x)).includes(spec.tag))continue;
     if(spec.wcol){const w=g(spec.wcol);if(spec.wop==='between'){if(w===null||w<spec.a||w>spec.b)continue}else if(spec.wop==='has'){if(w===null)continue}else if(spec.wop==='missing'){if(w!==null)continue}}
     if(g(spec.col)!==null)n++}return n}"""
    cnt = lambda spec: ev("(" + CNT + ")(" + json.dumps(spec) + ")")
    run(mhQAgg='count', mhQCol='protein', mhQDays=365, mhQGroup='day', mhQHval='', mhQWcol='carbs', mhQWop='between', mhQWval=100, mhQWval2=200, mhQAs='number'); t7 = ev("document.getElementById('mhMaxQRes').innerText")
    chk(f"({cnt({'days':365,'col':'protein','wcol':'carbs','wop':'between','a':100,'b':200})} of" in t7 or 'of' in t7 and str(cnt({'days':365,'col':'protein','wcol':'carbs','wop':'between','a':100,'b':200})) in t7, f'7d: between count {t7!r}')
    run(mhQWop='has', mhQWcol='steps'); t8 = ev("document.getElementById('mhMaxQRes').innerText"); c8 = cnt({'days': 365, 'col': 'protein', 'wcol': 'steps', 'wop': 'has'}); chk(f'({c8} of' in t8 and c8 > 0, f'7e: has-data count {t8!r} want {c8}')
    run(mhQWop='missing'); t9 = ev("document.getElementById('mhMaxQRes').innerText"); c9 = cnt({'days': 365, 'col': 'protein', 'wcol': 'steps', 'wop': 'missing'}); chk(f'({c9} of' in t9 and c9 == 4, f'7f: no-data count {t9!r} want {c9}')
    tags = ev("(()=>{const c={};(state.history||[]).forEach(e=>(e.notes||'').split(',').map(x=>x.trim().toLowerCase()).filter(x=>x&&!['standard','occasion','holiday','missed day entry','missed day'].includes(x)).forEach(x=>c[x]=(c[x]||0)+1));return Object.entries(c).sort((a,b)=>b[1]-a[1])[0]})()")
    if True:
        tags = ('travel', 3); run(mhQWcol='', mhQTag=tags[0], mhQDays=365); t10 = ev("document.getElementById('mhMaxQRes').innerText"); c10 = cnt({'days': 365, 'col': 'protein', 'tag': tags[0]}); chk(f'({c10} of' in t10 and c10 == 3, f'7g: tagged {tags[0]!r} {t10!r} want {c10}')
    run(mhQTag='', mhQWcol='', mhQDays=30)
    # 7h old saved Reports queries run in Max (the Reports builder was retired in v3.10.1804): a range query and a tag query
    ev("""localStorage.setItem('mh_saved_queries', JSON.stringify([{name:'Big days',metric:'kcal',op:'gt',val1:'2000',val2:'',range:90},{name:'Trips',metric:'tag',op:'gt',val1:'Travel',val2:'',range:0},{name:'EMF vs HR',type:'treatment',treatmentIds:['gone'],metricKeys:['hr_avg'],windowDays:'1'}]))""")
    ev("loadSavedPrompts();loadSavedPrompts()"); pg.wait_for_timeout(200)   # reading the prompts moves old range / tag queries into the one list (twice: no duplicates)
    ids = ev("Object.fromEntries(loadSavedPrompts().filter(p=>p.q).map(p=>[p.name,p.id]))")
    chk('Big days' in ids and 'Trips' in ids and len([1 for p in ev("loadSavedPrompts()") if p['name']=='Big days'])==1, f'7h0: old queries not moved once into Saved prompts {ids}')
    chk(len(ev("JSON.parse(localStorage.getItem('mh_saved_queries'))"))==1, '7h1: range / tag queries still in the old store')
    ev("mhMaxClose()"); ev("runSavedPromptTrackedById(%d)" % ids.get('Big days', -1)); pg.wait_for_timeout(500)
    t11 = ev("document.getElementById('mhMaxQRes').innerText"); c11 = cnt({'days': 90, 'col': 'kcal', 'wcol': 'kcal', 'wop': 'gt', 'a': 0, 'b': 0}) if False else None
    exp11 = ev("(()=>{const t=todayStr(),now=new Date();now.setHours(0,0,0,0);let n=0;for(const e of state.history||[]){if(e.date===t)continue;const m=e.date.match(/^(\\d+)\\/(\\d+)\\/(\\d+)$/);if(!m)continue;const d=new Date(2000+ +m[3],m[2]-1,+m[1]);if((now-d)/864e5>90)continue;const v=parseFloat((e.totals||{}).kcal);if(!isNaN(v)&&v>2000)n++}return n})()")
    chk(exp11 > 0 and f'({exp11} of' in t11, f'7h: old range query in Max {t11!r} want {exp11} days')
    ev("mhMaxClose()"); ev("runSavedPromptTrackedById(%d)" % ids.get('Trips', -1)); pg.wait_for_timeout(500); t12 = ev("document.getElementById('mhMaxQRes').innerText"); chk('(3 of' in t12 and 'tagged Travel' in t12, f'7i: old tag query in Max {t12!r}')
    ev("mhMaxClose();switchTab('insights');switchSubTab('insights','reports');renderSavedQueries()"); pg.wait_for_timeout(800)
    lst = ev("document.getElementById('rpt-saved-queries').innerText"); chk(all(n in lst for n in ('Big days', 'Trips', 'EMF vs HR')) and lst.lower().count('saved queries') == 1, f'7j0: one list should show all three: {lst!r}')
    chk('(treatment removed)' in lst, '7j: a treatment query whose treatment is gone is not labelled clearly')
    chk(not ev("!!document.getElementById('rptQueryMetric')||!!document.getElementById('rptQueryVal')||typeof runReportQuery!=='undefined'"), '7k: old Reports query controls or function still present')
    # 7 save once, run from saved prompts
    ev("switchTab('today');mhMaxOpen();window._mhMaxQ=null;mhMaxQueryOpen()"); pg.wait_for_timeout(300)
    run(mhQAgg='average', mhQCol='protein', mhQDays=30, mhQWcol='', mhQTag='', mhQGroup='day', mhQHval='', mhQAs='number'); ev("mhMaxQSave()"); ev("mhMaxQSave()"); sp = ev("loadSavedPrompts().filter(p=>p.q && p.name===p.text)")
    chk(len(sp) == 1, f'7: saved {len(sp)} copies of the question (want 1)')
    ev("mhMaxClose()"); pg.wait_for_timeout(200); ev("(t=>quickPrompt(t))(%s)" % json.dumps(sp[0]['text'] if sp else '')); pg.wait_for_timeout(400)
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") != 'none' and '(' in ev("document.getElementById('mhMaxQRes').innerText"), '8: running the saved question did not open it in Max')
    # 10 Show in Statistics: condition -> Statistics opens with the matching filter; no condition -> a hint, Statistics stays closed
    ev("switchTab('today');mhMaxOpen();mhMaxQueryOpen()"); pg.wait_for_timeout(300)
    run(mhQAgg='average', mhQCol='protein', mhQDays=30, mhQWcol='kcal', mhQWop='gt', mhQWval='2000', mhQWval2='', mhQTag='', mhQGroup='day', mhQHval='', mhQAs='number')
    ev("mhMaxQToStats()"); pg.wait_for_timeout(1200)
    st = ev("({maxOpen: getComputedStyle(document.getElementById('mhMaxModal')).display!=='none', stats: !!document.querySelector('#view-stats') && getComputedStyle(document.getElementById('view-stats')).display!=='none', txt: (document.getElementById('view-stats')||{innerText:''}).innerText})")
    chk(not st['maxOpen'] and st['stats'] and 'above 2000' in st['txt'].replace('greater than','above'), f'10a: condition did not open Statistics with the filter {str(st)[:200]}')
    ev("switchTab('today');mhMaxOpen();mhMaxQueryOpen()"); pg.wait_for_timeout(300)
    run(mhQAgg='average', mhQCol='protein', mhQDays=30, mhQWcol='', mhQTag='', mhQGroup='day', mhQHval='', mhQAs='number')
    ev("mhMaxQToStats()"); pg.wait_for_timeout(500)
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display")!='none', '10b: no condition should leave Max open with a hint')
    chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
