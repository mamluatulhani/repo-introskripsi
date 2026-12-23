# Contoh report (patokan isi & format)

Ini contoh report untuk draf **buatan** bertopik prediksi kepadatan parkir kampus (4 paragraf, 5 entri daftar pustaka). Nama penulis rujukan dibuat generik ("Penulis A") karena ini hanya contoh. Di report sungguhan, tulis nama dan tahun persis seperti di draf mahasiswa.

Tulis report sebagai Markdown dengan struktur ini, lalu ubah ke .docx dengan `scripts/buat_report.py`. Panjang wajar untuk report 3–6 paragraf: 4–8 halaman Word. Bagian yang tidak relevan tetap ditulis dengan judulnya plus satu kalimat (misalnya "Tabel studi literatur tidak dilampirkan …").

---

# Report IntroSkripsi: draf-parkir.docx

Tanggal review: 7 Desember 2026 · Bagian yang direview: 1.1 Latar Belakang (P1–P4) + Daftar Pustaka

## 1. Ringkasan

**Skor: 45/100 — Revisi besar.** Masalahnya sudah terlihat, tapi penelitian terdahulu masih berupa daftar nama tanpa angka dan tanpa kalimat gap, sehingga metode di P4 belum punya alasan yang kuat.

Latar belakang skripsi idealnya 6–8 paragraf; drafmu baru 4 paragraf. Paragraf yang perlu ditambahkan ada di bagian 13.

| Bagian | Skor | Catatan singkat |
|---|---|---|
| A Masalah | 11/20 | ada observasi lapangan, belum ada angka & rujukan |
| B Penelitian terdahulu | 9/35 | daftar nama, tanpa angka, tanpa gap, hanya 5 rujukan |
| C Metode & alasannya | 7/15 | LSTM dipilih "karena populer" |
| Alur | 9/15 | P3 → P4 melompat |
| Rujukan, klaim & bahasa | 9/15 | 1 rujukan tidak ditemukan, 1 sitasi tanpa daftar pustaka |
| **Total** | **45/100** | |

## 2. Peta A–B–C

| Paragraf | Label | Isi utama | Kata |
|---|---|---|---|
| P1 | A | kondisi parkir kampus padat | 78 |
| P2 | A → (melompat ke C) | mahasiswa terlambat, lalu langsung menyebut sensor | 92 |
| P3 | B | tiga penelitian disebut satu per satu | 64 |
| P4 | C | rencana membuat aplikasi prediksi | 85 |

Urutan sudah A → B → C, tapi P2 sudah membahas solusi sebelum B, dan semua paragraf kurang dari 100 kata.

**Kecocokan dengan judul.** Judul: "Prediksi Ketersediaan Slot Parkir Kampus Menggunakan LSTM". Unsurnya: objek = slot parkir kampus, masalah = ketersediaan yang tidak diketahui sebelum datang, metode = LSTM, konteks = kampus. Masalah di P1–P2 (parkir penuh, mahasiswa terlambat) cocok dengan judul.

| Penelitian di B | Yang dibahas | Relevansi | Alasan |
|---|---|---|---|
| Penulis A (2017) | sensor ultrasonik untuk deteksi slot | relevan sebagian | objeknya sama, tapi mendeteksi kondisi saat ini, bukan prediksi |
| Penulis B (2021) | kamera untuk deteksi slot | relevan sebagian | sama seperti di atas |
| Penulis C (2023) | LSTM untuk prediksi parkir | relevan langsung | objek dan metode sama |

Contoh dari draf lain, bila tidak cocok: judul "Klasifikasi Penyakit Daun Cabai Menggunakan CNN", tetapi P1–P2 membahas harga cabai yang naik-turun dan B mengutip penelitian peramalan harga komoditas. Masalah tidak cocok dengan judul (yang dijawab judul adalah penyakit daun, bukan harga), dan penelitian peramalan harga diberi label "tidak jelas hubungannya". Komentar margin: "Judulmu tentang penyakit daun cabai, tapi masalah yang dibahas di sini harga cabai. Masalah mana yang sebenarnya mau dijawab?"

## 3. Cek Bagian A — Masalah (11/20)

- **Corong (3/5):** P1 langsung masuk ke kampus tanpa konteks yang lebih luas (kota/nasional).
- **Data (2/5):** satu-satunya angka ("ratusan kendaraan") tidak spesifik.
  > "Setiap pagi ratusan kendaraan berebut tempat parkir di area kampus."
  Angka pastinya berapa, dan sumbernya apa (data satpam, observasi)?
- **Rujukan (2/5):** tidak ada rujukan di P1–P2.
- **Masalah spesifik (4/5):** masalah di lokasi penelitian jelas, tapi P2 sudah membahas sensor sebelum penelitian terdahulu dibahas.

## 4. Cek Bagian B — Penelitian terdahulu (9/35)

- **Sintesis (2/8):** masih daftar nama.
  > "Penulis A (2017) menggunakan sensor ultrasonik. Penulis B (2021) menggunakan kamera. Penulis C (2023) menggunakan LSTM."
- **Angka hasil (0/7):** tidak ada satu pun hasil kuantitatif.
- **Keterbatasan & perbandingan (2/6):** hanya "namun masih memiliki kekurangan", tanpa menyebut kekurangannya.
- **Kalimat gap (2/6):** tidak ada kalimat gap yang eksplisit.
- **Kemutakhiran (3/4):** 5 entri, 3 terbit ≤5 tahun (60%), 4 terbit ≤10 tahun (80%). Satu rujukan terbit 2012 dan bukan rujukan dasar, jadi sebaiknya diganti dengan yang lebih baru.
- **Jumlah rujukan (0/4):** hanya 5 entri di daftar pustaka. Untuk latar belakang skripsi, targetkan minimal 10 rujukan yang benar-benar kamu baca dan kutip.
- **Arah pencarian literatur:** coba kata kunci "parking occupancy prediction", "time series parking LSTM", dan "smart campus parking" di Google Scholar, IEEE Xplore, dan Garuda. Cari penelitian yang melaporkan MAE/RMSE supaya ada angka untuk dibandingkan.

## 5. Cek Bagian C — Metode & alasannya (7/15)

- **Metode & alasan (6/12):** P4 memilih LSTM "karena populer", padahal B belum menjelaskan kekurangan apa yang dijawab LSTM. Setelah gap di P3 ditulis, sambungkan alasannya langsung ke gap itu.
- **Tujuan & kontribusi disinggung (1/3):**
  > "Penelitian ini bertujuan membuat aplikasi prediksi parkir."
  Cukup disinggung singkat di sini, rinciannya di subbab tujuan dan manfaat. Arahkan ke hal yang bisa diukur (pembanding, metrik), bukan sekadar produk.

## 6. Saran perbaikan per paragraf

### P3 (B)

**Asli:**
> "Penulis A (2017) menggunakan sensor ultrasonik. Penulis B (2021) menggunakan kamera. Penulis C (2023) menggunakan LSTM. Namun masih memiliki kekurangan."

**Yang kurang:** daftar nama tanpa pengelompokan, tanpa angka hasil, keterbatasannya tidak disebut ("terus kenapa?"), dan tidak ada kalimat gap.

**Saran perbaikan:**
> Penelitian deteksi ketersediaan parkir umumnya memakai dua pendekatan, yaitu sensor fisik dan kamera. Sensor ultrasonik mencapai akurasi [isi angka] (Penulis A, 2017), tetapi [isi kekurangannya, mis. biaya pemasangan per slot]. Pendekatan berbasis kamera mencapai [isi angka] (Penulis B, 2021), namun [isi kekurangannya]. Kedua pendekatan tersebut hanya mendeteksi kondisi saat ini, belum memprediksi kepadatan beberapa jam ke depan. Penulis C (2023) memakai LSTM untuk prediksi dengan [isi metrik dan angka], tetapi [isi kekurangannya]. Namun, [tulis kalimat gap berdasarkan kekurangan di atas].

(Paragraf P1, P2, dan P4 ditulis dengan format yang sama.)

## 7. Cek Alur

| Dari → ke | Status | Catatan |
|---|---|---|
| P1 → P2 | ✅ nyambung | sama-sama membahas kepadatan |
| P2 → P3 | ⚠️ melompat | P2 sudah menyebut sensor, lalu P3 mengulang dari awal |
| P3 → P4 | ⚠️ melompat | tidak ada gap, jadi alasan memilih LSTM tidak terlihat |

Contoh lompatan topik dari draf lain (cara menulisnya di report):

| Dari → ke | Kalimat akhir P(n) | Kalimat awal P(n+1) | Status |
|---|---|---|---|
| P2 → P3 | "Fokus penelitian ini adalah prediksi kebutuhan air tanaman dari data sensor dan cuaca." | "Kopi arabika, komoditas unggulan dataran tinggi Jawa Timur, dipilih sebagai objek karena …" | ⚠️ lompatan topik: dari irigasi berbasis sensor (umum) langsung ke kopi arabika di Jawa Timur tanpa pengantar |

Contoh kalimat jembatan P2 → P3: "Kebutuhan air yang tepat sangat penting pada tanaman yang kualitas hasilnya peka terhadap kondisi lahan, salah satunya kopi arabika [rujukan]. Di Jawa Timur, [isi data luas lahan atau produksi kopi arabika] [rujukan]."

- **Dalam paragraf:** di P2, kalimat ke-3 pindah topik dari keterlambatan mahasiswa ke harga sensor.
- **Pengulangan ide:** "pentingnya parkir" muncul di P1 dan P4.
- **Bagian membingungkan:** satu kalimat di P4 panjangnya 47 kata.
- **Contoh kalimat jembatan P3 → P4:** "Berdasarkan keterbatasan tersebut, penelitian ini memakai [metode] untuk [isi tujuan terukur]."

## 8. Cek Rujukan

| Sitasi di teks | Di daftar pustaka | Keberadaan sumber | Klaim ↔ sumber |
|---|---|---|---|
| Penulis A (2017) | ✅ ada | ✅ ditemukan (DOI dibuka) | cek sendiri: abstrak tidak menyebut akurasi |
| Penulis B (2021) | ⚠️ tertulis 2020 di daftar pustaka | ⚠️ sumber terbit 2020 | — |
| Penulis C (2023) | ❌ tidak ada | ❔ tidak bisa dicek | — |
| — | Penulis D (2012) tidak dikutip di teks | ❌ tidak ditemukan di Google Scholar maupun Crossref | — |

Format: dua sitasi memakai nomor halaman. APA tidak memerlukannya untuk parafrase. Kelola rujukan dengan Mendeley supaya otomatis konsisten.

## 9. Cek tabel studi literatur

Tabel tidak dilampirkan. Buat tabel dengan kolom penulis, tahun, judul, DOI/link, metode, data, hasil (angka), dan keterbatasan. Kolom keterbatasan biasanya langsung memperlihatkan gap-nya. Template ada di repo IntroSkripsi (folder `template/`).

## 10. Cek Bahasa

| Kalimat asli | Masalahnya | Versi revisi |
|---|---|---|
| "Di era digital ini, parkir sangat penting bagi kita semua." | kalimat pengisi + kata ganti "kita" + tanpa data | "Ketersediaan parkir memengaruhi ketepatan waktu kehadiran mahasiswa [rujukan]." |
| "Hasilnya aplikasi jadi gak efisien." | "-nya" tidak jelas + kata tidak baku | "Hasil [isi penelitian yang dimaksud] menunjukkan bahwa aplikasi tersebut belum efisien dalam [isi aspek]." |

Sisanya: 2 kalimat >40 kata, 1 kalimat definisi ("Parkir merupakan …"), 3 paragraf <100 kata.

## 11. Cek Klaim

| Kalimat | Jenis | Saran lebih hati-hati |
|---|---|---|
| "Semua mahasiswa kesulitan mencari parkir." | generalisasi | "Sebagian mahasiswa [isi persentase dari survei] melaporkan kesulitan …" |
| "Belum ada penelitian prediksi parkir di kampus." | klaim gap | pastikan dulu lewat pencarian literatur ("campus parking prediction"). Tulis "masih terbatas" bila belum yakin |
| "Metode LSTM terbukti efektif." | overclaim | "LSTM mencapai [isi metrik dan angka] pada [isi data] [rujukan]." |

## 12. Versi gabungan saran perbaikan

**Draf saran untuk dibawa bimbingan, bukan naskah final.** Versi ini belum lengkap karena hanya memperbaiki paragraf yang sudah kamu tulis. Paragraf yang masih kurang ada di rencana paragraf bagian 13.

> (P1–P4 hasil perbaikan disusun A → B → C dengan kalimat jembatan. Tidak ada angka, rujukan, atau klaim baru. Semua tanda kurung tetap.)

**Yang wajib kamu isi sendiri (7 bagian):**
1. P1: [isi angka jumlah kendaraan vs kapasitas] + [rujukan]
2. P2: [isi waktu keterlambatan rata-rata]
3. P3: [isi angka] akurasi sensor ultrasonik (Penulis A, 2017)
4. P3: [isi angka] dan [isi kekurangannya] untuk kamera (Penulis B, 2021)
5. P3: [isi metrik dan angka] LSTM (Penulis C, 2023)
6. P3: [kalimat gap]
7. P4: [isi alasan memilih LSTM berdasarkan gap di P3]

## 13. Prioritas & persiapan bimbingan

**3 prioritas perbaikan:**
1. Ubah P3 dari daftar nama menjadi kelompok pendekatan berangka, lalu tutup dengan kalimat gap.
2. Hubungkan pilihan metode di P4 dengan gap tersebut.
3. Beri angka dan rujukan untuk masalah di P1–P2, lalu pindahkan pembahasan sensor dari P2 ke P3.

**Rencana paragraf supaya latar belakang lebih baik:**

Latar belakang skripsi idealnya 6–8 paragraf; drafmu baru 4 paragraf.

| No | Bagian | Yang dibahas | Status |
|---|---|---|---|
| 1 | A | konteks luas: data jumlah kendaraan atau kepadatan parkir di tingkat kota/nasional | belum ada, perlu ditulis |
| 2 | A | kondisi kampus: kapasitas slot, jam penuh, lama mencari parkir, dan kenapa fasilitas yang ada belum cukup | sudah ada: P1–P2, perlu angka |
| 3 | B | pendekatan sensor: metode, angka hasil, kekurangan | sudah ada: P3, baru satu kalimat |
| 4 | B | pendekatan kamera: metode, angka hasil, kekurangan | sudah ada: P3, baru satu kalimat |
| 5 | B | pendekatan prediksi kepadatan: metode, metrik, kekurangan | belum ada, perlu ditulis |
| 6 | B | perbandingan antarpendekatan, ditutup kalimat gap | belum ada, perlu ditulis |
| 7 | C | alasan memilih LSTM yang menjawab gap, data yang dipakai, dan cara mengukur keberhasilan | sudah ada: P4, alasannya perlu diperkuat |

**Pertanyaan yang mungkin ditanya dosen/penguji:**
- "Kenapa harus LSTM? Kekurangan penelitian sebelumnya apa yang kamu jawab?"
- "Data kepadatan parkirnya dari mana dan berapa lama?"
- "Keberhasilannya diukur dengan apa?"

**Checklist sebelum bimbingan:**
- [ ] Semua tanda kurung sudah diisi dengan data dan rujukan asli
- [ ] Rujukan yang ❌/⚠️ sudah dicek ulang
- [ ] Tiap paragraf ≥100 kata dan satu gagasan
- [ ] Tidak ada kata ganti orang dan kalimat pengisi

*Report ini membantu persiapan bimbingan, bukan pengganti dosen pembimbingmu.*

IntroSkripsi oleh Mamluatul Hani'ah · YouTube & IG: @mamluatul.haniah · https://github.com/mamluatulhani/repo-introskripsi
