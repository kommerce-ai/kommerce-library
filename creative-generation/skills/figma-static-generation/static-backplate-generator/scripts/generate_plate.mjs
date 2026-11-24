#!/usr/bin/env node
// One backplate image call on the app's own keys: fal first, Gemini when fal is locked.
// Never prints a key. Always writes <out>.meta.json next to the image.
//
// Usage:
//   node generate_plate.mjs --prompt prompt.txt [--refs refs.json | --ref a.jpg --ref b.jpg]
//        --out plates/<id>/r1.jpg [--aspect 9:16] [--size 2K] [--route auto|fal|gemini]
//        [--env /path/to/.env] [--dry-run]
//
// Costs are estimates for stating up front, not invoices:
//   fal nano-banana-pro/edit  about $0.15 (2K), about $0.30 (4K)
//   Gemini 3 Pro Image        about $0.134 (1K/2K), about $0.24 (4K)
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const COST = {
  fal: { '1K': 0.15, '2K': 0.15, '4K': 0.30 },
  gemini: { '1K': 0.134, '2K': 0.134, '4K': 0.24 },
};
const FAL_EDIT = 'fal-ai/nano-banana-pro/edit';
const FAL_T2I = 'fal-ai/nano-banana-pro';
const GEMINI_MODEL = 'gemini-3-pro-image-preview';

function parseArgs(argv) {
  const a = { ref: [], aspect: '9:16', size: '2K', route: 'auto', dryRun: false };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    const next = () => argv[++i];
    if (k === '--prompt') a.prompt = next();
    else if (k === '--refs') a.refs = next();
    else if (k === '--ref') a.ref.push(next());
    else if (k === '--out') a.out = next();
    else if (k === '--aspect') a.aspect = next();
    else if (k === '--size') a.size = next().toUpperCase();
    else if (k === '--route') a.route = next();
    else if (k === '--env') a.env = next();
    else if (k === '--dry-run') a.dryRun = true;
    else if (k === '--help' || k === '-h') a.help = true;
    else throw new Error('unknown argument ' + k);
  }
  return a;
}

function readKeys(envPath) {
  const keys = {};
  if (!fs.existsSync(envPath)) return keys;
  const text = fs.readFileSync(envPath, 'utf8');
  for (const name of ['FAL_KEY', 'GEMINI_API_KEY']) {
    const m = text.match(new RegExp('^' + name + '\\s*=\\s*"?([^"\\n]+)"?', 'm'));
    if (m) keys[name] = m[1].trim();
  }
  return keys;
}

const MIME = { '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' };
function loadImage(p) {
  const mime = MIME[path.extname(p).toLowerCase()];
  if (!mime) throw new Error('unsupported reference type: ' + p);
  return { mime, b64: fs.readFileSync(p).toString('base64') };
}

function isLocked(status, body) {
  return status === 402 || status === 403 || /exhausted balance|top_?up|insufficient|billing/i.test(body);
}

async function callFal(key, prompt, images, aspect, size) {
  const endpoint = images.length ? FAL_EDIT : FAL_T2I;
  const input = { prompt, aspect_ratio: aspect, resolution: size, num_images: 1, output_format: 'jpeg' };
  if (images.length) input.image_urls = images.map((im) => `data:${im.mime};base64,${im.b64}`);
  const res = await fetch('https://fal.run/' + endpoint, {
    method: 'POST',
    headers: { Authorization: 'Key ' + key, 'Content-Type': 'application/json' },
    body: JSON.stringify(input),
  });
  const text = await res.text();
  if (!res.ok) return { ok: false, status: res.status, body: text.slice(0, 400), locked: isLocked(res.status, text) };
  const j = JSON.parse(text);
  const url = j?.images?.[0]?.url;
  if (!url) return { ok: false, status: 200, body: 'no image in response' };
  const img = await fetch(url);
  return { ok: true, bytes: Buffer.from(await img.arrayBuffer()), model: endpoint };
}

async function callGemini(key, prompt, images, aspect, size) {
  const body = {
    contents: [{ role: 'user', parts: [
      ...images.map((im) => ({ inline_data: { mime_type: im.mime, data: im.b64 } })),
      { text: prompt },
    ] }],
    generationConfig: { responseModalities: ['IMAGE'], imageConfig: { aspectRatio: aspect, imageSize: size } },
  };
  const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${GEMINI_MODEL}:generateContent`, {
    method: 'POST',
    headers: { 'x-goog-api-key': key, 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
  const text = await res.text();
  if (!res.ok) return { ok: false, status: res.status, body: text.slice(0, 400), locked: isLocked(res.status, text) };
  const j = JSON.parse(text);
  const part = (j.candidates?.[0]?.content?.parts || []).find((p) => p.inlineData || p.inline_data);
  if (!part) return { ok: false, status: 200, body: 'no image: ' + text.slice(0, 300) };
  return { ok: true, bytes: Buffer.from((part.inlineData || part.inline_data).data, 'base64'), model: GEMINI_MODEL };
}

async function main() {
  const a = parseArgs(process.argv.slice(2));
  if (a.help || !a.prompt || !a.out) {
    console.log(fs.readFileSync(new URL(import.meta.url)).toString().split('\n').filter((l) => l.startsWith('//')).map((l) => l.slice(3)).join('\n'));
    process.exit(a.help ? 0 : 1);
  }
  const prompt = fs.readFileSync(a.prompt, 'utf8').trim();
  const refPaths = a.refs ? JSON.parse(fs.readFileSync(a.refs, 'utf8')) : a.ref;
  const missing = refPaths.filter((p) => !fs.existsSync(p));
  if (missing.length) throw new Error('missing reference images: ' + missing.join(', '));
  const envPath = a.env || process.env.BACKPLATE_ENV || path.join(os.homedir(), 'Documents/juno-mvp/backend/.env');
  const keys = readKeys(envPath);
  const order = a.route === 'fal' ? ['fal'] : a.route === 'gemini' ? ['gemini'] : ['fal', 'gemini'];
  const usable = order.filter((r) => (r === 'fal' ? keys.FAL_KEY : keys.GEMINI_API_KEY));
  const plan = {
    route_order: usable,
    first_route: usable[0] || null,
    estimated_usd: usable[0] ? COST[usable[0]][a.size] ?? COST[usable[0]]['2K'] : null,
    references: refPaths,
    aspect: a.aspect,
    size: a.size,
    prompt_words: prompt.split(/\s+/).length,
    keys_found: { fal: Boolean(keys.FAL_KEY), gemini: Boolean(keys.GEMINI_API_KEY) },
    env: envPath,
  };
  if (a.dryRun) {
    console.log(JSON.stringify({ dry_run: true, ...plan }, null, 2));
    console.log('Note: fal falls back to Gemini only if it reports a locked balance; the estimate assumes the first route.');
    return;
  }
  if (!usable.length) throw new Error(`no usable key for route ${a.route} in ${envPath}`);

  const images = refPaths.map(loadImage);
  const attempts = [];
  const t0 = Date.now();
  let result;
  for (const route of usable) {
    const r = route === 'fal'
      ? await callFal(keys.FAL_KEY, prompt, images, a.aspect, a.size)
      : await callGemini(keys.GEMINI_API_KEY, prompt, images, a.aspect, a.size);
    attempts.push({ route, ok: r.ok, status: r.status ?? 200, note: r.ok ? 'ok' : r.body });
    if (r.ok) { result = { ...r, route }; break; }
    if (!(route === 'fal' && r.locked && a.route === 'auto')) break; // only fall through when fal is locked
  }
  const meta = {
    ...plan,
    attempts,
    route: result?.route ?? null,
    model: result?.model ?? null,
    cost_usd_estimate: result ? COST[result.route][a.size] ?? COST[result.route]['2K'] : 0,
    seconds: Math.round((Date.now() - t0) / 1000),
    prompt,
    created_at: new Date().toISOString(),
  };
  fs.mkdirSync(path.dirname(path.resolve(a.out)), { recursive: true });
  const metaPath = a.out.replace(/\.(jpe?g|png|webp)$/i, '') + '.meta.json';
  fs.writeFileSync(metaPath, JSON.stringify(meta, null, 2));
  if (!result) {
    console.error('generation failed: ' + JSON.stringify(attempts));
    process.exit(1);
  }
  fs.writeFileSync(a.out, result.bytes);
  console.log(`saved ${a.out} via ${result.model} in ${meta.seconds}s, about $${meta.cost_usd_estimate.toFixed(2)}; meta ${metaPath}`);
}

main().catch((e) => { console.error('ERROR ' + e.message); process.exit(1); });
