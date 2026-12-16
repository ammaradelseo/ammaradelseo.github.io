# -*- coding: utf-8 -*-
"""Word count of every built page's <main>, against the 650-700 rule.

    python3 count_words.py            # table + flags
    python3 count_words.py --save     # also rewrite final_counts.json

Exempt pages (home, contact, privacy, seo-review) are reported but never flagged.
"""
import json, pathlib, re, html as H, sys

HOME = pathlib.Path.home()
BASE = HOME/'site'
M = json.loads((HOME/'build/meta.json').read_text(encoding='utf-8'))
EXEMPT = {'/', '/ar/', '/contact/', '/ar/contact/', '/privacy/', '/ar/privacy/',
          '/seo-review/', '/ar/seo-review/'}
LO, HI = 650, 700


def count(p):
    t = p.read_text(encoding='utf-8')
    m = re.search(r'<main[^>]*>(.*?)</main>', t, re.S)
    if not m:
        return None
    b = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', m.group(1), flags=re.S)
    b = re.sub(r'<[^>]+>', ' ', b)
    b = H.unescape(b)
    return len([w for w in b.split() if re.search(r'[\w\u0600-\u06FF]', w)])


rows, out = [], 0
for url in sorted(M):
    f = BASE/M[url]['file']
    c = count(f) if f.exists() else None
    flag = ''
    if isinstance(c, int) and url not in EXEMPT and not (LO <= c <= HI):
        flag = '  <-- OUT'; out += 1
    rows.append([url, c])
    print('%-38s %5s%s' % (url, c, flag))
print('\n%d pages, %d outside %d-%d' % (len(rows), out, LO, HI))
if '--save' in sys.argv:
    (HOME/'build/final_counts.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')
    print('saved final_counts.json')
sys.exit(1 if out else 0)
