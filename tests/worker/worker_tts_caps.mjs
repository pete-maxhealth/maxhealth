// Run with: node tests/worker/worker_tts_caps.mjs   (v3.10.1789: spoken-answer (/tts) caps. Licensed devices get ttsDailyLicence pieces a day, unlicensed ttsDailyFree, and ALL devices together ttsMonthly a month; the limits are adjustable; KV failure fails closed)
import fs from 'fs'; import os from 'os'; import path from 'path'; import crypto from 'crypto';
const tmp = path.join(os.tmpdir(), 'mh_worker_tts_test.mjs'); fs.copyFileSync(new URL('../../worker.js', import.meta.url), tmp);
const worker = (await import(tmp)).default;
let fails = 0; const bad = (m) => { fails++; console.log('FAIL', m); }; const ok = (c, m) => { if (!c) bad(m); };
const store = new Map(); let kvDown = false;
const KV = { get: async k => { if (kvDown) throw new Error('down'); return store.get(k) ?? null; }, put: async (k, v) => { if (kvDown) throw new Error('down'); store.set(k, v); } };
const SECRET = 's'.repeat(40), env = { RATE_LIMIT_KV: KV, GEMINI_API_KEY: 'g', LICENCE_SECRET: SECRET };
const b64u = b => Buffer.from(b).toString('base64url');
const token = (id) => { const p = b64u(JSON.stringify({ id, tier: 'premium' })); return p + '.' + crypto.createHmac('sha256', SECRET).update(p).digest('base64url'); };
let gemini = 0;
globalThis.fetch = async () => { gemini++; return new Response(JSON.stringify({ candidates: [{ content: { parts: [{ inlineData: { data: Buffer.from(new Uint8Array(480)).toString('base64') } }] } }] }), { status: 200 }); };
const dev = n => 'device_' + String(n).padStart(16, '0');
const tts = (d, lic) => worker.fetch(new Request('https://w.test/tts', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-MH-Device': d, ...(lic ? { 'X-MH-Licence': lic } : {}) }, body: JSON.stringify({ text: 'Hello there.' }) }), env);
const setLimits = async (limits) => (await worker.fetch(new Request('https://w.test/admin/limits', { method: 'POST', headers: { 'X-MH-Admin': 'a'.repeat(40) }, body: JSON.stringify({ action: 'set', limits }) }), { ...env, ADMIN_SECRET: 'a'.repeat(40) })).json();
const lic = token('lic1');
// 1: unlicensed device: 20 a day, then refused
let n = 0, last; for (let i = 0; i < 25; i++) { last = await tts(dev(1)); if (last.status === 200) n++; }
ok(n === 20 && last.status === 429, '1: unlicensed device should get 20 pieces then 429, got ' + n + ' / ' + last.status);
// 2: licensed device: 60 a day
n = 0; for (let i = 0; i < 65; i++) { last = await tts(dev(2), lic); if (last.status === 200) n++; }
ok(n === 60 && last.status === 429, '2: licensed device should get 60 pieces then 429, got ' + n + ' / ' + last.status);
// 3: a forged licence is treated as unlicensed
n = 0; for (let i = 0; i < 25; i++) { last = await tts(dev(3), lic.slice(0, -2) + 'xx'); if (last.status === 200) n++; }
ok(n === 20, '3: forged licence should count as unlicensed (20), got ' + n);
// 4: the global monthly ceiling stops every device, licensed or not, and says so
const mk = [...store.keys()].find(k => k.startsWith('tts:m:')); ok(!!mk, '4a: monthly counter missing');
store.set(mk, '2500'); gemini = 0;
let r = await tts(dev(4), lic); ok(r.status === 429 && gemini === 0, '4b: monthly ceiling should refuse without calling Gemini, got ' + r.status + ' gemini ' + gemini);
let j = await r.json(); ok(/paused until next month/.test(j.error.message), '4c: message ' + j.error.message);
// 5: limits adjustable without redeploying
let s = await setLimits({ ttsMonthly: 10000, ttsDailyFree: 2 }); ok(s.ok && s.limits.ttsMonthly === 10000, '5a: set limits ' + JSON.stringify(s));
n = 0; for (let i = 0; i < 5; i++) { last = await tts(dev(5)); if (last.status === 200) n++; } ok(n === 2, '5b: ttsDailyFree 2 expected, got ' + n);
r = await tts(dev(6), lic); ok(r.status === 200, '5c: licensed device works again after raising the monthly ceiling, got ' + r.status);
// 6: counters down: fail closed, no Gemini spend
kvDown = true; gemini = 0; r = await tts(dev(7), lic); ok(r.status === 503 && gemini === 0, '6: KV down should fail closed, got ' + r.status + ' gemini ' + gemini); kvDown = false;
// 7: device code still required
r = await worker.fetch(new Request('https://w.test/tts', { method: 'POST', body: '{"text":"x"}' }), env); ok(r.status === 403, '7: no device code should be 403, got ' + r.status);
console.log(fails ? fails + ' FAILED' : 'ALL PASS'); process.exit(fails ? 1 : 0);
