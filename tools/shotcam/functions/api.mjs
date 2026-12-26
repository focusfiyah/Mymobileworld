import {getStore} from '@netlify/blobs';
import {handle} from '../lib/core.mjs';
import {pusher} from '../lib/push.mjs';
export default async req => {
  const s = getStore({name: 'shotcam', consistency: 'strong'});
  return handle(req, {get: k => s.get(k, {type: 'json'}), set: (k, v) => s.setJSON(k, v),
    put: (k, v) => s.set(k, v), keys: async p => (await s.list({prefix: p})).blobs.map(b => b.key),
    push: async (sub, d) => pusher(await s.get('vapid', {type: 'json'}))(sub, d)});
};
