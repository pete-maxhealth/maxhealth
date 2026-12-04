#!/usr/bin/env python3
"""Save every entry of a Cloudflare KV namespace into a folder (keys, values, and the APK if it is stored there).
Works in Termux (python3 only, no extra packages). Only reads: nothing is changed in Cloudflare.

Easiest way (you only need the API token; permissions: Workers KV Storage Read, plus Account Settings Read if it will let you):
  export CF_API_TOKEN=...
  python3 export_cloudflare_kv.py list                      <- shows your account id and every KV namespace with its id and name
  python3 export_cloudflare_kv.py <namespace-id> <folder>   <- saves one namespace (account id is looked up for you)
If it cannot find the account id by itself, set it:  export CF_ACCOUNT_ID=...  (it is the 32 letters/digits after dash.cloudflare.com/ in the address bar)

Run it for the licence store (LICENCE_KV) and for RATE_LIMIT_KV (only 'cfg:limits' matters there; counters expire).
The output holds licence key HASHES and device records, plus the launcher APK: keep it private and offline."""
import os, sys, json, hashlib, urllib.request, urllib.parse, datetime

tok = os.environ.get('CF_API_TOKEN'); acct = os.environ.get('CF_ACCOUNT_ID')
if not tok or len(sys.argv) not in (2, 3): sys.exit(__doc__)

def call(url):
    req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + tok})
    with urllib.request.urlopen(req, timeout=120) as r: return r.read()

if not acct:
    try: accts = json.loads(call('https://api.cloudflare.com/client/v4/accounts')).get('result') or []
    except Exception as e: sys.exit('Could not look up the account id (' + str(e) + '). Set CF_ACCOUNT_ID yourself: it is in the address bar after dash.cloudflare.com/')
    if len(accts) != 1: sys.exit('Found %d accounts: %s. Set CF_ACCOUNT_ID to the right one.' % (len(accts), ', '.join(a['id'] + ' (' + a.get('name', '') + ')' for a in accts)))
    acct = accts[0]['id']; print('Account id found:', acct)

if sys.argv[1] == 'list':
    j = json.loads(call(f'https://api.cloudflare.com/client/v4/accounts/{acct}/storage/kv/namespaces?per_page=100'))
    if not j.get('success'): sys.exit('Cloudflare said no: ' + json.dumps(j.get('errors')))
    for n in j['result']: print(n['id'], ' ', n['title'])
    print('Account id:', acct); sys.exit(0)
if len(sys.argv) != 3: sys.exit(__doc__)
ns, out = sys.argv[1], sys.argv[2]
base = f'https://api.cloudflare.com/client/v4/accounts/{acct}/storage/kv/namespaces/{ns}'
os.makedirs(os.path.join(out, 'values'), exist_ok=True)

keys, cursor = [], ''
while True:
    j = json.loads(call(base + '/keys?limit=1000' + (('&cursor=' + urllib.parse.quote(cursor)) if cursor else '')))
    if not j.get('success'): sys.exit('Cloudflare said no: ' + json.dumps(j.get('errors')))
    keys += j['result']; cursor = (j.get('result_info') or {}).get('cursor') or ''
    if not cursor: break
print(len(keys), 'keys found')
index, bad = [], 0
for i, k in enumerate(keys):
    name = k['name']
    try:
        data = call(base + '/values/' + urllib.parse.quote(name, safe=''))
    except Exception as e:
        print('FAILED', name, e); bad += 1; continue
    fn = f'{i:05d}_' + hashlib.sha1(name.encode()).hexdigest()[:10]
    with open(os.path.join(out, 'values', fn), 'wb') as f: f.write(data)
    index.append({'key': name, 'file': 'values/' + fn, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'expiration': k.get('expiration'), 'metadata': k.get('metadata')})
json.dump({'namespace': ns, 'exported': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'entries': index}, open(os.path.join(out, 'index.json'), 'w'), indent=1)
print('saved', len(index), 'entries to', out, '| failures:', bad)
print('Restore: values go back with the dashboard, wrangler kv key put, or the licence Worker /admin/put/<name> for launcher:apk and launcher:version.')
sys.exit(1 if bad else 0)
