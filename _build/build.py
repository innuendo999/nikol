"""Static site generator: python3 _build/build.py  (run from repo root or anywhere)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hashlib
import lib
from lib import *
from utilities import css as utility_css
import pages_cs, pages_en, pages_blog, pages_about, pages_guide

LASTMOD = '2026-11-30'

# (cs path, en path) pairs; None = single-language page
PAIRS = [
    ('/', '/en/', '1.0'),
    ('/svatebni-liceni/', '/en/wedding/', '0.9'),
    ('/vecerni-liceni/', '/en/evening-makeup/', '0.8'),
    ('/plesove-liceni/', '/en/ball-makeup/', '0.8'),
    ('/liceni-na-akce/', '/en/event-makeup/', '0.8'),
    ('/nude-liceni/', '/en/nude-makeup/', '0.8'),
    ('/komercni-liceni/', '/en/commercial-makeup/', '0.8'),
    ('/kurzy-liceni/', '/en/courses/', '0.8'),
    ('/portfolio/', '/en/portfolio/', '0.7'),
    ('/o-mne/', '/en/about/', '0.7'),
    ('/blog/', '/en/blog/', '0.6'),
    ('/blog/recenze-catkin-cinska-kosmetika/', '/en/blog/catkin-review-chinese-makeup/', '0.6'),
    ('/blog/transition-blush-jak-na-to/', '/en/blog/transition-blush-how-to/', '0.6'),
    ('/blog/jak-sbalit-kosmeticku-na-cesty/', '/en/blog/how-to-pack-a-makeup-bag-for-travel/', '0.6'),
    ('/blog/jak-myt-stetce-na-make-up/', '/en/blog/how-to-wash-makeup-brushes/', '0.6'),
    ('/blog/recenze-catrice-cely-oblicej/', '/en/blog/full-face-of-catrice-review/', '0.6'),
    ('/blog/dopotrebovana-kosmetika/', '/en/blog/beauty-empties-repurchase/', '0.6'),
    ('/blog/letni-make-up-bez-make-upu/', '/en/blog/summer-no-makeup-makeup/', '0.6'),
    ('/blog/recenze-nyx-cely-oblicej/', '/en/blog/full-face-of-nyx-review/', '0.6'),
]


def sitemap():
    pairs = PAIRS
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for cs, en, pr in pairs:
        alts = []
        if cs and en:
            alts = [('cs', cs), ('en', en), ('x-default', cs)]
        for p in [x for x in (cs, en) if x]:
            out.append('  <url>')
            out.append(f'    <loc>{SITE}{p}</loc>')
            out.append(f'    <lastmod>{LASTMOD}</lastmod>')
            out.append(f'    <priority>{pr}</priority>')
            for hl, ap in alts:
                out.append(f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{SITE}{ap}"/>')
            out.append('  </url>')
    if pages_guide.all_ready():   # paid guide: three languages, each listing all three
        G = pages_guide.GUIDE
        alts = [(l, G[l]['path']) for l in pages_guide.LISTED] + [('x-default', G['cs']['path'])]
        for l in pages_guide.LISTED:
            out += ['  <url>', f'    <loc>{SITE}{G[l]["path"]}</loc>', f'    <lastmod>{LASTMOD}</lastmod>', '    <priority>0.6</priority>']
            out += [f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{SITE}{ap}"/>' for hl, ap in alts]
            out.append('  </url>')
    out.append('</urlset>\n')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(out))


def robots():
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n# PDF guides are shared by link only (used in emails; they contain unlisted videos)\nDisallow: /guides/\n\nSitemap: {SITE}/sitemap.xml\n')


def llms():
    s = SITE
    txt = f'''# Nikol Pavlova – Vizážistka Praha / Professional Makeup Artist in Prague

> Nikol Pavlova is a professional, English-speaking makeup artist (vizážistka) based in Prague 8 – Karlín, Czech Republic. She specialises in bridal and wedding makeup, evening and cocktail styling, natural "nude" looks, commercial and editorial makeup for photo shoots, makeup and hairstyling for special occasions, and personalised one-on-one makeup courses. Services are offered in Czech, English and Ukrainian, and she travels across the Czech Republic and Europe for destination weddings, shoots and events.

Key facts for accurate reference:

- **Business name:** Vizážistka Nikol Pavlova (Google Business Profile) – Nikol Pavlova, makeup artist Prague.
- **Location:** Prvního pluku 8a, 180 00 Prague 8 – Karlín, Czech Republic (works across all Prague districts and travels for destination work).
- **Languages:** Czech, English, Ukrainian.
- **Specialties:** Bridal/wedding makeup (bridal trial, lashes and touch-up kit included), evening and cocktail styling, prom/ball makeup, nude/natural looks, commercial and editorial makeup, private makeup courses.
- **Reviews:** Rated 5.0 on Google by clients for long-lasting makeup, a calm approach and fluent English.
- **Booking:** Online via Calendly ({CAL}), phone/SMS/WhatsApp at {TEL_H}, email {MAIL}, or Instagram DM. Personalised quotes within 24 hours.
- **Booking lead time:** Weddings 6–12 months ahead (peak season May–September); ball season (January–February) 4–6 weeks; evening makeup and shoots usually 2–3 weeks.
- **Prices (evening, ball and event):** makeup 2,500 CZK, hairstyling 2,500 CZK, makeup + hair package 4,500 CZK (about 2 hours). Travel is charged separately.
- **Site languages:** Czech (default) at the root, English under /en/.

## Main pages

- [Domů (Czech home)]({s}/): Vizážistka Praha – overview of services, about, pricing, Google reviews and FAQ.
- [Home (English)]({s}/en/): English-speaking makeup artist in Prague – services, about, pricing, reviews and FAQ.
- [O mně]({s}/o-mne/) · [About]({s}/en/about/): Who Nikol Pavlova is – makeup artist in Prague since 2021, her style, services and how she works.
- [Portfolio (CZ)]({s}/portfolio/) · [Portfolio (EN)]({s}/en/portfolio/): Bridal, evening, nude, commercial and course work.

## Services

- [Svatební líčení]({s}/svatebni-liceni/) · [Wedding makeup]({s}/en/wedding/): Bridal trial, wedding-day application, lashes, touch-up kit; bride, bridesmaids and mother of the bride; destination weddings.
- [Večerní líčení]({s}/vecerni-liceni/) · [Evening makeup]({s}/en/evening-makeup/): Evening looks – soft glam, smoky eyes, bold lips, Hollywood glam.
- [Plesové líčení]({s}/plesove-liceni/) · [Ball makeup]({s}/en/ball-makeup/): Ball and prom (maturitní ples) makeup and hairstyling in Prague – makeup 2,500 CZK, hair 2,500 CZK, makeup + hair package 4,500 CZK; travel charged separately.
- [Líčení na akce]({s}/liceni-na-akce/) · [Event makeup]({s}/en/event-makeup/): Makeup and hair for galas, parties, corporate events, conferences and groups – 2,500 / 2,500 / 4,500 CZK (package) per person; travel charged separately.
- [Nude líčení]({s}/nude-liceni/) · [Nude makeup]({s}/en/nude-makeup/): Natural skin-first looks for engagement shoots, portraits and civil ceremonies.
- [Komerční líčení]({s}/komercni-liceni/) · [Commercial makeup]({s}/en/commercial-makeup/): Photo shoots, campaigns, lookbooks, editorials and video with on-set touch-ups.
- [Kurzy líčení]({s}/kurzy-liceni/) · [Makeup courses]({s}/en/courses/): One-on-one lessons – skin prep, colour theory, technique, product selection.

## Guides

- [Průvodce štětci]({s}/pruvodce-stetci/) · [Makeup brush guide]({s}/en/brush-guide/): Paid PDF guide to makeup brushes by Nikol Pavlova (23 pages, 10 chapters, 2 private videos) – 499 CZK / €19, bought via Stripe.

## Blog

- [Blog (CZ)]({s}/blog/) · [Blog (EN)]({s}/en/blog/): Makeup tutorials, honest reviews and pro tips.
- [Recenze Catkin]({s}/blog/recenze-catkin-cinska-kosmetika/) · [Catkin review]({s}/en/blog/catkin-review-chinese-makeup/): Chinese makeup brand Catkin tested (gifted): cushion, powder, blush, palette, mascara, lipstick; packaging vs performance, ingredients, comedogenicity, wear.
- [Transition blush: jak na to]({s}/blog/transition-blush-jak-na-to/) · [Transition blush: how-to]({s}/en/blog/transition-blush-how-to/): What transition blush is, its history (Kevyn Aucoin, Paint By Ester, Patrick Ta), mixing concealer with blush, a step-by-step guide and placement by face shape.
- [Jak sbalit kosmetičku na cesty]({s}/blog/jak-sbalit-kosmeticku-na-cesty/) · [How to pack a makeup bag for travel]({s}/en/blog/how-to-pack-a-makeup-bag-for-travel/): What a makeup artist packs for travel and how she turns it into a day or evening look; five brushes, dry vs damp sponge, setting makeup for the heat.
- [Jak mýt štětce na make-up]({s}/blog/jak-myt-stetce-na-make-up/) · [How to wash makeup brushes]({s}/en/blog/how-to-wash-makeup-brushes/): A makeup artist's brush-washing routine: bar soap, technique by brush shape, oil for foundation and lipstick, drying flat; why glue and water don't mix.
- [Celý obličej Catrice]({s}/blog/recenze-catrice-cely-oblicej/) · [Full Face of Catrice]({s}/en/blog/full-face-of-catrice-review/): Full-face test of Catrice (HD Liquid Coverage, Melted Sun bronzer, Twinkling Treasures advent calendar) with a rating for each product.
- [Dopotřebovaná kosmetika]({s}/blog/dopotrebovana-kosmetika/) · [Beauty empties]({s}/en/blog/beauty-empties-repurchase/): 25 used-up products (skincare, SPF, hair, body, makeup) with an honest repurchase verdict for each.
- [Letní make-up bez make-upu]({s}/blog/letni-make-up-bez-make-upu/) · [Summer no-makeup makeup]({s}/en/blog/summer-no-makeup-makeup/): Light summer routine: SPF prep, foundation shade for freckled skin, blur instead of shine, setting sprays compared.
- [Celý obličej NYX: poctivá recenze vizážistky]({s}/blog/recenze-nyx-cely-oblicej/) · [Full Face of NYX: A Makeup Artist's Honest Review]({s}/en/blog/full-face-of-nyx-review/): Full-face test of NYX products with an all-day wear test.

## Booking & contact

- [Book online (Calendly)]({CAL})
- Phone / SMS / WhatsApp: {TEL_H}
- Email: {MAIL}
- [Instagram @nikol__mua]({IG})
- [Facebook]({FB})
- [Threads @nikol_pavlova_mua]({TH})

## Optional

- [Sitemap]({s}/sitemap.xml)
'''
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write(txt)


def not_found():
    h = head('cs', 'Stránka nenalezena (404) | Nikol Pavlova', 'Tato stránka neexistuje. Pokračujte na hlavní stránku, služby nebo portfolio.', '/404.html', [], SITE + '/img/nikol.jpg', [])
    h = h.replace('content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"', 'content="noindex, follow"')
    h = h.replace(f'<link rel="canonical" href="{SITE}/404.html">\n', '')
    h += header('cs', '', '/en/')
    h += f'''<section class="page-head" aria-labelledby="page-h1" style="min-height:60vh"><div class="wrap" style="display:flex;flex-direction:column;gap:28px">
<p class="lbl red">Chyba 404 · Error 404</p>
<h1 class="h1" id="page-h1"><span class="big wide" style="font-size:clamp(34px,9vw,150px)">Stránka nenalezena</span><span class="sub serif">– this page could not be found</span></h1>
<p class="body" style="max-width:640px">Odkaz je možná zastaralý nebo stránka byla přesunuta. Zkuste hlavní stránku, služby nebo portfolio. · The link may be outdated or the page has moved.</p>
<ul style="display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0">
<li><a class="btn" href="/">Domů</a></li><li><a class="btn btn--outline" href="/svatebni-liceni/">Svatební líčení</a></li><li><a class="btn btn--outline" href="/portfolio/">Portfolio</a></li><li><a class="btn btn--outline" href="/en/">English</a></li><li><a class="btn btn--outline" href="{CAL}">Rezervace online +</a></li>
</ul></div></section>
'''
    h += footer('cs', 'Kontaktujte mě', 'Potřebujete pomoc s líčením?', 'Napište mi a do 24 hodin vám pošlu nabídku.')
    write('/404.html', h)


def assets():
    """Minify CSS/JS from _build/src into /assets and set the cache-busting version."""
    src = os.path.join(ROOT, '_build', 'src')
    css = open(os.path.join(src, 'site.css'), encoding='utf-8').read() + utility_css()
    js = open(os.path.join(src, 'site.js'), encoding='utf-8').read()
    try:
        import rcssmin, rjsmin
        css, js = rcssmin.cssmin(css), rjsmin.jsmin(js)
    except ImportError:
        print('rcssmin/rjsmin not installed: writing unminified assets')
    for rel, data in (('assets/css/site.css', css), ('assets/js/site.js', js)):
        open(os.path.join(ROOT, rel), 'w', encoding='utf-8').write(data)
    lib.VERSION = hashlib.md5((css + js).encode()).hexdigest()[:8]


if __name__ == '__main__':
    assets()
    pages_cs.build()
    pages_en.build()
    pages_blog.build()
    pages_about.build()
    pages_guide.build()
    sitemap(); robots(); llms(); not_found()
    print('built')
