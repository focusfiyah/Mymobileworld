// Local Shot Cam: the real page and API code with an in-memory store. Prints its port. Usage: node dev_server.mjs [port]
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
import {handle} from './lib/core.mjs'; import {newKeys} from './lib/push.mjs';
const root = path.join(import.meta.dirname, 'site'), mem = new Map();
const store = {get: async k => mem.has(k) ? JSON.parse(mem.get(k)) : null, set: async (k, v) => void mem.set(k, JSON.stringify(v)),
  put: async (k, v) => void mem.set(k, Buffer.from(v)), keys: async p => [...mem.keys()].filter(k => k.startsWith(p)),
  push: async (sub, d) => { pushed.push({to: sub.endpoint, ...d}); return /gone/.test(sub.endpoint) ? 410 : 201; }};
const pushed = []; mem.set('vapid', JSON.stringify(newKeys()));
let drop = 0;   // tests: refuse the next N pieces, like a bad signal
// Stand-in for TikTok's short-link redirect, so tests need no network.
const fakeFetch = async u => new Response(null, {status: 302, headers: /\/t\/PRODUCT/.test(u) ? {location: 'https://www.tiktok.com/view/product/1732738096900706344?og_info=' + encodeURIComponent('{"title":"Plush Heart Pillow"}')} : {}});
const TYPES = {'.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.js': 'text/javascript'};
http.createServer(async (q, r) => {
  const u = new URL(q.url, 'http://x');
  if (u.pathname === '/__set') { let b = ''; for await (const c of q) b += c; const {key, value} = JSON.parse(b); await store.set(key, value); return r.end('ok'); }
  if (u.pathname === '/__pushed') return r.end(JSON.stringify(pushed));
  if (u.pathname === '/__drop') { drop = Number(u.searchParams.get('n')); return r.end('ok'); }
  if (u.pathname === '/__bytes') { return r.end(Buffer.concat([...mem.keys()].filter(k => k.startsWith(u.searchParams.get('p'))).sort().map(k => mem.get(k)))); }
  if (u.pathname.startsWith('/api/')) {
    const all = []; for await (const c of q) all.push(c); const b = Buffer.concat(all);
    if (drop > 0 && q.method === 'POST' && u.pathname === '/api/take') { drop--; r.writeHead(503); return r.end(); }
    const res = await handle(new Request('http://x' + q.url, {method: q.method, body: q.method === 'POST' ? b : undefined}), store, fakeFetch);
    r.writeHead(res.status, Object.fromEntries(res.headers)); return r.end(await res.text());
  }
  const f = path.normalize(path.join(root, u.pathname === '/' ? 'index.html' : u.pathname));
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, {'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream'}); fs.createReadStream(f).pipe(r);
}).listen(Number(process.argv[2]) || 0, '127.0.0.1', function () { console.log(this.address().port); });
