/* Nama Bayi — generator rangkaian nama (100% di peramban).
   Arti gabungan SELALU dihitung dari arti ringkas setiap unsur dalam
   data — tidak pernah dikarang. Logika inti (RBCore) bisa diuji di Node. */
var RBCore = (function () {
  function pools(data, gender) {
    var first = [], rest = [];
    for (var i = 0; i < data.length; i++) {
      var e = data[i];
      if (e.g === gender || e.g === "U") {
        rest.push(e);
        if (e.g === gender) first.push(e);
      }
    }
    return { first: first, rest: rest };
  }
  function pick(arr, rand, exclude) {
    var tries = 0;
    while (tries < 30) {
      var e = arr[Math.floor(rand() * arr.length)];
      if (!exclude || exclude.indexOf(e.s) < 0) return e;
      tries++;
    }
    return null;
  }
  // Buat satu rangkaian: array entri nama, tanpa unsur berulang.
  function buatSatu(data, gender, count, letter, rand) {
    rand = rand || Math.random;
    var p = pools(data, gender);
    var firstPool = p.first;
    if (letter) {
      var f = firstPool.filter(function (e) { return e.s.charAt(0).toUpperCase() === letter; });
      if (f.length) firstPool = f;
    }
    if (!firstPool.length || p.rest.length < count) return null;
    var used = [];
    var head = pick(firstPool, rand, null);
    if (!head) return null;
    used.push(head.s);
    var parts = [head];
    while (parts.length < count) {
      var nxt = pick(p.rest, rand, used);
      if (!nxt) break;
      used.push(nxt.s);
      parts.push(nxt);
    }
    return parts.length === count ? parts : null;
  }
  function artiGabungan(parts) {
    return parts.map(function (p) { return p.m; }).join(", ");
  }
  function namaLengkap(parts) {
    return parts.map(function (p) { return p.n; }).join(" ");
  }
  function lenOf(e) { return e.n.replace(/ /g, "").length; }
  // Nama bergaya serupa: HANYA nama dengan asal + jenis kelamin yang
  // sama, diurutkan menurut kesamaan huruf awal lalu kedekatan jumlah
  // huruf. Murni kemiripan gaya penulisan — bukan urutan popularitas.
  function gayaSerupa(data, entry, limit) {
    var pool = [];
    for (var i = 0; i < data.length; i++) {
      var x = data[i];
      if (x.s !== entry.s && x.o === entry.o && x.g === entry.g) pool.push(x);
    }
    pool.sort(function (a, b) {
      var ai = a.s.charAt(0) === entry.s.charAt(0) ? 0 : 1;
      var bi = b.s.charAt(0) === entry.s.charAt(0) ? 0 : 1;
      if (ai !== bi) return ai - bi;
      var dl = Math.abs(lenOf(a) - lenOf(entry)) - Math.abs(lenOf(b) - lenOf(entry));
      if (dl !== 0) return dl;
      return a.n.localeCompare(b.n, "id");
    });
    return pool.slice(0, limit || 6);
  }
  function cariNama(data, teks) {
    var q = (teks || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").trim();
    if (!q) return null;
    for (var i = 0; i < data.length; i++) {
      var n = data[i].n.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
      if (n === q || data[i].s === q) return data[i];
    }
    return null;
  }
  return { pools: pools, buatSatu: buatSatu, artiGabungan: artiGabungan, namaLengkap: namaLengkap,
           gayaSerupa: gayaSerupa, cariNama: cariNama };
})();

if (typeof module !== "undefined" && module.exports) {
  module.exports = RBCore;
}

if (typeof window !== "undefined" && typeof document !== "undefined") {
  (function () {
    var DATA = window.RANGKAIAN_DATA || [];
    var btn = document.getElementById("g-go");
    var out = document.getElementById("g-results");
    if (!btn || !out) return;
    function render() {
      var gender = document.getElementById("g-gender").value;
      var count = parseInt(document.getElementById("g-count").value, 10);
      var letter = document.getElementById("g-letter").value;
      var seen = {}, html = "", made = 0, guard = 0;
      while (made < 6 && guard < 60) {
        guard++;
        var parts = RBCore.buatSatu(DATA, gender, count, letter, Math.random);
        if (!parts) break;
        var key = RBCore.namaLengkap(parts);
        if (seen[key]) continue;
        seen[key] = 1;
        var links = parts.map(function (p) {
          return '<a href="/nama/' + p.s + '/">' + p.n + "</a>";
        }).join(" + ");
        var unsur = parts.map(function (p) { return p.s; }).join(",");
        html += '<div class="combo-card"><div class="combo-name">' + key + "</div>" +
          '<p class="combo-parts">' + links + "</p>" +
          '<p class="combo-meaning">Arti gabungan: ' + RBCore.artiGabungan(parts) + ".</p>" +
          '<p><button type="button" class="fav-btn" data-fav-rangkaian data-nama-lengkap="' + key +
          '" data-arti="' + RBCore.artiGabungan(parts) + '" data-unsur="' + unsur +
          '">♡ Simpan rangkaian ini</button></p></div>';
        made++;
      }
      out.innerHTML = html || '<p class="small">Tidak ada rangkaian untuk pilihan itu — coba huruf lain.</p>';
      document.dispatchEvent(new Event("namabayi:rendered"));
    }
    btn.addEventListener("click", render);
    ["g-gender", "g-count", "g-letter"].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.addEventListener("change", render);
    });
    render();
  })();

  // --- pencari gaya serupa ---
  (function () {
    var DATA = window.RANGKAIAN_DATA || [];
    var form = document.getElementById("gy-form");
    var input = document.getElementById("gy-q");
    var box = document.getElementById("gy-results");
    var count = document.getElementById("gy-count");
    if (!form || !input || !box || !count) return;
    var G_LABEL = { M: "Laki-laki", F: "Perempuan", U: "Uniseks" };
    function cardHTML(e) {
      return '<a class="card" href="/nama/' + e.s + '/">' +
        '<span><span class="tag">' + e.o + '</span><span class="tag plain">' + G_LABEL[e.g] + "</span></span>" +
        '<span class="card-title">' + e.n + "</span>" +
        '<span class="card-ex">' + e.m + "</span>" +
        '<span class="card-go">Lihat arti nama →</span></a>';
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var entry = RBCore.cariNama(DATA, input.value);
      if (!entry) {
        count.textContent = 'Nama "' + input.value.trim() + '" belum ada di basis kami — coba nama lain.';
        box.innerHTML = "";
        return;
      }
      var hasil = RBCore.gayaSerupa(DATA, entry, 6);
      count.textContent = hasil.length
        ? hasil.length + " nama bergaya serupa dengan " + entry.n + " (asal " + entry.o + ", " +
          G_LABEL[entry.g].toLowerCase() + ", huruf awal dan panjang nama mirip):"
        : "Belum ada nama lain bergaya serupa dengan " + entry.n + " di basis kami.";
      box.innerHTML = hasil.map(cardHTML).join("");
    });
  })();
}
