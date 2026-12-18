#!/usr/bin/env python3
"""Writes one ready-to-paste post per target in targets.csv, with counted links.
Does NOT post anything. Pete reads each post and pastes it himself where the site's rules allow it.
Usage: python3 tools/outreach/make_posts.py [videos.csv]   (videos.csv: group,title,url ; optional)"""
import csv, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
GO = 'https://maxhealth-go.bogginsuk.workers.dev'
tpl = open(os.path.join(here, 'post_template.txt')).read()
vids = {}
vp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'videos.csv')
if os.path.exists(vp):
    for r in csv.DictReader(open(vp)): vids.setdefault(r['group'], []).append(r)
out = []
for t in csv.DictReader(open(os.path.join(here, 'targets.csv'))):
    tag = re.sub(r'[^a-z0-9]+', '-', (t['group'] + '-' + t['site'] + '-' + t['where']).lower()).strip('-')[:40]
    v = vids.get(t['group'], []) + vids.get('general', [])
    vl = 'Short clips: ' + ' | '.join(f"{x['title']} {x['url']}" for x in v[:2]) if v else ''
    body = tpl.format(video_line=vl, app_link=f'{GO}/app?v={tag}', reg_link=f'{GO}/reg?v={tag}')
    out.append(f"=== {t['site']} / {t['where']}  [{t['group']}]  rules checked: {t['rules_checked']}\n{t['url']}\n{t['notes']}\n\n{body}\n")
open(os.path.join(here, 'posts_out.txt'), 'w').write('\n'.join(out))
print(len(out), 'posts written to tools/outreach/posts_out.txt')
