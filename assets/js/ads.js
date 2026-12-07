/* Nama Bayi — pemuat iklan (pola armada).
   Struktur slot sudah terpasang: page-top (posisi leaderboard),
   page-bottom (banner + native), home-after-popular (beranda, setelah
   daftar populer), name-after-meaning (halaman nama, setelah arti),
   list-mid (halaman daftar, di tengah daftar), generator-below-results
   (halaman generator, di bawah hasil). Semua slot berlabel, sebaris
   dengan konten, tidak menutupi dan tidak menyamar. Pendaftaran
   Adsterra untuk situs ini adalah langkah konsol yang masih terutang
   (lihat CHAIN_OWED.md) — sampai kodenya dipasang di sini, slot kosong
   menghapus dirinya sendiri dan tidak ada apa pun yang tampil.
   TANPA popunder, TANPA social bar. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "",
    "page-bottom": "",
    "home-after-popular": "",
    "name-after-meaning": "",
    "list-mid": "",
    "generator-below-results": ""
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
