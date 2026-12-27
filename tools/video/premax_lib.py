"""Premium Max stand-in for the demo films (17 Dec 2026). The demo makes no AI calls, so a film of Premium Max shows a prepared SAMPLE answer written for the demo
persona, streamed word by word through the app's real code path (callHealthAI -> mhReadClaudeStream -> mhMaxLiveSpeak -> /tts), and the read-aloud voice is made here
(Piper, the flat device voice) and mixed over the film at the moment the app would speak. The film must say so: "the answer is a prepared sample".
Usage: INIT = [fake licence]; setup=lambda h: premax_lib.install(h, answers=[...]); after a step call premax_lib.collect(h) to mix any read-aloud pieces."""
import sys, os, base64, wave, time, json, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duo_lib, narr

def licence_init(): return duo_lib.fake_licence_js()

JS = r"""([answers, wpm])=>{
  const prev = window.fetch.bind(window); let turn = 0;
  const b64blob = b=>{const a=atob(b), u=new Uint8Array(a.length); for(let i=0;i<a.length;i++)u[i]=a.charCodeAt(i); return new Blob([u],{type:'audio/wav'});};
  window.fetch = (u, o) => {
    const url = String((u && u.url) || u);
    if (/maxhealth-ai\.[\w-]+\.workers\.dev/.test(url)) {
      let body = {}; try { body = JSON.parse((o && o.body) || '{}'); } catch (e) {}
      if (/\/tts/.test(url)) return window.__tts(body.text || '').then(b => new Response(b64blob(b), { status: 200, headers: { 'Content-Type': 'audio/wav' } }));
      if (body.stream) {
        const text = answers[Math.min(turn, answers.length - 1)]; turn++;
        const words = text.split(' '); const enc = new TextEncoder();
        const st = new ReadableStream({ async start(c) {
          for (let i = 0; i < words.length; i += 2) {
            const piece = words.slice(i, i + 2).join(' ') + (i + 2 < words.length ? ' ' : '');
            c.enqueue(enc.encode('data: ' + JSON.stringify({ type: 'content_block_delta', delta: { type: 'text_delta', text: piece } }) + '\n\n'));
            await new Promise(r => setTimeout(r, 60000 / wpm * 2));
          }
          c.enqueue(enc.encode('data: [DONE]\n\n')); c.close(); } });
        return Promise.resolve(new Response(st, { status: 200, headers: { 'Content-Type': 'text/event-stream' } }));
      }
    }
    return prev(u, o);
  };
}"""

def install(h, answers, wpm=170, speak=False, clip='premax'):
    """Call from setup(h). speak=True lets the app read aloud (its pieces are made here as Alba device voice and recorded in h.pieces)."""
    h.pieces = []; h.piece_n = 0; h.pdir = f'/home/claude/voice/clip/out_{clip}'; os.makedirs(h.pdir, exist_ok=True)
    def tts(text):
        h.piece_n += 1; p = f'{h.pdir}/piece{h.piece_n}.wav'; narr.synth(clip, 'device', text, p)   # never reuse a name: a later answer would overwrite an earlier one
        with wave.open(p) as w: d = w.getnframes() / w.getframerate()
        h.pieces.append({'file': p, 'asked': h.now(), 'dur': d, 'text': text})
        # the app plays what we return: hand it the same audio, so its own "speaking" state lasts as long as the voice
        return base64.b64encode(open(p, 'rb').read()).decode()
    h.page.expose_function('__tts', tts)
    h.page.evaluate(JS, [answers, wpm])
    h.page.evaluate(f"try{{localStorage.setItem('mh_max_speak','{1 if speak else 0}');localStorage.setItem('mh_max_cloud_voice','Charon')}}catch(e){{}}")

def collect(h):
    """Add every read-aloud piece to the clip's audio: each starts when its request arrives (plus 0.3 s of fetch time) or when the previous piece ends."""
    t = 0.0; n = 0
    for pc in h.pieces:
        st = max(pc['asked'] + 0.3, t + 0.15); h.extras.append((pc['file'], st)); t = st + pc['dur']; n += 1
    h.extras_dur = 0.0; h.speech_end = t
    h.pieces.clear(); return n
