#!/usr/bin/env python3
"""Add phrases from a phone's "Copy list" (Settings > Max button > private list of what Max did not catch) to tests/voice/missed_cases.json.
Usage: python3 tools/max_missed.py add <file-or-->   (JSON list of strings, or one phrase per line)
The test p716 runs every phrase through Max and reports which are still missed and which now work. Nothing here is sent anywhere."""
import sys, json, os, datetime
P = os.path.join(os.path.dirname(__file__), '..', 'tests', 'voice', 'missed_cases.json')
def load():
    try: return json.load(open(P, encoding='utf-8'))
    except Exception: return []
def main():
    if len(sys.argv) < 3 or sys.argv[1] != 'add': print(__doc__); return 2
    raw = sys.stdin.read() if sys.argv[2] == '-' else open(sys.argv[2], encoding='utf-8').read()
    try: new = [str(x) for x in json.loads(raw)]
    except Exception: new = [l.strip() for l in raw.splitlines() if l.strip()]
    have = load(); seen = {x['phrase'].lower() for x in have}; add = 0
    for p in new:
        p = ' '.join(p.split())[:120]
        if p and p.lower() not in seen: have.append({'phrase': p, 'added': datetime.date.today().isoformat()}); seen.add(p.lower()); add += 1
    json.dump(have, open(P, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print(f'added {add}, total {len(have)}'); return 0
if __name__ == '__main__': sys.exit(main())
