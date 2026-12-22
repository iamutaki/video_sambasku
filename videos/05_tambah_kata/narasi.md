---
episode: 05_tambah_kata
judul: "Cara kontribusi kosakata di SambasKu"
fitur: Tambah Kata (usul kata baru, usulkan banyak sekaligus)
tanggal: 2026-12-20
durasi_detik: 80.32
jumlah_kata: 194
tempo_kata_per_detik: 2.42
audio: videos/05_tambah_kata/tambah_kata.mp3 (ElevenLabs)
video: "videos/05_tambah_kata/work/SambasKu Tambah Kata v1.mp4" (+ captions, cover)
backsound: sambas_kote_budaye.mp3 (lisensi: belum)
status: video jadi (v1), belum diposting
---

# Cara kontribusi kosakata di SambasKu

## Naskah
Satu kalimat per baris; jeda antarbaris jadi jeda bicara dan tempat potongan adegan.

Warga Sambas sekalian.
Kalau kamu sudah download SambasKu, selamat! Kamu resmi jadi salah satu pendukung proyek digital kami.
Tapi kalau aplikasinya cuma nongkrong di HP, sebelahan sama aplikasi olahraga yang tidak pernah dibuka...

Kalau sudah daftar, jangan lupa ikut kontribusi: usulkan kata, verifikasi, atau nilai usulan warga lain.
Mulainya gampang. Di beranda, ketuk Tambah Kata.
Tulis kata Sambasnya dulu. SambasKu langsung cek, sudah ada di kamus atau belum.
Kalau sudah ada, tenang, kamu tetap boleh menambah makna baru. Jadi tidak ada drama rebutan kata.
Lalu isi terjemahan Indonesia, atau penjelasan artinya.

Bingung merangkai penjelasan? Ketuk ikon buku, definisi dari KBBI bisa langsung kamu pakai.
Pilih kelas katanya, lalu pencet Kirim Usulan.
Kata kirimanmu tidak langsung masuk kamus, dicek dulu oleh warga di Periksa Kata.
Caranya sudah kita bahas di episode sebelumnya, dan kamu sudah nonton...
BETUL APA BETUL?
Kalau belum, mampir dulu, biar tidak bengong di depan tombol panah.

Kepala lagi penuh kosakata? Pakai Usulkan banyak sekaligus, sampai sepuluh kata sekali kirim.
Cocok buat kamu yang kosakatanya lebih banyak dari isi dompet.
KEPROK ATUH!
Yuk, lengkapi kamus bahasa kita bersama SambasKu.
Kata Sambas apa yang mau kamu usulkan pertama kali? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Tempel apa adanya ke ElevenLabs (model dengan audio tag, stability Natural, suara sama dengan 03_karya dan 04_verifikasi). Panduan: `README.md` bagian "Generate voice (ElevenLabs)".

```
[warmly] Warga Sambas sekalian.
[cheerful] Kalau kamu sudah download SambasKu, selamat! Kamu resmi jadi salah satu pendukung proyek digital kami.
[teasing] Tapi kalau aplikasinya cuma nongkrong di HP, sebelahan sama aplikasi olahraga yang tidak pernah dibuka...

[friendly] Kalau sudah daftar, jangan lupa ikut kontribusi: usulkan kata, verifikasi, atau nilai usulan warga lain.
[cheerful] Mulainya gampang. Di beranda, ketuk Tambah Kata.
Tulis kata Sambasnya dulu. SambasKu langsung cek, sudah ada di kamus atau belum.
[reassuring] Kalau sudah ada, tenang, kamu tetap boleh menambah makna baru. [playfully] Jadi tidak ada drama rebutan kata.
[friendly] Lalu isi terjemahan Indonesia, atau penjelasan artinya.

[curious] Bingung merangkai penjelasan? [cheerful] Ketuk ikon buku, definisi dari KBBI bisa langsung kamu pakai.
Pilih kelas katanya, lalu pencet Kirim Usulan.
[serious] Kata kirimanmu tidak langsung masuk kamus, dicek dulu oleh warga di Periksa Kata.
[teasing] Caranya sudah kita bahas di episode sebelumnya, dan kamu sudah nonton...
[playfully] BETUL APA BETUL?
[laughs] Kalau belum, mampir dulu, biar tidak bengong di depan tombol panah.

[curious] Kepala lagi penuh kosakata? [cheerful] Pakai Usulkan banyak sekaligus, sampai SEPULUH kata sekali kirim.
[playfully] Cocok buat kamu yang kosakatanya lebih banyak dari isi dompet.

[excited] KEPROK ATUH!

[warmly] Yuk, lengkapi kamus bahasa kita bersama SambasKu.
[curious] Kata Sambas apa yang mau kamu usulkan pertama kali? [cheerful] Tulis di komentar ya!
```

## Struktur dan visual
Waktu dari Whisper (`work/asr.json`, dikoreksi: BETUL APA BETUL, Kalau, KEPROK ATUH, Yuk diambil dari segmen suara; aslinya `asr_whisper.json`). Potongan adegan: 7.75 / 14.3 / 21.18 / 24.8 / 35.88 / 45.28 / 48.25 / 57.09 / 62.67 / 71.86.

| # | Mulai | Selesai | Kalimat | Visual di video |
|---|---|---|---|---|
| 1 | 0.00 | 1.36 | Warga Sambas sekalian. | S0 logo + peta, "Warga Sambas!" |
| 2 | 1.80 | 7.54 | Kalau kamu sudah download SambasKu, selamat! Kamu resmi jadi ... | S0 "Sudah download SambasKu?", chip "Selamat!" + sparkle + confetti, lalu "Kamu resmi jadi" + chip "pendukung proyek digital" |
| 3 | 7.72 | 13.92 | Tapi kalau aplikasinya cuma nongkrong di HP, ... | S1 layar HP generik (3x4 ikon): ikon SambasKu tidur "zzz", cincin di SambasKu + Olahraga, lalu Olahraga berdebu + sarang laba-laba |
| 4 | 14.38 | 20.96 | Kalau sudah daftar, jangan lupa ikut kontribusi: ... | S2 sunset, chip "jangan lupa ikut kontribusi", tiga kartu Usulkan / Verifikasi / Nilai muncul per kata |
| 5 | 21.22 | 24.56 | Mulainya gampang. Di beranda, ketuk Tambah Kata. | S3 ponsel lebar: Beranda, sorot + ketuk tile Tambah Kata, chip "Tambah Kata" + chime |
| 6 | 24.82 | 29.18 | Tulis kata Sambasnya dulu. SambasKu langsung cek, ... | S4 rekaman: keyboard, kata "ngupi" diketik ke kolom, label "memeriksa kata...", chip "sudah ada atau belum?" |
| 7 | 29.18 | 35.60 | Kalau sudah ada, tenang, ... drama rebutan kata. | S4 rekaman: bagian Makna, sorot + ketuk "Tambah makna", Makna 2 muncul, label "makna baru", chip "tanpa drama rebutan kata" |
| 8 | 35.78 | 39.24 | Lalu isi terjemahan Indonesia, atau penjelasan artinya. | S5 rekaman Makna 1: kotak Terjemahan lalu Penjelasan arti dicentang saat disebut |
| 9 | 39.52 | 45.00 | Bingung merangkai penjelasan? Ketuk ikon buku, ... KBBI ... | S5 gelembung "?", lalu form: sorot + ketuk ikon buku, chip "definisi KBBI siap pakai" + chime |
| 10 | 45.30 | 48.04 | Pilih kelas katanya, lalu pencet Kirim Usulan. | S6 form bagian bawah, sorot + ketuk Kirim Usulan |
| 11 | 48.32 | 52.78 | Kata kirimanmu tidak langsung masuk kamus, dicek dulu ... | S7 sunset, ponsel Periksa Kata, chip merah "tidak langsung masuk kamus", lalu "di Periksa Kata" + chime, sorot kolom panah |
| 12 | 53.04 | 56.84 | Caranya sudah kita bahas di episode sebelumnya, ... | S7 kartu cover episode 04 muncul di atas ponsel, chip "di episode sebelumnya" / "kamu sudah nonton..." |
| 13 | 57.21 | 58.10 | BETUL APA BETUL? | S8 chip putih "BETUL APA BETUL?" + tiga gelembung "?" |
| 14 | 58.50 | 62.50 | Kalau belum, mampir dulu, biar tidak bengong di depan tombol panah. | S8 kartu cover episode 04, lalu dua tombol panah besar + gelembung "...", presenter berpikir |
| 15 | 62.82 | 68.20 | Kepala lagi penuh kosakata? Pakai Usulkan banyak sekaligus, ... | S9 ponsel lebar: Usulkan banyak, sorot judul lalu "Maksimal 10 kata" + tabel, chip "10 kata sekali kirim" |
| 16 | 68.20 | 71.74 | Cocok buat kamu yang kosakatanya lebih banyak dari isi dompet. | S9 kartu dompet "Rp0" + ngengat terbang keluar |
| 17 | 72.01 | 73.03 | KEPROK ATUH! | S10 chip besar + tepuk tangan + confetti + dua chibi, presenter lompat |
| 18 | 73.34 | 76.20 | Yuk, lengkapi kamus bahasa kita bersama SambasKu. | S10 kartu CTA (iris) + form di ponsel |
| 19 | 76.20 | 79.98 | Kata Sambas apa yang mau kamu usulkan pertama kali? Tulis di komentar ya! | S10 kartu ajakan komentar + chip "Tulis di komentar ya!" sampai frame terakhir |

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Tile "Tambah Kata" ada di Beranda (dan tab Kontribusi), membuka halaman Usulkan | `mobile/lib/features/dictionary/presentation/widgets/action_chips_row.dart`; ARB `dictProposeChip`, `contributeTitle` |
| Setelah kata diketik, aplikasi mengecek apakah kata sudah ada di kamus | ARB `contributeChecking`, `contributeLemmaAvailable`, `contributeDuplicateExists` |
| Kata yang sudah ada tetap boleh diusulkan untuk menambah makna baru (atau mendukung makna yang ada) | ARB `contributeDuplicateExists`, `contributeDuplicateSheetSupport` |
| Isian makna: Terjemahan dan/atau Penjelasan arti, lalu kelas kata | ARB `contributeWhatYouKnowGuide`, `contributeWordClassLabel` |
| Ikon buku mengambil definisi dari KBBI | ARB `contributeKbbiHint`, `contributeKbbiSheetTitle` |
| Gambar (maks 3), pelafalan, kategori, sinonim/antonim/variasi opsional | ARB `contributeImagesHint`, `contributeCompletenessHint` |
| Tombol kirim berlabel "Kirim Usulan" | ARB `contributeSubmitCta` |
| Kata kiriman menunggu voting warga (label Menunggu pengecekan) | ARB `contributeSentPending`, `contributeSentPublishedBody` |
| Usulkan banyak sekaligus, maksimal 10 kata per sesi | ARB `contributeBulkTitle`; `bulk_submit_word_state.dart` `maxRows = 10` |
| Cara voting/verifikasi | episode `04_verifikasi.md` |

Catatan:
- Teknisnya tamu (belum login) juga bisa mengirim usulan (`contributeSentGuest`); naskah tetap menyasar yang sudah daftar sesuai brief, karena nilai/vote dan gambar dari kamera/galeri butuh login.
- "Tayang dengan label Menunggu pengecekan" disederhanakan jadi "tidak langsung masuk kamus" supaya konsisten dengan 04_verifikasi.

## Pola yang dipakai
- **Pembuka sesuai brief:** apresiasi yang sudah download, lalu ajakan untuk yang sudah daftar ikut usul, verifikasi, dan menilai.
- **Nuansa lucu:** aplikasi "nongkrong" sebelah aplikasi olahraga yang tidak pernah dibuka (baris 3), "drama rebutan kata" (7), "bengong di depan tombol panah" (14), "kosakata lebih banyak dari isi dompet" (16). Lelucon selalu menempel ke informasi, tidak berdiri sendiri.
- **Karakter narasi (revisi Tuan):** seruan dihemat. `INAMA SYUDUDU!`, `MAKOLI INA!`, dan `ASKOLI MAKOLI INA INA NYA!` dibuang karena episode ini tutorial langkah demi langkah tanpa momen before/after yang besar. Yang tersisa: sapaan "Warga Sambas sekalian" (pengganti "Sodara"), `BETUL APA BETUL?` (varian `BETUL TIDAK?`) untuk konfirmasi sudah nonton episode 04 (13), `KEPROK ATUH!` sebelum CTA (17), penutup pertanyaan komentar (19).
- **Busur cerita:** apresiasi -> lelucon "cuma pajangan" -> tiga peran kontribusi -> langkah Tambah Kata (cek kata, makna, KBBI, kirim) -> antre di Periksa Kata (rujuk episode 04) -> bonus usul banyak -> ajakan.
- Baris kosong di naskah = jeda panjang antarbabak (pembuka, langkah isi, kirim dan cek, bonus, penutup).

## Catatan untuk episode berikutnya
- Tempo 2,42 kata/detik (194 kata, 80,3 dtk), sedikit lebih cepat dari 04 (2,34). Pakai sekitar 2,4 kata/detik untuk perkiraan durasi.
- Whisper lagi-lagi menaruh seruan terlalu awal (KEPROK ATUH 0,27 dtk, BETUL APA BETUL 0,09 dtk) dan "Kalau belum" 0,4 dtk; dikoreksi dari segmen suara.
- Rekaman demo tidak memuat: mengetik kata, pesan "sudah ada di kamus", sheet KBBI, pilih kelas kata. Diganti: kata "ngupi" diketik di atas frame rekaman, label "memeriksa kata...", sorotan ikon buku, dan teks chip. Kalau mau lebih meyakinkan, rekam ulang alur lengkap (ketik kata yang sudah ada, ketuk ikon buku, pilih kelas kata di mode Lengkap, kirim).
- Rekaman detik 43,6 ke atas (beranda dengan avatar dan control center) diblur penuh dan tidak dipakai.
- Visual lelucon dibuat sendiri (layar HP generik, sarang laba-laba, dompet + ngengat): tanpa merek lain selain SambasKu.
- (isi setelah posting: performa, komentar yang masuk)
