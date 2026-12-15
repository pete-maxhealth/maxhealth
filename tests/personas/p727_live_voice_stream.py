"""Persona 727 (live conversation B7 stage 1b, 15 Dec 2026): with a streamed Premium Max answer, the Gemini voice starts on the first spoken piece while the rest is still being written; the first piece is requested ONCE
(not again when the answer finishes), the later pieces follow it in order without a gap or repeat; Stop mid-stream silences it and the finished answer does not then speak; the phone-voice setting never starts the live voice;
a non-streaming (older Worker) answer is spoken as before. Fetch, Audio and speech are stubbed. NOT covered: real audio, real latency, a phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
S = ['You have had about 1200 calories today so far.', 'Your protein is on track at 90 grams.', 'Carbs are low at 30 grams which suits your plan.', 'Fat is a little high at 80 grams.', 'A short walk this evening would help.']
STUB = """(()=>{
  window._log=[]; window._played=[]; window._mode='stream'; window._t0=Date.now();
  const enc=new TextEncoder(); const S=%s;
  const ev=(t)=>'event: content_block_delta\\ndata: {"type":"content_block_delta","delta":{"type":"text_delta","text":'+JSON.stringify(t)+'}}\\n\\n';
  const real=window.fetch.bind(window);
  window.fetch=async (url,init)=>{
    const u=String(url);
    if(u.indexOf('maxhealth-ai')<0) return real(url,init);
    if(u.indexOf('/tts')>=0){ const b=JSON.parse(init.body); window._log.push(['tts',b.text,Date.now()-window._t0]); return new Response(b.text,{status:200,headers:{'Content-Type':'audio/wav'}}); }
    if(window._mode==='json') return new Response(JSON.stringify({content:[{type:'text',text:S.join(' ')}]}),{status:200,headers:{'Content-Type':'application/json'}});
    const rs=new ReadableStream({async start(c){ for(let i=0;i<S.length;i++){ c.enqueue(enc.encode(ev((i?' ':'')+S[i]))); await new Promise(r=>setTimeout(r,window._delay||300)); } window._log.push(['streamEnd',Date.now()-window._t0]); c.close(); }});
    return new Response(rs,{status:200,headers:{'Content-Type':'text/event-stream'}});
  };
  URL.createObjectURL=b=>'len:'+b.size;
  window.Audio=class{constructor(src){this.src=src; window._played.push([src,Date.now()-window._t0]);} play(){ setTimeout(()=>{ if(!this.paused&&this.onended) this.onended(); },250); return Promise.resolve(); } pause(){this.paused=true;}};
  speechSynthesis.speak=()=>{ window._log.push(['phoneVoice']); }; speechSynthesis.cancel=()=>{};
})()""" % str(S).replace("'", '"')
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("localStorage.removeItem('mh_ai_provider'); localStorage.removeItem('mh_ai_key'); localStorage.setItem('mh_premium_preview','1'); localStorage.setItem('mh_max_speak','1'); localStorage.setItem('mh_max_cloud_voice','Charon')")
    ev(STUB); ev("window._mhMaxThread=[]; mhMaxOpen()")
    plan = ev("(()=>{const ch=mhMaxSpeechChunks(mhMaxSpeechText(%s)); return mhMaxGroupPieces(ch)})()" % repr(' '.join(S)).replace("'", '"'))
    chk(len(plan) >= 2, f'0: the test text should make several spoken pieces, got {plan}')
    p0 = plan[0]
    ev("mhMaxConverse('how am I doing?')"); pg.wait_for_timeout(3200)
    lg = ev("window._log"); pl = ev("window._played")
    tts = [x for x in lg if x[0] == 'tts']; end = [x for x in lg if x[0] == 'streamEnd']
    chk(end and tts and tts[0][1] == p0 and tts[0][2] < end[0][1], f'1: first piece not requested before the answer finished {tts[:1]} end={end}')
    chk(pl and pl[0][0] == 'len:%d' % len(p0) and pl[0][1] < end[0][1], f'2: first piece did not start playing before the answer finished {pl[:1]} end={end}')
    chk(sum(1 for x in tts if x[1] == p0) == 1, '3: the first piece was requested more than once')
    chk([x[1] for x in tts] == plan[:4] and [x[0] for x in pl] == ['len:%d' % len(x) for x in plan[:4]], f'4: pieces not requested/played once each in order: tts={[len(x[1]) for x in tts]} played={[x[0] for x in pl]} plan={[len(x) for x in plan]}')
    chk(not any(x[0] == 'phoneVoice' for x in lg), '5: fell back to the phone voice')
    chk(not ev("document.getElementById('mhMaxStop').style.display !== 'none'"), '6: Stop button left showing after speech ended')
    # Stop mid-stream
    ev("window._delay=700; window._log=[]; window._played=[]; window._t0=Date.now(); window._mhMaxThread=[]; window._sawLive=false; window._poll=setInterval(()=>{ const b=document.getElementById('mhMaxStop'); const ended=window._log.some(x=>x[0]==='streamEnd'); if(!ended && window._played.length>=1 && b && b.style.display!=='none') { window._sawLive=true; window._playedAtStop=window._played.length; mhMaxStopSpeaking(false); clearInterval(window._poll); } },50); mhMaxConverse('and again?')"); pg.wait_for_timeout(4300)
    chk(ev("window._sawLive"), '7: live voice / Stop button never up while the answer was still streaming')
    chk(ev("window._playedAtStop")==1 and len(ev("window._played"))==1, f'8: speech carried on after Stop mid-stream: at stop {ev("window._playedAtStop")}, now {len(ev("window._played"))}')
    chk(not [x for x in ev("window._log") if x[0]=='tts' and x[1]!=p0], '8b: the finished answer asked for more voice after Stop')
    # Phone-voice setting: never live
    ev("window._delay=300; localStorage.setItem('mh_max_cloud_voice','local'); window._log=[]; window._played=[]; window._mhMaxThread=[]; mhMaxConverse('once more?')"); pg.wait_for_timeout(3200)
    chk(not ev("window._played.length") and not [x for x in ev("window._log") if x[0] == 'tts'], '9: the phone-voice setting still used the cloud voice')
    # Non-streaming Worker
    ev("localStorage.setItem('mh_max_cloud_voice','Charon'); window._mode='json'; window._log=[]; window._played=[]; window._mhMaxThread=[]; mhMaxConverse('json?')"); pg.wait_for_timeout(2500)
    chk(len(ev("window._played")) >= 2 and sum(1 for x in ev("window._log") if x[0] == 'tts' and x[1] == p0) == 1, '10: a non-streaming answer is not spoken as before')
    ev("localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'11: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
