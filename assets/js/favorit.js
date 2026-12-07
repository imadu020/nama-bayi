/* Nama Bayi — "Nama favorit": simpan nama & rangkaian favorit.
   Semua simpanan HANYA ada di perangkat pengunjung sendiri
   (localStorage peramban) — tidak dikirim ke server mana pun,
   tidak butuh akun. Logika inti (FavCore) bisa diuji di Node. */
var FavCore = (function () {
  var KEY_NAMA = "namabayi-favorit-nama";
  var KEY_RANGKAIAN = "namabayi-favorit-rangkaian";
  function read(store, key) {
    try {
      var raw = store.getItem(key);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (e) { return []; }
  }
  function write(store, key, arr) {
    try { store.setItem(key, JSON.stringify(arr)); } catch (e) { /* mode privat dll. */ }
  }
  function daftarNama(store) { return read(store, KEY_NAMA); }
  function isNama(store, slug) { return daftarNama(store).indexOf(slug) >= 0; }
  // Balik status simpan nama; kembalikan true bila sekarang tersimpan.
  function toggleNama(store, slug) {
    var a = daftarNama(store);
    var i = a.indexOf(slug);
    if (i >= 0) { a.splice(i, 1); write(store, KEY_NAMA, a); return false; }
    a.push(slug); write(store, KEY_NAMA, a); return true;
  }
  function daftarRangkaian(store) { return read(store, KEY_RANGKAIAN); }
  function isRangkaian(store, namaLengkap) {
    return daftarRangkaian(store).some(function (r) { return r.nama === namaLengkap; });
  }
  // item: {nama: "Nama Lengkap", arti: "arti gabungan", unsur: [slug, ...]}
  function toggleRangkaian(store, item) {
    var a = daftarRangkaian(store);
    var i = -1;
    for (var k = 0; k < a.length; k++) { if (a[k].nama === item.nama) { i = k; break; } }
    if (i >= 0) { a.splice(i, 1); write(store, KEY_RANGKAIAN, a); return false; }
    a.push({ nama: item.nama, arti: item.arti || "", unsur: item.unsur || [] });
    write(store, KEY_RANGKAIAN, a); return true;
  }
  return { KEY_NAMA: KEY_NAMA, KEY_RANGKAIAN: KEY_RANGKAIAN,
           daftarNama: daftarNama, isNama: isNama, toggleNama: toggleNama,
           daftarRangkaian: daftarRangkaian, isRangkaian: isRangkaian,
           toggleRangkaian: toggleRangkaian };
})();

if (typeof module !== "undefined" && module.exports) {
  module.exports = FavCore;
}

if (typeof window !== "undefined" && typeof document !== "undefined") {
  (function () {
    var store = null;
    try { store = window.localStorage; store.getItem(FavCore.KEY_NAMA); }
    catch (e) { store = null; }
    if (!store) { // cadangan di memori bila localStorage tidak tersedia
      var mem = {};
      store = { getItem: function (k) { return k in mem ? mem[k] : null; },
                setItem: function (k, v) { mem[k] = String(v); } };
    }
    var G_LABEL = { M: "Laki-laki", F: "Perempuan", U: "Uniseks" };

    function paintButtons() {
      document.querySelectorAll("[data-fav-nama]").forEach(function (btn) {
        var on = FavCore.isNama(store, btn.getAttribute("data-fav-nama"));
        btn.classList.toggle("on", on);
        btn.textContent = on ? "♥ Tersimpan di favorit — ketuk untuk batal"
                             : "♡ Simpan sebagai nama favorit";
      });
      document.querySelectorAll("[data-fav-rangkaian]").forEach(function (btn) {
        var on = FavCore.isRangkaian(store, btn.getAttribute("data-nama-lengkap"));
        btn.classList.toggle("on", on);
        btn.textContent = on ? "♥ Rangkaian tersimpan — ketuk untuk batal"
                             : "♡ Simpan rangkaian ini";
      });
    }

    function renderLists() {
      var bySlug = {};
      (window.NAMA_INDEX || []).forEach(function (e) { bySlug[e.s] = e; });
      document.querySelectorAll("[data-fav-list-nama]").forEach(function (box) {
        var slugs = FavCore.daftarNama(store);
        if (!slugs.length) {
          box.innerHTML = '<p class="small">Belum ada nama favorit yang tersimpan di perangkat ini. ' +
            'Buka halaman sebuah nama, lalu ketuk "Simpan sebagai nama favorit".</p>';
          return;
        }
        box.innerHTML = slugs.map(function (s) {
          var e = bySlug[s];
          if (!e) return '<a class="card" href="/nama/' + s + '/"><span class="card-title">' + s + '</span>' +
            '<span class="card-go">Lihat arti nama →</span></a>';
          var m = e.m.length > 130 ? e.m.slice(0, 130) + "…" : e.m;
          return '<a class="card" href="/nama/' + e.s + '/">' +
            '<span><span class="tag">' + e.o + '</span><span class="tag plain">' + G_LABEL[e.g] + "</span></span>" +
            '<span class="card-title">' + e.n + "</span>" +
            '<span class="card-ex">' + m + "</span>" +
            '<span class="card-go">Lihat arti nama →</span></a>';
        }).join("");
      });
      document.querySelectorAll("[data-fav-list-rangkaian]").forEach(function (box) {
        var items = FavCore.daftarRangkaian(store);
        if (!items.length) {
          box.innerHTML = '<p class="small">Belum ada rangkaian favorit yang tersimpan di perangkat ini. ' +
            'Buat rangkaian di <a href="/rangkaian/">generator rangkaian</a>, lalu ketuk "Simpan rangkaian ini".</p>';
          return;
        }
        box.innerHTML = items.map(function (r) {
          var links = (r.unsur || []).map(function (s) {
            var e = bySlug[s];
            return e ? '<a href="/nama/' + e.s + '/">' + e.n + "</a>" : s;
          }).join(" + ");
          return '<div class="combo-card"><div class="combo-name">' + r.nama + "</div>" +
            (links ? '<p class="combo-parts">' + links + "</p>" : "") +
            '<p class="combo-meaning">Arti gabungan: ' + r.arti + ".</p>" +
            '<p><button type="button" class="fav-btn on" data-fav-rangkaian data-nama-lengkap="' + r.nama +
            '" data-arti="' + r.arti + '">♥ Rangkaian tersimpan — ketuk untuk batal</button></p></div>';
        }).join("");
      });
    }

    function refresh() { paintButtons(); renderLists(); }

    document.addEventListener("click", function (ev) {
      var t = ev.target;
      if (!t || !t.getAttribute) return;
      if (t.hasAttribute("data-fav-nama")) {
        FavCore.toggleNama(store, t.getAttribute("data-fav-nama"));
        refresh();
      } else if (t.hasAttribute("data-fav-rangkaian")) {
        var unsur = (t.getAttribute("data-unsur") || "").split(",").filter(Boolean);
        FavCore.toggleRangkaian(store, { nama: t.getAttribute("data-nama-lengkap"),
                                         arti: t.getAttribute("data-arti") || "", unsur: unsur });
        refresh();
      }
    });
    // Hasil generator digambar ulang oleh rangkaian.js — segarkan tombolnya.
    document.addEventListener("namabayi:rendered", refresh);
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", refresh);
    } else { refresh(); }
  })();
}
