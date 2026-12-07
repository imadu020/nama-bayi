// Uji Node untuk logika JS Nama Bayi: pencarian (app.js) dan
// generator rangkaian (rangkaian.js) di atas data hasil build.
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import path from "node:path";

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const require = createRequire(import.meta.url);
const NBCore = require(path.join(ROOT, "assets/js/app.js"));
const RBCore = require(path.join(ROOT, "assets/js/rangkaian.js"));
const FavCore = require(path.join(ROOT, "assets/js/favorit.js"));

function loadData(file, globalName) {
  const src = readFileSync(path.join(ROOT, "assets/js", file), "utf8");
  return JSON.parse(src.slice(src.indexOf("=") + 1).replace(/;\s*$/, ""));
}
const INDEX = loadData("search-index.js");
const RDATA = loadData("rangkaian-data.js");

let fails = 0;
function check(cond, msg) {
  if (!cond) { console.log("GAGAL:", msg); fails++; }
}

// --- pencarian ---
let r = NBCore.search(INDEX, "muhammad", "", "", "", 8);
check(r.total >= 1 && r.items[0].e.n === "Muhammad", "cari 'muhammad' harusnya Muhammad pertama");
r = NBCore.search(INDEX, "rachmat", "", "", "", 8);
check(r.items.some((it) => it.e.n === "Rahmat"), "cari varian 'rachmat' harusnya menemukan Rahmat");
r = NBCore.search(INDEX, "kirana", "F", "", "", 8);
check(r.items.length >= 1 && r.items.every((it) => it.e.g === "F"), "saring F untuk 'kirana'");
r = NBCore.search(INDEX, "", "F", "Arab", "", 500);
const expectFA = INDEX.filter((e) => e.g === "F" && e.o === "Arab").length;
check(r.total === expectFA, `saring F+Arab: ${r.total} != ${expectFA}`);
r = NBCore.search(INDEX, "", "", "", "Z", 500);
check(r.total > 0 && r.items.every((it) => it.e.s.charAt(0).toUpperCase() === "Z"), "saring huruf Z");
r = NBCore.search(INDEX, "zzzqqq", "", "", "", 8);
check(r.total === 0, "pencarian kosong harus 0 hasil");

// --- generator rangkaian: RNG deterministik (mulberry32) ---
function rng(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const bySlug = Object.fromEntries(RDATA.map((e) => [e.s, e]));
for (const gender of ["M", "F"]) {
  for (const count of [2, 3]) {
    for (let seed = 1; seed <= 60; seed++) {
      const parts = RBCore.buatSatu(RDATA, gender, count, "", rng(seed));
      check(parts !== null, `rangkaian ${gender}/${count} seed ${seed} null`);
      if (!parts) continue;
      check(parts.length === count, `jumlah kata salah (${parts.length} != ${count})`);
      const slugs = parts.map((p) => p.s);
      check(new Set(slugs).size === slugs.length, `unsur berulang: ${slugs}`);
      check(parts[0].g === gender, `nama depan harus gender ${gender}, dapat ${parts[0].g}`);
      check(parts.every((p) => p.g === gender || p.g === "U"), "unsur di luar gender/uniseks");
      // arti gabungan harus persis gabungan arti ringkas dari DATA
      const expect = parts.map((p) => bySlug[p.s].m).join(", ");
      check(RBCore.artiGabungan(parts) === expect, "arti gabungan tidak cocok dengan data");
    }
  }
}
// saringan huruf awal
for (let seed = 1; seed <= 20; seed++) {
  const parts = RBCore.buatSatu(RDATA, "F", 3, "S", rng(seed * 7));
  if (parts) check(parts[0].s.charAt(0).toUpperCase() === "S", "huruf awal harus S");
}

// --- favorit (localStorage, hanya di perangkat) ---
function stubStore() {
  const m = {};
  return { getItem: (k) => (k in m ? m[k] : null), setItem: (k, v) => { m[k] = String(v); } };
}
{
  const st = stubStore();
  check(FavCore.daftarNama(st).length === 0, "favorit nama awalnya kosong");
  check(FavCore.toggleNama(st, "muhammad") === true, "simpan nama harus true");
  check(FavCore.isNama(st, "muhammad"), "nama tersimpan harus terbaca");
  check(FavCore.toggleNama(st, "kirana") === true, "simpan nama kedua");
  check(FavCore.daftarNama(st).length === 2, "dua nama tersimpan");
  check(FavCore.toggleNama(st, "muhammad") === false, "ketuk lagi harus membatalkan");
  check(!FavCore.isNama(st, "muhammad") && FavCore.daftarNama(st).length === 1, "nama terhapus dari favorit");
  const item = { nama: "Muhammad Rizky Pratama", arti: "terpuji, rezeki, utama", unsur: ["muhammad", "rizky", "pratama"] };
  check(FavCore.toggleRangkaian(st, item) === true, "simpan rangkaian harus true");
  check(FavCore.isRangkaian(st, "Muhammad Rizky Pratama"), "rangkaian tersimpan harus terbaca");
  const saved = FavCore.daftarRangkaian(st)[0];
  check(saved.arti === item.arti && saved.unsur.length === 3, "arti gabungan & unsur rangkaian tersimpan utuh");
  check(FavCore.toggleRangkaian(st, item) === false, "ketuk lagi rangkaian harus membatalkan");
  check(FavCore.daftarRangkaian(st).length === 0, "rangkaian terhapus dari favorit");
  const rusak = { getItem: () => "{bukan json", setItem: () => {} };
  check(FavCore.daftarNama(rusak).length === 0, "data simpanan rusak harus dibaca sebagai kosong");
}

if (fails) { console.log(`${fails} uji JS GAGAL`); process.exit(1); }
console.log(`SEMUA UJI JS LULUS · indeks ${INDEX.length} nama · data rangkaian ${RDATA.length} nama`);
