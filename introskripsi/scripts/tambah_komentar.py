#!/usr/bin/env python3
"""Buat salinan draf dengan komentar Word di margin, tanpa mengubah teks mahasiswa.

Pemakaian:
    python tambah_komentar.py draf.docx komentar.json [--keluar draf-dikomentari.docx]

komentar.json berisi daftar seperti ini:
[
  {"indeks_docx": 12, "kutipan": "di era modern ini", "komentar": "Kalimat pengisi. Langsung ke datanya ya."},
  {"indeks_docx": 14, "kutipan": "", "komentar": "Paragraf ini masih daftar nama. Lihat report no. 4."}
]
- indeks_docx  : nomor paragraf dari baca_docx.py (kolom "indeks")
- kutipan      : potongan teks persis dari paragraf itu (kata/frasa/kalimat). Kosong = seluruh paragraf.
- komentar     : isi komentar (pendek, gaya dosen)

File asli tidak disentuh. Salinan disimpan sebagai <nama>-dikomentari.docx.
Run teks boleh dipecah supaya komentar menempel tepat di kutipan, tetapi isi teks
tidak berubah; skrip memeriksa ini di akhir dan membatalkan penyimpanan kalau ada beda.
"""
import argparse
import copy
import json
import os
import re
import sys

try:
    import docx
    from docx.oxml.ns import qn
    from docx.text.run import Run
except ImportError:
    sys.exit("python-docx >= 1.2 belum terpasang. Jalankan: pip install -U python-docx")

PENULIS = "IntroSkripsi"
INISIAL = "IS"
ANAK_AMAN = {qn("w:rPr"), qn("w:t"), qn("w:tab"), qn("w:br"), qn("w:cr"), qn("w:noBreakHyphen"), qn("w:softHyphen")}


def semua_teks(d):
    teks = [p.text for p in d.paragraphs]
    for t in d.tables:
        for baris in t.rows:
            for sel in baris.cells:
                teks.extend(p.text for p in sel.paragraphs)
    return teks


def aman_dipecah(run):
    return all(ch.tag in ANAK_AMAN for ch in run._r)


def pecah_run(run, k):
    """Pecah run di posisi karakter k; kembalikan run kanan (baru)."""
    t = run.text
    r_baru = copy.deepcopy(run._r)
    run._r.addnext(r_baru)
    kanan = Run(r_baru, run._parent)
    run.text = t[:k]
    kanan.text = t[k:]
    return kanan


def cari_rentang(teks, kutipan):
    """Cari kutipan di teks; toleran terhadap beda spasi dan huruf besar/kecil."""
    i = teks.find(kutipan)
    if i >= 0:
        return i, i + len(kutipan)
    pola = r"\s+".join(re.escape(b) for b in kutipan.split())
    m = re.search(pola, teks, re.I)
    if m:
        return m.start(), m.end()
    return None


def jangkar(paragraf, kutipan):
    runs = [r for r in paragraf.runs if r.text]
    if not runs:
        return None, "paragraf tanpa run teks"
    if not kutipan:
        return runs, "seluruh paragraf"
    gabung = "".join(r.text for r in runs)
    rentang = cari_rentang(gabung, kutipan)
    if not rentang:
        return runs, "kutipan tidak ditemukan; komentar dipasang di seluruh paragraf"
    s, e = rentang
    # pecah di batas akhir dulu, lalu batas awal
    for batas in (e, s):
        pos = 0
        for r in [r for r in paragraf.runs if r.text]:
            n = len(r.text)
            if pos < batas < pos + n:
                if aman_dipecah(r):
                    pecah_run(r, batas - pos)
                break
            pos += n
    pilih, pos = [], 0
    for r in [r for r in paragraf.runs if r.text]:
        n = len(r.text)
        if pos + n > s and pos < e:
            pilih.append(r)
        pos += n
    return pilih or runs, "tepat di kutipan"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("komentar")
    ap.add_argument("--keluar")
    a = ap.parse_args()

    keluar = a.keluar or re.sub(r"\.docx$", "", a.file, flags=re.I) + "-dikomentari.docx"
    if os.path.abspath(keluar) == os.path.abspath(a.file):
        sys.exit("File keluaran tidak boleh sama dengan file asli.")

    with open(a.komentar, encoding="utf-8") as f:
        daftar = json.load(f)

    asli = docx.Document(a.file)
    teks_asli = semua_teks(asli)
    d = docx.Document(a.file)
    par = d.paragraphs

    laporan = []
    for item in daftar:
        i = item.get("indeks_docx")
        if i is None or not (0 <= i < len(par)):
            laporan.append(f"LEWAT: indeks {i} tidak ada")
            continue
        runs, cara = jangkar(par[i], (item.get("kutipan") or "").strip())
        if not runs:
            laporan.append(f"LEWAT: indeks {i}: {cara}")
            continue
        d.add_comment(runs, text=item["komentar"], author=PENULIS, initials=INISIAL)
        laporan.append(f"OK  indeks {i}: {cara}: {item['komentar'][:60]}")

    if semua_teks(d) != teks_asli:
        sys.exit("BATAL: teks berubah setelah komentar dipasang. Tidak ada file yang disimpan.")
    d.save(keluar)
    print("\n".join(laporan))
    print(f"\nTersimpan: {keluar}  ({sum(1 for l in laporan if l.startswith('OK'))} komentar). Teks identik dengan file asli.")


if __name__ == "__main__":
    main()
