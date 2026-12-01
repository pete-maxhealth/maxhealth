"""Quiet background music under a finished clip (24 Nov 2026, Pete: five Pixabay tracks, with a beat).

    python3 tools/video/music.py <in.mp4> <out.mp4>            # track picked from the clip name, so a rebuild never changes it
    python3 tools/video/music.py <in.mp4> <out.mp4> --track 2  # force one

Tracks live in MH_MUSIC_DIR (default /home/claude/voice/music), any *.mp3, sorted by name. The clip's own audio (the voices)
is the side-chain: the music sits at about -22 dB under the voice and dips further while anyone speaks, loops if the clip is
longer than the track, fades in over 1.5 s and out over 2 s. Voices are untouched. Run it as the LAST step on a built clip.
"""
import glob, hashlib, os, subprocess, sys

DIR = os.environ.get('MH_MUSIC_DIR', '/home/claude/voice/music')


def tracks():
    return sorted(glob.glob(os.path.join(DIR, '*.mp3')))


def pick(name, n):
    return int(hashlib.sha1(name.encode()).hexdigest(), 16) % n


def add(src, dst, track=None, level_db=-22):
    t = tracks()
    if not t: raise SystemExit('No .mp3 files in ' + DIR)
    path = t[track % len(t)] if track is not None else t[pick(os.path.basename(src), len(t))]
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
    fc = (f'[1:a]volume={level_db}dB,afade=t=in:d=1.5,afade=t=out:st={max(dur-2,0):.2f}:d=2[m];'
          f'[0:a]asplit=2[v][sc];'
          f'[m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=500[ducked];'
          f'[v][ducked]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[aout]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-stream_loop', '-1', '-i', path, '-filter_complex', fc,
                    '-map', '0:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-t', f'{dur:.2f}', dst], check=True)
    return os.path.basename(path)


def clip_names():
    """Every clip name (from the c_*.py scripts plus the three standalone ones), sorted."""
    import re
    here = os.path.dirname(os.path.abspath(__file__)); names = {'when_you_eat', 'carer_view', 'pep_logging'}
    for p in glob.glob(os.path.join(here, 'c_*.py')):
        m = re.search(r"run_clip\(\s*'([^']+)'", open(p, encoding='utf-8').read())
        if m: names.add(m.group(1))
    return sorted(names)


SHORT_CLIPS = ['statistics', 'photo_words', 'sleep', 'dup_check']


def track_for(clip):
    """30 Nov 2026 (Pete: every tune about the same exposure): clips in alphabetical order take the tracks in turn, so 50 clips over 11 tracks is 4 or 5 each.
    Use this index with add(..., track=track_for(clip)) when a clip is (re)mixed."""
    names = clip_names(); n = len(tracks()); base = {c: i % n for i, c in enumerate(names)}
    # Pete 30 Nov: the 30 s loop (8_*) only under the shortest clips. Swap with whichever clips would have had it, so every tune keeps its share.
    short = [c for c in SHORT_CLIPS if c in base][:4]
    loop = next((i for i, f in enumerate(tracks()) if 'background_loop' in os.path.basename(f)), 7)
    holders = [c for c in names if base[c] == loop and c not in short]
    for c, h in zip([c for c in short if base[c] != loop], holders):
        base[c], base[h] = loop, base[c]
    return base[clip]


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if len(a) < 2: sys.exit(__doc__)
    tr = int(sys.argv[sys.argv.index('--track') + 1]) if '--track' in sys.argv else None
    if tr is not None and str(tr) in a: a.remove(str(tr))
    print('music:', add(a[0], a[1], tr))
