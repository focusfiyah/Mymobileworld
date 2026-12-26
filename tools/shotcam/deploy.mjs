// Publish via Netlify's API: file hashes first, then only the files and the function it asks for. Run through deploy.sh.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import {execFileSync} from 'node:child_process';
import {zipFunctions} from '@netlify/zip-it-and-ship-it';
const SITE = '3ef9e069-06a1-4ff2-ad8b-507f57399e81', API = 'https://api.netlify.com/api/v1', here = import.meta.dirname;
const curl = (method, url, file, type) => {   // curl: it follows the session proxy, which adds the key
  const out = execFileSync('curl', ['-sS', '--fail-with-body', '-X', method, url, ...(file ? ['-H', 'Content-Type: ' + type, '--data-binary', '@' + file] : [])], {maxBuffer: 1e8}).toString();
  return JSON.parse(out);
};
const files = {}, byHash = {};
for (const f of fs.readdirSync(path.join(here, 'site'), {recursive: true})) {
  const p = path.join(here, 'site', f); if (!fs.statSync(p).isFile()) continue;
  const h = crypto.createHash('sha1').update(fs.readFileSync(p)).digest('hex'); files['/' + f] = h; byHash[h] = ['/' + f, p];
}
const out = path.join(here, 'out/fn'); fs.rmSync(out, {recursive: true, force: true}); fs.mkdirSync(out, {recursive: true});
const [fn] = await zipFunctions(path.join(here, 'functions'), out, {archiveFormat: 'zip', config: {'*': {nodeBundler: 'esbuild'}}});
const fnHash = crypto.createHash('sha256').update(fs.readFileSync(fn.path)).digest('hex');
console.log('function', fn.name, 'runtime', fn.runtimeVersion, 'api', fn.runtimeAPIVersion);
if (process.argv.includes('--dry')) process.exit(0);
const body = path.join(here, 'out/deploy.json'); fs.writeFileSync(body, JSON.stringify({draft: process.argv.includes('--draft'), files, functions: {[fn.name]: fnHash}}));
const d = curl('POST', `${API}/sites/${SITE}/deploys`, body, 'application/json');
for (const h of d.required) curl('PUT', `${API}/deploys/${d.id}/files${encodeURI(byHash[h][0])}`, byHash[h][1], 'application/octet-stream');
if (d.required_functions?.length) curl('PUT', `${API}/deploys/${d.id}/functions/${fn.name}?runtime=${fn.runtimeVersion || 'js'}&invocation_mode=${fn.invocationMode || 'buffer'}`, fn.path, 'application/octet-stream');
for (let i = 0; i < 40; i++) {
  const s = curl('GET', `${API}/deploys/${d.id}`);
  if (s.state === 'ready') { console.log('DEPLOYED', d.id, process.argv.includes('--draft') ? s.deploy_ssl_url : ''); process.exit(0); }
  if (s.state === 'error') { console.log('DEPLOY_ERROR', s.error_message); process.exit(1); }
  await new Promise(r => setTimeout(r, 2000));
}
console.log('DEPLOY_TIMEOUT', d.id); process.exit(1);
