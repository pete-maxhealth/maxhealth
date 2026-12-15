"""Two-phone recorder for the flagship film (6 Dec 2026): the free app on the left, the same app with a Premium licence on the right.

    run_duo(name, scenes, url, setup=None)

A scene is a dict:
    lines   [(role, text), ...]  what is said, role 'free' (Charon) or 'prem' (Kore), see narr.py; spoken one after another, so the two voices can hand over to each other
    both    fn(h)   steps run on BOTH phones (the screens match; the narrator says so)
    free    fn(h)   steps for the left phone only   (used instead of `both` when the sides differ)
    prem    fn(h)   steps for the right phone only
    title   short caption shown under the phones while the scene plays
    chapter name for the YouTube chapter list (optional)
    hold    minimum seconds for the scene (optional)
    url     load this demo person first (same on both phones); setup(h) = that chain's stubs, run before the scene's clock starts
Each side is recorded in its own browser session with identical timing rules (a scene lasts at least as long as its narration), then every scene is
cut from both videos, the shorter side is held on its last frame so the two stay in step, and the pair is laid side by side with a Free / Premium label.
Output: /home/claude/voice/clip/out_<name>/<name>.mp4 (1920x1080) and chapters.txt. Sample data only: the Premium side carries a TEMPORARY, fake licence
token written into that browser's localStorage (never a real key, never sent anywhere; the app only reads its expiry date).
"""
import sys, re, time, wave, os, json, subprocess, glob, base64
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests', 'personas'))
from harness import fresh_server
from playwright.sync_api import sync_playwright
import narr
from clip_lib import RING, H as _H
CAP = "(t)=>{let d=document.getElementById('clipCap');if(!t){if(d)d.remove();return;}if(!d){d=document.createElement('div');d.id='clipCap';d.style.cssText='position:fixed;left:16px;right:16px;bottom:22px;z-index:99998;pointer-events:none;text-align:center;padding:12px 14px;border-radius:12px;background:rgba(14,168,117,.96);color:#fff;font:700 17px/1.3 system-ui,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.45)';document.body.appendChild(d);}d.textContent=t;}"

W, HT = 540, 960
GAP = 0.35   # seconds between two spoken lines
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def fake_licence_js():
    pay = base64.urlsafe_b64encode(json.dumps({'tier': 'premium', 'exp': int(time.time()) + 86400 * 365, 'demo': True}).encode()).decode().rstrip('=')
    return f"try{{localStorage.setItem('mh_licence','{pay}.demo');localStorage.setItem('mh_licence_key','DEMO-DEMO-DEMO-DEMO')}}catch(e){{}}"


def _record(side, name, scenes, url, setup, narr_len, OUT):
    """Record one phone through every scene. Returns (video_path, [(start, end), ...]) in the video's own seconds."""
    with fresh_server() as root, sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={'width': W, 'height': HT}, service_workers='block', record_video_dir=f'{OUT}/vid_{side}', record_video_size={'width': W, 'height': HT})
        ctx.add_init_script("Object.defineProperty(navigator,'onLine',{get:()=>true})")
        ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#demoBanner{display:none!important}';document.head.appendChild(s)})")   # 15 Dec 2026: Pete's 2 Dec rule, the yellow DEMO strip (and its Premium link) does not belong in a public video
        if side == 'prem':
            ctx.add_init_script(fake_licence_js())
            ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const st=document.createElement('style');st.textContent='#demoPremiumCard,#demoPremiumTrends,#demoPremiumLink{display:none!important}';document.head.appendChild(st)})")   # a phone that HAS Premium must not show the 'Premium, coming soon' teasers
        t0 = time.time(); page = ctx.new_page()
        ctx.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"products":[],"count":0}'))
        h = _H(); h.page = page; h.root = root; h.side = side

        def tap(sel, pause=0.5):
            el = page.locator(sel).first; el.scroll_into_view_if_needed(); b = el.bounding_box()
            page.evaluate(RING, [b['x'] + b['width'] / 2, b['y'] + b['height'] / 2]); page.wait_for_timeout(350); el.click(); page.wait_for_timeout(int(pause * 1000))

        def smooth(sel, block='start'):
            page.evaluate(f"document.querySelector('{sel}').scrollIntoView({{behavior:'smooth',block:'{block}'}})"); page.wait_for_timeout(1400)
        h.caption = lambda t='': page.evaluate(CAP, t)
        h.tap = tap; h.smooth = smooth; h.wait = lambda s: page.wait_for_timeout(int(s * 1000))
        page.goto(url); page.wait_for_timeout(3500)
        page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
        if setup: setup(h)
        marks = []
        for i, sc in enumerate(scenes):
            if sc.get('url'):      # a scene may switch to another demo person (same person on both phones)
                page.evaluate("try{localStorage.clear();sessionStorage.clear()}catch(e){}"); page.goto(sc['url']); page.wait_for_timeout(3000)
                page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
                if setup: setup(h)
            if sc.get('setup'): sc['setup'](h)
            s0 = time.time() - t0
            fn = sc.get(side) or sc.get('both')
            if fn: fn(h)
            left = narr_len[i] - (time.time() - t0 - s0)
            if left > 0: page.wait_for_timeout(int(left * 1000))
            marks.append((s0, time.time() - t0))
        page.wait_for_timeout(600); ctx.close(); br.close()
    vid = sorted(glob.glob(f'{OUT}/vid_{side}/*.webm'), key=os.path.getmtime)[-1]
    return vid, marks


def run_duo(name, scenes, url, setup=None):
    OUT = f'/home/claude/voice/clip/out_{name}'; os.makedirs(OUT, exist_ok=True)
    # 1. narration, line by line, with the scene's length worked out from it
    wavs, narr_len = [], []
    for i, sc in enumerate(scenes):
        ws, tot = [], 0.0
        for j, (role, text) in enumerate(sc['lines']):
            p = f'{OUT}/n{i}_{j}.wav'; eng = narr.synth(narr.DUO_CLIP, role, text, p)
            with wave.open(p) as w: d = w.getnframes() / w.getframerate()
            ws.append((p, d, role, eng)); tot += d + (GAP if j else 0)
        wavs.append(ws); narr_len.append(max(sc.get('hold', 0), tot + 0.5))
    engines = [e for ws in wavs for (_, _, _, e) in ws]
    print('narration:', engines.count('gemini'), 'gemini,', engines.count('piper'), 'piper lines', flush=True)
    # 2. record both phones
    vf, mf = _record('free', name, scenes, url, setup, narr_len, OUT)
    vp, mp = _record('prem', name, scenes, url, setup, narr_len, OUT)
    json.dump({'vf': vf, 'vp': vp, 'mf': mf, 'mp': mp, 'wavs': wavs}, open(f'{OUT}/state.json', 'w'))   # so a failed build can be redone without re-recording
    return build_duo(name, scenes, OUT, vf, vp, mf, mp, wavs)


def _run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print('FFMPEG FAILED (%s) rc=%s: %s' % (what, r.returncode, r.stderr[-1200:])); raise SystemExit(1)


def build_duo(name, scenes, OUT, vf, vp, mf, mp, wavs):
    """Scene by scene (one small ffmpeg each, so memory stays low), then join, then lay the voices on."""
    need = [0.25 + sum(d + GAP for (_, d, _, _) in ws) + 0.4 for ws in wavs]   # the voices always fit: a scene is never shorter than its lines
    dur = [max(mf[i][1] - mf[i][0], mp[i][1] - mp[i][0], scenes[i].get('hold', 0), need[i]) for i in range(len(scenes))]
    for i, sc in enumerate(scenes):      # an explainer card does not wait for its full estimated length: voices done + a short breath, and the last card fully in view (Pete, 6 Dec: shorten the gaps between sequences)
        if sc.get('reveal'): dur[i] = max(need[i] + 0.3, sc['reveal'] + 1.2)
    starts = [sum(dur[:i]) for i in range(len(scenes))]; total = sum(dur)
    PW, PH, X1, X2, Y = 529, 940, 361, 1030, 62
    segdir = f'{OUT}/seg'; os.makedirs(segdir, exist_ok=True); segs = []
    for i, sc in enumerate(scenes):
        seg = f'{segdir}/s{i:02d}.mp4'; segs.append(seg)
        if sc.get('panel'):
            _run(['ffmpeg', '-y', '-v', 'error', '-i', sc['panel'], '-vf', f'scale=1920:1080,fps=25,tpad=stop_mode=clone:stop_duration=30', '-t', f'{dur[i]:.2f}',
                  '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-preset', 'veryfast', '-an', seg], f'panel {i}'); continue
        t = (sc.get('title') or '').replace("'", '\u2019').replace(':', '\\:').replace(',', '\\,')
        cap = f",drawtext=fontfile={FONT}:text='{t}':fontcolor=white:fontsize=34:x=(w-text_w)/2:y=1032" if t else ''
        fg = (f"color=c=0x0f172a:s=1920x1080:r=25:d={dur[i]:.2f}[bg];"
              f"[0:v]setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=30,scale={PW}:{PH}:flags=lanczos,fps=25[F];"
              f"[1:v]setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=30,scale={PW}:{PH}:flags=lanczos,fps=25[P];"
              f"[bg][F]overlay={X1}:{Y}:shortest=0[o1];[o1][P]overlay={X2}:{Y}:shortest=0[o2];"
              f"[o2]drawbox=x={X1}:y=14:w={PW}:h=40:color=0x0ea875@1:t=fill,drawbox=x={X2}:y=14:w={PW}:h=40:color=0xd4a017@1:t=fill,"
              f"drawtext=fontfile={FONT}:text='FREE':fontcolor=white:fontsize=30:x={X1}+({PW}-text_w)/2:y=20,"
              f"drawtext=fontfile={FONT}:text='PREMIUM':fontcolor=0x1a1a1a:fontsize=30:x={X2}+({PW}-text_w)/2:y=20{cap}[V]")
        _run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{mf[i][0]:.3f}', '-t', f'{mf[i][1]-mf[i][0]:.3f}', '-i', vf, '-ss', f'{mp[i][0]:.3f}', '-t', f'{mp[i][1]-mp[i][0]:.3f}', '-i', vp,
              '-filter_complex', fg, '-map', '[V]', '-t', f'{dur[i]:.2f}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-preset', 'veryfast', '-an', seg], f'scene {i}')
        print('scene', i, 'ok', round(dur[i], 1), flush=True)
    lst = f'{segdir}/list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in segs))
    vid = f'{OUT}/{name}_video.mp4'
    _run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], 'join')
    # audio: every line at its place on the scene timeline (mixed in small groups so the filter stays small)
    ain, afc, labels, k = [], [], [], 1
    for i, ws in enumerate(wavs):
        t = starts[i] + 0.25
        for (p, d, role, _) in ws:
            ain += ['-i', p]; ms = int(t * 1000)
            afc.append(f'[{k}:a]adelay={ms}|{ms}[a{k}]'); labels.append(f'[a{k}]'); k += 1; t += d + GAP
    raw = f'{OUT}/{name}_nomusic.mp4'
    _run(['ffmpeg', '-y', '-v', 'error', '-i', vid] + ain + ['-filter_complex', ';'.join(afc + [''.join(labels) + f'amix=inputs={len(labels)}:normalize=0,loudnorm=I=-16:TP=-1.5[A]']),
          '-map', '0:v', '-map', '[A]', '-c:v', 'copy', '-c:a', 'aac', '-t', f'{total:.2f}', raw], 'audio')
    with open(f'{OUT}/chapters.txt', 'w') as f:
        for i, sc in enumerate(scenes):
            if sc.get('chapter'):
                s0 = int(starts[i]); f.write(f"{s0//60}:{s0%60:02d} {sc['chapter']}\n")
    print('DONE', raw, round(total, 1), 's', [round(x, 1) for x in starts])
    return raw


def rebuild(name, scenes):
    """Redo only the final assembly from the saved recording; the narration is made again from the cache (so new voices are picked up)."""
    OUT = f'/home/claude/voice/clip/out_{name}'; st = json.load(open(f'{OUT}/state.json'))
    wavs = []
    for i, sc in enumerate(scenes):
        ws = []
        for j, (role, text) in enumerate(sc['lines']):
            p = f'{OUT}/n{i}_{j}.wav'; eng = narr.synth(narr.DUO_CLIP, role, text, p)
            with wave.open(p) as w: d = w.getnframes() / w.getframerate()
            ws.append((p, d, role, eng))
        wavs.append(ws)
    print('narration:', sum(e == 'gemini' for ws in wavs for (_, _, _, e) in ws), 'gemini,', sum(e == 'piper' for ws in wavs for (_, _, _, e) in ws), 'piper lines', flush=True)
    return build_duo(name, scenes, OUT, st['vf'], st['vp'], st['mf'], st['mp'], wavs)
