#!/usr/bin/env python3
"""Nama Bayi — arti nama bayi Islami & Indonesia: arti (etimologi),
asal, varian, nama mirip, dan generator rangkaian nama.
Situs statis hasil generate (pola armada WebMint).
Warna: emas keras #B58900 di atas putih murni.
Data diverifikasi 7 Desember 2026.

ATURAN KUALITAS:
- Satu halaman per nama kanonis. Ejaan alternatif TIDAK menjadi
  halaman: muncul sebagai varian di halaman nama kanonis.
- Arti = etimologi yang mapan (Behind the Name, kamus nama Arab/
  klasik, KBBI dan rujukan nama Nusantara). Tidak ada arti karangan;
  bila asal-usul diperdebatkan atau tidak mapan, halaman mengatakannya.
- Situs ini hanya menyajikan arti dan asal-usul nama.
"""
import json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_names import NAMES as RAW_BASE
from data_topup import TOPUP as RAW_TOPUP

BASE = "https://nama-bayi.pages.dev"
BRAND = "Nama Bayi"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "7 Desember 2026"
ACCENT = "#B58900"


def slugify(s):
    s = unicodedata.normalize("NFD", s.strip().lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def load_names():
    by = {}
    for raw in list(RAW_BASE) + list(RAW_TOPUP):
        e = (tuple(raw) + ("",) * 7)[:7]
        name, gender, origin, meaning, short, variants, tags = (x.strip() for x in e)
        if not name or gender not in ("M", "F", "U") or not meaning:
            continue
        slug = slugify(name)
        entry = {"name": name, "slug": slug, "gender": gender, "origin": origin,
                 "meaning": meaning, "short": short,
                 "variants": [v.strip() for v in variants.split(",") if v.strip()],
                 "tags": tags}
        if slug in by:  # gabung duplikat: satukan varian
            old = by[slug]
            old["variants"] = sorted(set(old["variants"] + entry["variants"] + [name]))
            continue
        by[slug] = entry
    names = sorted(by.values(), key=lambda e: norm(e["name"]))
    for e in names:
        e["variant_links"] = [by[slugify(v)] for v in e["variants"]
                              if slugify(v) in by and slugify(v) != e["slug"]]
    return names


NAMES = load_names()
BY_SLUG = {e["slug"]: e for e in NAMES}
BY_NAME = {e["name"]: e for e in NAMES}
ORIGINS = sorted({e["origin"] for e in NAMES}, key=norm)
LETTERS = sorted({e["slug"][0].upper() for e in NAMES})
G_WORD = {"M": "laki-laki", "F": "perempuan", "U": "laki-laki dan perempuan (uniseks)"}

NAV = [("Cari Nama", "/nama/"), ("Cari dari Arti", "/cari-arti/"), ("Rangkaian Nama", "/rangkaian/"),
       ("Nama Favorit", "/favorit/"),
       ("Nama Islami", "/daftar/islami-laki-laki/"), ("Dari Al-Qur'an", "/daftar/dari-al-quran/"),
       ("Asal Nama", "/asal/"), ("Tentang", "/tentang/")]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def head(title, desc, path, ld_extra="", noindex=False):
    url = BASE + path
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebSite",
                     "name": BRAND, "url": BASE + "/",
                     "potentialAction": {"@type": "SearchAction",
                                         "target": BASE + "/nama/?q={cari}",
                                         "query-input": "required name=cari"}})
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}{canon}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="theme-color" content="#ec407a">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<header class="site-head">
  <div class="head-in">
    <a class="brand" href="/"><img class="mark" src="/logo.svg" alt="" width="38" height="38"><span>Nama <em>Bayi</em></span></a>
    <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
  </div>
</header>
<main>
<div class="ad-slot leader-slot" data-slot="page-top"></div>
"""


SISTERS = [
    ("Nomes do Brasil", "N", "#009739", "https://nomes-brasil.pages.dev", "Arti nama bayi dalam bahasa Portugis — basis nama Brasil dari armada yang sama"),
    ("Baby Names", "B", "#6A1B9A", "https://baby-names-e4f.pages.dev", "Arti nama bayi dalam bahasa Inggris — situs saudara dari basis data yang sama"),
    ("WebMint", "W", "#25FB8E", "https://webmintpk.pages.dev", "Semua situs gratis kami dalam satu tempat"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Buka →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <h2>Situs terkait</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""


# ------------------------------------------------------------ direktori armada
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire', 'https://scholarship-deadline-wire.pages.dev', 'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire', 'https://gulf-settlement-wire.pages.dev', 'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('Family Rights Atlas', 'https://family-rights-atlas.pages.dev', 'Spouse & dependant rights abroad'),
   ('CertRoute', 'https://certroute.pages.dev', 'Vaccine certificate checker'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Can I pack this food? Border checker')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire', 'https://anime-watch-order-wire.pages.dev', 'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')


DISCLAIMER = ("Arti nama di situs ini mengikuti etimologi yang mapan dalam kamus nama "
              "(seperti Behind the Name dan kamus nama Arab klasik) serta rujukan nama "
              "Nusantara. Bila asal-usul sebuah nama diperdebatkan para ahli, halamannya "
              "mengatakan itu terus terang — tidak ada arti yang dikarang.")


def foot(with_directory=False):
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
{ directory() if with_directory else ''}
<footer class="site-foot">
  <div class="foot-in">
  <p><strong>{BRAND}</strong> — arti, asal, dan varian {len(NAMES)} nama bayi. Diverifikasi {CHECKED}.</p>
  <p class="small">{DISCLAIMER}</p>
  <p class="small"><a href="/tentang/">Tentang</a> · <a href="/privasi/">Privasi</a> · <a href="/#all-our-websites">Semua situs kami</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/favorit.js" defer></script>
</body>
</html>
"""


def breadcrumb_ld(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p}
                                for i, (n, p) in enumerate(items)]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'


def page(title, desc, path, body, ld_extra="", scripts=""):
    html = head(title, desc, path, ld_extra) + body + foot(with_directory=(path == "/"))
    if scripts:
        html = html.replace("</body>", scripts + "\n</body>")
    return html


def name_card(e):
    return (f'<a class="card" href="/nama/{e["slug"]}/">'
            f'<span><span class="tag">{esc(e["origin"])}</span><span class="tag plain">{esc(G_WORD[e["gender"]].split(" (")[0])}</span></span>'
            f'<span class="card-title">{esc(e["name"])}</span>'
            f'<span class="card-ex">{esc(e["meaning"][:130])}…</span>'
            f'<span class="card-go">Lihat arti nama →</span></a>')


def similar_names(e, limit=8):
    same_origin = [x for x in NAMES if x["slug"] != e["slug"] and x["origin"] == e["origin"] and x["gender"] == e["gender"]]
    same_letter = [x for x in NAMES if x["slug"] != e["slug"] and x["slug"][0] == e["slug"][0]
                   and x["gender"] == e["gender"] and x not in same_origin]
    var_slugs = {v["slug"] for v in e["variant_links"]}
    pool = [x for x in same_origin if x["slug"] not in var_slugs][:4] + \
           [x for x in same_letter if x["slug"] not in var_slugs][:4]
    return pool[:limit]


def name_len(e):
    return len(e["name"].replace(" ", ""))


def style_matches(e, limit=6):
    """Nama bergaya serupa: asal dan jenis kelamin yang sama, diurutkan
    menurut kesamaan huruf awal lalu kedekatan jumlah huruf. Ini murni
    kemiripan gaya penulisan nama — bukan penilaian tentang pemilik
    nama, dan bukan pula urutan popularitas."""
    var_slugs = {v["slug"] for v in e["variant_links"]}
    pool = [x for x in NAMES if x["slug"] != e["slug"] and x["origin"] == e["origin"]
            and x["gender"] == e["gender"] and x["slug"] not in var_slugs]
    pool.sort(key=lambda x: (x["slug"][0] != e["slug"][0],
                             abs(name_len(x) - name_len(e)), norm(x["name"])))
    return pool[:limit]


# ------------------------------------------------------------ rangkaian contoh
# Contoh rangkaian yang lazim di Indonesia. Setiap unsur HARUS ada di
# basis data; build memperingatkan unsur yang hilang dan melewatinya.
COMBOS_2 = [
    ("Muhammad", "Rizky"), ("Muhammad", "Akbar"), ("Ahmad", "Fauzan"),
    ("Muhammad", "Ilham"), ("Muhammad", "Fikri"), ("Ahmad", "Hidayat"),
    ("Rizky", "Pratama"), ("Rizky", "Ramadhan"), ("Rizky", "Firmansyah"),
    ("Dimas", "Prasetyo"), ("Galih", "Prasetyo"), ("Bagus", "Prasetyo"),
    ("Bima", "Prasetyo"), ("Satria", "Wijaya"), ("Gilang", "Ramadhan"),
    ("Eko", "Prasetyo"), ("Reza", "Pratama"), ("Alfarizi", "Rahman"),
    ("Nur", "Hidayah"), ("Nur", "Fadilah"), ("Nur", "Lestari"),
    ("Dewi", "Lestari"), ("Dewi", "Anggraini"), ("Putri", "Ayu"),
    ("Putri", "Maharani"), ("Cantika", "Kirana"), ("Kirana", "Maharani"),
    ("Intan", "Permata"), ("Salsabila", "Zahra"), ("Ayu", "Lestari"),
    ("Ayu", "Utami"), ("Jelita", "Anggun"), ("Berlian", "Intan"),
    ("Permata", "Intan"), ("Kusuma", "Ayu"), ("Ananda", "Kirana"),
]
COMBOS_3 = [
    ("Muhammad", "Rizky", "Pratama"), ("Muhammad", "Rizky", "Ramadhan"),
    ("Ahmad", "Fauzan", "Akbar"), ("Muhammad", "Ilham", "Ramadhan"),
    ("Muhammad", "Fikri", "Ramadhan"), ("Muhammad", "Akbar", "Maulana"),
    ("Rizky", "Dwi", "Pratama"), ("Galih", "Dwi", "Prasetyo"),
    ("Eko", "Dwi", "Prasetyo"), ("Reza", "Dwi", "Pratama"),
    ("Dimas", "Rizky", "Pratama"), ("Bagus", "Dwi", "Prasetyo"),
    ("Bima", "Satria", "Wijaya"), ("Satria", "Dwi", "Wijaya"),
    ("Gilang", "Rizky", "Ramadhan"),
    ("Dewi", "Ayu", "Lestari"), ("Putri", "Ayu", "Lestari"),
    ("Nur", "Hidayah", "Lestari"), ("Nur", "Fadilah", "Rahmawati"),
    ("Cantika", "Kirana", "Maharani"), ("Ananda", "Kirana", "Utami"),
    ("Kusuma", "Ayu", "Lestari"), ("Intan", "Berlian", "Permata"),
    ("Putri", "Cantika", "Kirana"), ("Ayu", "Kirana", "Utami"),
    ("Dewi", "Kirana", "Lestari"), ("Nur", "Fadilah", "Utami"),
]


def resolve_combos(combos):
    ok, missing = [], []
    for combo in combos:
        parts = [BY_NAME.get(n) for n in combo]
        if all(parts):
            ok.append(parts)
        else:
            missing.append(combo)
    return ok, missing


COMBOS_2_OK, COMBOS_2_MISS = resolve_combos(COMBOS_2)
COMBOS_3_OK, COMBOS_3_MISS = resolve_combos(COMBOS_3)


def combo_html(parts):
    full = " ".join(p["name"] for p in parts)
    combined = ", ".join(p["short"] for p in parts)
    links = " + ".join(f'<a href="/nama/{p["slug"]}/">{esc(p["name"])}</a>' for p in parts)
    unsur = ",".join(p["slug"] for p in parts)
    return (f'<div class="combo-card"><div class="combo-name">{esc(full)}</div>'
            f'<p class="combo-parts">{links}</p>'
            f'<p class="combo-meaning">Arti gabungan: {esc(combined)}.</p>'
            f'<p><button type="button" class="fav-btn" data-fav-rangkaian '
            f'data-nama-lengkap="{esc(full)}" data-arti="{esc(combined)}" data-unsur="{unsur}">'
            f'♡ Simpan rangkaian ini</button></p></div>')


def combos_with(e):
    out = []
    for parts in COMBOS_2_OK + COMBOS_3_OK:
        if any(p["slug"] == e["slug"] for p in parts):
            out.append(parts)
    return out[:4]


PAGES = {}


def search_box(placeholder="Contoh: Muhammad, Zahra, Kirana…"):
    return f"""<form class="searchbox" action="/nama/" method="get" role="search">
  <label for="q">Cari nama bayi</label>
  <div class="searchrow">
    <input id="q" name="q" type="search" autocomplete="off" placeholder="{placeholder}">
    <button type="submit">Cari</button>
  </div>
  <div id="search-results" class="search-results" aria-live="polite"></div>
</form>"""


# ------------------------------------------------------------------ beranda
islami_m = [e for e in NAMES if e["gender"] == "M" and ("islami" in e["tags"] or "quran" in e["tags"])]
islami_f = [e for e in NAMES if e["gender"] == "F" and ("islami" in e["tags"] or "quran" in e["tags"])]
quran_names = [e for e in NAMES if "quran" in e["tags"]]
modern_names = [e for e in NAMES if "modern" in e["tags"]]
jawa_names = [e for e in NAMES if e["origin"] in ("Jawa", "Sunda")]
pop_m = [BY_NAME[n] for n in ("Muhammad", "Ahmad", "Rizky", "Ibrahim", "Yusuf", "Pratama", "Galih", "Satria") if n in BY_NAME]
pop_f = [BY_NAME[n] for n in ("Maryam", "Fatimah", "Khadijah", "Aisyah", "Zahra", "Kirana", "Salsabila", "Cantika") if n in BY_NAME]

FAQ_ITEMS = [
    ("Apa itu rangkaian nama?",
     "Rangkaian nama adalah gabungan dua atau tiga nama yang disusun menjadi satu nama lengkap — kebiasaan yang sangat lazim di Indonesia. Setiap unsur rangkaian punya arti sendiri, dan arti keseluruhan nama adalah gabungan arti unsur-unsurnya. Di halaman Rangkaian Nama, Anda bisa membuat rangkaian sendiri dan membaca arti gabungannya."),
    ("Dari mana arti nama di situs ini berasal?",
     "Dari etimologi yang mapan dalam kamus nama (Behind the Name, kamus nama Arab klasik) dan rujukan nama Nusantara. Bila para ahli berbeda pendapat tentang asal sebuah nama, halaman nama itu menyatakannya — kami tidak mengarang arti."),
    ("Apakah nama-nama dari Al-Qur'an ditandai khusus?",
     f"Ya. {len(quran_names)} nama di basis kami bertanda khusus 'disebut dalam Al-Qur'an' — nama tokoh yang disebut namanya secara eksplisit di dalam Al-Qur'an, seperti Muhammad, Maryam, Ibrahim, dan Yusuf. Nama Islami lain yang tidak disebut secara eksplisit tetap kami sediakan dengan tanda 'Islami'."),
    ("Apa fokus situs ini?",
     "Hanya arti dan asal-usul nama, disajikan sejelas mungkin: arti lengkap, arti ringkas, asal bahasa/budaya, varian ejaan, nama-nama mirip, dan contoh rangkaian. Itu saja — tanpa tambahan apa pun."),
]
FAQ_LD = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_ITEMS]}, ensure_ascii=False) + '</script>')
FAQ_HTML = "<section class=\"page-section\">\n  <span class=\"eyebrow\">Sering Diajukan</span>\n  <h2>Pertanyaan yang sering diajukan</h2>\n" + "".join(
    f"  <h3>{esc(q)}</h3>\n  <p>{esc(a)}</p>\n" for q, a in FAQ_ITEMS) + "</section>"

PAGES["index.html"] = page(
    "Nama Bayi — Arti Nama Bayi Islami & Indonesia, Plus Rangkaian Nama",
    f"Cari arti {len(NAMES)} nama bayi: nama Islami laki-laki dan perempuan, nama dari Al-Qur'an, nama Jawa dan Indonesia — lengkap dengan asal, varian, dan generator rangkaian nama 2–3 kata beserta arti gabungannya.",
    "/", f"""
<section class="hero hero-home on-deep">
  <span class="kicker">{len(NAMES)} nama · {len(ORIGINS)} asal · {len(quran_names)} nama dari Al-Qur'an</span>
  <h1>Arti <span class="hl">nama bayi</span> untuk buah hati Anda.</h1>
  <p class="lede">Ketik sebuah nama dan temukan artinya dalam hitungan detik — arti lengkap, asal-usul, varian ejaan, dan nama yang mirip. Semua arti mengikuti etimologi yang mapan, tanpa karangan. <strong>Gratis, tanpa perlu daftar.</strong></p>
  <div class="hero-search">
    {search_box()}
  </div>
  <div class="proof-row">
    <div class="stat"><span class="stat-num">{len(NAMES)}</span><span class="stat-label">nama terverifikasi</span></div>
    <div class="stat"><span class="stat-num">{len(ORIGINS)}</span><span class="stat-label">asal bahasa &amp; budaya</span></div>
    <div class="stat"><span class="stat-num">{len(quran_names)}</span><span class="stat-label">nama dari Al-Qur'an</span></div>
    <div class="stat"><span class="stat-num">{len(COMBOS_2_OK) + len(COMBOS_3_OK)}</span><span class="stat-label">contoh rangkaian nama</span></div>
  </div>
  <p class="small">Batasan yang jujur: basis kami berisi {len(NAMES)} nama yang sudah diverifikasi — belum semua nama di Indonesia ada di sini, dan untuk nama yang asal-usulnya diperdebatkan para ahli, halamannya menyatakan itu apa adanya.</p>
  <p class="small">Pencarian cepat: <a href="/nama/muhammad/">Muhammad</a> · <a href="/nama/maryam/">Maryam</a> · <a href="/nama/rizky/">Rizky</a> · <a href="/nama/kirana/">Kirana</a> · <a href="/nama/salsabila/">Salsabila</a></p>
  <div class="hero-visual">
    <p class="panel-label">Contoh dari basis kami</p>
    <div class="hero-panel">
      <div class="hero-visual-grid">
        {name_card(BY_NAME['Muhammad'])}
        {combo_html(COMBOS_3_OK[0])}
      </div>
    </div>
  </div>
</section>
<section class="band band-tint after-hero">
  <span class="eyebrow">Generator Rangkaian</span>
  <h2>Buat rangkaian nama</h2>
  <p>Gabungkan 2–3 nama menjadi nama lengkap untuk buah hati Anda — arti gabungannya dihitung langsung dari arti setiap unsurnya.</p>
  <p><a class="btn" href="/rangkaian/">Buka Generator Rangkaian Nama →</a></p>
  <div class="combo-grid">
    {''.join(combo_html(p) for p in COMBOS_3_OK[:3])}
  </div>
</section>
<section class="page-section">
  <span class="eyebrow">Cari dari Arti</span>
  <h2>Cari nama dari artinya</h2>
  <p>Sudah tahu arti yang Anda inginkan untuk buah hati? Balik cara mencarinya: ketik kata artinya — misalnya cahaya, kuat, atau sabar — dan lihat semua nama yang arti resminya mengandung kata itu.</p>
  <p><a class="btn" href="/cari-arti/">Cari Nama dari Artinya →</a></p>
</section>
<section class="band band-tint">
  <span class="eyebrow">Nama Islami</span>
  <h2>Nama Islami yang banyak dicari</h2>
  <div class="cards">
    {''.join(name_card(e) for e in pop_m + pop_f)}
  </div>
</section>
<div class="ad-slot" data-slot="home-after-popular"></div>
<section class="page-section">
  <span class="eyebrow">Nama Favorit</span>
  <h2>Nama favorit Anda</h2>
  <p>Nama dan rangkaian yang Anda simpan tersimpan <strong>hanya di perangkat ini</strong> — tanpa akun, tanpa dikirim ke mana pun. Buka kembali kapan saja lewat halaman <a href="/favorit/">Nama Favorit</a>.</p>
  <div class="cards" data-fav-list-nama></div>
  <div class="combo-grid" data-fav-list-rangkaian></div>
</section>
<section class="band band-tint">
  <span class="eyebrow">Daftar Nama</span>
  <h2>Daftar untuk memilih nama</h2>
  <div class="cards">
    <a class="card" href="/daftar/islami-laki-laki/"><span class="card-title">Nama Islami laki-laki</span><span class="card-ex">{len(islami_m)} nama bayi laki-laki Islami, dari nama para nabi sampai nama Arab klasik dan modern.</span><span class="card-go">Lihat daftar →</span></a>
    <a class="card" href="/daftar/islami-perempuan/"><span class="card-title">Nama Islami perempuan</span><span class="card-ex">{len(islami_f)} nama bayi perempuan Islami, dari Maryam dan Fatimah sampai nama Arab modern.</span><span class="card-go">Lihat daftar →</span></a>
    <a class="card" href="/daftar/dari-al-quran/"><span class="card-title">Nama dari Al-Qur'an</span><span class="card-ex">{len(quran_names)} nama tokoh yang disebut namanya secara eksplisit dalam Al-Qur'an.</span><span class="card-go">Lihat daftar →</span></a>
    <a class="card" href="/daftar/nama-2-kata/"><span class="card-title">Rangkaian 2 kata</span><span class="card-ex">{len(COMBOS_2_OK)} contoh rangkaian dua kata beserta arti gabungannya.</span><span class="card-go">Lihat contoh →</span></a>
    <a class="card" href="/daftar/nama-3-kata/"><span class="card-title">Rangkaian 3 kata</span><span class="card-ex">{len(COMBOS_3_OK)} contoh rangkaian tiga kata beserta arti gabungannya.</span><span class="card-go">Lihat contoh →</span></a>
    <a class="card" href="/daftar/jawa/"><span class="card-title">Nama Jawa & Sunda</span><span class="card-ex">{len(jawa_names)} nama dari budaya Jawa dan Sunda — dari Wahyu dan Laras sampai Kirana dan Galih.</span><span class="card-go">Lihat daftar →</span></a>
    <a class="card" href="/daftar/modern/"><span class="card-title">Nama modern</span><span class="card-ex">{len(modern_names)} nama yang populer pada penamaan masa kini di Indonesia.</span><span class="card-go">Lihat daftar →</span></a>
    <a class="card" href="/asal/"><span class="card-title">Nama menurut asal</span><span class="card-ex">Arab, Jawa, Sanskerta, Ibrani, Persia, Sunda, dan lainnya — telusuri nama dari akarnya.</span><span class="card-go">Lihat asal nama →</span></a>
  </div>
</section>
<section class="page-section">
  <span class="eyebrow">Telusuri</span>
  <h2>Telusuri dari A sampai Z</h2>
  <p class="az">{' · '.join(f'<a href="/huruf/{l.lower()}/">{l}</a>' for l in LETTERS)}</p>
</section>
{FAQ_HTML}
<section class="band band-deep on-deep">
  <span class="eyebrow">Nama Bayi</span>
  <h2>Arti nama bayi, tanpa karangan.</h2>
  <p>Cari arti nama buah hati Anda dari {len(NAMES)} nama terverifikasi — lengkap dengan asal, varian, dan rangkaian nama beserta arti gabungannya.</p>
  <p><a class="btn white" href="/nama/">Cari Nama Bayi →</a></p>
  <p class="small">Batasan yang jujur: basis kami berisi {len(NAMES)} nama yang sudah diverifikasi — belum semua nama di Indonesia ada di sini, dan arti yang asal-usulnya diperdebatkan para ahli dinyatakan apa adanya di halamannya.</p>
</section>
""", FAQ_LD, scripts='<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/app.js" defer></script>')

# ------------------------------------------------------------------ halaman nama
for e in NAMES:
    g_word = G_WORD[e["gender"]]
    letter = e["slug"][0].upper()
    variants_html = ""
    if e["variants"]:
        chips = []
        for v in e["variants"]:
            vs = slugify(v)
            if vs in BY_SLUG and vs != e["slug"]:
                chips.append(f'<a class="tag" href="/nama/{vs}/">{esc(v)}</a>')
            else:
                chips.append(f'<span class="tag plain">{esc(v)}</span>')
        variants_html = f'<h2>Varian dan ejaan lain</h2><p>{" ".join(chips)}</p>'
    badges = ""
    if "quran" in e["tags"]:
        badges += '<span class="tag">Disebut dalam Al-Qur\'an</span> '
    if "islami" in e["tags"]:
        badges += '<span class="tag plain">Nama Islami</span> '
    if "modern" in e["tags"]:
        badges += '<span class="tag plain">Nama modern</span>'
    badges_html = f'<p>{badges}</p>' if badges else ""
    sims = similar_names(e)
    sims_html = ""
    if sims:
        sims_html = ('<section><h2>Nama yang mirip</h2><div class="cards">' +
                     "".join(name_card(x) for x in sims) + "</div></section>")
    gaya = style_matches(e)
    gaya_html = ""
    if gaya:
        gaya_html = ('<section><h2>Nama dengan gaya serupa</h2>'
                     f'<p>Nama-nama berikut berbagi asal yang sama ({esc(e["origin"])}), sama-sama untuk {esc(g_word)}, '
                     'dan mirip dari segi huruf awal serta panjang nama. Ini murni kemiripan gaya penulisan nama — '
                     'silakan pilih yang paling Anda sukai bunyinya.</p>'
                     '<div class="cards">' + "".join(name_card(x) for x in gaya) + "</div></section>")
    my_combos = combos_with(e)
    combos_html = ""
    if my_combos:
        combos_html = ('<section><h2>Contoh rangkaian dengan nama ' + esc(e["name"]) + '</h2>'
                       '<div class="combo-grid">' + "".join(combo_html(p) for p in my_combos) + "</div>"
                       '<p><a href="/rangkaian/">Buat rangkaian lain dengan generator →</a></p></section>')
    faq = [
        (f"Apa arti nama {e['name']}?",
         f"{e['name']} berarti {e['meaning']}. Nama ini untuk {g_word} dan berasal dari {e['origin']}."),
        (f"Nama {e['name']} berasal dari mana?",
         f"{e['name']} berasal dari {e['origin']}. " + (e["meaning"][0].upper() + e["meaning"][1:] if e["meaning"] else "")),
        (f"Nama {e['name']} untuk laki-laki atau perempuan?",
         f"{e['name']} adalah nama untuk {g_word}."),
    ]
    if "quran" in e["tags"]:
        faq.append((f"Apakah nama {e['name']} disebut dalam Al-Qur'an?",
                    f"Ya. {e['name']} termasuk nama yang disebut namanya secara eksplisit dalam Al-Qur'an."))
    faq_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False) + '</script>')
    article_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Article",
        "headline": f"Arti nama {e['name']}",
        "description": e["meaning"],
        "mainEntityOfPage": BASE + f"/nama/{e['slug']}/"}, ensure_ascii=False) + '</script>')
    crumb = breadcrumb_ld([(BRAND, "/"), ("Cari Nama", "/nama/"),
                           (f"Nama berawalan {letter}", f"/huruf/{letter.lower()}/"),
                           (e["name"], f"/nama/{e['slug']}/")])
    body = f"""
<nav class="crumbs"><a href="/">Beranda</a> › <a href="/nama/">Cari Nama</a> › <a href="/huruf/{letter.lower()}/">Nama berawalan {letter}</a> › <strong>{esc(e['name'])}</strong></nav>
<section class="hero">
  <span class="kicker">Arti nama</span>
  <h1>{esc(e['name'])}</h1>
  {badges_html}
  <p class="lede">{esc(e['meaning'])}</p>
  <p><button type="button" class="fav-btn" data-fav-nama="{e['slug']}">♡ Simpan sebagai nama favorit</button>
  <span class="small">Tersimpan hanya di perangkat ini.</span></p>
</section>
<div class="fact-grid">
  <div class="fact"><div class="f-label">Arti ringkas</div><div class="f-value">{esc(e['short'])}</div></div>
  <div class="fact"><div class="f-label">Asal</div><div class="f-value"><a href="/asal/{slugify(e['origin'])}/">{esc(e['origin'])}</a></div></div>
  <div class="fact"><div class="f-label">Untuk</div><div class="f-value">{esc(g_word)}</div></div>
  <div class="fact"><div class="f-label">Huruf</div><div class="f-value">{len(e['name'].replace(' ', ''))} huruf · berawalan {letter}</div></div>
</div>
<section>
  <h2>Arti nama {esc(e['name'])}</h2>
  <p>{esc(e['name'])} adalah nama untuk {esc(g_word)} yang berasal dari {esc(e['origin'])} dan berarti {esc(e['meaning'])}. Nama ini satu dari {len(NAMES)} nama dalam basis kami — setiap arti diverifikasi dari kamus nama dan rujukan etimologi, tanpa karangan.</p>
  {variants_html}
</section>
<div class="ad-slot" data-slot="name-after-meaning"></div>
<section>
  <h2>Pertanyaan tentang nama {esc(e['name'])}</h2>
  {''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in faq)}
</section>
{combos_html}
{gaya_html}
{sims_html}
"""
    PAGES[f"nama/{e['slug']}/index.html"] = page(
        f"Arti Nama {e['name']} — asal {e['origin']}, varian & rangkaian nama",
        f"{e['name']}: {e['meaning']}. Nama untuk {g_word}, asal {e['origin']}. Lihat varian ejaan, nama mirip, dan contoh rangkaian dengan nama {e['name']}.",
        f"/nama/{e['slug']}/", body, faq_ld + article_ld + crumb)

# ------------------------------------------------------------------ cari / telusuri
PAGES["nama/index.html"] = page(
    "Cari Nama Bayi — semua nama dari A sampai Z | Nama Bayi",
    f"Cari di antara {len(NAMES)} nama bayi berdasarkan nama, jenis kelamin, asal, atau huruf awal. Hasil langsung, lengkap dengan arti dan asal setiap nama.",
    "/nama/", f"""
<section class="hero">
  <span class="kicker">Basis lengkap · {len(NAMES)} nama</span>
  <h1>Cari <span class="hl">nama bayi</span></h1>
  <p class="lede">Cari berdasarkan nama, atau saring menurut jenis kelamin, asal, dan huruf awal. Pencarian tidak peka huruf besar-kecil dan menemukan juga varian ejaan.</p>
  <p class="small">Mencari dari artinya, bukan dari nama? Gunakan <a href="/cari-arti/">pencarian dari arti</a> — ketik kata seperti "cahaya" atau "kuat" dan temukan nama yang mengandung arti itu.</p>
  {search_box()}
  <div class="filters">
    <label>Jenis kelamin
      <select id="f-gender"><option value="">Semua</option><option value="M">Laki-laki</option><option value="F">Perempuan</option><option value="U">Uniseks</option></select></label>
    <label>Asal
      <select id="f-asal"><option value="">Semua</option>{''.join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in ORIGINS)}</select></label>
    <label>Huruf awal
      <select id="f-huruf"><option value="">Semua</option>{''.join(f'<option value="{l}">{l}</option>' for l in LETTERS)}</select></label>
  </div>
  <p id="filter-count" class="small"></p>
  <div id="filter-results" class="cards"></div>
</section>
<section>
  <h2>Semua nama dari A sampai Z</h2>
  <p class="az">{' · '.join(f'<a href="/huruf/{l.lower()}/">{l}</a>' for l in LETTERS)}</p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Cari Nama", "/nama/")]),
    scripts='<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/app.js" defer></script>')

# ------------------------------------------------------------------ huruf
for L in LETTERS:
    group = [e for e in NAMES if e["slug"][0].upper() == L]
    PAGES[f"huruf/{L.lower()}/index.html"] = page(
        f"Nama Bayi Berawalan Huruf {L} — arti nama | Nama Bayi",
        f"{len(group)} nama bayi berawalan huruf {L}, lengkap dengan arti, asal, dan varian setiap nama.",
        f"/huruf/{L.lower()}/", f"""
<section class="hero">
  <span class="kicker">Huruf {L} · {len(group)} nama</span>
  <h1>Nama berawalan <span class="hl">{L}</span></h1>
  <p class="lede">Semua nama dalam basis kami yang berawalan huruf {L} — ketuk sebuah nama untuk melihat arti lengkapnya.</p>
</section>
<div class="cards">{''.join(name_card(e) for e in group)}</div>
<section><h2>Huruf lain</h2>
<p class="az">{' · '.join(f'<a href="/huruf/{l.lower()}/">{l}</a>' for l in LETTERS)}</p></section>
""", breadcrumb_ld([(BRAND, "/"), (f"Nama berawalan {L}", f"/huruf/{L.lower()}/")]))

# ------------------------------------------------------------------ asal
asal_groups = {o: [e for e in NAMES if e["origin"] == o] for o in ORIGINS}
PAGES["asal/index.html"] = page(
    "Nama Menurut Asal — Arab, Jawa, Sanskerta, Ibrani, dan lainnya | Nama Bayi",
    "Telusuri nama bayi menurut asalnya: Arab, Jawa, Sanskerta, Ibrani, Persia, Sunda, Melayu, dan lainnya.",
    "/asal/", f"""
<section class="hero">
  <span class="kicker">{len(ORIGINS)} asal nama</span>
  <h1>Nama menurut <span class="hl">asal</span></h1>
  <p class="lede">Nama-nama bayi di Indonesia lahir dari banyak bahasa dan budaya. Pilih satu asal dan jelajahi nama-nama yang lahir darinya.</p>
</section>
<div class="cards">
{''.join(f'<a class="card" href="/asal/{slugify(o)}/"><span class="card-title">Nama asal {esc(o)}</span><span class="card-ex">{len(g)} nama dalam basis — contoh: {", ".join(esc(x["name"]) for x in g[:4])}.</span><span class="card-go">Jelajahi →</span></a>' for o, g in sorted(asal_groups.items(), key=lambda kv: -len(kv[1])))}
</div>
""", breadcrumb_ld([(BRAND, "/"), ("Asal Nama", "/asal/")]))
for o, g in asal_groups.items():
    PAGES[f"asal/{slugify(o)}/index.html"] = page(
        f"Nama Bayi Asal {o} — arti nama | Nama Bayi",
        f"{len(g)} nama bayi asal {o} dengan arti, jenis kelamin, dan varian ejaan.",
        f"/asal/{slugify(o)}/", f"""
<section class="hero">
  <span class="kicker">Asal {esc(o)} · {len(g)} nama</span>
  <h1>Nama asal <span class="hl">{esc(o)}</span></h1>
  <p class="lede">Semua nama dalam basis kami yang berasal dari {esc(o)} — ketuk sebuah nama untuk melihat arti lengkap, varian, dan contoh rangkaiannya.</p>
</section>
<div class="cards">{''.join(name_card(e) for e in g)}</div>
""", breadcrumb_ld([(BRAND, "/"), ("Asal Nama", "/asal/"), (f"Asal {o}", f"/asal/{slugify(o)}/")]))

# ------------------------------------------------------------------ daftar
def list_page(slug, title, desc, kicker, lede, group, extra=""):
    items_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "ItemList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1,
                             "url": BASE + f"/nama/{e['slug']}/", "name": e["name"]}
                            for i, e in enumerate(group)]}, ensure_ascii=False) + '</script>')
    half = (len(group) + 1) // 2
    return page(title, desc, f"/daftar/{slug}/", f"""
<section class="hero">
  <span class="kicker">{kicker}</span>
  <h1>{esc(title.split(' — ')[0].split(' | ')[0])}</h1>
  <p class="lede">{lede}</p>
</section>
{extra}
<div class="cards">{''.join(name_card(e) for e in group[:half])}</div>
<div class="ad-slot" data-slot="list-mid"></div>
<div class="cards">{''.join(name_card(e) for e in group[half:])}</div>
""", items_ld + breadcrumb_ld([(BRAND, "/"), (title.split(' — ')[0], f"/daftar/{slug}/")]))

PAGES["daftar/islami-laki-laki/index.html"] = list_page(
    "islami-laki-laki",
    "Nama Bayi Islami Laki-Laki — arti nama | Nama Bayi",
    f"{len(islami_m)} nama bayi laki-laki Islami dengan arti dan asal — dari nama para nabi dan sahabat sampai nama Arab klasik dan modern.",
    f"{len(islami_m)} nama Islami laki-laki",
    "Nama-nama bayi laki-laki yang lekat dengan tradisi Islam: nama para nabi, para sahabat, dan nama Arab bermakna baik — setiap nama dengan arti dan asal-usulnya.",
    islami_m)
PAGES["daftar/islami-perempuan/index.html"] = list_page(
    "islami-perempuan",
    "Nama Bayi Islami Perempuan — arti nama | Nama Bayi",
    f"{len(islami_f)} nama bayi perempuan Islami dengan arti dan asal — dari Maryam dan Fatimah sampai nama Arab modern.",
    f"{len(islami_f)} nama Islami perempuan",
    "Nama-nama bayi perempuan yang lekat dengan tradisi Islam: Maryam, Fatimah, Khadijah, Aisyah, dan ratusan nama Arab bermakna baik lainnya.",
    islami_f)
PAGES["daftar/dari-al-quran/index.html"] = list_page(
    "dari-al-quran",
    "Nama Bayi dari Al-Qur'an — nama yang disebut dalam Al-Qur'an | Nama Bayi",
    f"{len(quran_names)} nama tokoh yang disebut namanya secara eksplisit dalam Al-Qur'an, lengkap dengan arti dan kisahnya.",
    f"{len(quran_names)} nama dari Al-Qur'an",
    "Nama-nama ini istimewa: pemiliknya disebut namanya secara eksplisit di dalam Al-Qur'an — para nabi, Maryam, Zaid, Luqman, dan lainnya.",
    quran_names)
PAGES["daftar/modern/index.html"] = list_page(
    "modern",
    "Nama Bayi Modern — nama yang populer masa kini | Nama Bayi",
    f"{len(modern_names)} nama bayi modern yang populer pada penamaan masa kini di Indonesia, dengan arti dan asalnya.",
    f"{len(modern_names)} nama modern",
    "Nama-nama yang sedang populer di kalangan orang tua muda Indonesia — termasuk nama modern yang arti asalnya kami nyatakan terus terang bila belum mapan dalam kamus nama.",
    modern_names)
PAGES["daftar/jawa/index.html"] = list_page(
    "jawa",
    "Nama Bayi Jawa & Sunda — arti nama | Nama Bayi",
    f"{len(jawa_names)} nama bayi dari budaya Jawa dan Sunda dengan arti dan asal-usulnya.",
    f"{len(jawa_names)} nama Jawa & Sunda",
    "Nama-nama dari tanah Jawa dan Sunda: Wahyu, Laras, Kirana, Galih, Asep, Euis, dan banyak lagi — warisan penamaan Nusantara yang tetap hidup.",
    jawa_names)

def combo_list_page(slug, title, desc, kicker, lede, combos):
    half = (len(combos) + 1) // 2
    cards = "".join(combo_html(p) for p in combos[:half])
    cards2 = "".join(combo_html(p) for p in combos[half:])
    return page(title, desc, f"/daftar/{slug}/", f"""
<section class="hero">
  <span class="kicker">{kicker}</span>
  <h1>{esc(title.split(' — ')[0])}</h1>
  <p class="lede">{lede}</p>
</section>
<div class="combo-grid">{cards}</div>
<div class="ad-slot" data-slot="list-mid"></div>
<div class="combo-grid">{cards2}</div>
<section>
  <h2>Buat rangkaian Anda sendiri</h2>
  <p>Contoh di atas hanya sebagian kecil. Dengan generator rangkaian, Anda bisa menyusun kombinasi dari {len(NAMES)} nama dalam basis kami dan membaca arti gabungannya seketika.</p>
  <p><a class="btn" href="/rangkaian/">Buka Generator Rangkaian Nama →</a></p>
</section>
""", breadcrumb_ld([(BRAND, "/"), (title.split(' — ')[0], f"/daftar/{slug}/")]))

PAGES["daftar/nama-2-kata/index.html"] = combo_list_page(
    "nama-2-kata",
    "Rangkaian Nama Bayi 2 Kata — contoh & arti gabungan | Nama Bayi",
    f"{len(COMBOS_2_OK)} contoh rangkaian nama bayi dua kata yang lazim di Indonesia, lengkap dengan arti gabungan setiap rangkaian.",
    f"{len(COMBOS_2_OK)} rangkaian 2 kata",
    "Rangkaian dua kata adalah bentuk nama lengkap yang paling lazim di Indonesia. Setiap contoh di bawah disertai arti gabungannya — gabungan arti kedua unsurnya.",
    COMBOS_2_OK)
PAGES["daftar/nama-3-kata/index.html"] = combo_list_page(
    "nama-3-kata",
    "Rangkaian Nama Bayi 3 Kata — contoh & arti gabungan | Nama Bayi",
    f"{len(COMBOS_3_OK)} contoh rangkaian nama bayi tiga kata yang lazim di Indonesia, lengkap dengan arti gabungan setiap rangkaian.",
    f"{len(COMBOS_3_OK)} rangkaian 3 kata",
    "Rangkaian tiga kata memberi ruang arti yang lebih kaya: nama depan, nama tengah, dan nama akhir yang saling melengkapi. Setiap contoh disertai arti gabungannya.",
    COMBOS_3_OK)

LIST_LINKS = [("islami-laki-laki", "Nama Islami laki-laki"), ("islami-perempuan", "Nama Islami perempuan"),
              ("dari-al-quran", "Nama dari Al-Qur'an"), ("nama-2-kata", "Rangkaian 2 kata"),
              ("nama-3-kata", "Rangkaian 3 kata"), ("jawa", "Nama Jawa & Sunda"), ("modern", "Nama modern")]
PAGES["daftar/index.html"] = page(
    "Daftar Nama Bayi — semua daftar pilihan | Nama Bayi",
    "Semua daftar pilihan nama bayi: Islami laki-laki, Islami perempuan, dari Al-Qur'an, rangkaian 2 kata, rangkaian 3 kata, Jawa & Sunda, dan modern.",
    "/daftar/", f"""
<section class="hero">
  <span class="kicker">Daftar pilihan</span>
  <h1>Daftar <span class="hl">nama bayi</span></h1>
  <p class="lede">Pilih daftar sesuai kebutuhan Anda — setiap daftar berisi nama-nama dengan arti lengkap di halamannya masing-masing.</p>
</section>
<div class="cards">
{''.join(f'<a class="card" href="/daftar/{s}/"><span class="card-title">{esc(t)}</span><span class="card-go">Lihat daftar →</span></a>' for s, t in LIST_LINKS)}
</div>
""", breadcrumb_ld([(BRAND, "/"), ("Daftar Nama", "/daftar/")]))

# ------------------------------------------------------------------ rangkaian
PAGES["rangkaian/index.html"] = page(
    "Generator Rangkaian Nama Bayi — susun 2–3 kata & arti gabungannya | Nama Bayi",
    "Susun rangkaian nama bayi 2 atau 3 kata dari basis nama Islami dan Indonesia kami — arti gabungannya dihitung langsung dari arti setiap nama. Gratis, langsung di peramban Anda.",
    "/rangkaian/", f"""
<section class="hero">
  <span class="kicker">Generator rangkaian nama</span>
  <h1>Rangkaian <span class="hl">nama bayi</span></h1>
  <p class="lede">Pilih jenis kelamin dan jumlah kata, lalu tekan tombolnya. Generator menyusun rangkaian dari {len(NAMES)} nama dalam basis kami, dan arti gabungannya dihitung langsung dari arti setiap unsur — bukan karangan.</p>
</section>
<section class="checker">
  <div class="gen-controls">
    <label>Untuk
      <select id="g-gender"><option value="M">Laki-laki</option><option value="F">Perempuan</option></select></label>
    <label>Jumlah kata
      <select id="g-count"><option value="2">2 kata</option><option value="3" selected>3 kata</option></select></label>
    <label>Huruf awal nama depan (opsional)
      <select id="g-letter"><option value="">Semua</option>{''.join(f'<option value="{l}">{l}</option>' for l in LETTERS)}</select></label>
  </div>
  <p><button class="btn" id="g-go" type="button">Buat Rangkaian Baru</button></p>
  <div id="g-results" class="combo-grid"></div>
  <p class="small">Setiap unsur rangkaian terhubung ke halaman artinya — ketuk nama unsur untuk membaca arti lengkap dan asal-usulnya. Rangkaian yang Anda sukai bisa disimpan dengan tombol "Simpan rangkaian ini" — tersimpan hanya di perangkat ini.</p>
</section>
<div class="ad-slot" data-slot="generator-below-results"></div>
<section>
  <h2>Nama dengan gaya serupa</h2>
  <p>Sudah punya satu nama yang Anda sukai gayanya? Ketik nama itu di sini — kami tampilkan nama lain dengan asal dan jenis kelamin yang sama, serta huruf awal dan panjang nama yang mirip. Ini murni kemiripan gaya penulisan nama, silakan pilih yang paling Anda sukai bunyinya.</p>
  <form class="searchbox" id="gy-form">
    <label for="gy-q">Nama yang Anda sukai</label>
    <div class="searchrow">
      <input id="gy-q" list="gy-list" type="search" autocomplete="off" placeholder="Contoh: Muhammad, Kirana, Rizky…">
      <datalist id="gy-list">{''.join(f'<option value="{esc(e["name"])}">' for e in NAMES)}</datalist>
      <button type="submit">Lihat Gaya Serupa</button>
    </div>
  </form>
  <p id="gy-count" class="small" aria-live="polite"></p>
  <div id="gy-results" class="cards"></div>
</section>
<section>
  <h2>Rangkaian favorit Anda</h2>
  <div class="combo-grid" data-fav-list-rangkaian></div>
  <p class="small">Semua simpanan favorit ada di halaman <a href="/favorit/">Nama Favorit</a>.</p>
</section>
<section>
  <h2>Contoh rangkaian 3 kata</h2>
  <div class="combo-grid">{''.join(combo_html(p) for p in COMBOS_3_OK[:6])}</div>
  <p><a href="/daftar/nama-3-kata/">Semua contoh rangkaian 3 kata →</a> · <a href="/daftar/nama-2-kata/">Contoh rangkaian 2 kata →</a></p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Rangkaian Nama", "/rangkaian/")]),
    scripts='<script src="/assets/js/rangkaian-data.js" defer></script><script src="/assets/js/rangkaian.js" defer></script>')

# ------------------------------------------------------------------ cari dari arti
PAGES["cari-arti/index.html"] = page(
    "Cari Nama dari Artinya — ketik arti, temukan namanya | Nama Bayi",
    f"Balik cara mencari nama bayi: ketik kata arti yang Anda inginkan — misalnya cahaya, kuat, atau sabar — dan temukan semua nama yang arti resminya mengandung kata itu, dari {len(NAMES)} nama terverifikasi.",
    "/cari-arti/", f"""
<section class="hero">
  <span class="kicker">Pencarian dari arti · {len(NAMES)} nama</span>
  <h1>Cari nama dari <span class="hl">artinya</span></h1>
  <p class="lede">Biasanya orang mencari arti dari sebuah nama. Di sini sebaliknya: ketik kata arti yang Anda cari, dan kami tampilkan semua nama yang arti resminya mengandung kata itu. Jumlah hasil dihitung langsung dari teks arti setiap nama dalam basis kami — bukan angka karangan.</p>
  <form class="searchbox" action="/cari-arti/" method="get" role="search">
    <label for="a-q">Kata arti yang dicari</label>
    <div class="searchrow">
      <input id="a-q" name="q" type="search" autocomplete="off" placeholder="Contoh: cahaya, kuat, sabar, bulan…">
      <button type="submit">Cari dari Arti</button>
    </div>
  </form>
  <p class="small">Coba juga: <a href="/cari-arti/?q=cahaya">cahaya</a> · <a href="/cari-arti/?q=kuat">kuat</a> · <a href="/cari-arti/?q=sabar">sabar</a> · <a href="/cari-arti/?q=bulan">bulan</a> · <a href="/cari-arti/?q=damai">damai</a></p>
  <p id="arti-count" class="small" aria-live="polite"></p>
  <div id="arti-results" class="cards"></div>
</section>
<section>
  <h2>Bagaimana pencarian ini bekerja</h2>
  <p>Setiap nama di situs ini punya teks arti resmi yang diverifikasi dari kamus nama. Pencarian ini memeriksa teks arti itu kata demi kata: nama tampil sebagai hasil hanya bila arti resminya memang mengandung kata yang Anda ketik. Bila sebuah kata tidak muncul di arti nama mana pun, hasilnya kosong — kami tidak mengarang kecocokan.</p>
  <p>Mencari dari namanya langsung? Gunakan <a href="/nama/">pencarian nama</a> biasa, atau susun nama lengkap dengan <a href="/rangkaian/">generator rangkaian nama</a>.</p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Cari dari Arti", "/cari-arti/")]),
    scripts='<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/arti.js" defer></script>')

# ------------------------------------------------------------------ nama favorit
PAGES["favorit/index.html"] = page(
    "Nama Favorit — nama & rangkaian simpanan Anda | Nama Bayi",
    "Nama bayi dan rangkaian nama yang Anda simpan sebagai favorit — tersimpan hanya di perangkat ini, tanpa akun dan tanpa pendaftaran.",
    "/favorit/", f"""
<section class="hero">
  <span class="kicker">Nama favorit</span>
  <h1>Nama <span class="hl">favorit</span> Anda</h1>
  <p class="lede">Semua nama dan rangkaian yang Anda simpan ada di sini. Simpanan ini <strong>hanya ada di perangkat ini</strong> (di penyimpanan peramban Anda) — tidak ada akun, tidak dikirim ke server, dan hilang bila Anda menghapus data peramban. Gratis, seperti seluruh situs ini.</p>
</section>
<section>
  <h2>Nama yang Anda simpan</h2>
  <div class="cards" data-fav-list-nama></div>
</section>
<section>
  <h2>Rangkaian yang Anda simpan</h2>
  <div class="combo-grid" data-fav-list-rangkaian></div>
</section>
<section>
  <h2>Belum menemukan nama yang pas?</h2>
  <p><a class="btn" href="/nama/">Cari di antara {len(NAMES)} nama →</a> <a class="btn dark" href="/rangkaian/">Buat rangkaian nama →</a></p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Nama Favorit", "/favorit/")]),
    scripts='<script src="/assets/js/search-index.js" defer></script>')

# ------------------------------------------------------------------ tentang / privasi / 404
PAGES["tentang/index.html"] = page(
    "Tentang Nama Bayi — cara kami menyusun basis arti nama",
    "Bagaimana Nama Bayi meneliti dan memverifikasi arti, asal, dan varian setiap nama — serta sumber yang kami pakai.",
    "/tentang/", f"""
<section class="hero">
  <span class="kicker">Tentang</span>
  <h1>Tentang <span class="hl">Nama Bayi</span></h1>
  <p class="lede">Situs arti nama bayi berbahasa Indonesia — cepat di ponsel, jujur isinya, dan fokus pada satu hal: arti dan asal-usul nama.</p>
</section>
<section>
  <h2>Aturan kami</h2>
  <ul class="notes">
    <li><strong>Etimologi yang sebenarnya.</strong> Setiap arti mengikuti kamus nama yang mapan (Behind the Name, kamus nama Arab klasik) dan rujukan nama Nusantara. Bila asal-usul diperdebatkan, halamannya mengatakan itu.</li>
    <li><strong>Satu halaman per nama.</strong> Ejaan alternatif (Rizki/Rizky, Taufik/Taufiq) tampil sebagai varian di dalam halaman nama kanonis — tidak ada halaman duplikat.</li>
    <li><strong>Tanda Al-Qur'an yang hati-hati.</strong> Tanda 'disebut dalam Al-Qur'an' hanya untuk nama yang memang disebut namanya secara eksplisit di dalam Al-Qur'an. Nama Islami lain tidak kami beri tanda itu.</li>
    <li><strong>Arti gabungan yang jujur.</strong> Arti rangkaian nama selalu merupakan gabungan arti unsur-unsurnya, dihitung dari data — tidak ditambah-tambahi.</li>
    <li><strong>Fokus tunggal.</strong> Situs ini hanya menyajikan arti dan asal-usul nama.</li>
    <li><strong>Ringan dan tanpa daftar.</strong> Tanpa akun, tanpa aplikasi: cari, temukan, selesai.</li>
  </ul>
  <p>Saat ini basis kami berisi <strong>{len(NAMES)} nama</strong> dari {len(ORIGINS)} asal — dan terus bertambah nama demi nama, dengan verifikasi. Diverifikasi {CHECKED}.</p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Tentang", "/tentang/")]))

PAGES["privasi/index.html"] = page(
    "Privasi — Nama Bayi",
    "Kebijakan privasi Nama Bayi: apa yang kami kumpulkan (hampir tidak ada), pencarian, dan iklan.",
    "/privasi/", f"""
<section class="hero">
  <span class="kicker">Privasi</span>
  <h1>Kebijakan <span class="hl">privasi</span></h1>
</section>
<section>
  <h2>Pokok-pokoknya</h2>
  <ul class="notes">
    <li>Nama Bayi <strong>tidak punya akun pengguna</strong> dan tidak meminta nama, e-mail, atau nomor telepon Anda.</li>
    <li>Pencarian nama dan generator rangkaian berjalan <strong>di peramban Anda sendiri</strong>: apa yang Anda ketik tidak dikirim ke kami.</li>
    <li>Nama dan rangkaian favorit yang Anda simpan tersimpan <strong>hanya di perangkat Anda sendiri</strong> (penyimpanan lokal peramban / localStorage) — kami tidak menerima, melihat, atau menyimpan daftar favorit Anda di server mana pun.</li>
    <li>Kami memakai statistik kunjungan anonim (halaman apa yang dibuka) untuk memutuskan nama apa yang perlu ditambahkan.</li>
    <li>Bila iklan diaktifkan, iklan akan dilayani oleh jaringan iklan (Adsterra) yang dapat memakai cookie-nya sendiri sesuai kebijakannya. Ruang iklan di situs ini kosong sampai saat itu.</li>
    <li>Tautan ke situs lain (jaringan situs gratis kami) menuju halaman dengan kebijakan masing-masing.</li>
  </ul>
  <p class="small">Halaman diverifikasi {CHECKED}.</p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Privasi", "/privasi/")]))

PAGES["404.html"] = head(
    "Halaman tidak ditemukan — Nama Bayi",
    "Halaman ini tidak ada. Cari nama bayi untuk melihat artinya.",
    "/404.html", noindex=True) + f"""
<section class="hero">
  <span class="kicker">Galat 404</span>
  <h1>Nama itu tidak ada <span class="hl">di sini</span></h1>
  <p class="lede">Halaman yang Anda cari tidak tersedia — tetapi namanya mungkin ada. Coba cari:</p>
  {search_box()}
  <p><a class="btn" href="/nama/">Lihat semua {len(NAMES)} nama</a></p>
</section>
""" + foot() + '<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/app.js" defer></script>'


# ------------------------------------------------------------------ keluaran
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    for combo in COMBOS_2_MISS + COMBOS_3_MISS:
        print("PERINGATAN: unsur rangkaian tidak ada di basis:", " ".join(combo))
    for path, html in PAGES.items():
        write(path, html)
    # indeks pencarian (JS)
    idx = [{"n": e["name"], "s": e["slug"], "g": e["gender"], "o": e["origin"],
            "m": e["meaning"], "v": [norm(v) for v in e["variants"]]} for e in NAMES]
    write("assets/js/search-index.js",
          "window.NAMA_INDEX = " + json.dumps(idx, ensure_ascii=False) + ";\n")
    # data generator rangkaian (JS): semua nama + arti ringkas
    rdata = [{"n": e["name"], "s": e["slug"], "g": e["gender"], "o": e["origin"], "m": e["short"]} for e in NAMES]
    write("assets/js/rangkaian-data.js",
          "window.RANGKAIAN_DATA = " + json.dumps(rdata, ensure_ascii=False) + ";\n")
    # sitemap
    urls = ["/", "/nama/", "/cari-arti/", "/rangkaian/", "/favorit/", "/asal/", "/daftar/", "/tentang/", "/privasi/",
            "/daftar/islami-laki-laki/", "/daftar/islami-perempuan/", "/daftar/dari-al-quran/",
            "/daftar/nama-2-kata/", "/daftar/nama-3-kata/", "/daftar/jawa/", "/daftar/modern/"]
    urls += [f"/huruf/{l.lower()}/" for l in LETTERS]
    urls += [f"/asal/{slugify(o)}/" for o in ORIGINS]
    urls += [f"/nama/{e['slug']}/" for e in NAMES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{BASE}{u}</loc></url>" for u in urls]
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    write("site.webmanifest", json.dumps({
        "name": BRAND, "short_name": BRAND, "start_url": "/", "display": "standalone",
        "background_color": "#ffffff", "theme_color": ACCENT,
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    print(f"OK: {len(PAGES)} halaman · {len(NAMES)} nama · {len(ORIGINS)} asal · sitemap {len(urls)} URL")
    print(f"Rangkaian contoh: 2 kata {len(COMBOS_2_OK)} · 3 kata {len(COMBOS_3_OK)}")


if __name__ == "__main__":
    main()
