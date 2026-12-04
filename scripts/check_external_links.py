#!/usr/bin/env python3
"""Report external links on the site that do not load (advisory; always exits 0).

Collects every absolute http(s) URL from the root HTML pages and data/site-data.js,
requests each one, and prints a GitHub Actions warning for each failure.
"""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UA = "Mozilla/5.0 (compatible; raise-site-link-check)"
SKIP = ("mailto:",)


def urls() -> list[str]:
    found: set[str] = set()
    for page in ROOT.glob("*.html"):
        found.update(re.findall(r'(?:href|src)="(https?://[^"]+)"', page.read_text(encoding="utf-8")))
    text = (ROOT / "data/site-data.js").read_text(encoding="utf-8")
    data = json.loads(text[text.index("{"): text.rindex("}") + 1])
    for pub in data.get("publications", []):
        found.add(pub["url"])
        found.update(r["url"] for r in pub.get("resources", []))
    for project in data.get("projects", []):
        link = project.get("link") or {}
        if str(link.get("url", "")).startswith("http"):
            found.add(link["url"])
    return sorted(u.replace("&amp;", "&") for u in found)


def check(url: str) -> tuple[str, str]:
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=25) as resp:
                return url, str(resp.status)
        except urllib.error.HTTPError as err:
            if method == "GET" or err.code not in (403, 405, 429, 501):
                return url, str(err.code)
        except Exception as err:  # noqa: BLE001 - report any network failure
            if method == "GET":
                return url, type(err).__name__
    return url, "unknown"


def main() -> None:
    results = list(ThreadPoolExecutor(max_workers=12).map(check, urls()))
    bad = [(u, s) for u, s in results if not s.startswith(("2", "3"))]
    for url, status in bad:
        print(f"::warning title=Link check {status}::{url}")
    print(f"checked {len(results)} external links, {len(bad)} did not load")


if __name__ == "__main__":
    main()
