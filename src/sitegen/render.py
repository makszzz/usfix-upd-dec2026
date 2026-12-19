"""Render the USFix Appliance Repair static site from centralized content sources."""

from __future__ import annotations

import html
import json
import re
import shutil
import struct
from pathlib import Path

from sitegen.articles import ARTICLES
from sitegen.business import BRANDS, BUSINESS, REVIEWS
from sitegen.extra_brands import EXTRA_BRANDS
from sitegen.catalog import (
    APPLIANCES,
    AREAS,
    INDEXED_COMBOS,
    appliance_by_key,
    area_by_key,
    combo_slug,
    primary_areas,
)
from sitegen.luxury import (
    FLAGSHIP_LUXURY_KEYS,
    INDEXED_LUXURY_COMBOS,
    LUXURY_BRANDS,
    LUXURY_CITY_INTROS,
    luxury_brand_by_key,
    luxury_city_slug,
    luxury_combo_slug,
)
from sitegen.majors import (
    APPLIANCE_PHOTOS,
    INDEXED_MAJOR_COMBOS,
    MAJOR_BRANDS,
    MAJOR_CITY_KEYS,
    major_appliance_slug,
    major_city_slug,
    major_combo_slug,
)

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = BUSINESS["site"]
PHONE = BUSINESS["phone_display"]
TEL = BUSINESS["phone_tel"]
BOOK = BUSINESS["booking_url"]
FEE = BUSINESS["diagnostic_fee"]
FEE_TAGLINE = BUSINESS["diagnostic_tagline"]
UPDATED = BUSINESS["last_updated"]

LUXURY_BRAND_NAMES = [b["name"] for b in LUXURY_BRANDS]


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def jpeg_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    index = 2
    while index + 9 < len(data):
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[index + 5 : index + 9])
            return width, height
        if marker in (0xD8, 0xD9):
            index += 2
            continue
        if index + 4 > len(data):
            break
        segment = struct.unpack(">H", data[index + 2 : index + 4])[0]
        index += 2 + segment
    return 1600, 1200


def load_dims() -> dict[str, tuple[int, int]]:
    dims: dict[str, tuple[int, int]] = {}
    for path in (ROOT / "images" / "opt").glob("*-1600.jpg"):
        dims[path.name.replace("-1600.jpg", "")] = jpeg_size(path)
    return dims


DIMS: dict[str, tuple[int, int]] = {}


def picture(stem: str, alt: str, eager: bool = False, sizes: str = "(max-width: 900px) 100vw, 760px") -> str:
    width, height = DIMS.get(stem, (1600, 1200))
    src800 = f"/images/opt/{stem}-800.jpg"
    src1600 = f"/images/opt/{stem}-1600.jpg"
    loading = "eager" if eager else "lazy"
    priority = ' fetchpriority="high"' if eager else ""
    return (
        f'<img src="{src800}" srcset="{src800} 800w, {src1600} 1600w" sizes="{sizes}" '
        f'alt="{esc(alt)}" width="{width}" height="{height}" loading="{loading}" decoding="async"{priority}>'
    )


def icon(name: str) -> str:
    paths = {
        "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.3 1.8.6 2.6a2 2 0 0 1-.5 2.1L8 9.6a16 16 0 0 0 6.4 6.4l1.2-1.2a2 2 0 0 1 2.1-.5c.8.3 1.7.5 2.6.6a2 2 0 0 1 1.7 2z"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "check": '<circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',
        "home": '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 10.5V20h13V10.5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "shield": '<path d="M12 3 5 6v6c0 4.5 3 6.8 7 8 4-1.2 7-3.5 7-8V6l-7-3z"/>',
        "star": '<path d="m12 3 2.6 5.4 6 .9-4.3 4.2 1 5.9L12 16.8 6.7 19.4l1-5.9L3.4 9.3l6-.9L12 3z"/>',
        "pin": '<path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.4"/>',
        "tools": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.2-2.2 2.8-2.4z"/>',
        "clipboard": '<rect x="6" y="4" width="12" height="16" rx="2"/><path d="M9 4.5h6v2H9zM9 10h6M9 14h4"/>',
        "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/>',
        "fridge": '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M5 11h14M9 6.5v2M9 14.5v3"/>',
        "freezer": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M8 6h2M8 13h8M8 16h6"/>',
        "washer": '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M8 6h2"/>',
        "dryer": '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M12 13v2M8 6h3"/>',
        "dishwasher": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 9h18M7 13h4"/>',
        "oven": '<rect x="4" y="3" width="16" height="18" rx="2"/><rect x="7" y="8" width="10" height="8" rx="1"/><path d="M8 6h3"/>',
        "range": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M7 7h2M11 7h2M15 7h2M8 14h8"/>',
        "cooktop": '<rect x="3" y="7" width="18" height="10" rx="2"/><circle cx="8" cy="12" r="1.6"/><circle cx="16" cy="12" r="1.6"/>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
        "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    }
    return (
        f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'
    )


def phone_link(label: str | None = None, classes: str = "") -> str:
    text = label or PHONE
    klass = f' class="{classes}"' if classes else ""
    return f'<a href="tel:{TEL}"{klass}>{esc(text)}</a>'


def book_link(label: str = "Book Online", classes: str = "btn btn-primary") -> str:
    return (
        f'<a class="{classes}" href="{esc(BOOK)}" data-usfix-booking>'
        f'{esc(label)}{icon("arrow") if "btn-primary" in classes else ""}</a>'
    )


def paragraphs(items: list[str]) -> str:
    return "".join(f"<p>{esc(item)}</p>" for item in items)


def crumb_html(crumbs: list[tuple[str, str | None]]) -> str:
    parts: list[str] = []
    for index, (name, href) in enumerate(crumbs):
        if index:
            parts.append('<span class="sep" aria-hidden="true">/</span>')
        if href:
            parts.append(f'<a href="{esc(href)}">{esc(name)}</a>')
        else:
            parts.append(f'<span aria-current="page">{esc(name)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(parts) + "</nav>"


def faq_html(faqs: list[tuple[str, str]], intro: str | None = None) -> str:
    if not faqs:
        return ""
    items = "".join(
        f'<details class="faq-item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
        for q, a in faqs
    )
    blurb = intro or (
        "Straightforward answers about our flat $99 diagnostic fee, scheduling, and how residential "
        "appliance repair works across Vancouver and Clark County."
    )
    return f'''<section class="section section-alt" aria-labelledby="faq-title">
      <div class="wrap faq-layout">
        <div class="faq-sticky">
          <p class="eyebrow"><span class="eyebrow-dot"></span> FAQ</p>
          <h2 id="faq-title">Frequently asked questions</h2>
          <p class="lede">{esc(blurb)}</p>
        </div>
        <div class="faq-list">{items}</div>
      </div>
    </section>'''


def cta_band(heading: str, text: str) -> str:
    return f'''<section class="cta-band" aria-labelledby="final-cta-title">
      <div class="wrap">
        <p class="eyebrow"><span class="eyebrow-dot"></span> Ready to schedule</p>
        <h2 id="final-cta-title">{esc(heading)}</h2>
        <p class="lede">{esc(text)}</p>
        <p class="small" style="color:#c7cbd4;margin-top:0.75rem">{esc(FEE_TAGLINE)}</p>
        <div class="actions">{book_link("Book Online")}{phone_link("Call " + PHONE, "btn btn-ghost")}</div>
      </div>
    </section>'''


def related_links(links: list[tuple[str, str]]) -> str:
    anchors = "".join(f'<a class="pill" href="{esc(href)}">{esc(label)}</a>' for label, href in links)
    return f'<div class="pill-list">{anchors}</div>'


APPLIANCE_ICON = {
    "refrigerator": "fridge",
    "freezer": "freezer",
    "washer": "washer",
    "dryer": "dryer",
    "dishwasher": "dishwasher",
    "oven": "oven",
    "range": "range",
    "stove": "range",
    "cooktop": "cooktop",
}

NAV_MAJOR = (
    "whirlpool-appliance-repair",
    "maytag-appliance-repair",
    "ge-appliance-repair",
    "samsung-appliance-repair",
    "lg-appliance-repair",
    "bosch-appliance-repair",
    "kitchenaid-appliance-repair",
    "frigidaire-appliance-repair",
)
NAV_HIGH = (
    "sub-zero-appliance-repair",
    "wolf-appliance-repair",
    "viking-appliance-repair",
    "thermador-appliance-repair",
    "ge-monogram-appliance-repair",
    "jenn-air-appliance-repair",
    "miele-appliance-repair",
    "fisher-paykel-appliance-repair",
)


def brand_by_slug(slug: str) -> dict:
    for brand in BRANDS:
        if brand["slug"] == slug:
            return brand
    raise KeyError(slug)


def is_high_end(brand: dict) -> bool:
    return brand["tier"] in {"luxury", "high-end"}


def appliance_phrase(keys: list[str]) -> str:
    labels = {
        "refrigerator": "refrigerators",
        "freezer": "freezers",
        "built-in refrigerator": "built-in refrigerators",
        "washer": "washers",
        "dryer": "dryers",
        "dishwasher": "dishwashers",
        "oven": "wall ovens",
        "range": "ranges",
        "cooktop": "cooktops",
        "stove": "stoves",
    }
    words = [labels.get(key, key) for key in keys]
    if not words:
        return "Supported residential appliances."
    if len(words) == 1:
        return words[0].capitalize() + "."
    if len(words) == 2:
        return f"{words[0].capitalize()} and {words[1]}."
    return words[0].capitalize() + ", " + ", ".join(words[1:-1]) + ", and " + words[-1] + "."


def brand_cards(brands: list[dict]) -> str:
    cards = []
    for brand in brands:
        if not brand.get("slug"):
            continue
        extra = next((item for item in EXTRA_BRANDS if item["slug"] == brand["slug"]), None)
        blurb = extra["blurb"] if extra else appliance_phrase(brand["appliances"])
        cards.append(
            f'<a class="brand-card" href="/{esc(brand["slug"])}" data-brand-name="{esc(brand["name"].lower())}">'
            f'<span class="brand-word">{esc(brand["name"])}</span>'
            f'<p>{esc(blurb)}</p>'
            f'<span class="card-link-cue">Repair page {icon("arrow")}</span></a>'
        )
    return f'<div class="grid-4 brand-grid">{"".join(cards)}</div>'


def area_service_cards(area: dict) -> str:
    cards = []
    for item in APPLIANCES:
        if item["key"] == "stove":
            continue
        label = "Range & Stove Repair" if item["key"] == "range" else item["nav"]
        slug = combo_slug(item, area)
        href = "/" + slug if slug in INDEXED_COMBOS else "/" + item["slug"]
        cards.append(
            f'<a class="svc-tile" href="{esc(href)}">'
            f'<span class="svc-icon">{icon(APPLIANCE_ICON[item["key"]])}</span>'
            f'<span>{esc(label)}</span></a>'
        )
    return f'<div class="svc-grid">{"".join(cards)}</div>'


def city_brand_cards(area: dict, high_end: bool) -> str:
    cards = []
    for brand in BRANDS:
        if not brand.get("slug") or is_high_end(brand) != high_end:
            continue
        href = "/" + brand["slug"]
        if not high_end:
            major = next((item for item in MAJOR_BRANDS if item["slug"] == brand["slug"]), None)
            if major and area["key"] in MAJOR_CITY_KEYS:
                href = "/" + major_city_slug(major, area["key"])
        elif area["primary"]:
            luxury = next((item for item in LUXURY_BRANDS if item["slug"] == brand["slug"]), None)
            if luxury and luxury["key"] in FLAGSHIP_LUXURY_KEYS:
                href = "/" + luxury_city_slug(luxury["key"], area["key"])
        cards.append(
            f'<a class="brand-card brand-card-compact" href="{esc(href)}" data-brand-name="{esc(brand["name"].lower())}">'
            f'<span class="brand-word">{esc(brand["name"])}</span></a>'
        )
    return f'<div class="grid-4 brand-grid">{"".join(cards)}</div>'


def stars_svg(count: int = 5) -> str:
    star = (
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 2.9 6.3 6.9.7-5.2 4.6 1.5 6.7L12 16.9 5.9 20.3 7.4 13.6 2.2 9l6.9-.7L12 2z"/></svg>'
    )
    return f'<span class="stars" aria-hidden="true">{star * count}</span>'


def google_logo_svg() -> str:
    return (
        '<span class="google-mark" aria-hidden="true"><svg viewBox="0 0 24 24">'
        '<path fill="#4285F4" d="M23 12.3c0-.8-.1-1.6-.2-2.3H12v4.4h6.2a5.3 5.3 0 0 1-2.3 3.5v2.9h3.7C21.6 18.7 23 15.8 23 12.3z"/>'
        '<path fill="#34A853" d="M12 24c3.2 0 5.9-1 7.9-2.9l-3.7-2.9c-1 .7-2.4 1.2-4.2 1.2-3.2 0-5.9-2.2-6.9-5.1H1.3v3c2 4 6.1 6.7 10.7 6.7z"/>'
        '<path fill="#FBBC05" d="M5.1 14.3A7.2 7.2 0 0 1 4.7 12c0-.8.1-1.6.4-2.3V6.7H1.3A12 12 0 0 0 0 12c0 1.9.5 3.8 1.3 5.3l3.8-3z"/>'
        '<path fill="#EA4335" d="M12 4.8c1.8 0 3.4.6 4.6 1.8l3.4-3.4C17.9 1.1 15.2 0 12 0 7.4 0 3.3 2.7 1.3 6.7l3.8 3C6.1 7 8.8 4.8 12 4.8z"/>'
        "</svg></span>"
    )


def linkify_phones(html_text: str) -> str:
    """Wrap visible phone numbers in tel links without nesting links or touching markup."""
    parts = re.split(r"(<[^>]+>)", html_text)
    depth = 0
    linked = f'<a href="tel:{TEL}">{PHONE}</a>'
    output = []
    for part in parts:
        if part.startswith("<"):
            lower = part.lower()
            if lower.startswith("<a ") or lower.startswith("<a>"):
                depth += 1
            elif lower.startswith("</a"):
                depth = max(0, depth - 1)
            output.append(part)
        elif depth:
            output.append(part)
        else:
            output.append(part.replace(PHONE, linked))
    return "".join(output)


def verified_score() -> tuple[str, str] | None:
    rating = BUSINESS["review_rating"]
    count = BUSINESS["review_count"]
    if not isinstance(rating, (int, float)) or not isinstance(count, int) or count <= 0:
        return None
    filled = max(1, min(5, round(float(rating))))
    return stars_svg(filled), f"{rating} · {count} Google reviews"


def compact_review_strip(dark: bool = False) -> str:
    score = verified_score()
    if score:
        stars, headline = score
        sub = "Copied from our Google Business Profile."
    else:
        stars = ""
        headline = "Google customer reviews"
        sub = "Read verified customer feedback on our Google Business Profile."
    return f'''<div class="review-strip">
      {google_logo_svg()}
      <div class="review-strip-body">
        <div class="review-strip-title">{stars}<span>{esc(headline)}</span></div>
        <div class="review-strip-sub">{esc(sub)}</div>
      </div>
      <a class="btn {"btn-ghost" if dark else "btn-line"} btn-sm" href="{esc(BUSINESS["maps"])}">Read Google Reviews</a>
    </div>'''


def reviews_section(service_key: str | None = None, area_key: str | None = None) -> str:
    del service_key, area_key
    profile = BUSINESS["maps"]
    score = verified_score()
    score_html = ""
    if score:
        stars, headline = score
        score_html = (
            f'<div class="trust-score">{google_logo_svg()}<div>'
            f'<div class="trust-score-line">{stars}<strong>{esc(headline)}</strong></div>'
            f'<p class="small">Verified on Google</p></div></div>'
        )
    quotes = []
    for review in REVIEWS:
        rating = review.get("rating")
        stars = stars_svg(int(rating)) if isinstance(rating, int) and 1 <= rating <= 5 else ""
        quotes.append(
            f'<article class="review-quote"><div class="review-quote-top">{google_logo_svg()}{stars}</div>'
            f'<blockquote><p>{esc(review["text"])}</p></blockquote>'
            f'<p class="small"><strong>{esc(review["author"])}</strong>'
            f'{(" · " + esc(review["date"])) if review.get("date") else ""}</p></article>'
        )
    quotes_html = f'<div class="grid-3 review-quotes">{"".join(quotes)}</div>' if quotes else ""
    if score or quotes:
        lede = "The rating, count, and comments in this section are copied from our Google Business Profile."
    else:
        lede = (
            "Customer comments stay on our Google Business Profile until a verified review is added to the site configuration. "
            "We do not write ratings or testimonials here."
        )
    return f'''<section class="section reviews-section" aria-labelledby="reviews-title">
      <div class="wrap">
        <div class="reviews-header">
          <div>
            <p class="eyebrow"><span class="eyebrow-dot"></span> Google reviews</p>
            <h2 id="reviews-title">Trusted by Homeowners Across Clark County</h2>
            <p class="lede">{lede}</p>
          </div>
          {score_html or f'<div class="reviews-badge-box">{google_logo_svg()}<div><strong>Google</strong><div class="small">Business Profile</div></div></div>'}
        </div>
        {quotes_html}
        <div class="actions"><a class="btn btn-primary" href="{esc(profile)}">Read Google Reviews</a></div>
      </div>
    </section>'''


def brand_marquee() -> str:
    chips = []
    for brand in BRANDS:
        href = "/" + brand["slug"] if brand["slug"] else "/brands-we-service"
        if brand["tier"] in {"luxury", "high-end"}:
            chips.append(
                f'<a class="brand-chip is-luxury" href="{esc(href)}"><small>High-end</small>{esc(brand["name"])}</a>'
            )
        else:
            chips.append(f'<a class="brand-chip" href="{esc(href)}">{esc(brand["name"])}</a>')
    track = "".join(chips)
    return f'''<section class="section" aria-labelledby="brands-title">
      <div class="wrap section-head center">
        <p class="eyebrow"><span class="eyebrow-dot"></span> Brands we service</p>
        <h2 id="brands-title">Everyday brands and high-end appliances</h2>
        <p class="lede">Every name below links to a dedicated repair page. Household and high-end brands are scheduled at the same flat ${FEE} diagnostic fee.</p>
      </div>
      <div class="marquee-viewport" id="brand-marquee" tabindex="0" aria-label="Scrolling list of appliance brands we service">
        <div class="marquee-track">{track}{track}</div>
      </div>
      <div class="wrap carousel-controls" style="justify-content:center">
        <button class="btn btn-line btn-sm" type="button" data-pause aria-pressed="false" aria-controls="brand-marquee">Pause</button>
        <a class="btn btn-dark btn-sm" href="/brands-we-service">All brands we service</a>
      </div>
    </section>'''


def service_cards() -> str:
    cards = []
    for item in APPLIANCES:
        cards.append(
            f'<a class="service-card" href="/{esc(item["slug"])}">'
            f'<div class="service-card-media">{picture(item["image"], item["alt"], sizes="(max-width: 900px) 100vw, 420px")}</div>'
            f'<div class="service-card-body"><h3>{esc(item["nav"])}</h3><p>{esc(item["card"])}</p>'
            f'<span class="card-link-cue">Explore service {icon("arrow")}</span></div></a>'
        )
    return '<div class="grid-3">' + "".join(cards) + "</div>"


def process_steps() -> str:
    steps = [
        ("01", "Schedule your visit", f"Call {PHONE} or book online through our official Housecall Pro scheduler. Tell us the appliance, brand, and what it is doing."),
        ("02", "On-site diagnosis", "A technician tests the appliance in your home using professional diagnostic equipment. The flat $99 diagnostic fee covers this visit."),
        ("03", "Upfront repair quote", "We explain exactly what failed and give you the full repair price before any work is approved. You are always free to decline."),
        ("04", "Repair, test &amp; warranty", "Approved repairs are completed and tested in your home. The $99 diagnostic fee is applied to your total, backed by a limited repair warranty."),
    ]
    cards = "".join(
        f'<article class="step-card"><span class="step-num">{num}</span><h3>{title}</h3><p>{desc}</p></article>'
        for num, title, desc in steps
    )
    return f'<div class="grid-4 steps">{cards}</div>'


def why_cards() -> str:
    items = [
        ("home", "Locally owned in Vancouver", "USFix Appliance Repair serves Vancouver, WA and Clark County. Appointments are scheduled in your home, not through a national call center."),
        ("clipboard", "Flat $99 diagnostic fee", "One transparent diagnostic fee for every supported residential appliance, including luxury brands, applied toward your approved repair."),
        ("tools", "Accurate on-site testing", "We diagnose with professional meters and test equipment before recommending parts, so you never pay for guesswork."),
        ("spark", "Everyday and high-end brands", "Whirlpool, GE Appliances, Samsung, and LG are scheduled beside Sub-Zero, Wolf, Miele, and the other brands on our directory. The diagnostic fee does not change."),
        ("clock", "Convenient online booking", "Book Online opens the official Housecall Pro scheduler instantly. Same-day or next-day visits may be available."),
        ("shield", "Licensed, insured & bonded", "We stand behind every repair with a limited warranty on labor and on the parts supplied for your specific job."),
    ]
    cards = "".join(
        f'<article class="feature-card"><span class="feature-icon">{icon(name)}</span><h3>{title}</h3><p>{desc}</p></article>'
        for name, title, desc in items
    )
    return f'<div class="grid-3">{cards}</div>'


def price_table() -> str:
    rows = [
        ("Diagnostic visit — all residential appliances", f"${FEE}", "Applied toward your approved repair; not the total repair price"),
        ("Refrigerator repair", "$275–$1,500+", "Varies by fault, brand, and parts"),
        ("Washer repair", "$225–$475+", "Varies by fault and parts"),
        ("Dryer repair", "$225–$375+", "Varies by fault and parts"),
        ("Dishwasher repair", "$225–$375+", "Varies by fault and parts"),
        ("Oven, stove, range, or cooktop repair", "$275–$425+", "Varies by fault and parts"),
        ("Standalone freezer repair", "Quoted after diagnosis", "Confirmed on site after testing"),
    ]
    body = "".join(f"<tr><td>{esc(a)}</td><td><strong>{esc(b)}</strong></td><td>{esc(c)}</td></tr>" for a, b, c in rows)
    return (
        '<div class="price-table-wrap"><table class="price-table"><thead><tr>'
        "<th>Service</th><th>Published figure</th><th>What it means</th></tr></thead>"
        f"<tbody>{body}</tbody></table></div>"
    )


def nav() -> str:
    services = "".join(f'<a href="/{esc(item["slug"])}">{esc(item["nav"])}</a>' for item in APPLIANCES)
    services += '<a href="/high-end-appliance-repair">High-end appliance repair</a>'
    areas = "".join(
        f'<a href="/{esc(area["slug"])}">{esc(area["name"])}, WA</a>' for area in AREAS if area["slug"]
    )
    areas += '<a href="/service-areas">All service areas</a>'
    major_links = "".join(
        f'<a href="/{esc(slug)}">{esc(brand_by_slug(slug)["name"])}</a>' for slug in NAV_MAJOR
    )
    high_links = "".join(
        f'<a href="/{esc(slug)}">{esc(brand_by_slug(slug)["name"])}</a>' for slug in NAV_HIGH
    )
    return f'''<header class="site-header">
      <div class="header-shell">
        <div class="header-inner">
          <a class="logo" href="/" aria-label="USFix Appliance Repair home"><img src="{esc(BUSINESS["logo"])}" alt="USFix Appliance Repair" width="180" height="64"></a>
          <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" data-nav-toggle>Menu {icon("menu")}</button>
          <nav id="site-nav" class="site-nav" aria-label="Primary">
            <details class="nav-drop"><summary>Services</summary><div class="nav-panel cols-2">{services}</div></details>
            <details class="nav-drop"><summary>Service Areas</summary><div class="nav-panel cols-2">{areas}</div></details>
            <details class="nav-drop nav-brands">
              <summary>Brands</summary>
              <div class="nav-panel nav-mega">
                <div class="nav-group"><p class="nav-label">Major Appliance Brands</p>{major_links}</div>
                <div class="nav-group"><p class="nav-label">High-End Appliance Brands</p>{high_links}</div>
                <a class="nav-all" href="/brands-we-service">View All Brands We Service →</a>
              </div>
            </details>
            <a href="/high-end-appliance-repair">High-End Appliances</a>
            <a href="/pricing">Pricing</a>
            <a href="/blog">Blog</a>
            <a href="/about-us">About</a>
            <a href="/contact">Contact</a>
          </nav>
          <div class="header-cta">
            <a class="header-phone" href="tel:{TEL}">{icon("phone")}{esc(PHONE)}</a>
            {book_link("Book Online", "btn btn-primary")}
          </div>
        </div>
      </div>
    </header>'''


def footer() -> str:
    services = "".join(f'<li><a href="/{esc(item["slug"])}">{esc(item["nav"])}</a></li>' for item in APPLIANCES)
    areas = "".join(
        f'<li><a href="/{esc(area["slug"])}">{esc(area["name"])}, WA</a></li>'
        for area in AREAS
        if area["primary"] and area["slug"]
    )
    brands = "".join(
        f'<li><a href="/{esc(brand["slug"])}">{esc(brand["name"])}</a></li>' for brand in LUXURY_BRANDS
    )
    return f'''<footer class="site-footer">
      <div class="wrap footer-grid">
        <div class="footer-nap">
          <a class="logo" href="/" aria-label="USFix Appliance Repair home"><img src="{esc(BUSINESS["logo"])}" alt="USFix Appliance Repair" width="160" height="56"></a>
          <p style="margin-top:1rem">Locally owned residential appliance repair for Vancouver, WA and Clark County — standard and luxury appliances.</p>
          <p><strong>USFix Appliance Repair</strong><br>
          {esc(BUSINESS["service_line"])}<br>
          <a class="footer-phone" href="tel:{TEL}">{esc(PHONE)}</a><br>
          <a href="mailto:{esc(BUSINESS["email"])}">{esc(BUSINESS["email"])}</a></p>
          <p>{esc(BUSINESS["hours_text"])}<br>Please call before visiting — service is by appointment.</p>
          <p class="small">{esc(FEE_TAGLINE)}</p>
        </div>
        <div><h2>Services</h2><ul>{services}<li><a href="/high-end-appliance-repair">High-end appliance repair</a></li></ul></div>
        <div><h2>Service areas</h2><ul>{areas}<li><a href="/service-areas">All service areas</a></li></ul></div>
        <div><h2>High-end brands</h2><ul>{brands}<li><a href="/brands-we-service">All brands</a></li></ul></div>
        <div><h2>Company</h2><ul>
          <li><a href="/about-us">About us</a></li>
          <li><a href="/pricing">Pricing</a></li>
          <li><a href="/appliance-repair-cost-vancouver-wa">Repair cost guide</a></li>
          <li><a href="/appliance-repair-cost-estimator">Cost estimator</a></li>
          <li><a href="/repair-or-replace-appliance">Repair or replace</a></li>
          <li><a href="/blog">Repair guides</a></li>
          <li><a href="/contact">Contact</a></li>
          <li><a href="/get-a-quote">Book online</a></li>
          <li><a href="{esc(BUSINESS["maps"])}">Google reviews</a></li>
          <li><a href="/privacy">Privacy policy</a></li>
          <li><a href="/terms">Terms &amp; conditions</a></li>
        </ul></div>
      </div>
      <div class="wrap footer-bottom">
        <p>© {UPDATED[:4]} USFix Appliance Repair · {esc(BUSINESS["service_line"])}. Repair prices are confirmed after diagnosis. Licensed, insured, and bonded.</p>
        <div class="social-links">
          <a href="{esc(BUSINESS["facebook"])}">Facebook</a>
          <a href="{esc(BUSINESS["instagram"])}">Instagram</a>
          <a href="{esc(BUSINESS["maps"])}">Google</a>
        </div>
      </div>
    </footer>
    <div class="mobile-bar">
      {phone_link("Call Now", "btn btn-light")}
      {book_link("Book Online", "btn btn-primary")}
    </div>'''


def local_business() -> dict:
    hours = [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": day, "opens": opens, "closes": closes}
        for day, opens, closes in BUSINESS["hours"]
    ]
    data = {
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "@id": ORIGIN + "/#business",
        "name": BUSINESS["name"],
        "url": ORIGIN + "/",
        "telephone": TEL,
        "email": BUSINESS["email"],
        "image": ORIGIN + "/images/opt/IMG_1667_8a87f9dd-1600.jpg",
        "logo": ORIGIN + BUSINESS["logo"],
        "priceRange": BUSINESS["price_range"],
        "currenciesAccepted": "USD",
        "paymentAccepted": "Cash, Credit Card, Debit Card",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Vancouver",
            "addressRegion": "WA",
            "addressCountry": "US",
        },
        "openingHoursSpecification": hours,
        "areaServed": [
            {"@type": "AdministrativeArea", "name": f'{area["name"]}, {area["county"]}, Washington'}
            for area in AREAS
        ],
        "sameAs": [BUSINESS["maps"], BUSINESS["facebook"], BUSINESS["instagram"]],
        "knowsAbout": [item["name"] + " repair" for item in APPLIANCES] + LUXURY_BRAND_NAMES,
    }
    if BUSINESS["review_rating"] and BUSINESS["review_count"]:
        data["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": BUSINESS["review_rating"],
            "reviewCount": BUSINESS["review_count"],
            "bestRating": "5",
            "worstRating": "1",
        }
    return data


def schema_graph(page: dict) -> str:
    path = "/" if not page["slug"] else f'/{page["slug"]}'
    url = ORIGIN + path
    items = []
    for index, (name, href) in enumerate(page["crumbs"], start=1):
        items.append({
            "@type": "ListItem",
            "position": index,
            "name": name,
            "item": ORIGIN + (href or path),
        })
    webpage = {
        "@type": page.get("page_type", "WebPage"),
        "@id": url + "#webpage",
        "url": url,
        "name": page["h1"],
        "description": page["description"],
        "inLanguage": "en-US",
        "isPartOf": {"@id": ORIGIN + "/#website"},
        "about": {"@id": ORIGIN + "/#business"},
        "dateModified": UPDATED,
        "primaryImageOfPage": ORIGIN + page.get("image", "/images/opt/IMG_1667_8a87f9dd-1600.jpg"),
    }
    graph = [
        {
            "@type": "WebSite",
            "@id": ORIGIN + "/#website",
            "name": BUSINESS["name"],
            "url": ORIGIN + "/",
            "publisher": {"@id": ORIGIN + "/#business"},
            "inLanguage": "en-US",
        },
        webpage,
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": items},
    ]
    if page["slug"] == "":
        graph.append(local_business())
        graph.append({
            "@type": "Organization",
            "@id": ORIGIN + "/#organization",
            "name": BUSINESS["name"],
            "url": ORIGIN + "/",
            "logo": ORIGIN + BUSINESS["logo"],
            "telephone": TEL,
            "email": BUSINESS["email"],
            "sameAs": [BUSINESS["maps"], BUSINESS["facebook"], BUSINESS["instagram"]],
        })
    graph.extend(page.get("schema_extra") or [])
    if page.get("faqs"):
        graph.append({
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in page["faqs"]
            ],
        })
    payload = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'<script type="application/ld+json">{payload}</script>'


def shell(page: dict) -> str:
    path = page.get("canonical_path") or ("/" if not page["slug"] else "/" + page["slug"])
    canonical = ORIGIN + "/" if path == "/" else ORIGIN + path
    robots = "index,follow,max-image-preview:large" if page["index"] else "noindex,nofollow"
    booking = "" if page.get("skip_booking_script") else '<script defer src="/assets/usfix-booking-modal.js?v=3"></script>'
    css_path = ROOT / "src" / "static" / "site.css"
    version = str(int(css_path.stat().st_mtime)) if css_path.exists() else "1"
    image = ORIGIN + page.get("image", "/images/opt/IMG_1667_8a87f9dd-1600.jpg")
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page["title"])}</title>
  <meta name="description" content="{esc(page["description"])}">
  <meta name="robots" content="{robots}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:type" content="{esc(page.get("og_type", "website"))}">
  <meta property="og:site_name" content="USFix Appliance Repair">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{esc(page["title"])}">
  <meta property="og:description" content="{esc(page["description"])}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(image)}">
  <meta property="og:image:alt" content="{esc(page["h1"])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(page["title"])}">
  <meta name="twitter:description" content="{esc(page["description"])}">
  <meta name="twitter:image" content="{esc(image)}">
  <meta name="geo.region" content="US-WA">
  <meta name="geo.placename" content="Vancouver">
  <link rel="icon" href="/favicon.ico">
  <link rel="icon" type="image/png" href="/favicon-32.png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="alternate" type="text/markdown" title="Markdown version" href="{esc(path if path != "/" else "/")}?format=markdown">
  <link rel="alternate" type="application/json" title="Machine-readable business profile" href="/.well-known/usfix.json">
  <link rel="sitemap" type="application/xml" title="Sitemap" href="/sitemap.xml">
  <link rel="stylesheet" href="/assets/site.css?v={version}">
  {schema_graph(page)}
  <script async src="https://www.googletagmanager.com/gtag/js?id={esc(BUSINESS["ga4"])}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{esc(BUSINESS["ga4"])}', {{allow_google_signals: false, allow_ad_personalization_signals: false}});
  </script>
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  {nav()}
  <main id="content">
    {linkify_phones(page["body"])}
  </main>
  {footer()}
  <script defer src="/assets/site.js?v={version}"></script>
  {booking}
</body>
</html>'''


def to_markdown(page: dict) -> str:
    text = re.sub(r"<script[\s\S]*?</script>", " ", page["body"])
    text = re.sub(r"<h1[^>]*>", "\n# ", text)
    text = re.sub(r"<h2[^>]*>", "\n## ", text)
    text = re.sub(r"<h3[^>]*>", "\n### ", text)
    text = re.sub(r"</(h1|h2|h3|p|li|div|section|article|blockquote)>", "\n", text)
    text = re.sub(r"<li[^>]*>", "\n- ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    path = "/" if not page["slug"] else "/" + page["slug"]
    return (
        f"# {page['h1']}\n\n"
        f"Source: {ORIGIN}{path}\n"
        f"Business: {BUSINESS['name']} · {PHONE} · {FEE_TAGLINE}\n"
        f"Updated: {UPDATED}\n\n"
        f"{text.strip()}\n"
    )


def page(slug, title, description, h1, body, faqs=None, kind="page", index=True, crumbs=None,
         schema_extra=None, image=None, skip_booking_script=False, og_type="website",
         page_type="WebPage", draft=False, canonical_path=None):
    if crumbs is None:
        crumbs = [("Home", "/"), (h1, None)] if slug else [("Home", None)]
    return {
        "slug": slug,
        "title": title,
        "description": description,
        "h1": h1,
        "body": body,
        "faqs": faqs or [],
        "kind": kind,
        "index": index and not draft,
        "crumbs": crumbs,
        "schema_extra": schema_extra or [],
        "image": image or "/images/opt/IMG_1667_8a87f9dd-1600.jpg",
        "skip_booking_script": skip_booking_script,
        "og_type": og_type,
        "page_type": page_type,
        "draft": draft,
        "canonical_path": canonical_path,
    }


def service_schema(name: str, slug: str, area_name: str = "Vancouver, WA and Clark County",
                   description: str = "") -> dict:
    data = {
        "@type": "Service",
        "name": name,
        "serviceType": "Residential appliance repair",
        "url": f"{ORIGIN}/{slug}",
        "provider": {"@id": ORIGIN + "/#business"},
        "areaServed": {"@type": "Place", "name": area_name},
        "offers": {
            "@type": "Offer",
            "name": "Residential appliance diagnostic visit",
            "price": str(FEE),
            "priceCurrency": "USD",
            "description": FEE_TAGLINE + ". Not the total repair price.",
            "url": ORIGIN + "/pricing",
        },
    }
    if description:
        data["description"] = description
    return data


# ---------------------------------------------------------------------------
# Homepage
# ---------------------------------------------------------------------------

def home_page() -> dict:
    faqs = [
        ("How much does appliance repair cost in Vancouver, WA?",
         "It depends on the appliance, the failed component, and parts. Published planning ranges run $225–$475+ for washers, $225–$375+ for dryers and dishwashers, $275–$425+ for ovens, stoves, ranges, and cooktops, and $275–$1,500+ for refrigerators. Your exact price is confirmed after diagnosis."),
        ("What is the diagnostic fee?",
         f"{FEE_TAGLINE}. The flat ${FEE} fee covers the service call, on-site testing, and upfront repair estimate for every supported residential appliance, from everyday household brands to high-end lines. It is not the total repair price."),
        ("Do you offer same-day appliance repair?",
         BUSINESS["availability"] + " Call or book online and we confirm your arrival window."),
        ("Which appliances and brands do you repair?",
         "Residential refrigerators, freezers, washers, dryers, dishwashers, ovens, ranges, stoves, and cooktops. The brand directory includes Whirlpool, Maytag, GE Appliances, Samsung, LG, Bosch, Speed Queen, Sub-Zero, Wolf, Miele, and Liebherr, plus the other confirmed names on the brands page. We do not advertise commercial, microwave, or range hood repair."),
        ("Do you repair high-end appliances?",
         "Yes. High-end refrigerator, cooking, and laundry repair is scheduled alongside everyday brands, at the same flat $99 diagnostic fee applied toward an approved repair. USFix is independent and does not claim manufacturer authorization."),
        ("Which areas do you serve?",
         "Vancouver, Camas, Washougal, Battle Ground, Ridgefield, La Center, Hazel Dell, Salmon Creek, and Orchards in Clark County, plus additional nearby communities. Visits are scheduled in your home. There is no second office."),
        ("Do you warranty the repair?", BUSINESS["warranty"]),
    ]
    post_cards = "".join(
        f'<a class="post-card" href="/blog/{esc(post["slug"])}">'
        f'<div class="post-card-media">{picture(post["image"], post["alt"], sizes="(max-width: 900px) 100vw, 420px")}</div>'
        f'<div class="post-card-body"><p class="eyebrow">{esc(post["category"])}</p><h3>{esc(post["title"])}</h3>'
        f'<p class="small">Published {esc(post["date"])} · {esc(post["read_time"])}</p></div></a>'
        for post in ARTICLES[:3]
    )
    area_cards = "".join(
        f'<a class="area-card" href="/{esc(area["slug"])}"><strong>{esc(area["name"])}, WA</strong>'
        f'<span class="small">{esc(area["county"])}</span></a>'
        for area in AREAS
        if area["slug"] and area["primary"]
    )
    luxury_cards = "".join(
        f'<a class="luxury-card" href="/{esc(brand["slug"])}">'
        f'<div class="luxury-card-media">{picture(brand["image"], brand["alt"], sizes="(max-width: 900px) 100vw, 460px")}</div>'
        f'<div class="luxury-card-body"><span class="luxury-tag">{esc(brand["name"])}</span>'
        f'<h3>{esc(brand["tagline"].split(".")[0])}</h3><p>{esc(brand["summary"][:170])}…</p>'
        f'<span class="card-link-cue">Explore {esc(brand["name"])} repair {icon("arrow")}</span></div></a>'
        for brand in LUXURY_BRANDS[:6]
    )
    tab_buttons = []
    tab_panels = []
    for index, item in enumerate(APPLIANCES[:4]):
        active = " is-active" if index == 0 else ""
        selected = "true" if index == 0 else "false"
        tab_buttons.append(
            f'<button class="tab-btn{active}" type="button" role="tab" data-tab-btn="{esc(item["key"])}" '
            f'aria-selected="{selected}"><span class="tab-icon">{icon("tools")}</span><span>'
            f'<span class="tab-title">{esc(item["nav"])}</span>'
            f'<span class="tab-desc">{esc(item["card"])}</span></span></button>'
        )
        hidden = "" if index == 0 else " hidden"
        tab_panels.append(
            f'<div class="tab-panel{active}" role="tabpanel" data-tab-panel="{esc(item["key"])}"{hidden}>'
            f'{picture(item["secondary_image"], item["secondary_alt"], sizes="(max-width: 900px) 100vw, 640px")}</div>'
        )
    range_rows = "".join(
        f"<li><span>{esc(label)}</span><strong>{esc(value)}</strong></li>"
        for label, value in [
            ("Refrigerator repair", "$275–$1,500+"),
            ("Washer repair", "$225–$475+"),
            ("Dryer repair", "$225–$375+"),
            ("Dishwasher repair", "$225–$375+"),
            ("Oven, range, stove, cooktop", "$275–$425+"),
        ]
    )

    body = f'''<section class="hero">
      <div class="wrap hero-grid">
        <div>
          <span class="hero-badge">{icon("pin")} Vancouver, WA · Clark County</span>
          <h1>Professional Appliance Repair in <span class="accent-text">Vancouver, WA</span> &amp; Clark County</h1>
          <p class="lede">USFix Appliance Repair is a locally owned company providing professional in-home appliance repair throughout Vancouver, WA, and Clark County. We repair refrigerators, freezers, washers, dryers, dishwashers, ovens, ranges, stoves, and cooktops — from everyday household brands to high-end appliances.</p>
          <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
          <div class="actions">{book_link("Book Online")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
          <p class="small" style="margin-top:0.9rem">{esc(BUSINESS["availability"])}</p>
          {compact_review_strip()}
        </div>
        <div class="hero-media">
          <div class="hero-photo">{picture("usfix-lg-fridge-kitchen", "LG French-door refrigerator in a residential kitchen", eager=True, sizes="(max-width: 900px) 100vw, 680px")}</div>
          <div class="hero-float">
            <div class="hero-stat"><strong>${FEE} Diagnostic Fee</strong><span>Applied toward approved repairs.</span></div>
            <div class="hero-stat"><strong>Licensed, Insured &amp; Bonded</strong><span>Professional appliance repair you can trust.</span></div>
            <div class="hero-stat"><strong>Major &amp; High-End Brands</strong><span>From everyday appliances to premium models.</span></div>
            <div class="hero-stat"><strong>Fast Local Service</strong><span>Serving Vancouver and surrounding Clark County communities.</span></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-surface" aria-labelledby="services-title">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow"><span class="eyebrow-dot"></span> Appliance repair services</p>
          <h2 id="services-title">Expert repair for every major appliance in your home</h2>
          <p class="lede">Each service page explains common symptoms, supported brands, and how our flat ${FEE} diagnostic visit works. We repair residential appliances only.</p>
        </div>
        {service_cards()}
      </div>
    </section>

    {brand_marquee()}

    <section class="section section-alt" aria-labelledby="why-title">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow"><span class="eyebrow-dot"></span> Why choose USFix</p>
          <h2 id="why-title">A clear diagnosis and an honest price before any repair</h2>
          <p class="lede">Homeowners across Clark County choose a local company that explains the fault, protects their kitchen, and never surprises them on the invoice.</p>
        </div>
        {why_cards()}
      </div>
    </section>

    <section class="section" aria-labelledby="showcase-title">
      <div class="wrap">
        <div class="tabs-shell" data-tabs>
          <div class="tabs-bg" aria-hidden="true"></div>
          <div class="tabs-grid">
            <div>
              <p class="eyebrow"><span class="eyebrow-dot"></span> Real repair work</p>
              <h2 id="showcase-title">Diagnostics performed in Clark County homes</h2>
              <p class="lede">Every photo on this site comes from actual residential service visits — real appliances, real diagnostics, and real repairs.</p>
              <div class="tab-list" role="tablist">{"".join(tab_buttons)}</div>
            </div>
            <div>{"".join(tab_panels)}</div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-surface" aria-labelledby="process-title">
      <div class="wrap">
        <div class="section-head center">
          <p class="eyebrow"><span class="eyebrow-dot"></span> How it works</p>
          <h2 id="process-title">A simple, professional repair process</h2>
        </div>
        {process_steps()}
      </div>
    </section>

    <section class="section luxury-band" aria-labelledby="luxury-title">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow"><span class="eyebrow-dot"></span> High-end appliances</p>
          <h2 id="luxury-title">Premium appliances, repaired with the same flat fee</h2>
          <p class="lede">Sub-Zero, Wolf, Viking, Thermador, GE Monogram, JennAir, Miele, and the other high-end names we service use the same ${FEE} diagnostic visit as a household refrigerator or washer. We do not claim manufacturer authorization.</p>
        </div>
        <div class="luxury-grid">{luxury_cards}</div>
        <div class="actions"><a class="btn btn-light" href="/high-end-appliance-repair">Explore high-end appliances</a>{book_link("Book a diagnostic visit", "btn btn-ghost")}</div>
      </div>
    </section>

    <section class="section" aria-labelledby="areas-title">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow"><span class="eyebrow-dot"></span> Where we serve</p>
          <h2 id="areas-title">Appliance repair across Clark County</h2>
          <p class="lede">Appointments are in your home across Vancouver and Clark County. There is no second office.</p>
        </div>
        <div class="grid-4">{area_cards}</div>
        <div class="actions"><a class="btn btn-line" href="/service-areas">See every community we serve</a></div>
      </div>
    </section>

    <section class="section section-alt" aria-labelledby="price-title">
      <div class="wrap">
        <div class="section-head center">
          <p class="eyebrow"><span class="eyebrow-dot"></span> Transparent pricing</p>
          <h2 id="price-title">Know the diagnostic fee before we arrive</h2>
          <p class="lede">Planning ranges help you budget. Your exact repair price is always confirmed after the on-site diagnosis — never guessed over the phone.</p>
        </div>
        <div class="pricing-pair">
          <article class="price-card-featured">
            <div>
              <span class="price-badge">Most popular</span>
              <h3>Diagnostic visit</h3>
              <p>On-site inspection, testing, and an upfront repair estimate for any supported residential appliance.</p>
              <div class="price-figure"><span class="amount">${FEE}</span><span class="unit">flat fee</span></div>
              <ul class="check-list">
                <li>{icon("check")} Applied toward your approved repair</li>
                <li>{icon("check")} Same fee for luxury &amp; standard brands</li>
                <li>{icon("check")} Not the total repair price</li>
                <li>{icon("check")} No charge to decline the repair</li>
              </ul>
            </div>
            {book_link("Book a diagnostic visit", "btn btn-light")}
          </article>
          <article class="price-card-dark">
            <div>
              <h3>Typical repair ranges</h3>
              <p>Informational planning figures for completed repairs after diagnosis. Premium brand parts are quoted individually.</p>
              <ul class="range-list">{range_rows}</ul>
            </div>
            <div class="actions"><a class="btn btn-ghost" href="/pricing">Full pricing details</a><a class="btn btn-ghost" href="/appliance-repair-cost-estimator">Cost estimator</a></div>
          </article>
        </div>
      </div>
    </section>

    {reviews_section()}
    {faq_html(faqs)}

    <section class="section" aria-labelledby="journal-title">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow"><span class="eyebrow-dot"></span> Repair guides</p>
          <h2 id="journal-title">Advice for homeowners ready to call a professional</h2>
          <p class="lede">Practical guidance on repair costs, repair-versus-replacement decisions, and luxury appliance service — written for people hiring a technician, not attempting DIY repairs.</p>
        </div>
        <div class="grid-3">{post_cards}</div>
        <div class="actions"><a class="btn btn-line" href="/blog">Read all repair guides</a></div>
      </div>
    </section>

    {cta_band("Schedule your diagnostic visit today", "Call or book online in under a minute. Your appointment is confirmed by USFix or Housecall Pro — and the flat $99 diagnostic fee is applied toward your approved repair.")}'''

    return page(
        "",
        "Professional Appliance Repair in Vancouver, WA & Clark County | USFix",
        "Locally owned in-home appliance repair in Vancouver, WA and Clark County. Refrigerators, laundry, dishwashers, and cooking appliances, from everyday brands to high-end models. Flat $99 diagnostic fee. Call (360) 836-0409.",
        "Professional Appliance Repair in Vancouver, WA & Clark County",
        body,
        faqs,
        kind="home",
        image="/images/opt/usfix-lg-fridge-kitchen-1600.jpg",
    )


# ---------------------------------------------------------------------------
# Appliance service pages + local combinations
# ---------------------------------------------------------------------------

APPLIANCE_DEPTH = {
    "refrigerator": {
        "call": "Call when the fresh-food section is warm, the freezer is buried in frost, water is pooling under the crispers, or the ice maker has stopped. Those symptoms get worse if the doors keep opening while you wait, so schedule the visit and leave the doors closed.",
        "replace": "A repair is usually the better first step when the cabinet, gaskets, and installation are still sound. Replacement makes more sense when the sealed system has failed on an older freestanding model and the quote is close to a new refrigerator. Built-in cabinets are a different decision because the surrounding millwork often costs more than the repair.",
    },
    "freezer": {
        "call": "Call when a chest or upright freezer is warm, running constantly, or coated in snow, or when food is softening. Do not keep opening the lid while you wait.",
        "replace": "Standalone freezers are often worth repairing when the cabinet is solid and the fault is a fan, a control, or a defrost part. If the quote approaches the price of a new freezer of the same size, we will say so before you approve the work.",
    },
    "washer": {
        "call": "Call when the washer will not drain, will not spin, leaks from the door or the pump, or stops with an error and a tub full of water. A burning smell or a grinding noise during spin should be scheduled promptly.",
        "replace": "A pump, lock, or belt is often a straightforward repair. A failed tub bearing or a transmission on an older machine can cost enough that replacement is the clearer choice. You get that comparison after the diagnosis, not from a guess over the phone.",
    },
    "dryer": {
        "call": "Call when the dryer runs without heat, takes more than one cycle, squeals, or smells hot. Stop using it if you smell burning, and do not keep running a no-heat dryer in the hope it will clear.",
        "replace": "Heat, roller, and belt faults are common repairs. A dryer that also has a damaged cabinet or a repeated vent fire risk is a replacement conversation. The vent itself is checked during the visit so a clog is not sold as a heating part.",
    },
    "dishwasher": {
        "call": "Call when water stands in the tub, dishes come out dirty, the door leaks onto the floor, or the machine stops mid-cycle. A leak under the kickplate should be scheduled before it reaches the hardwood.",
        "replace": "Pumps, latches, and heaters are typical repairs on a dishwasher that still fits the cabinet. Replacement is more reasonable when the tub is rusted or the quote is close to a new model of the same size. Quiet European models are not automatically disposable.",
    },
    "oven": {
        "call": "Call when a wall oven will not preheat, bakes far off the set temperature, or shuts down with an error. Uneven bake after a normal preheat is also a diagnostic visit, not a pan problem.",
        "replace": "A sensor, igniter, or element is often enough. A double wall oven that also has a failed control and a damaged door may be closer to replacement, especially if the cabinet opening limits the models that fit. We measure the job before recommending either path.",
    },
    "range": {
        "call": "Call when a burner will not light, the oven will not heat, or a gas range smells like gas. If you smell gas, leave the house and call your gas utility before you call us.",
        "replace": "A single igniter, element, or switch is a repair. A range with several failed systems, a cracked cooktop, and an obsolete control is often a replacement. Dual-fuel and pro-style ranges are quoted individually because the parts are not priced like a basic freestanding stove.",
    },
    "stove": {
        "call": "Call when a freestanding stove has a cold burner, a spark that will not stop, or an oven that will not hold temperature. A gas odor means leave and call the gas utility first.",
        "replace": "Stoves with one failed burner or igniter are usually repaired. If the oven and the cooktop have both failed and the cabinet is worn out, replacement can cost less than stacking repairs. The diagnosis separates those cases.",
    },
    "cooktop": {
        "call": "Call when one or more burners stay cold, a gas burner lights late, or an induction zone rejects cookware that used to work. Do not keep a clicking spark module running.",
        "replace": "A switch, element, or spark module is a common repair. A cracked glass top or a failed power board on an older induction cooktop can make replacement the practical choice, especially if the counter cutout limits the replacements that fit.",
    },
}


def brand_pill_links(item: dict) -> str:
    pills = []
    for brand in MAJOR_BRANDS:
        if item["key"] in brand["appliances"]:
            pills.append(
                f'<a class="pill" href="/{esc(major_appliance_slug(brand, item["key"]))}">{esc(brand["name"])}</a>'
            )
    for brand in LUXURY_BRANDS:
        match = next((category for category in brand["categories"] if category["key"] == item["key"]), None)
        if match:
            pills.append(f'<a class="pill" href="/{esc(match["slug"])}">{esc(brand["name"])}</a>')
        elif item["key"] in {category["key"].split()[0] for category in brand["categories"]}:
            pills.append(f'<a class="pill" href="/{esc(brand["slug"])}">{esc(brand["name"])}</a>')
    if not pills:
        pills = [f'<span class="pill">{esc(name)}</span>' for name in item["brands"]]
    return "".join(pills)


def appliance_sections(item: dict, area: dict | None = None, lead: str | None = None, headline: str | None = None) -> str:
    place = area["name"] if area else "Vancouver"
    county = area["county"] if area else "Clark County"
    h1 = headline or f'{item["name"]} Repair in {place}, WA'
    intro = f"<p>{esc(lead)}</p>" if lead else paragraphs(item["intro"])
    crumbs = ""
    if area and area["key"] != "vancouver":
        crumbs = crumb_html([("Home", "/"), (item["nav"], "/" + item["slug"]), (place, None)])

    local = ""
    if area and area["key"] != "vancouver":
        local = (
            f'<section class="section section-alt"><div class="wrap split">'
            f'<div class="prose"><h2>{esc(item["name"])} repair in {esc(place)}, WA</h2>'
            f'<p>{esc(area["summary"])}</p><p>{esc(area["housing"])}</p>'
            f'<p>{esc(area["detail"])}</p></div>'
            f'<div class="photo-frame">{picture(area["image"], area["alt"])}'
            f'<p class="photo-caption">Residential service scheduled throughout {esc(place)}, {esc(county)}.</p></div>'
            f'</div></section>'
        )

    symptoms = "".join(
        f'<div class="symptom-item"><span class="symptom-dot"></span>{esc(entry)}</div>' for entry in item["symptoms"]
    )
    types = "".join(f"<li>{esc(entry)}</li>" for entry in item["types"])
    brand_pills = brand_pill_links(item)
    price_sentence = (
        f"Typical {item['name'].lower()} repairs fall in the {item['price']} planning range."
        if item["price"] and "Quoted" not in item["price"]
        else "Your exact repair price is confirmed on site after diagnosis."
    )

    area_links = []
    for other in primary_areas():
        if other["key"] == "vancouver":
            continue
        slug = combo_slug(item, other)
        if slug in INDEXED_COMBOS:
            area_links.append((f'{item["name"]} repair in {other["name"]}', "/" + slug))
    area_links.append(("All service areas", "/service-areas"))

    return f'''<section class="page-hero">
      <div class="wrap split">
        <div>
          {crumbs}
          <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(place)}, {esc(county)}</p>
          <h1>{esc(h1)}</h1>
          {intro}
          <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
          <div class="actions">{book_link("Book " + item["name"] + " Repair")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
          <p class="small" style="margin-top:0.9rem">{esc(BUSINESS["availability"])}</p>
          {compact_review_strip()}
        </div>
        <div class="photo-frame">{picture(item["image"], item["alt"], eager=True, sizes="(max-width: 900px) 100vw, 680px")}</div>
      </div>
    </section>
    <section class="section section-surface">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow"><span class="eyebrow-dot"></span> Common problems</p>
          <h2>Symptoms we diagnose on {esc(item["name"].lower())}s</h2>
        </div>
        <div class="symptom-grid">{symptoms}</div>
      </div>
    </section>
    {local}
    <section class="section">
      <div class="wrap split">
        <div class="prose">
          <h2>How {esc(item["name"].lower())} repair works</h2>
          {paragraphs(item["situations"])}
          <h2>When to call for {esc(item["name"].lower())} repair</h2>
          <p>{esc(APPLIANCE_DEPTH[item["key"]]["call"])}</p>
          <h2>Repair or replace</h2>
          <p>{esc(APPLIANCE_DEPTH[item["key"]]["replace"])}</p>
          <h2>Appliances covered</h2>
          <ul>{types}</ul>
        </div>
        <div class="photo-frame">{picture(item["secondary_image"], item["secondary_alt"])}
          <p class="photo-caption">{esc(item["secondary_alt"])}</p>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap prose">
        <h2>Brands we repair</h2>
        <p>We service these residential {esc(item["name"].lower())} brands throughout {esc(place)} and Clark County. If your brand is not listed, call and we will confirm whether it can be scheduled.</p>
        <div class="pill-list">{brand_pills}</div>
        <h2>Pricing</h2>
        <div class="callout"><strong>{esc(FEE_TAGLINE)}.</strong> The ${FEE} fee covers the service call, testing, and upfront estimate — it is not the total repair price. {esc(price_sentence)} {esc(BUSINESS["warranty"])}</div>
        <h2>{esc(item["name"])} repair near {esc(place)}</h2>
        {related_links(area_links)}
      </div>
    </section>'''


def appliance_pages() -> list[dict]:
    pages = []
    for item in APPLIANCES:
        h1 = f'{item["name"]} Repair in Vancouver, WA'
        if item["key"] == "range":
            h1 = "Stove and Range Repair in Vancouver, WA"
        body = (
            appliance_sections(item, headline=h1)
            + reviews_section(service_key=item["key"], area_key="vancouver")
            + faq_html(item["faqs"])
            + cta_band(
                f'Book {item["name"].lower()} repair in Vancouver',
                "Tell us the brand and what the appliance is doing. Our office confirms your appointment and arrival window.",
            )
        )
        title = f"{h1} | USFix Appliance Repair"
        description = (
            f'{item["card"]} USFix diagnoses residential {item["name"].lower()}s in Vancouver and Clark County. '
            f'Flat ${FEE} diagnostic fee applied toward approved repairs. Call {PHONE}.'
        )
        if item["key"] == "range":
            title = "Stove and Range Repair in Vancouver, WA | USFix"
            description = (
                "Gas and electric stove and range repair in Vancouver and Clark County, including Wolf, Viking, "
                f"Thermador, GE Monogram, and Jenn-Air. Flat ${FEE} diagnostic fee. Call {PHONE}."
            )
        pages.append(page(
            item["slug"], title, description, h1, body, item["faqs"], kind="service",
            crumbs=[("Home", "/"), ("Services", "/#services-title"), (item["nav"], None)],
            schema_extra=[service_schema(h1, item["slug"], description=item["card"])],
            image=f"/images/opt/{item['image']}-1600.jpg",
        ))
    return pages


def city_pages() -> list[dict]:
    pages = []
    for area in AREAS:
        if not area["slug"]:
            continue
        faqs = [
            (f'Do you offer same-day appliance repair in {area["name"]}?',
             f'Same-day or next-day appointments may be available in {area["name"]}, depending on the route, address, and appliance. We confirm the arrival window when the appointment is booked.'),
            (f'What does appliance diagnosis cost in {area["name"]}?',
             f'Our diagnostic fee is a flat ${FEE} for every supported residential appliance, including luxury brands, and it is applied toward your approved repair.'),
            (f'Do you have a storefront in {area["name"]}?',
             f'There is no storefront in {area["name"]}. USFix Appliance Repair schedules in-home visits for Vancouver, WA and Clark County. We are not a walk-in parts counter.'),
            (f'Which appliances do you repair in {area["name"]}?',
             "Residential refrigerators, freezers, washers, dryers, dishwashers, ovens, ranges, stoves, and cooktops, for everyday household brands and high-end appliances."),
        ]
        body = f'''<section class="page-hero">
          <div class="wrap split">
            <div>
              {crumb_html([("Home", "/"), ("Service areas", "/service-areas"), (area["name"], None)])}
              <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(area["county"])}, Washington</p>
              <h1>Appliance Repair in {esc(area["name"])}, WA</h1>
              <p class="lede">{esc(area["summary"])}</p>
              <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
              <div class="actions">{book_link("Book Service in " + area["name"])}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
              {compact_review_strip()}
            </div>
            <div class="photo-frame">{picture(area["image"], area["alt"], eager=True)}</div>
          </div>
        </section>
        <section class="section section-surface"><div class="wrap">
          <div class="section-head">
            <h2>Appliance Repair Services in {esc(area["name"])}</h2>
            <p class="lede">Choose the appliance. Where a {esc(area["name"])} page exists, the card opens it. Otherwise it opens the main service page. The diagnostic fee is ${FEE} in every community.</p>
          </div>
          {area_service_cards(area)}
          <div class="prose" style="margin-top:1.5rem"><p>{esc(area["detail"])}</p><p>{esc(area["housing"])}</p></div>
        </div></section>
        <section class="section"><div class="wrap">
          <div class="section-head"><h2>Major Appliance Brands We Repair</h2>
          <p class="lede">Household brands scheduled in {esc(area["name"])}. Each card opens that brand’s repair page.</p></div>
          {city_brand_cards(area, high_end=False)}
        </div></section>
        <section class="section section-alt"><div class="wrap">
          <div class="section-head"><h2>High-End Appliance Repair</h2>
          <p class="lede">Premium brands use the same flat ${FEE} diagnostic fee. Open a brand for the appliances we actually service.</p></div>
          {city_brand_cards(area, high_end=True)}
          <div class="actions"><a class="btn btn-line" href="/brands-we-service">View All Brands We Service →</a></div>
        </div></section>
        <section class="section section-alt"><div class="wrap prose">
          <h2>Pricing in {esc(area["name"])}</h2>
          <p>There is no separate {esc(area["name"])} price list and no travel surcharge. The same flat ${FEE} diagnostic fee and published planning ranges apply everywhere we serve.</p>
          {price_table()}
        </div></section>'''
        pages.append(page(
            area["slug"],
            f'Appliance Repair in {area["name"]}, WA | USFix',
            f'Residential appliance repair in {area["name"]}, {area["county"]}. Refrigerators, laundry, dishwashers, cooking appliances, and luxury brands. Flat ${FEE} diagnostic fee. Call {PHONE}.',
            f'Appliance Repair in {area["name"]}, WA',
            body + reviews_section(area_key=area["key"]) + faq_html(faqs) + cta_band(
                f'Book appliance repair in {area["name"]}',
                "Share your address and appliance details so we can confirm the route and arrival window.",
            ),
            faqs, kind="city",
            crumbs=[("Home", "/"), ("Service areas", "/service-areas"), (area["name"], None)],
            schema_extra=[service_schema(f'Appliance repair in {area["name"]}, WA', area["slug"], f'{area["name"]}, {area["county"]}')],
            image=f'/images/opt/{area["image"]}-1600.jpg',
        ))
    return pages


def combo_pages() -> list[dict]:
    pages = []
    for item in APPLIANCES:
        for area in AREAS:
            if area["key"] == "vancouver":
                continue
            slug = combo_slug(item, area)
            if slug not in INDEXED_COMBOS:
                pages.append(draft_combo(item, area, slug))
                continue
            lead = INDEXED_COMBOS[slug]
            if len(lead) < 400:
                raise SystemExit(f"Indexed combo lead too short ({len(lead)}): {slug}")
            faqs = [
                (f'How do I book {item["name"].lower()} repair in {area["name"]}?',
                 f'Call {PHONE} or use Book Online. Tell us you are in {area["name"]} and describe the {item["name"].lower()}. Our office confirms the appointment and arrival window.'),
                *item["faqs"][:2],
                (f'What is the diagnostic fee in {area["name"]}?',
                 f'Our diagnostic fee is a flat ${FEE} for every supported residential {item["name"].lower()}, including luxury brands, and it is applied toward your approved repair.'),
            ]
            h1 = f'{item["name"]} Repair in {area["name"]}, WA'
            body = (
                appliance_sections(item, area, lead, h1)
                + reviews_section(service_key=item["key"], area_key=area["key"])
                + faq_html(faqs)
                + cta_band(h1, BUSINESS["availability"])
            )
            pages.append(page(
                slug,
                f'{h1} | USFix Appliance Repair',
                f'{item["name"]} repair for homes in {area["name"]}, {area["county"]}. On-site diagnosis from the USFix shop in Vancouver. Flat ${FEE} diagnostic fee applied toward approved repairs. Call {PHONE}.',
                h1, body, faqs, kind="combo",
                crumbs=[("Home", "/"), (item["nav"], "/" + item["slug"]), (area["name"], "/" + area["slug"]), (h1, None)],
                schema_extra=[service_schema(h1, slug, f'{area["name"]}, {area["county"]}', item["card"])],
                image=f'/images/opt/{item["image"]}-1600.jpg',
            ))
    return pages


def draft_combo(item: dict, area: dict, slug: str) -> dict:
    h1 = f'{item["name"]} repair in {area["name"]}, WA'
    body = f'''<section class="page-hero"><div class="wrap prose">
      <h1>{esc(h1)}</h1>
      <p>This page is an unpublished draft. Homeowners in {esc(area["name"])} can book {esc(item["name"].lower())} repair right now from the main service page or by calling {esc(PHONE)}.</p>
      <p>{esc(area["summary"])}</p>
      <div class="actions"><a class="btn btn-line" href="/{esc(item["slug"])}">{esc(item["name"])} repair in Vancouver</a>{book_link()}</div>
    </div></section>'''
    drafted = page(
        slug, f"Draft: {h1}",
        f'Draft page for {item["name"].lower()} repair in {area["name"]}. Not for indexing.',
        h1, body, index=False, draft=True, kind="draft",
        crumbs=[("Home", "/"), (item["nav"], "/" + item["slug"]), (h1, None)],
        canonical_path="/" + item["slug"],
    )
    return drafted


# ---------------------------------------------------------------------------
# Luxury brand pages, brand + city pages, brand + appliance + city pages
# ---------------------------------------------------------------------------

def luxury_brand_pages() -> list[dict]:
    pages = []
    # High-end hub
    cards = "".join(
        f'<a class="luxury-card" href="/{esc(brand["slug"])}">'
        f'<div class="luxury-card-media">{picture(brand["image"], brand["alt"])}</div>'
        f'<div class="luxury-card-body"><span class="luxury-tag">{esc(brand["name"])}</span>'
        f'<h3>{esc(brand["tagline"].split(".")[0])}</h3><p>{esc(brand["summary"][:190])}…</p>'
        f'<span class="card-link-cue">View {esc(brand["name"])} services {icon("arrow")}</span></div></a>'
        for brand in LUXURY_BRANDS
    )
    hub_faqs = [
        ("What does luxury appliance diagnosis cost?",
         f"Our diagnostic fee is a flat ${FEE} for every supported residential appliance, including Sub-Zero, Wolf, Viking, Thermador, GE Monogram, and Jenn-Air. It is applied toward your approved repair."),
        ("Are you affiliated with these manufacturers?",
         "No. USFix Appliance Repair is an independent, locally owned repair company. We do not claim manufacturer authorization, certification, or affiliation with any brand."),
        ("Do you protect cabinetry and floors?",
         "Yes. Built-in refrigerators, wall ovens, and dishwashers are serviced using floor protection and dedicated lift equipment so custom cabinetry stays safe."),
    ]
    hub_body = f'''<section class="page-hero-dark">
      <div class="wrap split">
        <div>
          <p class="eyebrow"><span class="eyebrow-dot"></span> High-end appliances · Vancouver, WA</p>
          <h1>High-End Appliance Repair in Vancouver, WA &amp; Clark County</h1>
          <p class="lede">Built-in refrigeration, pro-style ranges, and precision wall ovens are part of the same residential service as everyday appliances. This page covers Sub-Zero, Wolf, Viking, Thermador, GE Monogram, JennAir, Miele, Fisher &amp; Paykel, Dacor, and Liebherr.</p>
          <div class="actions">{book_link("Book a Luxury Diagnostic", "btn btn-primary")}{phone_link("Call " + PHONE, "btn btn-ghost")}</div>
          {compact_review_strip(dark=True)}
        </div>
        <div class="photo-frame">{picture("IMG_1667_8a87f9dd", "Built-in Sub-Zero refrigerator and Wolf range in a Clark County kitchen", eager=True)}</div>
      </div>
    </section>
    <section class="section"><div class="wrap">
      <div class="section-head"><h2>Luxury brands we repair</h2>
      <p class="lede">Every brand below has its own repair hub, appliance-specific pages, and local city pages. All visits use our flat ${FEE} diagnostic fee, applied toward your approved repair.</p></div>
      <div class="luxury-grid">{cards}</div>
      <div class="section-head" style="margin-top:2.5rem"><h2>Additional high-end brands</h2>
      <p class="lede">Miele, Fisher &amp; Paykel, Dacor, and Liebherr each have a dedicated repair page. Manufacturer logos are not shown unless a permitted logo file is on the site.</p></div>
      {brand_cards([brand_by_slug(slug) for slug in ("miele-appliance-repair", "fisher-paykel-appliance-repair", "dacor-appliance-repair", "liebherr-appliance-repair")])}
    </div></section>
    <section class="section section-alt"><div class="wrap prose">
      <h2>What luxury service includes</h2>
      <ul>
        <li>Cabinet-safe diagnostics for built-in refrigerators, columns, and wall ovens</li>
        <li>Board-level testing of control relays, sensors, spark modules, and inverter drives</li>
        <li>Floor protection and dedicated lift equipment for heavy built-in appliances</li>
        <li>An upfront repair quote before any parts are ordered</li>
        <li>The same flat ${FEE} diagnostic fee used for standard appliances, credited toward approved repairs</li>
      </ul>
      <div class="callout">{esc(BUSINESS["warranty"])} We do not claim manufacturer authorization for any luxury brand.</div>
    </div></section>'''
    pages.append(page(
        "high-end-appliance-repair",
        "High-End Appliance Repair in Vancouver, WA | USFix",
        f"Luxury and premium appliance repair for Sub-Zero, Wolf, Viking, Thermador, GE Monogram, JennAir, Miele, Fisher & Paykel, Dacor, and Liebherr. Flat ${FEE} diagnostic fee. Call {PHONE}.",
        "High-End Appliance Repair in Vancouver, WA & Clark County",
        hub_body + reviews_section() + faq_html(hub_faqs) + cta_band(
            "Book luxury appliance service",
            "Tell us the brand and model if you have it. Our office confirms the appointment and arrival window.",
        ),
        hub_faqs, kind="brand",
        crumbs=[("Home", "/"), ("High-end appliances", None)],
        schema_extra=[service_schema("Luxury appliance repair", "high-end-appliance-repair")],
        image="/images/opt/IMG_1667_8a87f9dd-1600.jpg",
    ))

    for brand in LUXURY_BRANDS:
        pages.append(brand_hub_page(brand))
        for category in brand["categories"]:
            pages.append(brand_category_page(brand, category))
    return pages


def brand_hub_page(brand: dict) -> dict:
    category_links = [(f'{brand["name"]} {cat["name"]}', "/" + cat["slug"]) for cat in brand["categories"]]
    city_links = []
    if brand["key"] in FLAGSHIP_LUXURY_KEYS:
        city_links = [
            (f'{brand["name"]} repair in {area["name"]}', "/" + luxury_city_slug(brand["key"], area["key"]))
            for area in primary_areas() if area["key"] != "vancouver"
        ]
    faqs = [
        (f'What does {brand["name"]} diagnosis cost?',
         f'Our diagnostic fee is a flat ${FEE} for every residential {brand["name"]} appliance, applied toward your approved repair.'),
        (f'Are you affiliated with {brand["name"]}?',
         f'No. USFix Appliance Repair is an independent local company. We repair residential {brand["name"]} appliances and do not claim manufacturer authorization or certification.'),
        (f'Do you service {brand["name"]} appliances outside Vancouver?',
         "Yes. We schedule visits throughout Camas, Washougal, Battle Ground, Ridgefield, La Center, Hazel Dell, Salmon Creek, Orchards, and nearby Clark County communities."),
    ]
    body = f'''<section class="page-hero-dark">
      <div class="wrap split">
        <div>
          {crumb_html([("Home", "/"), ("Luxury repair", "/high-end-appliance-repair"), (brand["name"], None)])}
          <p class="eyebrow"><span class="eyebrow-dot"></span> Luxury residential service</p>
          <h1>{esc(brand["name"])} Appliance Repair in Vancouver, WA</h1>
          <p class="lede">{esc(brand["summary"])}</p>
          <div class="actions">{book_link("Book " + brand["name"] + " Service", "btn btn-primary")}{phone_link("Call " + PHONE, "btn btn-ghost")}</div>
          {compact_review_strip(dark=True)}
        </div>
        <div class="photo-frame">{picture(brand["image"], brand["alt"], eager=True)}</div>
      </div>
    </section>
    <section class="section"><div class="wrap split">
      <div class="prose">
        <h2>How we service {esc(brand["name"])} appliances</h2>
        {paragraphs(brand["details"])}
        <div class="callout"><strong>{esc(FEE_TAGLINE)}.</strong> {esc(BUSINESS["warranty"])}</div>
      </div>
      <div class="photo-frame">{picture(brand["secondary_image"], brand["secondary_alt"])}</div>
    </div></section>
    <section class="section section-alt"><div class="wrap prose">
      <h2>{esc(brand["name"])} appliances we repair</h2>
      {related_links(category_links)}
      {"<h2>" + esc(brand["name"]) + " repair across Clark County</h2>" + related_links(city_links) if city_links else ""}
    </div></section>'''
    return page(
        brand["slug"],
        f'{brand["name"]} Appliance Repair in Vancouver, WA | USFix',
        f'Residential {brand["name"]} repair in Vancouver and Clark County. {brand["tagline"]} Flat ${FEE} diagnostic fee applied toward approved repairs. Call {PHONE}.',
        f'{brand["name"]} Appliance Repair in Vancouver, WA',
        body + reviews_section(service_key=brand["key"]) + faq_html(faqs) + cta_band(
            f'Schedule {brand["name"]} service',
            "Share the appliance type and what it is doing. Our office confirms whether the model can be scheduled.",
        ),
        faqs, kind="brand",
        crumbs=[("Home", "/"), ("Luxury repair", "/high-end-appliance-repair"), (brand["name"], None)],
        schema_extra=[service_schema(f'{brand["name"]} appliance repair', brand["slug"], description=brand["summary"])],
        image=f'/images/opt/{brand["image"]}-1600.jpg',
    )


def brand_category_page(brand: dict, category: dict) -> dict:
    symptoms = "".join(
        f'<div class="symptom-item"><span class="symptom-dot"></span>{esc(entry)}</div>' for entry in category["symptoms"]
    )
    city_links = [
        (f'{brand["name"]} repair in {area["name"]}', "/" + luxury_city_slug(brand["key"], area["key"]))
        for area in primary_areas() if area["key"] != "vancouver" and brand["key"] in FLAGSHIP_LUXURY_KEYS
    ]
    combo_links = []
    for slug, spec in INDEXED_LUXURY_COMBOS.items():
        if spec["brand_key"] == brand["key"] and spec["category_key"] == category["key"]:
            combo_links.append((spec["h1"], "/" + slug))
    faqs = [
        (f'How much does {brand["name"]} {category["name"].lower()} cost?',
         f'Diagnosis is a flat ${FEE}, applied toward your approved repair. The exact repair price is confirmed after on-site testing — luxury parts are quoted individually before work begins.'),
        ("Do you claim manufacturer authorization?",
         "No. USFix Appliance Repair is an independent residential repair company and does not claim manufacturer authorization or certification."),
        ("Can I book online?",
         f"Yes. Book Online opens the official Housecall Pro scheduler, or call {PHONE}. Tell us the model and symptoms so we can confirm the visit."),
    ]
    body = f'''<section class="page-hero">
      <div class="wrap split">
        <div>
          {crumb_html([("Home", "/"), (brand["name"], "/" + brand["slug"]), (category["name"], None)])}
          <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(brand["name"])} · Vancouver &amp; Clark County</p>
          <h1>{esc(brand["name"])} {esc(category["name"])} in Vancouver, WA</h1>
          <p class="lede">{esc(category["lead"])}</p>
          <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
          <div class="actions">{book_link("Book " + brand["name"] + " Service")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
          {compact_review_strip()}
        </div>
        <div class="photo-frame">{picture(category["image"], category["alt"], eager=True)}</div>
      </div>
    </section>
    <section class="section section-surface"><div class="wrap">
      <div class="section-head"><h2>Common {esc(brand["name"])} {esc(category["name"].lower())} problems</h2></div>
      <div class="symptom-grid">{symptoms}</div>
    </div></section>
    <section class="section"><div class="wrap prose">
      <h2>What to expect</h2>
      <p>{esc(category["extra"])}</p>
      <div class="callout"><strong>{esc(FEE_TAGLINE)}.</strong> {esc(BUSINESS["warranty"])}</div>
      {"<h2>Local " + esc(brand["name"]) + " service</h2>" + related_links(city_links) if city_links else ""}
      {"<h2>Related local pages</h2>" + related_links(combo_links) if combo_links else ""}
      {related_links([(brand["name"] + " overview", "/" + brand["slug"]), ("Luxury appliance repair", "/high-end-appliance-repair")])}
    </div></section>'''
    h1 = f'{brand["name"]} {category["name"]} in Vancouver, WA'
    return page(
        category["slug"],
        f'{h1} | USFix Appliance Repair',
        f'{brand["name"]} {category["name"].lower()} in Vancouver and Clark County. {category["lead"][:110]} Flat ${FEE} diagnostic fee. Call {PHONE}.',
        h1, body + reviews_section(service_key=brand["key"]) + faq_html(faqs) + cta_band(
            f'Book {brand["name"]} {category["name"].lower()}',
            BUSINESS["availability"],
        ),
        faqs, kind="brand",
        crumbs=[("Home", "/"), (brand["name"], "/" + brand["slug"]), (category["name"], None)],
        schema_extra=[service_schema(h1, category["slug"], description=category["lead"])],
        image=f'/images/opt/{category["image"]}-1600.jpg',
    )


def luxury_city_pages() -> list[dict]:
    pages = []
    for brand in LUXURY_BRANDS:
        if brand["key"] not in FLAGSHIP_LUXURY_KEYS:
            continue
        for area in primary_areas():
            if area["key"] == "vancouver":
                continue
            slug = luxury_city_slug(brand["key"], area["key"])
            lead = LUXURY_CITY_INTROS[(brand["key"], area["key"])]
            if len(lead) < 300:
                raise SystemExit(f"Luxury city lead too short: {slug}")
            category_links = [(f'{brand["name"]} {cat["name"]}', "/" + cat["slug"]) for cat in brand["categories"]]
            faqs = [
                (f'How do I schedule {brand["name"]} repair in {area["name"]}?',
                 f'Call {PHONE} or book online and tell us you are in {area["name"]}. Our Vancouver office confirms the route and arrival window.'),
                (f'What is the diagnostic fee for {brand["name"]} in {area["name"]}?',
                 f'Our diagnostic fee is a flat ${FEE} for every residential {brand["name"]} appliance, applied toward your approved repair. There is no city surcharge.'),
                ("Do you claim manufacturer authorization?",
                 f'No. USFix Appliance Repair independently services residential {brand["name"]} appliances and does not claim manufacturer authorization.'),
            ]
            h1 = f'{brand["name"]} Repair in {area["name"]}, WA'
            body = f'''<section class="page-hero">
              <div class="wrap split">
                <div>
                  {crumb_html([("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], None)])}
                  <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(area["name"])}, {esc(area["county"])}</p>
                  <h1>{esc(h1)}</h1>
                  <p class="lede">{esc(lead)}</p>
                  <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
                  <div class="actions">{book_link("Book " + brand["name"] + " Service")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
                  {compact_review_strip()}
                </div>
                <div class="photo-frame">{picture(brand["image"], brand["alt"], eager=True)}</div>
              </div>
            </section>
            <section class="section section-surface"><div class="wrap split">
              <div class="prose">
                <h2>{esc(brand["name"])} service for {esc(area["name"])} homes</h2>
                <p>{esc(area["summary"])}</p>
                <p>{esc(area["housing"])}</p>
                {paragraphs(brand["details"][:2])}
              </div>
              <div class="photo-frame">{picture(brand["secondary_image"], brand["secondary_alt"])}</div>
            </div></section>
            <section class="section"><div class="wrap prose">
              <h2>{esc(brand["name"])} appliances we repair in {esc(area["name"])}</h2>
              {related_links(category_links)}
              <div class="callout"><strong>{esc(FEE_TAGLINE)}.</strong> {esc(BUSINESS["warranty"])}</div>
              {related_links([(area["name"] + " appliance repair", "/" + area["slug"]), (brand["name"] + " overview", "/" + brand["slug"]), ("Luxury repair", "/high-end-appliance-repair")])}
            </div></section>'''
            pages.append(page(
                slug,
                f'{h1} | USFix Appliance Repair',
                f'{brand["name"]} appliance repair for homes in {area["name"]}, {area["county"]}. {brand["tagline"][:90]} Flat ${FEE} diagnostic fee. Call {PHONE}.',
                h1, body + reviews_section(service_key=brand["key"], area_key=area["key"]) + faq_html(faqs) + cta_band(
                    h1, BUSINESS["availability"]),
                faqs, kind="combo",
                crumbs=[("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], "/" + area["slug"]), (h1, None)],
                schema_extra=[service_schema(h1, slug, f'{area["name"]}, {area["county"]}', brand["summary"])],
                image=f'/images/opt/{brand["image"]}-1600.jpg',
            ))
    return pages


def luxury_combo_pages() -> list[dict]:
    pages = []
    seen: set[str] = set()
    for brand in LUXURY_BRANDS:
        for category in brand["categories"]:
            for area in AREAS:
                if area["key"] == "vancouver":
                    continue
                slug = luxury_combo_slug(brand["key"], category["key"], area["key"])
                spec = INDEXED_LUXURY_COMBOS.get(slug)
                if spec is None:
                    pages.append(draft_luxury_combo(brand, category, area, slug))
                    continue
                if len(spec["lead"]) < 300:
                    raise SystemExit(f"Luxury combo lead too short: {slug}")
                seen.add(slug)
                faqs = [
                    (f'How do I book {brand["name"]} {category["name"].lower()} in {area["name"]}?',
                     f'Call {PHONE} or book online. Mention you are in {area["name"]} and describe the {brand["name"]} {category["name"].lower().replace(" repair", "")}.'),
                    (f'What is the diagnostic fee?',
                     f'Our diagnostic fee is a flat ${FEE}, applied toward your approved repair, for every residential {brand["name"]} appliance.'),
                    ("Do you claim manufacturer authorization?",
                     "No. USFix Appliance Repair is an independent local repair company."),
                ]
                body = f'''<section class="page-hero">
                  <div class="wrap split">
                    <div>
                      {crumb_html([("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], "/" + area["slug"]), (spec["h1"], None)])}
                      <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(area["name"])}, {esc(area["county"])}</p>
                      <h1>{esc(spec["h1"])}</h1>
                      <p class="lede">{esc(spec["lead"])}</p>
                      <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
                      <div class="actions">{book_link("Book " + brand["name"] + " Service")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
                      {compact_review_strip()}
                    </div>
                    <div class="photo-frame">{picture(spec["image"], spec["alt"], eager=True)}</div>
                  </div>
                </section>
                <section class="section"><div class="wrap prose">
                  <h2>Service details</h2>
                  <p>{esc(category["extra"])}</p>
                  <p>{esc(area["summary"])}</p>
                  <div class="callout"><strong>{esc(FEE_TAGLINE)}.</strong> {esc(BUSINESS["warranty"])}</div>
                  {related_links([
                      (brand["name"] + " overview", "/" + brand["slug"]),
                      (category["name"], "/" + category["slug"]),
                      (area["name"], "/" + area["slug"]),
                      (brand["name"] + " in " + area["name"], "/" + luxury_city_slug(brand["key"], area["key"])),
                  ])}
                </div></section>'''
                pages.append(page(
                    slug, f'{spec["h1"]} | USFix Appliance Repair',
                    f'{spec["h1"]}. Scheduled as an in-home visit. Flat ${FEE} diagnostic fee applied toward approved repairs. Call {PHONE}.',
                    spec["h1"], body + reviews_section(service_key=brand["key"], area_key=area["key"]) + faq_html(faqs) + cta_band(
                        spec["h1"], BUSINESS["availability"]),
                    faqs, kind="combo",
                    crumbs=[("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], "/" + area["slug"]), (spec["h1"], None)],
                    schema_extra=[service_schema(spec["h1"], slug, f'{area["name"]}, {area["county"]}', spec["lead"])],
                    image=f'/images/opt/{spec["image"]}-1600.jpg',
                ))
    missing = set(INDEXED_LUXURY_COMBOS) - seen
    if missing:
        raise SystemExit("Indexed luxury combos not generated: " + ", ".join(sorted(missing)))
    return pages


def draft_luxury_combo(brand: dict, category: dict, area: dict, slug: str) -> dict:
    h1 = f'{brand["name"]} {category["name"].lower()} in {area["name"]}, WA'
    body = f'''<section class="page-hero"><div class="wrap prose">
      <h1>{esc(h1)}</h1>
      <p>This page is an unpublished draft while its local introduction is being developed. {esc(area["name"])} homeowners can book {esc(brand["name"])} {esc(category["name"].lower())} today from the main service page or by calling {esc(PHONE)}.</p>
      <div class="actions"><a class="btn btn-line" href="/{esc(category["slug"])}">Main {esc(brand["name"])} page</a>{book_link()}</div>
    </div></section>'''
    return page(
        slug, f"Draft: {h1}", f"Draft page for {h1}. Not for indexing.", h1, body,
        index=False, draft=True, kind="draft",
        crumbs=[("Home", "/"), (brand["name"], "/" + brand["slug"]), (h1, None)],
        canonical_path="/" + category["slug"],
    )


# ---------------------------------------------------------------------------
# Informational pages
# ---------------------------------------------------------------------------

def info_pages() -> list[dict]:
    pages = []
    about = f'''<section class="page-hero"><div class="wrap split">
      <div>
        {crumb_html([("Home", "/"), ("About", None)])}
        <p class="eyebrow"><span class="eyebrow-dot"></span> About the company</p>
        <h1>About USFix Appliance Repair</h1>
        <p class="lede">USFix Appliance Repair is a locally owned residential appliance repair company based in Vancouver, Washington, serving homeowners across Clark County with honest diagnostics and upfront pricing.</p>
        <div class="actions">{book_link()}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
        {compact_review_strip()}
      </div>
      <div class="photo-frame">{picture("usfix-dryer-clamp-meter", "USFix technician testing a residential appliance with professional diagnostic equipment", eager=True)}</div>
    </div></section>
    <section class="section section-surface"><div class="wrap prose">
      <h2>In-home service across Clark County</h2>
      <p>USFix Appliance Repair serves Vancouver, WA and Clark County, including Camas, Ridgefield, Battle Ground, and Washougal. Every visit is a scheduled appointment in your home. We are not a walk-in parts counter, and this website does not publish a street address.</p>
      <p>The goal of every visit is simple: an accurate diagnosis, a plain-language explanation, and a clear price before any repair is approved. {esc(BUSINESS["availability"])}</p>
      <h2>Business information</h2>
      <ul>
        <li>Phone: {phone_link()}</li>
        <li>Email: <a href="mailto:{esc(BUSINESS["email"])}">{esc(BUSINESS["email"])}</a></li>
        <li>Hours: {esc(BUSINESS["hours_text"])}</li>
        <li>Diagnostic fee: flat ${FEE}, applied toward your approved repair</li>
        <li>The company is licensed, insured, and bonded.</li>
      </ul>
      <h2>What we repair</h2>
      <p>Residential refrigerators, freezers, washers, dryers, dishwashers, ovens, ranges, stoves, and cooktops — including luxury brands Sub-Zero, Wolf, Viking, Thermador, GE Monogram, and Jenn-Air. We do not advertise commercial appliance, microwave, or range hood repair.</p>
      <h2>Our commitment to accuracy</h2>
      <p>This website does not invent years in business, employee counts, or star ratings. Customer reviews belong on our Google Business Profile, where they stay current. Warranty terms are explained for your specific repair because coverage depends on the job. Photographs throughout the site show real residential appliances from actual service visits.</p>
    </div></section>'''
    pages.append(page(
        "about-us", "About USFix Appliance Repair in Vancouver, WA",
        f"USFix is a locally owned Vancouver, WA residential appliance repair company serving Clark County. Flat ${FEE} diagnostic fee, licensed, insured, and bonded. Call {PHONE}.",
        "About USFix Appliance Repair", about + reviews_section() + cta_band(
            "Ready to schedule service?", BUSINESS["availability"]),
        kind="about", page_type="AboutPage",
        crumbs=[("Home", "/"), ("About", None)],
        image="/images/opt/usfix-dryer-clamp-meter-1600.jpg",
    ))

    contact_faqs = [
        ("Does submitting the form book my appointment?",
         "No. A form submission is a service request. Your appointment is confirmed by USFix or Housecall Pro."),
        ("What are your hours?", BUSINESS["hours_text"] + " Service is by appointment in your home."),
    ]
    contact_body = f'''<section class="page-hero"><div class="wrap">
      {crumb_html([("Home", "/"), ("Contact", None)])}
      <p class="eyebrow"><span class="eyebrow-dot"></span> Contact</p>
      <h1>Contact USFix Appliance Repair</h1>
      <p class="lede">Call {phone_link()} or send a message through our official Housecall Pro form. A form submission is a request — your appointment is confirmed by USFix or Housecall Pro.</p>
      {compact_review_strip()}
    </div></section>
    <section class="section section-surface"><div class="wrap" style="display:grid;gap:2rem">
      <div class="grid-3">
        <article class="info-card"><span class="feature-icon">{icon("phone")}</span><h2>Call</h2><p><a href="tel:{TEL}" style="font-size:1.3rem;font-weight:800;text-decoration:none">{esc(PHONE)}</a></p><p class="small">{esc(BUSINESS["hours_text"])}</p></article>
        <article class="info-card"><span class="feature-icon">{icon("pin")}</span><h2>Service area</h2><p>{esc(BUSINESS["service_line"])}</p><p class="small">In-home appointments only. We are not a walk-in parts counter.</p></article>
        <article class="info-card"><span class="feature-icon">{icon("clock")}</span><h2>Book online</h2><p>Prefer to schedule directly? Online booking opens our official Housecall Pro scheduler.</p><div class="actions">{book_link("Book Online")}</div></article>
      </div>
    </div></section>
    <section class="section" aria-labelledby="form-title"><div class="wrap">
      <div class="contact-form-panel">
        <h2 id="form-title">Send a message</h2>
        <p>The form below is the official USFix lead form hosted by Housecall Pro. If it does not load, use the direct link or call {esc(PHONE)}.</p>
        <div class="actions" style="margin-bottom:1.25rem"><a class="btn btn-line" href="{esc(BUSINESS["lead_url"])}">Open the form in a new tab</a></div>
        <iframe class="form-frame" id="hcp-lead-iframe" title="USFix Appliance Repair contact form" src="{esc(BUSINESS["lead_url"])}"></iframe>
        <script async src="https://online-booking.housecallpro.com/script.js?token={esc(BUSINESS["lead_token"])}&amp;orgName={esc(BUSINESS["booking_org"])}"></script>
      </div>
    </div></section>'''
    pages.append(page(
        "contact", "Contact USFix Appliance Repair in Vancouver, WA",
        f"Call {PHONE} or use the official Housecall Pro contact form. USFix serves Vancouver, WA and Clark County.",
        "Contact USFix Appliance Repair",
        contact_body + reviews_section() + faq_html(contact_faqs),
        contact_faqs, kind="contact", page_type="ContactPage", skip_booking_script=True,
        crumbs=[("Home", "/"), ("Contact", None)],
    ))

    quote = f'''<section class="page-hero"><div class="wrap prose">
      {crumb_html([("Home", "/"), ("Book online", None)])}
      <h1>Book Appliance Repair Online</h1>
      <p class="lede">Online booking opens the official Housecall Pro scheduler for USFix Appliance Repair. If the booking window does not appear, the same link opens the full scheduling page.</p>
      <div class="actions">{book_link("Open Booking")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
      {compact_review_strip()}
      <div class="callout">Submitting a request does not by itself confirm the appointment. Housecall Pro or USFix confirms your visit. The diagnostic fee is a flat ${FEE}, applied toward your approved repair.</div>
      <h2>What to have ready</h2>
      <ul><li>Appliance type and brand</li><li>What the appliance is doing, in plain language</li><li>Model number if you can find it (helpful, never required)</li><li>Service address and a phone number</li></ul>
      <p>Prefer to write first? Use the <a href="/contact">contact form</a>. For published price ranges, see <a href="/pricing">pricing</a>.</p>
    </div></section>'''
    pages.append(page(
        "get-a-quote", "Book Appliance Repair Online | USFix Vancouver, WA",
        f"Book USFix appliance repair through the official Housecall Pro scheduler, or call {PHONE}. Flat ${FEE} diagnostic fee applied toward approved repairs.",
        "Book Appliance Repair Online", quote + reviews_section() + cta_band(
            "Prefer to talk it through?", f"Call {PHONE} and our office will help you schedule."),
        crumbs=[("Home", "/"), ("Book online", None)],
    ))

    pricing_faqs = [
        ("Is the diagnostic fee charged on top of the repair?",
         f"No. If you approve the repair, the ${FEE} diagnostic fee is applied toward your total. If you decline, the fee covers the diagnosis only."),
        ("Is the diagnostic fee higher for Sub-Zero, Wolf, Viking, Thermador, or GE Monogram?",
         f"No. Our diagnostic fee is a flat ${FEE} for every supported residential appliance, including all luxury brands."),
        ("Can you quote an exact price over the phone?",
         "We can often share a planning range from your symptoms, but the approved price always comes after the appliance is tested in your home."),
        ("Are the published ranges guaranteed?",
         "No. Published ranges are planning figures, not quotes or price caps. Your exact total depends on the diagnosis, parts, and labor."),
    ]
    pricing = f'''<section class="page-hero"><div class="wrap prose">
      {crumb_html([("Home", "/"), ("Pricing", None)])}
      <p class="eyebrow"><span class="eyebrow-dot"></span> Pricing</p>
      <h1>Appliance Repair Pricing in Vancouver, WA</h1>
      <p class="lede"><strong>{esc(FEE_TAGLINE)}.</strong> The ${FEE} fee covers the service call, on-site inspection, testing, and an upfront repair estimate for every supported residential appliance — standard and luxury brands alike. It is not the total repair price.</p>
      {compact_review_strip()}
    </div></section>
    <section class="section section-surface"><div class="wrap">
      <div class="pricing-pair">
        <article class="price-card-featured">
          <div>
            <span class="price-badge">Flat rate</span>
            <h2 style="color:#fff">Diagnostic visit</h2>
            <p>One fee for refrigerators, freezers, washers, dryers, dishwashers, ovens, ranges, stoves, cooktops, and luxury brands.</p>
            <div class="price-figure"><span class="amount">${FEE}</span><span class="unit">per visit</span></div>
            <ul class="check-list">
              <li>{icon("check")} Applied toward your approved repair</li>
              <li>{icon("check")} Includes testing and a written-style estimate</li>
              <li>{icon("check")} Same price in every city we serve</li>
              <li>{icon("check")} No charge to decline the repair</li>
            </ul>
          </div>
          {book_link("Book a Diagnostic Visit", "btn btn-light")}
        </article>
        <article class="price-card-dark">
          <div>
            <h2 style="color:#fff">Typical completed repair ranges</h2>
            <p>Planning figures only. Your exact price is confirmed after diagnosis.</p>
            <ul class="range-list">
              <li><span>Refrigerator repair</span><strong>$275–$1,500+</strong></li>
              <li><span>Washer repair</span><strong>$225–$475+</strong></li>
              <li><span>Dryer repair</span><strong>$225–$375+</strong></li>
              <li><span>Dishwasher repair</span><strong>$225–$375+</strong></li>
              <li><span>Oven, range, stove, cooktop</span><strong>$275–$425+</strong></li>
              <li><span>Standalone freezer</span><strong>Quoted on site</strong></li>
            </ul>
          </div>
          <a class="btn btn-ghost" href="/appliance-repair-cost-estimator">Open the cost estimator</a>
        </article>
      </div>
    </div></section>
    <section class="section"><div class="wrap prose">
      <h2>Full pricing table</h2>
      {price_table()}
      <p style="margin-top:1.25rem">{esc(BUSINESS["warranty"])}</p>
      <div class="actions"><a class="btn btn-line" href="/appliance-repair-cost-vancouver-wa">Full cost guide</a><a class="btn btn-line" href="/blog/how-much-does-appliance-repair-cost-in-vancouver-wa">Pricing article</a></div>
    </div></section>'''
    pages.append(page(
        "pricing", "Appliance Repair Pricing in Vancouver, WA | USFix",
        f"USFix charges a flat ${FEE} diagnostic fee for all residential appliances, including luxury brands, applied toward approved repairs. Published planning ranges included.",
        "Appliance Repair Pricing in Vancouver, WA",
        pricing + reviews_section() + faq_html(pricing_faqs),
        pricing_faqs,
        crumbs=[("Home", "/"), ("Pricing", None)],
        schema_extra=[{
            "@type": "Offer",
            "name": "Residential appliance diagnostic service",
            "price": str(FEE),
            "priceCurrency": "USD",
            "url": ORIGIN + "/pricing",
            "description": FEE_TAGLINE + ". Not the total repair price.",
            "areaServed": "Clark County, Washington",
            "seller": {"@id": ORIGIN + "/#business"},
        }],
    ))

    cost = f'''<section class="page-hero"><div class="wrap prose">
      {crumb_html([("Home", "/"), ("Repair costs", None)])}
      <h1>Appliance Repair Cost in Vancouver, WA</h1>
      <p class="lede">Use this guide to plan your budget. It repeats our published diagnostic fee and repair ranges — it does not replace the exact price given after a technician tests your appliance.</p>
      {price_table()}
      <h2>Why refrigerator repairs span the widest range</h2>
      <p>A refrigerator estimate climbs when the fault is in the sealed system or a premium brand's compressor and control electronics. A fan motor, thermistor, or defrost heater sits much lower. That spread is why the published refrigerator figure is $275–$1,500+ instead of one number.</p>
      <h2>Luxury appliances</h2>
      <p>Sub-Zero, Wolf, Viking, Thermador, GE Monogram, and Jenn-Air use the same flat ${FEE} diagnostic fee as every other residential appliance. Parts for built-in and pro-style equipment are quoted individually after diagnosis. There is no flat published price for luxury repairs.</p>
      <p>Read the longer explanation in <a href="/blog/how-much-does-appliance-repair-cost-in-vancouver-wa">how much appliance repair costs</a>, or try the <a href="/appliance-repair-cost-estimator">cost estimator</a>.</p>
      <div class="actions">{book_link()}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
    </div></section>'''
    pages.append(page(
        "appliance-repair-cost-vancouver-wa", "Appliance Repair Cost in Vancouver, WA | USFix",
        f"Published USFix prices: flat ${FEE} diagnostic fee plus planning ranges for refrigerators, laundry, dishwashers, and cooking appliances in Vancouver, WA.",
        "Appliance Repair Cost in Vancouver, WA", cost + reviews_section(),
        crumbs=[("Home", "/"), ("Repair costs", None)],
    ))

    options = []
    panels = []
    for item in APPLIANCES:
        options.append(f'<option value="{esc(item["key"])}">{esc(item["name"])}</option>')
        figure = item["price"]
        panels.append(
            f'<div class="info-card" data-panel="{esc(item["key"])}"><h2>{esc(item["name"])} repair</h2>'
            f'<p>Diagnostic fee: <strong>${FEE}</strong> — applied toward your approved repair.</p>'
            f'<p>Published planning range: <strong>{esc(figure)}</strong></p>'
            f'<p class="small">This is a planning figure, not a quote. Your approved price comes after the on-site diagnosis.</p>'
            f'<div class="actions"><a class="btn btn-line btn-sm" href="/{esc(item["slug"])}">View {esc(item["name"].lower())} repair</a></div></div>'
        )
    estimator = f'''<section class="page-hero"><div class="wrap prose" data-estimator>
      {crumb_html([("Home", "/"), ("Cost estimator", None)])}
      <h1>Appliance Repair Cost Estimator</h1>
      <p class="lede">Choose an appliance to see the published USFix planning range. This tool cannot book an appointment or confirm a quote.</p>
      <label for="appliance-select">Appliance</label>
      <select id="appliance-select">{"".join(options)}</select>
      <div class="section-tight">{"".join(panels)}</div>
      <div class="callout">All estimates are informational. A flat ${FEE} diagnostic fee covers the visit for every supported residential appliance and is applied toward an approved repair.</div>
      <div class="actions">{book_link("Book a Real Diagnosis")}</div>
    </div></section>'''
    pages.append(page(
        "appliance-repair-cost-estimator", "Appliance Repair Cost Estimator | USFix",
        f"Look up published USFix repair ranges for refrigerators, laundry, dishwashers, ovens, and ranges. Flat ${FEE} diagnostic fee. Not a confirmed quote.",
        "Appliance Repair Cost Estimator", estimator,
        crumbs=[("Home", "/"), ("Cost estimator", None)],
    ))

    decide = f'''<section class="page-hero"><div class="wrap prose">
      {crumb_html([("Home", "/"), ("Repair or replace", None)])}
      <h1>Repair or Replace Your Appliance?</h1>
      <p class="lede">A useful decision compares the diagnosis, the published planning range, and the condition of the appliance you already own. This checklist is guidance — not a rule that every appliance under a certain age should be repaired.</p>
      <ol>
        <li>Confirm the diagnostic fee: a flat ${FEE} for every supported residential appliance, applied if you approve the repair.</li>
        <li>Compare the estimate with a replacement you would actually buy, including delivery and, for built-ins, cabinetry and panel work.</li>
        <li>Ask what failed and whether related parts are worn.</li>
        <li>Ask what limited warranty applies to that repair. USFix explains it before work begins.</li>
        <li>If the appliance is unsafe — gas odor, a burning dryer, or an oven that will not control heat — stop using it and schedule service before shopping for a replacement.</li>
      </ol>
      <p>Longer guides: <a href="/blog/is-it-worth-repairing-a-refrigerator">refrigerators</a>, <a href="/blog/should-you-repair-or-replace-a-washing-machine">washers</a>, and <a href="/blog/is-it-worth-repairing-a-sub-zero-refrigerator">Sub-Zero</a>.</p>
      <div class="actions">{book_link()}</div>
    </div></section>'''
    pages.append(page(
        "repair-or-replace-appliance", "Repair or Replace an Appliance? | USFix",
        f"A practical checklist for comparing appliance repair and replacement, using the flat ${FEE} diagnostic fee and published repair ranges.",
        "Repair or Replace Your Appliance?", decide + reviews_section(),
        crumbs=[("Home", "/"), ("Repair or replace", None)],
    ))

    majors = [brand for brand in BRANDS if brand.get("slug") and not is_high_end(brand)]
    premium = [brand for brand in BRANDS if brand.get("slug") and is_high_end(brand)]
    brands_body = f'''<section class="page-hero"><div class="wrap">
      {crumb_html([("Home", "/"), ("Brands", None)])}
      <h1>Appliance Brands We Repair</h1>
      <p class="lede">From everyday household appliances to premium kitchen and laundry equipment, USFix Appliance Repair services a wide range of leading brands throughout Vancouver, WA, and Clark County.</p>
      <label class="brand-search-label" for="brand-search">Find a brand</label>
      <input id="brand-search" class="brand-search" type="search" placeholder="Search brands" data-brand-search autocomplete="off">
      {compact_review_strip()}
    </div></section>
    <section class="section section-surface"><div class="wrap">
      <div class="section-head"><h2>Major Appliance Brands</h2>
      <p class="lede">Names are set in type. A manufacturer logo is used only when a permitted logo file is available.</p></div>
      {brand_cards(majors)}
    </div></section>
    <section class="section"><div class="wrap">
      <div class="section-head"><h2>High-End Appliance Brands</h2>
      <p class="lede">Premium brands are repaired in the home at the same flat ${FEE} diagnostic fee. USFix does not claim manufacturer authorization.</p></div>
      {brand_cards(premium)}
    </div></section>
    <section class="section section-alt"><div class="wrap prose">
      <h2>Don't see your appliance brand?</h2>
      <p>We service many additional brands and models. Contact us to confirm service availability.</p>
      <div class="actions">{phone_link("Call Now", "btn btn-secondary")}{book_link("Book Online")}</div>
    </div></section>'''
    pages.append(page(
        "brands-we-service", "Appliance Brands We Repair | USFix Vancouver, WA",
        "USFix repairs Whirlpool, Maytag, KitchenAid, Amana, Kenmore, GE Appliances, Hotpoint, Haier, Electrolux, Frigidaire, Bosch, Samsung, LG, Speed Queen, Thor Kitchen, Sub-Zero, Wolf, Viking, Thermador, GE Monogram, JennAir, Miele, Fisher & Paykel, Dacor, and Liebherr.",
        "Appliance Brands We Repair", brands_body + reviews_section(),
        crumbs=[("Home", "/"), ("Brands", None)],
    ))

    area_blocks = []
    for area in AREAS:
        if area["slug"]:
            area_blocks.append(
                f'<a class="area-card" href="/{esc(area["slug"])}"><strong>{esc(area["name"])}, WA</strong>'
                f'<span class="small">{esc(area["county"])}</span><p>{esc(area["summary"])}</p></a>'
            )
        else:
            area_blocks.append(
                f'<article class="area-card"><strong>{esc(area["name"])}, WA</strong>'
                f'<span class="small">Home base · {esc(area["county"])}</span><p>{esc(area["summary"])}</p></article>'
            )
    areas_body = f'''<section class="page-hero"><div class="wrap prose">
      {crumb_html([("Home", "/"), ("Service areas", None)])}
      <h1>Appliance Repair Service Areas</h1>
      <p class="lede">USFix Appliance Repair schedules residential visits throughout Vancouver, WA and Clark County. There is no second office and no published storefront. Primary cities are the ones homeowners search most often; additional places are listed because we already serve them.</p>
      <p>We do not publish separate pages for Oregon cities. If your address is outside the list below, call {esc(PHONE)} and our office will confirm whether it can be scheduled.</p>
    </div></section>
    <section class="section section-surface"><div class="wrap grid-2">{"".join(area_blocks)}</div></section>'''
    pages.append(page(
        "service-areas", "Appliance Repair Service Areas in Clark County | USFix",
        "Vancouver, Camas, Washougal, Battle Ground, Ridgefield, La Center, Hazel Dell, Salmon Creek, Orchards, and nearby communities served by USFix Appliance Repair.",
        "Appliance Repair Service Areas", areas_body + cta_band(
            "Not sure whether we serve your address?", f"Call {PHONE} and our office will confirm it directly."),
        crumbs=[("Home", "/"), ("Service areas", None)],
    ))

    privacy = f'''<section class="page-hero"><div class="wrap prose">
      {crumb_html([("Home", "/"), ("Privacy", None)])}
      <h1>Privacy Policy</h1>
      <p>USFix Appliance Repair uses the information you provide when contacting us to respond to your request and coordinate appliance repair. Please do not send payment card numbers or other sensitive financial information through this website.</p>
      <h2>Housecall Pro</h2>
      <p>Online booking and the contact form are provided by Housecall Pro for the organization USFix-Appliance-Repair. When you use those tools, Housecall Pro processes the information under its own terms. Opening Book Online is a click — it is not recorded on this website as a completed appointment, because Housecall Pro does not report booking completion back to this site.</p>
      <h2>Phone calls</h2>
      <p>Phone links open your own phone app. The website records an analytics event that a phone link was clicked. It does not record the content of the call.</p>
      <h2>Google Analytics</h2>
      <p>We use Google Analytics 4, measurement ID {esc(BUSINESS["ga4"])}, to understand which pages and calls to action are used. Google Analytics may use cookies and process device and usage information. Advertising personalization signals are turned off in the site configuration. See <a href="https://policies.google.com/privacy">Google's privacy policy</a>.</p>
      <h2>Hosting and AI discovery</h2>
      <p>The site is built as static HTML for our existing host. The host may process technical access logs such as IP address and browser type. Public pages are crawlable without JavaScript. Machine-readable files such as llms.txt and Markdown alternates contain the same public business information shown on the site — never customer data.</p>
      <h2>Contact</h2>
      <p>For privacy questions, call {phone_link()} or email {esc(BUSINESS["email"])}.</p>
    </div></section>'''
    pages.append(page(
        "privacy", "Privacy Policy | USFix Appliance Repair",
        "How USFix uses contact details, Housecall Pro booking, and Google Analytics on usfixservices.com.",
        "Privacy Policy", privacy,
        crumbs=[("Home", "/"), ("Privacy", None)],
    ))

    terms = f'''<section class="page-hero"><div class="wrap prose">
      {crumb_html([("Home", "/"), ("Terms", None)])}
      <h1>Terms &amp; Conditions</h1>
      <p>This website provides information about USFix Appliance Repair. Planning ranges, the cost guide, and the cost estimator are informational. They are not binding quotes. Final recommendations and pricing depend on diagnosis, parts, and labor, and they are explained before work proceeds.</p>
      <h2>Appointments and repairs</h2>
      <p>Submitting a booking request or a contact form does not confirm an appointment. Please wait for confirmation from USFix or Housecall Pro. A flat ${FEE} diagnostic fee applies to all supported residential appliances, including luxury brands, and is applied toward an approved repair. {esc(BUSINESS["warranty"])}</p>
      <h2>Website tools</h2>
      <p>The diagnostic-fee lookup and the cost estimator provide published information only. They cannot book or authorize a repair.</p>
      <h2>Safety</h2>
      <p>If you smell gas, leave the building and contact your gas utility before calling for appliance repair. Stop using any appliance that smells of burning, overheats, or trips electrical breakers.</p>
      <h2>Questions</h2>
      <p>Call {phone_link()} about these website terms. They do not replace the terms of an individual service visit.</p>
    </div></section>'''
    pages.append(page(
        "terms", "Terms & Conditions | USFix Appliance Repair",
        f"Website terms for USFix Appliance Repair, including the flat ${FEE} diagnostic fee, estimates, and appointments.",
        "Terms & Conditions", terms,
        crumbs=[("Home", "/"), ("Terms", None)],
    ))
    return pages


# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------

def article_pages() -> list[dict]:
    pages = []
    cards = []
    for article in ARTICLES:
        cards.append(
            f'<a class="post-card" href="/blog/{esc(article["slug"])}">'
            f'<div class="post-card-media">{picture(article["image"], article["alt"], sizes="(max-width: 900px) 100vw, 560px")}</div>'
            f'<div class="post-card-body"><p class="eyebrow">{esc(article["category"])}</p>'
            f'<h2>{esc(article["title"])}</h2>'
            f'<p class="small">Published {esc(article["date"])} · {esc(article["read_time"])} · {esc(article["author"])}</p>'
            f'<p class="desc">{esc(article["description"])}</p>'
            f'<span class="card-link-cue">Read the guide {icon("arrow")}</span></div></a>'
        )
        related = []
        for slug in article["related"]:
            match = next(item for item in ARTICLES if item["slug"] == slug)
            related.append((match["title"], "/blog/" + match["slug"]))
        related.extend(article["service_links"])
        related.append(("Book a diagnostic visit", "/get-a-quote"))
        body_html = f'''<article class="page-hero"><div class="wrap split">
          <div class="prose">
            {crumb_html([("Home", "/"), ("Blog", "/blog"), (article["title"], None)])}
            <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(article["category"])}</p>
            <h1>{esc(article["title"])}</h1>
            <div class="post-meta-bar"><span>By {esc(article["author"])}</span><span>Published {esc(article["date"])}</span><span>{esc(article["read_time"])}</span></div>
            <p class="lede">{esc(article["description"])}</p>
          </div>
          <div class="photo-frame">{picture(article["image"], article["alt"], eager=True)}</div>
        </div></article>
        <section class="section"><div class="wrap prose">
          {paragraphs(article["paragraphs"])}
          <div class="callout"><strong>{esc(FEE_TAGLINE)}.</strong> Call {phone_link()} or book online to schedule your diagnostic visit.</div>
          <h2>Related reading and services</h2>
          {related_links(related)}
          <div class="actions">{book_link()}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
        </div></section>'''
        schema = {
            "@type": "Article",
            "headline": article["title"],
            "datePublished": article["date"],
            "dateModified": article["modified"],
            "author": {"@type": "Organization", "name": article["author"], "url": ORIGIN + "/about-us"},
            "publisher": {"@id": ORIGIN + "/#business"},
            "image": ORIGIN + f'/images/opt/{article["image"]}-1600.jpg',
            "mainEntityOfPage": ORIGIN + "/blog/" + article["slug"],
            "description": article["description"],
        }
        pages.append(page(
            "blog/" + article["slug"],
            article["title"] + " | USFix",
            article["description"],
            article["title"],
            body_html + cta_band("Put this advice to work", "Schedule a flat $99 diagnostic visit and get a real answer for your appliance."),
            kind="article", og_type="article", page_type="Article",
            crumbs=[("Home", "/"), ("Blog", "/blog"), (article["title"], None)],
            schema_extra=[schema],
            image=f'/images/opt/{article["image"]}-1600.jpg',
        ))
    index = f'''<section class="page-hero"><div class="wrap">
      {crumb_html([("Home", "/"), ("Blog", None)])}
      <p class="eyebrow"><span class="eyebrow-dot"></span> Repair guides</p>
      <h1>Appliance Repair Guides</h1>
      <p class="lede">Articles from USFix Appliance Repair for Clark County homeowners deciding whether to call a technician. They explain costs, warning signs, and luxury appliance care — they are not do-it-yourself repair instructions.</p>
    </div></section>
    <section class="section section-surface"><div class="wrap grid-2">{"".join(cards)}</div></section>'''
    pages.append(page(
        "blog", "Appliance Repair Blog | USFix Vancouver, WA",
        "Guides on repair versus replacement, Vancouver repair costs, warm refrigerators, dryers, washers, and luxury appliances from USFix Appliance Repair.",
        "Appliance Repair Guides", index,
        crumbs=[("Home", "/"), ("Blog", None)],
    ))
    return pages


def not_found() -> dict:
    body = f'''<section class="page-hero"><div class="wrap prose">
      <h1>Page not found</h1>
      <p class="lede">That address is not on the USFix Appliance Repair site. Try the homepage, browse our services, or call {phone_link()}.</p>
      <div class="actions"><a class="btn btn-line" href="/">Home</a><a class="btn btn-line" href="/contact">Contact</a>{book_link()}</div>
    </div></section>'''
    return page(
        "404", "Page not found | USFix Appliance Repair",
        "The page you requested is not on the USFix Appliance Repair website.",
        "Page not found", body, index=False,
        crumbs=[("Home", "/"), ("Page not found", None)],
    )


# ---------------------------------------------------------------------------
# Output: HTML, Markdown, sitemap, robots, llms.txt, AI discovery files
# ---------------------------------------------------------------------------

AI_SEARCH_BOTS = ["OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Claude-SearchBot", "Claude-User"]
AI_TRAINING_BOTS = ["GPTBot", "Google-Extended", "CCBot", "anthropic-ai", "ClaudeBot"]


def robots_txt() -> str:
    lines = [
        "# USFix Appliance Repair — robots.txt",
        "# Public pages are open to search engines and to AI search/answer crawlers.",
        "# AI model-training crawlers remain disallowed, matching our existing preference.",
        "",
        "User-agent: *",
        "Allow: /",
        "Disallow: /drafts/",
        "Disallow: /src/",
        "Disallow: /archive/",
        "Disallow: /agent-pages/",
        "Disallow: /content/",
        "Disallow: /scripts/",
        "",
    ]
    for bot in AI_SEARCH_BOTS:
        lines += [f"User-agent: {bot}", "Allow: /", "Disallow: /drafts/", "Disallow: /src/",
                  "Disallow: /archive/", "Disallow: /content/", "Disallow: /scripts/", ""]
    for bot in AI_TRAINING_BOTS:
        lines += [f"User-agent: {bot}", "Disallow: /", ""]
    lines += [
        "# Content Signals: allow search and AI answers; decline model training.",
        "Content-Signal: search=yes, ai-input=yes, ai-train=no",
        "",
        "Sitemap: https://usfixservices.com/sitemap.xml",
        "",
    ]
    return "\n".join(lines)


def business_profile() -> dict:
    return {
        "name": BUSINESS["name"],
        "url": ORIGIN + "/",
        "telephone": TEL,
        "telephoneDisplay": PHONE,
        "email": BUSINESS["email"],
        "serviceArea": BUSINESS["service_line"],
        "addressPublished": False,
        "hours": BUSINESS["hours_text"],
        "maps": BUSINESS["maps"],
        "diagnosticFee": {
            "price": FEE,
            "currency": "USD",
            "statement": FEE_TAGLINE,
            "note": BUSINESS["diagnostic_note"],
        },
        "warranty": BUSINESS["warranty"],
        "bookingUrl": BOOK,
        "contactUrl": ORIGIN + "/contact",
        "serviceAreas": [f'{area["name"]}, {area["county"]}, WA' for area in AREAS],
        "appliances": [item["name"] for item in APPLIANCES],
        "brands": [brand["name"] for brand in BRANDS],
        "luxuryBrands": LUXURY_BRAND_NAMES,
        "reviews": {
            "source": "Google Business Profile",
            "profileUrl": BUSINESS["maps"],
            "rating": BUSINESS["review_rating"],
            "reviewCount": BUSINESS["review_count"],
            "publishedReviews": REVIEWS,
            "note": "Rating, count, and review text are published only when copied from the live Google Business Profile.",
        },
        "updated": UPDATED,
    }


def write_pages(pages: list[dict]) -> None:
    markdown_root = ROOT / "content" / "markdown"
    if markdown_root.exists():
        shutil.rmtree(markdown_root)
    markdown_root.mkdir(parents=True)
    pages_dir = ROOT / "pages"
    drafts_dir = ROOT / "drafts"
    pages_dir.mkdir(exist_ok=True)
    drafts_dir.mkdir(exist_ok=True)
    for folder in (pages_dir, drafts_dir):
        for path in folder.glob("*.html"):
            path.unlink()
        for path in folder.glob("*/*.html"):
            path.unlink()
    blog_dir = pages_dir / "blog"
    if blog_dir.exists():
        shutil.rmtree(blog_dir)

    routes = []
    for item in pages:
        document = shell(item)
        if item["slug"] == "":
            target, md_name, url = ROOT / "index.html", "index.md", "/"
        elif item["slug"] == "404":
            target, md_name, url = ROOT / "404.html", "404.md", "/404"
        elif item["draft"]:
            target = drafts_dir / f"{item['slug']}.html"
            md_name, url = f"drafts/{item['slug']}.md", "/drafts/" + item["slug"]
        elif item["slug"].startswith("blog/") and item["slug"] != "blog":
            target = pages_dir / "blog" / f"{item['slug'].split('/', 1)[1]}.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            md_name, url = item["slug"] + ".md", "/" + item["slug"]
        else:
            target = pages_dir / f"{item['slug']}.html"
            md_name, url = item["slug"] + ".md", "/" + item["slug"]
        target.write_text(document, encoding="utf-8")
        md_path = markdown_root / md_name
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_path.write_text(to_markdown(item), encoding="utf-8")
        routes.append({
            "url": url, "slug": item["slug"], "index": item["index"], "draft": item["draft"],
            "title": item["title"], "h1": item["h1"], "kind": item["kind"],
        })
    (ROOT / "content" / "routes.json").write_text(json.dumps(routes, indent=2), encoding="utf-8")

    indexed = [route for route in routes if route["index"]]
    urlset = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for route in indexed:
        loc = ORIGIN + "/" if route["url"] == "/" else ORIGIN + route["url"]
        priority = "1.0" if route["url"] == "/" else "0.8" if route["kind"] in ("service", "brand", "city") else "0.6"
        urlset.append(
            f'  <url><loc>{loc}</loc><lastmod>{UPDATED}</lastmod><changefreq>monthly</changefreq><priority>{priority}</priority></url>'
        )
    urlset.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(urlset) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(robots_txt(), encoding="utf-8")

    llms = [
        "# USFix Appliance Repair",
        "",
        f"> Locally owned residential appliance repair in Vancouver, WA and Clark County. "
        f"Phone: {PHONE} ({TEL}). {BUSINESS['service_line']}. No public street address. "
        f"Hours: {BUSINESS['hours_text']} {FEE_TAGLINE}.",
        "",
        "## Business facts",
        "",
        f"- Diagnostic fee: ${FEE} for every supported residential appliance, including luxury brands. Applied toward an approved repair. Not the total repair price.",
        f"- Booking: {BOOK}",
        f"- Contact: {ORIGIN}/contact",
        f"- Google reviews: {BUSINESS['maps']}",
        f"- Warranty: {BUSINESS['warranty']}",
        f"- Appliances: {', '.join(item['name'].lower() for item in APPLIANCES)}",
        f"- Brands: {', '.join(brand['name'] for brand in BRANDS)}",
        f"- Luxury brands: {', '.join(LUXURY_BRAND_NAMES)}",
        f"- Service areas: {', '.join(area['name'] for area in AREAS)}",
        "",
        "Draft pages under /drafts/ are excluded from this list and from the sitemap.",
        "",
        "## Indexable pages",
        "",
    ]
    for route in indexed:
        loc = ORIGIN + "/" if route["url"] == "/" else ORIGIN + route["url"]
        llms.append(f"- [{route['h1']}]({loc})")
    llms += [
        "",
        "Every indexable URL accepts `?format=markdown` and returns the page as Markdown. "
        "The read-only diagnostic-fee tool at /mcp answers appliance_diagnostic_fee with the flat $99 fee and cannot book appointments. "
        "Machine-readable business data: /.well-known/usfix.json.",
        "",
    ]
    (ROOT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")

    well_known = ROOT / ".well-known"
    (well_known / "mcp").mkdir(parents=True, exist_ok=True)
    card = {
        "serverInfo": {"name": "USFix Appliance Repair", "version": UPDATED},
        "instructions": (
            f"Public diagnostic fee lookup only. The fee is a flat ${FEE} for all supported residential appliances, "
            "including luxury brands, and is applied toward an approved repair. Contact USFix to confirm a repair quote or appointment."
        ),
        "transport": {"type": "streamable-http", "endpoint": ORIGIN + "/mcp"},
    }
    (well_known / "mcp" / "server-card.json").write_text(json.dumps(card, indent=2) + "\n", encoding="utf-8")
    (well_known / "usfix.json").write_text(json.dumps(business_profile(), indent=2) + "\n", encoding="utf-8")

    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "src" / "static" / "site.css", assets / "site.css")
    shutil.copyfile(ROOT / "src" / "static" / "site.js", assets / "site.js")
    validate(pages, routes)


def validate(pages: list[dict], routes: list[dict]) -> None:
    indexed = [item for item in pages if item["index"]]
    titles = [item["title"] for item in indexed]
    descriptions = [item["description"] for item in indexed]
    h1s = [item["h1"] for item in indexed]
    if len(titles) != len(set(titles)):
        dupes = sorted({t for t in titles if titles.count(t) > 1})
        raise SystemExit("Duplicate title tags: " + "; ".join(dupes[:8]))
    if len(descriptions) != len(set(descriptions)):
        dupes = sorted({d for d in descriptions if descriptions.count(d) > 1})
        raise SystemExit("Duplicate meta descriptions: " + "; ".join(dupes[:8]))
    if len(h1s) != len(set(h1s)):
        dupes = sorted({h for h in h1s if h1s.count(h) > 1})
        raise SystemExit("Duplicate H1 headings: " + "; ".join(dupes[:8]))
    required = [
        "", "refrigerator-repair-vancouver-wa", "freezer-repair-vancouver-wa", "washer-repair-vancouver-wa",
        "dryer-repair-vancouver-wa", "dishwasher-repair-vancouver-wa", "oven-repair-vancouver-wa",
        "stove-range-repair-vancouver-wa", "stove-repair-vancouver-wa", "cooktop-repair-vancouver-wa",
        "sub-zero-refrigerator-repair-vancouver-wa", "about-us", "brands-we-service", "pricing", "contact",
        "privacy", "terms", "get-a-quote", "appliance-repair-cost-vancouver-wa",
        "appliance-repair-cost-estimator", "repair-or-replace-appliance", "service-areas",
        "high-end-appliance-repair", "sub-zero-appliance-repair", "wolf-appliance-repair",
        "viking-appliance-repair", "thermador-appliance-repair", "ge-monogram-appliance-repair",
        "jenn-air-appliance-repair", "blog",
    ]
    slugs = {item["slug"] for item in pages}
    missing = [slug for slug in required if slug not in slugs]
    if missing:
        raise SystemExit("Missing required URLs: " + ", ".join(missing))
    for area in primary_areas():
        if area["key"] == "vancouver":
            continue
        for brand_key in FLAGSHIP_LUXURY_KEYS:
            slug = luxury_city_slug(brand_key, area["key"])
            if slug not in slugs:
                raise SystemExit("Missing luxury city page: " + slug)
    blob = "\n".join(shell(item) for item in indexed)
    for banned in ["$120", "380+", "5.0 Stars", "factory authorization", "factory-authorized", "5500 NE", "98661", "Fourth Plain", "elfsight", "Vancouver shop"]:
        if banned in blob:
            raise SystemExit("Banned phrase in indexed HTML: " + banned)
    if "we do not claim" not in blob.lower() and "does not claim" not in blob.lower():
        raise SystemExit("Factory-authorization disclaimer missing")
    if str(FEE) not in blob:
        raise SystemExit("Diagnostic fee missing from output")
    if BUSINESS["booking_token"] not in (ROOT / "assets" / "usfix-booking-modal.js").read_text(encoding="utf-8"):
        raise SystemExit("Booking token missing from modal script")
    if BUSINESS["ga4"] not in blob:
        raise SystemExit("GA4 missing")
    for stem in {item["image"] for item in APPLIANCES}:
        if not (ROOT / "images" / "opt" / f"{stem}-1600.jpg").exists():
            raise SystemExit("Missing optimized image: " + stem)
    print(f"Indexed pages: {len(indexed)}")
    print(f"Draft pages: {sum(1 for item in pages if item['draft'])}")
    print(f"Routes: {len(routes)}")


def extra_brand_pages() -> list[dict]:
    pages = []
    for brand in EXTRA_BRANDS:
        links = [(appliance_by_key(key)["nav"], "/" + appliance_by_key(key)["slug"]) for key in brand["appliances"]]
        names = ", ".join(appliance_by_key(key)["name"].lower() for key in brand["appliances"])
        faqs = [
            (f'What does {brand["name"]} diagnosis cost?',
             f'The diagnostic fee is a flat ${FEE} for every supported residential {brand["name"]} appliance. It is applied toward an approved repair and is not the total repair price.'),
            (f'Are you affiliated with {brand["name"]}?',
             f'No. USFix Appliance Repair is independent and does not claim manufacturer authorization for {brand["name"]}.'),
            (f'Which {brand["name"]} appliances do you repair?',
             f'We schedule {names}.'),
        ]
        symptoms = "".join(f"<li>{esc(item)}</li>" for item in brand["symptoms"])
        h1 = f'{brand["name"]} Repair in Vancouver, WA'
        body = f'''<section class="page-hero">
          <div class="wrap split">
            <div>
              {crumb_html([("Home", "/"), ("Brands", "/brands-we-service"), (brand["name"], None)])}
              <p class="eyebrow"><span class="eyebrow-dot"></span> {"High-end" if brand["tier"] == "high-end" else "Major brand"} repair</p>
              <h1>{esc(h1)}</h1>
              <p class="lede">{esc(brand["about"][0])}</p>
              <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
              <div class="actions">{book_link("Book " + brand["name"] + " Service")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
              {compact_review_strip()}
            </div>
            <div class="photo-frame">{picture(brand["image"], brand["alt"], eager=True)}</div>
          </div>
        </section>
        <section class="section section-surface"><div class="wrap prose">
          <h2>How we service {esc(brand["name"])}</h2>
          {paragraphs(brand["about"][1:])}
          <h2>Supported {esc(brand["name"])} appliances</h2>
          {related_links(links)}
        </div></section>
        <section class="section"><div class="wrap split">
          <div>
            <h2>Signs it is time to call</h2>
            <ul class="check-list">{symptoms}</ul>
          </div>
          <div class="prose">
            <h2>Repair or replacement</h2>
            <p>{esc(brand["replace"])}</p>
            <p>The visit covers testing and an upfront price. Same-day or next-day appointments may be available depending on the schedule, address, and appliance.</p>
          </div>
        </div></section>'''
        pages.append(page(
            brand["slug"],
            f'{h1} | USFix',
            f'{brand["name"]} repair in Vancouver, WA and Clark County. {brand["blurb"]} Flat ${FEE} diagnostic fee applied toward an approved repair. Call {PHONE}.',
            h1,
            body + reviews_section() + faq_html(faqs) + cta_band(h1, BUSINESS["availability"]),
            faqs,
            kind="brand",
            crumbs=[("Home", "/"), ("Brands", "/brands-we-service"), (brand["name"], None)],
            schema_extra=[service_schema(f'{brand["name"]} appliance repair', brand["slug"], description=brand["about"][0])],
            image=f'/images/opt/{brand["image"]}-1600.jpg',
        ))
    return pages


def major_brand_pages() -> list[dict]:
    pages = []
    cities = [area_by_key(key) for key in MAJOR_CITY_KEYS]
    for brand in MAJOR_BRANDS:
        appliance_links = [
            (appliance_by_key(key)["name"] + " repair", "/" + major_appliance_slug(brand, key))
            for key in brand["appliances"]
        ]
        city_links = [(f'{brand["name"]} repair in {area["name"]}', "/" + major_city_slug(brand, area["key"])) for area in cities]
        faqs = [
            (f'What does {brand["name"]} diagnosis cost?',
             f'The diagnostic fee is a flat ${FEE} for every residential {brand["name"]} appliance we schedule. It is applied toward an approved repair and is not the total repair price.'),
            (f'Are you affiliated with {brand["name"]}?',
             f'No. USFix Appliance Repair is independent and does not claim manufacturer authorization for {brand["name"]}.'),
            (f'Which {brand["name"]} appliances do you repair?',
             "We schedule " + ", ".join(appliance_by_key(key)["name"].lower() for key in brand["appliances"]) + "."),
        ]
        body = f'''<section class="page-hero">
          <div class="wrap split">
            <div>
              {crumb_html([("Home", "/"), ("Brands", "/brands-we-service"), (brand["name"], None)])}
              <p class="eyebrow"><span class="eyebrow-dot"></span> Residential {esc(brand["name"])} repair</p>
              <h1>{esc(brand["name"])} Repair in Vancouver, WA</h1>
              <p class="lede">{esc(brand["signature"])}</p>
              <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
              <div class="actions">{book_link("Book " + brand["name"] + " Service")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
              {compact_review_strip()}
            </div>
            <div class="photo-frame">{picture(brand["image"], brand["alt"], eager=True)}</div>
          </div>
        </section>
        <section class="section"><div class="wrap prose">
          <h2>How we service {esc(brand["name"])}</h2>
          {paragraphs(brand["about"])}
          <h2>{esc(brand["name"])} appliances we repair</h2>
          {related_links(appliance_links)}
          <h2>{esc(brand["name"])} repair by city</h2>
          {related_links(city_links)}
        </div></section>'''
        pages.append(page(
            brand["slug"],
            f'{brand["name"]} Repair in Vancouver, WA | USFix',
            f'{brand["name"]} repair in Vancouver and Clark County. {brand["signature"][:140]} Flat ${FEE} diagnostic fee. Call {PHONE}.',
            f'{brand["name"]} Repair in Vancouver, WA',
            body + reviews_section(service_key=brand["key"]) + faq_html(faqs) + cta_band(
                f'Book {brand["name"]} repair', BUSINESS["availability"]),
            faqs, kind="brand",
            crumbs=[("Home", "/"), ("Brands", "/brands-we-service"), (brand["name"], None)],
            schema_extra=[service_schema(f'{brand["name"]} repair', brand["slug"], description=brand["signature"])],
            image=f'/images/opt/{brand["image"]}-1600.jpg',
        ))
        for key in brand["appliances"]:
            item = appliance_by_key(key)
            note = brand["notes"][key]
            slug = major_appliance_slug(brand, key)
            photo = APPLIANCE_PHOTOS[key]
            h1 = f'{brand["name"]} {item["name"]} Repair in Vancouver, WA'
            category_faqs = [
                (f'What does {brand["name"]} {item["name"].lower()} diagnosis cost?',
                 f'Our diagnostic fee is a flat ${FEE}, applied toward your approved repair. It is not the total repair price.'),
                (f'What fails on a {brand["name"]} {item["name"].lower()}?',
                 note),
                ("Do you claim manufacturer authorization?",
                 "No. USFix Appliance Repair is an independent residential repair company."),
            ]
            city_combo_links = []
            for area in cities:
                combo = major_combo_slug(brand, key, area["key"])
                if combo in INDEXED_MAJOR_COMBOS:
                    city_combo_links.append((f'{brand["name"]} {item["name"].lower()} repair in {area["name"]}', "/" + combo))
            if not city_combo_links:
                city_combo_links = [(f'{brand["name"]} repair in {area["name"]}', "/" + major_city_slug(brand, area["key"])) for area in cities[:4]]
            category_body = f'''<section class="page-hero">
              <div class="wrap split">
                <div>
                  {crumb_html([("Home", "/"), (brand["name"], "/" + brand["slug"]), (item["name"], None)])}
                  <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(brand["name"])} · {esc(item["name"])}</p>
                  <h1>{esc(h1)}</h1>
                  <p class="lede">{esc(note)}</p>
                  <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
                  <div class="actions">{book_link("Book " + brand["name"] + " Service")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
                  {compact_review_strip()}
                </div>
                <div class="photo-frame">{picture(photo, item["alt"], eager=True)}</div>
              </div>
            </section>
            <section class="section"><div class="wrap prose">
              <h2>What we test</h2>
              <p>{esc(brand["signature"])}</p>
              <p>{esc(item["situations"][0])}</p>
              <h2>Signs the appliance needs a technician</h2>
              <ul>{"".join(f"<li>{esc(symptom)}</li>" for symptom in item["symptoms"][:6])}</ul>
              <h2>Repair or replace</h2>
              <p>{esc(APPLIANCE_DEPTH[key]["replace"])}</p>
              <div class="callout"><strong>{esc(FEE_TAGLINE)}.</strong> {esc(BUSINESS["warranty"])}</div>
              <h2>Related {esc(brand["name"])} service</h2>
              {related_links([(brand["name"] + " overview", "/" + brand["slug"]), (item["name"] + " repair", "/" + item["slug"])] + city_combo_links)}
            </div></section>'''
            pages.append(page(
                slug, f'{h1} | USFix',
                f'{h1}. {note[:150]} Flat ${FEE} diagnostic fee applied toward an approved repair. Call {PHONE}.',
                h1, category_body + reviews_section(service_key=brand["key"]) + faq_html(category_faqs) + cta_band(h1, BUSINESS["availability"]),
                category_faqs, kind="brand",
                crumbs=[("Home", "/"), (brand["name"], "/" + brand["slug"]), (h1, None)],
                schema_extra=[service_schema(h1, slug, description=note)],
                image=f'/images/opt/{photo}-1600.jpg',
            ))
        for area in cities:
            slug = major_city_slug(brand, area["key"])
            featured = brand["appliances"][cities.index(area) % len(brand["appliances"])]
            featured_item = appliance_by_key(featured)
            h1 = f'{brand["name"]} Repair in {area["name"]}, WA'
            lead = (
                f'{brand["name"]} repair in {area["name"]} is scheduled in your home. {area["summary"]} '
                f'On {brand["name"]} appliances, a common visit in this area is {featured_item["name"].lower()} service: {brand["notes"][featured]}'
            )
            area_faqs = [
                (f'How do I book {brand["name"]} repair in {area["name"]}?',
                 f'Call {PHONE} or book online. Say you are in {area["name"]} and name the {brand["name"]} appliance.'),
                ("What is the diagnostic fee?",
                 f'The diagnostic fee is a flat ${FEE} in {area["name"]}, applied toward an approved repair, including {brand["name"]}.'),
                ("Is there a local office?",
                 f'No. There is no USFix office in {area["name"]}. Visits are scheduled appointments.'),
            ]
            area_body = f'''<section class="page-hero">
              <div class="wrap split">
                <div>
                  {crumb_html([("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], "/" + area["slug"] if area["slug"] else "/service-areas"), (h1, None)])}
                  <p class="eyebrow"><span class="eyebrow-dot"></span> {esc(area["name"])}, {esc(area["county"])}</p>
                  <h1>{esc(h1)}</h1>
                  <p class="lede">{esc(lead)}</p>
                  <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
                  <div class="actions">{book_link("Book Service in " + area["name"])}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
                  {compact_review_strip()}
                </div>
                <div class="photo-frame">{picture(area["image"], area["alt"], eager=True)}</div>
              </div>
            </section>
            <section class="section"><div class="wrap prose">
              <h2>{esc(brand["name"])} work we schedule in {esc(area["name"])}</h2>
              <p>{esc(brand["about"][0])}</p>
              <p>{esc(area["housing"])}</p>
              <p>{esc(area["detail"])}</p>
              <h2>Appliances</h2>
              {related_links(appliance_links)}
            </div></section>'''
            pages.append(page(
                slug, f'{h1} | USFix',
                f'{brand["name"]} appliance repair in {area["name"]}, WA. {area["summary"][:120]} Flat ${FEE} diagnostic fee. Call {PHONE}.',
                h1, area_body + reviews_section(service_key=brand["key"], area_key=area["key"]) + faq_html(area_faqs) + cta_band(h1, BUSINESS["availability"]),
                area_faqs, kind="combo",
                crumbs=[("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], "/" + area["slug"] if area["slug"] else "/service-areas"), (h1, None)],
                schema_extra=[service_schema(h1, slug, f'{area["name"]}, {area["county"]}', lead[:240])],
                image=f'/images/opt/{area["image"]}-1600.jpg',
            ))
            for key in brand["appliances"]:
                combo = major_combo_slug(brand, key, area["key"])
                item = appliance_by_key(key)
                spec_h1 = f'{brand["name"]} {item["name"]} Repair in {area["name"]}, WA'
                indexed = combo in INDEXED_MAJOR_COMBOS
                lead = INDEXED_MAJOR_COMBOS[combo] if indexed else (
                    f'{brand["name"]} {item["name"].lower()} repair in {area["name"]} uses the same flat ${FEE} diagnostic fee as our Vancouver {brand["name"]} {item["name"].lower()} service. '
                    f'{brand["notes"][key]} {area["summary"]}'
                )
                combo_faqs = [
                    (f'How do I book {brand["name"]} {item["name"].lower()} repair in {area["name"]}?',
                     f'Call {PHONE} or book online and mention {area["name"]} plus the {brand["name"]} {item["name"].lower()}.'),
                    ("What is the diagnostic fee?",
                     f'The diagnostic fee is a flat ${FEE}, applied toward an approved repair.'),
                ]
                combo_body = f'''<section class="page-hero"><div class="wrap split"><div>
                  {crumb_html([("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], "/" + area["slug"] if area["slug"] else "/service-areas"), (spec_h1, None)])}
                  <h1>{esc(spec_h1)}</h1>
                  <p class="lede">{esc(lead)}</p>
                  <div class="hero-fee-banner">{icon("check")} <span><strong>${FEE} Diagnostic Fee</strong> — Applied Toward Your Approved Repair</span></div>
                  <div class="actions">{book_link("Book " + brand["name"] + " Service")}{phone_link("Call " + PHONE, "btn btn-secondary")}</div>
                  {compact_review_strip()}
                </div>
                <div class="photo-frame">{picture(APPLIANCE_PHOTOS[key], item["alt"], eager=True)}</div>
                </div></section>
                <section class="section"><div class="wrap prose">
                  <h2>Service details</h2>
                  <p>{esc(area["detail"])}</p>
                  <p>{esc(APPLIANCE_DEPTH[key]["call"])}</p>
                  {related_links([
                      (brand["name"] + " overview", "/" + brand["slug"]),
                      (f'{brand["name"]} {item["name"]} repair', "/" + major_appliance_slug(brand, key)),
                      (area["name"], "/" + area["slug"] if area["slug"] else "/service-areas"),
                  ])}
                </div></section>'''
                pages.append(page(
                    combo, f'{spec_h1} | USFix',
                    f'{spec_h1}. Flat ${FEE} diagnostic fee applied toward an approved repair. Call {PHONE}.',
                    spec_h1,
                    combo_body + reviews_section(service_key=brand["key"], area_key=area["key"]) + faq_html(combo_faqs) + cta_band(spec_h1, BUSINESS["availability"]),
                    combo_faqs, kind="combo", index=indexed, draft=not indexed,
                    crumbs=[("Home", "/"), (brand["name"], "/" + brand["slug"]), (area["name"], "/" + area["slug"] if area["slug"] else "/service-areas"), (spec_h1, None)],
                    schema_extra=[service_schema(spec_h1, combo if indexed else major_appliance_slug(brand, key), f'{area["name"]}, {area["county"]}', lead[:240])],
                    image=f'/images/opt/{APPLIANCE_PHOTOS[key]}-1600.jpg',
                    canonical_path=None if indexed else "/" + major_appliance_slug(brand, key),
                ))
    return pages


def build() -> None:
    global DIMS
    DIMS = load_dims()
    pages = [home_page()]
    pages.extend(info_pages())
    pages.extend(appliance_pages())
    pages.extend(city_pages())
    pages.extend(combo_pages())
    pages.extend(luxury_brand_pages())
    pages.extend(luxury_city_pages())
    pages.extend(luxury_combo_pages())
    pages.extend(article_pages())
    pages.extend(major_brand_pages())
    pages.extend(extra_brand_pages())
    pages.append(not_found())
    write_pages(pages)


if __name__ == "__main__":
    build()
