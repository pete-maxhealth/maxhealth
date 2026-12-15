"""Persona 726 (live conversation B7 stage 1, 15 Dec 2026): a caller of callHealthAI can pass onText and receive the reply as it is written (server-sent events), including events split mid-line across chunks;
the request carries stream:true only then (never with web search); a server that does not stream (today's Worker) still works, whole answer as before, and a mid-stream error is reported. Premium Max shows the words arriving in its sheet,
then the final answer, spoken once. Fetch is stubbed. NOT covered: the real Worker or Anthropic (the Worker has its own node test), a phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
STUB = """(()=>{
  window._reqs=[]; window._mode='stream';
  const enc=new TextEncoder();
  const ev=(t)=>'event: content_block_delta\\ndata: {"type":"content_block_delta","delta":{"type":"text_delta","text":'+JSON.stringify(t)+'}}\\n\\n';
  const realFetch=window.fetch.bind(window);
  window.fetch=async (url,init)=>{
    if(String(url).indexOf('maxhealth-ai')<0||String(url).indexOf('/tts')>=0) return realFetch(url,init);
    const b=JSON.parse(init.body); window._reqs.push(b);
    if(window._mode==='json') return new Response(JSON.stringify({content:[{type:'text',text:'Whole answer.'}]}),{status:200,headers:{'Content-Type':'application/json'}});
    const parts = window._mode==='error' ? [ev('Part one. '),'event: error\\ndata: {"type":"error","error":{"message":"Overloaded"}}\\n\\n']
      : [ev('You have had '), ev('1200 calories'), 'event: content_block_delta\\ndata: {"type":"content_block_delta","delta":{"type":"text_d', 'elta","text":" so far."}}\\n\\n'];
    const rs=new ReadableStream({async start(c){ for(const p of parts){ c.enqueue(enc.encode(p)); await new Promise(r=>setTimeout(r,120)); } c.close(); }});
    return new Response(rs,{status:200,headers:{'Content-Type':'text/event-stream'}});
  };
})()"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("localStorage.removeItem('mh_ai_provider'); localStorage.removeItem('mh_ai_key')"); ev(STUB)
    # 1. streamed, chunk split mid-line
    ev("window._seen=[]; window._p=callHealthAI('hi',{onText:t=>window._seen.push(t)})"); pg.wait_for_timeout(1200)
    r = ev("window._p"); seen = ev("window._seen")
    chk(r and r.get('ok') and r['text'] == 'You have had 1200 calories so far.', f'1: final text {r}')
    chk(len(seen) >= 3 and seen[0] == 'You have had ' and seen[-1] == 'You have had 1200 calories so far.', f'2: progressive updates {seen}')
    chk(ev("window._reqs[0].stream") is True, '3: stream:true not sent when onText given')
    # 2. no onText -> no stream flag
    ev("window._mode='json'; window._reqs=[]"); r = ev("callHealthAI('hi')"); chk(r.get('ok') and r['text'] == 'Whole answer.' and 'stream' not in ev("window._reqs[0]"), f'4: plain call changed {r}')
    # 3. old Worker (json reply) with onText -> whole answer still works
    ev("window._seen=[]"); r = ev("callHealthAI('hi',{onText:t=>window._seen.push(t)})"); chk(r.get('ok') and r['text'] == 'Whole answer.', f'5: non-streaming server with onText {r}')
    # 4. web search never streams
    ev("window._mode='stream'; window._reqs=[]"); ev("callHealthAI('hi',{webSearch:true,onText:()=>{}})"); chk('stream' not in ev("window._reqs[0]"), '6: web search call asked for a stream')
    # 5. mid-stream error
    ev("window._mode='error'"); r = ev("callHealthAI('hi',{onText:()=>{}})"); chk(not r.get('ok') and 'Overloaded' in r.get('error', ''), f'7: mid-stream error {r}')
    # 6. Premium Max shows words arriving
    ev("window._mode='stream'; localStorage.setItem('mh_premium_preview','1'); localStorage.setItem('mh_max_speak','0'); window._mhMaxThread=[]; mhMaxOpen(); window._snaps=[]")
    ev("(()=>{const o=document.getElementById('mhMaxOut'); new MutationObserver(()=>window._snaps.push(o.textContent)).observe(o,{childList:true,subtree:true});})()")
    ev("mhMaxConverse('how much have I had today?')"); pg.wait_for_timeout(1500)
    sn = ev("window._snaps"); chk(any('You have had' in s and 'so far' not in s for s in sn), f'8: Max did not show a partial answer ({len(sn)} snapshots)')
    chk('You have had 1200 calories so far.' in ev("document.getElementById('mhMaxOut').textContent"), '9: Max final answer missing')
    th = ev("window._mhMaxThread"); chk(len(th) == 2 and th[1]['t'] == 'You have had 1200 calories so far.', f'10: thread {th}')
    ev("mhMaxClose(); localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'11: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
