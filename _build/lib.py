import json, re, pathlib, html, urllib.parse
import art, pagemap
HOME = pathlib.Path.home()
BASE = HOME/'site'
SITE = 'https://ammaradelseo.github.io'
GA = 'G-E98GHGEFS1'
META = json.load(open(HOME/'build/meta.json', encoding='utf-8'))

_sr = (BASE/'seo-review/index.html').read_text(encoding='utf-8')
ASSETS = re.search(r'<link rel="icon".*?</script>', _sr, re.S).group(0)
# strip the old theme bootstrap (we ship our own, with prefers-color-scheme)
ASSETS = re.sub(r'<script[^>]*>(?:(?!</script>).)*?dataset\.theme(?:(?!</script>).)*?</script>', '', ASSETS, flags=re.S)
ASSETS = re.sub(r'<script[^>]*>(?:(?!</script>).)*?prefers-color-scheme(?:(?!</script>).)*?</script>', '', ASSETS, flags=re.S)
BASE_CSS = re.search(r'<style>(.*?)</style>', _sr, re.S).group(1)

NAV = {
 'en': [('About','/about/'),('Results','/#results'),('Case studies','/cases/'),
        ('Articles','/blog/'),('Services','/services/'),('Contact','/contact/')],
 'ar': [('نبذة','/ar/about/'),('النتائج','/ar/#results'),('دراسات الحالة','/ar/cases/'),
        ('مقالات','/ar/blog/'),('الخدمات','/ar/services/'),('تواصل','/ar/contact/')],
}
BRAND = {'en':'Ammar Adel','ar':'عمار عادل'}
HOMEURL = {'en':'/','ar':'/ar/'}
FOOT = {'en':'Ammar Adel · Arabic &amp; English SEO Content Writer and SEO Specialist · <a href="/privacy/">Privacy</a>',
        'ar':'عمار عادل · كاتب محتوى SEO وأخصائي تحسين محركات البحث · <a href="/ar/privacy/">الخصوصية</a>'}
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="any">'
 '<link rel="icon" type="image/svg+xml" href="/img/icon.svg">'
 '<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">'
 '<link rel="manifest" href="/site.webmanifest">')
T = {
 'en': dict(nav='Main navigation', menu='Menu', theme='Switch to dark mode', theme_back='Switch to light mode',
            lang='Language', home='Home', open='Open menu', close='Close menu'),
 'ar': dict(nav='القائمة الرئيسية', menu='القائمة', theme='التبديل إلى الوضع الليلي', theme_back='التبديل إلى الوضع النهاري',
            lang='اللغة', home='الرئيسية', open='فتح القائمة', close='إغلاق القائمة'),
}

# ---- new header / dark mode / contrast overrides (appended after the base sheet) ----
THEME_CSS = '''
:root{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
html{background:var(--bg)}
body{transition:background-color .2s,color .2s}
nav .w{display:flex;align-items:center;gap:12px;height:64px;overflow:visible}
nav .mn{display:flex;align-items:center;justify-content:center;gap:2px;flex:1 1 auto;min-width:0}
nav .ac{display:flex;align-items:center;gap:8px;flex:0 0 auto;direction:ltr}
nav .brand{flex:0 0 auto;color:var(--ink);font-weight:800;font-size:1.04rem;letter-spacing:-.2px;text-decoration:none;padding:0;white-space:nowrap}
nav .brand:hover{color:var(--a);background:none}
nav a.on{background:var(--card2);color:var(--ink)}
#th{display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer;border-radius:999px;width:36px;height:36px;line-height:1;flex:none;margin:0;padding:0}
#th svg{width:18px;height:18px;display:block;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
#th .ic-sun{display:none}
:root[data-theme=dark] #th .ic-moon{display:none}
:root[data-theme=dark] #th .ic-sun{display:block}
#th:hover{border-color:var(--a);color:var(--a)}
#mb{display:none;align-items:center;justify-content:center;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer;border-radius:999px;width:38px;height:38px;font-size:1.15rem;line-height:1;flex:none;margin:0;padding:0}
#mb:hover{border-color:var(--a);color:var(--a)}
nav .tg{margin:0}
nav .tg a{padding:6px 10px!important}
#mm{display:none}
@media(max-width:820px){
 nav .mn{display:none}
 #mb{display:inline-flex}
 nav .w{height:58px;gap:8px}
 nav .brand{font-size:.97rem;display:inline-block!important}
 nav.open #mm{display:flex;flex-direction:column;gap:2px;padding:8px 20px 14px;border-top:1px solid var(--line);background:var(--card)}
 nav.open #mm a{display:block;padding:12px 10px;font-size:1rem;border-radius:10px;color:var(--ink);font-weight:600;text-decoration:none}
 nav.open #mm a:hover,nav.open #mm a.on{background:var(--card2);color:var(--a)}
}
@media(max-width:380px){nav .brand{font-size:.9rem}nav .tg a{padding:5px 7px!important;font-size:.78rem}}
/* opaque sticky header so nothing shows through it, and anchor jumps clear it */
nav{background:var(--bg);backdrop-filter:none}
html{scroll-padding-top:74px}
/* the breadcrumb is a nav landmark, so the sticky nav rule was catching it: it must scroll with the page */
.bc{position:static;top:auto;z-index:auto;border:0;background:transparent;backdrop-filter:none;scroll-margin-top:74px}
/* featured article on the blog index: a card, with a heading that is not a link-blue billboard */
.featured{display:block;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin:18px 0}
.featured:hover{border-color:var(--a)}
.featured .k{display:inline-block;background:var(--card2);color:var(--a);border-radius:999px;padding:4px 11px;font-size:.78rem;font-weight:700}
.featured h2{font-size:1.26rem;margin:10px 0 6px;color:var(--ink);line-height:1.35}
.featured p{color:var(--muted);font-size:.95rem;margin:0}
figure.shot figcaption a{font-weight:700}
'''

THEME_HEAD = ('<script>(function(){var t=null;try{t=localStorage.getItem("theme")}catch(e){}'
 'if(t!=="dark"&&t!=="light"){t=(window.matchMedia&&window.matchMedia("(prefers-color-scheme:dark)").matches)?"dark":"light"}'
 'var d=document.documentElement;d.setAttribute("data-theme",t);d.style.colorScheme=t;})();</script>\n')

def theme_js(lang):
    t = T[lang]
    return ('<script>(function(){var d=document.documentElement,b=document.getElementById("th");'
     'function paint(){if(!b)return;var k=d.getAttribute("data-theme")==="dark";'
     'b.setAttribute("aria-pressed",k?"true":"false");'
     'b.setAttribute("aria-label",k?%s:%s);b.title=k?%s:%s;}'
     'if(b){paint();b.addEventListener("click",function(){var n=d.getAttribute("data-theme")==="dark"?"light":"dark";'
     'd.setAttribute("data-theme",n);d.style.colorScheme=n;try{localStorage.setItem("theme",n)}catch(e){}paint();});}'
     'var mb=document.getElementById("mb"),nv=document.querySelector("nav");'
     'if(mb&&nv){mb.addEventListener("click",function(){var o=nv.classList.toggle("open");'
     'mb.setAttribute("aria-expanded",o?"true":"false");mb.setAttribute("aria-label",o?%s:%s);});}'
     'window.addEventListener("storage",function(e){if(e.key==="theme"&&(e.newValue==="dark"||e.newValue==="light")){d.setAttribute("data-theme",e.newValue);d.style.colorScheme=e.newValue;paint();}});'
     '})();</script>\n') % (json.dumps(t['theme_back']), json.dumps(t['theme']), json.dumps(t['theme_back']),
                            json.dumps(t['theme']), json.dumps(t['close']), json.dumps(t['open']))

GA_HEAD = ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>\n'
           '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag(\'js\',new Date());gtag(\'config\',\'%s\');</script>\n' % (GA, GA))
GA_CLICK = ('<script>document.addEventListener("click",function(e){var a=e.target&&e.target.closest?e.target.closest("a"):null;if(!a)return;'
 'var h=a.getAttribute("href")||"";var ev=h.indexOf("wa.me")>-1?"contact_whatsapp":(h.indexOf("mailto:")===0?"contact_email":(h.indexOf("linkedin.com")>-1?"contact_linkedin":null));'
 'if(ev&&typeof gtag==="function"){gtag("event",ev,{link_url:h,page_path:location.pathname});}});</script>\n')

def alt_of(url, target):
    is_ar = url=='/ar/' or url.startswith('/ar/')
    if target=='ar':
        return url if is_ar else ('/ar/' if url=='/' else '/ar'+url)
    return ('/' if url=='/ar/' else '/'+url[4:]) if is_ar else url

def nav_html(lang, url, home=False):
    t = T[lang]
    cur_ar = url.startswith('/ar/') or url=='/ar/'
    tg = ('<div class="tg" role="group" aria-label="%s">'
          '<a href="%s" hreflang="en" lang="en" class="%s">EN</a>'
          '<a href="%s" hreflang="ar" lang="ar" class="%s">عربي</a></div>'
          % (t['lang'], alt_of(url,'en'), '' if cur_ar else 'on', alt_of(url,'ar'), 'on' if cur_ar else ''))
    def link(text, href):
        if home and href.startswith(HOMEURL[lang]+'#'):
            href = '#'+href.split('#',1)[1]
        on = ''
        if not home:
            if href.rstrip('/') == url.rstrip('/') and href not in ('/', '/ar/'):
                on = ' on'
            elif href.rstrip('/') in ('/#results','/ar/#results') and url in ('/','/ar/'):
                on = ''
        cur = ' aria-current="page"' if on.strip() == 'on' else ''
        return '<a href="%s" class="%s"%s>%s</a>' % (href, on.strip(), cur, text)
    links = ''.join(link(x, h) for x, h in NAV[lang])
    icons = ('<svg class="ic-moon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
             '<path d="M21 12.8A8.5 8.5 0 1 1 11.2 3a6.8 6.8 0 0 0 9.8 9.8z"/></svg>'
             '<svg class="ic-sun" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
             '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.2 5.2l1.4 1.4M17.4 17.4l1.4 1.4M18.8 5.2l-1.4 1.4M6.6 17.4l-1.4 1.4"/></svg>')
    ac = ('<div class="ac">%s<button id="th" type="button" aria-label="%s" title="%s" aria-pressed="false">%s</button>'
          '<button id="mb" type="button" aria-label="%s" aria-expanded="false" aria-controls="mm">&#9776;</button></div>'
          % (tg, t['theme'], t['theme'], icons, t['open']))
    mn = '<div class="mn">%s</div>' % links
    brand = '<a class="brand" href="%s">%s</a>' % (HOMEURL[lang], BRAND[lang])
    inner = ac + mn + brand if lang == 'en' else brand + mn + ac
    return ('<nav aria-label="%s"><div class="w">%s</div><div id="mm">%s</div></nav>'
            % (t['nav'], inner, links))

def og_url(url):
    v = META.get(url, {}).get('ogv', 'v3')
    return '%s/img/og/%s-%s.png' % (SITE, pagemap.og_slug(url), v)

def art_label(url):
    return pagemap.alt(url).replace('"', '&quot;')

def with_art(url, body):
    """Insert the page's own figure after the intro, before the first section."""
    if url in pagemap.NO_INLINE:
        return body
    fig = '<figure class="art">%s</figure>' % art.svg(pagemap.key(url), pagemap.alt(url))
    i = -1
    m = re.search(r'<p class="tl">.*?</p>', body, re.S)
    if m:
        i = m.end()
    else:
        j = body.find('</h1>')
        i = j + 5 if j >= 0 else 0
    return body[:i] + fig + body[i:]

# ---------- breadcrumbs ----------
CRUMB_LABEL = {}
for _en, _pair in (('about', ('About', 'نبذة')), ('services', ('Services', 'الخدمات')),
                   ('cases', ('Case studies', 'دراسات الحالة')), ('blog', ('Articles', 'مقالات')),
                   ('contact', ('Contact', 'تواصل')), ('seo-review', ('Free review', 'مراجعة مجانية')),
                   ('privacy', ('Privacy', 'الخصوصية'))):
    CRUMB_LABEL['/%s/' % _en] = _pair
    CRUMB_LABEL['/ar/%s/' % _en] = _pair

# short leaf labels for narrow screens (the trail leaf is the page's own H1)
BC_SHORT = {
    '/cases/taj-al-arous/': 'Taj Al Arous case study',
    '/ar/cases/taj-al-arous/': 'تاج العروس: دراسة حالة',
    '/cases/libra-advisor/': 'Libra Advisor case study',
    '/ar/cases/libra-advisor/': 'Libra Advisor: دراسة حالة',
    '/cases/wasl/': 'Wasl case study',
    '/ar/cases/wasl/': 'وصل: دراسة حالة',
    '/cases/awlad-moawad/': 'Awlad Moawad case study',
    '/ar/cases/awlad-moawad/': 'أولاد معوض: دراسة حالة',
    '/cases/shady-zidan/': 'Shady Zidan case study',
    '/ar/cases/shady-zidan/': 'شادي زيدان: دراسة حالة',
    '/cases/pharmacy/': 'Pharmacy case study',
    '/ar/cases/pharmacy/': 'دراسة حالة صيدلية',
    '/services/seo-content-writing/': 'SEO content writing',
    '/ar/services/seo-content-writing/': 'كتابة محتوى SEO',
    '/ar/services/technical-seo/': 'SEO التقني',
    '/ar/services/local-seo/': 'SEO المحلي',
    '/ar/services/ecommerce-seo/': 'SEO للمتاجر',
    '/services/local-seo/': 'Local SEO',
    '/services/technical-seo/': 'Technical SEO',
    '/services/ecommerce-seo/': 'E-commerce SEO',
    '/seo-review/': 'Free SEO review',
    '/ar/seo-review/': 'مراجعة مجانية',
}

def crumbs(url):
    """(name, href) list from home to this page, same language throughout."""
    ar = url.startswith('/ar/')
    home = ('الرئيسية', '/ar/') if ar else ('Home', '/')
    if url in ('/', '/ar/'):
        return [home]
    rest = url[4:] if ar else url
    parts = [x for x in rest.strip('/').split('/') if x]
    out = [home]
    for i, seg in enumerate(parts):
        href = ('/ar/' if ar else '/') + '/'.join(parts[:i+1]) + '/'
        label = CRUMB_LABEL.get(href)
        if label:
            out.append((label[1] if ar else label[0], href))
        else:
            out.append((None, href))  # leaf: filled from the page's own heading
    return out

def breadcrumb_html(url, leaf_name):
    items = crumbs(url)
    if len(items) < 2:
        return ''
    lis = []
    for i, (name, href) in enumerate(items):
        name = name or leaf_name
        if i == len(items) - 1:
            sh = BC_SHORT.get(url)
            if sh:
                lis.append('<li aria-current="page" data-short="%s">'
                           '<span class="bf">%s</span></li>' % (sh, name))
            else:
                lis.append('<li aria-current="page">%s</li>' % name)
        else:
            lis.append('<li><a href="%s">%s</a></li>' % (href, name))
    label = 'مسار التنقل' if url.startswith('/ar/') else 'Breadcrumb'
    return '<nav class="bc" aria-label="%s"><ol>%s</ol></nav>' % (label, ''.join(lis))

def breadcrumb_ld(url, leaf_name):
    items = crumbs(url)
    if len(items) < 2:
        return None
    el = []
    for i, (name, href) in enumerate(items):
        el.append('{"@type": "ListItem", "position": %d, "name": %s, "item": %s}'
                  % (i + 1, json.dumps(name or leaf_name, ensure_ascii=False),
                     json.dumps(SITE + href)))
    return '{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [%s]}' % ', '.join(el)

# ---------- FAQ schema built from the visible questions ----------
FAQ_H2 = ('questions clients ask', 'أسئلة العملاء', 'أسئلة شائعة', 'أسئلة قبل أن تبدأ', 'أسئلة يتكرر')

def _text(x):
    x = re.sub(r'<[^>]+>', '', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).strip()

def faq_schema(body):
    pairs = []
    for sec in re.findall(r'<section[^>]*>(.*?)</section>', body, re.S):
        h2 = re.search(r'<h2[^>]*>(.*?)</h2>', sec, re.S)
        if not h2 or _text(h2.group(1)).lower() not in [x.lower() for x in FAQ_H2]:
            continue
        for m in re.finditer(r'<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>', sec, re.S):
            q, a = _text(m.group(1)), _text(m.group(2))
            if q and a:
                pairs.append((q, a))
    if not pairs:
        return None
    items = ', '.join('{"@type": "Question", "name": %s, "acceptedAnswer": {"@type": "Answer", "text": %s}}'
                      % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False)) for q, a in pairs)
    return '{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [%s]}' % items

# ---------- WhatsApp prefilled messages ----------
WA = {'ar': 'أهلًا عمار، وصلت لصفحة «%s» من موقعك وعايز أعرف تفاصيل.',
      'en': 'Hi Ammar, I came from your "%s" page and I would like to know more.'}

def wa_prefill(body, lang, name):
    msg = WA[lang] % name
    url = 'https://wa.me/201144349811?text=' + urllib.parse.quote(msg)
    return body.replace('href="https://wa.me/201144349811"', 'href="%s"' % url)

def h1_of(body, fallback):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    return _text(m.group(1)) if m else fallback

OG_TYPE = {'/': 'website', '/ar/': 'website', '/about/': 'profile', '/ar/about/': 'profile'}

def og_type(url):
    if url in OG_TYPE:
        return OG_TYPE[url]
    if '/blog/' in url and url not in ('/blog/', '/ar/blog/'):
        return 'article'
    return 'website'

SKIP = '<a class="skip" href="#main">%s</a>'

COOKIE = ('<div id="ck" class="ck" role="region" aria-label="%s" hidden>'
          '<p>%s</p><button type="button" id="cka">%s</button></div>'
          '<script>(function(){try{if(localStorage.getItem("ck")==="1")return}catch(e){}'
          'var b=document.getElementById("ck"),a=document.getElementById("cka");if(!b)return;b.hidden=false;'
          'a.addEventListener("click",function(){b.hidden=true;try{localStorage.setItem("ck","1")}catch(e){}});})();</script>')

LIGHTBOX = ''

# acknowledgement notice only: there is no consent gate, so the words say exactly that
CK = {'ar': ('إشعار الكوكيز',
             'هذا الموقع يستخدم Google Analytics لعدّ القراءات فقط: بلا إعلانات ولا بيع بيانات. '
             '<a href="/ar/privacy/">التفاصيل</a>', 'حسنًا'),
      'en': ('Cookie notice',
             'This site uses Google Analytics to count reads only: no ads, no data selling. '
             '<a href="/privacy/">Details</a>', 'OK')}

FULL = {'ar': 'بالحجم الكامل', 'en': 'Full size'}

def shot_links(body, lang):
    """Every evidence screenshot gets a visible full-size link: at 375px it renders about 335px wide."""
    lbl = FULL[lang]
    def rep(m):
        blk = m.group(0)
        blk = re.sub(r'\s*<a [^>]*>\s*(?:افتح الصورة بالحجم الكامل|Open the image at full size|بالحجم الكامل|Full size)\s*</a>', '', blk)
        src = re.search(r'<figure class="shot"><a [^>]*href="([^"]+)"', blk)
        if not src:
            return blk
        link = '<a href="%s" target="_blank" rel="noopener">%s</a>' % (src.group(1), lbl)
        if '<figcaption>' in blk:
            return blk.replace('</figcaption>', ' ' + link + '</figcaption>', 1)
        return blk.replace('</figure>', '<figcaption>' + link + '</figcaption></figure>', 1)
    return re.sub(r'<figure class="shot">.*?</figure>', rep, body, flags=re.S)

def page(url, body, crumbs_arg=None):
    m = META[url]
    lang = m['lang']
    d = 'rtl' if lang=='ar' else 'ltr'
    name = h1_of(body, m['title'])
    alts = ''.join('<link rel="alternate" hreflang="%s" href="%s">' % (k, v) for k, v in m['alts'])
    lds = [x for x in m['ld'] if '"BreadcrumbList"' not in x]
    bc = breadcrumb_ld(url, name)
    if bc: lds.append(bc)
    fq = faq_schema(body)
    if fq: lds.append(fq)
    lds = ''.join('<script type="application/ld+json">%s</script>\n' % x for x in lds)
    home = url in ('/', '/ar/')
    body = shot_links(wa_prefill(body, lang, name), lang)
    bch = breadcrumb_html(url, name)
    skip = SKIP % ('تخطَّ إلى المحتوى' if lang=='ar' else 'Skip to content')
    ck = COOKIE % CK[lang]
    lb = LIGHTBOX
    head = ['<!doctype html>\n<html lang="', lang, '" dir="', d, '"><head><meta charset="UTF-8">', ASSETS, '\n',
            THEME_HEAD,
            '<title>', m['title'], '</title>\n',
            '<meta name="description" content="', m['desc'], '">\n', ICONS, '\n',
            '<link rel="canonical" href="', m['canonical'], '">\n', alts, '\n',
            '<meta property="og:type" content="', og_type(url), '">',
            '<meta property="og:title" content="', m['title'], '">',
            '<meta property="og:description" content="', m['desc'], '"><meta property="og:url" content="', m['canonical'], '">',
            '<meta property="og:image" content="', og_url(url), '">',
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
            '<meta property="og:image:alt" content="', art_label(url), '">',
            '<meta property="og:site_name" content="Ammar Adel"><meta property="og:locale" content="',
            ('ar_EG' if m['lang']=='ar' else 'en_US'), '">',
            '<meta name="twitter:card" content="summary_large_image">',
            '<meta name="twitter:image" content="', og_url(url), '">',
            '<meta name="twitter:title" content="', m['title'], '">',
            '<meta name="twitter:description" content="', m['desc'], '">\n', lds,
            '<style>', BASE_CSS, '</style>\n<style>', THEME_CSS, '</style>\n<style>', PAGE_CSS, '</style>\n<style>', SKIP_CSS, '</style>\n',
            GA_HEAD, '</head><body>\n', skip, '\n',
            nav_html(lang, url, home), '\n<main class="w pg" id="main">\n', bch, body, '</main>\n',
            '<footer>', FOOT[lang], '</footer>\n', ck, '\n', lb, '\n',
            GA_CLICK, theme_js(lang), '</body></html>\n']
    return ''.join(head)

def write(url, body):
    rel = META[url]['file']
    p = BASE/rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page(url, with_art(url, body)), encoding='utf-8')

def sitemap(extra_lastmod=None):
    urls = sorted(META.keys())
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in urls:
        m = META[u]
        lm = m.get('lastmod') or ('2026-12-06' if 'seo-review' in u else '2026-12-16')
        out.append('  <url>')
        out.append('    <loc>%s%s</loc>' % (SITE, u))
        out.append('    <lastmod>%s</lastmod>' % lm)
        for k, v in m['alts']:
            out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (k, v))
        out.append('  </url>')
    out.append('</urlset>')
    (BASE/'sitemap.xml').write_text('\n'.join(out)+'\n', encoding='utf-8')
    # a second, minimal copy at its own path: no hreflang alternates (they live in each page's head anyway)
    plain = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lm = META[u].get('lastmod') or ('2026-12-06' if 'seo-review' in u else '2026-12-16')
        plain.append('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>' % (SITE, u, lm))
    plain.append('</urlset>')
    (BASE/'sitemap-plain.xml').write_text('\n'.join(plain)+'\n', encoding='utf-8')
    print('sitemap urls:', len(urls), '| plain copy written')

SKIP_CSS = ('.skip{position:absolute;inset-inline-start:-9999px;top:0;background:var(--a);color:#fff;padding:10px 16px;'
 'border-radius:0 0 10px 0;z-index:99;font-weight:700}'
 '.skip:focus{inset-inline-start:0}'
 '.bc{margin:0 0 10px}.bc ol{list-style:none;display:flex;flex-wrap:wrap;gap:6px;padding:0;margin:0;font-size:.86rem;color:var(--muted)}'
 '.bc li:not(:last-child)::after{content:"›";margin-inline-start:6px;color:var(--line)}'
 'html[dir=rtl] .bc li:not(:last-child)::after{content:"‹"}'
 '.bc li{white-space:nowrap}'
 '@media (max-width:480px){.bc li[data-short] .bf{display:none}'
 '.bc li[data-short]::after{content:attr(data-short)}}'
 '.bc a{color:var(--muted);text-decoration:none}.bc a:hover{color:var(--a);text-decoration:underline}'
 '.bc [aria-current]{color:var(--ink);font-weight:600}'
 '.ck{position:fixed;inset-inline:12px;bottom:12px;max-width:560px;margin:auto;background:var(--card);border:1px solid var(--line);'
 'border-radius:14px;padding:12px 14px;display:flex;gap:12px;align-items:center;box-shadow:0 8px 30px rgba(0,0,0,.12);z-index:60}'
 '.ck[hidden]{display:none}.ck p{margin:0;font-size:.85rem;color:var(--muted);line-height:1.5}'
 '.ck button{flex:none;border:1px solid var(--a);background:var(--a);color:#fff;border-radius:10px;padding:8px 14px;font:inherit;font-weight:700;cursor:pointer}'
 '.lb{position:fixed;inset:0;background:rgba(10,14,22,.86);z-index:80;display:flex;align-items:center;justify-content:center;padding:16px}'
 '.lb[hidden]{display:none}.lb img{max-width:100%;max-height:92vh;width:auto;height:auto;border-radius:10px;background:#fff}'
 '.lb .lbx{position:absolute;top:12px;inset-inline-end:12px;background:#fff;color:#111;border:0;border-radius:999px;width:40px;height:40px;font-size:18px;cursor:pointer}'
 'figure.shot{margin:20px 0}figure.shot a{display:block}'
 'figure.shot img{width:100%;height:auto;display:block;border:1px solid var(--line);border-radius:12px;background:#fff}'
 'figure.shot figcaption{color:var(--muted);font-size:.8rem;margin-top:8px;line-height:1.6}'
 '@media(max-width:700px){figure.shot img{border-radius:10px}.lb img{max-height:86vh}}'
)

PAGE_CSS = ('a.card{display:block;color:inherit;text-decoration:none;transition:border-color .15s,transform .15s}'
 'a.card:hover{border-color:var(--a)}a.card:hover h3{color:var(--a)}'
 '.pg .kps{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}'
 '.pg .kps span{background:var(--card2);border-radius:10px;padding:6px 12px;font-weight:700;font-size:.9rem}'
 '.pg figure{margin:18px 0 0}.pg figure img{width:100%;border:1px solid var(--line);border-radius:12px;display:block}'
 '.pg figure.art{margin:20px 0 4px}.pg figure.art svg{width:100%;height:auto;display:block;border-radius:14px}'
 '@media(max-width:700px){.pg figure.art{margin:16px 0 2px}.pg figure.art svg{border-radius:10px}}'
 '.pg figcaption{color:var(--muted);font-size:.8rem;margin-top:6px}'
 '.cat{display:inline-block;background:var(--card2);color:var(--a);border-radius:999px;padding:4px 11px;font-size:.78rem;font-weight:700;margin-inline-end:8px}'
 '.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin-top:18px}'
 '@media(max-width:700px){.grid{grid-template-columns:1fr}}'
 '.cs-card{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;text-decoration:none;color:inherit}'
 '.cs-card:hover{border-color:var(--a)}.cs-card h2{font-size:1.12rem;margin:8px 0 4px}'
 '.cs-card p{color:var(--muted);font-size:.9rem;margin:6px 0 0}'
 '.cs-card .kps{margin-top:10px}'
 '.pg{padding:56px 20px 20px}.pg h1{margin:0 0 12px}.pg p,.pg li{line-height:1.85}'
 '.pg ul{padding-inline-start:22px}.pg .tl{color:var(--a);font-weight:700;font-size:1.1rem}'
 '@media(max-width:700px){.pg{padding-top:34px}}'
 'html[dir=rtl] .pg,html[dir=rtl] .pg p,html[dir=rtl] .pg li,html[dir=rtl] .pg h1,html[dir=rtl] .pg h2,html[dir=rtl] .pg h3{text-align:right}'
 '@media(max-width:700px){#cases .csgrid{grid-template-columns:1fr!important}}'
)
