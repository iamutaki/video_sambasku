---
episode: 41_kenapa_login
judul: "Bisa Usul Kata Tanpa Login, Buat Apa Daftar?"
fitur: Tambah kata sebagai Anonim, foto sendiri dan Kontribusi Saya
tanggal: 2026-12-25
durasi_detik: perkiraan 80-88
jumlah_kata: 162
tempo_kata_per_detik:
audio: (belum)
video: (belum)
backsound:
presenter: gufron
lawan: baim
pemeran: gufron (presenter), baim (murid yang memotret kue)
status: draf
---

# Bisa Usul Kata Tanpa Login, Buat Apa Daftar?

## Brainstorming (bahan, tidak dibacakan)

Baim mau menyertakan foto kue yang sudah habis. Tamu bisa ikut mengisi kamus. Foto sendiri dan riwayat memberi alasan konkret untuk masuk. Simpan tutorial verifikasi email untuk episode lain dengan layar demo.

## Riset media sosial
Tanggal riset: 2026-12-25

| Sumber publik | Temuan dan kaitannya dengan penonton | Tagar pilihan |
|---|---|---|
| [YouTube, 23 Januari 2024](https://www.youtube.com/watch?v=JqS8JzfLIDA) | Judul menyebut versi bahasa Sambas. Pakai frasa lokal itu untuk penutur yang mau berbagi kata. | #bahasasambas |
| [YouTube, Batu Ma' Jage](https://www.youtube.com/watch?v=IGz7GNbmaMw) | Deskripsi memasangkan istilah Melayu Sambas dengan arti sehari-hari. Pilih contoh dari dapur keluarga. | #melayusambas |

Arah caption: Kue habis menyisakan foto. Tahan alasan perlu akun. Kedua tagar usulan berasal dari frasa yang terlihat, tanpa klaim tren. Hanya judul dan cuplikan deskripsi YouTube yang terbaca lewat pencarian. Halaman langsung dan komentar tidak terbuka, tanggal kedua belum terkonfirmasi. TikTok dan Facebook diblokir, Instagram tak memberi hasil relevan.

## Naskah
Baris tanpa label dibawakan Gufron. PENONTON adalah efek.

BAIM: Bisa usul tanpa LOGIN, buat apa daftar?
Kamu mau kirim kata apa, Baim?
BAIM: Rahasia, Ketua. Aku kan ANONIM!
PENONTON: (tertawa)

Namamu yang anonim. Katanya tetap ditulis!
Muridku sekalian, coba buka TAMBAH KATA di SambasKu.
Baca tulisan di atas. Kalau belum masuk, kamu bisa usul sebagai ANONIM.
Nah, kalau mau kasih gambar, kamu ambil dari mana?

BAIM: Dari GALERI, Ketua. Tadi aku motret kue bikinan nenek.
Coba baca keterangan di bagian GAMBAR.
BAIM: Oh, kalau mau pakai kamera atau galeri, mesti MASUK dulu!
Nah, itu alasan pertama. Sekarang coba tunjukkan kuenya.
BAIM: Tinggal FOTONYA, Ketua.
PENONTON: (tertawa)

BETUL APA BETUL?
PENONTON: BETULLL!

Kalau belum punya akun, pilih DAFTAR. Kalau sudah punya, pilih MASUK.
Ada satu lagi enaknya masuk sebelum kirim.
Buka PROFIL, lalu pilih KONTRIBUSI SAYA.
Di situ kamu bisa cek usulanmu. Yang ini, misalnya, sudah DISETUJUI.
BAIM: Kalau aku usul nenek bikin lagi?
Itu langsung ke DAPUR, Baim!
PENONTON: (tertawa)

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)

Mari lengkapi kamus bersama SambasKu.
BAIM: Kalau usul kata, kamu pilih ANONIM atau masuk dulu biar bisa pakai foto sendiri? Tulis di komentar!

## File suara

[ElevenLabs](elevenlabs.txt) untuk dialog bertag. [VoiceStudio](voicestudio.txt) untuk teks bersih per giliran.

### Giliran VoiceStudio
| Baris di `voicestudio.txt` | Pembicara | Profil |
|---|---|---|
| 1 | Baim | `orang_1` |
| 4 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 7 | Baim | `orang_1` |
| 10-13 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 16 | Baim | `orang_1` |
| 19 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 22 | Baim | `orang_1` |
| 25 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 28 | Baim | `orang_1` |
| 31-36 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 39 | Baim | `orang_1` |
| 42-46 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 49 | Baim | `orang_1` |

## Catatan rekaman

Satu take dua suara. Sisakan jeda untuk respons penonton.

### Suara penonton
Tawa pendek di tiga lelucon, crowd_betul setelah pertanyaan Gufron, tepuk tangan setelah KEPROK.

## Struktur dan visual (rencana)

Semua giliran Baim memakai say() dan nocap. Klip baru menunggu [rekaman](requirement.md).

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | Buat apa daftar? Rahasia | L4 | maroon | Frame 0 Baim heran dan Gufron, teks "Tanpa login bisa usul?", kartu kata dibalik, REACT | awal | boing |
| 2 | Anonim | L6 | teal | Kartu jadi form Tambah kata, sorot Anonim | match | tick |
| 3 | Foto kue nenek | L5 | sun | Baim bangga, ilustrasi kue di ponsel | zoom | shutter |
| 4 | Kamera atau galeri | L6 | navy | Ponsel bergulir ke petunjuk Gambar | match | tap |
| 5 | Tinggal fotonya, BETUL APA BETUL? | L3 | plum | Piring kosong, REACT, kerumunan | iris | scratch, crowd_betul |
| 6 | Daftar atau Masuk | L2 | teal | Sorot tiap pilihan lalu tampilkan sumber gambar setelah masuk | whip | pop |
| 7 | Profil | L6 | navy | Ponsel tetap, perbesar Kontribusi Saya lalu Disetujui | match | chime |
| 8 | Ke dapur, KEPROK ATUH! | L4 | sun | Baim menyodorkan piring, Gufron menunjuk dapur, REACT | stack | bonk, tepuk |
| 9 | Pilihan | L3 | teal | Kartu anonim pembuka bersanding dengan foto kue | match | tick |

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|

| Tamu boleh usul anonim, kamera dan galeri perlu akun | ../mobile/lib/features/contribution/presentation/pages/contribute_page.dart (allowLocalPick dan contributeSentGuest), widgets/contribute_images_field.dart dan ../mobile/lib/l10n/app_id.arb (contributeImagesHint) |
| Daftar dan Masuk | app_id.arb, authRegisterAction dan authLoginAction |
| Riwayat dan contoh Disetujui | ../mobile/lib/features/my_contributions/presentation/pages/my_contributions_page.dart dan asset_library/images/05_tambah_kata_kontribusi_saya.jpg |

## Teks unggahan (skill/copywriting.md bagian 7, tidak dibacakan)
Cover: Buat apa daftar?
Caption dan tagar ada di [caption.txt](caption.txt).
Komentar pertama: Kalau kuenya tinggal satu, kamu foto dulu atau langsung makan?

## Catatan untuk Tuan (cek sebelum generate voice)

- Siapkan suara Gufron (Mamaguf) dan Baim, satu take dialog. Penonton ditambahkan saat produksi.
- Cek apakah alasan memakai foto sendiri cukup dekat dengan pengalaman warga. Contoh status berasal dari usulan lain.

## Pola yang dipakai
Tebakan anonim, bukti di layar, piring kosong kembali di akhir.
