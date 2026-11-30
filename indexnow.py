#!/usr/bin/env python3
"""Ping IndexNow (Bing, Yandex, Seznam, Naver…) with only the URLs whose content changed in the last build.
Run after pushing: python3 indexnow.py  (reads indexnow-changed.txt written by build.py)"""
import json, urllib.request, sys
KEY = "7f3c9a1e5b2d4c8f9a6e0b1d2c3f4a5e"; HOST = "maldivesscore.pages.dev"
urls = [u.strip() for u in open("indexnow-changed.txt") if u.strip()] if len(sys.argv) < 2 else sys.argv[1:]
if not urls: print("indexnow: nothing changed"); sys.exit()
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls[:10000]}).encode()
ok = False
for ep in ("https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow", "https://yandex.com/indexnow"):
    try:
        r = urllib.request.urlopen(urllib.request.Request(ep, body, {"Content-Type": "application/json; charset=utf-8"}), timeout=30)
        print("indexnow", ep, r.status, len(urls), "urls"); ok = ok or r.status in (200, 202)
    except Exception as e: print("indexnow", ep, "error", e)
if ok and len(sys.argv) < 2: open("indexnow-changed.txt", "w").write("")
