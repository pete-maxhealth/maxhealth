"""Music + loudness (-16 LUFS) for a re-make batch. Usage: finish_batch.py <outdir> name:clip:track ...   e.g. final5 29_receipts:receipts:1
track = 0-based index into music.tracks(); continue the rotation from the previous batch so neighbours differ. Output /home/claude/voice/<outdir>/<name>.mp4"""
import os, sys, json, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import music
def run(a): return subprocess.run(a, capture_output=True, text=True)
def norm(src, dst):
    r = run(['ffmpeg', '-hide_banner', '-i', src, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-vn', '-f', 'null', '-']).stderr
    m = json.loads(r[r.rindex('{'):])
    af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', af, '-ar', '48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', dst], check=True)
def lufs(f):
    r = run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-vn', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
out = '/home/claude/voice/' + sys.argv[1] + '/'; os.makedirs(out, exist_ok=True)
for spec in sys.argv[2:]:
    name, clip, tr = spec.split(':')
    src = f'/home/claude/voice/clip/out_{clip}/c_{clip}.mp4'; tmp = out + name + '_m.mp4'
    t = music.add(src, tmp, track=int(tr)); norm(tmp, out + name + '.mp4'); os.remove(tmp)
    print(f'{name:22} music={t:28} {lufs(out + name + ".mp4"):6.1f} LUFS', flush=True)
