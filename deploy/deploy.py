"""Uploads ../site to Workers KV and publishes the worker.
env: CF_ACCOUNT (account id), CF_TOKEN (API token with Workers Scripts + KV edit)."""
import os, sys, json, base64, subprocess, tempfile
ACC, TOK = os.environ['CF_ACCOUNT'], os.environ.get('CF_TOKEN', 'x'); NAME = 'reputable-roofing'
API = 'https://api.cloudflare.com/client/v4/accounts/%s' % ACC
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, '..', 'site')
def call(method, path, *args):
    r = subprocess.run(['curl', '-sS', '-X', method, API + path, '-H', 'Authorization: Bearer ' + TOK, *args], capture_output=True, text=True)
    try: j = json.loads(r.stdout)
    except Exception: sys.exit('bad response: ' + r.stdout[:300] + r.stderr[:300])
    if not j.get('success'): sys.exit('%s %s failed: %s' % (method, path, json.dumps(j.get('errors'))[:400]))
    return j['result']
ns = next((n['id'] for n in call('GET', '/storage/kv/namespaces?per_page=100') if n['title'] == NAME + '-site'), None) or call('POST', '/storage/kv/namespaces', '-H', 'Content-Type: application/json', '-d', json.dumps({'title': NAME + '-site'}))['id']
batch, size, n = [], 0, 0
def flush():
    global batch, size
    if not batch: return
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(batch, f)
    call('PUT', '/storage/kv/namespaces/%s/bulk' % ns, '-H', 'Content-Type: application/json', '--data-binary', '@' + f.name); os.unlink(f.name)
    batch, size = [], 0
for root, _, files in os.walk(SITE):
    for fn in files:
        p = os.path.join(root, fn); key = os.path.relpath(p, SITE).replace(os.sep, '/')
        if key == '_headers': continue
        b = base64.b64encode(open(p, 'rb').read()).decode(); batch.append({'key': key, 'value': b, 'base64': True}); size += len(b); n += 1
        if size > 20_000_000: flush()
flush()
meta = {'main_module': 'worker.js', 'compatibility_date': '2026-01-01', 'bindings': [{'type': 'kv_namespace', 'name': 'SITE', 'namespace_id': ns}]}
call('PUT', '/workers/scripts/' + NAME, '-F', 'metadata=%s;type=application/json' % json.dumps(meta), '-F', 'worker.js=@%s;type=application/javascript+module' % os.path.join(HERE, 'worker.js'))
call('POST', '/workers/scripts/%s/subdomain' % NAME, '-H', 'Content-Type: application/json', '-d', '{"enabled":true}')
sub = call('GET', '/workers/subdomain')['subdomain']
print('uploaded %d files -> https://%s.%s.workers.dev' % (n, NAME, sub))
