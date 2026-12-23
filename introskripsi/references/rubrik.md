# Rubrik IntroSkripsi (total 100)

Baca file ini sebelum memberi skor. Setiap butir punya tiga patokan: **penuh**, **sebagian**, dan **0**. Patokan itu adalah titik acuan, bukan satu-satunya nilai yang boleh dipakai. Nilai di antaranya boleh diberikan kalau kondisinya memang di antara dua patokan, misalnya 4 dari 5 untuk butir yang hampir penuh dengan satu kekurangan kecil. Tulis alasannya. Skor bagian adalah jumlah butirnya. Dengan cara ini skor bisa dijelaskan dan tidak berubah jauh kalau review diulang (target: selisih paling banyak ±5).

Semua bagian dinilai terhadap **judul skripsi**. Masalah di A harus masalah yang dijawab judul, dan penelitian terdahulu di B harus berhubungan dengan unsur judul (objek, masalah, metode, atau konteks). Masalah yang tidak cocok dengan judul membuat A4 paling tinggi "sebagian". Penelitian yang tidak jelas hubungannya dengan judul tidak dihitung sebagai sintesis (B1) dan tidak boleh menjadi dasar kalimat gap (B4).

Kalau suatu bagian memang tidak ada di draf (misalnya tidak ada penelitian terdahulu sama sekali), beri 0 untuk butir-butir bagian itu dan katakan terus terang di report.

## Gambaran latar belakang yang baik

Latar belakang skripsi yang kuat bisa dibaca sebagai satu argumen dengan tiga langkah:

- **A — Masalah.** Dibuka dari kondisi yang lebih luas (dunia/nasional), lalu menyempit ke masalah spesifik di objek atau lokasi penelitian. Ada angka dan rujukan. Ditutup dengan alasan kenapa masalah itu **masih** perlu diteliti: belum tuntas, makin memburuk, atau solusi yang ada belum cukup. Bagian ini membahas kondisi lapangan, belum membahas metode.
- **B — Penelitian terdahulu.** Penelitian sebelumnya dikelompokkan menurut pendekatan, lalu dibandingkan. Hasilnya ditulis dengan angka (akurasi, waktu, jumlah data, persentase), keterbatasannya disebut, dan bagian ini ditutup dengan kalimat gap yang tegas. Kalimat gap itu harus tumbuh dari keterbatasan yang baru dibahas.
- **C — Metode yang dipakai & alasannya.** Metode yang diusulkan dipilih karena menjawab keterbatasan di B. Paragraf terakhir mengarah ke judul skripsi dan boleh menyinggung singkat tujuan atau kontribusinya; rincian tujuan dan manfaat ada di subbab tersendiri.

Skripsi **tidak wajib punya novelty**. Jangan menuntut, menilai, atau menambahkan klaim kebaruan.

## A. Masalah — 20 poin

| Butir | Penuh | Sebagian | 0 |
|---|---|---|---|
| A1 Corong luas → spesifik | 5: ada konteks luas yang menyempit runtut ke masalah penelitian | 2–3: hanya luas atau hanya spesifik, atau menyempitnya melompat | 0: masalah tidak bisa ditemukan |
| A2 Data/angka | 5: masalah didukung angka yang relevan (statistik, laporan, hasil observasi) | 2–3: angka ada tapi tidak relevan dengan masalah, atau hanya satu angka umum | 0: tidak ada angka sama sekali |
| A3 Rujukan untuk klaim masalah | 5: klaim-klaim penting tentang masalah bersumber | 2–3: sebagian klaim tanpa rujukan | 0: semua klaim masalah berupa pendapat pribadi |
| A4 Masalah spesifik & alasan masih diteliti | 5: masalah nyata di objek/lokasi penelitian, ada alasan "masih perlu diteliti", dan belum melompat ke solusi | 2–3: alasan hanya berupa "penelitian ini penting dilakukan", atau paragraf masalah sudah membahas metode | 0: tidak ada masalah spesifik |

## B. Penelitian terdahulu — 35 poin

Ini bagian dengan bobot terbesar. Ulasan penelitian terdahulu yang kuat adalah dasar seluruh argumen latar belakang.

| Butir | Penuh | Sebagian | 0 |
|---|---|---|---|
| B1 Sintesis, bukan daftar nama | 8: penelitian dikelompokkan dan dihubungkan ("pendekatan berbasis X … sementara pendekatan Y …") | 3–5: sebagian dikelompokkan, sebagian masih "A meneliti …, B meneliti …" | 0: daftar nama satu per satu, atau B tidak ada |
| B2 Angka hasil | 7: penelitian kunci disebut beserta hasil kuantitatifnya | 2–5: hanya sebagian yang ada angkanya | 0: tidak ada angka hasil |
| B3 Keterbatasan & perbandingan | 6: keterbatasan tiap kelompok disebut, ada perbandingan atau perbedaan hasil antarpenelitian | 2–4: keterbatasan disebut umum ("masih ada kekurangan") atau tanpa perbandingan | 0: tidak ada keterbatasan ("terus kenapa?" tidak terjawab) |
| B4 Kalimat gap | 6: eksplisit, letaknya di akhir B, dan mengikuti logis dari keterbatasan | 2–4: gap tersirat, terlalu umum ("masih jarang diteliti"), atau letaknya salah | 0: tidak ada gap |
| B5 Kemutakhiran | 4: ≥60% rujukan ≤5 tahun dan ≥80% ≤10 tahun | 1–3: ≥40% ≤5 tahun atau ≥60% ≤10 tahun | 0: mayoritas >10 tahun |
| B6 Jumlah rujukan | 4: ≥10 entri daftar pustaka yang benar-benar dikutip di latar belakang | 2: 7–9 entri | 0: ≤6 entri |

Catatan B5–B6: hitung dari daftar pustaka (`baca_docx.py` sudah menghitung jumlah entri dan tahunnya), jangan menebak. Untuk level skripsi, 10 rujukan sudah cukup. Latar belakang dengan rujukan sedikit biasanya juga lemah di klaim (R2), jadi periksa keduanya. Tahun acuan adalah tahun saat review. Rujukan >10 tahun boleh dipakai kalau memang rujukan dasar (teori, metode asal, dataset standar). Sebutkan alasannya dan jangan dihukum. Ketiadaan rujukan seminal cukup menjadi saran ringan.

## C. Metode yang dipakai & alasannya — 15 poin

Bagian C cukup menjelaskan **metode apa yang dipakai dan kenapa**. Tujuan dan manfaat penelitian dibahas di subbab lain (rumusan masalah, tujuan, manfaat), jadi di latar belakang nilainya kecil saja.

| Butir | Penuh | Sebagian | 0 |
|---|---|---|---|
| C1 Metode & alasan memilihnya | 12: metode disebut jelas dan alasannya langsung menjawab keterbatasan/gap di B | 4–8: metode disebut tapi alasannya umum ("karena populer/akurat"), atau alasannya tidak berhubungan dengan B | 0: tidak ada metode yang disebut |
| C2 Tujuan & kontribusi disinggung | 3: paragraf akhir menyinggung singkat arah tujuan atau kontribusi | 1–2: disinggung tapi sangat umum | 0: tidak disinggung (cukup saran ringan, karena biasanya ada di subbab 1.4/1.5) |

## Alur — 15 poin

| Butir | Penuh | Sebagian | 0 |
|---|---|---|---|
| L1 Antarkalimat dalam paragraf | 5: tiap paragraf punya kalimat utama dan kalimat lain menjelaskannya | 2–3: ada kalimat pindah topik atau satu paragraf memuat dua gagasan | 0: sebagian besar paragraf tidak padu |
| L2 Antarparagraf & urutan A→B→C | 5: tiap paragraf tersambung (kalimat awal melanjutkan gagasan kalimat akhir paragraf sebelumnya), lingkup menyempit wajar, urutan A→B→C | 2–3: ada satu-dua lompatan topik (topik/objek/lokasi baru muncul tanpa pengantar) atau urutannya bolak-balik | 0: urutan acak |
| L3 Pengulangan & bagian membingungkan | 5: tidak ada ide berulang, kalimat jelas | 2–3: ada ide berulang, kalimat >40 kata, atau makna ambigu | 0: banyak bagian sulit dipahami |

Latar belakang skripsi idealnya 6–8 paragraf. Kalau kurang dari 6, sebutkan sebagai catatan di Cek Alur dan di rencana paragraf, tanpa pengurangan skor tersendiri (kekurangannya biasanya sudah terlihat di nilai A dan B).

Istilah teknis atau singkatan yang belum dijelaskan cukup menjadi catatan ringan (paling banyak −1), karena latar belakang skripsi informatika memang memuat istilah teknis.

## Rujukan, klaim & bahasa — 15 poin

| Butir | Penuh | Sebagian | 0 |
|---|---|---|---|
| R1 Rujukan | 5: semua sitasi ada di daftar pustaka dan sebaliknya, tahun cocok, format APA, rujukan bisa ditemukan | 2–3: 1–2 ketidakcocokan, format campur, atau ada nomor halaman | 0: banyak ketidakcocokan, atau ada rujukan yang tidak ditemukan dan tampak fiktif |
| R2 Klaim | 5: klaim penting didukung bukti, tidak ada overclaim atau generalisasi | 2–3: beberapa klaim tanpa bukti atau berlebihan | 0: banyak klaim tanpa bukti |
| R3 Bahasa akademik | 5: baku (EYD V), lugas, diksi tepat (tanpa personifikasi, kiasan perang/megah, kolokasi janggal, atau bahasa promosi), tanpa kata ganti orang, tanpa kalimat pengisi, paragraf ≥100 kata | 2–3: beberapa masalah bahasa | 0: gaya lisan/berita mendominasi |

## Status

| Skor | Status |
|---|---|
| ≥ 80 | **Siap dibawa bimbingan** |
| 60–79 | **Revisi kecil** |
| < 60 | **Revisi besar** |

Status harus cocok dengan isi report. Draf berskor 55 tidak boleh terdengar "hampir siap", dan draf berskor 85 tidak boleh punya prioritas perbaikan yang sangat berat.

## Patokan kalibrasi

- Draf yang rapi strukturnya tapi rujukannya hanya 5–6 belum pantas disebut kuat. Biasanya ada di kisaran **70-an** karena klaimnya banyak yang belum didukung.
- Draf yang memuat A, B, dan C lengkap, rujukannya beres, tapi penelitian terdahulunya tanpa angka biasanya berada di kisaran **70-an**.
- Draf berupa daftar nama penelitian tanpa angka dan tanpa kalimat gap, dengan banyak klaim tanpa rujukan, biasanya **di bawah 50**.
- Draf yang dikelompokkan, berangka, punya gap eksplisit yang dijawab metode di C, dan bahasanya rapi pantas mendapat **≥ 80**, meski masih ada catatan kecil.

## Status cek rujukan

| Tanda | Arti |
|---|---|
| ✅ Ditemukan | judul, penulis, dan tahun cocok dengan sumber yang benar-benar dibuka (sebut di mana: DOI, Google Scholar, situs penerbit) |
| ⚠️ Ada yang beda | sumbernya ada, tapi tahun, nama, atau judulnya berbeda dari yang ditulis |
| ❌ Tidak ditemukan | sudah dicari (judul, DOI) dan tidak ketemu. Mungkin salah tulis atau tidak ada. Minta mahasiswa mengecek sendiri |
| ❔ Tidak bisa dicek | tidak ada akses internet atau tidak ada informasi yang cukup untuk mencari |

Jangan pernah memberi ✅ dari ingatan.
