"""Chain 5 (5 Dec 2026): Watch to Today. Export from the wearable app -> Settings > Data > Sync Now (reads Withings, RingConn, Amazfit/Zepp exports) -> steps, sleep, heart rate land on Today -> Trends.
Alex demo persona, sample data only. The sandbox has no wearable exports, so the sync progress is a stand-in log (page route) and the figures are the demo persona's own. Output out_chain5_watch_to_today."""
import sys, os, json, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "From your watch, ring or smart scales, to your day, with no typing. First export your data from the wearable's own app, as you normally would. Then in MaxedHealth open Settings, Data, and find Sync wearable data.",
 "Tap Sync now. It finds each export on your phone, a Withings scale, a RingConn ring, an Amazfit or Zepp watch, reads them, and merges everything into one history. Nothing leaves your phone.",
 "The sync finishes with a clear log, so you can see exactly what was read and what was added.",
 "Now open Today. Open Today, then Move. Your steps and activity are already there, next to your food and your targets.",
 "And on Trends, the same readings sit beside your meals, your weight and your symptoms, so one picture joins them all. Sample data shown. Not medical advice.",
]
LOG = ("[09:12:01] Step 1/2 - Scanning Download for exports...\n[09:12:02] Found: Withings (weight, body fat), RingConn (sleep, HRV, resting HR), Zepp (steps, heart rate)\n"
       "[09:12:04] Step 2/2 - Merging 3 devices into one history...\n[09:12:07] 14 days merged, 0 duplicates, 112 new readings\n[09:12:07] Done.")
def setup(h):
    def route(r):
        u = r.request.url
        if u.endswith('/sync'): r.fulfill(status=200, content_type='application/json', body='{"started":true}')
        elif u.endswith('/status'): r.fulfill(status=200, content_type='application/json', body=json.dumps({'running': False, 'result': 'ok', 'log': LOG}))
        else: r.continue_()
    h.page.route(re.compile(r'^http://localhost:5757/(sync|status)$'), route)
def s0(h):
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-import', 1.0)
    h.page.evaluate("document.getElementById('syncCard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(2.5)
def s1(h): h.tap('#syncBtn', 3.5)
def s2(h): h.wait(3.0)
def s3(h):
    h.tap('#maintab-today', 1.0); h.tap('#todaytab-move', 2.5)
    h.page.mouse.move(180, 400); h.page.mouse.wheel(0, 300); h.wait(2.5)
def s4(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-trends', 1.5)
    h.page.evaluate("var c=document.getElementById('demoPremiumTrends');c&&c.remove();setTrendsFilter(7,document.getElementById('trendsBtn7'))"); h.wait(2.5)
    for _ in range(3): h.page.mouse.move(180, 400); h.page.mouse.wheel(0, 420); h.wait(2.2)
run_clip('chain5_watch_to_today', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True)
sheet('chain5_watch_to_today', [4, 14, 24, 32, 42])
