// MaxedHealth link counter (18 Dec 2026). Counts clicks on links WE put in video comments and descriptions, so we can see which videos send people to the app.
// Nothing runs inside the app. Stores no IP address, no user agent, no cookie: only a count per tag per day.
// /app?v=<tag>  -> counts, then redirects to the free app.      /reg?v=<tag> -> counts, then redirects to the Tally register-interest form.
// /stats?key=<STATS_KEY secret> -> JSON totals per tag. Redirect targets are fixed below (no open redirect).
const TARGETS = { app: 'https://pete-maxhealth.github.io/maxhealth/', reg: 'https://tally.so/r/Dq2AQ5' };
const BOT = /bot|crawl|spider|preview|fetch|curl|wget|facebookexternalhit|slurp/i;
const day = () => new Date().toISOString().slice(0, 10);
export default {
	async fetch(req, env) {
		const u = new URL(req.url), p = u.pathname.replace(/\/+$/, '');
		if (p === '/stats') {
			if (!env.STATS_KEY || u.searchParams.get('key') !== env.STATS_KEY) return new Response('Not allowed', { status: 403 });
			const out = { total: {}, byDay: {} };
			let cursor;
			do {
				const r = await env.GO_KV.list({ prefix: 'c:', cursor, limit: 1000 });
				for (const k of r.keys) {
					const [, kind, tag, d] = k.name.split(':'), n = parseInt(await env.GO_KV.get(k.name), 10) || 0, key = kind + ':' + tag;
					out.total[key] = (out.total[key] || 0) + n;
					(out.byDay[d] = out.byDay[d] || {})[key] = n;
				}
				cursor = r.list_complete ? null : r.cursor;
			} while (cursor);
			return new Response(JSON.stringify(out, null, 1), { headers: { 'content-type': 'application/json' } });
		}
		const kind = p === '/app' ? 'app' : p === '/reg' ? 'reg' : null;
		if (!kind) return new Response('Not found', { status: 404 });
		const tag = (u.searchParams.get('v') || 'none').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 40) || 'none';
		if (!BOT.test(req.headers.get('user-agent') || '') && env.GO_KV) {
			try { const k = `c:${kind}:${tag}:${day()}`; const n = parseInt(await env.GO_KV.get(k), 10) || 0; await env.GO_KV.put(k, String(n + 1), { expirationTtl: 60 * 60 * 24 * 400 }); } catch (e) { /* never block the redirect */ }
		}
		return new Response(null, { status: 302, headers: { Location: TARGETS[kind], 'Cache-Control': 'no-store' } });
	}
};
