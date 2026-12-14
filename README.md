# Reputable Roofing

Static rebuild of reputableroofing.ie.

- `site/` — the deployable site (plain HTML/CSS/JS, no build step needed to host it).
- `build/` — the generator. `content.json` holds the service-page copy, `pages.py` the home, gallery, project, contact and privacy pages.
  Rebuild with `cd build && python3 build.py`.

Quote forms open WhatsApp with the details filled in. To have them emailed instead, paste a Web3Forms access key into `FORM_KEY` at the top of `site/assets/site.js`.

Hosted on Cloudflare as a Worker serving the files from Workers KV (`deploy/worker.js`). Redeploy with `CF_ACCOUNT=<account id> CF_TOKEN=<api token> python3 deploy/deploy.py`.
Preview address: https://reputable-roofing.contradiction.workers.dev (marked noindex; the pages' canonical URLs point at reputableroofing.ie).
