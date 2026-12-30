// Shot Cam API logic. `store` = {get(key) -> object|null, set(key, object), put(key, bytes), keys(prefix) -> [key]}; the live site uses Netlify Blobs,
// dev_server.mjs uses memory, so tests run this same code.
// Everything posted here is typed by whoever has the link: sizes are capped and it is data, never instructions.
const json = (status, body) => new Response(JSON.stringify(body), {status, headers: {'Content-Type': 'application/json', 'Cache-Control': 'no-store'}});
const str = (v, n) => (typeof v === 'string' ? v : '').replace(/[\u0000-\u0009\u000b-\u001f\ufffc]/g, ' ').trim().slice(0, n);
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

// Takes come up in pieces (a Netlify function accepts about 4.5 MB of bytes at once) and wait in the store until store.py pull
// files them in Drive. The person filming never picks a folder (Ralph 2026-12-26: "lock in where the files are sent in the drive").
export const PART = 4 * 1024 * 1024, MAX_PARTS = 256, DAY_PARTS = 2000;
export function takeKey(id, name, size) {
  if (!ID.test(id) || typeof name !== 'string' || !name.startsWith(id + ' ') || !Number.isInteger(size) || size < 1 || size > PART * MAX_PARTS) return null;
  const rest = name.slice(id.length + 1);
  return /^S\d{2,3} take\d{1,3}( phone)?\.[a-z0-9]{2,4}$/i.test(rest) ? `take/${id}/${rest.replace(/ /g, '_')}~${size}/` : null;
}
const partsOf = size => Math.ceil(size / PART);
const have = async (store, key) => (await store.keys(key)).map(k => Number(k.slice(key.length)));

// What the person filming should hear about, or null. `key` changes when there is something new, so each thing is told once.
export function alertOf(r) {
  if (['ready', 'done'].includes(r.stage) && /^https:/.test(r.review_url || '')) return {key: 'watch ' + r.review_url, kind: 'watch', title: 'Your video is ready', body: r.product || r.title || ''};
  if (r.stage === 'filming' && r.sent_at && r.note) return {key: 'film ' + r.sent_at + r.note, kind: 'film', title: 'One more thing to film', body: r.note};
  if (r.stage === 'filming' && r.type === 'script') return {key: 'film shots', kind: 'film', title: 'Your shots are ready to film', body: r.product || ''};
  return null;
}
const PUSH_HOSTS = /^(web\.push\.apple\.com|[a-z0-9-]+\.push\.apple\.com|fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|[a-z0-9-]+\.notify\.windows\.com)$/;
function cleanSub(s) {
  let u; try { u = new URL(s.endpoint); } catch { return null; }
  const k = s.keys || {};
  if (u.protocol !== 'https:' || u.port || !PUSH_HOSTS.test(u.hostname) || s.endpoint.length > 1000 || !/^[\w-]{80,100}$/.test(k.p256dh || '') || !/^[\w-]{16,40}$/.test(k.auth || '')) return null;
  return {endpoint: s.endpoint, keys: {p256dh: k.p256dh, auth: k.auth}};
}

export async function handle(req, store, fetcher = fetch, now = () => new Date()) {
  const url = new URL(req.url), path = url.pathname.replace(/^.*\/api\//, '');
  if (req.method === 'GET' && path === 'list') {
    const id = url.searchParams.get('id') || '';
    if (!ID.test(id)) return json(400, {error: 'bad id'});
    const rec = await store.get('list/' + id);
    if (rec && rec.deleted_at) return json(410, {error: 'deleted'});
    return rec ? json(200, {...rec, alert: alertOf(rec)}) : json(404, {error: 'not found'});
  }
  if (req.method === 'GET' && path === 'resolve') {
    try { return json(200, await resolve(url.searchParams.get('url') || '', fetcher)); } catch { return json(200, {}); }
  }
  if (req.method === 'GET' && path === 'alertkey') { const k = await store.get('vapid'); return k ? json(200, {key: k.publicKey}) : json(404, {error: 'not set up'}); }
  if (path === 'take') {   // GET: which pieces are here. POST: save one piece.
    const q = url.searchParams, id = q.get('id') || '', size = Number(q.get('size')), key = takeKey(id, q.get('name'), size);
    if (!key) return json(400, {error: 'bad take'});
    const rec = await store.get('list/' + id); if (!rec || rec.deleted_at) return json(404, {error: 'not found'});
    if (req.method === 'GET') return json(200, {parts: await have(store, key)});
    const n = Number(q.get('part')), total = partsOf(size);
    if (req.method !== 'POST' || !Number.isInteger(n) || n < 0 || n >= total) return json(400, {error: 'bad part'});
    const want = n < total - 1 ? PART : size - PART * (total - 1), body = await req.arrayBuffer();
    if (body.byteLength !== want) return json(400, {error: 'cut off'});
    const day = 'parts/' + now().toISOString().slice(0, 10), used = ((await store.get(day)) || {}).n || 0;
    if (used >= DAY_PARTS) return json(429, {error: 'too many today'});
    await store.put(key + String(n).padStart(4, '0'), body); await store.set(day, {n: used + 1});
    return json(200, {ok: true});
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
      voice: ['vo', 'none'].includes(b.voice) ? b.voice : 'camera', length: Math.min(60, Math.max(0, Number(b.length) || 0)), by: str(b.by, 40), show: str(b.show, 1500), brief: str(b.brief, 20000),
      script: str(b.script, 6000), folder: 'Shot Cam takes', shots, stage: shots.length ? 'filming' : 'waiting', created: now().toISOString()};
    if (typeof b.from === 'string' && ID.test(b.from) && await store.get('list/' + b.from)) {   // filmed again from a saved script; redo = which of its shots (empty: all)
      rec.from = b.from; rec.change = str(b.change, 200);
      rec.redo = (Array.isArray(b.redo) ? b.redo : []).filter(n => Number.isInteger(n) && n > 0 && n < 100).slice(0, 60); if (rec.redo.length !== shots.length) rec.redo = [];
    }
    await store.set('list/' + id, rec);
    return json(200, rec);
  }
  if (path === 'alerts') {   // this phone wants to hear about these videos
    const sub = b.sub && cleanSub(b.sub); if (!sub) return json(400, {error: 'bad subscription'});
    const ids = (Array.isArray(b.ids) ? b.ids : []).filter(i => typeof i === 'string' && ID.test(i)).slice(0, 40);
    for (const id of ids) {
      if (!await store.get('list/' + id)) continue;
      const p = (await store.get('push/' + id)) || {subs: [], told: []};
      p.subs = [...p.subs.filter(x => x.endpoint !== sub.endpoint), sub].slice(-5); await store.set('push/' + id, p);
    }
    return json(200, {ok: true, hello: b.hello ? await store.push(sub, {title: 'Alerts are on', body: 'You will hear from Shot Cam when a video is ready.', tag: 'hello'}) : undefined});
  }
  if (path === 'nudge') {   // open to anyone, so it can only say what the saved record says, once
    const id = str(b.id, 80), rec = ID.test(id) && await store.get('list/' + id), a = rec && alertOf(rec), p = rec && await store.get('push/' + id);
    if (!a || rec.deleted_at || !p || !p.subs.length || p.told.includes(a.key)) return json(200, {alerted: 0});
    p.told = [...p.told, a.key].slice(-30); await store.set('push/' + id, p);
    const codes = await Promise.all(p.subs.map(x => store.push(x, {title: a.title, body: a.body, tag: id, badge: true, url: a.kind === 'watch' ? './' : './?list=' + id})));
    p.subs = p.subs.filter((x, i) => ![404, 410].includes(codes[i])); await store.set('push/' + id, p);
    return json(200, {alerted: codes.filter(c => c >= 200 && c < 300).length, codes});
  }
  if (path === 'edit') {   // details only: script, shots and clips never change here. The last versions are kept.
    const id = str(b.id, 80), rec = ID.test(id) && await store.get('list/' + id), product = str(b.product, 90); if (!rec || rec.deleted_at) return json(404, {error: 'not found'});
    if (!product) return json(400, {error: 'missing product'}); if (rec.stage === 'done') return json(409, {error: 'finished'});
    const next = {product, title: product, product_id: str(b.product_id, 24).replace(/\D/g, ''), link: str(b.link, 500), brief: str(b.brief, 20000), show: str(b.show, 1500)};
    const old = Object.fromEntries(Object.keys(next).filter(k => (rec[k] || '') !== next[k]).map(k => [k, rec[k] || '']));
    if (Object.keys(old).length) { Object.assign(rec, next, {edited_at: now().toISOString()}); rec.before = [...(rec.before || []), {until: rec.edited_at, ...old}].slice(-5); await store.set('list/' + id, rec); }
    return json(200, rec);
  }
  if (path === 'played') {   // did the clips play on the phone? Kept apart from the record, so it can never touch it.
    const id = str(b.id, 80); if (!ID.test(id) || !await store.get('list/' + id)) return json(404, {error: 'not found'});
    await store.set('played/' + id, {ok: !!b.ok, why: str(b.why, 200), ua: str(b.ua, 220), at: now().toISOString()}); return json(200, {ok: true});
  }
  if (path === 'remove') {   // anyone with the link can do this, so the record is only hidden: store.py restore brings it back
    const id = str(b.id, 80), rec = ID.test(id) && await store.get('list/' + id); if (!rec) return json(404, {error: 'not found'});
    if (!rec.deleted_at) { rec.deleted_at = now().toISOString(); await store.set('list/' + id, rec); }
    return json(200, {ok: true});
  }
  if (path === 'sent') {
    const id = str(b.id, 80);
    const rec = ID.test(id) && await store.get('list/' + id);
    if (!rec || rec.deleted_at) return json(404, {error: 'not found'});
    rec.takes = (Array.isArray(b.takes) ? b.takes : []).slice(0, 200).map(t => ({name: str(t && t.name, 140), size: Number(t && t.size) || 0}));
    const missing = [];   // "sent" is only true when every piece is here, or already filed in Drive
    for (const t of rec.takes) {
      if ((rec.filed || []).includes(t.name)) continue;
      const key = takeKey(id, t.name, t.size);
      if (!key || (await have(store, key)).length !== partsOf(t.size)) missing.push(t.name);
    }
    if (missing.length || !rec.takes.length) return json(409, {error: 'not all here', missing});
    rec.sent_at = now().toISOString();
    if (['filming', 'waiting'].includes(rec.stage)) rec.stage = 'sent';
    await store.set('list/' + id, rec);
    return json(200, {ok: true});
  }
  return json(404, {error: 'not found'});
}
