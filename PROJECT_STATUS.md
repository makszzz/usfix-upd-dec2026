# Project status

Updated December 18, 2026. This is the handoff for a new agent session. Standing rules are in `AGENTS.md`.

## Latest owner instructions

- Do not publish a street address, postal code, map pin, or storefront. Public identity is USFix Appliance Repair, “Serving Vancouver, WA & Clark County,” and (360) 836-0409. `areaServed` stays in schema. Do not change the Google Business Profile.
- Do not load Elfsight. Google reviews are the local component in `render.py`. Fill `review_rating`, `review_count`, and `REVIEWS` in `business.py` only with verified Google Business Profile data. Leave them empty until then. No star row without a verified rating.
- The brand catalog has 25 names. Major brands and the original high-end brands keep their existing URLs. Amana, Hotpoint, Haier, Thor Kitchen, Miele, Fisher & Paykel, Dacor, and Liebherr have indexable hubs only. Do not mass-publish city swaps for them.
- Navigation says “High-End Appliances.” The URL remains `/high-end-appliance-repair`. The brands menu is two groups plus “View All Brands We Service.”
- No permitted manufacturer logo files were in the project. Brand cards use styled names. Do not draw fake logos.
- Every visible phone number is a `tel:+13608360409` link. The contact form sits in `.contact-form-panel`.

## Git and deploy

- Branch: `redesign`, created from `main` at `d178628`.
- `main` was not modified, merged, pushed, or deployed.
- Remote: `https://github.com/makszzz/usfix-upd-dec2026.git`.
- The redesign is uncommitted. Do not commit unless the owner asks.
- Hostinger should keep serving this repository root after an approved merge. No new host, database, or paid service was added.
- Local preview, if still running: http://127.0.0.1:8765 (`python3 scripts/preview.py`). It sends `noindex`.

## What the old site was

The previous site was a compiled React bundle (`assets/index-DvfLhOt1.js`, about 1.4 MB) plus `agent.php`, which injected HTML from `agent-pages/` and served Markdown, a sitemap, and a read-only MCP diagnostic-fee tool. There was no application source in the repo. Those legacy files are still present and unused. `.htaccess` blocks `/agent-pages/`.

## What is done

The site is generated from Python into static HTML, one CSS file, and a small script. The visual system is an original USFix layout inspired by the MIT-licensed ScrewFast template (copyright 2024 Emil Gulamov). The notice is in `LICENSE-SCREWFAST` and the CSS header. The site was not converted to Astro, and no ScrewFast images or demo copy were copied.

Owner instructions from December 17, 2026 override the older brand and fee rules:

- Diagnostic fee is a flat **$99** for every supported residential appliance, including luxury brands. The $120 high-end fee is removed from pages, schema, `llms.txt`, WebMCP, and `agent.php`. `$99` is the diagnostic fee, not the repair total.
- Confirmed brands now include Kenmore, Speed Queen, Thermador, and GE Monogram. Viking refrigeration, freezers, and dishwashers are advertised. No manufacturer-authorization claim is made.
- Luxury brand-and-city pages exist for Sub-Zero, Wolf, Viking, Thermador, and GE Monogram across the eight primary cities outside Vancouver. Jenn-Air keeps its hub and category pages only.

### Design

- Dark floating pill header, because the logo is white. Full navigation, phone, and Book Online appear at 1280px and wider. Below that, a menu button and a fixed Call Now / Book Online bar.
- Homepage hero uses the owner’s December 18 paragraph, the $99 fee, Book Online, a clickable phone number, and four trust cards. The photo is an LG French-door refrigerator. The high-end band sits below the process section.
- City pages use appliance icon cards, then major-brand cards and high-end brand cards. The brands directory is a searchable card grid.
- Reviews component is on every major page and does not load a third-party script. It does not show a rating, count, or quotes until `business.py` is filled from the live Google Business Profile. No `AggregateRating` markup until then.
- Latest build: 352 indexable pages, 1,093 drafts, 1,446 routes. Lighthouse was not run in this session.
- Short landscape phones tighten the hero so the fee stays above the bottom bar. The duplicate hero buttons hide at that height because the bar already has Call and Book.

### Pages

`python3 src/build.py` writes **150 indexable pages** and **457 noindex drafts**. Drafts are disallowed in `robots.txt` and omitted from the sitemap. Promote an appliance-city draft by adding a unique lead of at least 400 characters to `INDEXED_COMBOS` in `catalog.py`. Promote a luxury combination the same way in `INDEXED_LUXURY_COMBOS` in `luxury.py`.

Indexed set, by kind: home, 9 service pages (including the new `/stove-repair-vancouver-wa`; `/stove-range-repair-vancouver-wa` stays), 14 city pages, 25 appliance-city pages, luxury hub plus 6 brand hubs and their category pages, 40 brand-city pages, 8 brand-appliance-city pages, 8 articles, and the existing info pages (about, contact, pricing, quote, estimator, cost guide, repair-or-replace, brands, service areas, privacy, terms).

The full list is `content/routes.json`.

### Photos

Thirty-one additional authentic job photos were converted with `sips` to `images/opt/{stem}-800.jpg` and `-1600.jpg`. Faces, visible paperwork, and readable serial numbers were left out. No AI-generated people, vans, or fake completed jobs were published. A BlueStar range photo is used as a professional range image and is never labeled Thermador.

### SEO, AI search, and integrations

- Unique titles, descriptions, and H1s. Canonicals are `https://usfixservices.com`. Preview sends `X-Robots-Tag: noindex`.
- Schema: `LocalBusiness`, `Organization`, `WebSite`, `WebPage`, `Service`, `Offer` at $99, `BreadcrumbList`, `FAQPage`, and `Article`. No review markup.
- `robots.txt` allows Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot, and Claude-User. It disallows GPTBot, Google-Extended, CCBot, anthropic-ai, and ClaudeBot. Content-Signal remains `search=yes, ai-input=yes, ai-train=no`.
- `llms.txt`, per-page Markdown, `/.well-known/usfix.json`, `/.well-known/mcp/server-card.json`, and `/mcp` all describe the flat $99 fee. The MCP tool cannot book.
- Housecall Pro booking modal and URL are unchanged. The contact page loads only the lead-form iframe and lead script.
- GA4 `G-9TWV7M6K7K` is unchanged, with ads personalization off. Click events only. No booking-complete event.
- `scripts/indexnow_submit.py` is ready but does nothing until the owner hosts an IndexNow key file after deploy.

## Tests already run

- `python3 src/build.py` succeeds. It rejects `$120`, fabricated review counts, and manufacturer-authorization claims in indexed HTML.
- `python3 scripts/audit_site.py` reports 150 indexed pages, 0 broken internal links, 0 missing images, 0 drafts missing `noindex`, sitemap with 150 URLs, and no `$120` in `llms.txt`.
- Preview at http://127.0.0.1:8765 returned HTTP 200 with `noindex` for the homepage, refrigerator, stove, Camas, refrigerator-in-Camas, Thermador hub, Viking refrigerator in Camas, contact, pricing, one article, Markdown, `llms.txt`, `robots.txt`, sitemap, `/.well-known/usfix.json`, and one draft.
- Contact HTML includes the lead-form token and does not include `/assets/usfix-booking-modal.js`.
- Browser checks: no horizontal scroll at 390, 768, 844×390 landscape, 1280, and 1440. At 1080 the desktop nav overflowed, so the full header now starts at 1280px. The phone menu opens as a full-width list. The Sub-Zero hub has one H1 and the booking script.
- Indexed HTML is about 14–65 KB. CSS is about 36 KB. Site JavaScript is about 7.5 KB. No web fonts.
- Lighthouse was not run. Do not invent a score.
- `agent.php` was reviewed but not executed. PHP is not installed on this machine. The preview server serves Markdown and the generated JSON files; it does not run `/mcp`.

## Owner actions

Do not guess these.

1. Approve a commit, then a merge and deploy. Nothing goes live until then.
2. In Housecall Pro, change the diagnostic price to a flat $99 for luxury appliances as well. The website cannot change the price the scheduler quotes.
3. Paste real Google reviews into `REVIEWS` in `src/sitegen/business.py`, and set `review_rating` and `review_count` from the live Google Business Profile. Optionally paste an official embed into `google_reviews_widget_html`. Until then the site links to Google and shows no number.
4. After deploy, submit `https://usfixservices.com/sitemap.xml` in Google Search Console and Bing Webmaster Tools. Create an IndexNow key, place `{key}.txt` at the site root, and run `python3 scripts/indexnow_submit.py --key YOUR_KEY`.
5. Provide a warranty length only if one should be printed. The current copy has no day count.
6. Decide whether the unused React bundle and `agent-pages/` should be deleted after launch.
7. After deploy, confirm Hostinger honors `.htaccess` and that `https://usfixservices.com/` serves this homepage rather than the old React bundle.

## Safe next tasks

- Add an indexed combination only with a new 400-character lead, then rebuild.
- Add a blog article in `src/sitegen/articles.py`, then rebuild.
- Run Lighthouse against the preview and record the measured numbers.
- If PHP becomes available, POST `appliance_diagnostic_fee` to `agent.php` and confirm the price is 99 with or without `highEnd`, and that it does not book.

## Do not redo

- Do not rebuild the site in Astro, React, or another framework.
- Do not replace Housecall Pro or change the booking or lead tokens.
- Do not restore the $120 fee.
- Do not invent a rating, review count, or customer quote.
- Do not put stock photos or the archived team image back on the site.
- Do not publish draft combinations by removing `noindex` without unique copy.
- Do not deploy from this status file alone.
