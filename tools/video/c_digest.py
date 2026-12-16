"""Clip (1 Dec 2026): "This week at a glance" on Insights > Trends. Doris demo persona (sample data only). Taps only, nothing typed.
Output /home/claude/voice/clip/out_digest/c_digest.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Not in the mood for charts? Open Insights, then Trends, and the first thing you see is this week, in words.",
 "Each line says what changed since last week, steps and sleep, and what your Patterns card has noticed. Nothing is made up, and a day with no figure is never counted as zero.",
 "Tap See the details on any line and it takes you straight to the chart behind it.",
 "Prefer it quiet? Hide the card with the eye, move it where you like, or switch it off in Settings.",
 "You can also share these lines with a carer or clinician, but only if you choose to. Sample data shown. Not medical advice.",
]
SEED = """()=>{const f=n=>{const d=new Date();d.setDate(d.getDate()-n);return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2)};
 const h=state.history||[];const have=new Set(h.map(x=>x.date));
 for(let i=1;i<=14;i++){let r=h.find(x=>x.date===f(i));if(!r){r={date:f(i),totals:{kcal:1900,protein:140,carbs:35,fat:80}};h.push(r);} r.steps=i<=7?8600+i*90:6100+i*60; r.sleep_duration=i<=7?372+i:452-i;}
 state.history=h;try{dismissTip('digest')}catch(e){} renderTrends();}"""
def s0(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-trends', 1.0); h.page.evaluate(SEED); h.wait(1.0)
    h.page.evaluate("var e=document.getElementById('digestContent');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
def s1(h): h.wait(5.0)
def s2(h): h.tap('#digestContent span[onclick] >> visible=true', 3.5)
def s3(h):
    h.tap('#maintab-settings', 1.0); h.page.evaluate("var e=document.getElementById('title-set-digest');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.5)
def s4(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(1.2)
    h.page.evaluate("var w=document.getElementById('set-carer-wrap');if(w&&getComputedStyle(w).display==='none')document.getElementById('title-set-carer').click()"); h.wait(1.0)
    h.page.evaluate("document.getElementById('title-set-carer').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(4.5)
run_clip('digest', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris')
