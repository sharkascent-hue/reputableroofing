"""Builds the Reputable Roofing site into ../site from content.json + manifest.json.
usage: python3 build.py"""
import json, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
C = json.load(open(os.path.join(HERE, 'content.json'), encoding='utf8'))
M = json.load(open(os.path.join(HERE, 'manifest.json')))
V = '19'
DOMAIN = 'https://www.reputableroofing.ie'
TEL, TEL_H = '01 484 7825', 'tel:+35314847825'
WA_NUM = '087 211 0304'
WA = 'https://wa.me/353872110304?text=' + 'Hi%20Reputable%20Roofing%2C%20I%E2%80%99d%20like%20a%20free%20quote.'
EMAIL = 'reputableroofingdublin@gmail.com'
GMAP = 'https://share.google/FImZMItbEyvCGldad'
GREV = 'https://share.google/GIMIw9K1UOGu8clsm'
GOLDEN = 'https://www.goldenpages.ie/reputable-roofing-dublin-D04/'
e = html.escape
from areas import AREAS_DATA, REGIONS, area_path, build_areas, FEATURED, FEATURED_TXT, BY_SLUG, owner_groups  # noqa: E402
import areas as _areas  # noqa: E402

# ---------------------------------------------------------------- icons
P = {
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.100 2h3a2 2 0 0 1 2 1.700c.100 1 .400 1.900.700 2.800a2 2 0 0 1-.500 2.100L8.100 9.900a16 16 0 0 0 6 6l1.300-1.300a2 2 0 0 1 2.100-.400c.900.300 1.800.600 2.800.700a2 2 0 0 1 1.700 2z"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'chev': '<path d="m6 9 6 6 6-6"/>',
 'left': '<path d="m15 18-6-6 6-6"/>', 'right': '<path d="m9 18 6-6-6-6"/>', 'x': '<path d="M18 6 6 18M6 6l12 12"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 'doc': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'tag': '<path d="M20.600 13.400 13.400 20.600a2 2 0 0 1-2.800 0L2 12V2h10l8.600 8.600a2 2 0 0 1 0 2.800z"/><circle cx="7" cy="7" r="1.5"/>',
 'drop': '<path d="M12 2.700s6 6.300 6 11.300a6 6 0 0 1-12 0c0-5 6-11.300 6-11.300z"/>',
 'wind': '<path d="M9.600 4.600A2 2 0 1 1 11 8H2m10.600 11.400A2 2 0 1 0 14 16H2m15.700-8.300A2.500 2.500 0 1 1 19.500 12H2"/>',
 'tiles': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
 'home': '<path d="m3 11 9-8 9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 'wrench': '<path d="M14.700 6.300a4 4 0 0 0-5.400 5.200L3 17.800V21h3.200l6.300-6.300a4 4 0 0 0 5.200-5.400l-2.600 2.600-2.300-.600-.600-2.300z"/>',
 'chimney': '<path d="M3 21h18M6 21V11l6-5 6 5v10"/><path d="M14 7.700V3h3v7.200"/>',
 'pipe': '<path d="M3 5h18v4a4 4 0 0 1-4 4h-3v8h-4v-8"/><path d="M3 5v4a4 4 0 0 0 4 4h3"/>',
 'layers': '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 12 10 5 10-5M2 17l10 5 10-5"/>',
 'eye': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'ruler': '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2m1-5 2 2m1-5 2 2"/>',
 'spark': '<path d="M12 3v4m0 10v4M3 12h4m10 0h4M6 6l2.500 2.500m7 7L18 18M6 18l2.500-2.500m7-7L18 6"/>',
 'users': '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 4a4 4 0 0 1 0 8m6 9a7 7 0 0 0-5-6.700"/>',
 'map': '<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15m6-12v15"/>',
 'broom': '<path d="m14 4 6 6M4 20l7-7m-2-2 4 4-6 5-3-3z"/><path d="M11 11 18 4"/>',
}
WA_PATH = '<path d="M12 2a10 10 0 0 0-8.600 15.100L2 22l5-1.300A10 10 0 1 0 12 2zm5.800 14.100c-.200.700-1.400 1.300-1.900 1.400-.500.100-1.100.100-1.800-.100-.400-.100-1-.300-1.700-.600-2.900-1.300-4.800-4.200-5-4.400-.100-.200-1.200-1.600-1.200-3s.800-2.100 1-2.400c.300-.300.600-.300.800-.300h.600c.200 0 .400-.100.700.600l1 2.300c.100.200.100.400 0 .600l-.400.600-.500.600c-.200.200-.400.400-.200.700.200.400 1 1.600 2.100 2.500 1.400 1.200 2.500 1.600 2.900 1.800.300.100.600.100.800-.100l.900-1.100c.200-.300.500-.300.800-.200l2.200 1.100c.300.200.600.300.600.400.100.200.100.800-.100 1.500z"/>'
G_LOGO = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.500c3.500 0 6.600 1.200 9.100 3.600l6.800-6.800C35.800 2.400 30.300 0 24 0 14.600 0 6.500 5.400 2.600 13.200l7.900 6.200C12.400 13.600 17.700 9.500 24 9.500z"/><path fill="#4285F4" d="M46.100 24.500c0-1.600-.100-3.100-.400-4.500H24v9h12.400c-.500 2.900-2.100 5.300-4.600 7l7.200 5.600c4.200-3.900 7.100-9.600 7.100-17.100z"/><path fill="#FBBC05" d="M10.500 28.600a14.500 14.500 0 0 1 0-9.200l-7.900-6.200a24 24 0 0 0 0 21.600l7.900-6.200z"/><path fill="#34A853" d="M24 48c6.500 0 11.900-2.100 15.900-5.800l-7.200-5.600c-2.200 1.500-5 2.300-8.700 2.300-6.300 0-11.600-4.100-13.500-9.900l-7.900 6.200C6.500 42.600 14.600 48 24 48z"/></svg>'


def fx(s):
    """paths above write decimals as .100/.500 to stay unambiguous; trim the padding"""
    return re.sub(r'(\.\d)00', r'\1', s)


def ic(n, cls=''):
    if n == 'wa': return '<svg class="i f %s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, fx(WA_PATH))
    return '<svg class="i %s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, fx(P[n]))


G_LOGO = fx(G_LOGO)
KEYS = [('leak', 'drop'), ('water', 'drop'), ('pool', 'drop'), ('storm', 'wind'), ('tile', 'tiles'), ('slate', 'tiles'), ('ridge', 'home'),
        ('flashing', 'layers'), ('lead', 'layers'), ('fascia', 'ruler'), ('soffit', 'ruler'), ('chimney', 'chimney'), ('brick', 'tiles'), ('mortar', 'tiles'),
        ('cap', 'chimney'), ('gutter', 'pipe'), ('downpipe', 'pipe'), ('overflow', 'drop'), ('sagging', 'pipe'), ('crack', 'spark'), ('split', 'spark'),
        ('worn', 'clock'), ('ageing', 'clock'), ('garage', 'home'), ('extension', 'home'), ('new', 'spark'), ('underlay', 'layers'), ('damage', 'wrench'),
        ('improv', 'home'), ('problem', 'wrench'), ('insured', 'shield'), ('quote', 'doc'), ('estimate', 'tag'), ('24', 'clock'), ('experienc', 'wrench'),
        ('service', 'layers'), ('team', 'users'), ('coverage', 'map'), ('clean', 'broom')]


def icon_for(t):
    t = t.lower()
    for k, v in KEYS:
        if k in t: return v
    return 'check'


def img(name, alt='', cls='', thumb=False, lazy=True, sizes=None):
    f = next((v for v in M['files'].values() if v['name'] == name), None)
    w, h = (f['tw'], f['th']) if (f and thumb) else (f['w'], f['h']) if f else (None, None)
    src = '/assets/img/%s%s.webp' % ('t/' if thumb else '', name)
    wh = ' width="%d" height="%d"' % (w, h) if w else ''
    ss = ' srcset="/assets/img/t/%s.webp %dw, /assets/img/%s.webp %dw" sizes="%s"' % (name, f['tw'], name, f['w'], sizes) if (f and sizes) else ''
    return '<img src="%s"%s%s alt="%s"%s%s decoding="async">' % (src, ss, wh, e(alt), ' class="%s"' % cls if cls else '', ' loading="lazy"' if lazy else ' fetchpriority="high"')


def name_of(file):
    return M['files'][file]['name']


def checks(items, cls=''):
    return '<ul class="checks %s">%s</ul>' % (cls, ''.join('<li>%s<span>%s</span></li>' % (ic('check'), i) for i in items))


# ---------------------------------------------------------------- shared data
NAV = [('Roofing', [('Roof Repairs', '/roof-repair/'), ('Emergency Roof Repairs', '/emergency-roof-repairs/'), ('Flat Roofs', '/flat-roofs/'), ('New Roofs', '/new-roofs/')]),
       ('Chimneys & Guttering', [('Chimney Repair', '/chimney-repair/'), ('Guttering, Fascias & Soffits', '/guttering/')]),
       ('Areas', [(BY_SLUG[f][1], area_path(f)) for f in FEATURED] + [ ('All areas we cover', '/areas/')]),
       ('Gallery', '/gallery/'), ('Contact', '/contact/')]
SERVICES = ['Roof repair / leak', 'Emergency / storm repair', 'New roof / re-roof', 'Flat roof', 'Chimney repair', 'Guttering, fascias & soffits', 'Lead valleys & flashing', 'Ridge capping / repointing', 'Not sure – need advice']
REVIEWS = [
 ('Eddie Wall', 'I had a leak around the chimney that needed fixing, and I’m very happy with the service from Reputable Roofing. Thomas was excellent from start to finish. He quickly identified where the water was getting in and carried out the repair efficiently and professionally. Thomas was friendly, reliable, and kept me informed throughout the job. He did a great job, and everything was left clean and tidy afterwards.'),
 ('Fabian Beickhorasani', 'The whole team are champions - great communicators, very fair pricing and fantastic work. Highly recommend and just great to have competent people who do a correct and honest job. Super impressed and great to deal with 👌'),
 ('Andrea Santiago Gaona', 'Incredible work, exceptional service, all the guys were very friendly and attentive! Without a doubt, a recommended company for any repair or maintenance of the roof.'),
 ('John', 'Really pleased with the service from Reputable Roofing. We had water getting in during heavy rain and weren’t sure where it was coming from. Thomas inspected the roof, found the issue and had it sorted for us. He kept us informed throughout and the whole job was straightforward with no hassle. Everything was left neat and tidy when they finished.'),
 ('Alan O’Sullivan', 'We had a leak coming in around our chimney and contacted Reputable Roofing. Thomas came out, found where the water was getting in and explained what needed to be repaired. The work was carried out professionally and since the repair we’ve had no more problems with the leak. Very reliable, tidy and easy to deal with.'),
 ('Carl Kenny', 'Happy with the work they did on our roof. We had a few missing slates and a small leak that was getting worse after heavy rain. They showed up when they said they would, took photos to explain the issue, and fixed everything without any hassle.'),
 ('Miranda Kovaci', 'We called Reputable Roofing about a leaking roof and Thomas came out to inspect it. He found the cause and explained the repair clearly before starting. Excellent job and the leak is completely sorted.'),
 ('Get Results', 'Excellent service from Reputable Roofing. Thomas was professional, reliable and explained everything clearly. The roof repair was completed to a very high standard and everything was left clean and tidy afterwards. Highly recommended'),
 ('Qadeer Ahmed', 'Great experience with Reputable Roofing from start to finish. Thomas arrived when arranged, explained what needed doing and completed the work professionally. Would definitely use them again.'),
 ('Stephen Cooper', 'Great service and great job done 👍'),
]
_areas.e = e
AREAS = owner_groups()

SVC_LINKS = [('Roof repairs', '/roof-repair/'), ('Emergency roof repairs', '/emergency-roof-repairs/'), ('New roofs & re-roofing', '/new-roofs/'), ('Flat roofs', '/flat-roofs/'), ('Chimney repairs', '/chimney-repair/'), ('Guttering, fascias & soffits', '/guttering/')]
TRUST = '<div class="marq" aria-hidden="true"><div class="marq-t">%s</div></div>' % ''.join('<span>%s</span>' % x for x in (['Free written quotes', 'Fully insured', 'Dublin 1–24', '24-hour support', '5-star Google reviews', 'Guild of Master Craftsmen'] * 4))

# ---------------------------------------------------------------- chrome
# Google Ads. Paste the AW- id and the conversion labels from Google Ads here and rebuild:
# everything below (Consent Mode v2, cookie banner, conversion tracking) switches on by itself.
ADS = {'id': 'AW-17580518693', 'lead': 'I-p7CImUtskdEKXahb9B', 'call': '2TD4CLrItskdEKXahb9B', 'wa': 'gso2CL3ItskdEKXahb9B'}

def ads_head():
    if not ADS['id']:
        return ''
    cfg = json.dumps(ADS)
    return ('<script>window.RR_ADS=%s;window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
            "gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',true);"
            "try{if(localStorage.getItem('rr-consent')==='granted')gtag('consent','update',{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'denied',analytics_storage:'granted'})}catch(e){}"
            "gtag('js',new Date());gtag('config',%s);</script>"
            '<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>') % (cfg, json.dumps(ADS['id']), ADS['id'])

def ads_banner():
    if not ADS['id']:
        return ''
    return ('<div class="ck" id="ck" role="dialog" aria-label="Cookies" hidden><p>We use cookies to measure how our Google ads perform. '
            '<a href="/privacy-policy/">Privacy policy</a></p><div class="ck-b"><button type="button" class="btn btn-sm ck-no" data-ck="denied">Reject</button>'
            '<button type="button" class="btn btn-red btn-sm" data-ck="granted">Accept</button></div></div>')

def head(title, desc, path, og='og.jpg', ld=None, intro=False):
    ldj = [{"@context": "https://schema.org", "@type": "RoofingContractor", "@id": DOMAIN + "/#business", "name": "Reputable Roofing", "url": DOMAIN + "/",
            "telephone": "+35314847825", "email": EMAIL, "image": DOMAIN + "/assets/img/og.jpg", "logo": DOMAIN + "/assets/img/icon-512.png",
            "address": {"@type": "PostalAddress", "streetAddress": "24A Baggot Street Upper", "addressLocality": "Dublin", "postalCode": "D04 N528", "addressCountry": "IE"},
            "geo": {"@type": "GeoCoordinates", "latitude": 53.3318, "longitude": -6.2446}, "hasMap": GMAP, "priceRange": "Free quotes",
            "contactPoint": [{"@type": "ContactPoint", "telephone": "+35314847825", "contactType": "customer service", "areaServed": "IE", "availableLanguage": "English"}, {"@type": "ContactPoint", "telephone": "+353872110304", "contactType": "sales", "name": "WhatsApp", "url": "https://wa.me/353872110304", "areaServed": "IE", "availableLanguage": "English"}],
            "areaServed": [{"@type": "City", "name": "Dublin"}, {"@type": "AdministrativeArea", "name": "County Dublin"}] + [{"@type": "Place", "name": a[1]} for a in AREAS_DATA],
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Roofing services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": DOMAIN + u}} for n, u in SVC_LINKS]},
            "memberOf": {"@type": "Organization", "name": "National Guild of Master Craftsmen"},
            "sameAs": [GMAP, GOLDEN]}] + (ld or [])
    return '''<!doctype html>
<html lang="en-IE" class="no-js%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="%s%s">
<meta name="theme-color" content="#050a18">
<meta property="og:type" content="website"><meta property="og:locale" content="en_IE"><meta property="og:site_name" content="Reputable Roofing">
<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s%s"><meta property="og:image" content="%s/assets/img/%s">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="geo.region" content="IE-D"><meta name="geo.placename" content="Dublin">
<link rel="icon" type="image/png" href="/assets/img/favicon.png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=%s">
<script>document.documentElement.className=document.documentElement.className.replace('no-js','js');try{if(%s)document.documentElement.classList.add('no-intro')}catch(e){document.documentElement.classList.add('no-intro')}</script>
%s<script type="application/ld+json">%s</script>
</head>
''' % ('' if intro else ' no-intro', e(title), e(desc), DOMAIN, path, e(title), e(desc), DOMAIN, path, DOMAIN, og, e(title), e(desc), V,
       "/[?&](gclid|gad_source|gbraid|wbraid)=/.test(location.search)||sessionStorage.getItem('rr-intro')||matchMedia('(prefers-reduced-motion:reduce)').matches" if intro else 'true', ads_head(), json.dumps(ldj, ensure_ascii=False))


INTRO = '''<div class="intro" id="intro" aria-hidden="true"><div class="intro-in">
<svg viewBox="0 0 520 250"><path class="rf a" pathLength="1" d="M14 232 122 124"/><path class="rf b" pathLength="1" d="M92 232 232 92"/><path class="rf c" pathLength="1" d="M176 236 340 72 412 144 412 78 448 78 448 180 504 236"/><g class="win"><rect x="318" y="150" width="20" height="20" rx="4"/><rect x="344" y="150" width="20" height="20" rx="4"/><rect x="318" y="176" width="20" height="20" rx="4"/><rect x="344" y="176" width="20" height="20" rx="4"/></g></svg>
<div class="intro-word"><span>Reputable</span><span>Roofing</span></div><div class="intro-tag">Roofers in Dublin</div></div></div>
'''


def header(path):
    def li(item):
        label, t = item
        if isinstance(t, str):
            return '<li><a href="%s"%s>%s</a></li>' % (t, ' aria-current="page"' if t == path else '', e(label))
        return '<li><button type="button" aria-haspopup="true">%s%s</button><div class="drop">%s</div></li>' % (
            e(label), ic('chev'), ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == path else '', e(l)) for l, h in t))
    mob = ''
    for label, t in [('Home', '/')] + NAV:
        if isinstance(t, str): mob += '<a href="%s">%s</a>' % (t, e(label))
        else: mob += '<a href="%s">%s</a><div class="sub">%s</div>' % (t[0][1], e(label), ''.join('<a href="%s">%s</a>' % (h, e(l)) for l, h in t))
    return '''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><div class="tb-l"><span><i class="pulse"></i>24-hour support for urgent roofing problems</span><span>%s Covering all of Dublin · Blackrock · Dún Laoghaire · Dundrum · Swords</span></div>
<div class="tb-r"><a href="mailto:%s">%s%s</a><a href="%s" target="_blank" rel="noopener">%sWhatsApp: %s</a><a href="%s">%sCall: %s</a></div></div></div>
<header class="hdr" id="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="Reputable Roofing home"><img src="/assets/img/logo-light.webp" width="796" height="384" alt="Reputable Roofing"></a>
<ul class="nav"><li><a href="/"%s>Home</a></li>%s</ul>
<div class="hdr-cta"><a class="hdr-tel" href="%s" aria-label="Call %s">%s<span>%s</span></a><a class="btn btn-red btn-sm" href="%s">Get a free quote</a>
<button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button></div>
</div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">%s<a class="btn btn-red" href="%s">%sCall %s</a></nav>
''' % (ic('pin'), EMAIL, ic('mail'), EMAIL, WA, ic('wa'), WA_NUM, TEL_H, ic('phone'), TEL, ' aria-current="page"' if path == '/' else '', ''.join(li(n) for n in NAV),
       TEL_H, TEL, ic('phone'), TEL, '#quote', mob, TEL_H, ic('phone'), TEL)


def footer():
    return '''<footer class="ftr"><div class="wrap"><div class="f-grid">
<div><a class="logo" href="/"><img src="/assets/img/logo-light.webp" width="796" height="384" alt="Reputable Roofing" loading="lazy"></a>
<p>Roof repairs, new roofs, guttering and chimney work across all of Dublin, city and county – including Ballsbridge, Blackrock, Dún Laoghaire, Dalkey, Dundrum, Rathfarnham, Stillorgan, Swords, Tallaght and Lucan.</p>
<p><span class="stars">★★★★★</span><br>5-Star Rated by Dublin Customers</p>
<ul><li><a href="/#reviews">Reviews</a></li><li><a href="%s" target="_blank" rel="noopener">Find us on Golden Pages</a></li></ul></div>
<div><h4>Roofing</h4><ul><li><a href="/roof-repair/">Roof Repairs</a></li><li><a href="/emergency-roof-repairs/">Emergency Roof Repairs</a></li><li><a href="/flat-roofs/">Flat Roofs</a></li><li><a href="/new-roofs/">New Roofs</a></li></ul></div>
<div><h4>Guttering &amp; Chimneys</h4><ul><li><a href="/guttering/">Guttering, Fascias &amp; Soffits</a></li><li><a href="/chimney-repair/">Chimney Repairs</a></li><li><a href="/gallery/">Gallery</a></li><li><a href="/roof-refurbishment-north-strand-dublin/">Recent project</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><h4>Areas</h4><ul>%s<li><a href="/areas/">All areas we cover</a></li></ul></div>
<div><h4>Contact</h4><ul class="f-contact"><li>%s<a href="%s">%s</a></li><li>%s<a href="%s" target="_blank" rel="noopener">WhatsApp %s</a></li><li>%s<a href="mailto:%s">%s</a></li><li>%s<span>24A Baggot Street Upper<br>Dublin, D04 N528</span></li><li>%s<span>All of Dublin – city &amp; county</span></li></ul>
<p class="f-btns"><a class="btn btn-red btn-sm" href="#quote">Get a free quote</a><a class="btn btn-wa btn-sm" href="%s" target="_blank" rel="noopener">%sWhatsApp us</a></p></div>
</div><div class="f-bot"><span>© <span id="yr">2026</span> Reputable Roofing · <a href="/privacy-policy/">Privacy Policy</a></span>
<a class="credit" href="https://almlabmarketing.com" target="_blank" rel="noopener">Website by <img src="https://almlabmarketing.com/almlab-credit.png" alt="AlmLab" loading="lazy"></a></div></div></footer>
%s<a class="wa-fab" href="%s" target="_blank" rel="noopener" aria-label="WhatsApp Reputable Roofing on %s">%s<span>WhatsApp us<small>%s</small></span></a>
<div class="mbar"><a class="btn btn-red" href="%s">%sCall now</a><a class="btn btn-wa" href="%s" target="_blank" rel="noopener">%sWhatsApp</a></div>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">%s</button><button class="p" aria-label="Previous">%s</button><img alt=""><button class="n" aria-label="Next">%s</button><div class="cnt"></div></div>
<script src="/assets/site.js?v=%s" defer></script>
</body></html>
''' % (GOLDEN, ''.join('<li><a href="%s">Roofers %s</a></li>' % (area_path(f), BY_SLUG[f][1].split(' & ')[0]) for f in FEATURED), ic('phone'), TEL_H, TEL, ic('wa'), WA, WA_NUM, ic('mail'), EMAIL, EMAIL, ic('pin'), ic('map'), WA, ic('wa'), ads_banner(), WA, WA_NUM, ic('wa'), WA_NUM, TEL_H, ic('phone'), WA, ic('wa'), ic('x'), ic('left'), ic('right'), V)


def qform(title='Get your free quote', sub='Tell us about the job and we’ll get straight back to you.', hid='quote', tag='h2', page=''):
    """The one quote form used on every page (hero + bottom of page): fixed labels, +353 fixed before the phone box."""
    opts = ''.join('<option>%s</option>' % e(x) for x in SERVICES)
    return '''<div class="qcard qshort rv z" id="%s"><%s>%s</%s><p>%s</p>
<form class="form qf" data-quote novalidate>
<input type="hidden" name="page" value="%s"><input class="hp" type="text" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="row row-tel"><div><label for="%s-n">Name</label><input id="%s-n" name="name" autocomplete="name" placeholder="Your name" maxlength="80" required></div>
<div><label for="%s-p">Phone</label><div class="tel"><span class="cc" aria-hidden="true">+353</span><input id="%s-p" name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="16" placeholder="85 123 4567" aria-label="Phone number, after +353" required></div></div></div>
<div><label for="%s-e">Email <small>(optional)</small></label><input id="%s-e" name="email" type="email" inputmode="email" autocomplete="email" maxlength="120" placeholder="you@example.com"></div>
<div class="row"><div><label for="%s-a">Town / area</label><input id="%s-a" name="area" autocomplete="address-level2" maxlength="60" placeholder="e.g. Rathmines"></div>
<div><label for="%s-s">What do you need?</label><select id="%s-s" name="service"><option value="">Choose…</option>%s</select></div></div>
<div><label for="%s-m">Details <small>(optional)</small></label><textarea id="%s-m" name="message" rows="2" maxlength="1500" placeholder="e.g. leak above the back bedroom"></textarea></div>
<p class="err" role="alert"></p>
<button class="btn btn-red btn-block" type="submit"><span>Send my free quote request</span> %s</button>
<button type="button" class="wa-alt" data-wa>%sor send it on WhatsApp instead</button>
</form>
<p class="form-note">%s Fully insured · <span class="stars">★★★★★</span> Google reviews · or call <a href="%s">%s</a></p></div>''' % (
        hid, tag, title, tag, sub, e(page), hid, hid, hid, hid, hid, hid, hid, hid, hid, hid, opts, hid, hid, ic('arrow', 'arr'), ic('wa'), ic('shield'), TEL_H, TEL)


def qform_short(title='Get your free quote', sub='Tell us about the job and we’ll get straight back to you.', hid='quote', tag='h2', page=''):
    return qform(title, sub, hid, tag, page)


def sec_head(eyebrow, title, lead=(), center=False, tag='h2', extra=''):
    return '<div class="sec-head%s rv">%s<%s class="h2">%s</%s>%s%s</div>' % (
        ' c' if center else '', '<p class="eyebrow">%s</p>' % eyebrow if eyebrow else '', tag, title, tag, ''.join('<p>%s</p>' % l for l in lead), extra)


def reviews(eyebrow='Reviews from our customers', title='Trusted by homeowners <em>across Dublin</em>', lead='Choosing someone to work on your roof is a big decision. See what customers have said about their experience with Reputable Roofing.', cls='paper'):
    cards = ''
    for i, (n, t) in enumerate(REVIEWS):
        cards += '<article class="rev"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“%s”</blockquote><footer><span class="av">%s</span><span><b>%s</b><small>Posted on Google</small></span>%s</footer></article>' % (e(t), e(n[0].upper()), e(n), G_LOGO)
    return '''<section class="sec %s" id="reviews"><div class="wrap"><div class="head-row">%s
<div class="rev-top rv"><a class="gbadge" href="%s" target="_blank" rel="noopener">%s<span><b>Excellent <span class="stars">★★★★★</span></b><small>Based on 39 Google reviews</small></span></a>
<div class="rev-nav"><button type="button" data-rev="-1" aria-label="Previous reviews">%s</button><button type="button" data-rev="1" aria-label="More reviews">%s</button></div></div></div>
<div class="rev-track rv" id="revs">%s</div></div></section>''' % (cls, sec_head(eyebrow, title, [lead]), GREV, G_LOGO, ic('left'), ic('right'), cards)


def areas(eyebrow, title, lead, groups, box_title, box_text, cls='light'):
    cards = ''
    for i, (n, p, chips) in enumerate(groups):
        cards += '<div class="area rv" style="--d:%d"><h3>%s%s</h3><p>%s</p><ul class="chips">%s</ul></div>' % (i, ic('pin'), n, p, ''.join('<li>%s</li>' % c for c in chips))
    return '''<section class="sec %s" id="areas"><div class="wrap">%s<div class="grid g4">%s</div>
<div class="addr rv"><div><h3>%s</h3><p>%s</p><address>%s<span>Reputable Roofing, 24A Baggot Street Upper, Dublin, D04 N528</span></address></div>
<div class="addr-btns"><a class="btn btn-red" href="%s">%sCall %s</a><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">View us on Google %s</a></div></div></div></section>''' % (
        cls, sec_head(eyebrow, title, [lead], center=True), cards, box_title, box_text, ic('pin'), TEL_H, ic('phone'), TEL, GMAP, ic('arrow', 'arr'))


def faq(eyebrow, title, lead, items, cls='paper'):
    return '<section class="sec %s" id="faq"><div class="wrap">%s<div class="faq">%s</div></div></section>' % (
        cls, sec_head(eyebrow, title, lead, center=True),
        ''.join('<details class="rv"%s><summary>%s</summary><div class="faq-a">%s</div></details>' % (' open' if i == 0 else '', e(f['q']), ''.join('<p>%s</p>' % a for a in f['a'])) for i, f in enumerate(items)))


def final_cta(eyebrow, title, lead, form_title, form_sub, page, bg='cta-bg'):
    return '''<section class="sec cta" id="contact"><div class="cta-bg" style="background-image:url(/assets/img/%s.webp)"></div><div class="wrap split">
<div>%s<div class="contact-list rv">
<a href="%s"><b>%s</b><span><small>Speak to the team</small>%s</span></a>
<a href="%s" target="_blank" rel="noopener"><b>%s</b><span><small>WhatsApp us</small>%s</span></a>
<a href="mailto:%s"><b>%s</b><span><small>Email</small>%s</span></a>
<div><b>%s</b><span><small>Reputable Roofing</small>24A Baggot Street Upper, Dublin, D04 N528</span></div></div></div>
%s</div></section>''' % (bg, sec_head(eyebrow, title, [lead]), TEL_H, ic('phone'), TEL, WA, ic('wa'), WA_NUM, EMAIL, ic('mail'), EMAIL, ic('pin'), qform(hid='quote2', tag='h3', page=page))


def cta_band(eyebrow, title, text):
    return '''<section class="sec cta" style="padding-block:clamp(48px,6vw,80px)"><div class="cta-bg" style="background-image:url(/assets/img/cta-bg.webp)"></div><div class="wrap band">
%s<div class="hero-btns rv"><a class="btn btn-red" href="%s">%sCall %s</a><a class="btn btn-ghost" href="#quote">Request a free quote %s</a></div></div></section>''' % (
        sec_head(eyebrow, title, [text]), TEL_H, ic('phone'), TEL, ic('arrow', 'arr'))


def accent(t):
    """colour the tail of a heading"""
    for sep in (' – ', ': ', ' in Dublin', ' Across ', ' across '):
        if sep in t:
            a, b = t.split(sep, 1)
            if sep in (' in Dublin',): return '%s <em>in Dublin%s</em>' % (a, b)
            if sep.strip().lower() == 'across': return '%s <em>%s %s</em>' % (a, sep.strip(), b)
            return '%s%s<em>%s</em>' % (a, sep, b)
    w = t.split(' ')
    if len(w) < 4: return t
    k = max(1, len(w) // 3)
    return ' '.join(w[:-k]) + ' <em>' + ' '.join(w[-k:]) + '</em>'


def write(path, body):
    out = os.path.join(SITE, path.strip('/'), 'index.html') if path != '/404.html' else os.path.join(SITE, '404.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf8').write(body)


# ---------------------------------------------------------------- service pages
CALLOUT = re.compile(r'^(not sure|want to|you don|roof leaking right now|clear |what our customers)', re.I)


def render_cards(cards, dark):
    out = ''
    cards = [c for c in cards if c['p'] or c['li'] or c['img'] or c['num']]
    if len(cards) == 1 and cards[0]['img'] and not cards[0]['tag']:
        c = cards[0]; l = (c['links'] or [{'href': '/gallery/', 'text': 'See our work'}])[0]
        return '<a class="proj rv" href="%s" style="text-decoration:none;background:var(--navy-2)"><div class="proj-img">%s</div><div class="proj-b"><p class="eyebrow">%s</p><h3>%s</h3>%s<span class="more">%s %s</span></div></a>' % (
            l['href'], img(name_of(c['img']['file']), c['img']['alt'], sizes='(max-width:980px) 92vw, 640px'), c['p'][0] if len(c['p']) > 1 else 'Recent project', c['title'], ''.join('<p>%s</p>' % p for p in c['p'][1:] or c['p']), e(l['text']), ic('arrow'))
    steps = [c for c in cards if c['num']]
    rest = [c for c in cards if not c['num']]
    callouts = [c for c in rest if CALLOUT.match(html.unescape(c['title']))]
    rest = [c for c in rest if c not in callouts]
    if steps:
        for c in [c for c in rest if not c['li'] and not c['tag']]:
            rest.remove(c)
            out += '<div class="sec-head rv" style="margin-bottom:26px"><h3 style="font-size:24px;font-weight:800;margin-bottom:10px">%s</h3>%s</div>' % (c['title'], ''.join('<p>%s</p>' % p for p in c['p'] if len(p) > 30))
    opts = [c for c in rest if c['tag']]
    plain = [c for c in rest if not c['tag']]
    if plain:
        lists = any(c['li'] for c in plain)
        n = len(plain)
        g = 'g2' if (lists and n in (2, 4)) or n == 2 else 'g3' if n % 3 == 0 or n > 4 else 'g4' if n == 4 else 'g2'
        if n == 1: g = ''
        out += '<div class="grid %s">' % g
        for i, c in enumerate(plain):
            im = '<div class="card-img">%s</div>' % img(name_of(c['img']['file']), c['img']['alt'], thumb=False, sizes='(max-width:680px) 92vw, 560px') if c['img'] else ''
            li = '<ul class="tick">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (ic('check'), x) for x in c['li']) if c['li'] else ''
            lk = ''.join('<a class="more" href="%s">%s %s</a>' % (l['href'], e(l['text']), ic('arrow')) for l in c['links'])
            out += '<div class="card rv" style="--d:%d">%s%s<h3>%s</h3>%s%s%s</div>' % (i % 3, im, '' if im else '<span class="ico">%s</span>' % ic(icon_for(html.unescape(c['title']))), c['title'], ''.join('<p>%s</p>' % p for p in c['p']), li, lk)
        out += '</div>'
    if opts:
        out += '<div class="grid g2"%s>' % (' style="margin-top:20px"' if plain else '')
        for i, c in enumerate(opts):
            im = '<div class="card-img">%s</div>' % img(name_of(c['img']['file']), c['img']['alt'], sizes='(max-width:680px) 92vw, 590px') if c['img'] else ''
            spec = all(x.startswith('<strong>') for x in c['li']) and c['li']
            li = '<ul class="%s">%s</ul>' % ('spec' if spec else 'tick', ''.join('<li>%s</li>' % (x.replace('</strong> ', '</strong><span>') + '</span>' if spec else ic('check') + '<span>%s</span>' % x) for x in c['li'])) if c['li'] else ''
            lk = ''.join('<a class="more" href="%s"%s>%s %s</a>' % (l['href'], ' target="_blank" rel="noopener"' if l['href'].startswith('http') else '', e(l['text']), ic('arrow')) for l in c['links'])
            ps = c['p'][:1] + (['<small>%s</small>' % ' '.join(c['p'][1:])] if len(c['p']) > 1 else [])
            out += '<div class="card rv" style="--d:%d">%s<span class="tag">%s</span><h3>%s</h3>%s%s%s</div>' % (i, im, c['tag'], c['title'], ''.join('<p>%s</p>' % p for p in ps), li, lk)
        out += '</div>'
    if steps:
        out += '<div class="steps%s"%s>' % (' n3' if len(steps) in (3, 5, 6) else '', ' style="margin-top:20px"' if (plain or opts) else '')
        for i, c in enumerate(steps):
            out += '<div class="step rv" style="--d:%d"><span class="num">%s</span><h3>%s</h3>%s</div>' % (i % 4, c['num'].zfill(2), c['title'], ''.join('<p>%s</p>' % p for p in c['p']))
        out += '</div>'
    for c in callouts:
        out += '<div class="addr rv"><div><h3>%s</h3>%s</div><div class="addr-btns"><a class="btn btn-red" href="%s">%sCall %s</a><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">%sWhatsApp photos</a></div></div>' % (
            c['title'], ''.join('<p>%s</p>' % p for p in c['p'][-1:]), TEL_H, ic('phone'), TEL, WA, ic('wa'))
    return out


def service_page(slug):
    d = C[slug]; S = d['sections']; path = '/%s/' % slug
    hero = S[0]
    h1 = hero['title']
    form_title = next((re.sub(r'</?strong>', '', x) for x in hero['lead'] + hero['notes'] if re.match(r'(<strong>)?(Or )?Request', x)), 'Request a free quote')
    form_sub = next((x for x in hero['lead'][1:] if x.startswith(('Tell us', 'Unless'))), 'Tell us what’s happening and our team will get back to you as soon as possible.')
    emergency = slug == 'emergency-roof-repairs'
    hero_img = name_of(hero['imgs'][0]['file']) if hero['imgs'] else 'hero'
    if emergency: hero_img = 'hero'
    crumb = html.unescape(re.split(r' – | \| ', h1)[0]) if not emergency else 'Emergency Roof Repairs'
    body = '''<body>%s<main id="main">
<section class="hero hero-sub"><div class="hero-bg" style="background-image:url(/assets/img/%s.webp)"></div><div class="wrap hero-grid"><div>
<nav class="crumbs rv" aria-label="Breadcrumb"><a href="/">Home</a><span>›</span><span>%s</span></nav>
<p class="eyebrow rv">%s</p><h1 class="split-w">%s</h1><p class="lead rv" style="--d:2">%s</p>%s
<div class="hero-btns rv" style="--d:4"><a class="btn btn-red" href="%s">%s%s</a><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">%sWhatsApp for a free quote</a></div>
<p class="rv" style="--d:5;margin:22px 0 0"><a class="pill" href="%s" target="_blank" rel="noopener"><span class="stars">★★★★★</span>%s</a></p></div>
%s</div></section>
%s
''' % (header(path), hero_img, e(crumb), hero['eyebrow'], accent(h1), hero['lead'][0], '<div class="rv" style="--d:3">%s</div>' % checks(hero['checks']),
       TEL_H, ic('phone'), 'Call %s for emergency help' % TEL if emergency else 'Call the team – %s' % TEL, WA, ic('wa'), GREV,
       'Trusted by Dublin homeowners' if emergency else '5-Star Rated by Dublin Customers',
       qform(page=crumb),
       TRUST)
    faqs = []
    flip = 0
    for s in S[1:]:
        title = accent(s['title'])
        low = html.unescape(s['title']).lower()
        if s['faqs']:
            faqs = s['faqs']; body += faq(s['eyebrow'], title, s['lead'][:1], s['faqs']); continue
        if s['widget'] or 'trusted by' in low:
            body += reviews(s['eyebrow'] or 'Reviews from our customers', title, s['lead'][0] if s['lead'] else ''); continue
        if s is S[-1]:
            ft = next((c['title'] for c in s['cards']), None) or next((x for x in s['lead'] if x.startswith(('Request', 'Or Request'))), form_title)
            body += final_cta(s['eyebrow'], title, s['lead'][0], ft.replace('Or Request', 'Request'), form_sub, crumb); continue
        area_cards = [c for c in s['cards'] if c['li']]
        if s['eyebrow'].lower().startswith('areas'):
            if area_cards:
                box = next((c for c in s['cards'] if not c['li']), None)
                body += areas(s['eyebrow'], title, s['lead'][0], AREAS, box['title'] if box else 'Not sure if we cover your area?', box['p'][1] if box and len(box['p']) > 1 else 'Call our team and we’ll confirm.')
            else:
                body += '<section class="sec light" id="areas"><div class="wrap">%s<ul class="chips rv" style="justify-content:center;max-width:860px;margin-inline:auto">%s</ul><div class="addr rv" style="margin-top:40px"><div><h3>Not sure if we cover your area?</h3><p>Call us and we’ll let you know whether we can help. No additional charge for an emergency call-out.</p></div><div class="addr-btns"><a class="btn btn-red" href="%s">%sCall %s for emergency help</a></div></div></div></section>' % (
                    sec_head(s['eyebrow'], title, s['lead'][:1], center=True), ''.join('<li>%s</li>' % c for c in s['checks']), TEL_H, ic('phone'), TEL)
            continue
        has_steps = sum(1 for c in s['cards'] if c['num']) >= 3
        cls = 'dark' if has_steps and len(s['imgs']) < 2 else ('paper' if flip % 2 else 'light'); flip += 0 if cls == 'dark' else 1
        logos = [i for i in s['imgs'] if 'logo' in i['file'].lower()]
        imgs = [i for i in s['imgs'] if i not in logos]
        lead = s['lead'][:]
        # the first short "label" lines in a lead are sub-labels: fold them into bold intro
        lead = [('<strong>%s</strong>' % l if len(html.unescape(l)) < 40 and not l.endswith('.') else l) for l in lead]
        merged = []
        for l in lead:
            if merged and merged[-1].startswith('<strong>') and merged[-1].endswith('</strong>') and not l.startswith('<strong>'): merged[-1] += ' — ' + l
            else: merged.append(l)
        lead = [l for l in merged if not (l.startswith('<strong>') and l.endswith('</strong>'))]
        chk = '<div class="rv">%s</div>' % checks(s['checks'], 'two') if s['checks'] else ''
        links = '<div class="cta-row rv">%s</div>' % ''.join('<a class="btn btn-line btn-sm" href="%s">%s %s</a>' % (l['href'], e(l['text']), ic('arrow', 'arr')) for l in s['links']) if s['links'] else ''
        if cls == 'dark': links = links.replace('btn-line', 'btn-ghost')
        notes = ''.join('<div class="note rv"><p>%s</p></div>' % n for n in s['notes'] if len(n) > 40)
        inner = ''
        if len(imgs) == 1:
            im = imgs[0]
            inner += '<div class="split" style="margin-bottom:clamp(34px,4vw,54px)"><div>%s%s%s</div><div class="fig-col frame rv r"><div class="fig">%s</div></div></div>' % (
                sec_head(s['eyebrow'], title, lead).replace('class="sec-head rv"', 'class="sec-head rv" style="margin-bottom:0"'), chk, links, img(name_of(im['file']), im['alt'] or html.unescape(s['title']), sizes='(max-width:980px) 92vw, 580px'))
        else:
            inner += sec_head(s['eyebrow'], title, lead, center=not imgs and not s['links']) + chk + (links if not s['cards'] else '')
            if imgs:
                names = list(dict.fromkeys(name_of(i['file']) for i in imgs))
                alts = {name_of(i['file']): i['alt'] for i in imgs}
                inner += '<div class="strip%s rv" data-lb style="margin-bottom:%s">%s</div>' % (' n5' if len(names) == 5 else '', '34px' if s['cards'] else '0',
                    ''.join('<a href="/assets/img/%s.webp">%s</a>' % (n, img(n, alts[n] or html.unescape(s['title']), thumb=True)) for n in names))
        inner += render_cards(s['cards'], cls == 'dark') + notes
        for i in logos: inner += '<p class="rv" style="margin:26px 0 0">%s</p>' % img(name_of(i['file']), i['alt']).replace('<img ', '<img style="height:64px;width:auto" ')
        if s['cards'] and len(imgs) != 1 and s['links']: inner += links
        body += '<section class="sec %s"><div class="wrap">%s</div></section>\n' % (cls, inner)
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}, {"@type": "ListItem", "position": 2, "name": crumb, "item": DOMAIN + path}]},
          {"@context": "https://schema.org", "@type": "Service", "name": crumb, "provider": {"@id": DOMAIN + "/#business"}, "areaServed": "Dublin", "url": DOMAIN + path}]
    if faqs: ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f['q'], "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', ' '.join(f['a']))}} for f in faqs]})
    title = 'Emergency Roof Repairs Dublin | Reputable Roofing' if emergency else d['title']
    desc = d['desc'] or re.sub('<[^>]+>', '', hero['lead'][0])[:158]
    write(path, head(title, desc, path, ld=ld) + body + '</main>' + footer())


from pages import build_pages  # noqa: E402

if __name__ == '__main__':
    for slug in C: service_page(slug)
    build_pages(globals())
    build_areas(globals())
    print('built')
