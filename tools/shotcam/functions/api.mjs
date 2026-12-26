import {getStore} from '@netlify/blobs';
import {handle} from '../lib/core.mjs';
export default async req => {
  const s = getStore({name: 'shotcam', consistency: 'strong'});
  return handle(req, {get: k => s.get(k, {type: 'json'}), set: (k, v) => s.setJSON(k, v),
    put: (k, v) => s.set(k, v), keys: async p => (await s.list({prefix: p})).blobs.map(b => b.key)});
};
