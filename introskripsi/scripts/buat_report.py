#!/usr/bin/env python3
"""Ubah report Markdown sederhana menjadi file Word (.docx) yang rapi.

Pemakaian:
    python buat_report.py report.md report-<nama-draf>.docx

Markdown yang dikenali:
  # Judul, ## Bagian, ### Subbagian
  paragraf biasa, **tebal**, *miring*
  - butir / 1. butir bernomor
  > kutipan (kalimat asli mahasiswa) -> miring, menjorok
  | tabel | pipa |  (baris kedua |---| dilewati)
  ---  -> garis pemisah (diabaikan)
Footer atribusi ditambahkan otomatis di setiap halaman.
"""
import re
import sys

try:
    import docx
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Pt, RGBColor, Cm
except ImportError:
    sys.exit("python-docx belum terpasang. Jalankan: pip install python-docx")

ATRIBUSI = "IntroSkripsi oleh Mamluatul Hani'ah · YouTube & IG: @mamluatul.haniah · https://github.com/mamluatulhani/repo-introskripsi"


def isi_inline(par, teks):
    # pecah **tebal**, *miring*, `kode`
    for bagian in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", teks):
        if not bagian:
            continue
        if bagian.startswith("**") and bagian.endswith("**"):
            par.add_run(bagian[2:-2]).bold = True
        elif bagian.startswith("*") and bagian.endswith("*") and len(bagian) > 2:
            par.add_run(bagian[1:-1]).italic = True
        elif bagian.startswith("`") and bagian.endswith("`"):
            par.add_run(bagian[1:-1])
        else:
            par.add_run(bagian)


def arsir(sel, warna):
    tcPr = sel._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), warna)
    tcPr.append(shd)


def tabel(d, baris):
    data = [[c.strip() for c in b.strip().strip("|").split("|")] for b in baris]
    data = [r for r in data if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    if not data:
        return
    kol = max(len(r) for r in data)
    t = d.add_table(rows=len(data), cols=kol)
    t.style = "Table Grid"
    for i, r in enumerate(data):
        for j in range(kol):
            sel = t.cell(i, j)
            sel.text = ""
            p = sel.paragraphs[0]
            isi_inline(p, r[j] if j < len(r) else "")
            for run in p.runs:
                run.font.size = Pt(9.5)
                if i == 0:
                    run.bold = True
            if i == 0:
                arsir(sel, "D9E2F3")
    d.add_paragraph()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sumber, keluar = sys.argv[1], sys.argv[2]
    with open(sumber, encoding="utf-8") as f:
        baris = f.read().splitlines()

    d = docx.Document()
    gaya = d.styles["Normal"]
    gaya.font.name = "Calibri"
    gaya.font.size = Pt(11)
    for s in d.sections:
        s.left_margin = s.right_margin = Cm(2.2)
        fp = s.footer.paragraphs[0]
        fp.text = ATRIBUSI
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in fp.runs:
            r.font.size = Pt(8)
            r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    i = 0
    while i < len(baris):
        b = baris[i]
        s = b.strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("|"):
            blok = []
            while i < len(baris) and baris[i].strip().startswith("|"):
                blok.append(baris[i])
                i += 1
            tabel(d, blok)
            continue
        m = re.match(r"^(#{1,3})\s+(.*)", s)
        if m:
            lv = len(m.group(1))
            h = d.add_heading(level=0 if lv == 1 else lv - 1)
            isi_inline(h, m.group(2))
        elif s.startswith(">"):
            p = d.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.8)
            isi_inline(p, s.lstrip("> ").strip())
            for r in p.runs:
                r.italic = True
        elif re.match(r"^[-*]\s+", s):
            p = d.add_paragraph(style="List Bullet")
            isi_inline(p, re.sub(r"^[-*]\s+", "", s))
        elif re.match(r"^\d+[.)]\s+", s):
            # nomor ditulis apa adanya supaya tidak bersambung antar-daftar
            p = d.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            isi_inline(p, s)
        else:
            p = d.add_paragraph()
            isi_inline(p, s)
        i += 1

    d.save(keluar)
    print("Tersimpan:", keluar)


if __name__ == "__main__":
    main()
