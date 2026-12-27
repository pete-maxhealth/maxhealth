"""My AIs for the food check (18 Dec 2026): add the AIs you trust with your own key, tick which ones check a food, then Verify across AIs asks only those.
Alex demo persona. The live AI calls cannot run here: a demo answers with the app's labelled sample (the narration says so) and the AIs shown are the demo's own Sample Claude / ChatGPT / Gemini. Nothing typed.
Narration is the Alba draft until Gemini voices are made on Pete's phone (python3 tools/video/gemini_narration_make.py my_ais). Output out_my_ais."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Want a second opinion on a food's numbers, from AIs you choose? In Settings, under AI Provider, open My AIs for the food check.",
 "Add Claude, ChatGPT or Gemini with your own key, or any service that accepts an OpenAI-style request. Tick the ones you want. These are sample AIs, for the demo.",
 "Tick another and it joins the check. Tap Test, and that AI answers, so you know the key works.",
 "Now open any food in your Library and tap Verify across AIs. Only the AIs you ticked are asked, each on its own, and their answers sit side by side. In this demo the answers are samples.",
 "Only the food's description is sent, straight from your phone, and your keys never leave it. Tick none, and the shared three are used instead. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-settings', 1.0)
    h.page.evaluate("siteSearchOpenSettings('set-aiprovider','manage','settings','set-aiprovider-wrap')"); h.wait(1.2)
    h.page.evaluate("document.getElementById('myAIsList').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(2.5)
def s1(h): h.wait_narr()
def s2(h):
    h.tap('#myAIsList .settings-row:nth-child(3) input[type=checkbox]', 1.5)
    h.tap('#myAIsList .settings-row:nth-child(1) button:has-text("Test")', 0.5); h.wait(3.0)
def s3(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0)
    h.page.evaluate("var l=loadLibrary();var i=l.findIndex(f=>f.name==='Cheddar cheese');openLibraryEdit(i<0?0:i)"); h.wait(3.0)
    h.tap('button:has-text("Verify across 3 AIs")', 0.5); h.wait(6.0)
    h.page.evaluate("var e=document.querySelector('[id^=lib-edit-aicheck]');e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(3.0)
def s4(h):
    h.tap('#maintab-settings', 1.0)
    h.page.evaluate("siteSearchOpenSettings('set-aiprovider','manage','settings','set-aiprovider-wrap')"); h.wait(1.0)
    h.page.evaluate("document.getElementById('myAIsList').scrollIntoView({block:'start',behavior:'smooth'})"); h.wait(1.5)
    h.page.evaluate("var q=document.querySelector('[onclick*=\"help-myais\"]'); q && q.click()"); h.wait(1.0)
    h.page.evaluate("var e=document.getElementById('help-myais'); e && e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait_narr()
run_clip('my_ais', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', trim_lead=True)
sheet('my_ais', [8, 16, 30, 42, 56, 62])
