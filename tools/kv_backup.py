#!/usr/bin/env python3
"""Copy every Cloudflare KV store (names, keys, values) into a dated folder. Read only: it changes nothing in Cloudflare.

Usage:  python tools/kv_backup.py ACCOUNT_ID
You are asked for an API token (Account > Workers KV Storage > Read). It is typed hidden and never saved.
The output can hold licence keys, so it goes OUTSIDE the project folder and must never be committed."""
import base64, datetime, getpass, json, os, sys, urllib.parse, urllib.request

API = os.environ.get('MH_CF_API', 'https://api.cloudflare.com/client/v4')
OUT = os.environ.get('MH_KV_OUT', '/storage/emulated/0/maxhealth/kv_export')

def get(path, token, raw=False):
    req = urllib.request.Request(API + path, headers={'Authorization': 'Bearer ' + token})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
    return body if raw else json.loads(body)

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    acc = sys.argv[1]
    token = getpass.getpass('Paste the API token (nothing will show), then press Enter: ').strip()
    base = '/accounts/%s/storage/kv/namespaces' % acc
    spaces, page = [], 1
    while True:
        r = get(base + '?per_page=100&page=%d' % page, token)
        spaces += r['result']
        if page >= (r.get('result_info') or {}).get('total_pages', 1):
            break
        page += 1
    folder = os.path.join(OUT, datetime.datetime.now().strftime('%Y-%m-%d_%H%M'))
    os.makedirs(folder, exist_ok=True)
    failed = 0
    for ns in spaces:
        keys, cursor = [], ''
        while True:
            r = get('%s/%s/keys?limit=1000&cursor=%s' % (base, ns['id'], urllib.parse.quote(cursor)), token)
            keys += r['result']
            cursor = (r.get('result_info') or {}).get('cursor') or ''
            if not cursor:
                break
        rows = []
        for k in keys:
            try:
                v = get('%s/%s/values/%s' % (base, ns['id'], urllib.parse.quote(k['name'], safe='')), token, raw=True)
                rows.append(dict(k, value_base64=base64.b64encode(v).decode('ascii')))
            except Exception as e:
                failed += 1
                print('  could not read one key: %s' % type(e).__name__)
        with open(os.path.join(folder, ns['title'].replace('/', '_') + '.json'), 'w', encoding='utf-8') as f:
            json.dump({'title': ns['title'], 'id': ns['id'], 'keys': rows}, f, indent=1)
        print('%s: %d of %d keys saved' % (ns['title'], len(rows), len(keys)))
    print('%d stores, %d failures. Saved in %s' % (len(spaces), failed, folder))
    sys.exit(1 if failed else 0)

if __name__ == '__main__':
    main()
