"""Clip: Compare any two weeks or months (Insights > Trends > Compare Two Periods). Demo persona, Alba. Output /home/claude/voice/clip/out_compare_periods/c_compare_periods.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Did last week go better than the week before? In Insights, open Trends and find Compare Two Periods.",
 "One tap sets it up. Last seven days against the seven before, or last thirty against the thirty before.",
 "Calories, protein, steps, weight, exercise and symptoms sit side by side, and a plain-English line says what changed.",
 "It also shows the weight trend your logging should give, with its margin of error, and reminds you it is a guide, not a measurement.",
 "Want your own dates? Change any of the four, and the highlighted shortcut switches off. Reset dates brings the standard ones back.",
 "And one tap on Chart These Over Time takes you straight into Compare Metrics. Sample data shown. Not medical advice.",
]
SC = "(()=>{let e=document.getElementById('trends-periodcmp-wrap');while(e&&e!==document.body){const o=getComputedStyle(e).overflowY;if((o=='auto'||o=='scroll')&&e.scrollHeight>e.clientHeight+5)return e;e=e.parentElement}return window})()"
def drift(h, n, dy=90):
    for _ in range(n): h.page.evaluate("(dy)=>{const s=%s; s.scrollBy({top:dy,behavior:'smooth'})}" % SC, dy); h.wait(1.3)
def card(h, block='start'):
    h.page.evaluate("document.getElementById('trends-periodcmp-wrap').scrollIntoView({behavior:'smooth',block:'%s'})" % block); h.wait(1.4)
def s0(h):
    h.tap('#maintab-insights', 0.9); h.tap('#insightstab-trends', 1.2); card(h); h.wait(1)
def s1(h):
    h.tap('#pcmpPresets [data-preset="7"]', 0.6); drift(h, 2); h.tap('#pcmpPresets [data-preset="30"]', 0.6); drift(h, 2, 80)
def s2(h):
    h.page.evaluate("document.getElementById('pcmpVerdict').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(0.8); drift(h, 2, 110)
    drift(h, 3, -100)
def s3(h):
    h.page.evaluate("document.getElementById('pcmpToMetrics').scrollIntoView({behavior:'smooth',block:'end'})"); h.wait(0.8); drift(h, 2, 90)
    drift(h, 2, -120)
def s4(h):
    card(h)
    h.tap('#pcmpPresets [data-preset="7"]', 1.2)
    h.page.evaluate("(()=>{const i=document.querySelector('#trends-periodcmp-wrap input[type=date]'); if(i) i.scrollIntoView({behavior:'smooth',block:'center'})})()"); h.wait(1.5)
    h.page.evaluate("(()=>{const i=document.querySelector('#trends-periodcmp-wrap input[type=date]'); i.value=i.value.slice(0,8)+'01'; i.dispatchEvent(new Event('change',{bubbles:true}))})()"); h.wait(0.6); drift(h, 3, 120)
def s5(h):
    h.page.evaluate("document.getElementById('pcmpToMetrics').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.2)
    h.tap('#pcmpToMetrics', 1.2); h.page.evaluate("(()=>{const s=document.querySelector('.overlay,.modal,[id*=ultiMetric]'); })()"); drift(h, 3, 0)
run_clip('compare_periods', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=sam')
sheet('compare_periods', [5, 12, 20, 30, 38, 46])
