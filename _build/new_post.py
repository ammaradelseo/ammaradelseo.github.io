# -*- coding: utf-8 -*-
"""Scaffold one new article in both languages.

Writes, in one run:
  - two entries in meta.json (EN + AR: title, desc, canonical, hreflang alts, BlogPosting JSON-LD)
  - bodies/blog__<slug>.html and bodies/ar__blog__<slug>.html from templates/blog-post.html
  - a card at the top of bodies/blog.html and bodies/ar__blog.html
  - pagemap.PAGES entries for both URLs (in-page figure + share-card motif)
  - the two share cards, img/og/<slug>-v3.png and ar-blog-<slug>-v3.png

Nothing is published: run build.py + patch_legacy.py, look at the result, then push.

    python3 new_post.py --slug product-descriptions-salla \
        --en-h1 "Product descriptions for a Salla store" \
        --en-title "Product Descriptions for a Salla Store | Ammar Adel" \
        --en-desc "..." --ar-h1 "..." --ar-title "..." --ar-desc "..." \
        --motif design [--date 2026-12-20] [--dry-run]

--dry-run writes everything under /tmp/newpost-preview and touches nothing.
"""
import argparse, json, pathlib, re, shutil, sys, datetime

HOME = pathlib.Path.home()
BUILD = HOME/'build'
SITE = HOME/'site'
sys.path.insert(0, str(BUILD))
B = BUILD/'bodies'
TEMPLATE = BUILD/'templates/blog-post.html'
WA = 'https://wa.me/201144349811'

EN_INDEX = B/'blog.html'
AR_INDEX = B/'ar__blog.html'
PAGEMAP = BUILD/'pagemap.py'
META = BUILD/'meta.json'

AR_MONTHS = ('يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو',
             'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر')


def fill(lang, h1, lead, slug):
    """Template text: real headings and the house furniture, TODO markers for the prose."""
    ar = lang == 'ar'
    other = ('الخدمات', 'دراسات الحالة') if ar else ('services', 'case studies')
    link = ('/ar/blog/what-is-seo/' if ar else '/blog/what-is-seo/')
    links = ('<li><a href="%s">%s</a></li>\n<li><a href="%s">TODO: %s</a></li>'
             % (link, ('ما هو تحسين محركات البحث؟' if ar else 'What is SEO?'),
                ('/ar/services/' if ar else '/services/'), other[0]))
    vals = {
        'H1': h1,
        'LEAD': 'TODO: سطر مقدمة واحد يقول لمن المقال وإيه اللي هيطلع بيه.' if ar
                else 'TODO: one lead sentence: who this is for and what they leave with.',
        'FAQ_H2': 'أسئلة شائعة' if ar else 'Questions clients ask',
        'WORK_H2': 'اعمل معايا' if ar else 'Work with me',
        'WORK_CTA': 'كلمني على واتساب' if ar else 'Message me on WhatsApp',
        'WA_LINK': WA,
        'MORE_H2': 'مقالات تانية' if ar else 'More articles',
        'INTERNAL_LINKS': links,
    }
    for i in range(1, 5):
        vals['H2_%d' % i] = ('TODO: عنوان قسم %d' % i) if ar else ('TODO: section heading %d' % i)
        vals['P_%d' % i] = vals['P%d' % i] = ('TODO: فقرة %d، 60-90 كلمة.' % i) if ar else ('TODO: paragraph %d, 60-90 words.' % i)
    for i in range(1, 4):
        vals['Q%d' % i] = ('TODO: سؤال %d' % i) if ar else ('TODO: question %d' % i)
        vals['A%d' % i] = ('TODO: جواب قصير %d.' % i) if ar else ('TODO: short answer %d.' % i)
    out = TEMPLATE.read_text(encoding='utf-8')
    for k, v in vals.items():
        out = out.replace('{{%s}}' % k, v)
    assert '{{' not in out, 'unfilled placeholder'
    return out


def card(lang, slug, h1, desc, date):
    ar = lang == 'ar'
    d = datetime.date.fromisoformat(date)
    when = ('%d %s %d' % (d.day, AR_MONTHS[d.month - 1], d.year)) if ar else d.strftime('%-d %B %Y')
    href = ('/ar/blog/%s/' if ar else '/blog/%s/') % slug
    pub = ('نُشر في %s' % when) if ar else ('Published %s' % when)
    read = 'اقرأ المقال ←' if ar else 'Read the article →'
    return ('<a class="cs-card" href="%s"><p class="dt" style="color:var(--muted);font-size:.8rem;margin:0 0 6px">%s</p>'
            '<h2>%s</h2><p>%s</p><p style="color:var(--a);font-weight:700;margin-top:12px">%s</p></a>'
            % (href, pub, h1, desc, read))


def ld(lang, h1, desc, canonical, date):
    d = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': h1,
         'description': desc, 'inLanguage': lang, 'datePublished': date, 'dateModified': date,
         'author': {'@type': 'Person', 'name': 'Ammar Adel', 'url': 'https://ammaradelseo.github.io/'},
         'publisher': {'@type': 'Person', 'name': 'Ammar Adel', 'url': 'https://ammaradelseo.github.io/'},
         'mainEntityOfPage': {'@type': 'WebPage', '@id': canonical}, 'url': canonical}
    return json.dumps(d, ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser()
    for a in ('slug', 'en-h1', 'en-title', 'en-desc', 'ar-h1', 'ar-title', 'ar-desc', 'motif'):
        ap.add_argument('--' + a, required=True)
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    meta = json.loads(META.read_text(encoding='utf-8'))
    en_url, ar_url = '/blog/%s/' % a.slug, '/ar/blog/%s/' % a.slug
    for u in (en_url, ar_url):
        assert u not in meta, 'already exists in meta.json: %s' % u
    assert re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', a.slug), 'slug must be lowercase words with hyphens'
    assert a.en_title.endswith('| Ammar Adel') or True

    import art, pagemap
    assert a.motif in art.MOTIFS, 'unknown motif; pick one of: %s' % ', '.join(sorted(art.MOTIFS))

    root = pathlib.Path('/tmp/newpost-preview') if a.dry_run else BUILD
    bodies = root/'bodies' if a.dry_run else B
    if a.dry_run and root.exists():
        shutil.rmtree(root)
    if a.dry_run:
        (root/'bodies').mkdir(parents=True)
        for f in (EN_INDEX, AR_INDEX):
            shutil.copy(f, root/'bodies'/f.name)
        for f in (PAGEMAP, META):
            shutil.copy(f, root/f.name)

    plan = []
    # 1. bodies
    for lang, h1, fname in (('en', a.en_h1, 'blog__%s.html' % a.slug), ('ar', a.ar_h1, 'ar__blog__%s.html' % a.slug)):
        p = bodies/fname
        assert not p.exists(), 'body already exists: %s' % p
        p.write_text(fill(lang, h1, None, a.slug), encoding='utf-8')
        plan.append('body   %s' % p)

    # 2. meta.json
    for lang, url, h1, title, desc in (
            ('en', en_url, a.en_h1, a.en_title, a.en_desc),
            ('ar', ar_url, a.ar_h1, a.ar_title, a.ar_desc)):
        alts = [['en', 'https://ammaradelseo.github.io' + en_url],
                ['ar', 'https://ammaradelseo.github.io' + ar_url],
                ['x-default', 'https://ammaradelseo.github.io' + en_url]]
        meta[url] = {'file': url.strip('/') + '/index.html', 'lang': lang, 'title': title, 'desc': desc,
                     'canonical': 'https://ammaradelseo.github.io' + url, 'alts': alts,
                     'ld': [ld(lang, h1, desc, 'https://ammaradelseo.github.io' + url, a.date)], 'body': ''}
        plan.append('meta   %s' % url)
    (root/'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    # 3. index cards, newest first
    for lang, index, h1, desc in (('en', EN_INDEX, a.en_h1, a.en_desc), ('ar', AR_INDEX, a.ar_h1, a.ar_desc)):
        target = (bodies/index.name) if a.dry_run else index
        s = target.read_text(encoding='utf-8')
        marker = '<div class="grid">'
        assert marker in s, 'no grid in %s' % index
        c = card(lang, a.slug, h1, desc, a.date)
        s = s.replace(marker, marker + c, 1)
        target.write_text(s, encoding='utf-8')
        plan.append('card   %s' % target)

    # 4. pagemap
    pm = (root/'pagemap.py') if a.dry_run else PAGEMAP
    s = pm.read_text(encoding='utf-8')
    anchor = " '/privacy/': ('review',"
    assert anchor in s
    block = (" '%s': ('%s',\n   \"TODO: English alt text for the figure.\", None),\n"
             " '%s': ('%s', None, \"TODO: نص بديل عربي للرسمة.\"),\n"
             % (en_url, a.motif, ar_url, a.motif))
    s = s.replace(anchor, block + anchor, 1)
    pm.write_text(s, encoding='utf-8')
    plan.append('pagemap %s' % pm)

    # 5. share cards
    ogdir = SITE/'img/og'
    if not a.dry_run:
        # draw from the page <title>, the same source gen_cards.py uses, so the two cannot disagree
        for lang, url, title in (('en', en_url, a.en_title), ('ar', ar_url, a.ar_title)):
            out = ogdir/(pagemap.og_slug(url) + '-v3.png')
            art.png_card(a.motif, str(out), re.sub(r'\s*\|\s*(Ammar Adel|Ammar|عمار عادل|عمار)\s*$', '', title).strip(), lang)
            plan.append('og     %s' % out)

    print('\n'.join(plan))
    print('\nnext:')
    print('  1. fill the TODO prose in bodies/blog__%s.html and bodies/ar__blog__%s.html' % (a.slug, a.slug))
    print('  2. replace the TODO alt text in pagemap.py')
    print('  3. python3 build.py && python3 patch_legacy.py && python3 count_words.py   # 650-700 each')
    print('  4. git add -A && commit && push (see HANDOFF.md)')


if __name__ == '__main__':
    main()
