---
episode: 04_verifikasi
judul: "Bagaimana sistem voting dan pengecekan di SambasKu"
fitur: Periksa Kata (Voting Warga, verifikasi makna)
tanggal: 2026-12-20
durasi_detik: 74.8
jumlah_kata: 175
tempo_kata_per_detik: 2.34
audio: videos/04_verifikasi/verifikasi.mp3 (ElevenLabs)
video: videos/04_verifikasi/work/SambasKu Verifikasi v1.mp4 (+ captions, cover)
backsound: sambas_kote_budaye.mp3 (lisensi: belum)
status: video jadi (v1), belum diposting
---

# Bagaimana sistem voting dan pengecekan di SambasKu

## Naskah
Versi final yang direkam (`videos/04_verifikasi/narasi.txt`).

Sodara, sodara sekalian.
Kamus itu harus bisa dipercaya.
BETUL TIDAK?
Nah, di SambasKu, kamu bisa ikut menjaganya.
Setiap kata yang diusulkan warga tidak langsung masuk kamus.
Kata itu menunggu dulu di Periksa Kata, supaya bisa kita cek bersama.
Caranya gampang.
Kalau kamu yakin artinya sudah benar, pencet panah atas.
Kalau menurutmu bukan, pencet panah bawah.
Setiap pilihanmu bernilai satu poin.
Belum yakin? Lewati saja, tidak apa-apa.
MAKOLI INA!
Begitu sebuah kata mengumpulkan plus lima poin, kata itu langsung terverifikasi!
Tapi kalau poinnya sampai minus lima, kata itu dianggap tidak valid.
INAMA SYUDUDU!
Selama belum sampai di situ, kamu masih boleh mengubah pilihanmu.
Terus, kalau sudah terverifikasi, apa masih bisa salah?
Bisa saja. Kalau warga menilainya keliru sampai minus lima, kata itu kembali menunggu untuk dicek ulang.
ASKOLI MAKOLI INA INA NYA!
Jadi kamus ini dijaga banyak orang, bukan satu orang saja.
Dan kalau kamu rajin, setelah lima usulan, kamu bahkan bisa mengajukan diri jadi verifikator.
KEPROK ATUH!
Yuk, jaga bahasa kita bersama SambasKu.
Kata apa yang menurutmu paling sering salah diartikan? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Tempel apa adanya ke ElevenLabs (model dengan audio tag, stability Natural, suara sama dengan 03_karya). Panduan: `README.md` bagian "Generate voice (ElevenLabs)".

```
[warmly] Sodara, sodara sekalian.
Kamus itu harus bisa dipercaya.
[playfully] BETUL TIDAK?
[friendly] Nah, di SambasKu, kamu bisa ikut menjaganya.
Setiap kata yang diusulkan warga tidak langsung masuk kamus.
Kata itu menunggu dulu di Periksa Kata, supaya bisa kita cek bersama.
[cheerful] Caranya gampang.
Kalau kamu yakin artinya sudah benar, pencet panah atas.
Kalau menurutmu bukan, pencet panah bawah.
Setiap pilihanmu bernilai SATU poin.
[reassuring] Belum yakin? Lewati saja, tidak apa-apa.

[excited] MAKOLI INI!

Begitu sebuah kata mengumpulkan plus LIMA poin, kata itu langsung terverifikasi.
[serious] Tapi kalau poinnya sampai minus lima, kata itu dianggap tidak valid.

[dramatic] INAMA SYUDUDU!

[friendly] Selama belum sampai di situ, kamu masih boleh mengubah pilihanmu.
[curious] Terus, kalau sudah terverifikasi, apa masih bisa salah?
[pause] Bisa saja. Kalau warga menilainya keliru sampai minus lima, kata itu kembali menunggu untuk dicek ulang.

[excited] ASKOLI MAKOLI INA INA NYA!

[proud] Jadi kamus ini dijaga banyak orang, bukan satu orang saja.
Dan kalau kamu rajin, setelah lima usulan, kamu bahkan bisa mengajukan diri jadi verifikator.

[excited] KEPROK ATUH!

[warmly] Yuk, jaga bahasa kita bersama SambasKu.
[curious] Kata apa yang menurutmu paling sering salah diartikan? [cheerful] Tulis di komentar ya!
```

## Struktur dan visual
Waktu dari Whisper (`work/asr.json`). Tiga seruan Sambas memakai batas segmen suara, karena Whisper meleset 0,3 sampai 0,5 dtk lebih awal di kata-kata itu. Potongan adegan: 5.79 / 12.66 / 16.92 / 29.46 / 39.84 / 45.21 / 55.04 / 66.45.

| # | Mulai | Selesai | Kalimat | Visual di video |
|---|---|---|---|---|
| 1 | 0.00 | 1.66 | Sodara, sodara sekalian. | S0 logo + peta, "Sodara!" |
| 2 | 2.16 | 4.50 | Kamus itu harus bisa dipercaya. | S0 "Kamus itu harus" + chip "bisa dipercaya" |
| 3 | 4.76 | 5.40 | BETUL TIDAK? | S0 chip putih "BETUL TIDAK?" + gelembung "?" |
| 4 | 5.90 | 9.00 | Nah, di SambasKu, kamu bisa ikut menjaganya. | S1 ponsel lebar: Beranda, sorot + ketuk menu Periksa kata |
| 5 | 9.26 | 12.42 | Setiap kata yang diusulkan warga tidak langsung masuk kamus. | S1 chip merah "tidak langsung masuk kamus" |
| 6 | 12.64 | 16.66 | Kata itu menunggu dulu di Periksa Kata, supaya bisa kita cek bersama. | S2 ponsel: halaman Periksa Kata, chip "Periksa Kata" + chime |
| 7 | 16.98 | 17.96 | Caranya gampang. | S3 rekaman: chip "caranya gampang" |
| 8 | 18.20 | 21.42 | Kalau kamu yakin artinya sudah benar, pencet panah atas. | S3 rekaman: ketuk panah atas (hijau), chip hijau |
| 9 | 21.62 | 23.92 | Kalau menurutmu bukan, pencet panah bawah. | S3 rekaman: ketuk panah bawah (merah), chip merah |
| 10 | 24.18 | 26.34 | Setiap pilihanmu bernilai satu poin. | S3 sorot kolom panah, chip "1 pilihan = 1 poin" |
| 11 | 26.66 | 28.64 | Belum yakin? Lewati saja, tidak apa-apa. | S3 rekaman: kartu digeser, "Lewati" |
| 12 | 29.60 | 30.74 | MAKOLI INA! | S4 chip besar "MAKOLI INA!" + sparkle + chime |
| 13 | 31.04 | 35.48 | Begitu sebuah kata mengumpulkan plus lima poin, kata itu langsung terverifikasi! | S4 kartu simulasi: hitungan naik ke +5, cap TERVERIFIKASI |
| 14 | 35.48 | 39.64 | Tapi kalau poinnya sampai minus lima, kata itu dianggap tidak valid. | S4 hitungan turun ke -5, cap TIDAK VALID |
| 15 | 40.01 | 41.45 | INAMA SYUDUDU! | S5 chip besar "INAMA SYUDUDU!" + chime |
| 16 | 41.73 | 45.06 | Selama belum sampai di situ, kamu masih boleh mengubah pilihanmu. | S5 ponsel: hasil voting, ketuk ganti arah, chip "pilihanmu masih bisa diubah" |
| 17 | 45.06 | 48.36 | Terus, kalau sudah terverifikasi, apa masih bisa salah? | S6 ponsel: detail kata, sorot centang, gelembung "?" |
| 18 | 48.74 | 54.88 | Bisa saja. Kalau warga menilainya keliru sampai minus lima, kata itu kembali menunggu untuk dicek ulang. | S6 "Bisa saja!", chip "minus lima poin" lalu "kembali menunggu", centang berubah jadi jam |
| 19 | 55.18 | 57.14 | ASKOLI MAKOLI INA INA NYA! | S7 chip besar "ASKOLI MAKOLI INA INA NYA!" + chime |
| 20 | 57.39 | 60.64 | Jadi kamus ini dijaga banyak orang, bukan satu orang saja. | S7 jaringan 8 warga mengelilingi kamus |
| 21 | 60.84 | 66.30 | Dan kalau kamu rajin, setelah lima usulan, kamu bahkan bisa mengajukan diri jadi verifikator. | S7 chip "setelah 5 usulan" lalu "jadi verifikator", avatar Verifikator |
| 22 | 66.60 | 67.48 | KEPROK ATUH! | S8 chip besar "KEPROK ATUH!" + tepuk tangan + confetti |
| 23 | 67.82 | 70.38 | Yuk, jaga bahasa kita bersama SambasKu. | S8 kartu CTA (iris) |
| 24 | 70.62 | 74.40 | Kata apa yang menurutmu paling sering salah diartikan? Tulis di komentar ya! | S8 kartu ajakan komentar + chip "Tulis di komentar ya!" sampai frame terakhir |

## Fakta dan sumbernya
Semua klaim di naskah diambil dari aplikasi, bukan karangan:
| Klaim | Sumber |
|---|---|
| Setiap kosakata/makna usulan warga masuk voting dulu sebelum terverifikasi | `mobile/lib/l10n/app_id.arb` `periksaKataGuideIntro` |
| Panah atas = setuju ("Sudah pas", hijau), panah bawah = tidak ("Perlu dicek ulang", merah); "Lewati" membuat kartu tidak muncul lagi | `docs/produk/periksa-kata.md` (2 tombol besar panah atas/bawah); ARB `periksaKataAgree`, `periksaKataDisagree`, `periksaKataSkip` |
| Satu pilihan = satu poin; +5 poin (selisih) = terverifikasi otomatis. Syarat "minimal 5 pemilih" tidak disebut karena selisih +5 pasti berasal dari minimal 5 pemilih | ARB `periksaKataGuideRuleVerifyBody`; `docs/produk/periksa-kata.md` (ambang N/U default 5 di `app_settings`) |
| -5 poin = ditolak otomatis (di naskah: "dianggap tidak valid") | ARB `periksaKataGuideRuleRejectBody` |
| Pemilih kurang dari 5 atau selisih -4 sampai +4: tetap menunggu (voting terbanyak tampil teratas) | ARB `periksaKataGuideRuleWaitBody`; `docs/api/60-api-vote-check-deck.md` |
| Satu suara per warga per makna; vote bisa direvisi selama status masih menunggu | `docs/produk/periksa-kata.md` (unique user, meaning; Riwayat) |
| Makna yang sudah terverifikasi dengan selisih -5 kembali menunggu (unverify + reset vote) | `docs/produk/periksa-kata.md` (trust-makna-hot-loop) |
| Tim verifikator; warga bisa mengajukan diri setelah minimal 5 pengajuan terkirim | `docs/mobile/09-mobile-verifier-application.md`; `docs/api/03-api-kontribusi-verifikasi.md` |

Catatan: secara teknis yang dinilai adalah tiap **makna** sebuah kata; naskah menyebut "kata" supaya mudah dipahami. Angka 5 adalah nilai default `app_settings` dan bisa diubah admin. Cek nilainya di produksi sebelum voice di-generate.

## Pola yang dipakai
- **Nada manusiawi (revisi dari masukan):** menyapa langsung dengan "kamu", kalimat sehari-hari ("Caranya gampang", "Lewati saja, tidak apa-apa"), aturan dijelaskan sebagai poin (+1 per pilihan, +5 terverifikasi, -5 tidak valid) dan tombol konkret (panah atas/bawah), bukan istilah sistem ("selisih", "pemilih", "otomatis").
- **Karakter narasi** (lihat `README.md`): `BETUL TIDAK?` untuk konfirmasi (baris 3), `MAKOLI INA!` dan `ASKOLI MAKOLI INA INA NYA!` sebelum info menarik (baris 12 dan 19), `INAMA SYUDUDU!` setelah "Tapi" (baris 14-15), `KEPROK ATUH!` sebelum berakhir (baris 22), penutup berupa pertanyaan yang mengajak berkomentar (baris 24).
- **Busur cerita:** premis (kamus harus dipercaya) -> ajakan (kamu ikut menjaga) -> fitur (Periksa Kata) -> cara (panah, poin) -> aturan +5/-5 -> pertanyaan (masih bisa salah?) -> nilai (banyak orang) -> naik level (verifikator) -> ajakan.
- Seruan masing-masing di baris sendiri, tidak ada dua seruan berdekatan.

## Istilah Sambas
| Istilah | Arti | Catatan |
|---|---|---|
| Sodara | (isi) | sapaan pembuka |
| BETUL TIDAK? | (bahasa Indonesia) | konfirmasi ke penonton |
| MAKOLI INI | (isi) | sebelum info menarik |
| ASKOLI MAKOLI INA INA NYA | (isi) | sebelum info menarik |
| INAMA SYUDUDU | (isi) | setelah penyangkalan / TAPI, NAMUN, KECUALI |
| KEPROK ATUH | (isi) | sebelum konten berakhir |

## Catatan untuk episode berikutnya
- Tempo 2,34 kata/detik, lebih cepat dari 03_karya (2,03): 175 kata jadi 74,8 dtk, bukan perkiraan 86 dtk. Untuk perkiraan durasi episode ElevenLabs berikutnya, pakai sekitar 2,3 kata/detik.
- Whisper salah menempatkan waktu seruan Sambas (MAKOLI, INAMA SYUDUDU, ASKOLI) 0,3 sampai 0,5 dtk lebih awal. Waktu adegan dan caption seruan diambil dari segmen suara (`analyze_audio.py`); `work/asr.json` sudah dikoreksi, aslinya di `asr_whisper.json`.
- Naskah rekaman memakai "MAKOLI INA!" (bukan "MAKOLI INI!" seperti draf).
- (isi setelah posting: performa, komentar yang masuk)
