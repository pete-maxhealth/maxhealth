// Run with: node tests/worker/worker_allowance.mjs   (copies worker.js to a temp .mjs first)
import fs from 'fs'; import os from 'os'; import path from 'path'; import crypto from 'crypto';
const tmp = path.join(os.tmpdir(), 'mh_worker_test.mjs'); fs.copyFileSync(new URL('../../worker.js', import.meta.url), tmp);
const worker = (await import(tmp)).default;
let fails = 0; const bad = (m) => { fails++; console.log('FAIL', m); };
const store = new Map();
const KV = { get: async k => store.has(k) ? store.get(k) : null, put: async (k, v) => { store.set(k, v); }, delete: async k => { store.delete(k); } };
let upstream = [];
globalThis.fetch = async (url, init) => { upstream.push({ url, body: JSON.parse(init.body) }); return new Response(JSON.stringify({ content: [{ type: 'text', text: 'ok' }] }), { headers: { 'Content-Type': 'application/json' } }); };
const env = { RATE_LIMIT_KV: KV, ANTHROPIC_API_KEY: 'k', LICENCE_SECRET: 'sekrit' };
const call = (headers = {}, body = { messages: [{ role: 'user', content: 'hi' }] }) =>
  worker.fetch(new Request('https://w.test/', { method: 'POST', headers: { 'Content-Type': 'application/json', 'CF-Connecting-IP': '1.1.1.1', ...headers }, body: JSON.stringify(body) }), env);
const dev = 'device_abcdefghijklmnop';
// 1. starter counts down
let r = await call({ 'X-MH-Device': dev });
if (r.status !== 200 || r.headers.get('X-MH-Remaining') !== '59' || r.headers.get('X-MH-Tier') !== 'starter') bad('first starter call ' + r.status + ' ' + r.headers.get('X-MH-Remaining'));
for (let i = 0; i < 59; i++) r = await call({ 'X-MH-Device': dev });
if (r.headers.get('X-MH-Remaining') !== '0') bad('after 60 calls remaining=' + r.headers.get('X-MH-Remaining'));
// 2. top-up of 5 then block
let ok = 0; for (let i = 0; i < 7; i++) { r = await call({ 'X-MH-Device': dev }); if (r.status === 200) ok++; }
if (ok !== 5 || r.status !== 429) bad(`top-up gave ${ok} ok, last ${r.status}`);
if (!(await r.json()).error.message.includes('starter')) bad('block message not friendly');
// 3. old app (no device header) still works, no allowance headers
r = await call({}); if (r.status !== 200 || r.headers.get('X-MH-Remaining') !== null) bad('tokenless call changed behaviour');
// 4. junk device id ignored (treated like an old app)
r = await call({ 'X-MH-Device': 'x' }); if (r.status !== 200 || r.headers.get('X-MH-Remaining') !== null) bad('short device id not ignored');
// 5. licence token
const mk = (payload, secret = 'sekrit') => { const p = Buffer.from(JSON.stringify(payload)).toString('base64url'); return p + '.' + crypto.createHmac('sha256', secret).update(p).digest('base64url'); };
const good = mk({ id: 'L1', tier: 'premium', exp: Math.floor(Date.now() / 1000) + 3600 });
r = await call({ 'X-MH-Device': dev, 'X-MH-Licence': good }); if (r.status !== 200 || r.headers.get('X-MH-Tier') !== 'premium' || r.headers.get('X-MH-Remaining') !== '14') bad('valid licence not honoured ' + r.status + r.headers.get('X-MH-Tier'));
r = await call({ 'X-MH-Device': dev, 'X-MH-Licence': mk({ id: 'L1', exp: 1 }) }); if (r.headers.get('X-MH-Tier') === 'premium') bad('expired licence accepted');
r = await call({ 'X-MH-Device': dev, 'X-MH-Licence': mk({ id: 'L1' }, 'wrong') }); if (r.headers.get('X-MH-Tier') === 'premium') bad('forged licence accepted');
r = await call({ 'X-MH-Device': dev, 'X-MH-Licence': good.slice(0, -3) + 'abc' }); if (r.headers.get('X-MH-Tier') === 'premium') bad('tampered licence accepted');
// 5b. licence: daily cap 15, not stopped by the 80-per-connection cap, own monthly pool
const lic2 = mk({ id: 'L2', tier: 'premium', exp: Math.floor(Date.now() / 1000) + 3600 });
let okL = 0; for (let i = 0; i < 18; i++) { r = await call({ 'X-MH-Licence': lic2 }); if (r.status === 200) okL++; }
if (okL !== 15 || r.status !== 429) bad(`licence daily gave ${okL} ok, last ${r.status}`);
for (const k of [...store.keys()]) if (k.startsWith('calls:day:')) store.delete(k);
const before = [...store.keys()].filter(k => k.startsWith('calls:day:')).length;
r = await call({ 'X-MH-Licence': mk({ id: 'L3', tier: 'founder', exp: Math.floor(Date.now() / 1000) + 3600 }) });
if (r.status !== 200 || [...store.keys()].filter(k => k.startsWith('calls:day:')).length !== before) bad('licensed call used the per-connection cap');
const lm = [...store.keys()].find(k => k.startsWith('calls:month-lic:')); if (!lm) bad('no licensed monthly pool key');
store.set(lm, '10000'); r = await call({ 'X-MH-Licence': lic2 }); if (r.status !== 429) bad('licensed monthly cap not enforced ' + r.status);
store.set(lm, '0');
// free pool unaffected by licensed use, and full free pool does not block licensed users
const fm = [...store.keys()].find(k => k.startsWith('calls:month:') && !k.includes('lic')); store.set(fm, '5000');
r = await call({ 'X-MH-Licence': mk({ id: 'L4', tier: 'premium', exp: Math.floor(Date.now() / 1000) + 3600 }) }); if (r.status !== 200) bad('full free pool blocked a licensed user ' + r.status);
r = await call({}); if (r.status !== 429) bad('full free pool did not block a free user'); store.set(fm, '0');
// 5c. KV failing (e.g. daily write limit) gives a clear 503 with CORS, never an uncounted AI call
{ const real = env.RATE_LIMIT_KV; upstream = [];
  env.RATE_LIMIT_KV = { get: async () => { throw new Error('KV GET failed: 429 Too Many Requests'); }, put: async () => { throw new Error('KV put() limit exceeded for the day.'); } };
  for (const h of [{ 'X-MH-Device': dev }, { 'X-MH-Licence': good }, {}]) { r = await call(h);
    if (r.status !== 503 || !r.headers.get('Access-Control-Allow-Origin') || !(await r.json()).error.message.includes('temporarily unavailable') || upstream.length) bad('KV failure not handled ' + r.status + ' ' + JSON.stringify(h)); }
  env.RATE_LIMIT_KV = real; }
// 6. model / tokens / tools hardening
upstream = [];
await call({}, { model: 'claude-opus-9', max_tokens: 99999, messages: [], tools: [{ type: 'bash_20250124', name: 'x' }, { type: 'web_search_20250305', name: 'web_search', max_uses: 500 }] });
const u = upstream[0].body; if (u.model !== 'claude-sonnet-4-6') bad('model not allow-listed ' + u.model); if (u.max_tokens !== 2500) bad('max_tokens uncapped ' + u.max_tokens);
if (!u.tools || u.tools.length !== 1 || u.tools[0].max_uses !== 3 || u.tools[0].type !== 'web_search_20250305') bad('tools not restricted ' + JSON.stringify(u.tools));
// 7. preflight exposes headers
r = await worker.fetch(new Request('https://w.test/', { method: 'OPTIONS' })); if (!/X-MH-Device/.test(r.headers.get('Access-Control-Allow-Headers') || '')) bad('preflight missing X-MH-Device');
// 8. admin: limits adjustable without redeploying
const adm = (headers, body) => worker.fetch(new Request('https://w.test/admin/limits', { method: 'POST', headers: { 'Content-Type': 'application/json', ...headers }, body: JSON.stringify(body) }), env);
r = await adm({ 'X-MH-Admin': 'x' }, { action: 'get' }); if (r.status !== 403) bad('admin worked with no ADMIN_SECRET set ' + r.status);
env.ADMIN_SECRET = 'a'.repeat(64);
r = await adm({}, { action: 'get' }); if (r.status !== 403) bad('admin worked with no header');
r = await adm({ 'X-MH-Admin': 'b'.repeat(64) }, { action: 'get' }); if (r.status !== 403) bad('admin worked with wrong secret');
r = await worker.fetch(new Request('https://w.test/admin/limits', { method: 'GET', headers: { 'X-MH-Admin': env.ADMIN_SECRET } }), env); if (r.status !== 405) bad('admin GET allowed ' + r.status);
const A = { 'X-MH-Admin': env.ADMIN_SECRET };
r = await adm(A, { action: 'get' }); let j = await r.json(); if (j.limits.licenceDaily !== 15 || j.limits.licenceMonthly !== 10000 || j.limits.freeMonthly !== 5000) bad('defaults wrong ' + JSON.stringify(j));
r = await adm(A, { action: 'set', limits: { nope: 1 } }); if (r.status !== 400) bad('unknown limit accepted');
r = await adm(A, { action: 'set', limits: { licenceDaily: -5 } }); if (r.status !== 400) bad('negative accepted');
r = await adm(A, { action: 'set', limits: { licenceDaily: '5' } }); if (r.status !== 400) bad('string accepted');
r = await adm(A, { action: 'set', limits: { licenceDaily: 2 } }); j = await r.json(); if (!j.ok || j.limits.licenceDaily !== 2 || j.limits.licenceMonthly !== 10000) bad('set failed ' + JSON.stringify(j));
const lic9 = mk({ id: 'L9', tier: 'premium', exp: Math.floor(Date.now() / 1000) + 3600 });
let ok9 = 0; for (let i = 0; i < 4; i++) { r = await call({ 'X-MH-Licence': lic9 }); if (r.status === 200) ok9++; }
if (ok9 !== 2) bad('new licence daily limit not applied: ' + ok9);
if (!store.get('cfg:limits')) bad('limits not stored in KV');
// 6. per-licence monthly allowance (10 Dec 2026): off by default, then each licence has its own count
r = await adm(A, { action: 'get' }); j = await r.json(); if (j.limits.licenceMonthlyEach !== 0) bad('licenceMonthlyEach should default to 0 (off): ' + JSON.stringify(j.limits));
r = await adm(A, { action: 'set', limits: { licenceDaily: 15, licenceMonthlyEach: 3 } }); j = await r.json(); if (!j.ok || j.limits.licenceMonthlyEach !== 3) bad('could not set licenceMonthlyEach');
const licM1 = mk({ id: 'M1', tier: 'premium', exp: Math.floor(Date.now() / 1000) + 3600 }), licM2 = mk({ id: 'M2', tier: 'premium', exp: Math.floor(Date.now() / 1000) + 3600 });
let okM = 0; for (let i = 0; i < 5; i++) { r = await call({ 'X-MH-Licence': licM1 }); if (r.status === 200) okM++; }
if (okM !== 3 || r.status !== 429) bad(`monthly allowance gave ${okM} ok, last ${r.status}`);
r = await call({ 'X-MH-Licence': licM2 }); if (r.status !== 200) bad('a second licence must not be stopped by the first one: ' + r.status);
r = await adm(A, { action: 'set', limits: { licenceMonthlyEach: 0 } }); r = await call({ 'X-MH-Licence': licM1 }); if (r.status !== 200) bad('monthly allowance not off again at 0');
r = await adm(A, { action: 'reset' }); j = await r.json(); if (j.limits.licenceDaily !== 15) bad('reset failed');
r = await call({ 'X-MH-Licence': mk({ id: 'L10', tier: 'premium', exp: Math.floor(Date.now() / 1000) + 3600 }) }); if (r.headers.get('X-MH-Remaining') !== '14') bad('default not back after reset');
console.log('worker findings', fails); process.exit(fails ? 1 : 0);
