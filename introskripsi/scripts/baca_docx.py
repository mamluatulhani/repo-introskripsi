#!/usr/bin/env python3
"""Baca draf skripsi (.docx) dan keluarkan bahan mentah untuk review IntroSkripsi.

Pemakaian:
    python baca_docx.py draf.docx [--tahun 2026] [--json hasil.json]

Yang dikeluarkan (teks ringkas ke layar, dan JSON lengkap bila --json diberikan):
- daftar paragraf bernomor (P1, P2, ...) beserta gaya, jumlah kata, dan kalimatnya
- sitasi di teks dan entri daftar pustaka, dicocokkan (nama depan penulis + tahun)
- hitungan kemutakhiran rujukan (<=5 tahun, <=10 tahun, >10 tahun)
- penanda heuristik: paragraf < 100 kata, kalimat > 40 kata, kata ganti orang,
  kata tidak baku, frasa pengisi, kata overclaim, kandidat diksi kiasan/promosi,
  serta sambungan antarparagraf (kalimat akhir vs kalimat awal paragraf berikutnya), kalimat definisi, "-nya" di awal kalimat

Semua penanda hanya petunjuk awal. Keputusan akhir tetap dibuat saat membaca drafnya.
Skrip ini tidak mengubah file apa pun.
"""
import argparse
import datetime
import json
import re
import sys

try:
    import docx
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
except ImportError:
    sys.exit("python-docx belum terpasang. Jalankan: pip install python-docx")

JUDUL_PUSTAKA = re.compile(r"^\s*(daftar\s+pustaka|daftar\s+rujukan|referensi|references|bibliography|pustaka)\s*$", re.I)

KATA_GANTI = ["saya", "aku", "kami", "kita", "mereka", "dia", "beliau", "anda", "kamu"]
TIDAK_BAKU = ["gak", "nggak", "ngga", "enggak", "banget", "aja", "udah", "bikin", "kayak",
              "gimana", "kenapa", "pas", "dapetin", "nyari", "cuma", "doang", "biar"]
PENGISI = ["di era modern ini", "di era digital", "seiring perkembangan zaman", "seiring dengan perkembangan zaman",
           "dewasa ini", "tidak dapat dipungkiri", "tak dapat dipungkiri", "sangat penting",
           "zaman sekarang", "pada zaman sekarang", "di masa sekarang", "perkembangan teknologi yang pesat",
           "semakin pesat", "penelitian ini penting dilakukan", "sangat dibutuhkan"]
OVERCLAIM = ["efektif", "terbukti", "pasti", "signifikan", "sangat akurat", "selalu", "semua orang",
             "setiap orang", "pertama kali", "belum ada penelitian", "belum pernah",
             "tidak ada penelitian", "satu-satunya", "sempurna", "menyelesaikan masalah"]
DIKSI = ["dipersenjatai", "persenjataan", "bersenjatakan", "senjata utama", "garda terdepan", "ujung tombak",
         "benteng", "menaklukkan", "revolusioner", "dikawal", "mengawal", "diserap", "menyerap", "berjuang",
         "merangkul", "marwah", "kelas dunia", "world-class", "mutakhir", "mutlak", "tanpa cela", "paripurna",
         "secara luas", "terdepan", "terkemuka", "lompatan besar", "menjelma", "bersinergi"]
NYA_WAJAR = {"hanya", "akibatnya", "selanjutnya", "sebaliknya", "sebelumnya", "sesudahnya", "setelahnya",
             "misalnya", "umumnya", "khususnya", "biasanya", "sayangnya", "rupanya", "agaknya", "nyatanya",
             "padahalnya", "kemudiannya", "terakhirnya", "pertamanya", "keduanya", "ketiganya", "semuanya",
             "masing-masingnya", "seharusnya", "sebenarnya", "tampaknya", "akhirnya", "awalnya", "sesungguhnya"}
DEFINISI = re.compile(r"\b(merupakan|adalah suatu|adalah sebuah|didefinisikan sebagai|yaitu suatu)\b", re.I)

# (Nama, 2020) / (Nama et al., 2020; Nama & Nama, 2019) / (Nama dkk., 2020a)
SITASI_KURUNG = re.compile(r"\(([^()]*?(?:19|20)\d{2}[a-z]?[^()]*?)\)")
# Nama (2020) / Nama et al. (2020) / Nama dan Nama (2020)
SITASI_NARATIF = re.compile(
    r"([A-Z][A-Za-z'\-]+(?:\s+(?:et al\.|dkk\.?|dan|and|&)\s*(?:[A-Z][A-Za-z'\-]+)?)?)\s*\(((?:19|20)\d{2}[a-z]?)\)")
SITASI_ANGKA = re.compile(r"\[(\d+(?:\s*[-,–]\s*\d+)*)\]")
TAHUN = re.compile(r"\b((?:19|20)\d{2})[a-z]?\b")


def pecah_kalimat(teks):
    teks = re.sub(r"\s+", " ", teks).strip()
    if not teks:
        return []
    # lindungi singkatan umum supaya tidak dipotong
    lindung = teks
    for s in ["et al.", "dkk.", "dll.", "dsb.", "mis.", "No.", "Vol.", "hlm.", "e.g.", "i.e.", "vs."]:
        lindung = lindung.replace(s, s.replace(".", "§"))
    bagian = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(\[])", lindung)
    return [b.replace("§", ".").strip() for b in bagian if b.strip()]


def jumlah_kata(teks):
    return len(re.findall(r"\S+", teks))


UMUM = {"dengan", "untuk", "dalam", "yang", "pada", "sebagai", "tersebut", "karena", "adalah", "merupakan",
        "dapat", "akan", "telah", "sudah", "masih", "belum", "tetapi", "namun", "sehingga", "kemudian", "selain",
        "antara", "setelah", "sebelum", "terhadap", "secara", "menjadi", "memiliki", "terdapat", "bahwa", "hingga",
        "lebih", "sangat", "banyak", "beberapa", "setiap", "seluruh", "berbagai", "melalui", "berdasarkan", "maupun",
        "serta", "hanya", "juga", "penelitian", "peneliti", "hasil", "menunjukkan", "sebesar", "tahun", "mencapai",
        "digunakan", "menggunakan", "dilakukan", "melakukan", "sedangkan", "meskipun", "demikian", "tidak"}


def kata_isi(teks):
    hasil = set()
    for k in re.findall(r"[a-zA-Z][a-zA-Z\-]+", teks.lower()):
        k = re.sub(r"(nya|lah|kah)$", "", k)
        if len(k) >= 5 and k not in UMUM:
            hasil.add(k)
    return hasil


def cari_kata(teks, daftar):
    rendah = " " + teks.lower() + " "
    hasil = []
    for k in daftar:
        if re.search(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", rendah):
            hasil.append(k)
    return hasil


def sitasi_dalam(teks):
    hasil = []
    for m in SITASI_KURUNG.finditer(teks):
        isi = m.group(1)
        for potong in re.split(r";", isi):
            th = TAHUN.search(potong)
            if not th:
                continue
            nama = re.split(r",|\bet al\b|\bdkk\b|&|\bdan\b|\band\b", potong.strip())[0].strip()
            nama = re.sub(r"^(lihat|see|cf\.|mis\.|e\.g\.)\s+", "", nama, flags=re.I)
            if nama and re.match(r"[A-Z]", nama):
                hasil.append({"teks": potong.strip(), "penulis": nama.split()[-1], "tahun": th.group(1),
                              "halaman": bool(re.search(r"\b(hlm|hal|p|pp)\.?\s*\d", potong))})
    for m in SITASI_NARATIF.finditer(teks):
        nama = m.group(1).split()[0]
        if nama.lower() in ("tahun", "pada", "sejak", "hingga", "sampai", "dalam"):
            continue
        hasil.append({"teks": m.group(0), "penulis": nama, "tahun": m.group(2)[:4], "halaman": False})
    for m in SITASI_ANGKA.finditer(teks):
        hasil.append({"teks": m.group(0), "penulis": None, "tahun": None, "halaman": False, "angka": True})
    return hasil


def entri_pustaka(teks):
    th = TAHUN.search(teks)
    penulis = re.split(r"[,.(]", teks.strip())[0].strip()
    return {"teks": teks.strip(), "penulis": penulis.split()[-1] if penulis else "",
            "penulis_awal": penulis, "tahun": th.group(1) if th else None,
            "doi": (re.search(r"10\.\d{4,9}/\S+", teks) or [None])[0]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--tahun", type=int, default=datetime.date.today().year,
                    help="tahun acuan untuk menghitung kemutakhiran (bawaan: tahun ini)")
    ap.add_argument("--json", help="simpan hasil lengkap ke file JSON")
    a = ap.parse_args()

    d = docx.Document(a.file)
    paragraf, pustaka, di_pustaka = [], [], False
    nomor = 0
    # Urutan isi badan dokumen, termasuk paragraf di dalam content control (mis. daftar pustaka
    # Mendeley/Zotero). indeks_docx = nomor di d.paragraphs (dipakai tambah_komentar.py);
    # paragraf di dalam content control blok tidak bisa diberi komentar, jadi indeksnya None.
    urutan, i_par = [], 0
    for anak in d.element.body.iterchildren():
        if anak.tag == qn("w:p"):
            urutan.append((i_par, Paragraph(anak, d._body)))
            i_par += 1
        elif anak.tag == qn("w:sdt"):
            for pp in anak.iter(qn("w:p")):
                urutan.append((None, Paragraph(pp, d._body)))
    for i, p in urutan:
        # teks lengkap: ikut menghitung sitasi di dalam content control dan hyperlink
        teks = "".join(t.text or "" for t in p._p.iter(qn("w:t"))).strip()
        if not teks:
            continue
        try:
            gaya = p.style.name if p.style is not None else ""
        except Exception:
            gaya = ""
        if JUDUL_PUSTAKA.match(teks):
            di_pustaka = True
            continue
        if di_pustaka:
            if gaya.lower().startswith("heading") and not TAHUN.search(teks):
                di_pustaka = False  # bab/bagian baru setelah daftar pustaka
            else:
                pustaka.append(entri_pustaka(teks))
                continue
        judul = gaya.lower().startswith(("heading", "judul", "title")) or (jumlah_kata(teks) <= 8 and not teks.endswith(".")) or (teks.isupper() and not teks.endswith("."))
        if judul:
            paragraf.append({"jenis": "judul", "indeks_docx": i, "teks": teks, "gaya": gaya})
            continue
        nomor += 1
        kalimat = pecah_kalimat(teks)
        info = {
            "jenis": "paragraf", "id": f"P{nomor}", "indeks_docx": i, "gaya": gaya,
            "kata": jumlah_kata(teks), "teks": teks,
            "kalimat": [{"no": k + 1, "teks": s, "kata": jumlah_kata(s)} for k, s in enumerate(kalimat)],
            "sitasi": sitasi_dalam(teks),
            "penanda": {
                "kurang_100_kata": jumlah_kata(teks) < 100,
                "kalimat_lebih_40_kata": [k + 1 for k, s in enumerate(kalimat) if jumlah_kata(s) > 40],
                "kata_ganti": cari_kata(teks, KATA_GANTI),
                "tidak_baku": cari_kata(teks, TIDAK_BAKU),
                "pengisi": cari_kata(teks, PENGISI),
                "overclaim": cari_kata(teks, OVERCLAIM),
                "diksi_kiasan": cari_kata(teks, DIKSI),
                "kalimat_definisi": [k + 1 for k, s in enumerate(kalimat) if DEFINISI.search(s)],
                "nya_di_awal": [k + 1 for k, s in enumerate(kalimat)
                                if re.match(r"^[A-Za-z]+nya\b", s) and s.split()[0].lower().strip(",") not in NYA_WAJAR],
            },
        }
        paragraf.append(info)

    # sambungan antarparagraf: kalimat akhir P(n) vs kalimat awal P(n+1), dalam subbab yang sama
    sambungan, sebelum = [], None
    for p in paragraf:
        if p["jenis"] == "judul":
            sebelum = None
            continue
        if sebelum and sebelum["kalimat"] and p["kalimat"]:
            akhir, awal = sebelum["kalimat"][-1]["teks"], p["kalimat"][0]["teks"]
            sama_akhir = sorted(kata_isi(akhir) & kata_isi(awal))
            sama_paragraf = sorted(kata_isi(sebelum["teks"]) & kata_isi(awal))
            sambungan.append({"dari": sebelum["id"], "ke": p["id"], "kalimat_akhir": akhir, "kalimat_awal": awal,
                              "kata_sama_dengan_kalimat_akhir": sama_akhir,
                              "kata_sama_dengan_paragraf_sebelumnya": sama_paragraf,
                              "perlu_dicek": not sama_akhir})
        sebelum = p

    # cocokkan sitasi dengan daftar pustaka
    semua_sitasi = [s for p in paragraf if p["jenis"] == "paragraf" for s in p["sitasi"] if not s.get("angka")]
    def cocok(s, e):
        return s["penulis"] and e["penulis_awal"] and s["penulis"].lower() in e["penulis_awal"].lower() and s["tahun"] == e["tahun"]
    def nama_cocok(s, e):
        return s["penulis"] and e["penulis_awal"] and s["penulis"].lower() in e["penulis_awal"].lower()
    tanpa_pustaka, beda_tahun = [], []
    for s in semua_sitasi:
        if any(cocok(s, e) for e in pustaka):
            continue
        kandidat = [e for e in pustaka if nama_cocok(s, e)]
        (beda_tahun if kandidat else tanpa_pustaka).append(
            {"sitasi": s["teks"], "kandidat": [e["teks"][:120] for e in kandidat]})
    tidak_dikutip = [e["teks"][:160] for e in pustaka if not any(cocok(s, e) or nama_cocok(s, e) for s in semua_sitasi)]

    tahun_list = [int(e["tahun"]) for e in pustaka if e["tahun"]]
    n = len(tahun_list)
    kemutakhiran = {
        "tahun_acuan": a.tahun, "jumlah_entri": len(pustaka), "entri_bertahun": n,
        "lima_tahun": sum(1 for t in tahun_list if a.tahun - t <= 5),
        "sepuluh_tahun": sum(1 for t in tahun_list if a.tahun - t <= 10),
        "lebih_10_tahun": [e["teks"][:120] for e in pustaka if e["tahun"] and a.tahun - int(e["tahun"]) > 10],
    }
    if n:
        kemutakhiran["persen_lima_tahun"] = round(100 * kemutakhiran["lima_tahun"] / n, 1)
        kemutakhiran["persen_sepuluh_tahun"] = round(100 * kemutakhiran["sepuluh_tahun"] / n, 1)

    # kandidat judul skripsi: teks sebelum "BAB I"/"PENDAHULUAN"/"Latar Belakang", atau properti judul dokumen
    kandidat_judul = []
    for p in paragraf:
        t = p["teks"]
        if re.match(r"^(bab\s+[i1]\b|pendahuluan|1\.?1?\s*latar belakang|latar belakang)", t, re.I):
            break
        if 4 <= jumlah_kata(t) <= 40 and not re.search(r"(program studi|jurusan|fakultas|universitas|politeknik|nim|disusun oleh|oleh:|tahun|skripsi|proposal|tugas akhir)", t, re.I):
            kandidat_judul.append(t)
    if d.core_properties.title:
        kandidat_judul.append(d.core_properties.title)

    hasil = {"file": a.file, "kandidat_judul": kandidat_judul, "paragraf": paragraf, "daftar_pustaka": pustaka,
             "cek_sitasi": {"tanpa_daftar_pustaka": tanpa_pustaka, "tahun_berbeda": beda_tahun,
                            "di_pustaka_tapi_tidak_dikutip": tidak_dikutip,
                            "sitasi_dengan_halaman": [s["teks"] for s in semua_sitasi if s["halaman"]],
                            "sitasi_angka_ieee": sum(1 for p in paragraf if p["jenis"] == "paragraf" for s in p["sitasi"] if s.get("angka"))},
             "kemutakhiran": kemutakhiran, "sambungan_paragraf": sambungan}

    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(hasil, f, ensure_ascii=False, indent=2)

    # ringkasan ke layar
    print(f"# {a.file}")
    print("Kandidat judul skripsi:", kandidat_judul or "tidak ditemukan; minta mahasiswa menyebut judulnya")
    for p in paragraf:
        if p["jenis"] == "judul":
            print(f"\n## [judul, indeks {p['indeks_docx']}] {p['teks']}")
            continue
        print(f"\n{p['id']} (indeks {p['indeks_docx']}, {p['kata']} kata, {len(p['kalimat'])} kalimat)")
        print("  " + p["teks"])
        tanda = {k: v for k, v in p["penanda"].items() if v}
        if tanda:
            print("  penanda:", json.dumps(tanda, ensure_ascii=False))
        if p["sitasi"]:
            print("  sitasi:", "; ".join(s["teks"] for s in p["sitasi"]))
    print("\n## Sambungan antarparagraf (heuristik; nilai sendiri setiap pasangan)")
    for x in sambungan:
        tanda = "PERLU DICEK" if x["perlu_dicek"] else "ada kata yang sama"
        print(f"  {x['dari']} -> {x['ke']}: {tanda}; kata sama dengan kalimat akhir: {x['kata_sama_dengan_kalimat_akhir'] or '-'}")
        print(f"    akhir {x['dari']}: {x['kalimat_akhir']}")
        print(f"    awal  {x['ke']}: {x['kalimat_awal']}")
    print("\n## Daftar pustaka terbaca:", len(pustaka), "entri")
    for e in pustaka:
        print("  -", e["teks"][:200])
    print("\n## Cek sitasi (heuristik, pastikan sendiri)")
    print(json.dumps(hasil["cek_sitasi"], ensure_ascii=False, indent=2))
    print("\n## Kemutakhiran")
    print(json.dumps(kemutakhiran, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
