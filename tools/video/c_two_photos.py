"""Clip: New food from two photos (front of pack + nutrition label). Demo persona, Alba. The AI reply is mocked (sandbox has no internet); the photos are drawn sample images of an invented jam.
Output /home/claude/voice/clip/out_two_photos/c_two_photos.mp4"""
import sys, os; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
from PIL import Image, ImageDraw, ImageFont
OUT = '/home/claude/voice/clip/out_two_photos'; os.makedirs(OUT, exist_ok=True)
F = lambda s, b=True: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('Bold' if b else 'Regular'), s)
im = Image.new('RGB', (900, 1200), (233, 226, 214)); d = ImageDraw.Draw(im)
d.rounded_rectangle((250, 140, 650, 1060), 40, fill=(62, 40, 110)); d.rounded_rectangle((270, 100, 630, 190), 18, fill=(190, 160, 70))
d.rounded_rectangle((290, 420, 610, 780), 24, fill=(244, 238, 225)); d.text((450, 520), 'Kitchen Garden', font=F(40), fill=(62, 40, 110), anchor='mm'); d.text((450, 600), 'Blueberry Jam', font=F(52), fill=(30, 30, 30), anchor='mm'); d.text((450, 690), 'Low sugar  330 g', font=F(32, False), fill=(60, 60, 60), anchor='mm')
im.save(OUT + '/front.jpg')
im = Image.new('RGB', (900, 1200), (250, 250, 247)); d = ImageDraw.Draw(im); d.rectangle((60, 120, 840, 1080), outline=(0, 0, 0), width=6)
d.text((90, 150), 'Nutrition', font=F(60), fill=(0, 0, 0)); rows = [('Typical values', 'per 100 g'), ('Energy', '418 kJ / 100 kcal'), ('Fat', '0 g'), ('Carbohydrate', '25 g'), ('of which sugars', '4.7 g'), ('of which polyols', '19 g'), ('Fibre', '1.8 g'), ('Protein', '0 g'), ('Salt', '0 g')]
y = 260
for a, b in rows: d.text((90, y), a, font=F(40, a == 'Typical values'), fill=(0, 0, 0)); d.text((810, y), b, font=F(40), fill=(0, 0, 0), anchor='ra'); d.line((90, y + 62, 810, y + 62), fill=(0, 0, 0), width=2); y += 88
im.save(OUT + '/label.jpg')
LINES = [
 "New food with no barcode hit? Open the food search and tap Two Photos.",
 "Photo one is the front of the pack. It gives the name, brand and size.",
 "Photo two is the nutrition label, the per hundred gram panel. Choose them from your gallery, or take them now.",
 "Tap Read Both Photos. The AI reads the name, the nutrition, even fibre and polyols, and fills it in.",
 "Check the amount, pick a portion, and log it, or keep it in your library. No typing of numbers.",
 "Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("window.callHealthAI=async()=>{await new Promise(r=>setTimeout(r,2200)); return {ok:true,text:JSON.stringify({name:'Blueberry Jam',brand:'Kitchen Garden',pack_size:'330g',kcal:100,protein:0,carbs:25,fat:0,fibre:1.8,polyols:19,sat_fat:0,sugars:4.7,salt:0})}};0")
def s0(h):
    h.tap('#maintab-log', 1.0); h.tap('#searchBtn', 1.3)
    h.tap('#mh2pOpen', 1.2)
def choose(h, k, f):
    with h.page.expect_file_chooser() as fc: h.tap('#mh2pModal button:has-text("Choose a photo") >> nth=%d' % (0 if k == 'front' else 1), 0.2)
    fc.value.set_files(OUT + '/' + f); h.wait(1.2)
def s1(h): h.caption('Photo 1: front of the pack'); choose(h, 'front', 'front.jpg'); h.wait(1.5)
def s2(h): h.caption('Photo 2: the nutrition label'); choose(h, 'label', 'label.jpg'); h.wait(2)
def s3(h): h.caption(''); h.tap('#mh2pGo', 0.3); h.wait(3.2)
def s4(h):
    h.tap('button:has-text("330g")', 1.5)
    h.tap('button:has-text("LOG →")', 2.4)
    h.tap('#saveLibraryModal .confirm-new', 1.5)
    h.page.evaluate("try{closeFoodSearch()}catch(e){}"); h.wait(0.6)
    h.tap('#maintab-today', 1.0)
    h.page.evaluate("window.scrollBy({top:300,behavior:'smooth'})"); h.wait(1.5)
    h.page.evaluate("window.scrollBy({top:300,behavior:'smooth'})"); h.wait(1.5)
def s5(h): h.wait(1.5)
run_clip('two_photos', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=doris', setup=setup)
sheet('two_photos', [4, 10, 17, 24, 31, 38])
