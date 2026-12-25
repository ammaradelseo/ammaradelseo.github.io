# Publish log

One entry per publish: date, commit, what changed, page and sitemap counts, and any number used on a page with its source.
Written by the content/publishing agent. Newest first.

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

## 2026-12-19 — article: Arabic content writer, what to expect when you hire one (EN + AR)

- URLs: `/blog/arabic-content-writer-hiring/` and `/ar/blog/arabic-content-writer-hiring/`. 62 pages, sitemap 62 URLs, every content page inside 650-700 words (EN 692, AR 686), both cards 1200x630 with the title only.
- Phrase test (Google Autocomplete, no keyword tool available): `arabic content writer` returns eight suggestions (jobs, remote jobs, freelance, copy writer, content writing in arabic); `seo content writer` returns ten. Empty: `arabic seo content writer`, `hire arabic seo writer`, `arabic seo writer`. Arabic: `كاتب محتوى عربي` returns three (including `مطلوب كاتب محتوى عربي` and `... عن بعد`); `كاتب محتوى SEO عربي` and `كاتب مقالات SEO` are empty. Titles therefore lead with "Arabic Content Writer" / "كاتب محتوى عربي" and carry SEO in the description and body.
- Internal links out: product-descriptions-salla, what-is-seo, services/seo-content-writing (both languages). Internal links in: `/blog/seo-for-small-business/` and `/ar/services/seo-content-writing/` now point at the new article.
- Numbers: none from performance data. The only digits are structural (two opening lines, ten minutes, seven hundred words).
- Blog indexes trimmed again (EN 658, AR 668) because the new card pushed them past 700; the prose blocks were cut so three more cards fit before the next trim.
- Trap found: the AR furniture in `new_post.py` was still colloquial ("اعمل معايا", "مقالات تانية", "كلمني على واتساب"). Fixed the defaults to MSA for future posts, and the new AR article uses "اعمل معي", "مقالات أخرى", "راسلني على واتساب".
- `gen_cards.py` rewrote the superseded v3 cards of the 11 retitled pages; those files were reverted so no live image changed in place.

## 2026-12-22 — article: keyword research for beginners (EN + AR)

- URLs: `/blog/keyword-research-for-beginners/` and `/ar/blog/keyword-research-for-beginners/`. 64 pages, sitemap 64 URLs, every content page inside 650-700 words (EN 652, AR 653), both cards 1200x630 with the title only.
- Phrase test (Google Autocomplete, no keyword tool available): `keyword research for beginners` returns 8 suggestions (guide, tools, mistakes, how to do keyword research); `البحث عن الكلمات المفتاحية` returns 6 (in Google, tools, sites, how to). Rejected: `how to choose keywords` (academic papers only), `traffic drop after redesign` (empty), `why did my traffic drop` (road traffic), `كيف أختار الكلمات المفتاحية` (empty), `كلمات مفتاحية` (grammar and YouTube).
- No performance numbers on either page. The only digits are structural: four kinds of intent, one page per search, a thousand words.
- Internal links out: seo-for-small-business, what-is-seo, services/seo-content-writing. Internal links in: `/blog/what-is-seo/`, `/services/local-seo/`, `/ar/services/local-seo/`, `/ar/services/` now point at the new article.
- Blog index: AR trimmed to 700 (EN 699) after the new card; the "what is coming next" line dropped the keyword-research promise because it is now published.
- `indexing-log.csv` extended with the two new URLs (status pending, group 4-blog), so the submission queue matches the sitemap.

## 2026-12-25 — article: page speed and SEO (EN + AR)

- URLs: `/blog/site-speed-seo/` and `/ar/blog/site-speed-seo/`. 66 pages, sitemap 66 URLs, all inside 650-700 words (EN 693, AR 660), both cards 1200x630 with the title only.
- Phrase test (Google Autocomplete): `page speed seo` returns 10 suggestions and `site speed seo` 6; Arabic `سرعة الموقع` returns 10 (including تحسين سرعة الموقع, فحص سرعة الموقع جوجل, سرعة تحميل الموقع). Rejected: `service page seo` (3, off-intent), `internal linking for seo` (English strong but Arabic `الربط الداخلي` is PUBG and `الروابط الداخلية` returns one echo, so no dual demand), `ecommerce product page seo` (empty), `تحسين الصور للسيو` and `الوصف الوصفي` (empty).
- No numbers anywhere on either page, including Google's published speed thresholds: the article tells the reader to aim for the field report and to check the current thresholds in Google's docs instead of quoting them.
- Internal links out: what-is-technical-seo, keyword-research-for-beginners, services/technical-seo (both languages). Internal links in: `/services/technical-seo/`, `/services/`, `/ar/services/technical-seo/`, `/ar/services/`.
- Blog index: the prose blocks were restructured this time instead of nibbled. Dropped "Who these are for" (EN) and "لمن تُكتب هذه المقالات" plus "كيف تُستفاد هذه المقالات عمليًا" (AR), and shortened the remaining blocks, so both indexes now sit near 655-686 with room for the next two cards.
- indexing-log.csv extended with the two new URLs (pending, group 4-blog).
