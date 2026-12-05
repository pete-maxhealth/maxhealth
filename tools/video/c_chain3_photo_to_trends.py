"""Chain 3 (5 Dec 2026): Photo to Trends. Plate photo (+ a few words) -> AI reads foods -> check -> LOG IT -> Today totals -> Insights Trends shows it joined with everything else.
Doris demo persona, sample data only; the AI reply is mocked and the photo is a drawn sample plate. Output out_chain3_photo_to_trends."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
from PIL import Image, ImageDraw
OUT = '/home/claude/voice/clip/out_chain3_photo_to_trends'; os.makedirs(OUT, exist_ok=True)
im = Image.new('RGB', (1200, 900), (150, 112, 78)); d = ImageDraw.Draw(im)
d.ellipse((150, 60, 1050, 840), fill=(240, 240, 236)); d.ellipse((230, 140, 970, 760), outline=(210, 210, 205), width=8)
d.ellipse((300, 250, 620, 570), fill=(205, 120, 60)); d.ellipse((560, 230, 900, 560), fill=(244, 238, 214))
for i in range(18): d.ellipse((600 + (i * 37) % 260, 270 + (i * 53) % 250, 640 + (i * 37) % 260, 300 + (i * 53) % 250), fill=(252, 250, 238))
d.ellipse((380, 520, 700, 700), fill=(70, 140, 70))
im.save(OUT + '/plate.jpg')
LINES = [
 "From a photo of your plate, to your trends. Open Log, tap the camera or choose a picture, and add a few words for what the photo cannot show.",
 "Send it. The AI works out each food and its amount, and shows them for you to check before anything is logged.",
 "Tap Log it. Today's calories, protein, carbs and fat update straight away, with that meal on the day.",
 "Now open Insights, then Trends. The meal is already part of your charts, alongside your weight, your readings and everything else you track, with nothing to re-enter.",
 "Scroll down, and the same photo meal feeds each chart and each comparison. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("""(()=>{const rf=window.fetch.bind(window);window.fetch=async(u,o)=>{const b=(o&&o.body)||'';
      if(/maxhealth-ai\.[\w-]+\.workers\.dev|api\.anthropic\.com/.test(String(u))&&/"type":"image"|image\/(jpeg|png)/.test(b)&&/precise nutrition assistant/i.test(b)){
        await new Promise(r=>setTimeout(r,2200));
        const t=JSON.stringify({type:'food',items:[{name:'Chicken breast, grilled',amount:'150g',kcal:248,protein:46,fat:5.4,carbs:0},{name:'Cauliflower rice',amount:'180g',kcal:45,protein:3.5,fat:0.5,carbs:8},{name:'Green beans',amount:'80g',kcal:25,protein:1.5,fat:0.2,carbs:4}],message:'Sample plate reading (demo).'});
        return new Response(JSON.stringify({content:[{type:'text',text:t}]}),{status:200,headers:{'Content-Type':'application/json'}});}
      return rf(u,o);};})();""")
def s0(h):
    h.tap('#maintab-log', 1.0); h.tap('#logtab-log', 0.8); h.tap('#galleryBtn', 0.5)
    h.page.set_input_files('#photoInput', OUT + '/plate.jpg'); h.wait(2.0)
    h.tap('#chatInput', 0.5); h.page.type('#chatInput', 'cauliflower rice', delay=90); h.wait(1.0)
def s1(h): h.tap('.send-btn', 0.5); h.wait(7.0)
def s2(h):
    h.wait(1.5); h.tap("button:has-text('LOG IT')", 2.5); h.tap('#maintab-today', 1.0); h.wait(3.0)
def s3(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-trends', 1.5)
    h.page.evaluate("var c=document.getElementById('demoPremiumTrends');c&&c.remove();setTrendsFilter(7,document.getElementById('trendsBtn7'))"); h.wait(2.0)
    h.page.evaluate("[...document.querySelectorAll('#view-trends *')].filter(e=>e.children.length===0&&e.textContent.trim()==='Food'&&e.offsetParent).slice(0,1).forEach(e=>e.click())"); h.wait(3.0)
def s4(h):
    for _ in range(5): h.page.mouse.move(180,400); h.page.mouse.wheel(0,420); h.wait(2.2)
run_clip('chain3_photo_to_trends', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', setup=setup, trim_lead=True)
sheet('chain3_photo_to_trends', [3, 12, 22, 32, 44, 56])
