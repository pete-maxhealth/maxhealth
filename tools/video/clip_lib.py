"""Shared recorder for the demo clips (19 Nov 2026). run_clip(name, lines, steps, url, setup=None):
 lines = narration (Alba, Piper en_GB-alba-medium); steps = one function(h) per line, h has .page .tap .smooth .wait.
 Output /home/claude/voice/clip/out_<name>/c_<name>.mp4 (1080x1920). Sample data only (demo persona in url)."""
import sys, re, time, wave, os, json, subprocess, glob, base64
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests', 'personas'))  # the checkout this file lives in, so a clip records the current app (5 Dec 2026: /home/claude/maxhealth was 93 commits behind)
from harness import fresh_server
from playwright.sync_api import sync_playwright
import narr
RING = """(xy)=>{const d=document.createElement('div');d.style.cssText='position:fixed;z-index:99999;pointer-events:none;width:46px;height:46px;border-radius:50%;border:4px solid #0ea875;background:rgba(14,168,117,.25);left:'+(xy[0]-23)+'px;top:'+(xy[1]-23)+'px;transition:all .45s ease-out;opacity:1';document.body.appendChild(d);requestAnimationFrame(()=>{d.style.transform='scale(1.7)';d.style.opacity='0'});setTimeout(()=>d.remove(),600)}"""
class H: pass
def run_clip(name, lines, steps, url, setup=None, viewport=(540, 960), trim_lead=False, hires=True, hide_demo_banner=True, init_scripts=()):
    assert len(lines) == len(steps)
    OUT = f'/home/claude/voice/clip/out_{name}'; os.makedirs(OUT, exist_ok=True)
    segs = []; engines = []
    for i, t in enumerate(lines):
        p = f'{OUT}/n{i}.wav'
        engines.append(narr.synth(name, 'alba', t, p))
        with wave.open(p) as w: segs.append((p, w.getnframes() / w.getframerate()))
    print('narration:', engines.count('gemini'), 'gemini,', engines.count('piper'), 'piper (Alba) lines', flush=True)
    with fresh_server() as root, sync_playwright() as pw:
        br = pw.chromium.launch(args=['--lang=en-GB'], env={**os.environ, 'LANG': 'en_GB.UTF-8', 'LANGUAGE': 'en_GB'})
        k = 2 if hires else 1   # 2 Dec 2026: record at double pixel density so text is sharp on a large screen, not a 540-wide recording stretched
        if hires:   # Playwright's own recorder ignores device_scale_factor (page drawn 1x in a corner), so record the screencast ourselves at 2x
            ctx = br.new_context(viewport={'width': viewport[0], 'height': viewport[1]}, device_scale_factor=2, service_workers='block', locale='en-GB')
        else:
            ctx = br.new_context(viewport={'width': viewport[0], 'height': viewport[1]}, service_workers='block', locale='en-GB', record_video_dir=f'{OUT}/vid', record_video_size={'width': viewport[0], 'height': viewport[1]})
        ctx.add_init_script("Object.defineProperty(navigator,'onLine',{get:()=>true})")
        for _js in init_scripts: ctx.add_init_script(_js)
        if hide_demo_banner:   # 2 Dec 2026 (Pete): the yellow DEMO strip (and its Premium link) does not belong in a public video; sample data is still stated in the narration
            ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#demoBanner{display:none!important}';document.head.appendChild(s)})")
        t0 = time.time(); page = ctx.new_page(); frames = []
        if hires:
            cdp = ctx.new_cdp_session(page)
            def _frame(ev):
                frames.append((ev['metadata']['timestamp'], base64.b64decode(ev['data'])))
                try: cdp.send('Page.screencastFrameAck', {'sessionId': ev['sessionId']})
                except Exception: pass
            cdp.on('Page.screencastFrame', _frame)
            cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92, 'maxWidth': viewport[0] * 2, 'maxHeight': viewport[1] * 2, 'everyNthFrame': 1})
        ctx.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"products":[],"count":0}'))
        h = H(); h.page = page; h.root = root; starts = []
        def tap(sel, pause=0.5):
            el = page.locator(sel).first; el.scroll_into_view_if_needed(); b = el.bounding_box()
            page.evaluate(RING, [b['x'] + b['width'] / 2, b['y'] + b['height'] / 2]); page.wait_for_timeout(350); el.click(); page.wait_for_timeout(int(pause * 1000))
        def smooth(sel, block='start'):
            page.evaluate(f"document.querySelector('{sel}').scrollIntoView({{behavior:'smooth',block:'{block}'}})"); page.wait_for_timeout(1400)
        CAP = "(t)=>{let d=document.getElementById('clipCap');if(!t){if(d)d.remove();return;}if(!d){d=document.createElement('div');d.id='clipCap';d.style.cssText='position:fixed;left:16px;right:16px;bottom:22px;z-index:99998;pointer-events:none;text-align:center;padding:12px 14px;border-radius:12px;background:rgba(14,168,117,.96);color:#fff;font:700 17px/1.3 system-ui,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.45)';document.body.appendChild(d);}d.textContent=t;}"
        h.caption = lambda t='': page.evaluate(CAP, t)
        h.tap = tap; h.smooth = smooth; h.wait = lambda s: page.wait_for_timeout(int(s * 1000))
        extras = []   # [(wav, seconds since t0)] spoken by the persona ('alan', quieter) or the phone's read-aloud ('device'), mixed over the narration (2 Dec 2026)
        def speak(role, text):
            p = f'{OUT}/e{len(extras)}.wav'; narr.synth(name, role, text, p)
            g = {'alan': 0.68, 'device': 0.85}.get(role)
            if g:
                tmp = p + '.tmp'; narr._scale(p, tmp, g); os.replace(tmp, p)
            with wave.open(p) as w: d = w.getnframes() / w.getframerate()
            extras.append((p, time.time() - t0)); return d
        h.speak = speak
        h.extras = extras; h.now = lambda: time.time() - t0   # 17 Dec 2026: clips that add their own audio (a read-aloud voice synced to the page)
        cur = {'t': 0.0, 'd': 0.0}
        h.wait_narr = lambda: page.wait_for_timeout(int(max(0.0, cur['d'] - (time.time() - cur['t'])) * 1000))   # hold until this step's narration line has finished
        page.goto(url); page.wait_for_timeout(3500)
        page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
        if setup: setup(h)
        for i, st in enumerate(steps):
            starts.append(time.time() - t0); cur['t'] = time.time(); cur['d'] = segs[i][1] + 0.5; st(h)
            left = segs[i][1] + 0.5 - (time.time() - t0 - starts[-1])
            if left > 0: page.wait_for_timeout(int(left * 1000))
        page.wait_for_timeout(600)
        if hires:
            t_end = time.time()   # the screencast sends nothing while the page is still, so the last frame must be held until the end
            try: cdp.send('Page.stopScreencast')
            except Exception: pass
        ctx.close(); br.close()
    if hires:
        import shutil; fd = f'{OUT}/frames'; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd); lst = []
        import io, collections; from PIL import Image   # 22 Dec 2026: the first screencast frame can be a stray smaller one (540x405) that the encoder rejects: keep only frames of the usual size
        _sz = collections.Counter(Image.open(io.BytesIO(d)).size for _, d in frames).most_common(1)[0][0]
        frames = [f for f in frames if Image.open(io.BytesIO(f[1])).size == _sz]
        for i, (ts, data) in enumerate(frames):
            open(f'{fd}/{i:06d}.jpg', 'wb').write(data)
            dur = (frames[i + 1][0] - ts) if i + 1 < len(frames) else max(0.6, t_end - ts)
            lst.append(f"file '{fd}/{i:06d}.jpg'\nduration {max(dur, 0.01):.4f}")
        lst.append(f"file '{fd}/{len(frames) - 1:06d}.jpg'")
        open(f'{OUT}/frames.txt', 'w').write('\n'.join(lst))
        os.makedirs(f'{OUT}/vid', exist_ok=True); vid = f'{OUT}/vid/hires.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/frames.txt', '-vf', f'fps=30,scale={viewport[0] * 2}:{viewport[1] * 2}:flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-crf', '17', vid], check=True)
        t_first = frames[0][0]; print('frames:', len(frames), 'span', round(frames[-1][0] - t_first, 1), 's', flush=True)
    else:
        vid = sorted(glob.glob(f'{OUT}/vid/*.webm'), key=os.path.getmtime)[-1]
    if hires and frames: starts = [x - (frames[0][0] - t0) for x in starts]   # the video starts at its first frame, not at t0 (CDP timestamps are epoch seconds)
    lead = max(0.0, starts[0] - 0.4) if trim_lead else 0.0   # drop the page-load / setup seconds before the first line
    starts = [x - lead for x in starts]
    shift = (frames[0][0] - t0 if hires and frames else 0.0) + lead
    import wave as _w
    _dur = lambda f: (lambda w: w.getnframes() / w.getframerate())(_w.open(f))
    _iv = sorted([(round(starts[i], 1), round(starts[i] + segs[i][1], 1), f'narr{i}') for i in range(len(segs))] + [(round(max(0.0, e[1] - shift), 1), round(max(0.0, e[1] - shift) + _dur(e[0]), 1), 'extra') for e in extras])
    print('VOICE INTERVALS', _iv, 'OVERLAP' if any(_iv[i][1] > _iv[i + 1][0] + 0.05 for i in range(len(_iv) - 1)) else 'no overlap', flush=True)
    ex_st = [max(0.0, e[1] - shift) for e in extras]; allw = [s[0] for s in segs] + [e[0] for e in extras]; allst = starts + ex_st
    cmd = ['ffmpeg', '-y'] + (['-ss', f'{lead:.2f}'] if lead else []) + ['-i', vid] + sum([['-i', w] for w in allw], [])
    fc = ''.join(f'[{i+1}:a]adelay={int(allst[i]*1000)}|{int(allst[i]*1000)}[a{i}];' for i in range(len(allw)))
    fc += ''.join(f'[a{i}]' for i in range(len(allw))) + f'amix=inputs={len(allw)}:normalize=0,loudnorm=I=-16:TP=-1.5[aout];[0:v]scale={min(viewport[0]*2,1920)}:{min(viewport[0]*2,1920)*viewport[1]//viewport[0]//2*2}:flags=lanczos[vout]'
    subprocess.run(cmd + ['-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', f'{OUT}/c_{name}.mp4'], check=True, capture_output=True)
    print('DONE', f'{OUT}/c_{name}.mp4', [round(s, 1) for s in starts])
def sheet(name, times):
    OUT = f'/home/claude/voice/clip/out_{name}'
    for t in times: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(t), '-i', f'{OUT}/c_{name}.mp4', '-frames:v', '1', '-vf', 'scale=270:480', f'{OUT}/s{t}.png'])
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + sum([['-i', f'{OUT}/s{t}.png'] for t in times], []) + ['-filter_complex', f'hstack=inputs={len(times)}', f'{OUT}/sheet.png'])
