# Publish log

One entry per publish: date, commit, what changed, page and sitemap counts, and any number used on a page with its source.
Written by the content/publishing agent. Newest first.

## 2026-12-18 — crawl 404s: restore removed asset URLs, fix the 404 page's Arabic switcher

- Search Console's crawl stats report 404s with no 301s. Checked git history for every URL the site ever had: 60 page paths were ever added, 60 exist now, none were ever deleted, and every internal link in every historical version of the home page still resolves. There are no page-level 404s to redirect.
- What was deleted: 110 image files. 108 share cards (`img/og/<slug>.png` and `img/og/<slug>-v2.png`, replaced by `-v3.png` on 16 Dec) and 2 evidence screenshots (`img/taj-ai-overview.jpg`, `img/wasl-serp-google.jpg`, replaced by re-cropped files under new names). All 110 returned 404.
- Fix: the 108 old card URLs now serve the current `-v3` card for that page, and the 2 old screenshot URLs serve their original bytes. Every one of them returns 200 at its original path. GitHub Pages cannot issue a server-side 301, so this is the only way to answer those requests with a 200; it is not a redirect, and Google will treat the old URL as the same image with updated content.
- Also fixed: `404.html`'s Arabic language switcher pointed at `/ar/404.html`, which does not exist (GitHub Pages only serves the root `404.html`). It now points at `/ar/`.
- Page count unchanged: 60 pages, sitemap 60 URLs.

## 2026-12-16 — article: why your site is not showing in Google (EN + AR)

- Pushed on top of `9d6adec`. URLs: `/blog/why-site-not-showing-in-google/` and `/ar/blog/why-site-not-showing-in-google/`.
- 58 pages, sitemap 58 URLs, all internal links resolve, every share card 1200x630, every content page inside 650-700 words.
- Internal links out: what-is-technical-seo, how-to-do-an-seo-audit, fix-broken-product-urls, services/seo-audit, services/technical-seo. Internal link in: how-to-do-an-seo-audit (EN + AR, section 1) now points at the new article.
- Numbers on the pages: none from performance data. The only digits are the count of reasons in the list (7) and HTTP status codes (200, 404).
- Blog indexes trimmed (EN 666, AR 662) to stay inside 650-700 after the new card was added; each new card pushes them up, so they need trimming with every article.
- Same push, merge note: the product-descriptions-salla article was published at `8b53180` with its HTML, share cards and sitemap entry, but without its build source (no meta.json entries, no `_build/bodies` file, no pagemap entry). Any later `build.py` run would have dropped it from the sitemap. Reconstructed the source from the published HTML: both meta entries, both bodies (figure stripped, since `lib.with_art` injects it), pagemap entries (motif `design`, alt text from each page's own figure label). Rebuilding now reproduces both pages byte-for-byte, so the reconstruction is faithful.
- Trap found: `new_post.py` draws the share card from the page H1, while `gen_cards.py` draws it from the page title. Ran `gen_cards.py` so both new cards carry the title (the H1 dropped "7 checks"). That also rewrote the two `fix-broken-product-urls` cards, which differed only in capitalisation, so they were reverted to their committed bytes (a live image must not change in place).

## 2026-12-16 — deploy key for the content agent

- Repo deploy keys: added `instinct-content-ammaradelseo-20261216` (ED25519, fingerprint `SHA256:V6JWm/sq9Zud16O6rhwATaiiPVNYqoHjFiFJLGii9cQ`, write access) alongside the existing `instinct-deploy-ammaradelseo-20261216`. Ammar added it and confirmed on 16 Dec 2026.
- No page changed. 56 pages, sitemap 56 URLs, all inside 650–700 words.
