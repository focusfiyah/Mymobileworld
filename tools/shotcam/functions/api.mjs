import {getStore} from '@netlify/blobs';
import {handle} from '../lib/core.mjs';
export default async req => {
  const s = getStore({name: 'shotcam', consistency: 'strong'});
  return handle(req, {get: k => s.get(k, {type: 'json'}), set: (k, v) => s.setJSON(k, v)});
};
export const config = {path: '/api/*'};
