"""Persona 528: the phone's crontab and scripts are snapshotted, and put back if lost (never overwriting what exists)."""
import sys, os, tempfile; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
f = Findings()
tmp = tempfile.mkdtemp(); store = tmp + '/cron.txt'; home = tmp + '/home'; prefix = tmp + '/usr'; snap = tmp + '/snap'
for d in (home + '/.termux/boot', prefix + '/bin', tmp + '/bin'): os.makedirs(d)
open(tmp + '/bin/crontab', 'w').write('#!/bin/sh\nF="%s"\nif [ "$1" = "-l" ]; then [ -f "$F" ] && cat "$F" || exit 1; else cat > "$F"; fi\n' % store)
os.chmod(tmp + '/bin/crontab', 0o755); os.environ['PATH'] = tmp + '/bin:' + os.environ['PATH']
sys.path.insert(0, REPO); import server
cron = "* * * * * ~/mh_watchdog.sh\n5,35 * * * * ~/mh_autoupdate.sh\n0 4 * * * echo custom\n"
open(store, 'w').write(cron)
for p, t in ((home + '/mh_watchdog.sh', 'W'), (home + '/mh_autoupdate.sh', 'A'), (prefix + '/bin/mhstart', 'M'), (home + '/.termux/boot/start-crond.sh', 'B')):
    open(p, 'w').write(t)
saved = server.snapshot_system_config(snap, home, prefix)
for n in ('crontab.txt', 'mh_watchdog.sh', 'mh_autoupdate.sh', 'mhstart', 'boot_start-crond.sh', 'manifest.json'):
    if not os.path.exists(snap + '/' + n): f.add('BUG', f'snapshot missing {n}: {saved}')
# an empty crontab must not replace the good snapshot
open(store, 'w').write(''); server.snapshot_system_config(snap, home, prefix)
if open(snap + '/crontab.txt').read() != cron: f.add('BUG', 'empty crontab overwrote the snapshot')
# lose everything, restore
for p in (home + '/mh_watchdog.sh', prefix + '/bin/mhstart', home + '/.termux/boot/start-crond.sh'): os.remove(p)
open(home + '/mh_autoupdate.sh', 'w').write('KEEP')
done = server.restore_system_config(snap, home, prefix)
if open(store).read() != cron: f.add('BUG', 'custom crontab not restored: %r' % open(store).read())
if open(home + '/mh_watchdog.sh').read() != 'W' or not os.path.exists(prefix + '/bin/mhstart') or not os.path.exists(home + '/.termux/boot/start-crond.sh'):
    f.add('BUG', f'scripts not restored: {done}')
if open(home + '/mh_autoupdate.sh').read() != 'KEEP': f.add('BUG', 'existing file overwritten')
# existing crontab untouched
open(store, 'w').write('* * * * * ~/x\n'); server.restore_system_config(snap, home, prefix)
if open(store).read() != '* * * * * ~/x\n': f.add('BUG', 'existing crontab altered by restore')
print('findings', len(f)); sys.exit(1 if f else 0)
