/* Nama Bayi — pencarian instan + saringan (100% di peramban).
   Pencarian mengabaikan huruf besar-kecil dan menemukan varian ejaan.
   Logika inti (NBCore) dipisah agar bisa diuji di Node. */
var NBCore = (function () {
  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }
  function matchRank(e, q) {
    var n = norm(e.n);
    if (n === q) return 0;
    if (n.indexOf(q) === 0) return 1;
    if (n.indexOf(q) >= 0) return 2;
    for (var i = 0; i < (e.v || []).length; i++) {
      if (e.v[i].indexOf(q) >= 0) return 3;
    }
    return -1;
  }
  function search(data, q, gender, asal, huruf, cap) {
    q = norm(q || "");
    var out = [];
    for (var i = 0; i < data.length; i++) {
      var e = data[i];
      if (gender && e.g !== gender) continue;
      if (asal && e.o !== asal) continue;
      if (huruf && e.s.charAt(0).toUpperCase() !== huruf) continue;
      var r = q ? matchRank(e, q) : 4;
      if (r < 0) continue;
      out.push({ e: e, r: r });
    }
    out.sort(function (a, b) {
      if (a.r !== b.r) return a.r - b.r;
      return a.e.n.localeCompare(b.e.n, "id");
    });
    return { total: out.length, items: out.slice(0, cap || 200) };
  }
  return { norm: norm, matchRank: matchRank, search: search };
})();

if (typeof module !== "undefined" && module.exports) {
  module.exports = NBCore;
}

if (typeof window !== "undefined" && typeof document !== "undefined") {
  (function () {
    var DATA = window.NAMA_INDEX || [];
    var G_LABEL = { M: "Laki-laki", F: "Perempuan", U: "Uniseks" };
    function cardHTML(e) {
      var m = e.m.length > 130 ? e.m.slice(0, 130) + "…" : e.m;
      return '<a class="card" href="/nama/' + e.s + '/">' +
        '<span><span class="tag">' + e.o + '</span><span class="tag plain">' + G_LABEL[e.g] + "</span></span>" +
        '<span class="card-title">' + e.n + "</span>" +
        '<span class="card-ex">' + m + "</span>" +
        '<span class="card-go">Lihat arti nama →</span></a>';
    }

    // --- pencarian langsung (halaman mana pun yang punya .searchbox) ---
    var input = document.getElementById("q");
    var box = document.getElementById("search-results");
    if (input && box) {
      input.addEventListener("input", function () {
        var q = input.value.trim();
        if (q.length < 2) { box.innerHTML = ""; return; }
        var res = NBCore.search(DATA, q, "", "", "", 8);
        if (!res.total) {
          box.innerHTML = '<a href="/nama/">Tidak ditemukan — lihat semua nama</a>';
          return;
        }
        box.innerHTML = res.items.map(function (it) {
          return '<a href="/nama/' + it.e.s + '/"><strong>' + it.e.n + "</strong>" +
            '<span class="sr-m">' + it.e.o + " · " + G_LABEL[it.e.g] + "</span></a>";
        }).join("");
      });
    }

    // --- halaman /nama/: saringan lengkap ---
    var fg = document.getElementById("f-gender");
    var fo = document.getElementById("f-asal");
    var fl = document.getElementById("f-huruf");
    var fres = document.getElementById("filter-results");
    var fcount = document.getElementById("filter-count");
    if (fres && fg) {
      var params = new URLSearchParams(location.search);
      if (params.get("q") && input) input.value = params.get("q");
      function apply() {
        var res = NBCore.search(DATA, input ? input.value : "", fg.value, fo.value, fl.value, 300);
        fcount.textContent = res.total === 0
          ? "Tidak ada nama dengan saringan itu."
          : res.total + (res.total === 1 ? " nama ditemukan" : " nama ditemukan") +
            (res.total > res.items.length ? " — menampilkan " + res.items.length + " pertama; persempit pencarian." : ".");
        fres.innerHTML = res.items.map(function (it) { return cardHTML(it.e); }).join("");
      }
      [fg, fo, fl].forEach(function (el) { el.addEventListener("change", apply); });
      if (input) input.addEventListener("input", apply);
      var form = document.querySelector(".searchbox");
      if (form) form.addEventListener("submit", function (ev) { ev.preventDefault(); apply(); });
      apply();
    }
  })();
}
