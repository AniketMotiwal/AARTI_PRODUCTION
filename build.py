import os, datetime
import tpl, pages1, pages2, pages3, pages4
from tpl import *
page('404.html', 'Page not found', 'The page you were looking for is not here.', sec('<p>The page may have moved when this website was rebuilt.</p><div class="btns"><a class="btn" href="index.html">Go to the home page</a><a class="btn alt" href="contact.html">Contact us</a></div>'), h1='Page not found', lead='Sorry, we could not find that page.')
today = datetime.date.today().isoformat()
urls = [p for p in PAGES if p != '404.html']
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (SITE, '' if u == 'index.html' else u, today) for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n' % SITE)
print(len(PAGES), 'pages:', ' '.join(PAGES))
