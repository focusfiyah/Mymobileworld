// Pieces of a take: sizes, order, limits, and "sent" only when everything is here. Prints UPLOAD_TEST_OK.
import assert from 'node:assert'; import {handle, PART} from './lib/core.mjs';
const m = new Map(), store = {get: async k => m.get(k) || null, set: async (k, v) => void m.set(k, v), put: async (k, v) => void m.set(k, Buffer.from(v)), keys: async p => [...m.keys()].filter(k => k.startsWith(p))};
const call = async (p, body) => { const r = await handle(new Request('http://x/api/' + p, body === undefined ? {} : {method: 'POST', body}), store); return [r.status, await r.json()]; };
const id = 'pillow-1234-quick', name = id + ' S01 take1.mp4', size = PART * 2 + 777, all = Buffer.alloc(size, 7), q = (n, x = {}) => 'take?' + new URLSearchParams({id, name, size, part: n, ...x});
await call('new', JSON.stringify({id, product: 'Pillow', type: 'quick'}));
const sent = () => call('sent', JSON.stringify({id, takes: [{name, size}]}));
const piece = n => all.subarray(n * PART, (n + 1) * PART);
assert.equal((await call(q(0), piece(0)))[0], 200); assert.equal((await call(q(2), piece(2)))[0], 200);
assert.deepEqual((await sent()).map(x => x.missing || x), [409, [name]]);
assert.deepEqual((await call(q(0)))[1].parts, [0, 2]);
assert.equal((await call(q(1), piece(1).subarray(5)))[0], 400, 'cut-off piece accepted'); assert.equal((await call(q(1), piece(1)))[0], 200);
assert.equal((await sent())[0], 200); assert.equal(m.get('list/' + id).stage, 'sent');
for (const x of [{part: 3}, {part: -1}, {name: 'other S01 take1.mp4'}, {name: id + ' ../x.mp4'}, {name: id + ' S01 take1.mp4/..'}, {size: 0}, {size: 5e9}]) assert.equal((await call(q(0, x), piece(0)))[0], 400, JSON.stringify(x));
assert.equal((await call(q(0, {id: 'nope-1', name: 'nope-1 S01 take1.mp4'}), piece(0)))[0], 404);
const rec = m.get('list/' + id); for (const k of [...m.keys()]) if (k.startsWith('take/')) m.delete(k);
assert.equal((await sent())[0], 409); rec.filed = [name]; assert.equal((await sent())[0], 200, 'takes already in Drive count as here');
m.set('parts/' + new Date().toISOString().slice(0, 10), {n: 2000}); assert.equal((await call(q(0), piece(0)))[0], 429);
console.log('UPLOAD_TEST_OK');
