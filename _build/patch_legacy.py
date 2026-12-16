import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path.home()/'build'))
import lib
BASE = pathlib.Path.home()/'site'
for url in ('/seo-review/','/ar/seo-review/'):
    rel = lib.META[url]['file']; lang = lib.META[url]['lang']
    p = BASE/rel; s = p.read_text(encoding='utf-8')
    s = re.sub(r'<script>try\{document\.documentElement\.dataset\.theme.*?</script>', lib.THEME_HEAD.strip(), s, count=1, flags=re.S)
    nav = re.search(r'<nav\s[^>]*>.*?</nav>', s, re.S)
    assert nav, url
    s = s[:nav.start()] + lib.nav_html(lang, url) + s[nav.end():]
    # theme sheet: always regenerated from the current lib.THEME_CSS, so these two pages cannot fall behind it
    s = re.sub(r'<style data-x="theme">.*?</style>\n?', '', s, flags=re.S)
    s = re.sub(r'<style>(?:(?!</style>).)*color-scheme:light(?:(?!</style>).)*</style>\n?', '', s, flags=re.S)
    s = s.replace('</head>', '<style data-x="theme">' + lib.THEME_CSS + '</style>\n</head>', 1)
    # the two legacy pages keep their own body bytes, but they must run the same component CSS as every other page
    s = re.sub(r'<style data-x="comp">.*?</style>\n?', '', s, flags=re.S)
    s = s.replace('</head>', '<style data-x="comp">' + lib.PAGE_CSS + lib.SKIP_CSS + '</style>\n</head>', 1)
    # head-level SEO only: title, description and the share card (body stays byte-identical)
    m = lib.META[url]
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % m['title'], s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % m['desc'], s, count=1)
    s = re.sub(r'<meta (?:property|name)="(?:og:image|og:image:width|og:image:height|og:image:alt|twitter:card|twitter:image|twitter:title|twitter:description)"[^>]*>\n?', '', s)
    card = ('<meta property="og:image" content="%s"><meta property="og:image:width" content="1200">'
            '<meta property="og:image:height" content="630"><meta property="og:image:alt" content="%s">'
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%s">\n'
            % (lib.og_url(url), lib.art_label(url), lib.og_url(url)))
    s = re.sub(r'<meta property="og:site_name"[^>]*>\n?', '', s)
    card = '<meta property="og:site_name" content="Ammar Adel">' + card
    s = s.replace('</head>', card + '</head>', 1)
    s = re.sub(r'<div id="lb".*?</script>', '', s, flags=re.S)
    if 'apple-touch-icon' not in s:
        s = s.replace('</head>', lib.ICONS + '\n</head>', 1)
    # skip link, cookie notice and theme script: refreshed from lib every run, never left as an old copy
    s = re.sub(r'<a class="skip"[^>]*>.*?</a>\n?', '', s, flags=re.S)
    s = s.replace('<body>', '<body>' + (lib.SKIP % ('تخطَّ إلى المحتوى' if lang=='ar' else 'Skip to content')), 1)
    s = re.sub(r'<div id="ck".*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</body>', (lib.COOKIE % lib.CK[lang]) + lib.LIGHTBOX + '</body>', 1)
    s = re.sub(r'<script>(?:(?!</script>).)*getElementById\("th"\)(?:(?!</script>).)*</script>\n?', '', s, flags=re.S)
    s = s.replace('</body>', lib.theme_js(lang) + '</body>', 1)
    p.write_text(s, encoding='utf-8')
    print('patched', rel)
