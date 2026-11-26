"""Clip: Workouts on Move (25 Nov 2026): one list from watch, ring and typed sessions; one walk seen twice is one row; detail with zones and route; Sources differ choice;
duplicate warning; correct a wrongly recorded exercise; import a file. Alex demo persona plus two invented device sessions (sample data only, invented route)."""
import sys, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from datetime import datetime, timedelta, timezone
from clip_lib import run_clip, sheet
LINES = [
 "This is Alex's Move tab, and this is Workouts. Sessions from his watch and his ring, and the ones he types in, all in one list.",
 "One walk seen by two sources is one row, not two. Nothing is counted twice.",
 "Tap a session for the numbers. When the file has them, you also get the climb, the time in each heart rate zone, and the route.",
 "If two sources disagree by more than five percent, it says Sources differ. Tap the one you trust, and it remembers. Undo is always there.",
 "Typing a session that is already in the list? It warns you before it saves a copy, and offers to merge them.",
 "The watch got the exercise wrong? Correct this session. The original is kept, and Restore the original is one tap away.",
 "Other watches can bring sessions in as a file. TCX, FIT or GPX. Sample data shown. Not medical advice.",
]
d1 = (datetime.now(timezone.utc) - timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0)
d2 = d1 - timedelta(days=1, hours=-3)
iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
import math
_N, _DUR, _DIST = 80, 73 * 60, 6065
route, track = [], []   # invented looped walk (a park circuit) with a made-up heart-rate curve
_rad = _DIST / (2 * math.pi) / 111320
for _i in range(_N):
    _a = _i / (_N - 1) * 2 * math.pi; _w = 1 + 0.18 * math.sin(_a * 3)
    route.append([round(51.50 + _rad * _w * math.sin(_a), 6), round(-0.12 + _rad * _w * (math.cos(_a) - 1) / math.cos(math.radians(51.5)), 6)])
    track.append([round(_i / (_N - 1) * _DUR), round(108 + 18 * math.sin(math.pi * _i / (_N - 1)) + 3 * math.sin(_a * 5)), round(_i / (_N - 1) * _DIST * (1 + 0.02 * math.sin(_a * 2)))])
RAW = [
 {'id': 'hc-1', 'source': 'zepp', 'type': 'walking', 'start': iso(d1), 'end': iso(d1 + timedelta(minutes=73)), 'distance_m': 6411, 'hr_avg': 114},
 {'id': 'zepp:1', 'source': 'zepp', 'type': 'walking', 'start': iso(d1 + timedelta(seconds=10)), 'end': iso(d1 + timedelta(minutes=73)), 'distance_m': 6065, 'hr_avg': 117, 'hr_max': 150, 'kcal': 380, 'route': route, 'track': track,
  'extra': {'ascent_m': {'value': 62, 'unit': 'm'}, 'cadence_avg': {'value': 112, 'unit': 'steps/min'}, 'hr_zone_seconds': {'value': [0, 420, 2400, 1200, 360, 0], 'unit': 's'}}},
 {'id': 'ring-1', 'source': 'ringconn', 'type': 'STRENGTH_TRAINING', 'start': iso(d2), 'end': iso(d2 + timedelta(minutes=25)), 'hr_avg': 100},
]
def setup(h):
    os.makedirs(os.path.join(h.root, 'data'), exist_ok=True)
    json.dump(RAW, open(os.path.join(h.root, 'data', 'exercise_sessions.json'), 'w'))
    h.page.reload(); h.wait(3.5); h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
    h.tap('#maintab-today', 0.8); h.tap('#todaytab-move', 1.0)
def scr(h, y, sec=1.6): h.page.evaluate("window.scrollBy({top:%d,behavior:'smooth'})" % y); h.wait(sec)
def sheet_scroll(h, y, sec=1.8): h.page.evaluate("(()=>{const s=document.getElementById('woSheet'); const c=s.querySelector('div'); (c||s).scrollBy({top:%d,behavior:'smooth'})})()" % y); h.wait(sec)
def s0(h):
    h.smooth('#moveWorkoutsCard', 'start'); h.wait(1.2); scr(h, 160, 2.0); scr(h, 160, 2.0); scr(h, -120, 2.0); h.wait(1.0)
def s1(h):
    h.tap('.mh-wo-row:has(.mh-wo-differ)', 2.2); h.wait(1.8); h.page.evaluate("mhWoClose()"); h.wait(1.0)
def s2(h):
    h.tap('.mh-wo-row:has(.mh-wo-differ)', 1.8); sheet_scroll(h, 260, 2.4); sheet_scroll(h, 260, 2.4); sheet_scroll(h, 300, 2.0)
def s3(h):
    h.page.evaluate("(()=>{const b=[...document.querySelectorAll('#woSheet button')].find(x=>/6\\.41 km|6\\.07 km/.test(x.textContent)); if(b) b.scrollIntoView({behavior:'smooth',block:'center'})})()"); h.wait(1.4)
    h.tap('#woSheet button:has-text("6.07 km")', 1.8); h.tap('.toast-undo', 1.8); h.tap('#woSheet button:has-text("6.41 km")', 2.0); h.wait(1.5)
def s4(h):
    h.tap('#woSheet button:has-text("Close")', 0.8); h.tap('button:has-text("+ Add a session")', 1.0)
    h.page.fill('#woDate', d1.astimezone().strftime('%Y-%m-%d')); h.page.fill('#woStart', d1.astimezone().strftime('%H:%M')); h.page.fill('#woDur', '70'); h.wait(0.8)
    h.tap('#woSheet button:has-text("Save")', 1.0); h.wait(2.0)
def s5(h):
    h.tap('#woDup button:has-text("Change it")', 0.6); h.page.evaluate("mhWoClose()"); h.wait(0.6)
    h.tap('.mh-wo-row:has-text("Strength training")', 1.0); h.tap('#woSheet button:has-text("Correct this session")', 1.0)
    h.page.select_option('#woeType', 'Yoga'); h.wait(1.0); h.tap('#woSheet button:has-text("Save")', 1.5); h.wait(1.2)
def s6(h):
    h.page.evaluate("document.getElementById('moveWorkoutsCard').scrollIntoView({behavior:'smooth',block:'end'})"); h.wait(1.2)
    h.tap('button:has-text("+ Import a workout file")', 0.2) if False else h.wait(1.5)
run_clip('workouts', LINES, [s0, s1, s2, s3, s4, s5, s6], 'http://localhost:5757/?demo=alex', setup=setup)
sheet('workouts', [4, 12, 20, 30, 42, 54, 62])
