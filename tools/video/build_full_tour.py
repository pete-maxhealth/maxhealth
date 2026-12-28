"""Full tour (18 Dec 2026): every current clip in section order, newest file for each, section cards + clip cards, chapters.txt.
Run: python3 tools/video/build_full_tour.py  -> /home/claude/voice/clip/tour10/MaxedHealth_full_tour_v7.mp4 and chapters_v7.txt
Clips already carry their own quiet lyric-free tune (music.py); nothing is added here."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
V = '/home/claude/voice/'; C = V + 'clip/'
def f(p): return V + p
SECTIONS = [
 ('Start', [
  ('Everything this free app does, in under two minutes', 'clip/out_overview/c_overview.mp4'),
  ('Guided start: find your way on day one', 'final_dec28/guided_start.mp4'),
  ('One walk through the whole app', 'final_dec8/22_flagship_one_walk.mp4'),
 ]),
 ('Log and foods', [
  ('Log a meal from your library: a few letters, then pick', 'final_dec7/01_logging_a_meal_pep.mp4'),
  ('Log by voice: say it, check it, done', 'final_dec7/02_voice_logging.mp4'),
  ('Everyday logging, all by voice', 'final_dec28/everyday_voice.mp4'),
  ('From a spoken meal to what it means for your day', 'final_dec28/voice_to_insight.mp4'),
  ('Two photos, no typing', 'final_dec8/20_two_photos.mp4'),
  ('A meal photo plus a few words', 'final_dec7/32_photo_words.mp4'),
  ('Copy a meal, or copy History lines to Today', 'final_dec8/30_copy_meal.mp4'),
  ('Paste a whole supermarket order into Import', 'final_dec17/final_order_paste.mp4'),
  ('Swap an ingredient: library, barcode, label or AI', 'final8/31_swap_ingredient.mp4'),
  ('Fill the gaps automatically: fibre, iron and more', 'final8/50_fill_gaps.mp4'),
  ('Fill everything in one tap', 'final_dec5b/fill_everything.mp4'),
  ('Log your usual portions in one tap', 'final_dec4a/usual_portions.mp4'),
  ('Duplicate check: stop adding the same food twice', 'final3/06_duplicate_check.mp4'),
  ('Verify your foods: three AIs check a meal', 'final_dec8/39_verify_foods.mp4'),
  ('Use your own AIs for the food check', 'final_dec28/my_ais.mp4'),
  ('Snacks that fit your day', 'final_dec17/snacks.mp4'),
  ('Forgot to log a day? It works it out for you', 'final_dec17/missed_day.mp4'),
  ('Drinks on Today', 'final_dec8b/drinks_v1.mp4'),
  ('Tag your days', 'final_dec3c/tags.mp4'),
  ('Occasions and holidays, with their own dates', 'final_dec28/occasions.mp4'),
 ]),
 ('Kitchen', [
  ('Your cupboards count themselves', 'final_dec7/24_cupboards.mp4'),
  ('Cupboards, parts one and two', 'final_dec28/cupboard_parts_1_and_2.mp4'),
  ('Shopping list: tap foods from your library', 'final_dec7/25_shopping_list.mp4'),
  ('Use up food before it goes off', 'final_dec8/26_use_up.mp4'),
  ('Receipts fill your cupboards', 'final5/29_receipts.mp4'),
  ('Foods sold in more than one shop', 'final_dec4e/sold_at.mp4'),
  ('Your own plates and bowls', 'final4/27_tableware.mp4'),
  ('Ask Max how much is in your cupboards', 'final_dec17/final_max_cupboard.mp4'),
  ('Build a recipe from your own foods', 'final6/33_build_recipe.mp4'),
  ('Build a recipe by talking to Max', 'final_dec28/max_recipe.mp4'),
  ('Hands busy: Cook Mode reads it to you', 'final_dec28/hands_busy.mp4'),
  ('Recipe ideas: say it, ask for it, or snap a whiteboard', 'final_dec7/34_recipe_ideas.mp4'),
  ('Recipe steps follow ingredients', 'final3/05_recipe_steps.mp4'),
  ('A one-off recipe variation', 'final_dec4d/recipe_variation.mp4'),
 ]),
 ('Plan and habits', [
  ('Plan my week: dinners that fit your day', 'final3/18_plan_my_week.mp4'),
  ('Meal plan: did you eat this?', 'final_dec8b/meal_plan_v2.mp4'),
  ('Breakfast and light lunch tags', 'final_dec4f/breakfast_tags.mp4'),
  ('Daily habits: water, fasting and supplements', 'final6/36_daily_habits.mp4'),
  ('When you eat', 'final3/03_when_you_eat.mp4'),
 ]),
 ('Checks and coach', [
  ('Ketosis and carbs', 'final_dec8/37_ketosis_carbs.mp4'),
  ('Coach summary', 'final8/38_coach_summary.mp4'),
  ('Nutrient cover: are you getting enough?', 'final3/16_nutrient_cover.mp4'),
  ('Nutrient cover, asked out loud', 'final_dec28/voice_nutrient_cover.mp4'),
  ('Where your nutrients come from', 'final_dec16/nutrients_layer.mp4'),
  ('A gentle evening check-in reminder', 'final_dec16/checkin_reminder.mp4'),
  ('Brain health: a diary kept together', 'clip/out_brain_health/c_brain_health.mp4'),
  ('Brain health: prevention', 'final3/15_brain_prevention.mp4'),
  ('Treatment days: sessions and how you feel', 'final_dec28/treatment_days.mp4'),
  ('Symptoms through a course of treatment', 'final_dec28/chemo_symptoms.mp4'),
 ]),
 ('Move and sleep', [
  ('Move: exercise and sessions in one place', 'final8/07_move.mp4'),
  ('Weather for your exercise', 'final_dec8b/weather_v2.mp4'),
  ('Workouts: every session in one list', 'final3/21_workouts.mp4'),
  ('Training routines', 'final3/08_routines.mp4'),
  ('Steps plan', 'final8/11_steps_plan.mp4'),
  ('Sleep: log it and see what it does', 'final3/09_sleep.mp4'),
  ('Import a GPS workout file', 'final_dec3f/gpx_import.mp4'),
  ('Health Connect on Android', 'final_dec4c/health_connect.mp4'),
 ]),
 ('Insights', [
  ('Insights tour', 'final8/47_insights_tour.mp4'),
  ('More Insights and Move, going deeper', 'final_dec4a/insights_more.mp4'),
  ('Statistics: your numbers, plainly', 'final3/10_statistics.mp4'),
  ('Compare foods against any measure', 'final3/04_compare_foods.mp4'),
  ('Compare any two weeks or months', 'final8/19_compare_periods.mp4'),
  ('See how your numbers move together', 'final_dec17/compare_metrics.mp4'),
  ('Saved reports: set one up once', 'final_dec16/saved_reports.mp4'),
  ('Reports and sharing', 'final_dec8/48_reports_share.mp4'),
 ]),
 ('Ask Max', [
  ('Ask Max: talk to your app, with no AI and no cost', 'clip/out_ask_max/c_ask_max_music.mp4'),
  ('Build your own question with Max', 'final_dec16/max_questions.mp4'),
  ('Talk it through with Max (Premium, coming soon)', 'final_dec28/talk_it_through.mp4'),
  ('Max talks as it writes (Premium, coming soon)', 'final_dec28/max_talks.mp4'),
 ]),
 ('Share and data', [
  ('Choosing what a carer sees', 'final3/12_carer_view.mp4'),
  ('Move your data by code or QR', 'final8/13_code_transfer.mp4'),
  ('QR codes or a locked code', 'final_dec3/qr_or_code.mp4'),
  ('Move your cupboards to a new phone', 'final_dec8/28_stock_move.mp4'),
  ('Your data is yours', 'final_dec3/your_data.mp4'),
  ('Back up and restore', 'final_dec4c/restore_backup.mp4'),
  ('Data tour', 'final6/42_data_tour.mp4'),
 ]),
 ('Make it yours', [
  ('Make it yours: targets, language and alerts', 'final6/41_make_it_yours.mp4'),
  ('Settings: find anything by topic', 'final6/40_settings_topics.mp4'),
  ('A tour of Settings', 'final_dec3c/settings_tour.mp4'),
  ('Settings: set up your way', 'final_dec4a/settings_setup.mp4'),
  ('Settings for your records', 'final_dec4a/settings_records.mp4'),
  ('Use MaxedHealth in your own language', 'final_dec4d/language_packs.mp4'),
  ('Health setup: check everything is working', 'final6/49_health_setup.mp4'),
  ('Getting help: Guides, feedback and macro advice', 'final_dec4a/help_and_macros.mp4'),
  ('Try it first: tap ? on any tile', 'final_dec5a/try_it_first.mp4'),
  ('MaxedHealth on your PC', 'final_dec8/17_on_your_pc_landscape.mp4'),
 ]),
 ('A day in the life', [
  ('A day with Alex', 'final_dec8/43_day_alex.mp4'),
  ('A day with Doris', 'final6/44_day_doris.mp4'),
  ('A day with John', 'final_dec8/45_day_john.mp4'),
  ('A day with Raj', 'final_dec8/46_day_raj.mp4'),
 ]),
]
OUT = C + "tour10/"; os.makedirs(OUT, exist_ok=True); os.chdir(OUT)
missing = [p for _, cl in SECTIONS for _, p in cl if not os.path.exists(f(p))]
if missing: raise SystemExit('missing: ' + ', '.join(missing))
font_s = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 40)
font_t = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 64)
def wrap(d, t, fn, w):
    lines = []; cur = ''
    for wd in t.split():
        x = (cur + ' ' + wd).strip()
        if d.textlength(x, font=fn) <= w: cur = x
        else: lines.append(cur); cur = wd
    lines.append(cur); return lines
def run(a): subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '160k']
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
def card(name, top, title, secs):
    if os.path.exists(name + '.mp4'): return
    im = Image.new('RGB', (1080, 1920), (9, 19, 16)); d = ImageDraw.Draw(im)
    w = d.textlength(top, font=font_s); d.text(((1080 - w) / 2, 820), top, font=font_s, fill=(24, 164, 117)); y = 900
    for ln in wrap(d, title, font_t, 940):
        w = d.textlength(ln, font=font_t); d.text(((1080 - w) / 2, y), ln, font=font_t, fill=(255, 255, 255)); y += 82
    im.save(name + '.png')
    run(['ffmpeg', '-y', '-loop', '1', '-framerate', '30', '-t', str(secs), '-i', name + '.png', '-f', 'lavfi', '-t', str(secs), '-i', 'anullsrc=r=44100:cl=stereo'] + enc + ['-shortest', name + '.mp4'])
N = sum(len(c) for _, c in SECTIONS); segs = []; chap = []; t = 0.0; i = 0
vf = 'scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=0x091310,setsar=1,fps=30'
for si, (sec, clips) in enumerate(SECTIONS):
    card(f's{si}', f'MaxedHealth full tour  ·  part {si+1} of {len(SECTIONS)}', sec, 3.5)
    chap.append((t, sec)); t += dur(f's{si}.mp4'); segs.append(f's{si}.mp4')
    for title, src in clips:
        i += 1
        card(f'c{i}', f'{sec}  ·  {i} of {N}', title, 2.5)
        if not os.path.exists(f'k{i}.mp4'): run(['ffmpeg', '-y', '-i', f(src), '-vf', vf] + enc + [f'k{i}.mp4'])
        t += dur(f'c{i}.mp4'); chap.append((t, '   ' + title)); t += dur(f'k{i}.mp4'); segs += [f'c{i}.mp4', f'k{i}.mp4']
        print(i, N, title, round(t), flush=True)
open('list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', '-movflags', '+faststart', 'MaxedHealth_full_tour_v7.mp4'])
with open('chapters_v7.txt', 'w') as fo:
    for t0, ti in chap: fo.write(f"{int(t0//3600)}:{int(t0%3600//60):02d}:{int(t0%60):02d} {ti}\n" if t0 >= 3600 else f"{int(t0//60):02d}:{int(t0%60):02d} {ti}\n")
print('DONE', round(t))
