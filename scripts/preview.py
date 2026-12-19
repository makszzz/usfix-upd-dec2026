#!/usr/bin/env python3
"""Local preview. Sends noindex headers because this is not production."""
from __future__ import annotations

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("X-Robots-Tag", "noindex, nofollow")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.query.find("format=markdown") != -1:
            self.serve_markdown(parsed.path)
            return
        mapped = self.map_path(parsed.path)
        if mapped is None:
            self.send_error(404, "Not found")
            return
        self.path = mapped
        super().do_GET()

    def map_path(self, path: str) -> str | None:
        path = path.split("?", 1)[0]
        if path != "/" and path.endswith("/"):
            path = path[:-1]
        if path == "/":
            return "/index.html"
        if path == "/404":
            return "/404.html"
        relative = path.lstrip("/")
        direct = ROOT / relative
        if direct.is_file():
            return path
        page = ROOT / "pages" / f"{relative}.html"
        if page.is_file():
            return f"/pages/{relative}.html"
        nested = ROOT / "pages" / relative
        if nested.with_suffix(".html").is_file():
            return "/pages/" + relative + ".html"
        blog = ROOT / "pages" / relative
        if (ROOT / "pages" / (relative + ".html")).is_file():
            return "/pages/" + relative + ".html"
        draft = ROOT / "drafts" / f"{relative.removeprefix('drafts/')}.html"
        if relative.startswith("drafts/") and draft.is_file():
            return "/" + relative if relative.endswith(".html") else f"/drafts/{relative.removeprefix('drafts/')}.html"
        return None

    def serve_markdown(self, path: str):
        if path != "/" and path.endswith("/"):
            path = path[:-1]
        name = "index.md" if path in ("", "/") else path.lstrip("/") + ".md"
        file = ROOT / "content" / "markdown" / name
        if not file.is_file():
            self.send_error(404, "Markdown not found")
            return
        data = file.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/markdown; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("Preview at http://127.0.0.1:8765")
    server.serve_forever()
