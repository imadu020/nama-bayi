#!/usr/bin/env python3
"""Uji situs Nama Bayi (output build): kelengkapan halaman, JSON-LD,
ketepatan arti gabungan rangkaian, lencana Al-Qur'an, dan audit
konten terlarang (harus nol temuan)."""
import json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build as B

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
    return cond


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


# 1) jumlah nama & halaman
check(len(B.NAMES) >= 800, f"nama hanya {len(B.NAMES)} (<800)")
n_pages = [p for p in B.PAGES if p.startswith("nama/") and p.count("/nama") == 0 and p.endswith("/index.html")
           and p != "nama/index.html"]
check(len(n_pages) == len(B.NAMES), f"halaman nama {len(n_pages)} != {len(B.NAMES)}")

# 2) setiap halaman nama: JSON-LD Article + FAQPage, fakta, disclaimer footer
sample = ["muhammad", "maryam", "fatimah", "kirana", "rizky"]
for slug in sample:
    html = read(f"nama/{slug}/index.html")
    check('"@type": "Article"' in html, f"{slug}: Article LD hilang")
    check('"@type": "FAQPage"' in html, f"{slug}: FAQPage LD hilang")
    check("Arti ringkas" in html and "Asal" in html, f"{slug}: grid fakta hilang")
    check("tidak ada arti yang dikarang" in html, f"{slug}: disclaimer hilang")

# 3) lencana Al-Qur'an hanya untuk nama bertanda quran
muh = read("nama/muhammad/index.html")
check("Disebut dalam Al-Qur&#x27;an" in muh or "Disebut dalam Al-Qur'an" in muh,
      "muhammad: lencana Al-Qur'an hilang")
ali = read("nama/ali/index.html")
check("Disebut dalam Al-Qur" not in ali, "ali: lencana Al-Qur'an SALAH (Ali tidak disebut namanya di Al-Qur'an)")

# 4) ketepatan arti gabungan rangkaian contoh (hitung ulang dari data)
def combined_of(parts):
    return ", ".join(p["short"] for p in parts)

html2 = read("daftar/nama-2-kata/index.html")
for parts in B.COMBOS_2_OK[:10]:
    full = " ".join(p["name"] for p in parts)
    expect = f"Arti gabungan: {combined_of(parts)}."
    check(full in html2, f"2-kata: rangkaian {full} hilang")
    check(expect in html2, f"2-kata: arti gabungan {full} salah")
html3 = read("daftar/nama-3-kata/index.html")
for parts in B.COMBOS_3_OK[:10]:
    full = " ".join(p["name"] for p in parts)
    expect = f"Arti gabungan: {combined_of(parts)}."
    check(full in html3, f"3-kata: rangkaian {full} hilang")
    check(expect in html3, f"3-kata: arti gabungan {full} salah")
check(len(B.COMBOS_2_OK) >= 30, f"contoh 2 kata hanya {len(B.COMBOS_2_OK)}")
check(len(B.COMBOS_3_OK) >= 20, f"contoh 3 kata hanya {len(B.COMBOS_3_OK)}")
check(not B.COMBOS_2_MISS and not B.COMBOS_3_MISS,
      f"unsur rangkaian hilang dari basis: {B.COMBOS_2_MISS + B.COMBOS_3_MISS}")

# 5) sitemap & robots
sm = read("sitemap.xml")
n_urls = sm.count("<loc>")
check(n_urls >= len(B.NAMES) + 40, f"sitemap hanya {n_urls} URL")
check("nama-bayi.pages.dev" in read("robots.txt"), "robots.txt salah")

# 6) AUDIT konten terlarang — harus NOL di seluruh output situs
BANNED = [r"numerologi", r"angka keberuntungan", r"nomor keberuntungan",
          r"angka hoki", r"nomor hoki", r"\bprimbon\b", r"\bweton\b",
          r"\bneptu\b", r"\bramal", r"\bzodiak\b", r"\bshio\b",
          r"feng\s*shui", r"lucky number", r"angka mujur", r"hari baik lahir",
          r"karakter berdasarkan nama", r"kepribadian berdasarkan"]
hits = []
for dirpath, _dirs, files in os.walk(ROOT):
    if ".git" in dirpath or "__pycache__" in dirpath:
        continue
    for fn in files:
        if not fn.endswith((".html", ".js", ".xml", ".txt", ".py")):
            continue
        p = os.path.join(dirpath, fn)
        if os.path.basename(p) == "test_site.py":
            continue
        text = open(p, encoding="utf-8").read().lower()
        for pat in BANNED:
            for m in re.finditer(pat, text):
                hits.append(f"{os.path.relpath(p, ROOT)}: {pat}")
check(not hits, f"AUDIT GAGAL, temuan: {hits[:10]}")

# 7) halaman kunci ada
for p in ["index.html", "nama/index.html", "rangkaian/index.html", "asal/index.html",
          "daftar/index.html", "daftar/islami-laki-laki/index.html",
          "daftar/islami-perempuan/index.html", "daftar/dari-al-quran/index.html",
          "daftar/nama-2-kata/index.html", "daftar/nama-3-kata/index.html",
          "daftar/jawa/index.html", "daftar/modern/index.html",
          "favorit/index.html", "assets/js/favorit.js",
          "tentang/index.html", "privasi/index.html", "404.html",
          "assets/js/search-index.js", "assets/js/rangkaian-data.js",
          "assets/js/rangkaian.js", "assets/js/app.js", "assets/js/ads.js",
          "assets/css/style.css", "assets/og.png", "sitemap.xml", "robots.txt"]:
    check(os.path.exists(os.path.join(ROOT, p)), f"berkas hilang: {p}")

# 8) data generator selaras dengan basis
raw = read("assets/js/rangkaian-data.js")
data = json.loads(raw[raw.index("=") + 1:].rstrip().rstrip(";"))
check(len(data) == len(B.NAMES), "data rangkaian tidak selaras")
bym = {d["s"]: d for d in data}
for e in B.NAMES[:50]:
    check(bym[e["slug"]]["m"] == e["short"], f"arti ringkas {e['slug']} tidak selaras")

# 9) Wave 4: favorit + struktur slot iklan dalam konten
fav = read("favorit/index.html")
check("data-fav-list-nama" in fav and "data-fav-list-rangkaian" in fav,
      "favorit: wadah daftar simpanan hilang")
check("hanya di perangkat ini" in fav, "favorit: label hanya-di-perangkat hilang")
muh2 = read("nama/muhammad/index.html")
check('data-fav-nama="muhammad"' in muh2, "muhammad: tombol simpan favorit hilang")
check('data-slot="name-after-meaning"' in muh2, "muhammad: slot setelah arti hilang")
home = read("index.html")
check('data-slot="home-after-popular"' in home, "beranda: slot setelah daftar populer hilang")
check("Gratis, tanpa perlu daftar" in home, "beranda: kata gratis hilang")
lst = read("daftar/islami-laki-laki/index.html")
check('data-slot="list-mid"' in lst, "daftar: slot tengah daftar hilang")
gen = read("rangkaian/index.html")
check('data-slot="generator-below-results"' in gen, "generator: slot di bawah hasil hilang")
check("data-fav-rangkaian" in gen or "data-fav-list-rangkaian" in gen,
      "generator: fitur simpan rangkaian hilang")
adsjs = read("assets/js/ads.js")
for slot in ["page-top", "page-bottom", "home-after-popular", "name-after-meaning",
             "list-mid", "generator-below-results"]:
    check(f'"{slot}": ""' in adsjs, f"ads.js: kunci slot {slot} harus ada dan kosong (belum terdaftar)")

# 10) Wave D: pencarian dari arti + gaya serupa
def pnorm(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

arti_page = read("cari-arti/index.html")
check('id="a-q"' in arti_page and 'id="arti-results"' in arti_page and 'id="arti-count"' in arti_page,
      "cari-arti: formulir/wadah hasil pencarian arti hilang")
check(os.path.exists(os.path.join(ROOT, "assets/js/arti.js")), "berkas hilang: assets/js/arti.js")
check("/cari-arti/" in read("sitemap.xml"), "sitemap: /cari-arti/ hilang")
# indeks pencarian arti harus PERSIS mencerminkan teks arti di berkas data
idx_raw = read("assets/js/search-index.js")
idx = json.loads(idx_raw[idx_raw.index("=") + 1:].rstrip().rstrip(";"))
for kw in ["cahaya", "kuat"]:
    expect = {e["slug"] for e in B.NAMES if kw in pnorm(e["meaning"])}
    got = {d["s"] for d in idx if kw in pnorm(d["m"])}
    check(len(expect) > 0, f"kata uji '{kw}' kosong di data")
    check(expect == got, f"indeks arti '{kw}': {len(got)} != {len(expect)} dari berkas data")
# gaya serupa di halaman nama: semua tautan harus asal + gender yang sama
for slug in ["muhammad", "kirana", "rizky"]:
    html = read(f"nama/{slug}/index.html")
    m = re.search(r"Nama dengan gaya serupa.*?</section>", html, re.S)
    check(m is not None, f"{slug}: bagian gaya serupa hilang")
    if not m:
        continue
    src = B.BY_SLUG[slug]
    links = re.findall(r'href="/nama/([a-z0-9-]+)/"', m.group(0))
    check(1 <= len(links) <= 6, f"{slug}: gaya serupa {len(links)} tautan (harus 1-6)")
    check(slug not in links, f"{slug}: nama sendiri muncul di gaya serupa")
    for s2 in links:
        t = B.BY_SLUG[s2]
        check(t["origin"] == src["origin"] and t["gender"] == src["gender"],
              f"{slug}: gaya serupa {s2} asal/gender berbeda ({t['origin']}/{t['gender']})")
# generator: data memuat asal + pencari gaya ada di halaman rangkaian
check(all(d.get("o") for d in data), "data rangkaian: asal (o) harus ada di semua entri")
gen2 = read("rangkaian/index.html")
check('id="gy-form"' in gen2 and 'id="gy-results"' in gen2 and 'id="gy-list"' in gen2,
      "rangkaian: pencari gaya serupa hilang")

if fails:
    print(f"GAGAL {len(fails)} uji:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"SEMUA UJI SITUS LULUS · {len(B.NAMES)} nama · {len(B.PAGES)} halaman · audit bersih")
