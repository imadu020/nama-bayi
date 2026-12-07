#!/usr/bin/env python3
"""Buat favicon, ikon PWA, dan gambar OG Nama Bayi (PIL).

Logo: huruf "N" geometris (dua batang + diagonal) di atas lengkung
buaian, putih di atas ubin emas keras #B58900 — digambar dari bentuk
vektor yang sama dengan logo.svg / favicon.svg (tanpa teks font).
PNG/ICO kecil dirender dari favicon.svg lewat render_icons.py armada;
skrip ini menjaga OG tetap sejalan dengan mark baru.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOLD = (181, 137, 0)
WHITE = (255, 255, 255)
INK = (34, 26, 8)


def font(size, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def mark(size):
    """Mark geometris pada grid 64: ubin emas, N putih, lengkung buaian."""
    ss = 4  # supersample agar tepi halus
    S = size * ss
    k = S / 64.0
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=14 * k, fill=GOLD + (255,))
    d.rectangle([17 * k, 14 * k, 23.5 * k, 40 * k], fill=WHITE + (255,))
    d.rectangle([40.5 * k, 14 * k, 47 * k, 40 * k], fill=WHITE + (255,))
    d.polygon([(23.5 * k, 14 * k), (30 * k, 14 * k), (40.5 * k, 33.5 * k),
               (40.5 * k, 40 * k), (34 * k, 40 * k), (23.5 * k, 20.5 * k)],
              fill=WHITE + (255,))
    # lengkung buaian: bezier kuadratik (15.5,46.5) (32,56.5) (48.5,46.5)
    pts = []
    for i in range(33):
        t = i / 32.0
        x = (1 - t) ** 2 * 15.5 + 2 * (1 - t) * t * 32 + t ** 2 * 48.5
        y = (1 - t) ** 2 * 46.5 + 2 * (1 - t) * t * 56.5 + t ** 2 * 46.5
        pts.append((x * k, y * k))
    d.line(pts, fill=WHITE + (255,), width=max(1, round(4.5 * k)), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = 2.25 * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=WHITE + (255,))
    return img.resize((size, size), Image.LANCZOS).convert("RGB")


# OG 1200x630 — mark baru menggantikan ubin "N" font lama
og = Image.new("RGB", (1200, 630), WHITE)
d = ImageDraw.Draw(og)
d.rectangle([0, 0, 1200, 26], fill=GOLD)
d.rectangle([0, 604, 1200, 630], fill=GOLD)
og.paste(mark(160), (70, 90))
d.text((270, 130), "Nama Bayi", font=font(74), fill=INK)
d.text((272, 225), "Arti nama bayi Islami & Indonesia", font=font(46), fill=GOLD)
d.text((70, 330), "Arti, asal, dan varian nama — plus generator", font=font(34), fill=INK)
d.text((70, 380), "rangkaian nama 2–3 kata dengan arti gabungannya,", font=font(34), fill=INK)
d.text((70, 430), "dari etimologi yang mapan, tanpa karangan.", font=font(34), fill=INK)
d.text((70, 520), "nama-bayi.pages.dev", font=font(30), fill=GOLD)
og.save(os.path.join(ROOT, "assets", "og.png"))
print("og.png OK (mark geometris baru)")
