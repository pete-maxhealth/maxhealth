"""Max knows your cupboards (17 Dec 2026): ask how many tins of tomatoes you have; the answer comes from your own stock counts, free, no AI. Alex demo persona, sample data only.
The browser has no microphone, so a stand-in recogniser hands the app the exact words 'Doris' (the person speaking, voice 'alan') says. Narration is Alba draft until Gemini voices are made on Pete's phone.
Output out_max_cupboard."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
FAKE_SR = """window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; const s=window.__sr; s.onresult({resultIndex:0, results:[r]}); setTimeout(()=>s.onend&&s.onend(),30); };0;"""
STOCK = "mhStockSave({enabled:true,items:{chopped_tomatoes:{key:'chopped_tomatoes',name:'Chopped tomatoes',base:'each',level:4},rice:{key:'rice',name:'Basmati rice',base:'g',level:750},beef_stock_cubes:{key:'beef_stock_cubes',name:'Beef Stock Cubes',base:'each',level:12}},ledger:[],imports:[]}); try{mhShopCardRender()}catch(e){}; 0" 
LINES = [
 "Max knows your kitchen. Tap the microphone and ask how many tins of tomatoes you have.",
 "Four, counted from the stock you keep in My cupboards. No AI, and no cost.",
 "Ask about rice and you get the weight.",
 "Ask about something you do not hold, and Max says so. It never guesses.",
 "Log a meal and the counts go down by themselves, so the answer is always up to date. Free for everyone. Sample data shown.",
]
def setup(h): h.page.evaluate(FAKE_SR); h.page.evaluate(STOCK)
def mic(h): h.page.evaluate(FAKE_SR); h.tap('#mhMaxMic', 0.8)
def said(h, d, q): h.wait(d + 0.3); h.page.evaluate("t=>window.__say(t)", q)
def s0(h):
    h.page.evaluate(STOCK); h.tap('#maintab-today', 1.0); h.wait(0.8); h.tap('#mainbtn-max', 1.5); h.wait_narr(); mic(h)
    said(h, h.speak('alan', 'how many tins of chopped tomatoes do I have'), 'how many tins of chopped tomatoes do I have'); h.wait(2.0)
def s1(h): h.wait_narr()
def s2(h):
    h.wait_narr(); mic(h); said(h, h.speak('alan', 'how much rice do I have'), 'how much rice do I have'); h.wait(2.0)
def s3(h):
    h.wait_narr(); mic(h); said(h, h.speak('alan', 'how many tins of beans do I have'), 'how many tins of beans do I have'); h.wait(2.0)
def s4(h): h.wait_narr()
run_clip('max_cupboard', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True)
sheet('max_cupboard', [3, 7, 12, 17])
