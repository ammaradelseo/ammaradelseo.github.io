# `_build/` — the site's build system

This folder is the source of every page in this repository. GitHub Pages does not serve it (folders starting with `_` are skipped), so nothing here is public.

The published HTML in the repository is **generated**. Edit here, rebuild, commit the regenerated files.

## Rebuild from a fresh checkout

```bash
git clone git@github.com:ammaradelseo/ammaradelseo.github.io.git ~/site
cp -r ~/site/_build ~/build

cd ~/build
python3 build.py           # renders the 54 generated pages + sitemap.xml into ~/site
python3 patch_legacy.py    # head + CSS for the two frozen /seo-review/ pages
python3 count_words.py     # 650-700 words per content page; exits non-zero if any page is out
```

Requirements: Python 3.10+, Pillow built with libraqm (Arabic shaping in the share cards), the bundled font `fonts/IBMPlexSansArabic-Bold.ttf`, and the repo checked out at `~/site` (the scripts resolve `~/site` and `~/build` from `$HOME`).

## What is what

| File | Role |
| --- | --- |
| `meta.json` | One entry per URL: file, lang, title, desc, canonical, hreflang `alts`, JSON-LD `ld`, `body`. The sitemap is generated from this list. |
| `bodies/*.html` | Page bodies. These win over `meta.json`'s `body` string at build time. |
| `lib.py` | Shell: head, nav, footer, cookie notice, all CSS, `page()`, `write()`, `sitemap()`, `og_url()`, `shot_links()`, `faq_schema()`. |
| `build.py` | Builds every page except the two `/seo-review/` pages, then `sitemap.xml`. |
| `patch_legacy.py` | The two frozen pages: head, CSS, nav, cookie notice, skip link and theme script only — their body bytes are never touched. |
| `art.py` / `pagemap.py` | Line-art figures (SVG for pages, PNG for share cards) and the per-URL figure/alt map. |
| `gen_cards.py` | All share cards: `~/site/img/og/<slug>-v3.png`, 1200×630, page title only. |
| `new_post.py` + `templates/blog-post.html` | Scaffolds a new article in both languages in one run (`--dry-run` writes to `/tmp/newpost-preview`). |
| `count_words.py` | Word count per page against the 650–700 rule. |
| `HANDOFF.md` | Publishing commands, deploy key, the site's content rules, and the traps in this build. Read it before changing anything. |
