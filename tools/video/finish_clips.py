"""Music + two-pass loudness match (-16 LUFS, TP -1.5) for every published clip. 26 Nov 2026.
Rebuilt clips get music from out_<x>/c_<x>.mp4; already-finished clips (final/, final2/) are only loudness-matched.
Output: /home/claude/voice/final3/<name>.mp4"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import music
C, F, F2, OUT = '/home/claude/voice/clip/', '/home/claude/voice/final/', '/home/claude/voice/final2/', '/home/claude/voice/final3/'
REBUILT = {'01_logging_a_meal_pep': 'out_pep/c_pep_logging.mp4', '03_when_you_eat': 'out_wye/c_when_you_eat.mp4',
           '05_recipe_steps': 'out_recipe_steps/c_recipe_steps.mp4', '06_duplicate_check': 'out_dup_check/c_dup_check.mp4',
           '07_move': 'out_move/c_move.mp4', '08_routines': 'out_routines/c_routines.mp4', '11_steps_plan': 'out_steps_plan/c_steps_plan.mp4',
           '12_carer_view': 'out_carer/c_carer_view.mp4', '13_code_transfer': 'out_code_transfer/c_code_transfer.mp4',
           '14_brain_health': 'out_brain_health/c_brain_health.mp4', '15_brain_prevention': 'out_brain_prevention/c_brain_prevention.mp4',
           '19_compare_periods': 'out_compare_periods/c_compare_periods.mp4', '22_flagship_one_walk': 'out_flagship/c_flagship.mp4',
           '17_on_your_pc_landscape': 'out_on_your_pc/c_on_your_pc.mp4',
           '04_compare_foods': 'out_compare_foods/c_compare_foods.mp4', '23_guided_start': 'out_guided_start/c_guided_start.mp4'}
# 02 and 20 only exist with music already mixed in (no pre-music source), so they are loudness-matched only and keep their old track.
KEEP = {'02_voice_logging': F + '02_voice_logging.mp4', '20_two_photos': F + '20_two_photos.mp4'}
REBUILT.update({'09_sleep': 'out_sleep/c_sleep.mp4', '10_statistics': 'out_statistics/c_statistics.mp4',
                '16_nutrient_cover': 'out_nutrient_cover/c_nutrient_cover.mp4', '18_plan_my_week': 'out_plan_my_week/c_plan_my_week.mp4',
                '21_workouts': 'out_workouts/c_workouts.mp4'})
# 27 Nov 2026 (Pete): music tracks spread evenly, no two neighbouring clips (playlist order) on the same track. 1-based index into music.tracks().
TRACK = {n: i % 5 for i, n in enumerate(sorted(REBUILT))}
def run(a): return subprocess.run(a, capture_output=True, text=True)
def norm(src, dst):
    r = run(['ffmpeg', '-hide_banner', '-i', src, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-vn', '-f', 'null', '-']).stderr
    m = json.loads(r[r.rindex('{'):])
    af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', af, '-ar', '48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', dst], check=True)
    return float(m['input_i'])
def lufs(f):
    r = run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-vn', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
only = sys.argv[1:]
for name in sorted({**REBUILT, **KEEP}):
    if only and name not in only: continue
    if name in REBUILT:
        tmp = OUT + name + '_m.mp4'; tr = music.add(C + REBUILT[name], tmp, track=TRACK[name]); src = tmp
    else: src, tr = KEEP[name], '(kept)'
    before = norm(src, OUT + name + '.mp4')
    print(f'{name:26} music={tr:28} before {before:6.1f} -> after {lufs(OUT + name + ".mp4"):6.1f} LUFS', flush=True)
    if name in REBUILT: os.remove(tmp)
