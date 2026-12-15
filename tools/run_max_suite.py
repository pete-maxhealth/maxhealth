#!/usr/bin/env python3
"""Max / Premium Max consolidation suite (created 10 Dec 2026). Runs the Max-related persona tests ONE AT A TIME (they share port 5757), logs PASS/FAIL per test and ends with DONE.
NOT started by anything automatic: Pete asks for it. Usage: python3 -u tools/run_max_suite.py <logfile> [timeout=240]
Add a test here when a new Max feature ships. The full sweep (tools/run_sweep_par.py) is separate."""
import subprocess, sys, os, time, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TESTS = ['p586_reachability_sweep', 'p111', 'p139', 'p190', 'p315', 'p348', 'p370', 'p388', 'p47', 'p164', 'p677', 'p680', 'p681', 'p682', 'p688', 'p689', 'p690', 'p692', 'p693', 'p694', 'p697', 'p699',
         'p701', 'p702', 'p703', 'p704', 'p705', 'p706', 'p707', 'p708', 'p709', 'p710', 'p711', 'p712', 'p713', 'p714', 'p715', 'p716', 'p717', 'p718', 'p719', 'p720', 'p721', 'p722', 'p723', 'p724', 'p725', 'p726', 'p727', 'p728', 'p666', 'p667', 'p668', 'p669', 'p687', 'p197', 'p136', 'p169', 'p327', 'p387', 'p107']
def main():
    log = open(sys.argv[1] if len(sys.argv) > 1 else 'max_suite.log', 'a'); to = int(sys.argv[2]) if len(sys.argv) > 2 else 240
    ps = subprocess.run("ps -eo pid,args | grep server.py | grep -v grep", shell=True, capture_output=True, text=True).stdout.strip()
    if ps: log.write('WARNING stray server.py running (kill by PID before trusting results):\n' + ps + '\n'); log.flush()
    bad = []
    for t in TESTS:
        fs = sorted(glob.glob(os.path.join(ROOT, 'tests', 'personas', t + '*.py')))
        if not fs: log.write(f'SKIP {t} (no file)\n'); log.flush(); continue
        t0 = time.time()
        try:
            r = subprocess.run([sys.executable, fs[0]], cwd=ROOT, capture_output=True, text=True, timeout=to); out = r.stdout + r.stderr
            ok = r.returncode == 0 and ('findings 0' in out or 'ALL PASS' in out or 'findings' not in out)
        except subprocess.TimeoutExpired: ok, out = False, 'TIMEOUT'
        log.write(f"{'PASS' if ok else 'FAIL'} {os.path.basename(fs[0])} {time.time() - t0:.0f}s\n")
        if not ok: bad.append(os.path.basename(fs[0])); log.write('\n'.join(l for l in out.splitlines() if 'BUG' in l or 'FAIL' in l or 'TIMEOUT' in l)[:1500] + '\n')
        log.flush()
    log.write(f'SUMMARY {len(TESTS) - len(bad)} ok, {len(bad)} failed: {bad}\nDONE\n'); log.flush()
if __name__ == '__main__': main()
