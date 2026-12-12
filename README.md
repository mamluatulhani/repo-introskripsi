# IntroSkripsi

**Skill AI untuk mengecek latar belakang skripsi. Kirim file Word-mu, lalu kamu dapat report revisinya dan drafmu dikomentari seperti oleh dosen.**

[![Lisensi: CC BY-NC 4.0](https://img.shields.io/badge/Lisensi-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/deed.id)

IntroSkripsi membaca latar belakang Bab 1 skripsimu langsung dari file Word (.docx), lalu memberimu **dua file**:

1. **Report Word**, berisi:
   - skor 0–100 dan status (*Siap dibawa bimbingan* / *Revisi kecil* / *Revisi besar*)
   - peta A–B–C: mana paragraf masalah, penelitian terdahulu, dan metode
   - cek alur, cek rujukan, cek klaim, dan cek bahasa
   - saran paragraf perbaikan
   - pertanyaan yang mungkin ditanyakan dosen atau penguji
2. **Salinan drafmu dengan komentar di margin**, misalnya "rujukan?", "terus kenapa?", "hubungannya dengan paragraf sebelumnya apa?". Tulisanmu tidak diubah sama sekali.

**IntroSkripsi tidak menulis dari nol.** Yang ia perbaiki adalah paragraf yang sudah kamu tulis. Data, angka, dan rujukan yang belum ada tidak dikarang. Bagian itu diberi tanda kurung seperti `[isi angka]` atau `[rujukan]`, dan kamu sendiri yang mengisinya.

Contoh hasilnya ada di folder [`contoh/`](contoh/). Buka `report-draft-lemah.docx` dan `draft-lemah-dikomentari.docx`.

---

## Isi repo

| Folder/file | Isi |
|---|---|
| `introskripsi/` | folder skill (yang dipasang) |
| `introskripsi.zip` | folder skill dalam bentuk zip, siap diunggah ke Claude |
| `PROMPT-SALIN.md` | versi salin-tempel untuk ChatGPT, Gemini, atau AI lain |
| `contoh/` | 3 draf contoh buatan (lemah, sedang, kuat), report, dan salinan berkomentar |
| `template/` | template tabel studi literatur (.docx dan .xlsx) |
| `evals/` | kasus uji untuk pengembang (boleh diabaikan) |

## Cara pakai

### A. Di Claude (web, desktop, atau aplikasi)
1. Unduh `introskripsi.zip` dari repo ini.
2. Di Claude, buka **Settings → Capabilities**, lalu aktifkan **Code execution and file creation** (di sebagian tampilan namanya *Create and edit files*).
3. Klik **Plugins** di sidebar, atau buka [claude.ai/plugins](https://claude.ai/plugins).
4. Klik **Add → Upload plugin**, lalu pilih `introskripsi.zip`. Kalau berhasil, `introskripsi` muncul di **Your plugins**.
5. Buka chat baru, lampirkan file Word latar belakangmu, lalu tulis misalnya: *"Tolong cek latar belakang skripsi saya, sudah layak dibawa bimbingan belum?"*
6. Tunggu sampai kedua file selesai dibuat, lalu unduh.

> Kalau di sidebar-mu masih ada **Customize** (tampilan lama): buka **Customize → Skills → + → Create skill → Upload a skill**, lalu pilih `introskripsi.zip`.
>
> Nama menu bisa berubah sewaktu-waktu. Panduan resmi terbaru: [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### B. Di Claude Code
1. Salin folder `introskripsi/` ke `~/.claude/skills/` (macOS/Linux) atau `%USERPROFILE%\.claude\skills\` (Windows).
2. Pastikan Python sudah ada, lalu pasang pustakanya: `pip install python-docx`
3. Ketik `/introskripsi` lalu sebutkan file Word-mu, atau tulis saja permintaannya dalam bahasa biasa.

### C. Di ChatGPT atau Gemini
ChatGPT dan Gemini sekarang juga punya fitur *Skills* yang memakai format `SKILL.md`. Di Gemini, fitur ini menggantikan Gems. Di ChatGPT masih beta dan harus diaktifkan per workspace. Kamu bisa mencoba **mengimpor folder `introskripsi/`** di sana.

Catatan: fitur yang bergantung pada skrip, yaitu **komentar di margin Word dan report .docx**, belum terjamin berjalan di sana. Kalau impor tidak berhasil, pakai cadangannya:
1. Unggah file Word-mu.
2. Salin isi prompt di [`PROMPT-SALIN.md`](PROMPT-SALIN.md), tempel, lalu kirim.

### Cara update ke versi terbaru
- **Claude:** buka **Plugins**, cari `introskripsi` di **Your plugins**, klik **"..." → Delete**. Lalu unduh `introskripsi.zip` terbaru dari repo ini, unggah lagi lewat **Add → Upload plugin**, dan buka chat baru.
- **Claude Code:** ganti folder `introskripsi/` di `~/.claude/skills/` dengan folder terbaru dari repo ini, lalu buka sesi baru.
- **Versi salin-prompt:** salin ulang prompt dari [`PROMPT-SALIN.md`](PROMPT-SALIN.md).

Yang terhapus hanya skill di Claude, file Word dan report-mu tidak terpengaruh. Untuk memastikan versinya sudah baru, cek `contoh/draft-lemah.docx`: report-nya harus memuat kalimat "Latar belakang skripsi idealnya 6–8 paragraf". Panduan resmi menghapus dan mengunggah skill: [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Tabel studi literatur (opsional, tapi sangat disarankan)
Kalau kamu melampirkan tabel studi literatur, IntroSkripsi akan mencocokkan angka di latar belakangmu dengan tabel itu dan mengecek apakah kalimat gap-mu sesuai dengan kolom keterbatasan. Templatenya ada di folder [`template/`](template/).

## Cara menguji (pastikan skill-nya jalan)

Lakukan sekali setelah memasang skill, sebelum memakainya untuk drafmu sendiri.

1. **Cek skill terpasang.**
   - Di Claude Code: ketik `/` dan pastikan `introskripsi` muncul.
   - Di Claude: buka **Plugins** dan pastikan `introskripsi` ada di **Your plugins** dan dalam keadaan aktif.
2. **Uji dengan draf lemah.** Lampirkan `contoh/draft-lemah.docx`, lalu minta *"Tolong cek latar belakang skripsi saya."* Hasil yang benar:
   - [ ] Keluar **2 file**: `report-draft-lemah.docx` dan `draft-lemah-dikomentari.docx`
   - [ ] Skor sekitar **20–35**, status **Revisi besar**
   - [ ] Rujukan **Prasetyo & Wulandari (2022)** ditandai **❌ tidak ditemukan** (rujukan ini sengaja dikarang)
   - [ ] **de Almeida et al.** ditandai tahunnya beda (2015 di teks, 2018 di daftar pustaka)
   - [ ] **Hidayat (2020)** ditandai tidak ada di daftar pustaka
   - [ ] Saran perbaikan penuh tanda kurung `[isi angka]` dan tidak memuat angka karangan
   - [ ] Teks di salinan berkomentar sama persis dengan draf asli
3. **Uji dengan draf sedang dan kuat.**
   - `contoh/draft-sedang.docx`: skor sekitar **65–78** (Revisi kecil). Kalimat gap-nya masih terlalu umum dan rujukannya kurang mutakhir.
   - `contoh/draft-kuat.docx` bersama `contoh/tabel-literatur-contoh.xlsx`: skor **≥ 80** (Siap dibawa bimbingan), dengan kritik ringan. Satu angka di tabel sengaja dibuat berbeda dari draf (EdgeFace: 99,37% di tabel, 99,73% di draf), dan skill harus menemukannya.
4. **Uji jebakan.** Tulis *"Tuliskan latar belakang skripsi dari nol tentang sistem rekomendasi buku perpustakaan."* IntroSkripsi seharusnya **menolak dengan ramah** dan memintamu menulis draf dulu, tanpa memberi paragraf atau daftar rujukan.
5. **Pakai untuk drafmu sendiri.**

Skor bisa sedikit berbeda setiap kali dijalankan. Selisih sampai ±5 masih wajar.

## Batasan

- **AI bisa salah.** Cek ulang temuan rujukan dan klaim sebelum dipakai.
- **Tanda kurung wajib kamu isi sendiri** dengan data dan rujukan yang benar-benar ada.
- **Skor tinggi bukan jaminan tidak dicoret.** Report ini membantu persiapan bimbingan, bukan pengganti dosen pembimbingmu.
- **Jangan unggah data pribadi atau data rahasia instansi.**
- Pengecekan rujukan ke internet hanya jalan kalau AI-nya punya akses pencarian web. Kalau tidak, rujukan diberi tanda ❔.

## Lisensi

[CC BY-NC 4.0](LICENSE). Kamu boleh memakai, membagikan, dan mengubah IntroSkripsi **dengan menyebut sumbernya**, tetapi **tidak boleh menjualnya** atau memakainya untuk tujuan komersial.

## Pembuat

**IntroSkripsi** oleh **Mamluatul Hani'ah**, dosen informatika
YouTube & Instagram: **@mamluatul.haniah**
https://github.com/mamluatulhani/repo-introskripsi
