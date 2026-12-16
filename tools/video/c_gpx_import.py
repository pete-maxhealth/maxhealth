"""Clip (3 Dec 2026): import a GPX file from a watch or app that is not linked. Alex demo persona (sample data only). The GPX is invented here
(a 7.2 km coastal-style loop, 46 minutes, made-up heart rate and climb); the app reads the file via its own helper, draws the route coloured by heart rate
and works out per-kilometre pace and heart rate. Output /home/claude/voice/clip/out_gpx_import/c_gpx_import.mp4"""
import sys, os, math; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from datetime import datetime, timedelta, timezone
from clip_lib import run_clip, sheet
LINES = [
 "Got a session from a GPS watch, or an app that is not linked? Export it as a GPX file, and MaxedHealth will read it. TCX and FIT files work too.",
 "On Move, under Workouts, tap Import a workout file and pick it. Nothing to type. It says Workout imported, and Undo is there if it was the wrong file.",
 "Open the new session. The route is drawn from the file's own GPS points, and coloured by heart rate: green when it is low, red when it is high.",
 "Underneath, every kilometre gets its own pace bar and its own average heart rate, so you can see where you slowed down, and where you pushed.",
 "The distance is worked out from the GPS points, so it can differ a little from your watch, and the app says so. Nothing is invented. Sample data shown. Not medical advice.",
]
def make_gpx(path):
    t0 = (datetime.now(timezone.utc) - timedelta(days=2)).replace(hour=7, minute=30, second=0, microsecond=0)
    N, DUR, DIST = 520, 46 * 60, 7200.0
    rad = DIST / (2 * math.pi) / 111320
    pts = []; tcum = 0.0
    for i in range(N):
        a = i / (N - 1) * 2 * math.pi
        w = 1 + 0.22 * math.sin(a * 3) + 0.08 * math.sin(a * 7)
        lat = 50.7192 + rad * w * math.sin(a); lon = -1.8808 + rad * w * (math.cos(a) - 1) / math.cos(math.radians(50.72))
        eff = 1 + 0.18 * math.sin(a * 2) + 0.10 * (1 if 0.35 < i / N < 0.5 else 0)   # slower on the climb
        tcum += eff
        ele = 12 + 38 * math.exp(-((i / N - 0.45) / 0.09) ** 2) + 3 * math.sin(a * 9)
        hr = 138 + 20 * (1 if 0.35 < i / N < 0.5 else 0) + 12 * math.sin(math.pi * i / N) + 4 * math.sin(a * 5)
        pts.append((lat, lon, ele, tcum, hr))
    sc = DUR / tcum
    rows = []
    for lat, lon, ele, tc, hr in pts:
        ts = (t0 + timedelta(seconds=tc * sc)).strftime('%Y-%m-%dT%H:%M:%SZ')
        rows.append(f'<trkpt lat="{lat:.6f}" lon="{lon:.6f}"><ele>{ele:.1f}</ele><time>{ts}</time><extensions><gpxtpx:TrackPointExtension><gpxtpx:hr>{round(hr)}</gpxtpx:hr></gpxtpx:TrackPointExtension></extensions></trkpt>')
    open(path, 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Sample watch" xmlns="http://www.topografix.com/GPX/1/1" xmlns:gpxtpx="http://www.garmin.com/xmlschemas/TrackPointExtension/v1">\n<trk><name>Morning run</name><type>running</type><trkseg>\n' + '\n'.join(rows) + '\n</trkseg></trk></gpx>\n')
GPX = '/tmp/claude-0/sample_morning_run.gpx'
make_gpx(GPX)
def setup(h):
    os.makedirs(os.path.join(h.root, 'data'), exist_ok=True)
    h.page.reload(); h.wait(3.5); h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
    h.tap('#maintab-today', 0.8); h.tap('#todaytab-move', 1.0)
def sheet_scroll(h, y, sec=1.8): h.page.evaluate("(()=>{const s=document.getElementById('woSheet'); const c=s.querySelector('div'); (c||s).scrollBy({top:%d,behavior:'smooth'})})()" % y); h.wait(sec)
def s0(h):
    h.tap('#todaytab-move', 1.0)
    h.smooth('#moveWorkoutsCard', 'start'); h.wait(2.0)
    h.page.evaluate("document.getElementById('moveWorkoutsCard').scrollIntoView({behavior:'smooth',block:'end'})"); h.wait(9.0)
def s1(h):
    with h.page.expect_file_chooser() as fc:
        h.page.click('button:has-text("Import a workout file")')
    fc.value.set_files(GPX); h.wait(10.0)
def s2(h):
    h.page.evaluate("(()=>{const r=[...document.querySelectorAll('.mh-wo-row')].find(x=>/Gpx/i.test(x.textContent)); if(r) r.scrollIntoView({behavior:'smooth',block:'center'})})()"); h.wait(1.5)
    h.tap('.mh-wo-row:has-text("Other workout")', 2.5)
    sheet_scroll(h, 110, 3.5); sheet_scroll(h, 110, 3.0)
def s3(h): sheet_scroll(h, 120, 4.0); sheet_scroll(h, 120, 4.0)
def s4(h): sheet_scroll(h, 150, 4.0); sheet_scroll(h, 300, 3.0); h.wait(1.5)
run_clip('gpx_import', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup)
sheet('gpx_import', [6, 16, 26, 34, 42, 50, 58])
