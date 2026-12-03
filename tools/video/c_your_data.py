"""Clip (3 Dec 2026): Your data, baseline: bring it in (device sync, upload a device export, manual entry), move or back it up, check it is complete. Sam demo persona (sample data only). Taps and scrolling only. Male narrator (narr.SWAP).
Output /home/claude/voice/clip/out_your_data/c_your_data.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
SCR = "(t)=>{const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&e.scrollHeight>e.clientHeight+50&&['auto','scroll'].includes(getComputedStyle(e).overflowY)); const e=els.sort((a,b)=>b.clientHeight-a.clientHeight)[0]||document.scrollingElement; e.scrollTo({top:t,behavior:'smooth'});}"
def scr(h, top, wait=3.0): h.page.evaluate(SCR, top); h.wait(wait)
LINES = [
 "Your data belongs to you, and the Data tab in Settings is where it comes in, goes out, and gets checked. It has three groups, shown as chips along the top.",
 "Bring data in. Sync a watch or ring with one tap, upload a device's own export and the columns are mapped for you, or type readings in by hand for any date.",
 "Move or back up. Share your data with another phone, as scanned codes or as files, bring files in with a preview before anything changes, and restore from a saved backup if you ever need to.",
 "And Check it is complete shows which days are missing steps, heart rate or sleep, so you know how much to trust a chart. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-import', 2.5)
def s1(h):
    h.tap('text=Bring data in', 1.5); scr(h, 250, 3.0); scr(h, 700, 3.5)
def s2(h):
    h.tap('text=Move or back up', 1.5); scr(h, 0, 0.5); scr(h, 350, 3.5); scr(h, 800, 3.5)
def s3(h):
    h.tap("text=Check it's complete", 1.5); scr(h, 0, 0.5); scr(h, 300, 4.0)
run_clip('your_data', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=sam')
sheet('your_data', [3, 9, 17, 26, 34])
