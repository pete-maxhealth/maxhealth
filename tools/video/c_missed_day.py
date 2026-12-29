"""Clip (17 Dec 2026): Missed day, worked out for you (v3.10.1853). Demo persona Alex, sample data only. Taps only: no typing, no values entered by hand.
Scenes: open Missed day (yesterday, unlogged), the estimate with its range and basis, the chips (Ate out / Treat day), saving it as a marked estimate, the History marker, and (spoken only) the two other ways, Max and the AI describe tab.
Output /home/claude/voice/clip/out_missed_day/c_missed_day.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
LINES = [
 "Forgot to log a day? Open missed day and MaxedHealth works it out for you. It looks at your own logged days, the same weekday where it can, and gives an estimate with a range, so you can see how sure it is.",
 "It tells you what it based that on. If you were more active that day, or your weight went up either side, the estimate moves with it. Nothing is made up from nowhere, and a partly logged day only gets the rest.",
 "Then tell it what kind of day it was. Tap ate out, or treat day, and the numbers move straight away. Or tap ate lightly and they come down. Nothing to type.",
 "Happy? Save it. The day is marked as an estimate, so you always know which days are real. In history it shows with a small estimate label, and estimated days are never used to work out another one.",
 "If you would rather describe what you ate, the AI tab does that, and you can enter exact numbers yourself. Max can help with missed days too. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("""(function(){var iso=function(n){var d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
      state.history=(state.history||[]).filter(function(x){return x.date!==iso(1)&&x.date!==iso(2)});
      window._iso=iso; saveState&&saveState();
      try{ var bo=mhBadgesLoad(); bo.on=false; mhBadgesSave(bo); var ov=document.getElementById('mhBadgeOverlay'); if(ov) ov.remove(); }catch(e){}
      switchTabById('chat');})()""")
    h.wait(1.2)
def s0(h):
    h.page.evaluate("openMissedDayModal(_iso(1))"); h.wait(5.0)
def s1(h):
    h.page.evaluate("var b=document.getElementById('missedEstResult'); b&&b.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(5.0)
def s2(h):
    h.tap('#missedEstChip-out', 2.0); h.tap('#missedEstChip-out', 1.2); h.tap('#missedEstChip-treat', 2.0); h.tap('#missedEstChip-treat', 1.0); h.tap('#missedEstChip-light', 2.5)
    h.tap('#missedEstChip-light', 1.0)
def s3(h):
    h.tap('#missedType-standard', 1.0); h.page.evaluate("saveMissedDay()"); h.wait(1.5)
    h.page.evaluate("_activeSubTab.log='hist'; switchTab('log', document.getElementById('maintab-log')); renderHistory(); var e=document.getElementById('hist-day-'+_iso(1).replace(/\\//g,'-')); e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(4.0)
def s4(h):
    h.page.evaluate("openMissedDayModal(_iso(2)); setMissedMode('ai')"); h.wait(2.5)
    h.page.evaluate("setMissedMode('manual')"); h.wait(2.5)
run_clip('missed_day', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup)
