"""Clip (3 Dec 2026): Settings tour, the long one: Manage (me and targets, AI and alerts, health tracking, about), Customise (text size, visual style, icon pack, light or dark), Data. Tom demo persona (sample data only). Taps and scrolling only. Male narrator (narr.SWAP).
Output /home/claude/voice/clip/out_settings_tour/c_settings_tour.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
SCR = "(t)=>{const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&e.scrollHeight>e.clientHeight+50&&['auto','scroll'].includes(getComputedStyle(e).overflowY)); const e=els.sort((a,b)=>b.clientHeight-a.clientHeight)[0]||document.scrollingElement; e.scrollTo({top:t,behavior:'smooth'});}"
def scr(h, top, wait=3.0): h.page.evaluate(SCR, top); h.wait(wait)
LINES = [
 "Settings is where MaxedHealth becomes yours. It has three tabs: Manage, Customise and Data. Everything is a card you can open, close, hide, or move.",
 "Manage starts with you. Your profile, your weight target, and the figures the app works from. Everything is stored in kilos, so changing the units never loses anything.",
 "Then AI and alerts. Choose a provider for free-text logging, or stay on the local food database with no AI at all. Your choice, and the app works either way.",
 "Health tracking holds the things you follow, and the chips along the top take you straight to a group, so you never scroll for ages to find one setting.",
 "About and setup is the help, the guide, and the places to ask for support.",
 "Customise changes how it looks. Text size, three steps, from normal to larger, for easier reading.",
 "Visual style, and icon packs, each a single tap, and every screen follows. Pick what feels right for you.",
 "And a light or dark base, so it suits the room, or the time of day.",
 "Data is where information comes in and goes out, backed up, moved, or checked. Settings is the one place to look. Sample data shown. Not medical advice.",
]
def s0(h): h.tap('#maintab-settings', 0.8); h.tap('#settingstab-manage', 2.0)
def s1(h): h.tap('text=Me & targets', 1.5); scr(h, 300, 4.0); scr(h, 700, 4.5)
def s2(h): h.tap('text=AI & alerts', 1.5); scr(h, 0, 0.5); scr(h, 350, 5.0)
def s3(h): h.tap('text=Health tracking', 1.5); scr(h, 0, 0.5); scr(h, 400, 4.5)
def s4(h): h.tap('text=About & setup', 1.5); scr(h, 0, 0.5); scr(h, 350, 4.0)
def s5(h): h.tap('#settingstab-customise', 1.5); h.tap('#tsBtn-1\\.2', 2.5); h.tap('#tsBtn-1\\.0', 1.5)
def s6(h): h.tap('#vt-vital', 2.5); h.tap('#vt-pulse', 2.5); h.tap('#vt-forge', 1.5); scr(h, 300, 2.5); h.tap('#ip-outline', 2.0); h.tap('#ip-neon', 2.0)
def s7(h): scr(h, 650, 3.0); h.tap('#swatch-light', 3.0); h.tap('#swatch-midnight', 2.0)
def s8(h): h.tap('#settingstab-import', 2.0); h.tap('text=Bring data in', 2.5); scr(h, 400, 3.5)
run_clip('settings_tour', LINES, [s0, s1, s2, s3, s4, s5, s6, s7, s8], 'http://localhost:5757/?demo=tom')
sheet('settings_tour', [3, 10, 20, 30, 40, 50, 60, 70, 80])
