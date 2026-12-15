// Run with: node tests/worker/worker_stream.mjs   (v3.10.1783: the AI Worker streams a reply only when the app asks (stream:true, no web search); everything else is unchanged)
import fs from 'fs'; import os from 'os'; import path from 'path';
const tmp = path.join(os.tmpdir(), 'mh_worker_stream_test.mjs'); fs.copyFileSync(new URL('../../worker.js', import.meta.url), tmp);
const worker = (await import(tmp)).default;
let fails = 0; const bad = (m) => { fails++; console.log('FAIL', m); };
const env = { ANTHROPIC_API_KEY: 'k' };   // no KV: the allowance step is skipped, as in the other Worker tests that exercise the proxy path
let sent = null;
const sse = 'event: content_block_delta\ndata: {"type":"content_block_delta","delta":{"type":"text_delta","text":"Hel"}}\n\nevent: content_block_delta\ndata: {"type":"content_block_delta","delta":{"type":"text_delta","text":"lo"}}\n\n';
globalThis.fetch = async (url, init) => {
  sent = JSON.parse(init.body);
  if (sent.stream) return new Response(sse, { status: 200, headers: { 'Content-Type': 'text/event-stream' } });
  return new Response(JSON.stringify({ content: [{ type: 'text', text: 'Hello' }] }), { status: 200, headers: { 'Content-Type': 'application/json' } });
};
const post = (b) => worker.fetch(new Request('https://w.test/', { method: 'POST', headers: { 'Content-Type': 'application/json', 'CF-Connecting-IP': '8.8.8.8' }, body: JSON.stringify(b) }), env);
const msg = [{ role: 'user', content: 'hi' }];
let r = await post({ model: 'claude-sonnet-4-6', max_tokens: 100, messages: msg, stream: true });
if (r.status !== 200) bad('stream status ' + r.status);
else {
  if (!/event-stream/.test(r.headers.get('Content-Type') || '')) bad('stream content type ' + r.headers.get('Content-Type'));
  if (!sent.stream) bad('stream flag not forwarded to Anthropic');
  const txt = await r.text(); if (!txt.includes('"text":"Hel"') || !txt.includes('"text":"lo"')) bad('stream body not passed through: ' + txt.slice(0, 80));
}
r = await post({ model: 'claude-sonnet-4-6', max_tokens: 100, messages: msg });
if (sent.stream) bad('plain call was streamed');
const j = await r.json(); if (!j.content || j.content[0].text !== 'Hello') bad('plain call changed: ' + JSON.stringify(j));
r = await post({ model: 'claude-sonnet-4-6', max_tokens: 100, messages: msg, stream: true, tools: [{ type: 'web_search_20250305', name: 'web_search' }] });
if (sent.stream) bad('web search call was streamed');
await r.text();
console.log(fails ? fails + ' FAILED' : 'ALL PASS'); process.exit(fails ? 1 : 0);
