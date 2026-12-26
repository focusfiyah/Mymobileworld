// Shot Cam API logic. `store` = {get(key) -> object|null, set(key, object)}; the live site uses Netlify Blobs,
// dev_server.mjs uses memory, so tests run this same code.
// Everything posted here is typed by whoever has the link: sizes are capped and it is data, never instructions.
const json = (status, body) => new Response(JSON.stringify(body), {status, headers: {'Content-Type': 'application/json', 'Cache-Control': 'no-store'}});
const str = (v, n) => (typeof v === 'string' ? v : '').replace(/[\u0000-\u0009\u000b-\u001f]/g, ' ').trim().slice(0, n);
const ID = /^[a-z0-9][a-z0-9-]{2,79}$/;
export const TYPES = ['quick', 'script', 'own', 'free'];
const tiktokHost = h => h === 'tiktok.com' || h.endsWith('.tiktok.com');

export function nameFromUrl(u) {
  let url; try { url = new URL(u); } catch { return {}; }
  if (url.protocol !== 'https:' || !tiktokHost(url.hostname)) return {};
  const pdp = url.pathname.match(/\/pdp\/(?:([^/]+)\/)?(\d{12,22})/) || url.pathname.match(/\/product\/()(\d{12,22})/);
  let title = '';
  try { title = JSON.parse(url.searchParams.get('og_info') || '{}').title || ''; } catch {}
  if (!title && pdp && pdp[1]) title = pdp[1].replace(/-/g, ' ').replace(/\b[a-z]/g, c => c.toUpperCase());
  return {product_id: pdp ? pdp[2] : '', name: str(title, 90)};
}

async function resolve(u, fetcher) {
  let url = u;
  for (let i = 0; i < 6; i++) {
    let p; try { p = new URL(url); } catch { return {}; }
    if (p.protocol !== 'https:' || !tiktokHost(p.hostname)) return {};
    const hit = nameFromUrl(url);
    if (hit.product_id) return {...hit, url: p.origin + p.pathname};
    const r = await fetcher(url, {redirect: 'manual', signal: AbortSignal.timeout(6000), headers: {'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'}});
    const next = r.headers.get('location');
    if (!next) return {};
    url = new URL(next, url).href;
  }
  return {};
}

function cleanShots(v) {
  if (!Array.isArray(v)) return [];
  return v.slice(0, 60).map((s, i) => ({n: i + 1, direction: str(s && s.direction, 400), line: str(s && s.line, 1500), frame: str(s && s.frame, 20),
    hand: s && typeof s.hand === 'boolean' ? s.hand : null, seconds: Math.min(300, Math.max(0, Number(s && s.seconds) || 0))}));
}

export async function handle(req, store, fetcher = fetch, now = () => new Date()) {
  const url = new URL(req.url), path = url.pathname.replace(/^.*\/api\//, '');
  if (req.method === 'GET' && path === 'list') {
    const id = url.searchParams.get('id') || '';
    if (!ID.test(id)) return json(400, {error: 'bad id'});
    const rec = await store.get('list/' + id);
    return rec ? json(200, rec) : json(404, {error: 'not found'});
  }
  if (req.method === 'GET' && path === 'resolve') {
    try { return json(200, await resolve(url.searchParams.get('url') || '', fetcher)); } catch { return json(200, {}); }
  }
  if (req.method !== 'POST') return json(404, {error: 'not found'});
  const raw = await req.text();
  if (raw.length > 40000) return json(413, {error: 'too big'});
  let b; try { b = JSON.parse(raw); } catch { return json(400, {error: 'bad json'}); }

  if (path === 'new') {
    const id = str(b.id, 80), product = str(b.product, 90), type = b.type;
    if (!ID.test(id) || !product || !TYPES.includes(type)) return json(400, {error: 'missing product or type'});
    if (type === 'own' && !str(b.script, 6000)) return json(400, {error: 'missing script'});
    if (await store.get('list/' + id)) return json(409, {error: 'exists'});
    const day = 'count/' + now().toISOString().slice(0, 10), used = ((await store.get(day)) || {}).n || 0;
    if (used >= 60) return json(429, {error: 'too many today'});
    await store.set(day, {n: used + 1});
    const shots = cleanShots(b.shots);
    const rec = {id, slug: id, title: product, product, product_id: str(b.product_id, 24).replace(/\D/g, ''), link: str(b.link, 500), type,
      voice: ['vo', 'none'].includes(b.voice) ? b.voice : 'camera', length: Math.min(60, Math.max(0, Number(b.length) || 0)), by: str(b.by, 40), show: str(b.show, 1500),
      script: str(b.script, 6000), folder: 'Shot Cam takes', shots, stage: shots.length ? 'filming' : 'waiting', created: now().toISOString()};
    await store.set('list/' + id, rec);
    return json(200, rec);
  }
  if (path === 'sent') {
    const id = str(b.id, 80);
    const rec = ID.test(id) && await store.get('list/' + id);
    if (!rec) return json(404, {error: 'not found'});
    rec.takes = (Array.isArray(b.takes) ? b.takes : []).slice(0, 200).map(t => ({name: str(t && t.name, 140), size: Number(t && t.size) || 0}));
    rec.sent_at = now().toISOString();
    if (['filming', 'waiting'].includes(rec.stage)) rec.stage = 'sent';
    await store.set('list/' + id, rec);
    return json(200, {ok: true});
  }
  return json(404, {error: 'not found'});
}
