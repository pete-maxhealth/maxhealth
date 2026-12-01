"""Persona 606: a FIT workout file imports with NO pip install on the device (fitdecode ships in lib/py).
Builds a small synthetic FIT file (invented run: 30 minutes, 3 km, heart rate 90 to 119), then reads it with a Python that has no site-packages
(python -I -S), so only the bundled copy can be used; checks start/end, distance and heart rate come out, and a non-FIT file still returns nothing."""
import sys, os, subprocess, tempfile, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
import struct, datetime
def crc(data, c=0):
    tbl=[0x0000,0xCC01,0xD801,0x1400,0xF001,0x3C00,0x2800,0xE401,0xA001,0x6C00,0x7800,0xB401,0x5000,0x9C01,0x8801,0x4400]
    for b in data:
        t=tbl[c&0xF]; c=(c>>4)&0x0FFF; c=c^t^tbl[b&0xF]
        t=tbl[c&0xF]; c=(c>>4)&0x0FFF; c=c^t^tbl[(b>>4)&0xF]
    return c
E=int((datetime.datetime(2026,11,26,9,0,tzinfo=datetime.timezone.utc)-datetime.datetime(1989,12,31,tzinfo=datetime.timezone.utc)).total_seconds())
def defn(local,num,fields):
    return bytes([0x40|local,0,0])+struct.pack('<HB',num,len(fields))+b''.join(struct.pack('BBB',n,sz,bt) for n,sz,bt in fields)
body=b''
body+=defn(0,20,[(253,4,0x86),(3,1,0x02)])
for i in range(30):
    body+=bytes([0])+struct.pack('<IB',E+i*60,90+i)
body+=defn(1,18,[(253,4,0x86),(2,4,0x86),(8,4,0x86),(9,4,0x86),(5,1,0x00),(16,1,0x02),(17,1,0x02)])
body+=bytes([1])+struct.pack('<IIIIBBB',E+1800,E,1800000,300000,1,90,119)
hdr=struct.pack('<BBHI4s',14,0x20,2132,len(body),b'.FIT'); hdr+=struct.pack('<H',crc(hdr))
data=hdr+body; data+=struct.pack('<H',crc(data[0:0]+body,0) if False else crc(data))

tmp = tempfile.mkdtemp(prefix='p606_')
fit = os.path.join(tmp, 'run.fit'); open(fit, 'wb').write(data)
junk = os.path.join(tmp, 'notes.fit'); open(junk, 'w').write('this is not a workout')
code = "import sys, json; sys.path.insert(0, %r); import exercise_sessions as e; r = e.parse_file(sys.argv[1]); print(json.dumps(r and {k: r.get(k) for k in ('id', 'start', 'end', 'distance_m', 'hr_avg', 'hr_max', 'type')}))" % ROOT
def run(f): return json.loads(subprocess.run([sys.executable, '-I', '-S', '-c', code, f], capture_output=True, text=True, cwd=ROOT).stdout.strip() or 'null')
r = run(fit)
check('FIT reads with no installed fitdecode', bool(r), r)
if r:
    check('start and end', r['start'] == '2026-11-26T09:00:00Z' and r['end'] == '2026-11-26T09:29:00Z', r)
    check('distance 3 km and heart rate 90 to 119', r['distance_m'] == 3000 and r['hr_max'] == 119, r)
check('a file that is not a workout returns nothing', run(junk) is None)
check('licence file is bundled', os.path.exists(os.path.join(ROOT, 'lib', 'py', 'fitdecode', 'LICENSE.txt')))
print('RESULT', 'FAIL ' + ', '.join(bad) if bad else 'PASS')
sys.exit(1 if bad else 0)
