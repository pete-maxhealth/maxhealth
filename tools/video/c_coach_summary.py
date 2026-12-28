"""Clip (batch D, 28 Nov 2026): Full Summary, your coach, and saved prompts, in Reports. Alex demo persona (sample data only). The AI answer is the app's own on-device demo answer.
Output /home/claude/voice/clip/out_coach_summary/c_coach_summary.mp4"""
import sys; sys.path.insert(0, '/home/claude/mh_main/tools/video')
from clip_lib import run_clip
LINES = [
 "Want the whole picture in one go? Open Insights, then Reports, and tap Generate Full Summary. It reads your food, weight, sleep and activity together, day by day.",
 "The summary cites your own days, labels what is proven, early stage or speculative, and ends with things to try. Take it to an appointment, or copy it.",
 "Pick who is looking at your data. A coach, a personal trainer, a dietitian, or a diabetes team, and the advice is written from that point of view, with timing advice for when you eat.",
 "Questions you ask often can be saved as prompts, so next time it is one tap. The same sourced, labelled answer, every time. Sample data shown. Not medical advice.",
]
# The demo has live AI off, so show a clearly headed example in place of the placeholder: the narration talks about labels and things to try.
EXAMPLE = ("EXAMPLE ANSWER (illustration only)\n\n"
 "Your own days: on session days you ate more than the day before.\n\n"
 "Proven: regular activity and enough sleep support heart health.\n\n"
 "Early stage: spreading protein across meals may help muscle gain.\n\n"
 "Speculative: late meals may affect your HRV. Worth watching.\n\n"
 "Things to try: add protein at breakfast, and keep a steady bedtime.")
FILL = "(t)=>{for(const e of document.querySelectorAll('div,p,span')){if(e.childElementCount===0&&e.textContent.trim().startsWith('Sample answer:')){e.style.whiteSpace='pre-line';e.textContent=t;return true}}return false}"
def s0(h):
    h.tap('#maintab-insights', 0.8); h.tap('#insightstab-reports', 1.2)
    h.page.evaluate("document.getElementById('rptFullSummaryBtn').scrollIntoView({block:'center'})"); h.wait(1.5)
    h.tap('#rptFullSummaryBtn', 0.5); h.wait(2.5); assert h.page.evaluate(FILL, EXAMPLE); h.wait(1.0)
    h.page.evaluate("(()=>{for(const e of document.querySelectorAll('div,p,span')){if(e.childElementCount===0&&e.textContent.startsWith('EXAMPLE ANSWER')){e.scrollIntoView({block:'start',behavior:'smooth'});break}}window.scrollBy(0,-160)})()"); h.wait(1.0)
def s1(h): h.page.evaluate("window.scrollBy({top:90,behavior:'smooth'})"); h.wait(7.0)
def s2(h):
    h.page.evaluate("document.getElementById('wheneatCoachBtn').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.5)
    for r in ('dietitian', 'pt', 'coach'): h.page.evaluate("mhCoachSetRole('%s')" % r); h.wait(1.8)
def s3(h):
    h.page.evaluate("openSavedPromptsManager('setAskStarter')"); h.wait(6.0)
run_clip('coach_summary', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex', trim_lead=True)
