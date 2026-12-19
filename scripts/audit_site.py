#!/usr/bin/env python3
"""Audit generated HTML for metadata, links, images, pricing, and AI files."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def page_file(url: str) -> Path:
    if url == "/":
        return ROOT / "index.html"
    if url.startswith("/blog/") and url != "/blog":
        return ROOT / "pages" / "blog" / f"{url.split('/')[-1]}.html"
    return ROOT / "pages" / f"{url.strip('/')}.html"


def resolves(href: str) -> bool:
    slug = href.strip("/")
    if not slug:
        return True
    candidates = [ROOT / "pages" / f"{slug}.html", ROOT / slug]
    if slug.startswith("blog/"):
        candidates.append(ROOT / "pages" / "blog" / f"{slug.split('/')[-1]}.html")
    if slug.startswith("drafts/"):
        candidates.append(ROOT / "drafts" / f"{slug.removeprefix('drafts/')}.html")
    return any(path.is_file() for path in candidates)


def main() -> None:
    routes = json.loads((ROOT / "content" / "routes.json").read_text(encoding="utf-8"))
    indexed = [route for route in routes if route["index"]]
    problems: list[str] = []
    missing_links: dict[str, list[str]] = {}
    missing_images: set[str] = set()
    sizes: list[int] = []
    checked: set[str] = set()
    link_re = re.compile(r'href="(/[^"#?]*)')
    img_re = re.compile(r'(?:src|srcset)="(/images/[^" ]+)')

    for route in indexed:
        path = page_file(route["url"])
        if not path.is_file():
            problems.append(f"missing file {route['url']}")
            continue
        html = path.read_text(encoding="utf-8")
        sizes.append(len(html))
        if len(re.findall(r"<h1[ >]", html)) != 1:
            problems.append(f"{route['url']}: h1 count {len(re.findall(r'<h1[ >]', html))}")
        if 'rel="canonical" href="https://usfixservices.com' not in html:
            problems.append(f"{route['url']}: canonical")
        if "application/ld+json" not in html:
            problems.append(f"{route['url']}: schema")
        if "$120" in html:
            problems.append(f"{route['url']}: $120")
        if "G-9TWV7M6K7K" not in html:
            problems.append(f"{route['url']}: GA4")
        loads_booking_script = "/assets/usfix-booking-modal.js" in html
        if route["url"] == "/contact" and loads_booking_script:
            problems.append("contact page loads the booking script")
        if route["url"] != "/contact" and not loads_booking_script:
            problems.append(f"{route['url']}: booking script missing")
        if "data-usfix-booking" not in html and route["url"] != "/contact":
            problems.append(f"{route['url']}: no booking button")
        markdown = ROOT / "content" / "markdown" / f"{(route['url'].strip('/') or 'index')}.md"
        if not markdown.is_file():
            problems.append(f"{route['url']}: markdown missing")
        for href in link_re.findall(html):
            if href.startswith(("/images", "/assets", "/favicon")) or href in checked:
                continue
            checked.add(href)
            if not resolves(href):
                missing_links.setdefault(href, []).append(route["url"])
        for src in img_re.findall(html):
            src = src.split()[0]
            if not (ROOT / src.lstrip("/")).is_file():
                missing_images.add(src)

    drafts_bad = 0
    for route in routes:
        if not route["draft"]:
            continue
        draft = ROOT / "drafts" / f"{route['slug']}.html"
        if not draft.is_file() or "noindex" not in draft.read_text(encoding="utf-8")[:3000]:
            drafts_bad += 1

    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    sizes.sort()
    print(f"Indexed pages: {len(indexed)}")
    print(f"HTML KB min/median/max: {sizes[0] / 1024:.1f} / {sizes[len(sizes) // 2] / 1024:.1f} / {sizes[-1] / 1024:.1f}")
    print(f"Problems: {len(problems)}")
    for problem in problems[:40]:
        print(" -", problem)
    print(f"Broken internal links: {len(missing_links)}")
    for href, sources in list(missing_links.items())[:30]:
        print(" -", href, "from", sources[:2])
    print(f"Missing images: {sorted(missing_images)[:20]}")
    print(f"Drafts failing noindex: {drafts_bad}")
    print("robots search bots:", all(bot in robots for bot in ["OAI-SearchBot", "PerplexityBot", "Claude-SearchBot"]))
    print("robots training blocked:", "User-agent: GPTBot" in robots and "Disallow: /" in robots)
    print("llms $99 / $120:", "$99" in llms, "$120" in llms)
    print("sitemap urls:", (ROOT / "sitemap.xml").read_text(encoding="utf-8").count("<loc>"))
    if problems or missing_links or missing_images or drafts_bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
