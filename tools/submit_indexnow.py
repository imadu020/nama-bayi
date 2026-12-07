#!/usr/bin/env python3
"""Kirim semua URL sitemap Nama Bayi ke IndexNow. Jalankan HANYA
setelah situs tayang dan berkas kunci bisa dijangkau di akar situs."""
import re, urllib.request, json
BASE = "https://nama-bayi.pages.dev"
KEY = "7d31ad9c76a0550dd119dfff09eac5cd"
sm = urllib.request.urlopen(BASE + "/sitemap.xml", timeout=30).read().decode()
urls = re.findall(r"<loc>(.*?)</loc>", sm)
payload = {"host": "nama-bayi.pages.dev", "key": KEY,
           "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow",
                             data=json.dumps(payload).encode(),
                             headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("IndexNow:", r.status, len(urls), "URL terkirim")
