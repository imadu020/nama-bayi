/* Nama Bayi — pencarian terbalik dari arti (100% di peramban).
   Pengunjung mengetik kata arti; hasilnya adalah semua nama yang teks
   arti resminya (kolom "m" pada indeks pencarian) mengandung kata itu.
   Jumlah hasil selalu dihitung dari data — tidak pernah diketik manual.
   Logika inti (ABCore) dipisah agar bisa diuji di Node. */
var ABCore = (function () {
  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }
  // Semua token kata kunci harus muncul di teks arti nama.
  function searchByMeaning(data, keyword, cap) {
    var tokens = norm(keyword || "").split(/\s+/).filter(function (t) { return t.length > 0; });
    if (!tokens.length) return { total: 0, items: [] };
    var out = [];
    for (var i = 0; i < data.length; i++) {
      var e = data[i];
      var m = norm(e.m);
      var pos = -1, ok = true;
      for (var t = 0; t < tokens.length; t++) {
        var p = m.indexOf(tokens[t]);
        if (p < 0) { ok = false; break; }
        if (pos < 0 || p < pos) pos = p;
      }
      if (ok) out.push({ e: e, pos: pos });
    }
    out.sort(function (a, b) {
      if (a.pos !== b.pos) return a.pos - b.pos;
      return a.e.n.localeCompare(b.e.n, "id");
    });
    return { total: out.length, items: out.slice(0, cap || 300) };
  }
  return { norm: norm, searchByMeaning: searchByMeaning };
})();

if (typeof module !== "undefined" && module.exports) {
  module.exports = ABCore;
}

if (typeof window !== "undefined" && typeof document !== "undefined") {
  (function () {
    var DATA = window.NAMA_INDEX || [];
    var G_LABEL = { M: "Laki-laki", F: "Perempuan", U: "Uniseks" };
    var input = document.getElementById("a-q");
    var box = document.getElementById("arti-results");
    var count = document.getElementById("arti-count");
    if (!input || !box || !count) return;
    function cardHTML(e) {
      var m = e.m.length > 130 ? e.m.slice(0, 130) + "…" : e.m;
      return '<a class="card" href="/nama/' + e.s + '/">' +
        '<span><span class="tag">' + e.o + '</span><span class="tag plain">' + G_LABEL[e.g] + "</span></span>" +
        '<span class="card-title">' + e.n + "</span>" +
        '<span class="card-ex">' + m + "</span>" +
        '<span class="card-go">Lihat arti nama →</span></a>';
    }
    function apply() {
      var q = input.value.trim();
      if (!q) { count.textContent = ""; box.innerHTML = ""; return; }
      var res = ABCore.searchByMeaning(DATA, q, 300);
      count.textContent = res.total === 0
        ? 'Tidak ada nama yang arti resminya mengandung kata "' + q + '". Coba kata lain, misalnya "cahaya" atau "kuat".'
        : res.total + ' nama ditemukan dengan arti yang mengandung kata "' + q + '"' +
          (res.total > res.items.length ? " — menampilkan " + res.items.length + " pertama; persempit kata kuncinya." : ".");
      box.innerHTML = res.items.map(function (it) { return cardHTML(it.e); }).join("");
    }
    var params = new URLSearchParams(location.search);
    if (params.get("q")) input.value = params.get("q");
    input.addEventListener("input", apply);
    var form = input.closest("form");
    if (form) form.addEventListener("submit", function (ev) { ev.preventDefault(); apply(); });
    apply();
  })();
}
