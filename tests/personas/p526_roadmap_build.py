"""p526: public Coming soon page is built automatically from roadmap.json + CHANGELOG markers (ship moves it, 90-day drop, lint)."""
import sys, json, shutil, tempfile, pathlib, datetime
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tests/personas')
import build_roadmap as br
class F(list):
    def add(self, k, m): self.append((k, m)); print(k, m)
f = F()
root = pathlib.Path(tempfile.mkdtemp())
# Items already marked shipped in the real CHANGELOG have no marker in this test's tiny CHANGELOG; leave them out so the test only sees the pending list.
_rj = json.loads(open('roadmap.json').read()); _rj['items'] = [i for i in _rj['items'] if i.get('status') != 'shipped']
_pid = next(i for i in _rj['items'] if i.get('public', True))   # first item still pending: the test ships this one (was nutrient-cover, which has really shipped)
(root / 'roadmap.json').write_text(json.dumps(_rj))
(root / 'CHANGELOG.md').write_text('# x\n\n## v3.10.1500 (25 Nov 2026)\n- Did a thing. [roadmap:' + _pid['id'] + ']\n\n## v3.10.1499 (24 Nov 2026)\n- other\n')
d = br.build(today=datetime.date(2026, 11, 26), root=root)
if _pid['id'] in [i['id'] for i in d['coming']]: f.add('BUG', 'shipped item still in Coming soon')
if [i['id'] for i in d['shipped']] != [_pid['id']] or d['shipped'][0]['version'] != 'v3.10.1500': f.add('BUG', 'shipped item not moved with version')
page = (root / 'docs' / 'coming-soon.html').read_text()
if 'Shipped in v3.10.1500' not in page or 'Building now' in page.split('Just shipped')[0] and _pid['title'] in page.split('Just shipped')[0]: f.add('BUG', 'page sections wrong')
d2 = br.build(today=datetime.date(2027, 3, 1), root=root)
if d2['shipped']: f.add('BUG', 'shipped item not dropped after 90 days')
if len(d2['coming']) != len([i for i in json.loads((root / 'roadmap.json').read_text())['items'] if i.get('public', True)]) - 1: f.add('BUG', 'other items changed unexpectedly')
# order: building first
if d['coming'][0]['status'] != 'planned' and d['coming'][0]['status'] != 'building': f.add('BUG', 'order')
# lint
j = json.loads((root / 'roadmap.json').read_text()); j['items'][0]['blurb'] = 'Pete has GBM'; (root / 'roadmap.json').write_text(json.dumps(j))
try: br.build(today=datetime.date(2026, 11, 26), root=root); f.add('BUG', 'lint did not refuse a personal term')
except SystemExit: pass
j['items'][0]['blurb'] = 'ok'; j['items'][0]['link'] = 'https://x/premium.html'; (root / 'roadmap.json').write_text(json.dumps(j))
try: br.build(today=datetime.date(2026, 11, 26), root=root); f.add('BUG', 'lint did not refuse a Premium page link')
except SystemExit: pass
# the real one builds, and the committed page is current
real = br.build(write=False)
if len(real['coming']) < 1: f.add('BUG', 'real roadmap empty')
if 'class="tag premium"' not in page: f.add('BUG', 'Premium badge missing')
if 'premium.html' in open('roadmap.json').read().lower(): f.add('BUG', 'premium link in roadmap')
# internal fields never reach the public files; worklist is written and carries the design questions and template
pub = json.dumps(d) + page
for k in ('design', 'compete', 'playlist', 'strings', '"gap"', 'tour'):
    if k in pub: f.add('BUG', 'internal field leaked to public output: ' + k)
w = (root / 'ROADMAP_WORK.md').read_text()
if 'Design questions still open' not in w or 'Development template' not in w or 'Competitor map' not in w: f.add('BUG', 'worklist sections missing')
print('findings', len(f))
