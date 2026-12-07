# Chain owed — Nama Bayi (semua langkah butuh Chrome Imad yang sudah masuk)

Build lokal selesai dan terverifikasi (990 nama · 1.051 halaman ·
semua uji lulus · audit konten bersih). Terkonfirmasi dari build:
meta verifikasi GSC belum ada, meta msvalidate Bing belum ada, dan
snippet GA4 belum ada di `head()` — ketiganya terutang di langkah
3–5 di bawah. Tidak ada langkah di bawah ini
yang bisa dilakukan dari sandbox: PAT GitHub tidak bisa membuat repo
(403) dan login Cloudflare terhalang di peramban awan. Gabungkan dengan
situs lain yang tertunda dalam SATU kali berbagi tab.

1. **GitHub:** buat repo `imadu020/nama-bayi`, push `main` lokal.
2. **Cloudflare Pages:** buat proyek `nama-bayi` lewat alur LEGACY
   ("Import an existing Git repository"). Pengaturan: branch produksi
   `main`, framework None, build command KOSONG, output `/`. Pastikan
   URL tayangnya https://nama-bayi.pages.dev (BASE di `build.py`
   mengasumsikan itu — bila nama proyek berbeda, ubah BASE di
   `build.py`, build ulang, push ulang).
3. **Google Search Console:** tambah properti, kirim `sitemap.xml`.
   Meta verifikasi GSC belum terpasang di head (token per properti) —
   tambahkan ke fungsi `head()` di `build.py`, build ulang, push ulang.
4. **Bing Webmaster:** tambah situs + sitemap (meta msvalidate juga
   belum terpasang — sama seperti langkah 3).
5. **GA4:** buat properti, pasang measurement ID sebagai snippet gtag
   di `head()` pada `build.py`, build ulang, push ulang.
6. **Adsterra:** daftarkan situs, adult OFF, buat unit Native +
   300×250 + 728×90 + Smartlink (**tanpa popunder, tanpa social bar**),
   tempel invoke key ke `assets/js/ads.js` dan URL Smartlink ke footer
   di `build.py`, build ulang, push ulang.
   *Wave 4 (7 Des 2026):* struktur slot dalam konten sudah terpasang
   dan berlabel di `ads.js` — selain `page-top`/`page-bottom`, kini ada
   `home-after-popular` (beranda, setelah daftar populer),
   `name-after-meaning` (halaman nama, setelah arti), `list-mid`
   (halaman daftar, di tengah daftar), dan `generator-below-results`
   (halaman generator, di bawah hasil). Semua kunci masih KOSONG —
   tidak ada kunci yang dikarang; isi dari pendaftaran Adsterra yang
   sama di langkah ini, lalu URL Smartlink tetap terutang untuk footer.
   Unduhan berkas: TIDAK BERLAKU — situs ini tidak punya unduhan asli,
   jadi tidak ada pola unduhan yang dibuat.
7. **IndexNow:** jalankan `python3 tools/submit_indexnow.py` setelah
   situs tayang (kunci `7d31ad9c76a0550dd119dfff09eac5cd`).
8. **Hub WebMint:** tambahkan kartu Nama Bayi (#B58900) ke
   webmintpk.pages.dev; situs saudara menambahkan Nama Bayi ke
   direktori armada mereka.
