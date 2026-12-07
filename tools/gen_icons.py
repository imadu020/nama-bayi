#!/usr/bin/env python3
"""Buat favicon, ikon PWA, dan gambar OG Nama Bayi (PIL).
Warna merek: emas keras #B58900 di atas putih murni."""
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


def icon(size):
    img = Image.new("RGB", (size, size), GOLD)
    d = ImageDraw.Draw(img)
    f = font(int(size * 0.62))
    d.text((size / 2, size / 2), "N", font=f, fill=WHITE, anchor="mm")
    return img


for name, size in [("favicon-16.png", 16), ("favicon-32.png", 32),
                   ("apple-touch-icon.png", 180), ("icon-192.png", 192),
                   ("icon-512.png", 512)]:
    icon(size).save(os.path.join(ROOT, name))

# OG 1200x630
og = Image.new("RGB", (1200, 630), WHITE)
d = ImageDraw.Draw(og)
d.rectangle([0, 0, 1200, 26], fill=GOLD)
d.rectangle([0, 604, 1200, 630], fill=GOLD)
d.rounded_rectangle([70, 90, 230, 250], radius=28, fill=GOLD)
d.text((150, 170), "N", font=font(120), fill=WHITE, anchor="mm")
d.text((270, 130), "Nama Bayi", font=font(74), fill=INK)
d.text((272, 225), "Arti nama bayi Islami & Indonesia", font=font(46), fill=GOLD)
d.text((70, 330), "Arti, asal, dan varian nama — plus generator", font=font(34), fill=INK)
d.text((70, 380), "rangkaian nama 2–3 kata dengan arti gabungannya,", font=font(34), fill=INK)
d.text((70, 430), "dari etimologi yang mapan, tanpa karangan.", font=font(34), fill=INK)
d.text((70, 520), "nama-bayi.pages.dev", font=font(30), fill=GOLD)
og.save(os.path.join(ROOT, "assets", "og.png"))
print("icons + og.png OK")
