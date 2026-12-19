# USFix Appliance Repair website

Static website for [usfixservices.com](https://usfixservices.com). Pages are generated from the content files in `src/sitegen/` so the public site is ordinary HTML, CSS, and a small script. Hostinger does not need Node, a database, or a paid add-on.

The redesign lives on the `redesign` branch. Do not merge it to `main` or deploy it until the owner approves. Future work should start with `AGENTS.md` and `PROJECT_STATUS.md`.

## Architecture

- `src/sitegen/business.py` stores the phone number, address, hours, fees, warranty wording, analytics ID, and Housecall Pro URLs.
- `src/sitegen/catalog.py` stores appliances, service areas, and the location pages that are allowed to be indexed.
- `src/sitegen/luxury.py` stores luxury brands, brand-and-city pages, and the brand-appliance-city pages that are allowed to be indexed.
- `src/sitegen/articles.py` stores the blog.
- `src/sitegen/render.py` builds HTML, Markdown, the sitemap, `robots.txt`, and `llms.txt`.
- `src/static/site.css` and `src/static/site.js` are copied to `assets/` during the build.
- `pages/` holds the generated HTML. Apache rewrites `/about-us` to `pages/about-us.html`.
- `drafts/` holds location combinations that are not ready to be indexed. They use `noindex` and are disallowed in `robots.txt`.
- `agent.php` serves Markdown (`?format=markdown`) and the read-only diagnostic-fee tool at `/mcp`.
- Real job photos live in `images/`. Sized copies are in `images/opt/`. Stock photos and a generated team photo are in `archive/not-for-publication/` and are not linked.

## Run a local preview

From the repository root:

```bash
python3 src/build.py
python3 scripts/preview.py
```

Open http://127.0.0.1:8765 . The preview sends a `noindex` header. It is not the production site.

## Build

```bash
python3 src/build.py
```

Run that after any content or design change, then commit the generated HTML along with the source. Hostinger serves the files. It does not run the generator.

## Update business information

Edit `src/sitegen/business.py`, then rebuild. Fees, hours, the booking URL, the lead-form URL, and the Google Analytics ID should only be changed there.

## Add a page or article

- A new blog post goes in `ARTICLES` inside `src/sitegen/articles.py`.
- A new service or city goes in `src/sitegen/catalog.py`.
- A city-and-appliance page is indexed only when its slug is in `INDEXED_COMBOS` with a unique introduction of at least 400 characters. Other combinations are written to `drafts/` and kept out of the sitemap.
- Do not add a brand that is not already listed in `src/sitegen/business.py`. The owner confirmed Kenmore, Speed Queen, Thermador, GE Monogram, and Viking refrigeration on December 17, 2026.
- The diagnostic fee is a flat $99 for every supported residential appliance, including luxury brands. Do not reintroduce a $120 high-end fee.

## Booking and leads

Book Online links to the existing Housecall Pro scheduler and, when the Housecall Pro script loads, opens the booking modal. The direct URL remains the fallback. The contact page keeps the official Housecall Pro lead form. Neither integration confirms an appointment by itself.

## Reviews

`REVIEWS`, `review_rating`, and `review_count` in `business.py` are empty on purpose. The site shows a Google link and trust points until those fields are filled from the live Google Business Profile. Paste the author, date, and text of real reviews, and set the rating and count only from that profile. Do not estimate either number. `AggregateRating` markup is added only when both values are present.

## Deploy through GitHub and Hostinger

1. Approve the `redesign` branch.
2. Merge it only when you want it live. Merging to `main` is the step that should match the current GitHub-to-Hostinger flow.
3. Confirm the site document root is this repository and that Apache allows `.htaccess`.
4. Visit `https://usfixservices.com/` and one inner page after deploy.
5. Preview hosts must not be the production domain. `.htaccess` adds `noindex` whenever the host is not `usfixservices.com`.

No DNS change is required for the redesign itself. The www host redirects to `https://usfixservices.com` only after this `.htaccess` is live.

## Restore a previous version

The previous site is the `main` branch. To abandon the redesign locally:

```bash
git checkout main
```

To undo an approved deploy, redeploy the last known-good commit from `main` through the same GitHub and Hostinger path. Do not use a force push unless you intend to rewrite history.

## Redirects

Existing public URLs were kept, including `/stove-range-repair-vancouver-wa` and `/sub-zero-refrigerator-repair-vancouver-wa`. No 301 map was required for old pages. Trailing slashes on single-segment URLs redirect to the version without a slash.
