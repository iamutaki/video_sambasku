---
episode: 42_kritik_saran
judul: "Bisa Kasih Saran ke SambasKu Tanpa Login?"
fitur: Kritik & Saran (Eksplorasi > kartu Kritik & Saran) kirim masukan anonim atau dengan lampiran
tanggal:
durasi_detik: perkiraan 84-92
jumlah_kata: 150
tempo_kata_per_detik:
audio: (belum)
video: (belum)
backsound:
presenter: gufron
lawan: santri
pemeran: gufron (presenter), santri (murid yang ragu mau komplain)
status: draf
---

# Bisa Kasih Saran ke SambasKu Tanpa Login?

## Brainstorming (bahan, tidak dibacakan)

Santri punya keluhan kecil soal aplikasi tapi menahan diri karena belum login. Gufron menunjukkan pintu Kritik & Saran di bawah Eksplorasi. Intinya: tamu boleh kirim masukan, cuma tampil sebagai Anonim dan tidak bisa lampirkan gambar. Kalau masuk akun, bisa pakai lampiran. Fakta dari kode mobile: CTA `exploreFeedbackCtaTitle/Subtitle`, halaman `feedbackTitle` "Kritik & Saran" (`ReportBugPage` mode feedback, route `/feedback`), field minimal 10 karakter sampai 2000, tombol "Kirim Masukan", guest = anonim + tanpa lampiran gambar, kirim ke endpoint bug report.

Satu sudut yang ditahan: bedah perbedaan feedback vs lapor bug (dua mode satu halaman). Simpan untuk episode lain.

## Riset media sosial
Tanggal riset: 2026-12-26

| Sumber publik | Temuan dan kaitannya dengan penonton | Tagar pilihan |
|---|---|---|
| [YouTube, "Cara Memberi Masukan Aplikasi di Play Store"](https://www.youtube.com/watch?v=J8eK9F9h0YI) | Pembanding umum: orang mencari cara memberi masukan aplikasi lewat jalur resmi. Dipakai untuk memahami kata "masukan" yang akrab, bukan klaim performa. | #sambasku (brand) |
| [TikTok pencarian "kritik dan saran aplikasi"](https://www.tiktok.com/search?q=kritik%20dan%20saran%20aplikasi) | Kueri pencarian menunjukkan frasa "kritik dan saran aplikasi" dipakai orang saat mencari contoh/cara. Hasil tidak dibuka per video; dipakai hanya sebagai sinyal frasa, bukan bukti tren. | #aplikasilokal |
| [Instagram pencarian "bahasa Sambas"](https://www.instagram.com/explore/tags/bahasasambas/) | Tagar lokal dipakai pada unggahan bertema bahasa Sambas; relevan sebagai jangkar lokal audiens SambasKu. Hanya dipakai sebagai sinyal frasa/tagar. | #bahasasambas |

Arah caption: situasi orang punya keluhan soal aplikasi tapi menahan diri karena belum daftar. Jawaban (bisa kirim tanpa login, anonim) disimpan untuk video. Nama fitur dan karakter tidak disebut. Frasa "kritik dan saran" dipakai alami.

Keterbatasan: akses TikTok/Instagram/Facebook terbatas untuk dibaca rinci di lingkungan ini; sumber dipakai sebagai sinyal frasa pencarian, bukan bukti tren atau angka. Buka ulang sumber sebelum tayang.

## Naskah
Bahasa Indonesia santai. Baris tanpa label dibawakan Gufron. PENONTON adalah penanda efek dan tidak masuk rekaman.

SANTRI: Mau komplain, tapi aku belum punya akun, Ketua.
Komplain apa dulu, Santri?
SANTRI: Tombolnya kecil. Tapi aku kan tamu.
PENONTON: (tertawa)
Tamu juga boleh ngomong, kok.
Muridku sekalian, buka tab Eksplorasi.
Gulir ke bawah pelan-pelan.
Ada kartu Kritik dan Saran. Ketuk.
Halaman ini buat ide, masukan, atau hal yang kurang pas.
Belum masuk akun juga bisa kirim.
Cuma namamu tampil sebagai Anonim.
SANTRI: Jadi tetap bisa nyentil, ya?
PENONTON: (tertawa)

ASKULU KULU!
PENONTON: Wooow!
Tulis masukanmu, minimal sepuluh huruf.
Ceritakan yang kamu alami, singkat saja sudah cukup.
Kalau sudah masuk akun, kamu bisa tambah gambar.
Kalau belum masuk akun, kirim saja dulu, itu tetap membantu.
SANTRI: Sepuluh huruf doang? Itu mah sekali napas.
PENONTON: (tertawa)

BETUL APA BETUL?
PENONTON: BETULLL!
Masukan dari kamu bikin SambasKu lebih enak dipakai.
Kalau ada yang kurang pas, bilang aja langsung.
Satu pesan kecil bisa jadi perbaikan besar untuk kita semua.

KEPROK ATUH!
Mari bantu merapikan SambasKu bersama.
SANTRI: Kamu tim langsung bilang atau tim simpan dulu dalam hati?

## File suara

[ElevenLabs](elevenlabs.txt) untuk dialog bertag. [VoiceStudio](voicestudio.txt) untuk teks bersih per giliran.

### Giliran VoiceStudio
| Baris di `voicestudio.txt` | Pembicara | Profil |
|---|---|---|
| 1 | Santri | `orang_2` |
| 4 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 7 | Santri | `orang_2` |
| 10-16 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 19 | Santri | `orang_2` |
| 22-27 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 30 | Santri | `orang_2` |
| 33-41 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 44 | Santri | `orang_2` |

## Catatan rekaman

### Suara penonton
- BETUL APA BETUL? -> PENONTON: BETULLL! (crowd_betul, wajib)
- KEPROK ATUH! -> PENONTON: sorak + tepuk tangan (crowd_cheer/claps)
- ASKULU KULU! -> PENONTON: Wooow! (crowd_wow/sparkle)
- Baris lucu -> crowd_laugh sesuai momen

## Struktur dan visual (rencana)

| # | Momen | Tata letak | Warna | Visual | Transisi | SFX |
|---|---|---|---|---|---|---|
| 1 | Hook: mau komplain tapi belum punya akun | L5 | maroon | Santri close-up ragu, balon "belum punya akun"; teks hook "MAU KOMPLAIN, TAPI..." | cut | pop |
| 2 | Tamu boleh ngomong | L1 | navy | Gufron menenangkan, chip "Tamu boleh kirim" | match (balon ke chip) | chime |
| 3 | Buka Eksplorasi, gulir bawah, ketuk kartu | L2 | navy | Rekaman/screenshot Eksplorasi digulir ke bawah, tunjuk kartu Kritik & Saran lalu tap | wipe | whoosh, tap |
| 4 | Halaman Kritik & Saran, bisa anonim | L2 | teal | Halaman Kritik & Saran: hero + field "Kritik atau saran" + info "Anonim" untuk guest | push | pop |
| 5 | Tetap bisa nyentil | L1 | teal | Santri sheepish/cheeky, gelembung singkat | slide | blip, crowd_laugh |
| 6 | ASKULU KULU! bisa kirim | L3 | sun | Kinetik "TAMU BISA KIRIM!" besar | cut | sparkle, crowd_wow |
| 7 | Minimal 10 huruf, contoh singkat, lampiran kalau login | L4 | plum | Split: kiri guest (anonim, tanpa gambar) / kanan login (bisa tambah gambar) | match (kartu) | pop |
| 8 | Sepuluh huruf doang | L5 | plum | Close-up Santri lega/lucu | cut | boing, crowd_laugh |
| 9 | BETUL APA BETUL + manfaat | L1 | navy | Gufron semangat, chip "Bikin SambasKu lebih enak" | cut | crowd_betul |
| 10 | Jembatan: bilang langsung, pesan kecil jadi perbaikan | L1 | teal | Gufron hangat, contoh pesan singkat muncul sebagai chip | slide | chime |
| 11 | KEPROK ATUH + CTA + pertanyaan | L1 | sun | CTA, kerumunan, chip pertanyaan komentar di area aman | fade | clap, crowd_cheer |

Jarak BETUL APA BETUL (beat 9) ke KEPROK ATUH (beat 11) = 2 babak (beat 10 isi + CTA), aman.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Ada kartu CTA Kritik & Saran di halaman Eksplorasi | `mobile/lib/features/explore/presentation/pages/explore_page.dart` (`_ExploreFeedbackCtaCard`, `exploreFeedbackCtaTitle/Subtitle`) |
| Tap CTA membuka route `/feedback` | `mobile/lib/features/report_bug/report_bug_router.dart` (`ReportBugRouter.feedback`) |
| Halaman judul "Kritik & Saran", intro ide/masukan/hal kurang pas | `mobile/lib/l10n/app_id.arb` (`feedbackTitle`, `feedbackIntro`) |
| Tamu bisa kirim, tampil sebagai Anonim | `mobile/lib/l10n/app_id.arb` (`feedbackGuestAnonymous`), UI `report_bug_page.dart` (isGuest) |
| Tamu tidak bisa lampirkan gambar; login bisa lampirkan | `mobile/lib/l10n/app_id.arb` (`feedbackGuestLoginHint`), field lampiran hanya saat `!isGuest` |
| Deskripsi minimal 10 karakter, maks 2000 | `mobile/lib/features/report_bug/presentation/report_bug_page.dart` (`trimmed.length >= 10`, counter `/2000`) |
| Tombol "Kirim Masukan", sukses toast terima kasih | `mobile/lib/l10n/app_id.arb` (`feedbackSubmit`, `feedbackThanks`) |
| Submit ke `/api/v1/bug-reports` dengan description/images/appVersion/platform | `mobile/lib/features/report_bug/data/bug_report_repository.dart` |

## Teks unggahan (skill/copywriting.md bagian 7, tidak dibacakan)
Cover: Punya keluhan?
Caption dan tagar ada di [caption.txt](caption.txt).
Komentar pertama: Kalau ada satu hal yang pengin kamu ubah di SambasKu, apa duluan?

## Catatan untuk Tuan (cek sebelum generate voice)

Layar yang harus direkam ada di [requirement.md](requirement.md).

## Pola yang dipakai
- **Hook:** situasi ragu (mau komplain tapi belum punya akun). Kata pertama "Mau" (beda dari 41 "Bisa"/40 "Kok"/39 "Orang-orangan"/38 "Aku").
- **Seruan titik balik:** ASKULU KULU! (ekspresif, beda dari 41 tanpa seruan titik balik, 40 YAK BAYAK!, 39 JAH GAJAH!, 38 BUSSSSONG DIH!).
- **Lelucon:** "tapi aku kan tamu", "tetap bisa nyentil ya", "sepuluh huruf doang? sekali napas".
- **Penutup:** adu pilihan A/B bisa dijawab tanpa akun.
