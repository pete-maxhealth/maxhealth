"""Contact sheet of a clip: sheet_of.py <clip> [n=6]. Frames evenly spaced; writes out_<clip>/qs.png"""
import sys, subprocess
c = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
f = f'/home/claude/voice/clip/out_{c}/c_{c}.mp4'
d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
ts = [round(d * (i + 0.5) / n, 1) for i in range(n)]
for i, t in enumerate(ts): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(t), '-i', f, '-frames:v', '1', '-vf', 'scale=300:533', f'/tmp/qs{i}.png'])
subprocess.run(['ffmpeg', '-y', '-v', 'error'] + sum([['-i', f'/tmp/qs{i}.png'] for i in range(n)], []) + ['-filter_complex', f'hstack=inputs={n}', f'/home/claude/voice/clip/out_{c}/qs.png'])
print(d, ts)
