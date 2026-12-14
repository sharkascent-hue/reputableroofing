"""Hand-laid pages: home, gallery, project, contact, privacy, 404 + sitemap/robots/manifest."""
import os, re, json, datetime

HERE = os.path.dirname(os.path.abspath(__file__))


def build_pages(g):
    globals().update(g)
    home(); gallery(); project(); contact(); privacy(); notfound(); thanks(); extras()


def marquee(items):
    return '<div class="marq" aria-hidden="true"><div class="marq-t">%s</div></div>' % ''.join('<span>%s</span>' % x for x in items * 4)


HOME_FAQ = [
    ('How much does a roof repair cost in Dublin?', ['It depends on the cause and extent of the problem – a few slipped slates is a very different job to a leaking valley or chimney. We inspect the roof, explain what we find and give you a free, no-obligation written quote before any work goes ahead.']),
    ('Do you offer emergency roof repairs?', ['Yes. We offer 24-hour support for urgent roofing problems such as active leaks and storm damage. Call <a href="tel:+35314847825">01 484 7825</a> and we’ll advise on the next step. See <a href="/emergency-roof-repairs/">emergency roof repairs</a>.']),
    ('Are you insured?', ['Yes – Reputable Roofing carries full public liability insurance on every job.']),
    ('Which areas do you cover?', ['We cover all of Dublin – Dublin 1–24 and the whole of County Dublin – from our base on Baggot Street Upper, Dublin 4 – including <a href="/roofers-ballsbridge/">Ballsbridge</a>, <a href="/roofers-rathmines/">Rathmines</a>, <a href="/roofers-ranelagh/">Ranelagh</a>, <a href="/roofers-clontarf/">Clontarf</a>, <a href="/roofers-crumlin/">Crumlin</a> and <a href="/areas/">many more areas</a>.']),
    ('Do you repair chimneys and guttering as well as roofs?', ['Yes. As well as roof repairs and new roofs we carry out <a href="/chimney-repair/">chimney repairs</a>, <a href="/flat-roofs/">flat roofs</a> and <a href="/guttering/">guttering, fascias and soffits</a>.']),
    ('Are you members of a trade body?', ['Yes. Reputable Roofing holds a Certificate of Quality &amp; Service from the National Guild of Master Craftsmen (membership no. 22588).']),
]


def home():
    svc = [('Roof repairs', 'Repairs for leaking roofs, slipped or damaged slates, broken tiles, storm damage and other causes of water ingress.', '/roof-repair/', 'Explore roof repairs', '2023-02-03-at-08-30-07-4'),
           ('Flat roofing', 'Flat roof repairs and installations for extensions, garages and other residential or commercial properties.', '/flat-roofs/', 'Explore flat roofing', 'service16-1'),
           ('New roof installations', 'New roofing for property renovations and building projects, with guidance on the roof covering, materials and installation process.', '/new-roofs/', 'Explore new roofs', '2023-02-03-at-08-30-08-5'),
           ('Chimney repairs', 'Chimney brickwork, mortar and flashing repairs to address deterioration, leaks and water entering around the chimney.', '/chimney-repair/', 'Explore chimney repairs', '01'),
           ('Guttering, fascias & soffits', 'Gutter repairs, replacement guttering and roofline work to help direct rainwater away from your property.', '/guttering/', 'Explore guttering', '2023-02-03-at-08-30-07-8'),
           ('Re-roofing & replacement', 'Removal of worn or damaged roof coverings and installation of replacement underlay, battens and slates or tiles as required.', '/new-roofs/', 'Explore re-roofing', '16')]
    tiles = ''.join('<a class="svc rv" style="--d:%d" href="%s">%s<span class="n">0%d</span><h3>%s</h3><p>%s</p><span class="more">%s %s</span></a>' % (
        i % 3, h, img(im, t + ' by Reputable Roofing in Dublin', thumb=True), i + 1, e(t), p, m, ic('arrow')) for i, (t, p, h, m, im) in enumerate(svc))
    expect = [('shield', 'Fully insured', 'Roofing work is carried out with public liability insurance in place.'),
              ('doc', 'Written quotations', 'Understand the proposed work and quoted cost before deciding to proceed.'),
              ('tag', 'Free estimates', 'Get a no-obligation estimate for the roofing work you need.'),
              ('clock', '24-hour support', 'Contact our team when an urgent roofing problem cannot wait.')]
    steps = [('Speak to our team', 'Call or send an enquiry and tell us about the roofing problem or project.'),
             ('We assess your roof', 'We review the issue, explain what needs attention and discuss the available options.'),
             ('Receive a written quote', 'Review the recommended work and cost before making your decision.'),
             ('We complete the work', 'Once agreed, our team carries out the roofing work and clears the site.')]
    body = '''<body>%s%s<main id="main">
<section class="hero has-vid"><div class="hero-bg"></div><video class="hero-vid" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" data-wide="/assets/video/hero-wide.mp4?v=2" data-tall="/assets/video/hero-tall.mp4?v=2"></video><div class="wrap hero-grid"><div>
<p class="rv"><a class="pill" href="%s" target="_blank" rel="noopener"><span class="stars">★★★★★</span>5-star Google reviews · Read</a></p>
<p class="eyebrow rv" style="--d:1">Local roofing contractors serving Dublin</p>
<h1 class="split-w">Roofers in Dublin for <em>Repairs, New Roofs &amp; More</em></h1>
<p class="lead rv" style="--d:2">Reputable Roofing provides professional roof repairs, new roof installations, flat roofing, chimney repairs and guttering throughout Dublin. Whether you’re dealing with a leaking roof, storm damage or planning a replacement, our fully insured team can explain your options and provide a free, no-obligation written quote.</p>
<div class="rv" style="--d:3">%s</div>
<div class="hero-btns rv" style="--d:4"><a class="btn btn-red" href="%s">%sCall the team – %s</a><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">%sWhatsApp for a free quote</a></div></div>
%s</div></section>
%s
<section class="sec light" id="about"><div class="wrap split">
<div class="fig-col frame rv l"><div class="fig tall">%s<div class="fig-badge"><b>%s</b><span>Local Dublin roofing team<small>Fully insured · free written quotes</small></span></div></div></div>
<div>%s<div class="rv">%s</div>
<div class="note rv"><p><span class="stars">★★★★★</span> Google customer review</p><p>“Thomas was great about giving me options, explaining the pros and cons of each, and backing up his recommendations with photos / videos.”</p></div>
<div class="cta-row rv"><a class="btn btn-dark" href="#quote">Get a free quote %s</a><a class="btn btn-line" href="/gallery/">See our work</a></div></div>
</div></section>
<section class="sec paper" id="services"><div class="wrap">%s<div class="grid g3">%s</div></div></section>
<section class="sec dark"><div class="wrap"><div class="guild rv">
<a class="cert" href="/assets/img/guild-certificate.webp" data-lb-one><img src="/assets/img/t/guild-certificate.webp" width="520" height="735" alt="Reputable Roofing’s Certificate of Quality &amp; Service from the National Guild of Master Craftsmen" loading="lazy"></a>
<div><p class="eyebrow">Recognised for quality &amp; service</p><h2 class="h2">Proud Members of the <em>National Guild of Master Craftsmen</em></h2>
<p>Reputable Roofing holds a Certificate of Quality &amp; Service from the National Guild of Master Craftsmen, recognising our commitment to high standards of customer care and professional service.</p>
<span class="meta">%sMembership No. 22588 · Valid until October 2027</span></div></div></div></section>
<section class="sec light"><div class="wrap">%s<div class="grid g4">%s</div></div></section>
%s
<section class="sec dark" id="process"><div class="wrap">%s<div class="steps">%s</div></div></section>
%s
<section class="sec dark" id="projects"><div class="wrap">%s
<a class="proj rv" href="/roof-refurbishment-north-strand-dublin/" style="text-decoration:none"><div class="proj-img">%s</div>
<div class="proj-b"><p class="eyebrow">Roof refurbishment | North Strand</p><h3>A renewed slate roof in North Strand, Dublin</h3>
<p>We stripped the ageing roof covering and installed a new breathable membrane, treated timber battens and slates. Two new VELUX roof windows and flashing kits completed this Dublin refurbishment.</p>
<div class="proj-meta"><span>North Strand, Dublin</span><span>September 2026</span></div><span class="more">View the completed project %s</span></div></a>
<div class="cta-row rv" style="justify-content:center"><a class="btn btn-ghost" href="/gallery/">Browse the full gallery %s</a></div></div></section>
%s
%s
</main>%s''' % (
        header('/'), INTRO, GREV,
        checks(['Full public liability insurance', 'Free, no-obligation written quotes', '24-hour support for urgent roofing problems']),
        TEL_H, ic('phone'), TEL, WA, ic('wa'),
        qform(page='Home'),
        marquee(['Roof repairs', 'New roofs', 'Flat roofing', 'Chimney repairs', 'Guttering', 'Fascias &amp; soffits', 'Re-roofing', 'Lead valleys &amp; flashing', 'Ridge capping', 'Repointing']),
        '<img src="/assets/img/team.webp" width="707" height="900" alt="The Reputable Roofing van and scaffolding at a roofing job on a Dublin street" loading="lazy">', ic('shield'),
        sec_head('Your local roofing company', 'Straightforward roofing advice, <em>from start to finish</em>', [
            'At Reputable Roofing, we help homeowners and businesses across Dublin maintain, repair and replace their roofs. From identifying the cause of a persistent leak to assessing an ageing slate or tiled roof, we focus on explaining the problem clearly and recommending the work that’s needed.',
            'We know that roofing problems can be stressful, particularly when you’re unsure about the damage or likely cost. That’s why we take the time to discuss your options, provide straightforward written quotations and keep you informed throughout the work.']),
        checks(['Clear communication and updates throughout the job', 'Repairs, maintenance and complete roof replacements', 'Site clearance and waste disposal included']),
        ic('arrow', 'arr'),
        sec_head('Our roofing services', 'Roofing services <em>across Dublin</em>', ['From leaking roofs and urgent repairs to full roof replacements, we provide practical roofing solutions for properties right across Dublin, city and county. Explore our services below.'], center=True),
        tiles, ic('shield'),
        sec_head('What you can expect', 'Clear advice. <em>Quality roofing work.</em>', ['We explain the recommended work and costs before you commit, so you can make an informed decision about your roof.'], center=True),
        ''.join('<div class="card rv" style="--d:%d"><span class="ico">%s</span><h3>%s</h3><p>%s</p></div>' % (i, ic(k), t, p) for i, (k, t, p) in enumerate(expect)),
        cta_band('Talk to our team', 'Need help with your roof?', 'From an unexpected leak to a planned replacement, we’re here to help. Call us or send an enquiry and we’ll discuss the next step.'),
        sec_head('How it works', 'From enquiry to <em>completed roofing work</em>', ['We keep the process straightforward so you know what to expect at each stage.'], center=True),
        ''.join('<div class="step rv" style="--d:%d"><span class="num">0%d</span><h3>%s</h3><p>%s</p></div>' % (i, i + 1, t, p) for i, (t, p) in enumerate(steps)),
        reviews(),
        sec_head('Recent roofing projects', 'See our roofing work <em>in Dublin</em>', ['See how we approach real roofing projects, including the materials used and the finished result.']),
        img('north-strand-finished-slate-roof-velux-windows', 'Finished slate roof in North Strand with two new VELUX roof windows', sizes='(max-width:980px) 92vw, 640px'),
        ic('arrow'), ic('arrow', 'arr'),
        areas('Areas we cover', 'Roofers covering <em>all of Dublin</em>', 'We cover all of Dublin, city and county – including Ballsbridge, Blackrock, Dún Laoghaire, Dalkey, Dundrum, Rathfarnham, Stillorgan, Swords, Tallaght and Lucan. If you’re unsure whether your property is in our service area, contact us and we’ll confirm.',
              AREAS, 'Not sure if we cover your area?', 'Call our team to confirm whether we can visit your property and discuss the work you need.') + faq('Common questions', 'Roofing questions, <em>answered</em>', [], [{'q': q, 'a': x} for q, x in HOME_FAQ]),
        final_cta('Get in touch', 'Need a reliable roofer <em>in Dublin?</em>', 'Whether you’re arranging roof repairs, planning a new roof or looking for advice on an existing problem, get in touch with Reputable Roofing. We’ll discuss your options and help you take the next step.',
                  'Request a free roofing estimate', 'Tell us what you need help with and a member of our team will get back to you.', 'Home'),
        footer())
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Reputable Roofing", "url": DOMAIN + "/", "publisher": {"@id": DOMAIN + "/#business"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', ' '.join(x))}} for q, x in HOME_FAQ]}]
    write('/', head('Roofers Dublin | Roof Repairs & New Roofs | Reputable Roofing',
                    'Looking for reliable roofers in Dublin? Reputable Roofing offers roof repairs, new roofs, flat roofing, chimney repairs and guttering. Get a free quote today.', '/', ld=ld, intro=True) + body)


def sub_hero(path, crumb, eyebrow, h1, lead, bg='hero', extra='', form=True, trail=()):
    """Inner-page hero. With form=True it carries the same quote form as every other page."""
    crumbs = '<a href="/">Home</a><span>›</span>' + ''.join('<a href="%s">%s</a><span>›</span>' % (h, l) for l, h in trail) + '<span>%s</span>' % crumb
    if not form:
        return '''<section class="hero hero-sub" style="padding-bottom:clamp(44px,5vw,70px)"><div class="hero-bg" style="background-image:url(/assets/img/%s.webp)"></div><div class="wrap">
<nav class="crumbs rv" aria-label="Breadcrumb">%s</nav>
<p class="eyebrow rv">%s</p><h1 class="split-w" style="max-width:17ch">%s</h1><p class="lead rv" style="--d:2">%s</p>%s</div></section>''' % (bg, crumbs, eyebrow, h1, lead, extra)
    return '''<section class="hero hero-sub"><div class="hero-bg" style="background-image:url(/assets/img/%s.webp)"></div><div class="wrap hero-grid"><div>
<nav class="crumbs rv" aria-label="Breadcrumb">%s</nav>
<p class="eyebrow rv">%s</p><h1 class="split-w">%s</h1><p class="lead rv" style="--d:2">%s</p>%s
<p class="rv" style="--d:5;margin:22px 0 0"><a class="pill" href="%s" target="_blank" rel="noopener"><span class="stars">★★★★★</span>5-Star Rated by Dublin Customers</a></p></div>
%s</div></section>
%s''' % (bg, crumbs, eyebrow, h1, lead, extra, GREV, qform(page=crumb), TRUST)


def call_btns():
    return '<div class="hero-btns rv" style="--d:3"><a class="btn btn-red" href="%s">%sCall %s</a><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">%sWhatsApp the team</a></div>' % (TEL_H, ic('phone'), TEL, WA, ic('wa'))


def gallery():
    seen = []; skip = {'roofers-resized', 'reputable-roofing-cta-bg'}
    for f in M['pages']['gallery']:
        v = M['files'][f]
        if v['name'] not in seen and v['name'] not in skip and v['w'] >= 500: seen.append(v['name'])
    for extra in ['north-strand-finished-slate-roof-velux-windows', 'north-strand-finished-slate-roof-velux-detail', 'liquid-rubber-flat-roof-web']:
        if extra not in seen and any(v['name'] == extra for v in M['files'].values()): seen.insert(0, extra)
    items = ''.join('<a href="/assets/img/%s.webp">%s</a>' % (n, img(n, 'Roofing work by Reputable Roofing in Dublin – photo %d' % (i + 1), thumb=True, lazy=i > 7)) for i, n in enumerate(seen))
    why = [('Experienced Tradesmen', 'Reputable Roofing brings many years of expertise across all aspects of roofing. We take pride in providing the high-quality results our customers expect.'),
           ('Free Quotes', 'At Reputable Roofing, we’re happy to provide free, no-obligation quotes and will work with you to bring your project plans to life.'),
           ('All Roofing Services', 'From new roof installations and guttering to tiling and repairs, Reputable Roofing offers expertise across all areas, ready to handle every aspect of your roofing requirements.'),
           ('Skilled Team', 'Reputable Roofing combines unmatched experience with in-depth knowledge and expertise, offering clear advice and guidance for projects of any size.'),
           ('Wide Coverage', 'Reputable Roofing covers all of Dublin, city and county. Contact us today to see how we can help with your roofing needs.'),
           ('Clean & Tidy', 'We take pride in delivering quality results with minimal disruption, ensuring your property is left neat and tidy once the work is complete.')]
    body = '<body>%s<main id="main">%s<section class="sec dark" style="padding-top:0"><div class="wrap"><div class="gal" data-lb>%s</div></div></section><section class="sec light"><div class="wrap">%s<div class="grid g3">%s</div></div></section>%s</main>%s' % (
        header('/gallery/'),
        sub_hero('/gallery/', 'Gallery', 'Our work', 'Roofing <em>Gallery</em>', 'Photos from roofing, flat roof, chimney and guttering jobs our team has completed across Dublin. Tap any photo to view it full size.', extra='<p class="rv" style="--d:3;color:#aeb7c8">%d photos of our work</p>' % len(seen)),
        items,
        sec_head('Why us', 'Why Choose <em>Reputable Roofing?</em>', center=True),
        ''.join('<div class="card rv" style="--d:%d"><span class="ico">%s</span><h3>%s</h3><p>%s</p></div>' % (i % 3, ic(icon_for(t)), e(t), p) for i, (t, p) in enumerate(why)),
        final_cta('Contact us', 'Contact us for <em>a free quote</em>', 'Covering all of Dublin. Call, WhatsApp or send an enquiry and our team will get back to you.', 'Request a free roofing estimate', 'Tell us what you need help with and a member of our team will get back to you.', 'Gallery'),
        footer())
    write('/gallery/', head('Roofing Gallery | Our Work in Dublin | Reputable Roofing', 'Browse photos of roof repairs, new roofs, flat roofing, chimney and guttering work completed by Reputable Roofing across Dublin.', '/gallery/') + body)


def project():
    path = '/roof-refurbishment-north-strand-dublin/'
    how = [('Stripped back the old roof', 'We removed the old slates, deteriorated roofing felt and timber battens. The removed materials were safely disposed of.'),
           ('Installed new roofing materials', 'We fitted a heavy-duty breathable membrane and new treated timber battens across the roof, ready for the new slates.'),
           ('Laid and secured new slates', 'Brand-new roofing slates were carefully laid and securely fixed across the entire roof for a durable, watertight finish.'),
           ('Replaced both roof windows', 'We removed the two old timber roof windows and installed two new VELUX roof windows with new VELUX flashing kits, helping protect the roof around each window from heavy weather.')]
    prog = [('roof-repair-2', 'Old roof slates being removed in North Strand'), ('roof-repair-3', 'Roof windows and slates during the refurbishment'), ('roof-repair-1', 'New slates being fitted to the North Strand roof')]
    prog = [(n, a) for n, a in prog if any(v['name'] == n for v in M['files'].values())]
    done = [('north-strand-finished-slate-roof-velux-windows', 'Completed slate roof in North Strand with two new VELUX roof windows'), ('north-strand-finished-slate-roof-velux-detail', 'Close view of the finished slate roof and new VELUX window'), ('2026-09-06-roof-project', 'View across the renewed slate roof in North Strand')]
    strip = lambda L: '<div class="strip rv" data-lb>%s</div>' % ''.join('<a href="/assets/img/%s.webp">%s</a>' % (n, img(n, a, thumb=True)) for n, a in L)
    body = '''<body>%s<main id="main">%s
<section class="sec light"><div class="wrap split">
<div>%s</div>
<div class="fig-col frame rv r"><div class="fig">%s</div></div></div></section>
<section class="sec dark" id="project-work"><div class="wrap">%s<div class="steps">%s</div>
<div style="margin-top:34px">%s<div class="vids rv"><video controls playsinline preload="none" poster="/assets/video/north-strand-landscape.jpg" aria-label="Roof refurbishment video"><source src="/assets/video/north-strand-landscape.mp4" type="video/mp4"></video><video controls playsinline preload="none" poster="/assets/video/north-strand-portrait.jpg" aria-label="Old roof covering video"><source src="/assets/video/north-strand-portrait.mp4" type="video/mp4"></video></div></div></div></section>
<section class="sec paper"><div class="wrap">%s%s
<div class="note rv" style="max-width:860px"><p><span class="stars">★★★★★</span> Sean’s 5-star Google review</p><p>“Excellent service from Reputable Roofing. Thomas was professional, reliable and explained everything clearly. The roof repair was completed to a very high standard and everything was left clean and tidy afterwards. Highly recommended”</p><p>— Sean, Google Review</p></div></div></section>
%s</main>%s''' % (
        header(path),
        sub_hero(path, 'North Strand roof refurbishment', 'Recent roofing project | Roof repair', 'Roof Refurbishment in <em>North Strand, Dublin</em>',
                 'This customer had gotten in touch about their ageing roof. We responded quickly, completely stripped back the existing covering and fitted a new waterproof membrane, battens and slates. Leaving this customer with a secure roof that looks great.',
                 bg='north-strand-finished-slate-roof-velux-windows',
                 extra='<div class="proj-meta rv" style="--d:3"><span>North Strand</span><span>September 2026</span><span>Roof refurbishment</span></div><div class="hero-btns rv" style="--d:4"><a class="btn btn-red" href="#project-work">See what we did %s</a><a class="btn btn-ghost" href="/contact/">Enquire about a similar project</a></div>' % ic('arrow', 'arr')),
        sec_head('The problem', 'An ageing, <em>leaking roof</em>', ['The existing roof was ageing and had begun to leak. The customer got in touch with Reputable Roofing about <a href="/roof-repair/">roof repair</a> and having it refurbished.'])
        + sec_head('What we did', 'A complete roof and <em>window renewal</em>', ['We installed a renewed roof covering across the entire property and replaced both old roof windows. Here’s what went into giving the customer a weatherproof roof with a clean new finish.']).replace('class="sec-head rv"', 'class="sec-head rv" style="margin-bottom:0"'),
        img('north-strand-finished-slate-roof-velux-windows', 'Finished slate roof in North Strand with two new VELUX roof windows', sizes='(max-width:980px) 92vw, 580px'),
        sec_head('Our process', 'How we refurbished <em>the roof</em>', center=True),
        ''.join('<div class="step rv" style="--d:%d"><span class="num">0%d</span><h3>%s</h3><p>%s</p></div>' % (i, i + 1, t, p) for i, (t, p) in enumerate(how)),
        strip(prog),
        sec_head('The final result', 'A renewed roof <em>in North Strand</em>', ['The property now has a renewed slate roof with a new membrane and treated battens beneath it. Two new VELUX roof windows complete the work, with flashing kits fitted around each window to help keep the roof watertight.']),
        strip(done),
        final_cta('Get in touch', 'Want something similar <em>done to your roof?</em>', 'Tell us what needs doing and we’ll get back to you about the next steps.', 'Get a free quote', 'Tell us what you need help with and a member of our team will get back to you.', 'North Strand project'),
        footer())
    write(path, head('Roof Refurbishment in North Strand, Dublin | Reputable Roofing', 'See how Reputable Roofing stripped and renewed an ageing slate roof in North Strand, Dublin 3, with new membrane, battens, slates and two VELUX roof windows.', path,
                     og='north-strand-finished-slate-roof-velux-windows.webp') + body)


def contact():
    steps = [('Tell Us What You Need', 'Call, WhatsApp or send the form with a short description of the roofing, guttering or roofline work you need help with.'),
             ('We’ll Discuss The Problem', 'We’ll ask any questions we need and arrange an inspection where appropriate so we can understand the work required.'),
             ('Receive A Clear Quote', 'We’ll explain the recommended work and provide a clear written quote before any agreed work begins.')]
    body = '''<body>%s<main id="main">%s
<section class="sec paper"><div class="wrap split top">
<div>%s<div class="contact-list rv">
<a href="%s"><b>%s</b><span><small>Call</small>%s</span></a>
<a href="%s" target="_blank" rel="noopener"><b>%s</b><span><small>WhatsApp</small>%s</span></a>
<a href="mailto:%s"><b>%s</b><span><small>Email</small>%s</span></a>
<div><b>%s</b><span><small>Address</small>24A Baggot Street Upper, Dublin, D04 N528</span></div>
<div><b>%s</b><span><small>Areas covered</small>All of Dublin – city &amp; county</span></div></div>
<div class="cta-row rv"><a class="btn btn-line" href="%s" target="_blank" rel="noopener">View Reputable Roofing on Google %s</a></div>
</div>
<div class="fig rv"><iframe title="Map showing Reputable Roofing, 24A Baggot Street Upper, Dublin" src="https://www.google.com/maps?q=24A+Baggot+Street+Upper,+Dublin,+D04+N528&output=embed" loading="lazy" style="border:0;width:100%%;height:420px;display:block" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>
<section class="sec dark"><div class="wrap">%s<div class="steps n3">%s</div>
<p class="rv" style="text-align:center;margin:40px 0 0"><a class="pill" href="%s" target="_blank" rel="noopener"><span class="stars">★★★★★</span>5-Star Rated by Dublin Customers · Read our reviews</a></p></div></section>
</main>%s''' % (
        header('/contact/'),
        sub_hero('/contact/', 'Contact', 'Contact Reputable Roofing', 'Get In Touch With Our <em>Dublin Roofing Team</em>', 'Need a quote, have a roofing problem or want to ask us a question? Call, WhatsApp or send an enquiry and our team will get back to you.', extra=call_btns().replace('rv" style="--d:3"','rv" style="--d:3;margin-top:22px"')),
        sec_head('Reputable Roofing', 'Contact &amp; <em>Location Details</em>', ['Based in Dublin and carrying out roofing and roofline work across all of Dublin – Dublin 1–24 and County Dublin.']),
        TEL_H, ic('phone'), TEL, WA, ic('wa'), WA_NUM, EMAIL, ic('mail'), EMAIL, ic('pin'), ic('map'), GMAP, ic('arrow', 'arr'),
        sec_head('What happens next?', 'A Straightforward Way To <em>Get The Work Sorted</em>', ['You don’t need to know exactly what the roofing problem is before contacting us. Tell us what you’ve noticed and we’ll take it from there.'], center=True),
        ''.join('<div class="step rv" style="--d:%d"><span class="num">0%d</span><h3>%s</h3><p>%s</p></div>' % (i, i + 1, t, p) for i, (t, p) in enumerate(steps)), GREV,
        footer())
    write('/contact/', head('Contact Reputable Roofing | Roofers in Dublin', 'Contact Reputable Roofing for a free roofing quote in Dublin. Call 01 484 7825, WhatsApp the team or send an enquiry.', '/contact/') + body)


def privacy():
    body = '''<body>%s<main id="main">%s<section class="sec light"><div class="wrap prose">
<p>This policy explains how Reputable Roofing (“we”, “us”), 24A Baggot Street Upper, Dublin, D04 N528, handles personal information collected through this website.</p>
<h2>What we collect</h2><p>When you send an enquiry we collect the details you give us: your name, phone number, email address, the service you are interested in and any message you write. If you contact us by phone, email or WhatsApp we receive the details you share there.</p>
<h2>How we use it</h2><p>Your information is only used to respond to your enquiry, arrange an inspection, prepare a quote and carry out any work you ask us to do. We do not sell your information or use it for unrelated marketing.</p>
<h2>Who we share it with</h2><p>We only share information where it is needed to deal with your enquiry or provide our services (for example, the messaging and email providers that deliver your enquiry to us), or where the law requires it.</p>
<h2>How long we keep it</h2><p>Enquiries are kept for as long as needed to deal with them and for our business records. Details relating to completed work are kept for as long as tax and legal requirements oblige us to.</p>
<h2>Cookies and third parties</h2><p>We advertise on Google. If you accept cookies in the banner, Google Ads sets cookies that tell us when someone who clicked one of our ads goes on to call, WhatsApp or send a quote request, so we can see which ads work. If you reject them, no advertising cookies are set and Google only receives anonymous, cookieless signals. You can change your choice at any time by clearing this site’s cookies in your browser. Fonts are loaded from Google Fonts, and the contact page includes a Google Maps embed; those services may log your IP address and set their own cookies under their privacy policies.</p>
<h2>Your rights</h2><p>Under GDPR you can ask to see, correct or delete the personal information we hold about you, or object to how we use it. Contact us at <a href="mailto:%s">%s</a> or on <a href="%s">%s</a>. You also have the right to complain to the <a href="https://www.dataprotection.ie" target="_blank" rel="noopener">Data Protection Commission</a>.</p>
<p><small>Last updated: November 2026</small></p></div></section></main>%s''' % (
        header('/privacy-policy/'), sub_hero('/privacy-policy/', 'Privacy Policy', 'Reputable Roofing', 'Privacy <em>Policy</em>', 'How we look after the details you share with us.'), EMAIL, EMAIL, TEL_H, TEL, footer())
    write('/privacy-policy/', head('Privacy Policy | Reputable Roofing', 'How Reputable Roofing handles the personal information you share through this website.', '/privacy-policy/') + body)


def thanks():
    body = '<body>%s<main id="main">%s%s</main>%s' % (header('/thank-you/'), sub_hero('/thank-you/', 'Thank you', 'Quote request received', 'Thank you<span id="ty-name"></span> – <em>we’ll be in touch</em>',
        'Your quote request has been sent to the Reputable Roofing team. We’ll get back to you as soon as possible. If it’s urgent, call us now.', form=False,
        extra=call_btns() + '<p class="rv" style="--d:4;margin:22px 0 0"><a class="btn btn-ghost btn-sm" href="/">Back to the homepage</a> <a class="btn btn-ghost btn-sm" href="/gallery/">See our work</a></p>'),
        reviews(), footer())
    body = body.replace('<h1 class="split-w"', '<h1', 1)
    write('/thank-you/', head('Thank You | Reputable Roofing', 'Your quote request has been sent to Reputable Roofing.', '/thank-you/').replace('content="index,follow,max-image-preview:large,max-snippet:-1"', 'content="noindex,follow"') + body)


def notfound():
    body = '<body>%s<main id="main">%s</main>%s' % (header('/404'), sub_hero('/404', 'Page not found', 'Error 404', 'That page <em>can’t be found</em>', 'The page you’re looking for may have moved. Head back to the homepage or give our team a call.', form=False,
        extra='<div class="hero-btns rv" style="--d:3;padding-bottom:120px"><a class="btn btn-red" href="/">Back to homepage %s</a><a class="btn btn-ghost" href="%s">%sCall %s</a></div>' % (ic('arrow', 'arr'), TEL_H, ic('phone'), TEL)), footer())
    write('/404.html', head('Page not found | Reputable Roofing', 'Page not found.', '/404').replace('<meta name="theme-color"', '<meta name="robots" content="noindex"><meta name="theme-color"') + body)


def extras():
    today = datetime.date.today().isoformat()
    urls = ['/', '/roof-repair/', '/emergency-roof-repairs/', '/flat-roofs/', '/new-roofs/', '/chimney-repair/', '/guttering/', '/gallery/', '/roof-refurbishment-north-strand-dublin/', '/contact/', '/privacy-policy/']
    urls += ['/areas/'] + ['/roofers-%s/' % r for r in REGIONS] + [area_path(x[0]) for x in AREAS_DATA]
    open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % ''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (DOMAIN, u, today) for u in urls))
    open(os.path.join(SITE, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % DOMAIN)
    json.dump({"name": "Reputable Roofing", "short_name": "Reputable Roofing", "start_url": "/", "display": "standalone", "background_color": "#050a18", "theme_color": "#050a18",
               "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, open(os.path.join(SITE, 'site.webmanifest'), 'w'))
    open(os.path.join(SITE, '_headers'), 'w').write('/assets/img/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/video/*\n  Cache-Control: public, max-age=31536000, immutable\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
    import json as _j
    _imm=[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]
    R = lambda src, dst: {"source": src, "destination": dst, "permanent": True}
    old_imgs = _j.load(open(os.path.join(HERE, 'old_images.json')))
    special = {'/wp-content/uploads/2025/08/Reputable-Roofing.webp': '/assets/img/logo-light.webp', '/wp-content/uploads/2026/08/reputable-roofing-cta-bg.webp': '/assets/img/cta-bg.webp',
               '/wp-content/uploads/2026/08/reputable-roofing-hero-960.webp': '/assets/img/hero.webp', '/wp-content/uploads/2026/08/reputable-roofing-yoast-logo-696.png': '/assets/img/icon-512.png',
               '/wp-content/uploads/2026/09/north-strand-roof-video-landscape.mp4': '/assets/video/north-strand-landscape.mp4', '/wp-content/uploads/2026/09/north-strand-roof-video-portrait.mp4': '/assets/video/north-strand-portrait.mp4',
               '/wp-content/uploads/2026/09/north-strand-membrane-battens-windows.webp': '/roof-refurbishment-north-strand-dublin/'}
    # old WordPress pages, likely old slugs and WordPress system addresses -> the matching new page
    old_pages = [('/roofing', '/roof-repair/'), ('/roofing/:path*', '/roof-repair/'), ('/roof-repairs', '/roof-repair/'), ('/roof-repairs-dublin', '/roof-repair/'), ('/roof-repair-dublin', '/roof-repair/'),
                 ('/emergency-roof-repair', '/emergency-roof-repairs/'), ('/emergency', '/emergency-roof-repairs/'), ('/storm-damage', '/emergency-roof-repairs/'),
                 ('/flat-roof', '/flat-roofs/'), ('/flat-roofing', '/flat-roofs/'), ('/new-roof', '/new-roofs/'), ('/re-roofing', '/new-roofs/'), ('/roof-replacement', '/new-roofs/'), ('/roof-installation', '/new-roofs/'),
                 ('/chimney-repairs', '/chimney-repair/'), ('/chimneys', '/chimney-repair/'), ('/chimney', '/chimney-repair/'),
                 ('/gutters', '/guttering/'), ('/gutter-repair', '/guttering/'), ('/gutter-repairs', '/guttering/'), ('/fascia-soffits', '/guttering/'), ('/fascias-soffits', '/guttering/'), ('/guttering-fascias-soffits', '/guttering/'),
                 ('/our-work', '/gallery/'), ('/projects', '/gallery/'), ('/portfolio', '/gallery/'), ('/photos', '/gallery/'),
                 ('/contact-us', '/contact/'), ('/get-a-quote', '/contact/'), ('/quote', '/contact/'), ('/free-quote', '/contact/'),
                 ('/about', '/'), ('/about-us', '/'), ('/home', '/'), ('/services', '/#services'), ('/reviews', '/#reviews'), ('/testimonials', '/#reviews'), ('/faq', '/#faq'), ('/areas-we-cover', '/areas/'), ('/locations', '/areas/'),
                 ('/privacy', '/privacy-policy/'), ('/cookie-policy', '/privacy-policy/'),
                 ('/index.php', '/'), ('/index.html', '/'), ('/feed', '/'), ('/feed/:path*', '/'), ('/comments/feed', '/'), ('/:slug/feed', '/:slug/'),
                 ('/sitemap_index.xml', '/sitemap.xml'), ('/wp-sitemap.xml', '/sitemap.xml'), ('/page-sitemap.xml', '/sitemap.xml'), ('/post-sitemap.xml', '/sitemap.xml'), ('/sitemap', '/areas/'),
                 ('/category/:path*', '/'), ('/tag/:path*', '/'), ('/author/:path*', '/'), ('/blog', '/'), ('/blog/:path*', '/'),
                 ('/wp-login.php', '/'), ('/wp-admin/:path*', '/'), ('/wp-json/:path*', '/'), ('/xmlrpc.php', '/')]
    # trailingSlash is on, so extension-less old addresses reach the rules with a slash on the end
    old_pages = [(a if (a.rsplit('/', 1)[-1].count('.') or a.endswith('*')) else a + '/', b) for a, b in old_pages]
    old_pages += [(a + '/', b) for a, b in old_pages if a.endswith('*')]
    redirects = [R(a, b) for a, b in old_pages] + [R(a, b) for a, b in special.items()] + [R(a, b) for a, b in sorted(old_imgs.items())] + [R('/wp-content/uploads/:path*', '/gallery/'), R('/wp-content/:path*', '/'), R('/wp-content/:path*/', '/'), R('/wp-includes/:path*', '/'), R('/wp-includes/:path*/', '/')]
    open(os.path.join(SITE, 'vercel.json'), 'w').write(_j.dumps({"cleanUrls":True,"trailingSlash":True,"redirects":redirects,"headers":[
        {"source":"/assets/img/(.*)","headers":_imm},{"source":"/assets/video/(.*)","headers":_imm},
        {"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"}]}]},indent=1))
