// Household sharing on the licence Worker: node tests/worker/household_worker_test.mjs
import worker from '../../licence-worker.js';
import assert from 'node:assert/strict';
const store = new Map();
const env = { LICENCE_SECRET: 's'.repeat(40), ADMIN_SECRET: 'admin-secret-1234', LICENCE_KV: {
  async get(k) { return store.has(k) ? store.get(k) : null; }, async put(k, v) { store.set(k, v); }, async delete(k) { store.delete(k); } } };
const post = async (o, ip) => { const r = await worker.fetch(new Request('https://w.test/', { method: 'POST', headers: { 'CF-Connecting-IP': ip || '10.0.0.1' }, body: JSON.stringify(o) }), env); return { status: r.status, j: await r.json() }; };
const dev = 'device-aaaaaaaaaaaaaaaaaaaa', A = 'a'.repeat(40), B = 'b'.repeat(40), blobA = 'AAAAsealedfromphoneA0000', blobB = 'BBBBsealedfromphoneB0000', sealed = 'sealedhouseholdkey000000';
const key = (await post({ action: 'issue', admin: env.ADMIN_SECRET, tier: 'premium', max_devices: 5 })).j.key;
const token = (await post({ action: 'activate', key, device: dev })).j.token;
assert.equal((await post({ action: 'hh_create', auth: A, name: 'Alex', device: dev })).status, 403, 'no licence, no household');
assert.equal((await post({ action: 'hh_create', auth: 'short', token, device: dev })).status, 400);
const c = (await post({ action: 'hh_create', auth: A, name: 'Alex <b>', token, device: dev })).j; assert.equal(c.ok, true);
const { hid } = c, a = { hid, mid: c.mid, auth: A };
const inv = (await post({ action: 'hh_invite', ...a, sealed })).j; assert.equal(inv.ok, true); assert.match(inv.code, /^[A-Z2-9]{8}$/);
const j = await post({ action: 'hh_join', code: inv.code.toLowerCase(), auth: B, name: 'Sam' }); assert.equal(j.status, 200); assert.equal(j.j.sealed, sealed, 'free phone joins and gets the sealed key');
assert.equal((await post({ action: 'hh_join', code: inv.code, auth: B })).status, 404, 'an invite works once');
const b = { hid, mid: j.j.mid, auth: B };
assert.equal((await post({ action: 'hh_sync', ...a, auth: B })).status, 403, 'wrong secret');
await post({ action: 'hh_sync', ...a, blob: blobA });
let r = (await post({ action: 'hh_sync', ...b, blob: blobB })).j;
const pa = r.members.find(m => m.id === a.mid); assert.equal(pa.blob, blobA); assert.equal(pa.owner, true); assert.equal(pa.name, 'Alex  b'); assert.equal(r.members.find(m => m.me).blob, undefined, 'own copy is never sent back');
r = (await post({ action: 'hh_sync', ...b, seen: { [a.mid]: pa.rev } })).j; assert.equal(r.members.find(m => m.id === a.mid).blob, undefined, 'unchanged copy is not sent twice');
// only the owner removes others
assert.equal((await post({ action: 'hh_leave', ...b, target: a.mid })).status, 403);
// full at five
for (let i = 0; i < 3; i++) { const v = (await post({ action: 'hh_invite', ...a, sealed })).j; assert.equal((await post({ action: 'hh_join', code: v.code, auth: String(i).repeat(40) })).status, 200); }
assert.equal((await post({ action: 'hh_invite', ...a, sealed })).status, 409);
// removed phone is out, its copy gone
assert.equal((await post({ action: 'hh_leave', ...a, target: b.mid })).status, 200);
assert.equal((await post({ action: 'hh_sync', ...b })).status, 403);
assert.equal(store.has('hp:' + hid + ':' + b.mid), false);
// owner leaves: the next phone takes over
assert.equal((await post({ action: 'hh_leave', ...a })).status, 200);
assert.equal(JSON.parse(store.get('h:' + hid)).members.length, 3);
assert.equal(JSON.parse(store.get('h:' + hid)).owner, JSON.parse(store.get('h:' + hid)).members[0].id);
// wrong codes are limited
let last; for (let i = 0; i < 11; i++) last = await post({ action: 'hh_join', code: 'ZZZZZZZZ', auth: B }, '10.9.9.9'); assert.equal(last.status, 429);
console.log('household worker: all passed');
