"""Persona 545: tools/offline_backup.sh builds one offline archive (v3.10.1493 era tool). Covers: crontab, scripts, mhstart, boot scripts, data tables and the app tree are all inside; a git bundle of the app clones; SHA256SUMS matches; data/archive is left out unless asked; --encrypt round-trips with the passphrase and not without it; a missing piece is named in the output, not silently skipped. NOT covered: the real phone."""
import sys, os, subprocess, tempfile, tarfile, shutil, glob
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
tmp = tempfile.mkdtemp(); root = tmp + '/maxhealth'; home = tmp + '/home'; prefix = tmp + '/usr'; out = tmp + '/out'; store = tmp + '/cron.txt'
app = root + '/app/maxhealth'
for d in (app, root + '/data/tables', root + '/data/archive', root + '/data/backup', root + '/data/inbox', home + '/.termux/boot', prefix + '/bin', tmp + '/bin'): os.makedirs(d)
open(app + '/maxhealth.html', 'w').write('const APP_VERSION = "3.10.9999";\n')
open(root + '/data/tables/master.csv', 'w').write('date|kcal\n2026-11-22|1800\n')
open(root + '/data/archive/old.zip', 'w').write('x' * 100)
for p, t in ((home + '/mh_watchdog.sh', 'W'), (home + '/mh_autoupdate.sh', 'A'), (prefix + '/bin/mhstart', 'M'), (home + '/.termux/boot/start-crond.sh', 'B')): open(p, 'w').write(t)
open(tmp + '/bin/crontab', 'w').write('#!/bin/sh\nF="%s"\nif [ "$1" = "-l" ]; then [ -f "$F" ] && cat "$F" || exit 1; else cat > "$F"; fi\n' % store); os.chmod(tmp + '/bin/crontab', 0o755)
cron = "* * * * * ~/mh_watchdog.sh\n*/30 * * * * ~/mh_autoupdate.sh\n"; open(store, 'w').write(cron)
env = dict(os.environ, PATH=tmp + '/bin:' + os.environ['PATH'], MH_ROOT=root, MH_HOME=home, MH_PREFIX=prefix, MH_OUT=out, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t')
subprocess.run(['git', 'init', '-q', app], check=True); subprocess.run(['git', '-C', app, 'add', '.'], check=True); subprocess.run(['git', '-C', app, 'commit', '-qm', 'x'], check=True)
script = REPO + '/tools/offline_backup.sh'
def run(*a, **kw):
    return subprocess.run(['bash', script, *a], env=dict(env, **kw), capture_output=True, text=True)
r = run(); chk(r.returncode == 0, 'run failed: ' + r.stderr[:300] + r.stdout[:300])
files = glob.glob(out + '/maxhealth_offline_*.tar.gz'); chk(len(files) == 1, 'one archive expected: %s' % files)
if files:
    ex = tmp + '/ex'; os.makedirs(ex)
    with tarfile.open(files[0]) as t: names = t.getnames(); t.extractall(ex)
    top = os.listdir(ex)[0]; b = lambda p: os.path.join(ex, top, p)
    chk(open(b('system/crontab.txt')).read() == cron, 'crontab not saved')
    for p in ('system/mh_watchdog.sh', 'system/mh_autoupdate.sh', 'system/mhstart', 'system/boot/start-crond.sh', 'root/data/tables/master.csv', 'root/app/maxhealth/maxhealth.html', 'MANIFEST.txt', 'RESTORE.txt', 'app.bundle', 'SHA256SUMS.txt'):
        chk(os.path.exists(b(p)), 'missing in archive: ' + p)
    chk(not os.path.exists(b('root/data/archive/old.zip')), 'data/archive should be left out by default')
    chk('3.10.9999' in open(b('MANIFEST.txt')).read(), 'version missing from manifest')
    chk(subprocess.run('sha256sum -c ' + top + '/SHA256SUMS.txt', shell=True, cwd=ex, capture_output=True).returncode == 0, 'checksums do not match')
    cl = subprocess.run(['git', 'clone', '-q', b('app.bundle'), tmp + '/clone'], capture_output=True)
    chk(cl.returncode == 0 and os.path.exists(tmp + '/clone/maxhealth.html'), 'bundle does not clone')
    chk('none' in r.stdout.split('not saved:')[-1][:20], 'unexpected missing list: ' + r.stdout)
# with archive
shutil.rmtree(out); r = run('--with-archive'); fl = glob.glob(out + '/*.tar.gz')
with tarfile.open(fl[0]) as t: chk(any(n.endswith('data/archive/old.zip') for n in t.getnames()), '--with-archive did not include it')
# encrypted
shutil.rmtree(out); r = run('--encrypt', MH_PASS='s3cret'); fl = glob.glob(out + '/*.enc'); chk(len(fl) == 1 and not glob.glob(out + '/*.tar.gz'), 'encrypted file expected alone: ' + r.stderr[:200])
if fl:
    good = subprocess.run(['openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-pass', 'pass:s3cret', '-in', fl[0]], capture_output=True)
    bad = subprocess.run(['openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-pass', 'pass:wrong', '-in', fl[0]], capture_output=True)
    chk(good.returncode == 0 and good.stdout[:2] == b'\x1f\x8b', 'right passphrase should give a gzip stream')
    chk(bad.returncode != 0 or bad.stdout[:2] != b'\x1f\x8b', 'wrong passphrase must not decrypt')
# missing pieces are named
os.remove(home + '/mh_watchdog.sh'); os.remove(store); shutil.rmtree(out); r = run()
chk(r.returncode == 0 and 'mh_watchdog.sh' in r.stdout and 'crontab' in r.stdout, 'missing pieces not named: ' + r.stdout)
print('findings', len(f)); sys.exit(1 if f else 0)
