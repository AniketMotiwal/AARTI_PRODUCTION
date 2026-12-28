# Template and helpers for the AARTI Foundation website (static pages).
import os, html, json
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
SITE = 'https://aarti.iitr.ac.in/'
MAIL = 'office@aarti.iitr.ac.in'
NAV = [('about.html', 'About'), ('cpm.html', 'CPM'), ('ifactory.html', 'iFactory'), ('rpto.html', 'Drone RPTO'),
       ('programmes.html', 'Programmes'), ('startups.html', 'Start-ups'), ('rural.html', 'Rural'),
       ('opportunities.html', 'Opportunities'), ('events.html', 'Events'), ('csr.html', 'CSR'), ('awards.html', 'Awards')]
PAGES = []
# Short titles and descriptions for search engines (titles under 60 characters, descriptions under 160).
TITLE = {'events.html': 'Programmes, conferences and workshops', 'opportunities.html': 'Opportunities for students, start-ups, industry',
         'rpto.html': 'Drone Remote Pilot Training (RPTO)', 'ifactory.html': 'iFactory: Industry 4.0 centre', 'disclosures.html': 'Statutory disclosures',
         'rural.html': 'Rural innovation: Smart Village Centres',
         'about.html': 'About AARTI Foundation: board and team', 'contact.html': 'Contact, careers and tenders',
         'awards.html': 'CII awards, milestones and news', 'startups.html': 'Start-up acceleration and technology',
         'programmes.html': 'Industry 4.0, EV and drone training', 'csr.html': 'CSR partnerships for skilling',
         'partner.html': 'Partner with us: R&D, training, CSR'}
# Search keywords for each page. Google does not rank on this tag; some other search engines read it.
# Use only words that the page itself supports.
KEYS_ALL = 'AARTI Foundation, AARTI IIT Roorkee, industry accelerator IIT Roorkee'
KEYS = {'index.html': 'start-up accelerator Roorkee, Industry 4.0, smart manufacturing, precision manufacturing, drone pilot training, skilling, technology transfer, Section 8 company',
        'about.html': 'about AARTI Foundation, Board of Directors, leadership team, ICAT, Ministry of Heavy Industries, Section 8 not-for-profit company',
        'cpm.html': 'Centre for Precision Manufacturing, CPM IIT Roorkee, industrial automation training, smart manufacturing, University of Akron, cobot, machine vision',
        'ifactory.html': 'iFactory IIT Roorkee, Industry 4.0 experience centre, C4i4, Industry 4.0 training, factory visit, smart factory, Ministry of Heavy Industries',
        'rpto.html': 'drone pilot training, RPTO, DGCA-authorised remote pilot training, Remote Pilot Certificate, medium-class drone, Greater Noida',
        'programmes.html': 'Industry 4.0 training, industrial automation course, EV Innovation Lab, electric vehicle skills, drone courses, Women in STEM, Business Accelerator',
        'startups.html': 'start-ups IIT Roorkee, start-up acceleration, technology transfer, Yali Mobility, Creatara Mobility, IINDEPRO Dynamics, Maestrotech Systems',
        'rural.html': 'rural innovation, Smart Village Centre, Uttarakhand, women-led rural enterprise, rural skilling',
        'opportunities.html': 'opportunities for students, internships and projects, start-up facilities, industry R&D, training at IIT Roorkee',
        'events.html': 'capacity-building programmes, conferences, workshops, Women in STEM workshop, Industry 4.0 workshop, IIT Roorkee events',
        'csr.html': 'CSR partnership, CSR-1 registered, CSR projects India, Women in STEM skilling, drone pilot training CSR, Smart Village Centres, EV skills',
        'partner.html': 'partner with AARTI, sponsored research, workforce training, centre membership, start-up pilots, CSR partnership',
        'awards.html': 'CII Industry Academia Partnership Awards 2026, Grand Jury Winner, CII Women in STEM Special Recognition 2025, AARTI news',
        'contact.html': 'contact AARTI Foundation, AARTI address, careers, tenders, enquiry, IIT Roorkee',
        'disclosures.html': 'statutory disclosures, Section 8 company, CIN, CSR-1 registration, DGCA RPTO authorisation, privacy policy, terms of use'}
DESC = {'index.html': 'AARTI Foundation, the industry accelerator at IIT Roorkee: start-up acceleration, precision manufacturing, Industry 4.0 iFactory, drone pilot training and skilling.',
        'awards.html': 'AARTI Foundation: Grand Jury Winner, CII Industry Academia Partnership Awards 2026, and CII Women in STEM Special Recognition 2025. Milestones and news.',
        'contact.html': 'Contact AARTI Foundation, IIT Roorkee: enquiries from industry, start-ups, students and CSR partners; addresses, careers and tenders.',
        'cpm.html': 'Centre for Precision Manufacturing at IIT Roorkee, set up with the University of Akron: industrial automation, smart manufacturing, research and training.',
        'csr.html': 'CSR partnerships with AARTI Foundation, IIT Roorkee (CSR-1 registered): fund Women in STEM skilling, drone pilots, Smart Village Centres and EV skills.',
        'events.html': 'Capacity-building programmes, conferences and workshops of AARTI Foundation at IIT Roorkee, with dates, numbers and photographs.',
        'ifactory.html': 'iFactory at IIT Roorkee: one of ten Industry 4.0 experience centres in the C4i4 network of the Ministry of Heavy Industries. Training and visits.',
        'opportunities.html': 'Opportunities at AARTI Foundation, IIT Roorkee: training and projects for students, facilities and pilots for start-ups, R&D and CSR for industry.',
        'programmes.html': 'AARTI Foundation programmes: Business Accelerator cohorts, Industry 4.0 and automation training, EV Innovation Lab, drone courses, Women in STEM.',
        'rpto.html': 'AARTI Foundation RPTO: DGCA-authorised Remote Pilot Training Organisation for medium-class drones, at IIT Roorkee Greater Noida Extension Centre.',
        'startups.html': 'Start-ups supported by AARTI Foundation at IIT Roorkee: Yali Mobility, Creatara Mobility, IINDEPRO Dynamics, Maestrotech Systems and more.'}

ORG = {"@context": "https://schema.org", "@type": "NGO", "name": "AARTI Foundation",
       "alternateName": "AARTI (Automotive and Allied Research and Technology Innovations) Foundation",
       "url": SITE, "logo": SITE + "assets/img/aarti-logo.png", "email": MAIL, "foundingDate": "2024-06-11",
       "description": "Industry accelerator at IIT Roorkee: a Section 8 not-for-profit company for start-up acceleration, smart manufacturing, skilling and technology transfer.",
       "address": {"@type": "PostalAddress", "streetAddress": "Indian Institute of Technology Roorkee", "addressLocality": "Roorkee",
                   "addressRegion": "Uttarakhand", "postalCode": "247667", "addressCountry": "IN"},
       "sameAs": ["https://www.linkedin.com/company/aarti-allied-and-automotive-research-and-technology-innovation", "https://x.com/AARTIIITR"]}


def e(s): return html.escape(s, quote=True)


def img(src, alt, w=1000, h=667, lazy=True):
    # ?v= is the file's last-changed time, so a browser that has an old copy of a replaced photo fetches the new one.
    f = os.path.join(OUT, 'assets', 'img', src)
    v = ('?v=%x' % int(os.path.getmtime(f))) if os.path.exists(f) else ''
    return '<img src="assets/img/%s%s" alt="%s" width="%d" height="%d"%s>' % (src, v, e(alt), w, h, ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')


def head(eyebrow, h2, p=''):
    return '<div class="head"><p class="eyebrow">%s</p><h2>%s</h2>%s</div>' % (eyebrow, h2, ('<p class="lead">%s</p>' % p) if p else '')


def sec(inner, cls='', id=''):
    return '<section class="sec %s"%s><div class="wrap">%s</div></section>' % (cls, (' id="%s"' % id) if id else '', inner)


def grid(items, n=3): return '<div class="grid g%d">%s</div>' % (n, ''.join(items))


def card(title, text, image=None, alt='', href=None, more='Read more', tag=None, tagcls=''):
    t = '<span class="tag %s">%s</span>' % (tagcls, tag) if tag else ''
    m = '<a class="more" href="%s">%s</a>' % (href, more) if href else ''
    i = img(image, alt) if image else ''
    return '<article class="card">%s<div class="in">%s<h3>%s</h3><p>%s</p>%s</div></article>' % (i, t, title, text, m)


def flat(title, text): return '<div class="card flat"><div class="in"><h3>%s</h3><p>%s</p></div></div>' % (title, text)


def tick(items): return '<ul class="tick">%s</ul>' % ''.join('<li>%s</li>' % x for x in items)


def chips(items): return '<ul class="chips">%s</ul>' % ''.join('<li>%s</li>' % x for x in items)


def split(left, right, top=False): return '<div class="split%s"><div>%s</div><div>%s</div></div>' % (' atop' if top else '', left, right)


def fig(src, alt, cap, w=1000, h=667): return '<figure style="margin:0">%s<figcaption class="cap">%s</figcaption></figure>' % (img(src, alt, w, h), cap)


def credit(t): return '<p class="credit"><b>Credit.</b> %s</p>' % t


def award(yr, title, text): return '<div class="award"><div class="yr">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (yr, title, text)


def cta(h, btn='Talk to us', href='contact.html'):
    return '<section class="cta-band"><div class="wrap"><h2>%s</h2><a class="btn" href="%s">%s</a></div></section>' % (h, href, btn)


def booking(facility):
    """Booking form for a visit or a training batch; facility is 'iFactory' or 'CPM'."""
    opts = ['iFactory (Industry 4.0 experience centre)', 'Centre for Precision Manufacturing', 'Electric Vehicle (EV)', 'Both (iFactory and CPM)']
    sel = 0 if facility == 'iFactory' else 1
    fo = ''.join('<option%s>%s</option>' % (' selected' if i == sel else '', o) for i, o in enumerate(opts))
    form = ('<form class="enq" data-to="%s" data-subject="Booking request"><label>Your name<input name="name" data-l="Name" required autocomplete="name"></label>'
            '<label>Organisation or institution<input name="org" data-l="Organisation" required autocomplete="organization"></label>'
            '<label>Telephone, if you would like a call back<input name="tel" data-l="Telephone" type="tel" autocomplete="tel"></label>'
            '<label>Facility<select name="facility" data-l="Facility">%s</select></label>'
            '<label>What would you like to book?<select name="what" data-l="Booking"><option>Guided visit</option><option>Industry 4.0 hands-on training (3 hours)</option><option>Industrial training module (2, 4 or 16 hours)</option><option>Trainer development programme</option><option>Experiential learning session for a course</option><option>Customised programme for my team</option></select></label>'
            '<div class="row"><label>Number of people<input name="people" data-l="Number of people" type="number" min="1" max="200" required></label>'
            '<label>Preferred date<input name="date1" data-l="Preferred date" type="date" required></label>'
            '<label>Alternative date<input name="date2" data-l="Alternative date" type="date"></label></div>'
            '<label>Anything we should know<textarea name="msg" data-l="Notes"></textarea></label>'
            '<button class="btn" type="submit">Open e-mail to send</button><p class="small" style="margin:0">This form opens your e-mail program with the details filled in. Nothing is stored on this website.</p></form>') % (MAIL, fo)
    left = (head('Book', 'Book a visit or a training batch') +
            '<p>Tell us who is coming, what you would like to do and when. We reply by e-mail, usually within two working days.</p>' +
            tick(['Visits and training run on working days', 'Batches of 20 work best on the iFactory line',
                  'A booking is confirmed only when you receive our e-mail', 'For a customised programme we will first call to understand your need']))
    return sec(split(left, form, top=True), 'white', 'book')


def page(slug, title, desc, body, h1=None, lead=None, eyebrow=None, crumb=None):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (u, ' aria-current="page"' if u == slug else '', t) for u, t in NAV)
    nav += '<li><a class="cta" href="partner.html"%s>Partner with us</a></li>' % (' aria-current="page"' if slug == 'partner.html' else '')
    ph = ''
    if h1:
        ph = '<section class="phero"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / %s</p>%s<h1>%s</h1>%s</div></section>' % (
            crumb or title, ('<p class="eyebrow">%s</p>' % eyebrow) if eyebrow else '', h1, ('<p class="lead">%s</p>' % lead) if lead else '')
    full = title if slug == 'index.html' else TITLE.get(slug, title) + ' | AARTI, IIT Roorkee'
    desc = DESC.get(slug, desc)
    kw = '<meta name="keywords" content="%s">\n' % e(KEYS_ALL + ', ' + KEYS[slug]) if slug in KEYS else ''
    url = SITE + ('' if slug == 'index.html' else slug)
    ld = '<script type="application/ld+json">%s</script>' % json.dumps(ORG) if slug in ('index.html', 'about.html', 'contact.html') else ''
    doc = '''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
%s<link rel="canonical" href="%s">
<meta property="og:type" content="website"><meta property="og:site_name" content="AARTI Foundation">
<meta property="og:title" content="%s"><meta property="og:description" content="%s">
<meta property="og:url" content="%s"><meta property="og:image" content="%sassets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a1f5c">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="stylesheet" href="assets/css/site.css">
%s
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="top"><div class="wrap"><span>Industry Accelerator, IIT Roorkee &nbsp;&middot;&nbsp; A Section 8 not-for-profit company</span><span><a href="contact.html">Contact</a> &nbsp;&middot;&nbsp; <a href="contact.html#careers">Careers and tenders</a> &nbsp;&middot;&nbsp; <a href="disclosures.html">Disclosures</a></span></div></div>
<header class="hdr"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/img/aarti-logo.png" alt="" width="52" height="52"><div><b>AARTI Foundation</b><span>Industry Accelerator, IIT Roorkee</span></div></a>
<button class="burger" aria-expanded="false" aria-controls="nav">Menu</button>
<nav aria-label="Main"><ul class="nav" id="nav">%s</ul></nav>
</div></header>
<main id="main">
%s
%s
</main>
<footer class="ft"><div class="wrap">
<div class="ftg">
<div><h3>AARTI Foundation</h3><p>AARTI (Automotive and Allied Research and Technology Innovations) Foundation is a company registered under Section 8 of the Companies Act, 2013, established at IIT Roorkee in collaboration with ICAT, under the aegis of the Ministry of Heavy Industries, Government of India.</p><p>CIN: U72100UT2024NPL017533</p></div>
<div><h3>Centres</h3><ul><li><a href="cpm.html">Centre for Precision Manufacturing</a></li><li><a href="ifactory.html">iFactory (Industry 4.0)</a></li><li><a href="rpto.html">Drone RPTO</a></li><li><a href="programmes.html#ev">EV Innovation Lab</a></li><li><a href="events.html">Events and programmes</a></li><li><a href="rural.html">Smart Village Centres</a></li></ul></div>
<div><h3>For you</h3><ul><li><a href="opportunities.html#students">Students</a></li><li><a href="opportunities.html#startups">Start-ups</a></li><li><a href="opportunities.html#industry">Industry</a></li><li><a href="csr.html">CSR partnerships</a></li><li><a href="about.html#team">Our team</a></li><li><a href="contact.html#careers">Careers and tenders</a></li></ul></div>
<div><h3>Contact</h3><ul><li>AARTI Foundation<br>Indian Institute of Technology Roorkee<br>Roorkee, Uttarakhand 247667, India</li><li><a href="mailto:%s">%s</a></li><li><a href="https://www.linkedin.com/company/aarti-allied-and-automotive-research-and-technology-innovation" rel="noopener">LinkedIn</a> &nbsp;&middot;&nbsp; <a href="https://x.com/AARTIIITR" rel="noopener">X</a></li></ul></div>
</div>
<div class="legal"><span>&copy; <span id="yr">2026</span> AARTI Foundation. All rights reserved.</span><span><a href="disclosures.html">Statutory disclosures</a> &nbsp;&middot;&nbsp; <a href="disclosures.html#privacy">Privacy</a> &nbsp;&middot;&nbsp; <a href="disclosures.html#terms">Terms of use</a></span></div>
</div></footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
''' % (e(full), e(desc), kw, url, e(full), e(desc), url, SITE, ld, nav, ph, body, MAIL, MAIL)
    # ?v= on the stylesheet and script, so browsers pick up a changed file instead of an old saved copy
    for a in ('assets/css/site.css', 'assets/js/site.js'):
        doc = doc.replace(a + '"', a + '?v=%x"' % int(os.path.getmtime(os.path.join(OUT, a))))
    with open(os.path.join(OUT, slug), 'w', encoding='utf-8') as f:
        f.write(doc)
    PAGES.append(slug)
