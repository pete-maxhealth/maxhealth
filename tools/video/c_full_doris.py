"""Clip (2 Dec 2026): Simple v full, part 2. Same Doris demo persona (sample data only), now with the full system showing (nothing hidden).
Low typing, taps and scrolling only. Male narrator (narr.SWAP).
Output /home/claude/voice/clip/out_full_doris/c_full_doris.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
SCR = "(t)=>{const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&e.scrollHeight>e.clientHeight+50&&['auto','scroll'].includes(getComputedStyle(e).overflowY)); const e=els.sort((a,b)=>b.clientHeight-a.clientHeight)[0]||document.scrollingElement; e.scrollTo({top:t,behavior:'smooth'});}"
def scr(h, top, wait=3.0): h.page.evaluate(SCR, top); h.wait(wait)

LINES = [
 "Now the same Doris, with everything switched on. This is the full system, and it is her choice how much of it she sees.",
 "Today grows. Day mode, carbs, macros, nutrients, goal check and fasting all sit under her weight, each one a card she can hide or move.",
 "Move gets the whole exercise list, and routines for weights, with the effort and calories worked out for every one.",
 "Insights opens up too. Statistics she can build herself, and Reports that look back over weeks and months.",
 "Settings holds the rest, from how it looks to what is shared. Start simple, grow when she wants to, and hide it all again whenever she likes. Sample data shown. Not medical advice.",
]

def pin_weights(h):
    """Recording only: a clean, steady fall for Doris's last two weeks, so the Weight card says Losing on every take."""
    h.page.evaluate("""(()=>{const hs=(state.history||[]).filter(x=>x.weight!=null); const n=Math.min(15,hs.length); const last=hs.slice(-n);
      last.forEach((x,i)=>{x.weight=Math.round((85.9-(1.4*i/(n-1)))*10)/10}); state.weight=84.5; saveState(); updateDashboard();})()"""); h.wait(0.8)
def setup0(h): pin_weights(h)
def s0(h): h.wait(3.0)
def s1(h):
    scr(h, 350, 3.0)
    scr(h, 900, 3.0)
    scr(h, 1500, 3.0)
def s2(h):
    h.tap('#maintab-today', 0.8); h.tap('#todaytab-move', 1.2)
    h.tap('text=Add another exercise', 1.2)
    h.page.evaluate("document.getElementById('mhPickList').scrollBy({top:650,behavior:'smooth'})"); h.wait(3.0)
    h.page.evaluate('mhClosePicker()'); h.wait(0.8)
def s3(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-stats', 3.0); h.tap('#insightstab-reports', 3.5)
def s4(h):
    h.tap('#maintab-settings', 1.0); h.tap('#settingstab-customise', 2.5); h.tap('#settingstab-manage', 3.0)
run_clip('full_doris', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', setup=setup0)
sheet('full_doris', [3, 8, 14, 22, 30, 38])
