"""Pull the written content out of saved copies of the old site into content.json.
usage: python3 extract.py <dir-with-saved-html> <images.json> > content.json"""
import sys, re, json, os
from bs4 import BeautifulSoup, NavigableString

SRC, IMGMAP = sys.argv[1], json.load(open(sys.argv[2]))
PAGES = ['roof-repair', 'flat-roofs', 'new-roofs', 'chimney-repair', 'guttering', 'emergency-roof-repairs']
BLOCK = ['h1', 'h2', 'h3', 'h4', 'h5', 'p', 'li', 'summary', 'img']

def clean(s): return re.sub(r'\s+', ' ', s).strip()

def inner(el):
    """Text with internal links, strong and em kept."""
    out = []
    for c in el.children:
        if isinstance(c, NavigableString): out.append(str(c).replace('&', '&amp;').replace('<', '&lt;'))
        elif c.name == 'a':
            h = c.get('href', '')
            h = re.sub(r'^https://reputableroofing\.ie', '', h)
            t = inner(c)
            if h.startswith('/') and not h.startswith('/#') and clean(t): out.append('<a href="%s">%s</a>' % (h, t))
            elif h.startswith('http') and clean(t): out.append('<a href="%s" target="_blank" rel="noopener">%s</a>' % (h, t))
            else: out.append(t)
        elif c.name in ('strong', 'b'): out.append('<strong>%s</strong>' % inner(c))
        elif c.name in ('em', 'i'): out.append('<em>%s</em>' % inner(c))
        elif c.name == 'br': out.append(' ')
        elif c.name in ('script', 'style', 'svg'): pass
        else:
            t = inner(c)
            out.append((' ' + t + ' ') if c.name in ('span', 'div') else t)
    return clean(''.join(out))

def li_html(el):
    kids = [k for k in el.find_all(recursive=False) if clean(k.get_text())]
    if len(kids) >= 2 and all(k.name in ('span', 'strong', 'div', 'b') for k in kids[:2]) and len(clean(kids[0].get_text())) < 40:
        return '<strong>%s</strong> %s' % (clean(kids[0].get_text()), ' '.join(inner(k) for k in kids[1:]))
    return inner(el)

def page(slug):
    soup = BeautifulSoup(open(os.path.join(SRC, slug + '.html'), encoding='utf8', errors='ignore').read(), 'html.parser')
    meta = {'title': clean(soup.title.get_text()),
            'desc': (soup.find('meta', attrs={'name': 'description'}) or {}).get('content', '')}
    m = soup.find('main')
    for t in m.find_all(['script', 'style', 'noscript', 'svg', 'form', 'nav']): t.decompose()
    imgfiles = {i['src']: i['file'] for i in IMGMAP.get(slug, [])}
    secs = []
    for s in [x for x in m.find_all('section') if not x.find_parent('section')]:
        sec = {'widget': bool(s.select('[class*=ti-widget],[class*=trustindex]'))}
        for w in s.select('[class*=ti-widget],[class*=trustindex]'): w.decompose()
        for b in s.select('[class*=breadcrumb]'): b.decompose()
        h3s = s.find_all(['h3', 'h4']) if not s.find('summary') else []
        conts = []
        for h in h3s:
            c = h
            while c.parent is not s and len([x for x in c.parent.find_all(['h3', 'h4'])]) == 1 and not c.parent.find(['h1', 'h2']): c = c.parent
            conts.append(c)
        def owner(el):
            for i, c in enumerate(conts):
                if el is c or c in el.parents: return i
            return None
        head = {'eyebrow': '', 'title': '', 'lead': [], 'checks': [], 'notes': [], 'imgs': [], 'links': []}
        cards = [{'title': inner(h), 'num': '', 'tag': '', 'p': [], 'li': [], 'img': None, 'links': []} for h in h3s]
        faqs = []
        title_el = s.find(['h1', 'h2'])
        if title_el:
            head['title'] = inner(title_el); head['h'] = title_el.name
        seen_title = False; prev_p = None; after = False
        for el in s.find_all(BLOCK + ['a', 'span', 'div', 'details']):
            n = el.name
            if n == 'details':
                q = el.find('summary')
                faqs.append({'q': clean(q.get_text()), 'a': [inner(p) for p in el.find_all('p')] or [clean(el.get_text().replace(q.get_text(), ''))]})
                continue
            if el.find_parent('details'): continue
            o = owner(el)
            if n == 'img':
                src = el.get('data-src') or el.get('src') or ''
                f = imgfiles.get(src)
                if not f: continue
                im = {'file': f, 'alt': el.get('alt') or ''}
                if o is not None and not cards[o]['img']: cards[o]['img'] = im
                else: head['imgs'].append(im)
                continue
            if n in ('span', 'div'):
                t = clean(el.get_text())
                if el.find(BLOCK + ['div']) or not t: continue
                if o is not None and re.fullmatch(r'0?\d', t): cards[o]['num'] = t
                elif o is not None and re.fullmatch(r'Option \d+', t): cards[o]['tag'] = t
                elif n == 'div' and len(t) < 60 and not el.find_parent(['a', 'p', 'li', 'h1', 'h2', 'h3', 'h4']) and '★' not in t:
                    sibs = [x for x in el.parent.find_all('div', recursive=False) if clean(x.get_text()) and not x.find(BLOCK + ['div', 'a'])]
                    if len(sibs) >= 3: (cards[o]['li'] if o is not None else head['checks']).append(inner(el))
                continue
            if n == 'a':
                h = el.get('href', ''); t = clean(el.get_text())
                if el.find_parent(['p', 'li', 'h1', 'h2', 'h3', 'h4']) or not t: continue
                h2 = re.sub(r'^https://reputableroofing\.ie', '', h)
                if h.startswith(('tel:', 'https://wa.me', '#')) or h2.startswith('/#'): continue
                (cards[o]['links'] if o is not None else head['links']).append({'href': h2, 'text': t.rstrip(' →').strip()})
                continue
            if n in ('h1', 'h2'):
                if el is title_el:
                    seen_title = True
                    if prev_p is not None and len(clean(prev_p.get_text())) < 70 and head['lead'] and head['lead'][-1] == inner(prev_p):
                        head['eyebrow'] = clean(prev_p.get_text()); head['lead'].pop()
                    elif prev_p is not None and len(clean(prev_p.get_text())) < 70 and head['notes'] and head['notes'][-1] == inner(prev_p):
                        head['eyebrow'] = clean(prev_p.get_text()); head['notes'].pop()
                else: head['notes'].append('<strong>%s</strong>' % inner(el))
                continue
            if n in ('h3', 'h4', 'h5'):
                if o is not None and seen_title: after = True
                if o is None: head['notes'].append('<strong>%s</strong>' % inner(el))
                continue
            t = li_html(el) if n == 'li' else inner(el)
            if not t or t in ('›', 'Home') or re.fullmatch(r'[★“”" ]+', t): continue
            if n == 'li' and el.find('li'): continue
            if o is not None:
                cards[o]['li' if n == 'li' else 'p'].append(t)
            elif n == 'li': head['checks'].append(t)
            else:
                (head['lead'] if (seen_title and not after) or not seen_title else head['notes']).append(t)
                prev_p = el
        # step numbers that sit beside rather than inside the card
        for c, h, box in zip(cards, h3s, conts):
            if not c['num']:
                sib = box.find_previous_sibling()
                for cand in ([sib] if sib is not None else []) + [box.parent]:
                    mm = re.match(r'^\s*(0\d)\b', cand.get_text(' ')) if cand is not None else None
                    if mm and cand is not s: c['num'] = mm.group(1); break
        sec.update(head); sec['cards'] = cards; sec['faqs'] = faqs
        secs.append(sec)
    meta['sections'] = secs
    return meta

json.dump({p: page(p) for p in PAGES}, sys.stdout, indent=1, ensure_ascii=False)
