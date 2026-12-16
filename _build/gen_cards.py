# -*- coding: utf-8 -*-
"""Regenerate all 54 share cards with each page's own <title> on it."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import art, pagemap
from PIL import Image, ImageDraw, ImageFont

HOME = pathlib.Path.home()
META = json.load(open(HOME/'build/meta.json', encoding='utf-8'))
OUT = HOME/'site/img/og'
OUT.mkdir(parents=True, exist_ok=True)
BRAND = re.compile(r'\s*\|\s*(Ammar Adel|Ammar|عمار عادل|عمار)\s*$')
BAD = re.compile(r'https?://|www\.|\b[\w-]+\.(com|net|org|io|ps|sa|eg)\b|@|\+?\d{6,}', re.I)

rows = []
for url in sorted(META):
    lang = META[url]['lang']
    title = BRAND.sub('', META[url]['title']).strip()
    assert not BAD.search(title), (url, title)
    path = OUT / (pagemap.og_slug(url) + '-v3.png')
    art.png_card(pagemap.key(url), str(path), title, lang)
    im = Image.open(path)
    # report how the title landed
    d = ImageDraw.Draw(im)
    font, lines = art._fit(d, title, art.AR_FONT if lang == 'ar' else art.EN_FONT,
                           art.CARD_W - 168, 'rtl' if lang == 'ar' else 'ltr')
    rows.append((url, lang, im.size, len(lines), font.size, lines[-1].endswith('\u2026'), title))
for r in rows:
    print('%-36s %s %s lines=%d size=%d cut=%s | %s' % r)
print('cards:', len(rows))
print('all 1200x630:', all(r[2] == (1200, 630) for r in rows))
print('truncated:', sum(1 for r in rows if r[5]))
