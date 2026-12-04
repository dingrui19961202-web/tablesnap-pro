#!/usr/bin/env python3
"""Verify all 30 HTTPS URLs on tablesnappro.xyz return HTTP 200, then submit all 30 URLs to IndexNow (Bing/Yandex/DuckDuckGo/ChatGPT)."""
import json
import re
import time
import urllib.error
import urllib.request

KEY = "e8b4f2a9c7d14e6b9a3c5f1e8d2b4a7c"
KEY_URL = f"https://tablesnappro.xyz/{KEY}.txt"
HEADERS = {"User-Agent": "TableSnapStudio-IndexNow/1.0"}

# 1. Wait for GitHub Pages deploy of the IndexNow key file
ready = False
for i in range(15):
    try:
        req = urllib.request.Request(KEY_URL + f"?cb={int(time.time())}", headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as r:
            txt = r.read().decode("utf-8").strip()
            if r.status == 200 and txt == KEY:
                print(f"IndexNow key file LIVE on attempt {i+1}: {KEY_URL}")
                ready = True
                break
    except Exception as e:
        print(f"Attempt {i+1}: waiting for GitHub Pages ({e})")
    time.sleep(5)

if not ready:
    raise SystemExit("Timed out waiting for IndexNow key file.")

# 2. Fetch live sitemap.xml and verify all 30 URLs return HTTP 200
sm_req = urllib.request.Request(f"https://tablesnappro.xyz/sitemap.xml?cb={int(time.time())}", headers=HEADERS)
with urllib.request.urlopen(sm_req, timeout=15) as r:
    sm = r.read().decode("utf-8")
urls = re.findall(r"<loc>(.*?)</loc>", sm)
ok = 0
for u in urls:
    req = urllib.request.Request(u, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as r:
        if r.status == 200:
            ok += 1
        else:
            print("FAIL:", u, r.status)
print(f"VERIFIED LIVE HTTPS SITEMAP: {ok}/{len(urls)} URLs returned HTTP 200!")

# 3. Push all URLs via IndexNow API (universal endpoint + Bing endpoint)
payload = json.dumps({
    "host": "tablesnappro.xyz",
    "key": KEY,
    "keyLocation": KEY_URL,
    "urlList": urls
}).encode("utf-8")

for endpoint in ("https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow"):
    req = urllib.request.Request(
        endpoint,
        data=payload,
        headers={**HEADERS, "Content-Type": "application/json; charset=utf-8"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            print(f"INDEXNOW {endpoint} -> HTTP {r.status} {r.read().decode('utf-8', 'ignore')[:160]}")
    except urllib.error.HTTPError as e:
        print(f"INDEXNOW {endpoint} -> HTTP {e.code} {e.read().decode('utf-8', 'ignore')[:160]}")
