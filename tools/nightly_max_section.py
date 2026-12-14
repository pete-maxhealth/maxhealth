#!/usr/bin/env python3
"""Max section for the nightly digest. Usage: python3 tools/nightly_max_section.py <sweep.log>
Counts PASS/FAIL for the Max tests listed in tools/run_max_suite.py from the nightly sweep log, then runs p716 once (serially, after the sweep has ended) and
prints how many phrases people reported as missed are still missed and which now work. Prints plain text for NIGHTLY_DIGEST.md under 'Max'."""
import re, sys, os, subprocess, importlib.util
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
spec = importlib.util.spec_from_file_location('rms', os.path.join(ROOT, 'tools', 'run_max_suite.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
res = {}
for l in open(sys.argv[1], encoding='utf-8', errors='replace') if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else []:
    g = re.match(r'^(PASS|FAIL)\s+(\S+)', l.strip())
    if g: res[g.group(2).replace('.py', '')] = g.group(1)
mine = {t: next((v for k, v in res.items() if k == t or k.startswith(t + '_')), None) for t in m.TESTS}
ran = {t: v for t, v in mine.items() if v}; fails = sorted(t for t, v in ran.items() if v == 'FAIL')
print(f'Max tests in the sweep: {len(ran) - len(fails)} of {len(ran)} passed' + (f'; failed: {", ".join(fails)}' if fails else '') + (f'; not in the log: {len(mine) - len(ran)}' if len(mine) != len(ran) else ''))
r = subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'tests', 'personas', 'p716_max_missed_list.py')], cwd=ROOT, capture_output=True, text=True, timeout=240)
info = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith('INFO') or l.startswith('  still missed') or l.startswith('  now works')]
print('Phrases people reported Max missed: ' + (info[0].replace('INFO missed_cases: ', '') if info else 'could not run p716'))
for l in info[1:]: print(l)
print('p716 itself: ' + ('ok' if r.returncode == 0 else 'FAILED, see tests/personas/p716_max_missed_list.py'))
