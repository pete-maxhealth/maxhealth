"""Full-width explainer panels for the flagship film (6 Dec 2026): an animated card, rendered to a silent 1920x1080 mp4.

    panel('premium_sync', title, tag, steps, seconds, kind='how')      -> path to the mp4

kind 'how'     = how a LIVE feature works, drawn as a diagram (gold tag "HOW IT WORKS", never presented as a screen recording)
kind 'concept' = NOT built yet (purple tag "CONCEPT", with "Coming soon" or "Under investigation" as the tag text)
steps: [(icon, heading, detail), ...] revealed one after another across `seconds`; a thin line joins them. Sample wording only, no prices.
"""
import os, subprocess, glob, html
from playwright.sync_api import sync_playwright

OUTDIR = '/home/claude/voice/clip/panels'
COL = {'how': ('#d4a017', '#1a1a1a'), 'concept': ('#8b5cf6', '#ffffff'), 'now': ('#0ea875', '#ffffff')}


def panel(name, title, tag, steps, seconds, kind='how', foot=''):
    os.makedirs(OUTDIR, exist_ok=True)
    if os.environ.get('FLAGSHIP_REUSE') and os.path.isfile(f'{OUTDIR}/{name}.mp4'): return f'{OUTDIR}/{name}.mp4'   # a rebuild keeps the panels already rendered
    acc, ink = COL[kind]
    n = len(steps); step_t = max(0.8, (seconds - 1.2) / (n + 0.3))
    cards = ''
    for i, st in enumerate(steps):
        icon, head, det = (list(st) + ['', ''])[:3]
        cards += (f'<div class="c" style="animation-delay:{0.6 + i * step_t:.2f}s"><div class="i">{html.escape(icon)}</div>'
                  f'<div class="h">{html.escape(head)}</div><div class="d">{html.escape(det)}</div></div>')
        if i < n - 1: cards += f'<div class="a" style="animation-delay:{0.6 + (i + 0.5) * step_t:.2f}s">&#10140;</div>'
    page = f"""<!doctype html><meta charset=utf-8><style>
*{{box-sizing:border-box}}body{{margin:0;width:1920px;height:1080px;background:radial-gradient(1200px 800px at 50% 0,#1e2a4a,#0f172a);color:#f1f5f9;font-family:'DejaVu Sans',system-ui,sans-serif;overflow:hidden}}
.tag{{position:absolute;left:80px;top:60px;background:{acc};color:{ink};font-weight:800;letter-spacing:.12em;font-size:30px;padding:10px 26px;border-radius:12px}}
h1{{position:absolute;left:80px;top:140px;right:80px;margin:0;font-size:64px;line-height:1.15}}
.row{{position:absolute;left:60px;right:60px;top:380px;display:flex;align-items:center;justify-content:center;gap:18px}}
.c{{flex:1;min-height:420px;max-width:420px;background:#16213e;border:3px solid {acc};border-radius:22px;padding:30px 24px;text-align:center;opacity:0;transform:translateY(24px);animation:in .7s ease forwards}}
.i{{font-size:84px;margin-bottom:12px}}.h{{font-size:36px;font-weight:800;margin-bottom:12px;line-height:1.15}}.d{{font-size:27px;line-height:1.35;color:#cbd5e1}}
.a{{font-size:56px;color:{acc};opacity:0;animation:in .5s ease forwards}}
.foot{{position:absolute;left:80px;right:80px;bottom:46px;font-size:30px;color:#cbd5e1}}
@keyframes in{{to{{opacity:1;transform:none}}}}</style>
<div class=tag>{html.escape(tag)}</div><h1>{html.escape(title)}</h1><div class=row>{cards}</div><div class=foot>{html.escape(foot)}</div>"""
    d = f'{OUTDIR}/{name}_v'; os.makedirs(d, exist_ok=True)
    for f in glob.glob(d + '/*.webm'): os.remove(f)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={'width': 1920, 'height': 1080}, record_video_dir=d, record_video_size={'width': 1920, 'height': 1080})
        pg = ctx.new_page(); pg.set_content(page); pg.wait_for_timeout(int(seconds * 1000)); ctx.close(); br.close()
    webm = sorted(glob.glob(d + '/*.webm'), key=os.path.getmtime)[-1]
    out = f'{OUTDIR}/{name}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', webm, '-t', f'{seconds:.2f}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    return out
