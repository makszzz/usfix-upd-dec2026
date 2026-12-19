# USFix Appliance Repair — instructions for future agents

Read `PROJECT_STATUS.md` before changing the site. It records what is already built, what was tested, and what is still waiting on the owner. This file is the standing rule set. Do not restart the redesign or replace the generator with a new framework.

Work on the `redesign` branch. Do not commit, push, merge to `main`, deploy, or change DNS unless the owner explicitly asks in that conversation.

## Business

USFix Appliance Repair is a locally owned residential appliance repair company. The primary market is Vancouver, Washington, and Clark County. The public site is https://usfixservices.com.

| Fact | Value |
| --- | --- |
| Phone | (360) 836-0409, `tel:+13608360409` |
| Email | usfixrepair@gmail.com |
| Public address | None. Do not publish a street address or invent a storefront. Service line: Serving Vancouver, WA & Clark County. |
| Map | https://maps.app.goo.gl/Eobbapd2PSBbs83U6 |
| Facebook | https://www.facebook.com/usfixappliancerepair/ |
| Instagram | https://www.instagram.com/usfixappliance/ |
| Coordinates already published | 45.6387, -122.5975 |
| Hours | Monday–Friday 7:00 AM–6:00 PM, Saturday 9:00 AM–4:00 PM, Sunday closed |
| Visit policy | Call before visiting. This is not a walk-in parts counter. |
| Diagnostic fee | Flat $99 for every supported residential appliance, including luxury brands. Applied toward an approved repair. Not the total repair price. There is no separate high-end fee. |
| Price range marker | $$ |
| Google Analytics 4 | `G-9TWV7M6K7K` |

Published planning ranges, not quotes: refrigerator $275–$1,500+; washer $225–$475+; dryer $225–$375+; dishwasher $225–$375+; oven, stove, or range $275–$425+. Standalone freezers have no separate published range.

The company describes itself as licensed, insured, and bonded. Keep that wording. Do not add years in business, employee names, review scores, review counts, warranty day counts, factory authorization, or a “certified technician” claim. The old site said technicians were certified, but it named no credential, so the redesign does not repeat it.

Same-day or next-day appointments may be available depending on schedule, address, and appliance. Do not promise same-day service.

Warranty: a limited warranty on labor and on parts supplied for that repair. The terms are explained before work begins. Do not invent a duration.

All customer-facing copy is natural American English. Do not write DIY steps for gas, electrical, sealed systems, or dryer cabinets. A gas odor means leave and call the gas utility.

## Services and brands

Advertise residential refrigerators, freezers, washers, dryers, dishwashers, ovens, ranges, and cooktops only. Do not advertise commercial repair, microwave repair, or range hood repair.

Published brands, confirmed by the owner through December 18, 2026.

Major appliance brands: Whirlpool, Maytag, KitchenAid, Amana, Kenmore, GE Appliances, Hotpoint, Haier, Electrolux, Frigidaire, Bosch, Samsung, LG, Speed Queen, and Thor Kitchen.

High-end appliance brands: Sub-Zero, Wolf, Viking, Thermador, GE Monogram, JennAir, Miele, Fisher & Paykel, Dacor, and Liebherr. The navigation label is “High-End Appliances.” The URL stays `/high-end-appliance-repair`. Customer copy may also say luxury or premium appliance repair.

Scope that must not be widened without another written confirmation:

- Sub-Zero: refrigerators, freezers, and built-in refrigerators
- Viking: refrigerators, freezers, ovens, ranges, cooktops, and dishwashers
- Thermador: refrigerators, freezers, ovens, ranges, cooktops, and dishwashers
- Wolf: ovens, ranges, and cooktops
- GE Monogram: refrigerators, freezers, ovens, ranges, cooktops, and dishwashers
- JennAir: ovens and ranges. The public name is JennAir. The URL stays `/jenn-air-appliance-repair`.
- Speed Queen: washers and dryers
- Thor Kitchen: ovens, ranges, cooktops, and dishwashers
- Haier: refrigerators, freezers, washers, and dryers
- Liebherr: refrigerators and freezers
- Amana, Hotpoint, Miele, Fisher & Paykel, and Dacor: only the appliances listed on each brand in `business.py`

New brand hubs live in `src/sitegen/extra_brands.py`. Do not generate brand-city or brand-appliance-city pages for those brands until each page has its own local copy. Styled brand names are the fallback until the owner supplies permitted logo files. Do not redraw manufacturer logos.

Do not claim manufacturer authorization, certification, or affiliation for any brand. Do not add a brand that is not in this list unless the owner confirms it in writing.

Service areas are listed in `src/sitegen/catalog.py`. Primary areas: Vancouver, Camas, Washougal, Battle Ground, Ridgefield, La Center, Hazel Dell, Salmon Creek, and Orchards. Also already on the old service list: Felida, Brush Prairie, Hockinson, Five Corners, Yacolt, and Woodland. Woodland is in Cowlitz County, not Clark County. There is no second office. Do not add Portland or other Oregon city pages. The old FAQ mentioned “the Portland area”; the redesign does not target Oregon cities.

## Original requirements that still apply

- Generate qualified calls and Housecall Pro bookings. Do not depend on new paid services or a new host.
- Stay compatible with Hostinger and the existing GitHub deployment flow. The live document root is this repository.
- Keep the site maintainable from `src/sitegen/` and `src/static/`.
- Mobile, tablet, and desktop layouts share one design system. The phone and Book Online actions stay visible on small screens.
- Unique titles, descriptions, H1s, canonicals on `https://usfixservices.com`, breadcrumbs, internal links, sitemap, robots.txt, Open Graph, and schema that matches visible content.
- Crawlable HTML. Do not bring back the compiled React bundle as the page renderer.
- Preserve existing indexed URLs. A URL change needs a 301 and a note in the README.
- `llms.txt`, Markdown via `?format=markdown`, and the read-only `/mcp` diagnostic-fee tool stay available and must not book appointments.
- Preview and staging hosts stay `noindex`. Production `usfixservices.com` must not get a sitewide noindex.
- Do not guarantee rankings or fabricate reviews, statistics, or local offices.
- City-plus-appliance pages stay drafts until `INDEXED_COMBOS` has a unique lead of at least 400 characters. Do not mass-publish city-name swaps.

## Architecture

Python 3 generates a static site. Hostinger does not run the generator.

| Path | Role |
| --- | --- |
| `src/sitegen/business.py` | Phone, address, hours, fees, warranty, booking, lead form, analytics, empty reviews list |
| `src/sitegen/catalog.py` | Appliances, areas, and indexed combination leads |
| `src/sitegen/luxury.py` | Luxury brands, brand-city pages, and indexed brand-appliance-city leads |
| `src/sitegen/articles.py` | Blog articles |
| `src/sitegen/render.py` | HTML, Markdown, sitemap, robots, llms.txt |
| `src/static/site.css`, `src/static/site.js` | Design system and analytics, menu, estimator, pause controls |
| `src/build.py` | Entry point: `python3 src/build.py` |
| `pages/` | Generated HTML. Apache rewrites `/about-us` to `pages/about-us.html` |
| `drafts/` | Noindex combinations, disallowed in robots.txt |
| `content/markdown/` | Generated Markdown for agents |
| `content/routes.json` | Generated route manifest |
| `images/` | Authentic job photos and the white logo |
| `images/opt/` | 800px and 1600px JPEG copies |
| `archive/not-for-publication/` | Unused stock photos and a generated team photo. Do not publish these. |
| `assets/usfix-booking-modal.js` | Existing Housecall Pro modal loader. Keep the token. |
| `assets/site.css`, `assets/site.js` | Copies produced by the build |
| `.htaccess` | Pretty URLs, www redirect, preview noindex, blocked source folders |
| `agent.php` | Markdown and `/mcp` only |
| `scripts/preview.py` | Local server on port 8765 with a noindex header |
| `README.md` | Human setup and deploy notes |

Edit source, then rebuild. The next build overwrites `pages/`, `drafts/`, `index.html`, `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt`, and `content/`. Do not hand-edit those outputs.

`python3` on this machine needs `from __future__ import annotations` if a file uses `str | None`. The preview script already has that import.

Legacy files still in the repo but not used by the new pages: `assets/index-DvfLhOt1.js`, `assets/index-BK3hcZ1O.css`, `assets/agent-readiness.js`, `assets/agent-readiness.css`, and `agent-pages/`. `.htaccess` blocks `/agent-pages/`, `/src/`, `/archive/`, and `/content/`. Direct requests for `/pages/` are forbidden. The old bundle can be removed in a later cleanup after the owner approves the redesign. Do not restore it as the renderer.

## Integrations

Booking:

- Organization: `USFix-Appliance-Repair`
- Token: `a7887f5e7b9549af998fcdce1373dd1c`
- URL: `https://book.housecallpro.com/book/USFix-Appliance-Repair/a7887f5e7b9549af998fcdce1373dd1c?v2=true`
- Script: `https://online-booking.housecallpro.com/script.js?token=a7887f5e7b9549af998fcdce1373dd1c&orgName=USFix-Appliance-Repair`
- Buttons use `data-usfix-booking`. The modal opens when `HCPWidget.openModal` exists. Otherwise the real booking URL loads.
- The contact page does not load the booking script.

Lead form, contact page only:

- Token: `09d48ba63c374844aab3884e54e669f4`
- Iframe and fallback: `https://book.housecallpro.com/lead-form/USFix-Appliance-Repair/09d48ba63c374844aab3884e54e669f4`
- Do not replace this with a custom form or a fake confirmation.

Analytics:

- GA4 `G-9TWV7M6K7K`
- `allow_google_signals: false` and `allow_ad_personalization_signals: false`
- Events: `phone_click`, `book_online_click`, `contact_form_interaction`
- Do not mark a booking or lead complete unless Housecall Pro provides a reliable confirmation. It currently does not.
- Do not reintroduce old marketing-agency tags.

Reviews:

- `REVIEWS`, `review_rating`, and `review_count` in `business.py` are empty on purpose.
- The site does not load Elfsight or any other reviews widget.
- Stars, a rating, a count, or a quote appear only after those fields are filled from the live Google Business Profile.
- The public section links to the Google Business Profile. Do not change that profile from the website project.
- Do not add `AggregateRating` or review rich-result markup until that data is real and visible.

MCP:

- `POST /mcp` answers `appliance_diagnostic_fee` with a flat $99. An optional `highEnd` flag does not change the price. It cannot book.
- `/.well-known/mcp/server-card.json` describes that tool.
- The same lookup is registered in `site.js` when `navigator.modelContext.registerTool` exists.

## SEO and design rules

Canonicals are hardcoded to `https://usfixservices.com`. `.htaccess` sends `X-Robots-Tag: noindex, nofollow` only when the host is not `usfixservices.com` or `www.usfixservices.com`. www redirects to the apex host.

Schema in use: `LocalBusiness` on the homepage, `Service` on service pages, `BreadcrumbList`, `FAQPage` where FAQs are visible, `Article` on posts, and `Offer` for the two diagnostic fees on the pricing page. No review markup.

Brand names in the carousel are text, not logo images.

Use job photos already in `images/`. Do not generate photos of employees, vans, customers, or facilities. The logo is white, so the header and footer stay dark.

Design tokens live in `src/static/site.css`: cream paper, navy header, ember buttons, Palatino-style headlines, system body text. No webfonts. Carousels need a pause control and must stop under `prefers-reduced-motion`.

## How to continue

1. Read `PROJECT_STATUS.md`.
2. Stay on `redesign`.
3. Change source files, then run `python3 src/build.py`.
4. Preview with `python3 scripts/preview.py` at http://127.0.0.1:8765.
5. Check the changed page in a browser, including a phone width, before calling the work done.
6. Ask before merge, push, or deploy.
