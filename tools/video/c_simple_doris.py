"""Clip (2 Dec 2026): Simple v full, part 1. Doris demo persona (sample data only): wants to lose weight and track walking and sleep, nothing else.
The page applies the 'Losing weight' start layout (the same hidden lists the first-run pack sets). Low typing. Male narrator (narr.SWAP).
Output /home/claude/voice/clip/out_simple_doris/c_simple_doris.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LOSS_H = '["daymode","ketosis","macroratio","goalcheck","fasting","symptoms","treatment"]'
LOSS_T = '["mcFast","mcGKI","mcFatPct","mcMusclePct","mcBoneMass","mcHydration","mcDistance"]'
def pin_weights(h):
    """Recording only: a clean, steady fall for Doris's last two weeks, so the Weight card says Losing on every take."""
    h.page.evaluate("""(()=>{const hs=(state.history||[]).filter(x=>x.weight!=null); const n=Math.min(15,hs.length); const last=hs.slice(-n);
      last.forEach((x,i)=>{x.weight=Math.round((85.9-(1.4*i/(n-1)))*10)/10}); state.weight=84.5; saveState(); updateDashboard();})()"""); h.wait(0.8)

SCR = "(t)=>{const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&e.scrollHeight>e.clientHeight+50&&['auto','scroll'].includes(getComputedStyle(e).overflowY)); const e=els.sort((a,b)=>b.clientHeight-a.clientHeight)[0]||document.scrollingElement; e.scrollTo({top:t,behavior:'smooth'});}"
def scr(h, top, wait=3.0): h.page.evaluate(SCR, top); h.wait(wait)

LINES = [
 "Doris wants to lose weight, and keep an eye on her walking and her sleep. That is all. So this is the simple way to use MaxedHealth.",
 "Today keeps to her weight against her target, and what she has left to eat. The cards she does not need are tucked away.",
 "Logging a regular breakfast is two taps from her library, and the day updates at once.",
 "Move is her walk. Tick it, put in the minutes, and the calories are worked out for her.",
 "And Insights shows her weight over time, with her sleep alongside it. Simple, and it is all she needs. Sample data shown. Not medical advice.",
]
def setup(h):
    pin_weights(h)
    h.page.evaluate("localStorage.setItem('mh_dashboard_hidden', %r); localStorage.setItem('mh_trend_cards_hidden', %r); applyDashboardOrder()" % (LOSS_H, LOSS_T)); h.wait(0.8)
def s0(h): h.wait(3.0)
def s1(h):
    scr(h, 300, 4.0)
def s2(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0)
    h.page.evaluate("var e=document.querySelector('.library-add-btn');e&&e.scrollIntoView({block:'center'})"); h.wait(1.0)
    h.tap('.library-add-btn >> visible=true >> nth=0', 1.8)
    h.tap('#libPortionInput', 0.4); h.page.fill('#libPortionInput', ''); h.page.type('#libPortionInput', '30', delay=200); h.wait(1.0)
    h.tap('button:has-text("Log it")', 2.5)
    h.page.evaluate("var b=document.getElementById('libraryImpactBanner');b&&b.remove()"); h.wait(0.8)
def s3(h):
    h.tap('#maintab-today', 0.8); h.tap('#todaytab-move', 1.2)
    h.page.evaluate("document.getElementById('activityCard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.4)
    h.tap('#activityRows .activity-row >> nth=0 >> input[type=checkbox]', 0.6)
    h.tap('#activityRows .activity-row >> nth=0 >> input.activity-dur', 0.4); h.page.keyboard.type('40', delay=300); h.wait(2.5)
def s4(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-trends', 1.0); h.tap('#trendsBtn30', 1.2)
    scr(h, 350, 3.0)
    scr(h, 900, 3.0)
run_clip('simple_doris', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', setup=setup)
sheet('simple_doris', [3, 8, 14, 22, 30, 38])
