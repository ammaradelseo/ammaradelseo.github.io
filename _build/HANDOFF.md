# Handoff: publishing and maintaining ammaradelseo.github.io

Written 16 December 2026 for whoever maintains the site next. Everything below was run and verified today; the live site is at commit `9ad7653`.

---

## 1. Where everything lives

| Path | What it is |
| --- | --- |
| `~/site` | The git repo and the published site. `origin` is `https://github.com/ammaradelseo/ammaradelseo.github.io.git`. Branch `main` is what GitHub Pages serves. 32 MB. |
| `~/build` | The build system. **Not** in git and not published. Source of truth for page bodies, CSS, share cards. 1.8 MB. |
| `~/build/meta.json` | One entry per URL (54 today): `file`, `lang`, `title`, `desc`, `canonical`, `alts` (hreflang), `ld` (JSON-LD blocks), `body`. |
| `~/build/bodies/*.html` | The real page bodies. **These override `meta.json`'s `body` field at build time** — edit the bodies file, never the JSON body string. |
| `~/build/lib.py` | Page shell: head, nav, footer, cookie notice, all CSS, `page()`, `write()`, `sitemap()`, `og_url()`, `shot_links()`. |
| `~/build/art.py` + `pagemap.py` | The line-art figures (SVG for pages, PNG for share cards) and the per-URL figure/alt map. |
| `~/build/build.py` | Builds the 52 generated pages + `sitemap.xml`. |
| `~/build/patch_legacy.py` | Handles the two frozen pages `/seo-review/` and `/ar/seo-review/`: head + CSS only, body bytes untouched. |
| `~/build/gen_cards.py` | Regenerates all 54 share cards (`~/site/img/og/<slug>-v3.png`). |
| `~/build/new_post.py` + `~/build/templates/blog-post.html` | Scaffolds a new article in both languages (see §5). |
| `~/build/count_words.py` | Word count per page against the 650–700 rule. Exits non-zero if any page is out. |
| `~/.ssh/deploy_ammar` | The private deploy key for pushing (mode 0600). Public half: `~/.ssh/deploy_ammar.pub`, fingerprint `SHA256:WAUuYY8srQ9GQnaptqTYQIzFmy4KLMlOrMR7zSmPT3U`, comment `instinct-deploy-ammaradelseo-20261216` (ED25519). |

**Never print or copy the private key.** If a new agent's box does not have `~/.ssh/deploy_ammar`, it cannot push: Ammar adds a fresh deploy key (repo → Settings → Deploy keys → Allow write access) or the key file is provisioned for that agent. The public key above is the one currently authorised.

## 2. Publishing (the exact commands)

`git remote set-url` is blocked in this environment, and `origin` is HTTPS. Push with the SSH URL explicitly:

```bash
cd ~/build
python3 build.py && python3 lastmod.py && python3 build.py && python3 patch_legacy.py && python3 count_words.py   # must end "0 outside 650-700"

`lastmod.py` gives every page whose HTML changed a `<lastmod>` of that day in `sitemap.xml` (it compares the built file with git `HEAD`; `--since <commit>` backfills from an older commit). Without it the sitemap tells Google nothing changed, which is the signal it uses to decide what to recrawl.

cd ~/site
git add -A
git -c user.name='Ammar Adel' -c user.email='adelamar052@gmail.com' \
    commit -m "short description of the change"
GIT_SSH_COMMAND='ssh -i ~/.ssh/deploy_ammar -o StrictHostKeyChecking=no' \
    git push git@github.com:ammaradelseo/ammaradelseo.github.io.git HEAD:main
```

GitHub Pages takes **30–50 seconds** to serve the new commit, and HTML is cached with `max-age=600`. So:

- Verify with a cache-busting query: `https://ammaradelseo.github.io/cases/pharmacy/?v=<new-sha>`.
- A **changed image keeps its old bytes for up to 10 minutes** (and social crawlers cache `og:image` for far longer). Whenever an existing image changes, publish it under a **new filename** and point the HTML at it — that is why the share cards are at `-v3.png` today (v1 → v2 → v3).
- 404s on a page that should exist almost always mean "not deployed yet", not "broken".

## 3. Rules the site is held to

1. **650–700 words** in `<main>` on every content page. Exempt: `/`, `/ar/`, `/contact/`, `/ar/contact/`, `/privacy/`, `/ar/privacy/`, `/seo-review/`, `/ar/seo-review/`. `count_words.py` enforces it.
2. **No number on any page that is not Ammar's own or from Search Console**, and every number needs its scope label (period, comparison base) plus a supporting screenshot **on the same page**. If there is no screenshot, drop the number rather than soften it.
3. **No present-tense ranking claim without a live check date** written in the visible text (page, card, home card).
4. **Arabic and English are always a pair**: same slug, only the `/ar/` prefix differs, reciprocal hreflang, in-language internal links, visible EN | عربي switcher.
5. **Share cards carry the page's own `<title>`** (brand suffix stripped), never a URL, domain, email or phone number, and never the name "Ammar Adel" — Ammar asked for the name to be removed from the cards.
6. **Do not delete anything without asking Ammar.** Copy and titles are his blanket approval; deletion is not.
7. `/seo-review/` and `/ar/seo-review/` bodies are frozen by agreement: only head, CSS, nav, cookie notice and theme script are patched there.

## 4. What the build does, and two traps

- `build.py` walks `meta.json`, reads `bodies/<url with / → __>.html` (or `root.html` for `/`), renders the shell, and writes `~/site/.../index.html`; then writes `sitemap.xml` from the same list. Adding a URL to `meta.json` is what puts it in the sitemap.
- `patch_legacy.py` **regenerates** the theme sheet, the component CSS, the skip link, the cookie notice and the theme script on the two `/seo-review/` pages from `lib.py` on every run. Do not hand-edit those blocks in the two HTML files; they are overwritten.
- Trap 1: `lib.BASE_CSS` is scraped from the **first** `<style>` in `seo-review/index.html`. Never insert a `<style>` above it.
- Trap 2: a regex replaces the main `<nav>` on those pages. Do **not** write the literal string `<nav` inside a CSS comment in `lib.py` — it happened once and the patch ate the head. (Fixed by tightening the regex to `<nav\s[^>]*>`.)

## 5. Adding an article

```bash
cd ~/build
python3 new_post.py --slug <kebab-slug> \
  --en-h1 "..." --en-title "... | Ammar Adel" --en-desc "..." \
  --ar-h1 "..." --ar-title "... | عمار عادل" --ar-desc "..." \
  --motif <one of art.MOTIFS> [--date 2026-12-20] [--dry-run]
```

One run writes: the two `meta.json` entries (BlogPosting JSON-LD, hreflang, canonical), `bodies/blog__<slug>.html` and `bodies/ar__blog__<slug>.html` from `templates/blog-post.html`, a card at the top of both blog indexes, `pagemap.PAGES` entries, and the two share cards. `--dry-run` writes everything to `/tmp/newpost-preview` and touches nothing.

Then: fill the TODO prose (650–700 words per language), replace the TODO alt text in `pagemap.py`, build, count, push.

The article shape the existing posts use: `h1` → `<p class="tl">` lead → 6–8 `<section><h2>` blocks → a FAQ section whose `<h2>` must be one of `lib.FAQ_H2` (`أسئلة شائعة`, `أسئلة العملاء`, `Questions clients ask`, …) with `<h3>` question / `<p>` answer pairs, which `lib.faq_schema()` turns into FAQPage JSON-LD automatically → "Work with me" WhatsApp block → "More articles" links.

## 6. Verification checklist before reporting a publish

```bash
cd ~/build && python3 count_words.py                 # 0 outside 650-700
python3 - <<'PY'                                     # links + og + counts
import re, json, pathlib
from PIL import Image
S = pathlib.Path.home()/'site'; M = json.load(open(pathlib.Path.home()/'build/meta.json'))
bad = []
for u in M:
    s = (S/M[u]['file']).read_text(encoding='utf-8')
    m = re.search(r'og:image" content="([^"]+)"', s)
    rel = m.group(1).replace('https://ammaradelseo.github.io/','') if m else None
    if not rel or not (S/rel).exists() or Image.open(S/rel).size != (1200, 630): bad.append(u)
    for h in re.findall(r'href="(/[^"#?]*)', s):
        t = S/h.lstrip('/')
        if not t.exists() and not (t/'index.html').exists() and not h.endswith('.xml'): bad.append((u, h))
print('pages', len(M), '| sitemap', (S/'sitemap.xml').read_text().count('<url>'), '| problems', bad or 'none')
PY
```

Then, on the live site with a cache-busting query: the changed pages return 200, the share card returns 200 at 1200×630, and the phone-width rendering still looks right (`tools cloud_browser` with `--width 375 --mobile`, then `screenshot --save`).

## 7. Known state and open items

- 54 pages, `sitemap.xml` 54 URLs, all 200, no broken internal links, all pages inside 650–700 words.
- Deploy key is still installed on the repo; remove it when Ammar says site work is finished.
- The two `/seo-review/` pages have no visible breadcrumb, unlike every other page — adding one means editing their bodies, which the agreement forbids.
- `/seo-review/` pages carry a 294-character legacy style block of their own on top of the shared CSS; it is needed by their body, so leave it.
