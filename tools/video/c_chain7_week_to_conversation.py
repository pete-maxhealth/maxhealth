"""Chain 7 (5 Dec 2026): A week to a conversation. This week at a glance (Trends) -> Reports, 7 days, Summary -> Settings > Carer & Clinician: choose who, tick what, make link, preview.
Alex demo persona, sample data only; nothing is shared unless the person sends the link. Output out_chain7_week_to_conversation."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "From a week of logging to a proper conversation. Open Insights. At the top of Trends, This week at a glance reads your last seven days in plain words, with nothing made up. Here, steps are down on the week before, and it says so.",
 "Tap See the details for more, or open Reports, choose seven days, and pick Summary. It is built only from your own numbers.",
 "Now to share it with a coach, a carer or a clinician. Open Settings, then Carer and Clinician, and tap who the link is for.",
 "MaxedHealth starts from a sensible set for that person. Then switch anything on or off yourself, like weight, exercise or sleep.",
 "Make the link, and preview exactly what they will see, so there are no surprises. Nothing leaves your phone until you send it, and the link lasts seven days. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-trends', 1.5)
    h.page.evaluate("var c=document.getElementById('demoPremiumTrends');c&&c.remove();var g=[...document.querySelectorAll('#trends-digest-wrap *')].find(x=>/^Got it/.test(x.textContent.trim())&&x.children.length<2);g&&g.click();var e=document.getElementById('title-trends-digest');e&&e.scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(6.0)
def s1(h):
    h.tap('#insightstab-reports', 1.5)
    h.tap('[onclick="setReportRange(7,this)"] >> visible=true', 1.5)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTopicSet(\'reports\',\'summary\')"] >> visible=true', 2.5)
    h.page.mouse.move(180, 400); h.page.mouse.wheel(0, 350); h.wait(3.5)
def s2(h):
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-manage', 0.8)
    h.page.evaluate("var w=document.getElementById('set-carer-wrap'); if(w.style.display==='none') toggleSection('set-carer','set-carer-wrap','set-carer-icon')")
    h.page.evaluate("document.getElementById('title-set-carer').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.5)
    h.tap('#shareRoles >> text=PT or coach', 1.5)
def s3(h):
    h.tap('#shareItems >> text=Sleep', 1.0); h.tap('#shareItems >> text=Weight', 1.0); h.wait(1.5)
def s4(h):
    h.tap('button:has-text("GENERATE CARER VIEW LINK")', 2.0); h.tap('#carerPreviewBtn', 4.0)
run_clip('chain7_week_to_conversation', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', trim_lead=True)
sheet('chain7_week_to_conversation', [4, 14, 26, 36, 46])
