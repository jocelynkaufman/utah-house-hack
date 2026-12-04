#!/usr/bin/env python3
"""Tell Bing (and other IndexNow engines) which utahhousehack.com pages changed.

Usage:
  indexnow-submit.py --all                   # every URL in sitemap.xml
  indexnow-submit.py FILE [FILE ...]          # changed files from a git diff
  add --dry-run to print the URLs without sending

Run automatically by .github/workflows/indexnow.yml on every push to main.
Google does not use IndexNow; this is for Bing/Copilot, Yandex, Naver, Seznam.
"""
import json, os, re, sys, urllib.request, urllib.error

HOST = "utahhousehack.com"
KEY = "6f681d12adbbf0245f1b5d4ef18285a2"
KEY_FILE = f"{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sitemap_urls():
    with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as f:
        return re.findall(r"<loc>\s*(.*?)\s*</loc>", f.read())


def is_noindex(path):
    try:
        with open(os.path.join(ROOT, path), encoding="utf-8", errors="ignore") as f:
            head = f.read(20000).lower()
    except FileNotFoundError:
        return False  # deleted page: still worth telling Bing it changed
    return bool(re.search(r'<meta[^>]+name=["\']robots["\'][^>]*noindex', head))


def file_to_url(path):
    path = path.strip().lstrip("./")
    if not path.endswith("index.html") or path.startswith(("_", ".")):
        return None
    if is_noindex(path):
        return None
    d = path[: -len("index.html")]
    return f"https://{HOST}/{d}"


def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    if not args:
        print("nothing to submit")
        return 0
    if "--all" in args or KEY_FILE in args or ("sitemap.xml" in args and len(args) == 1):
        urls = sitemap_urls()
    else:
        urls = sorted({u for u in (file_to_url(p) for p in args) if u})
    if not urls:
        print("no indexable pages changed")
        return 0
    print(f"{len(urls)} URL(s):")
    for u in urls:
        print("  ", u)
    if dry:
        return 0
    body = json.dumps({
        "host": HOST,
        "key": KEY,
        "keyLocation": f"https://{HOST}/{KEY_FILE}",
        "urlList": urls[:10000],
    }).encode()
    req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow response:", r.status)
            return 0 if r.status in (200, 202) else 1
    except urllib.error.HTTPError as e:
        print("IndexNow error:", e.code, e.read()[:300])
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
