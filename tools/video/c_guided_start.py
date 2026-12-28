"""Clip: Guided start (26 Nov 2026). Alex demo data (sample only); the guide is normally hidden in demo mode, so the page switches that check off for the recording.
Male narrator (narr.SWAP). Low typing: only taps on the guide's own Next button."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from clip_lib import run_clip, sheet
LINES = [
 "New to MaxedHealth? Guided start walks you round the app in about a minute, with an arrow at each real tab.",
 "It starts with Today, your day at a glance. Tap Next and the arrow moves on to the next tab.",
 "Log is where meals go in, and Library keeps your saved foods, so logging one again takes a single tap.",
 "History, Shopping and Move follow: your days, your cupboards with Plan my week, and your workouts.",
 "On any step, Tiles on this screen explains each card in plain words, one at a time.",
 "It finishes at Settings, where you can switch the guide off, or replay it whenever you like. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("localStorage.setItem('mh_guide_force','1'); window.eval('_demoMode=false'); state.onboarded=true")
    h.page.evaluate("mhGuideReplay()"); h.wait(1.0)
def nxt(h, pause=1.8): h.tap('#mhGuideNext', pause)
def s0(h): h.wait(3.0)
def s1(h): h.wait(1.5); nxt(h, 2.2)
def s2(h): h.wait(1.0); nxt(h, 3.6); nxt(h, 2.0)      # Log, then the Log or Ask Max step (held long enough to read), then Library
def s3(h): nxt(h, 2.2); nxt(h, 2.2); nxt(h, 2.4)        # History, Shopping, Move
def s4(h):
    h.tap('#mhGuideTiles', 2.0)
    for _ in range(2): h.tap('#mhGuide .copy-btn:has-text("Next")', 2.2)
def s5(h):
    h.page.evaluate("mhGuideTourEnd()"); h.wait(0.8)
    nxt(h, 1.8); nxt(h, 2.4); nxt(h, 1.8)
run_clip('guided_start', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True)
sheet('guided_start', [2, 10, 18, 26, 34, 42, 48])
