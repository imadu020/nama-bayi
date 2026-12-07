# Nama Bayi

Arti nama bayi Islami & Indonesia — basis data nama berbahasa Indonesia:
arti (etimologi yang mapan), asal, varian ejaan, nama mirip, dan
**generator rangkaian nama** 2–3 kata dengan arti gabungan yang dihitung
dari arti setiap unsurnya.

- **990 nama** (567 laki-laki · 377 perempuan · 46 uniseks), 19 asal
  (Arab, Jawa, Sanskerta, Ibrani, Persia, Sunda, Melayu, …)
- **55 nama bertanda "disebut dalam Al-Qur'an"** — hanya nama yang
  disebut namanya secara eksplisit di dalam Al-Qur'an
- 1.051 halaman statis hasil generate · warna merek emas keras `#B58900`
- **Nama favorit**: simpan nama & rangkaian favorit di perangkat
  pengunjung sendiri (localStorage, tanpa akun) — halaman `/favorit/`
- Fokus situs hanya arti dan asal-usul nama

## Struktur

- `data_names.py` — basis nama asli (594 nama, diperbaiki dari
  penulisan pertama yang terputus: kurung daftar diperbaiki,
  3 duplikat digabung)
- `data_topup.py` — data tambahan (396 nama): rentang M–Z, huruf
  C/O/P/V/X, blok Jawa/Sunda/Melayu/Indonesia, komponen rangkaian
- `build.py` — generator situs (pola armada WebMint)
- `assets/` — CSS/JS (pencarian instan, generator rangkaian, pemuat iklan)
- `tools/gen_icons.py` — favicon/ikon/OG · `tools/submit_indexnow.py`
- `tests/test_site.py` + `tests/test_js.mjs` — uji build, pencarian,
  generator, dan audit konten

## Membangun & menguji

```sh
python3 build.py
python3 tools/gen_icons.py
python3 tests/test_site.py
node tests/test_js.mjs
```

## Status

Lokal selesai dan terverifikasi; belum tayang. Langkah konsol yang
masih terutang ada di `CHAIN_OWED.md`.
