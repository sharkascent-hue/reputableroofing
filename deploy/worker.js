// Serves the static site from Workers KV (binding SITE). Keys are paths without the leading slash.
const TYPES = { html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8', json: 'application/json', webmanifest: 'application/manifest+json',
  xml: 'application/xml', txt: 'text/plain; charset=utf-8', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', svg: 'image/svg+xml', mp4: 'video/mp4', ico: 'image/x-icon' };
export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('Method not allowed', { status: 405 });
    let path = decodeURIComponent(url.pathname);
    if (path.endsWith('/index.html')) return Response.redirect(url.origin + path.slice(0, -10), 301);
    let key = path.slice(1);
    if (key === '' || key.endsWith('/')) key += 'index.html';
    else if (!/\.[a-z0-9]+$/i.test(key)) return Response.redirect(url.origin + path + '/' + url.search, 301);
    const range = req.headers.get('range');
    const cache = caches.default, ckey = new Request(url.origin + '/' + key + url.search);
    if (!range) { const hit = await cache.match(ckey); if (hit) return hit; }
    let status = 200, body = await env.SITE.get(key, 'arrayBuffer');
    if (body === null) { status = 404; key = '404.html'; body = await env.SITE.get(key, 'arrayBuffer'); if (body === null) return new Response('Not found', { status: 404 }); }
    const ext = key.split('.').pop().toLowerCase();
    const h = new Headers({ 'content-type': TYPES[ext] || 'application/octet-stream', 'x-content-type-options': 'nosniff', 'referrer-policy': 'strict-origin-when-cross-origin', 'accept-ranges': 'bytes',
      'cache-control': /^assets\/(img|video)\//.test(key) ? 'public, max-age=31536000, immutable' : ext === 'html' ? 'public, max-age=0, must-revalidate' : 'public, max-age=3600' });
    if (url.hostname.endsWith('.workers.dev')) h.set('x-robots-tag', 'noindex'); // preview address: keep it out of Google
    if (range && status === 200) {
      const m = /bytes=(\d*)-(\d*)/.exec(range), size = body.byteLength;
      if (m) {
        let s = m[1] === '' ? size - Number(m[2]) : Number(m[1]), e = m[1] !== '' && m[2] !== '' ? Math.min(Number(m[2]), size - 1) : size - 1;
        if (s >= 0 && s <= e) { h.set('content-range', `bytes ${s}-${e}/${size}`); return new Response(body.slice(s, e + 1), { status: 206, headers: h }); }
      }
    }
    const res = new Response(req.method === 'HEAD' ? null : body, { status, headers: h });
    if (status === 200 && req.method === 'GET') { h.set('cdn-cache-control', 'max-age=300'); ctx.waitUntil(cache.put(ckey, res.clone())); }
    return res;
  }
};
