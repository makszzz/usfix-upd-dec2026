#!/usr/bin/env python3
"""Submit indexable URLs to IndexNow (Bing, Yandex, and partners).

Usage:
    python3 scripts/indexnow_submit.py --key YOUR_INDEXNOW_KEY

The key file must also be hosted at https://usfixservices.com/<key>.txt before
search engines will accept submissions. Generate a key in Bing Webmaster Tools.
This script only submits; it never claims that indexing succeeded.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://usfixservices.com"
ENDPOINT = "https://api.indexnow.org/indexnow"


def main() -> None:
    parser = argparse.ArgumentParser(description="Submit the USFix sitemap URLs to IndexNow.")
    parser.add_argument("--key", required=True, help="IndexNow key from Bing Webmaster Tools")
    parser.add_argument("--dry-run", action="store_true", help="Print the payload without submitting")
    args = parser.parse_args()

    routes = json.loads((ROOT / "content" / "routes.json").read_text(encoding="utf-8"))
    urls = [ORIGIN + "/" if route["url"] == "/" else ORIGIN + route["url"] for route in routes if route["index"]]
    payload = {
        "host": "usfixservices.com",
        "key": args.key,
        "keyLocation": f"{ORIGIN}/{args.key}.txt",
        "urlList": urls,
    }
    print(f"{len(urls)} indexable URLs ready for IndexNow.")
    if args.dry_run:
        print(json.dumps(payload, indent=2)[:1200])
        return
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        print(f"IndexNow response: HTTP {response.status}")
        print("A 200 or 202 response means the request was accepted, not that pages are indexed.")


if __name__ == "__main__":
    sys.exit(main())
