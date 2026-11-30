"""Overview clip: "Everything this free app does" (30 Nov 2026, Pete: update the 45-second clip, cover all the killer features, extend if needed).
Alex demo persona, sample data only. Male narrator (narr.SWAP), quiet music added afterwards. About 60 s, one short beat per headline feature, nothing typed but a few letters.
Every step is wrapped so a missing control skips that beat instead of aborting the recording; check the contact sheet before publishing."""
import sys, os, json; from datetime import datetime, timedelta, timezone; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from clip_lib import run_clip, sheet
LINES = [
 "Everything this free app does, in about a minute. No account, and it stays on your phone.",
 "Log a meal with a few letters from your own library, or just say it. New foods come from a barcode, a label photo, or AI.",
 "It fills missing fibre, iron and other nutrients for you, and shows your whole day on one Nutrients card.",
 "Plan my week fills seven days from your cupboards. Pick your own meals where you like.",
 "Your shopping lists and cupboards keep themselves up to date. A receipt photo puts the whole shop away.",
 "Ask for any recipe, say one aloud, or photograph a whiteboard, and it becomes a recipe with its numbers.",
 "Trends, Compare and Statistics put your food, weight and sleep side by side.",
 "Sleep, steps, workouts and exercise sit together on Move, and the sources are reconciled for you.",
 "When you eat and fasting time themselves. Ask your own data a question and take the answer to your appointment.",
 "You choose what a carer or clinician sees. Nothing is shared unless you tick it.",
 "Free, private, in nine languages, on your phone and your PC. The link is on screen and in the description. Sample data shown. Not medical advice.",
]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c_workouts.py'), encoding='utf-8').read()
exec(_src[_src.index('d1 = '):_src.index('def s0')])     # the invented walk and ring session, and setup(h)
def ok(f):
    def w(h):
        try: f(h)
        except Exception as e: print('SKIPPED beat:', f.__name__, str(e)[:90], flush=True); h.wait(1.5)
    return w
def js(h, code, sec=0.8): h.page.evaluate(code); h.wait(sec)
def closeall(h): js(h, "(()=>{for(const f of ['closeFoodSearch','mhWeekClose','mhWoClose','closeSavedPromptsManager']){try{window[f]&&window[f]()}catch(e){}}})()", 0.5)
def setup2(h): setup(h); h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
@ok
def s0(h): h.wait(3.0)
@ok
def s1(h):
    h.tap('#maintab-log', 0.9); h.tap('#searchBtn', 0.8); h.page.fill('#foodSearchInput', 'egg'); h.wait(1.4)
    h.tap('#foodSearchPanel >> text=Egg, boiled', 1.0); h.wait(2.0)
@ok
def s2(h):
    closeall(h); h.tap('#maintab-today', 0.9); h.tap('#todaytab-dash', 0.6); h.smooth('#dashSection-fibre', 'start'); h.wait(3.5)
@ok
def s3(h):
    h.page.evaluate("mhWeekStart()"); h.wait(5.0)
@ok
def s4(h):
    closeall(h); h.tap('#maintab-log', 0.9); h.tap('#logtab-shop', 1.2); h.wait(3.5)
@ok
def s5(h):
    h.tap('#logtab-log', 0.9); h.wait(4.0)
@ok
def s6(h):
    h.tap('#maintab-insights', 1.2); h.wait(5.0)
@ok
def s7(h):
    h.tap('#maintab-today', 0.9); h.tap('#todaytab-move', 1.0); h.smooth('#moveWorkoutsCard', 'start'); h.wait(4.0)
@ok
def s8(h):
    h.tap('#maintab-today', 0.9); h.tap('#todaytab-dash', 0.6); h.smooth('#dashSection-fasting', 'start'); h.wait(3.0)
@ok
def s9(h):
    h.tap('#maintab-settings', 0.9); h.tap('#settingstab-manage', 0.8)
    js(h, "var w=document.getElementById('set-carer-wrap'); if(w&&w.style.display==='none') toggleSection('set-carer','set-carer-wrap','set-carer-icon')", 0.5)
    h.smooth('#title-set-carer'); h.tap('#shareRoles >> text=PT or coach', 1.0); h.wait(2.0)
@ok
def s10(h): h.wait(4.5)
run_clip('overview', LINES, [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10], 'http://localhost:5757/?demo=alex', setup=setup2, trim_lead=True)
sheet('overview', [2, 8, 16, 26, 32, 38, 44, 50, 56, 62])
