"""Clip (batch B, 27 Nov 2026): A meal photo plus a few words. Doris demo persona (sample data only). The AI reply is mocked (sandbox has no internet); the photo is a drawn sample plate. No nutrition typed.
Output /home/claude/voice/clip/out_photo_words/c_photo_words.mp4"""
import sys, os; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
from PIL import Image, ImageDraw
OUT = '/home/claude/voice/clip/out_photo_words'; os.makedirs(OUT, exist_ok=True)
im = Image.new('RGB', (1200, 900), (150, 112, 78)); d = ImageDraw.Draw(im)
d.ellipse((150, 60, 1050, 840), fill=(240, 240, 236)); d.ellipse((230, 140, 970, 760), outline=(210, 210, 205), width=8)
d.ellipse((300, 250, 620, 570), fill=(205, 120, 60))      # chicken
d.ellipse((560, 230, 900, 560), fill=(244, 238, 214))     # rice
for i in range(18): d.ellipse((600 + (i * 37) % 260, 270 + (i * 53) % 250, 640 + (i * 37) % 260, 300 + (i * 53) % 250), fill=(252, 250, 238))
d.ellipse((380, 520, 700, 700), fill=(70, 140, 70))       # greens
im.save(OUT + '/plate.jpg')
LINES = [
 "No time to weigh anything? Photograph your plate, and add a few words. Tap the camera, or choose the picture from your gallery.",
 "The photo shows what is there, and your words say what it is you cannot see. Cauliflower rice and green beans.",
 "Send it, and the AI works out the foods and the amounts, and shows each one for you to check before anything is logged.",
 "Change a portion if it looks off, then log it. A second or third photo can sit beside the first, for a label or a different angle. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("window.callHealthAI=async()=>{await new Promise(r=>setTimeout(r,2200)); return {ok:true,text:JSON.stringify({type:'food',items:[{name:'Chicken breast, grilled',amount:'150g',kcal:248,protein:46,fat:5.4,carbs:0},{name:'Basmati rice, cooked',amount:'180g',kcal:234,protein:4.9,fat:0.5,carbs:51},{name:'Mixed salad leaves',amount:'40g',kcal:8,protein:0.6,fat:0.1,carbs:1.2}],message:'Chicken, rice and greens. Portions judged from the plate and your words.'})}};0")
def s0(h):
    h.tap('#maintab-log', 1.0); h.tap('#logtab-log', 0.8); h.tap('#galleryBtn', 0.5)
    h.page.set_input_files('#photoInput', OUT + '/plate.jpg'); h.wait(2.0)
def s1(h):
    h.tap('#chatInput', 0.5); h.page.type('#chatInput', 'cauliflower rice and green beans', delay=90); h.wait(1.2)
def s2(h): h.tap('.send-btn', 0.5); h.wait(4.5)
def s3(h):
    h.wait(2.5); h.tap("button:has-text('LOG IT')", 3.0)
run_clip('photo_words', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=doris', setup=setup)
