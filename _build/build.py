import sys, pathlib
sys.path.insert(0, str(pathlib.Path.home()/'build'))
import lib
B = pathlib.Path.home()/'build/bodies'
n=0
SKIP={'/seo-review/','/ar/seo-review/'}
for url, m in lib.META.items():
    if url in SKIP: continue
    k = url.strip('/').replace('/','__') or 'root'
    f = B/(k+'.html')
    body = f.read_text(encoding='utf-8') if f.exists() else m['body']
    lib.write(url, body); n+=1
lib.sitemap()
print('built', n)
