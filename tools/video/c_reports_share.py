"""Clip (batch F, 28 Nov 2026): Reports across days, weeks, months; ask your data; share with your appointment. Harold demo persona (sample data only). Taps only.
Output /home/claude/voice/clip/out_reports_share/c_reports_share.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Reports looks across days, weeks and months, to find patterns you would never spot day to day. Choose seven days, thirty, or ninety, and it all redraws.",
 "Sort the reports by what you need. Summaries, analysis, or treatment. Each one is built from your own numbers.",
 "Ask and share. Ask a question about your own data, and take the answer to your appointment. Or export it to a file or a printable report. Nothing is shared unless you choose to.",
 "That is the difference between this and a chatbot. It answers from your logged numbers, and tells you when it does not know. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-reports', 1.5)
    h.tap('[onclick="setReportRange(7,this)"] >> visible=true', 1.5); h.tap('[onclick="setReportRange(30,this)"] >> visible=true', 1.5); h.tap('[onclick="setReportRange(90,this)"] >> visible=true', 2.0)
def s1(h):
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTopicSet(\'reports\',\'summary\')"] >> visible=true', 2.5)
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(3.5)
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTopicSet(\'reports\',\'analysis\')"] >> visible=true', 2.5)
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(3.5)
def s2(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTopicSet(\'reports\',\'ask\')"] >> visible=true', 2.5)
    h.page.evaluate("window.scrollBy({top:300,behavior:'smooth'})"); h.wait(5.0)
def s3(h):
    h.page.evaluate("window.scrollTo({top:document.body.scrollHeight,behavior:'smooth'})"); h.wait(5.0)
run_clip('reports_share', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=harold')
