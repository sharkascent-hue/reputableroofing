"""Local SEO pages: /areas/ hub, four Dublin region pages and one page per neighbourhood.
Each neighbourhood carries its own copy about the housing and the roofing work typical there."""

REGIONS = {
    'dublin-city': ('Dublin city', 'Dublin City', 'Roofing across central Dublin', 'From the cottages of Stoneybatter and Smithfield to the Georgian houses around Mountjoy, the Docklands and the canal-side terraces of Portobello, central Dublin roofs are older, closer together and harder to reach. We plan access carefully, work tidily on tight streets and keep neighbours informed.'),
    'south-dublin': ('South Dublin', 'South Dublin', 'Roofing across the south side', 'Our base on Baggot Street Upper puts us minutes from Ballsbridge, Ranelagh and Rathmines. South Dublin has a lot of red-brick period housing with natural slate, ornate chimneys and hidden valley gutters – roofs that reward careful, like-for-like repairs.'),
    'north-dublin': ('North Dublin', 'North Dublin', 'Roofing across the north side', 'From the Victorian seafront houses of Clontarf to the red-brick terraces of Drumcondra, Phibsborough and North Strand, we repair and replace roofs right across the north side – including the North Strand roof refurbishment in our project gallery.'),
    'west-dublin': ('West Dublin', 'West Dublin', 'Roofing across west Dublin', 'West Dublin is mostly 20th-century and modern estate housing – concrete-tiled semis, extensions with flat roofs, and uPVC fascias and gutters. We handle repairs, re-roofs, flat roofs and roofline replacement across Crumlin, Walkinstown, Tallaght, Citywest and out to Clonee.'),
}

# slug, name, district, region, hero image, intro, typical work paragraph, jobs, nearby
AREAS_DATA = [
 ('ballsbridge', 'Ballsbridge', 'Dublin 4', 'south-dublin', 'roof-repair-2',
  'Ballsbridge is on our doorstep – our office is on Baggot Street Upper – so we can usually get to you quickly. The area is known for substantial Victorian and Edwardian red-brick houses, many with natural slate roofs, tall chimney stacks and lead-lined valleys and parapet gutters.',
  'On period houses like these the most common problems we see are slipped or cracked slates, worn lead valleys, failing flashing around chimneys and blocked hidden gutters behind parapet walls. We repair like-for-like where we can, so the roof keeps its original character.',
  ['Natural slate repairs and re-slating', 'Lead valleys, flashing and parapet gutters', 'Chimney repointing and flaunching', 'Leak tracing on period roofs'],
  ['donnybrook', 'clonskeagh', 'blackrock', 'sandymount', 'ranelagh']),
 ('donnybrook', 'Donnybrook', 'Dublin 4', 'south-dublin', 'roof-repair-3',
  'Donnybrook mixes large Victorian and Edwardian homes with 1930s semi-detached houses and newer apartment schemes. Being a few minutes from our Baggot Street base, it is one of the areas we cover most often.',
  'Older houses here often need slate and ridge repairs, chimney work and lead flashing renewed, while the 1930s homes commonly have tired concrete tiles, perished ridge mortar and original fascias that are ready for replacement.',
  ['Slate and tile roof repairs', 'Ridge and hip re-bedding', 'Chimney and flashing repairs', 'Fascia, soffit and gutter replacement'],
  ['ballsbridge', 'ranelagh', 'sandymount', 'rathgar']),
 ('sandymount', 'Sandymount', 'Dublin 4', 'south-dublin', 'north-strand-finished-slate-roof-velux-detail',
  'Sandymount is a seaside village of Victorian terraces, red-brick period homes and cottages. Being right on the bay, roofs here take the brunt of easterly winds and salty air.',
  'Coastal exposure means we regularly deal with storm-lifted slates, wind-damaged ridges, corroded fixings and gutters that struggle in driving rain. Getting small problems fixed early stops them turning into ceiling damage.',
  ['Storm damage repairs', 'Slipped and missing slates', 'Ridge capping and repointing', 'Gutter repairs and replacement'],
  ['irishtown', 'ballsbridge', 'donnybrook']),
 ('irishtown', 'Irishtown & Ringsend', 'Dublin 4', 'south-dublin', 'roof-photo-3',
  'Irishtown and Ringsend are full of compact terraced houses and cottages, many over a century old, on narrow streets close to the river and the bay.',
  'Small terraced roofs here often need slate repairs, re-bedded ridges, chimney repointing and new flashing where the roof meets a neighbour’s party wall. We plan access and scaffolding to suit the tight streets.',
  ['Terrace roof repairs', 'Party wall and chimney flashing', 'Re-roofing small cottages', 'Gutter and downpipe repairs'],
  ['docklands', 'sandymount', 'ballsbridge', 'portobello']),
 ('ranelagh', 'Ranelagh', 'Dublin 6', 'south-dublin', 'roof-repair-4',
  'Ranelagh’s streets are lined with Victorian red-brick terraces, mews houses and larger period homes, many with natural slate roofs and decorative chimneys.',
  'Typical work here includes slate repairs, renewing lead valleys and flashing, rebuilding or repointing chimneys and sorting leaks on rear returns and flat-roofed extensions.',
  ['Period slate roof repairs', 'Rear return and extension flat roofs', 'Chimney repointing and rebuilds', 'Lead valleys and flashing'],
  ['rathmines', 'ballsbridge', 'donnybrook', 'portobello']),
 ('rathmines', 'Rathmines', 'Dublin 6', 'south-dublin', '2023-02-03-at-08-30-07-2-2',
  'Rathmines has some of Dublin’s best-known Victorian red-brick streets, with many large houses divided into flats. That means big slate roofs, multiple chimney stacks and plenty of valleys and gutters to look after.',
  'In multi-unit period houses a single slipped slate or blocked valley can affect several flats, so we focus on finding the source of a leak quickly and fixing it properly. We also carry out larger re-roofs and chimney work for landlords and management companies.',
  ['Leak tracing and repairs', 'Re-roofing period houses', 'Chimney stack repairs', 'Valley gutter clearing and repairs'],
  ['portobello', 'ranelagh', 'rathgar', 'harolds-cross']),
 ('rathgar', 'Rathgar', 'Dublin 6', 'south-dublin', 'roof-repair-5',
  'Rathgar is known for large Victorian and Edwardian red-brick houses on wide, leafy roads – homes with substantial slate roofs, bay windows and prominent chimneys.',
  'These roofs often need careful like-for-like slate repairs, new lead work around chimneys and bays, ridge re-bedding and, eventually, a full re-slate using quality natural slate.',
  ['Natural slate re-roofing', 'Bay window and porch roofs', 'Chimney flashing and lead work', 'Ridge re-bedding'],
  ['rathmines', 'rathfarnham', 'churchtown', 'terenure', 'harolds-cross']),
 ('terenure', 'Terenure', 'Dublin 6W', 'south-dublin', '2023-02-03-at-08-30-07-3-2',
  'Terenure has a mix of Victorian red-brick and a large number of 1930s semi-detached houses, many now extended to the back with flat or low-pitch roofs.',
  'We are regularly asked to repair concrete tile roofs, re-bed loose ridge tiles, replace tired fascias and soffits, and repair or replace felt flat roofs on extensions.',
  ['Concrete tile roof repairs', 'Flat roof repairs on extensions', 'Ridge and hip tile repairs', 'Fascias, soffits and guttering'],
  ['rathgar', 'harolds-cross', 'kimmage', 'rathmines']),
 ('harolds-cross', 'Harold’s Cross', 'Dublin 6W', 'south-dublin', 'roof-photo-4',
  'Harold’s Cross is made up of Victorian red-brick terraces, small cottages and some newer developments around the canal and Mount Jerome.',
  'Common jobs here are slate and ridge repairs on terraces, chimney repointing, new lead flashing against party walls and replacing worn gutters and downpipes.',
  ['Terraced roof repairs', 'Chimney repointing', 'Flashing against party walls', 'Gutters and downpipes'],
  ['rathmines', 'terenure', 'kimmage', 'portobello']),
 ('kimmage', 'Kimmage', 'Dublin 12', 'west-dublin', 'roof-photo-5',
  'Much of Kimmage was built by Dublin Corporation in the 1930s and 1940s – solid terraced and semi-detached homes that are now reaching the age where their original roofs need attention.',
  'We see a lot of worn concrete tiles, perished ridge mortar, failing felt underlay and leaking flat-roofed extensions here. Where the roof is past repairing, we strip and re-roof with a modern breathable membrane.',
  ['Re-roofing older homes', 'Concrete tile repairs', 'Extension flat roofs', 'Ridge capping and pointing'],
  ['crumlin', 'terenure', 'harolds-cross', 'rathfarnham', 'lucan']),
 ('crumlin', 'Crumlin', 'Dublin 12', 'west-dublin', '01-27-2',
  'Crumlin is one of Dublin’s largest early Corporation housing areas, with rows of 1930s terraced and semi-detached homes, many since extended.',
  'Roofs of this age often need re-bedded ridges, replacement tiles, new underlay or a full re-roof, as well as new fascias, soffits and gutters.',
  ['Full roof replacements', 'Tile and ridge repairs', 'Flat roof extensions', 'uPVC fascias and soffits'],
  ['kimmage', 'walkinstown', 'rialto']),
 ('walkinstown', 'Walkinstown', 'Dublin 12', 'west-dublin', '2023-02-03-at-08-30-07-8',
  'Walkinstown is largely made up of mid-20th-century semi-detached and terraced houses, many with concrete tile roofs, original chimneys and rear extensions.',
  'Typical jobs include tile and ridge repairs, chimney flashing renewal, flat roof replacement on extensions and roofline upgrades.',
  ['Roof tile repairs', 'Chimney flashing', 'Flat roof replacement', 'Gutter repairs'],
  ['crumlin', 'kimmage', 'tallaght']),
 ('rialto', 'Rialto', 'Dublin 8', 'dublin-city', 'img-2962',
  'Rialto is known for its rows of red-brick artisans’ cottages built by the Dublin Artisans’ Dwellings Company in the late 1800s, alongside later terraces near the canal.',
  'These small, low roofs are often original. We repair and replace slates, renew flashing where cottages meet, repoint chimneys and replace old cast-iron or leaking gutters.',
  ['Cottage roof repairs and re-roofs', 'Chimney repointing', 'Flashing and lead work', 'Gutter replacement'],
  ['portobello', 'crumlin', 'stoneybatter']),
 ('portobello', 'Portobello', 'Dublin 8', 'dublin-city', 'roof-repair-1',
  'Portobello’s canal-side streets are lined with Victorian terraces and cottages, many of them with original natural slate roofs and shared chimney stacks.',
  'We carry out slate repairs, chimney stack repointing, lead valley and flashing renewal, and re-roofing for homeowners and landlords around the canal.',
  ['Slate roof repairs', 'Shared chimney stacks', 'Valleys and flashing', 'Re-roofing terraces'],
  ['rathmines', 'rialto', 'docklands', 'harolds-cross']),
 ('stoneybatter', 'Stoneybatter', 'Dublin 7', 'dublin-city', '2023-02-03-at-08-30-20-2',
  'Stoneybatter is full of small red-brick artisans’ cottages and terraces on narrow streets, with many homes over a hundred years old.',
  'Access is tight here, so we plan scaffolding and materials around the street. Typical work is slate repairs, small re-roofs, chimney repointing and flashing where the roofs step down the terrace.',
  ['Cottage re-roofs', 'Slate and ridge repairs', 'Chimney work', 'Stepped flashing'],
  ['smithfield', 'mountjoy', 'phibsborough', 'rialto']),
 ('smithfield', 'Smithfield', 'Dublin 7', 'dublin-city', 'roof-repair-5',
  'Smithfield and the streets around Arran Quay and Queen Street mix older terraced houses and cottages with newer apartment buildings around the market square – right next door to Stoneybatter.',
  'On the older homes we repair slates, ridges and chimneys; on apartment blocks and extensions we repair and replace flat roofs, parapet gutters and outlets that block and overflow.',
  ['Slate and ridge repairs', 'Flat roof repairs', 'Parapet gutters and outlets', 'Chimney repairs'],
  ['stoneybatter', 'mountjoy', 'phibsborough', 'docklands']),
 ('mountjoy', 'Mountjoy', 'Dublin 1 & 7', 'dublin-city', 'roof-repair-3',
  'Around Mountjoy Square, Gardiner Street and the North Circular Road you’ll find Georgian houses – many now divided into flats – alongside Victorian red-brick terraces near Mountjoy and Phibsborough.',
  'Georgian houses here usually have “butterfly” valley roofs hidden behind the parapet, drained by lead-lined gutters. When those gutters or outlets block or crack, water ends up in the top-floor flat. We clear and reline valley and parapet gutters, repair slates and lead, and repoint tall chimney stacks.',
  ['Valley (butterfly) roof repairs', 'Parapet and lead-lined gutters', 'Chimney stack repointing', 'Leak tracing in flats'],
  ['stoneybatter', 'smithfield', 'phibsborough', 'north-strand', 'docklands']),
 ('docklands', 'Docklands', 'Dublin 1 & 2', 'dublin-city', 'liquid-rubber-flat-roof-web',
  'The Docklands on both sides of the Liffey – North Wall, Spencer Dock, Grand Canal Dock and the streets around them – combine modern apartment and office buildings with older terraced homes and converted warehouses.',
  'Newer buildings here mostly have flat roofs, balconies and box gutters, so we repair and replace flat roof membranes, clear and reline gutters and outlets, and renew lead flashing. On the older terraces and cottages nearby we repair slates, ridges and chimneys.',
  ['Flat roof repairs and replacements', 'Box and parapet gutters', 'Lead flashing', 'Slate repairs on older terraces'],
  ['irishtown', 'north-strand', 'mountjoy', 'portobello']),
 ('phibsborough', 'Phibsborough', 'Dublin 7', 'north-dublin', 'roof-photo-3',
  'Phibsborough has Victorian red-brick terraces, larger period houses near the canal and many homes divided into flats.',
  'We regularly repair slates and ridges, chimneys and valleys on these older roofs, and trace leaks in multi-unit buildings where water can travel a long way before it shows.',
  ['Leak tracing', 'Slate repairs', 'Chimney repairs', 'Valley and gutter repairs'],
  ['mountjoy', 'stoneybatter', 'drumcondra', 'north-strand']),
 ('drumcondra', 'Drumcondra', 'Dublin 9', 'north-dublin', 'roof-repair-3',
  'Drumcondra combines Victorian and Edwardian red-brick terraces with 1920s–30s houses, close to Croke Park and the Tolka.',
  'Typical work includes slate repairs and re-slating, chimney repointing and lead work, and replacing old fascias, soffits and gutters.',
  ['Slate repairs and re-slating', 'Chimney lead work', 'Fascias and soffits', 'Gutter replacement'],
  ['phibsborough', 'north-strand', 'clontarf']),
 ('north-strand', 'North Strand', 'Dublin 3', 'north-dublin', 'north-strand-finished-slate-roof-velux-windows',
  'North Strand is home to long rows of red-brick terraces around the Five Lamps and the Royal Canal – and it is where we completed the roof refurbishment featured in our project gallery.',
  'On that job we stripped an ageing, leaking roof, fitted a new breathable membrane, treated battens and new slates, and replaced both roof windows with new VELUX windows and flashing kits. Many terraces nearby are reaching the same stage.',
  ['Full roof refurbishments', 'VELUX roof windows', 'Slate repairs', 'Chimney and flashing work'],
  ['docklands', 'mountjoy', 'clontarf', 'drumcondra']),
 ('clontarf', 'Clontarf', 'Dublin 3', 'north-dublin', 'roof-repair-2',
  'Clontarf’s seafront and side roads have large Victorian and Edwardian houses alongside 1930s and later semi-detached homes, all exposed to wind off Dublin Bay.',
  'We often deal with storm-damaged slates and tiles, loose ridges, chimney flashing and gutters overwhelmed by driving rain on the coast road.',
  ['Storm damage repairs', 'Slate and tile repairs', 'Chimney flashing', 'Guttering'],
  ['north-strand', 'drumcondra']),
 ('dundrum', 'Dundrum', 'Dublin 14', 'south-dublin', '2023-02-03-at-08-30-07-4',
  'Dundrum mixes older village houses with large estates of 1950s–1980s semi-detached homes, many now extended.',
  'Typical work includes concrete tile and ridge repairs, flat roof replacement on extensions and garages, and new fascias, soffits and gutters.',
  ['Tile and ridge repairs', 'Garage and extension flat roofs', 'Roofline replacement', 'Re-roofing'],
  ['churchtown', 'goatstown', 'sandyford', 'kilmacud', 'rathfarnham']),
 ('kilmacud', 'Kilmacud', 'Co. Dublin', 'south-dublin', 'flat-roof-gallery-1',
  'Kilmacud and the surrounding Stillorgan area are mostly 1950s–70s semi-detached homes, many with flat-roofed garages and extensions.',
  'We regularly replace old felt flat roofs, repair concrete tile roofs, re-bed ridges and upgrade tired fascias and gutters here.',
  ['Flat roof replacement', 'Concrete tile repairs', 'Ridge re-bedding', 'Fascias and gutters'],
  ['stillorgan', 'mount-merrion', 'dundrum', 'goatstown']),
 ('tallaght', 'Tallaght', 'Dublin 24', 'west-dublin', '2023-02-03-at-08-30-18',
  'Tallaght grew quickly from the 1970s, so most homes are estate houses with concrete tile roofs, porch canopies and, often, extensions.',
  'Roofs of this age commonly need ridge and verge repairs, replacement tiles, porch and extension flat roofs and new uPVC fascias and soffits.',
  ['Ridge and verge repairs', 'Porch and extension roofs', 'uPVC fascias and soffits', 'Tile replacement'],
  ['citywest', 'lucan', 'rathfarnham', 'walkinstown']),
 ('citywest', 'Citywest', 'Dublin 24', 'west-dublin', 'liquid-rubber-flat-roof-web',
  'Citywest and Saggart are mostly modern estates and apartment schemes built from the late 1990s onwards.',
  'Even newer roofs can suffer from dry verge and ridge failures, storm-lifted tiles, blocked gutters and leaking flat roofs over balconies and extensions. We repair these and handle flat roofs with modern systems.',
  ['Dry verge and ridge repairs', 'Storm-lifted tiles', 'Flat roof systems', 'Gutter cleaning and repairs'],
  ['tallaght', 'clonee']),
 ('clonee', 'Clonee', 'Dublin 15 & Meath border', 'west-dublin', 'roof-photo-4',
  'Clonee, on the Dublin–Meath border, is mostly newer housing estates along with older village homes.',
  'Typical jobs are storm repairs, dry verge and ridge fixes, gutter and fascia repairs, and flat roofs on extensions and garages.',
  ['Storm repairs', 'Verge and ridge fixes', 'Fascias and gutters', 'Extension flat roofs'],
  ['citywest']),
]
from areas_new import NEW_AREAS, NEW_REGIONS, OWNER_AREAS  # noqa: E402
_order = ['south-dublin', 'south-county-dublin', 'dublin-city', 'north-dublin', 'north-county-dublin', 'west-dublin']
REGIONS = {k: {**REGIONS, **NEW_REGIONS}[k] for k in _order}
AREAS_DATA = AREAS_DATA + NEW_AREAS
BY_SLUG = {a[0]: a for a in AREAS_DATA}
# the areas the business works most – shown first in the menu, home page and footer
FEATURED = ['dun-laoghaire', 'blackrock', 'dundrum', 'rathfarnham', 'stillorgan', 'swords']
FEATURED_TXT = 'Ballsbridge, Blackrock, Dún Laoghaire, Dalkey, Dundrum, Rathfarnham, Stillorgan, Swords and Tallaght'


def area_path(slug):
    return '/roofers-%s/' % slug


def owner_link(s):
    if s.startswith('region:'):
        r = s.split(':', 1)[1]
        return '/roofers-%s/' % r, REGIONS[r][0]
    return area_path(s), BY_SLUG[s][1]


def owner_chips():
    return '<ul class="chips links">%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % (h, e(n)) for h, n in map(owner_link, OWNER_AREAS))


def owner_groups():
    """The owner's areas grouped by region, as (title, text, [links]) for the home and service pages."""
    out = []
    for r, (rname, _, sub, _i) in REGIONS.items():
        links = ['<a href="%s">%s</a>' % (area_path(s), e(BY_SLUG[s][1])) for s in OWNER_AREAS if not s.startswith('region:') and BY_SLUG[s][3] == r]
        if r == 'north-county-dublin':
            links.insert(0, '<a href="/roofers-north-county-dublin/">North County Dublin</a>')
        if links:
            out.append((rname, sub + '.', links))
    return out


def build_areas(g):
    globals().update(g)
    import pages
    globals()['sub_hero'] = pages.sub_hero
    for a in AREAS_DATA: area_page(a)
    for r in REGIONS: region_page(r)
    hub()


def _svc_tiles(where):
    svc = [('Roof repairs', 'Leaks, slipped slates, broken tiles and storm damage traced and fixed properly.', '/roof-repair/', '2023-02-03-at-08-30-07-4'),
           ('Emergency roof repairs', '24-hour support when water is coming in and it can’t wait.', '/emergency-roof-repairs/', 'roof-repair-4'),
           ('New roofs & re-roofing', 'Full strip and re-roof with new membrane, battens and slates or tiles.', '/new-roofs/', '2023-02-03-at-08-30-08-5'),
           ('Flat roofs', 'Flat roof repairs and replacements for extensions, garages and dormers.', '/flat-roofs/', 'service16-1'),
           ('Chimney repairs', 'Repointing, flaunching, rebuilds and lead flashing around chimneys.', '/chimney-repair/', '01'),
           ('Guttering, fascias & soffits', 'Gutter repairs, new uPVC fascias, soffits and downpipes.', '/guttering/', '2023-02-03-at-08-30-07-8')]
    return ''.join('<a class="svc rv" style="--d:%d" href="%s">%s<span class="n">0%d</span><h3>%s</h3><p>%s</p><span class="more">%s in %s %s</span></a>' % (
        i % 3, h, img(im, '%s in %s' % (t, where), thumb=True), i + 1, e(t), p, e(t), e(where), ic('arrow')) for i, (t, p, h, im) in enumerate(svc))


def _chips(slugs):
    return '<ul class="chips links">%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % (area_path(s), e(BY_SLUG[s][1])) for s in slugs)


EXPECT = [('shield', 'Fully insured', 'Public liability insurance on every job.'),
          ('doc', 'Free written quotes', 'Know the work and the cost before you decide.'),
          ('clock', '24-hour support', 'Urgent leaks and storm damage looked after.'),
          ('users', 'Guild of Master Craftsmen', 'Certificate of Quality & Service, membership no. 22588.')]


def _expect():
    return '<div class="grid g4">%s</div>' % ''.join('<div class="card rv" style="--d:%d"><span class="ico">%s</span><h3>%s</h3><p>%s</p></div>' % (i, ic(k), t, p) for i, (k, t, p) in enumerate(EXPECT))


def _crumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(items)]}


def _faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', ' '.join(a))}} for q, a in items]}


def area_page(a):
    slug, name, dist, reg, bg, intro, typical, jobs, near = a
    rname = REGIONS[reg][0]
    path = area_path(slug)
    where = name
    faqs = [('Do you cover %s?' % name, ['Yes. We carry out roof repairs, new roofs, flat roofs, chimney repairs and guttering in %s (%s) and the surrounding areas. Call <a href="%s">%s</a> or send the form and we’ll get straight back to you.' % (name, dist, TEL_H, TEL)]),
            ('What roofing work do you most often do in %s?' % name, [typical]),
            ('Can you come out quickly for a leak in %s?' % name, ['We offer 24-hour support for urgent roofing problems. If water is coming in, call us and we’ll advise on the next step and arrange to make the roof safe as soon as possible.']),
            ('Do you give free quotes in %s?' % name, ['Yes – we provide free, no-obligation written quotes so you know exactly what work is recommended and what it will cost before anything goes ahead.'])]
    faq_html = '<section class="sec paper" id="faq"><div class="wrap">%s<div class="faq">%s</div></div></section>' % (
        sec_head('Questions', 'Roofing in %s – <em>common questions</em>' % e(name), center=True),
        ''.join('<details class="rv"%s><summary>%s</summary><div class="faq-a">%s</div></details>' % (' open' if i == 0 else '', e(q), ''.join('<p>%s</p>' % x for x in ans)) for i, (q, ans) in enumerate(faqs)))
    body = '''<body>%s<main id="main">%s
<section class="sec light"><div class="wrap split">
<div>%s<div class="rv">%s</div><div class="cta-row rv"><a class="btn btn-dark" href="#quote">Get a free quote %s</a><a class="btn btn-line" href="%s">%sCall %s</a></div></div>
<div class="fig-col frame rv r"><div class="fig">%s</div></div></div></section>
<section class="sec paper" id="services"><div class="wrap">%s<div class="grid g3">%s</div></div></section>
<section class="sec light"><div class="wrap">%s%s</div></section>
%s
<section class="sec dark" id="process"><div class="wrap">%s<div class="steps">%s</div></div></section>
%s
<section class="sec light" id="areas"><div class="wrap">%s<div class="rv" style="display:flex;justify-content:center">%s</div>
<p class="rv" style="text-align:center;margin:26px 0 0"><a class="btn btn-line btn-sm" href="/roofers-%s/">All of %s %s</a> <a class="btn btn-line btn-sm" href="/areas/">All areas we cover %s</a></p></div></section>
%s</main>%s''' % (
        header(path),
        sub_hero(path, 'Roofers %s' % name, 'Roofers in %s, %s' % (e(name), dist), 'Roofer in <em>%s</em>' % e(name),
                 'Roof repairs, new roofs, flat roofs, chimney repairs and guttering in %s and across %s. Fully insured, free written quotes and 24-hour support for urgent leaks.' % (e(name), rname),
                 bg=bg, trail=[(rname, '/roofers-%s/' % reg)],
                 extra='<div class="rv" style="--d:3">%s</div>' % checks(['Fully insured – public liability on every job', 'Free, no-obligation written quotes', '24-hour support for urgent roofing problems'])),
        sec_head('Local roofers · %s' % dist, 'Roofing &amp; chimney specialists <em>in %s</em>' % e(name), [intro, typical]),
        checks(jobs, 'two'), ic('arrow', 'arr'), TEL_H, ic('phone'), TEL,
        img(bg, 'Roofing work by Reputable Roofing near %s, Dublin' % name, sizes='(max-width:980px) 92vw, 580px'),
        sec_head('Our services in %s' % e(name), 'Roofing services <em>in %s</em>' % e(name), ['Whatever is going on with your roof, we can inspect it, explain what needs doing and give you a written quote.'], center=True),
        _svc_tiles(name),
        sec_head('Why Reputable Roofing', 'A roofer %s homeowners <em>can rely on</em>' % e(name), center=True), _expect(),
        reviews(),
        sec_head('How it works', 'From first call to <em>finished roof</em>', center=True),
        ''.join('<div class="step rv" style="--d:%d"><span class="num">0%d</span><h3>%s</h3><p>%s</p></div>' % (i, i + 1, t, p) for i, (t, p) in enumerate([
            ('Call, WhatsApp or send the form', 'Tell us what’s happening with your roof in %s.' % name), ('We inspect the roof', 'We find the cause, take photos and explain what we see.'),
            ('Free written quote', 'You get a clear written quote before any work is agreed.'), ('Work done & site cleared', 'We complete the work and leave your property clean and tidy.')])),
        faq_html,
        sec_head('Nearby areas', 'We also cover areas <em>near %s</em>' % e(name), center=True), _chips(near), reg, rname, ic('arrow', 'arr'), ic('arrow', 'arr'),
        final_cta('Get in touch', 'Need a roofer <em>in %s?</em>' % e(name), 'Call, WhatsApp or send the form and we’ll get straight back to you about your roof in %s.' % e(name), '', '', 'Roofers %s' % name),
        footer())
    ld = [_crumb_ld([('Home', '/'), (rname, '/roofers-%s/' % reg), ('Roofers %s' % name, path)]),
          {"@context": "https://schema.org", "@type": "Service", "serviceType": "Roofing", "name": "Roofing services in %s" % name, "provider": {"@id": DOMAIN + "/#business"},
           "areaServed": {"@type": "Place", "name": "%s, %s" % (name, dist)}, "url": DOMAIN + path},
          _faq_ld(faqs)]
    write(path, head('Roofers %s | Roof Repairs %s | Reputable Roofing' % (name.split(' & ')[0], dist.split(' & ')[0]),
                     'Local roofer in %s, %s: roof repairs, new roofs, flat roofs, chimney repairs and guttering. Fully insured, free written quotes. Call %s.' % (name, dist, TEL),
                     path, og=bg + '.webp', ld=ld) + body)


def region_page(reg):
    rname, longname, sub, intro = REGIONS[reg]
    path = '/roofers-%s/' % reg
    towns = sorted([a for a in AREAS_DATA if a[3] == reg], key=lambda a: (a[0] not in FEATURED, FEATURED.index(a[0]) if a[0] in FEATURED else 0))
    cards = ''.join('<a class="area rv" style="--d:%d;text-decoration:none;color:inherit;display:block" href="%s"><h3>%s%s</h3><p>%s</p><span class="more">Roofers %s %s</span></a>' % (
        i % 4, area_path(a[0]), ic('pin'), e(a[1]), a[2], e(a[1]), ic('arrow')) for i, a in enumerate(towns))
    body = '''<body>%s<main id="main">%s
<section class="sec light"><div class="wrap">%s<div class="grid g4">%s</div></div></section>
<section class="sec paper" id="services"><div class="wrap">%s<div class="grid g3">%s</div></div></section>
%s
<section class="sec light"><div class="wrap">%s%s</div></section>
%s</main>%s''' % (
        header(path),
        sub_hero(path, rname, 'Roofers in %s' % rname, 'Roofers in <em>%s</em>' % rname, intro, bg='hero', trail=[('Areas', '/areas/')],
                 extra='<div class="rv" style="--d:3">%s</div>' % checks(['Fully insured', 'Free written quotes', '24-hour support for urgent leaks'])),
        sec_head('Areas in %s' % rname, '%s – <em>find your local roofer</em>' % sub, ['Choose your area for local information, or call us to confirm we cover your street.'], center=True), cards,
        sec_head('Our services', 'Roofing services <em>across %s</em>' % rname, center=True), _svc_tiles(rname),
        reviews(),
        sec_head('Why Reputable Roofing', 'Roofing done <em>properly</em>', center=True), _expect(),
        final_cta('Get in touch', 'Need a roofer <em>in %s?</em>' % rname, 'Call, WhatsApp or send the form and we’ll get straight back to you.', '', '', 'Roofers %s' % rname),
        footer())
    ld = [_crumb_ld([('Home', '/'), ('Areas', '/areas/'), (rname, path)]),
          {"@context": "https://schema.org", "@type": "Service", "serviceType": "Roofing", "name": "Roofing services in %s" % rname, "provider": {"@id": DOMAIN + "/#business"},
           "areaServed": [{"@type": "Place", "name": a[1]} for a in towns], "url": DOMAIN + path}]
    write(path, head('Roofers %s | Roof Repairs & New Roofs | Reputable Roofing' % rname,
                     'Roof repairs, new roofs, flat roofs, chimney repairs and guttering across %s – %s. Fully insured, free quotes. Call %s.' % (rname, ', '.join(a[1] for a in towns[:5]), TEL), path, ld=ld) + body)


def hub():
    path = '/areas/'
    groups = ''
    for i, (reg, (rname, _, sub, intro)) in enumerate(REGIONS.items()):
        towns = [a for a in AREAS_DATA if a[3] == reg]
        groups += '<div class="area rv" style="--d:%d"><h3>%s<a href="/roofers-%s/" style="color:inherit">%s</a></h3><p>%s</p>%s<p style="margin:14px 0 0"><a class="more" href="/roofers-%s/">Roofers %s %s</a></p></div>' % (
            i, ic('pin'), reg, rname, intro.split('. ')[0] + '.', _chips([a[0] for a in towns]), reg, rname, ic('arrow'))
    body = '''<body>%s<main id="main">%s
<section class="sec light"><div class="wrap">%s<div class="grid g2">%s</div>
<div class="addr rv"><div><h3>Not sure if we cover your area?</h3><p>We cover all of Dublin, city and county. Call us and we’ll confirm straight away.</p></div><div class="addr-btns"><a class="btn btn-red" href="%s">%sCall %s</a><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">View us on Google %s</a></div></div></div></section>
%s
%s</main>%s''' % (
        header(path),
        sub_hero(path, 'Areas', 'Areas we cover', 'Roofers across <em>Dublin</em>', 'We cover all of Dublin – including ' + FEATURED_TXT + ' – right across Dublin 1–24 and County Dublin from our base on Baggot Street Upper, Dublin 4. Find your area below.', bg='hero'),
        sec_head('Where we work', 'Every corner <em>of Dublin</em>', center=True), '<div class="rv" style="display:flex;justify-content:center;margin:-10px 0 34px">%s</div>' % owner_chips() + groups, TEL_H, ic('phone'), TEL, GMAP, ic('arrow', 'arr'),
        reviews(),
        final_cta('Get in touch', 'Need a roofer <em>near you?</em>', 'Call, WhatsApp or send the form and we’ll get straight back to you.', '', '', 'Areas'),
        footer())
    write(path, head('Areas We Cover | Roofers Across Dublin | Reputable Roofing', 'Reputable Roofing covers all of Dublin – Ballsbridge, Blackrock, Dún Laoghaire, Dalkey, Dundrum, Rathfarnham, Stillorgan, Swords, Tallaght, Lucan and more. Find your local roofer.', path,
                     ld=[_crumb_ld([('Home', '/'), ('Areas', path)])]) + body)
