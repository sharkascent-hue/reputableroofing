"""Optimise downloaded photos into site/assets/img and write manifest.json.
usage: python3 images.py <raw-dir> <images.json> <site-dir>"""
import sys, os, re, json
from PIL import Image, ImageOps
raw, imap, site = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
out = os.path.join(site, 'assets', 'img'); os.makedirs(os.path.join(out, 't'), exist_ok=True)
man = {}; hashes = {}
def ahash(im):
    g = im.convert('L').resize((12, 12), Image.LANCZOS); px = list(g.getdata()); a = sum(px) / len(px)
    return ''.join('1' if p > a else '0' for p in px)
def slug(f):
    s = re.sub(r'\.(jpe?g|png|webp)(\.webp)?$', '', f, flags=re.I)
    s = re.sub(r'^\d{4}_\d{2}_', '', s); s = re.sub(r'imgi_\d+_', '', s)
    s = re.sub(r'WhatsApp-Image-|-scaled|-e\d{8,}|-\d+x\d+(-\d)?$', '', s)
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
used = set()
files = sorted({i['file'] for v in imap.values() for i in v if i['file']})
for f in files:
    try: im = ImageOps.exif_transpose(Image.open(os.path.join(raw, f)))
    except Exception as e: print('skip', f, e); continue
    keep_alpha = im.mode in ('RGBA', 'LA', 'P') and f.endswith('.png')
    im = im.convert('RGBA' if keep_alpha else 'RGB')
    h = ahash(im)
    if h in hashes and not keep_alpha:
        prev = hashes[h]
        if man[prev]['w'] >= im.width: man[f] = dict(man[prev], dup=prev); continue
    n = slug(f) or 'photo'; b = n; k = 2
    while n in used: n = '%s-%d' % (b, k); k += 1
    used.add(n)
    big = im.copy(); big.thumbnail((1600, 1600), Image.LANCZOS); big.save(os.path.join(out, n + '.webp'), quality=76, method=6)
    th = im.copy(); th.thumbnail((640, 900), Image.LANCZOS); th.save(os.path.join(out, 't', n + '.webp'), quality=70, method=6)
    if h in hashes and not keep_alpha:  # larger copy of one already seen: repoint the earlier entries
        prev = hashes[h]
        for k2, v in man.items():
            if k2 == prev or v.get('dup') == prev: man[k2] = {'name': n, 'w': big.width, 'h': big.height, 'tw': th.width, 'th': th.height, 'dup': f}
    man[f] = {'name': n, 'w': big.width, 'h': big.height, 'tw': th.width, 'th': th.height}
    hashes[h] = f
json.dump({'files': man, 'pages': {p: [i['file'] for i in v if i['file']] for p, v in imap.items()}}, open(os.path.join(os.path.dirname(__file__), 'manifest.json'), 'w'), indent=1)
print(len(files), 'in ->', len(used), 'unique')
