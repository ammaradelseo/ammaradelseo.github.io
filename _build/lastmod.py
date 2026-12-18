# -*- coding: utf-8 -*-
"""Set each page's <lastmod> in meta.json to the day its HTML last changed.

Run AFTER build.py (the pages must exist) and before the commit:
    python3 build.py && python3 lastmod.py && python3 build.py && python3 patch_legacy.py
Compares each generated page with its version at git HEAD; pages that differ get today's date.
A page whose file is identical to HEAD keeps the date it already has.
"""
import json, pathlib, subprocess, datetime, sys

HOME = pathlib.Path.home()
SITE = HOME/'site'
META = HOME/'build/meta.json'

BASE = 'HEAD'
if '--since' in sys.argv:
    BASE = sys.argv[sys.argv.index('--since')+1]

def head_bytes(rel):
    r = subprocess.run(['git','-C',str(SITE),'show',BASE+':'+rel], capture_output=True)
    return r.stdout if r.returncode == 0 else None

today = datetime.date.today().isoformat()
m = json.loads(META.read_text(encoding='utf-8'))
changed = []
for url, e in m.items():
    f = SITE/e['file']
    if not f.exists():
        continue
    old = head_bytes(e['file'])
    if old != f.read_bytes():
        if e.get('lastmod') != today:
            e['lastmod'] = today
            changed.append(url)
META.write_text(json.dumps(m, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
print('lastmod set to %s for %d pages' % (today, len(changed)))
for u in sorted(changed): print(' ', u)
