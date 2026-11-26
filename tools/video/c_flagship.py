"""Flagship clip: "One walk, one day" (26 Nov 2026). Alex demo persona, sample data only (invented looped route). Male narrator (Achird, narr.SWAP), quiet music added afterwards.
Scenes: hook, breakfast from the library (search sheet shows the Two photos button), Workouts list, the walk detail, Sources differ, Saved Prompts, Plan my week, sharing, close. Nothing typed except a few letters."""
import sys, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from datetime import datetime, timedelta, timezone
from clip_lib import run_clip, sheet
LINES = [
 "Your watch, your ring and your phone can all measure the same walk. They don't agree. Here is what MaxedHealth does about it.",
 "It starts with breakfast. A few letters, a food from his own library, and it is logged. No typing numbers.",
 "New foods come from a barcode, a label photo, an AI search, or two photos: the pack, and its label.",
 "Then the walk. On Move, Workouts puts every session from his watch, his ring and his phone in one list.",
 "Tap the walk for the climb, the time in each heart rate zone, and the route, coloured by effort.",
 "Here is the twist. The watch file says six point oh seven kilometres. Health Connect says six point four one. Two sources, two answers.",
 "MaxedHealth tells you: Sources differ. Tap the one you trust and it remembers. Anything you type yourself always wins, and Undo is always there.",
 "Then ask your data. Saved prompts put the walk and breakfast side by side, in his own words and his own numbers.",
 "Plan my week fills seven days from your cupboards and your shopping list, and swaps a food that has run out for one you have.",
 "Sharing is always your choice. Pick who it is for, tick what they see, and nothing leaves your phone until you send it.",
 "MaxedHealth runs on your phone and your PC, with no account, and it is free. The link is on screen and in the description. Sample data shown. Not medical advice.",
]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c_workouts.py'), encoding='utf-8').read()
exec(_src[_src.index('d1 = '):_src.index('def s0')])     # the invented walk, ring session and setup(h), shared with the Workouts clip
def scr(h, y, sec=1.6): h.page.evaluate("window.scrollBy({top:%d,behavior:'smooth'})" % y); h.wait(sec)
def sheet_scroll(h, y, sec=1.8): h.page.evaluate("(()=>{const s=document.getElementById('woSheet'); const c=s.querySelector('div'); (c||s).scrollBy({top:%d,behavior:'smooth'})})()" % y); h.wait(sec)
SEED = "(()=>{const p=loadSavedPrompts(); if(!p.some(x=>x.name==='Walk and breakfast')){p.unshift({id:901,name:'Walk and breakfast',text:'Did my breakfast change how my morning walk went? Put my heart rate zones and distance next to what I ate.',scope:'today'}); saveSavedPrompts(p);}})()"
def setup2(h): setup(h); h.page.evaluate(SEED); h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
def s0(h): h.wait(2.5)
def s1(h):
    h.tap('#maintab-log', 1.0); h.tap('#searchBtn', 0.9); h.page.fill('#foodSearchInput', 'egg'); h.wait(1.4)
    h.tap('#foodSearchPanel >> text=Egg, boiled', 1.2); h.tap('text=60g (1 egg)', 1.0); h.tap('button:has-text("LOG →")', 2.2)
def s2(h):
    h.page.evaluate("(()=>{const b=document.querySelector('[onclick*=closeFoodSearch]'); if(b) b.click()})()"); h.wait(0.6)
    h.tap('#searchBtn', 0.8); h.wait(2.5)
def s3(h):
    h.page.evaluate("(()=>{const b=document.querySelector('[onclick*=closeFoodSearch]'); if(b) b.click()})()"); h.wait(0.4)
    h.tap('#maintab-today', 0.8); h.tap('#todaytab-move', 1.0); h.smooth('#moveWorkoutsCard', 'start'); h.wait(1.2); scr(h, 160, 2.0)
def s4(h):
    h.tap('.mh-wo-row:has(.mh-wo-differ)', 1.8); sheet_scroll(h, 260, 2.4); sheet_scroll(h, 260, 2.4)
def s5(h): sheet_scroll(h, 300, 2.2); h.wait(1.5)
def s6(h):
    h.page.evaluate("(()=>{const b=[...document.querySelectorAll('#woSheet button')].find(x=>/6\\.41 km|6\\.07 km/.test(x.textContent)); if(b) b.scrollIntoView({behavior:'smooth',block:'center'})})()"); h.wait(1.4)
    h.tap('#woSheet button:has-text("6.07 km")', 1.8); h.tap('.toast-undo', 1.6); h.tap('#woSheet button:has-text("6.41 km")', 1.5)
def s7(h):
    h.page.evaluate("mhWoClose()"); h.wait(0.6); h.tap('#maintab-log', 0.9); h.tap('text=Browse saved prompts', 1.5); h.wait(1.2); h.wait(3.2)
def s8(h):
    h.page.evaluate("closeSavedPromptsManager()"); h.wait(0.5)
    h.tap('#maintab-today', 0.9); h.page.evaluate("mhWeekStart()"); h.wait(3.5)
def s9(h):
    h.page.evaluate("mhWeekClose()"); h.wait(0.5); h.tap('#maintab-settings', 0.8); h.tap('#settingstab-manage', 0.8)
    h.page.evaluate("var w=document.getElementById('set-carer-wrap'); if(w.style.display==='none') toggleSection('set-carer','set-carer-wrap','set-carer-icon')")
    h.smooth('#title-set-carer'); h.tap('#shareRoles >> text=PT or coach', 1.2); h.tap('#shareItems >> text=Sleep', 1.2)
def s10(h): h.wait(4.0)
run_clip('flagship', LINES, [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10], 'http://localhost:5757/?demo=alex', setup=setup2, trim_lead=True)
sheet('flagship', [2, 12, 24, 36, 50, 64, 80, 96, 108, 114])
