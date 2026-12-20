---
name: sambasku-video-style
description: Panduan gaya video promo SambasKu portrait 1080x1920 untuk TikTok, Reels, dan Shorts (area aman, presenter pixel-art sebagai pemanis, mockup screenshot lebar, backsound musik, sound effect, caption karaoke, koleksi aset). Pakai saat membuat atau merevisi video SambasKu dari narasi + screenshot aplikasi.
---

# Panduan Gaya Video SambasKu (v5)

Format: **portrait 1080x1920, 30 fps**, untuk TikTok, Instagram Reels, dan YouTube Shorts sekaligus. Token mesin-baca ada di `style_tokens.json`; angka tata letak ada di `scripts/layout.py` pada skill `sambasku-presenter-video`. Video SambasKu berorientasi screenshot: yang harus terbaca adalah layar aplikasi, bukan presenter.

## Alur kerja singkat
1. Koleksi aset yang diberikan (lihat "Koleksi aset").
2. Cari jeda narasi (`analyze_audio.py`), rencanakan adegan, tulis `targets.json`.
3. Tulis adegan di `render_video.py`, cek stills dengan `render_video.py frames ... --guides` sampai audit bersih.
4. Tulis cue efek suara (`SFX`), jalankan `render_video.py sfx`.
5. Render (`render_video.py all`), gabungkan dengan narasi + backsound + SFX (`assemble.py "Nama.mp4" --music <lagu>`), lalu caption (`capt.py`, audio ikut tersalin).

## Karakter visual
Dark navy bergaya "data story" (peta, wilayah emas yang menyala, kamera zoom, panel kaca, chip kuning) dengan presenter pixel-art di paling bawah sebagai pemanis. Gerak rapi dan terukur, tidak ada elemen yang goyang tanpa alasan.

## Warna
| Nama | RGB | Dipakai untuk |
|---|---|---|
| Navy | (8,15,44) ke (15,27,72), gradasi vertikal + titik grid tipis | adegan malam |
| Sunset | (20,30,88), (92,52,122), (214,110,92), (252,176,76) | adegan produk, manfaat, penutup |
| Kuning | (255,206,40) | chip, nomor header, progress bar, kata kunci |
| Ink | (16,26,62) | teks di atas kuning |
| Putih | (255,255,255) | judul |
| Soft | (196,208,240) | sub-judul |
| Emas | (214,168,46) | wilayah peta, cincin, aksen |
| Kaca | isi (14,26,72,226), garis (96,130,225,230) | panel dan pill |

Cahaya di belakang presenter: hangat (255,214,120) pada adegan sunset, biru dingin (110,150,255) pada adegan navy.

## Tipografi
**Poppins** (lisensi OFL, sudah ada di paket). Bold untuk judul, chip, label, caption. Medium untuk sub-judul dan catatan kaki.
- Judul: 54 sampai 64 px (hero 78 sampai 84), putih, tengah, y 380. Maksimal dua baris, 4 sampai 5 kata per baris.
- Chip kuning di bawah judul: 56 sampai 66 px, y 466, teks Ink, muncul dengan overshoot 0,5 detik.
- Chip header kiri atas: x 64, y 290, tinggi 64, bingkai kuning, titik kuning bernomor "01", judul 28 px.
- Logo kecil putih kanan atas: tinggi 46 px, tepi kanan x 1016, sejajar chip header.

## Tata letak (portrait sosmed, area aman)
TikTok, Reels, dan Shorts menimpa video dengan UI: tab dan pencarian di atas, nama akun, caption, dan musik di bawah, tombol suka, komentar, dan bagikan di kanan. Tata letak memakai margin paling ketat dari ketiganya.
- **Area aman** (teks, chip, label, CTA, visual utama): x 64 sampai 1016, y 270 sampai 1250; mulai y 840 ke bawah x maksimal 880 (kolom tombol). Di luar itu hanya latar, peta, confetti, properti dekoratif, dan presenter. Baris selebar layar (chip panjang, tiga kartu) harus selesai di atas y 840.
- 0 sampai 6 px: progress bar kuning di atas (dekoratif, tertutup status bar di ponsel).
- y 290: baris atas, chip header di kiri dan logo kecil di kanan.
- y 380: judul. y 466: chip kuning.
- y 560 sampai 1130: konten (peta, ponsel, kartu) berpusat di titik fokus (540,845), tempat mata pertama kali jatuh.
- Ponsel besar dan terpotong: skala dasar 0,80 (sekitar 400 px lebar), tepi atas di y 545, bagian bawah memudar di y 1050 sampai 1140 (di atas pita caption), jadi hanya bagian atas yang tampil. Layarnya di-zoom dan dipotong ke bagian yang penting (zoom 1,0 sampai 1,15 supaya teks di tepi tidak terpotong). Digambar sebelum teks supaya chip tetap di atas. Layar ponsel 476x1034, bezel 14. Kanvas perspektif `phone_crop` ikut membesar sesuai skala, jadi bingkai ponsel tidak terpotong pada skala di atas 1.
- y 1145 sampai 1245: pita caption karaoke. Teks adegan tidak boleh masuk ke sini.
- Presenter hanya pemanis, bukan informasi: diletakkan paling bawah dengan ukuran v5 (skala 2,4, titik tengah mata di (540,1500)). Rambutnya mulai sekitar y 1256, tepat di bawah area aman, dan boleh tertutup UI platform. Jangan taruh informasi di presenter dan jangan kecilkan konten demi presenter.
- **Adegan screenshot (satu ponsel), daftar `PIP` di `render_video.py`:** presenter turun dan memudar, lalu muncul lingkaran berisi wajahnya (radius 90, cincin kuning 6 px) di kiri bawah (160,1330), di bawah pita caption; gerak mulut dan kedip tetap jalan, transisi 0,7 detik di potongan adegan. Ponsel jadi **lebar: skala 1,35 (sekitar 680 px, x 200 sampai 880)**, tepat sampai batas kolom tombol, memudar di y 1170 sampai 1290. Karena tidak ada ruang di samping ponsel, label penjelas (mis. Penyanyi, Aransemen) ditaruh di dalam layar, rata kanan di ujung baris yang disorot (26 px). Adegan dua ponsel atau tanpa screenshot tetap memakai presenter besar di bawah.
- Pill sumber peta: dua baris, kiri bawah area konten di (64,1066).
- Cek dengan `render_video.py frames ... --guides`: area merah = tidak aman, biru = pita caption, tanda hijau = titik fokus. Audit harus bersih dari baris `UNSAFE` dan `CAPTION`.
- Angka margin platform adalah perkiraan (Shorts 288/192/672/48 dari Google, Reels sekitar 269/65/672, TikTok sekitar 220/150/440/40) dan bisa berubah saat aplikasi didesain ulang.

## Gerak
- Easing: expo-out untuk masuk, cubic in-out untuk kamera dan transisi, overshoot untuk pop. Tidak ada gerak linear.
- **Transisi antar-adegan:** garis cahaya diagonal, 0,36 detik, kemiringan 260 px. Presenter tetap di atas dan tidak ikut bertransisi.
- Setiap elemen masuk pada momen narasi (awal jeda atau frasa), jeda antar-elemen 0,4 sampai 0,9 detik.
- Kamera peta: keyframe (waktu, lon, lat, skala, y). Urutan khas: provinsi, masuk ke kabupaten, pin pantai, kota, lalu keluar lagi.
- Selalu ada "hidup" kecil: ponsel melayang pelan, glow wilayah berdenyut, garis putus-putus mengalir.
- Penutup: tagline di atas sunset + confetti, lalu CTA muncul dengan efek cincin (iris) sambil presenter memudar.

## Presenter
- 4 pose: `point` (menunjuk, menyebut sesuatu), `open` (menjelaskan), `think` (pertanyaan/masalah), `arms` (sambutan/penutup). Masing-masing bisa dicerminkan.
- Pose ganti di awal jeda bicara (dikurangi 0,14 detik): crossfade 0,12 detik + sedikit squash.
- Mulut mengikuti volume narasi, kedip tiap 2,6 sampai 4,4 detik, lengan bergerak mengikuti suara.
- Pose yang sama jangan lebih dari sekitar 8 detik, dan jangan ulang pose+arah yang sama berurutan.

## Caption karaoke
Pill gelap (8,14,40,222), Poppins Bold 50, tinggi 100, maksimal 4 kata dan lebar 680 px per potongan (supaya tidak kena kolom tombol), kata yang sedang diucapkan kuning (255,214,10), sisanya putih, di y 1195 dalam pita caption. Butuh teks narasi asli.

## Backsound musik
Setiap video memakai satu lagu latar dari `content_video/asset_library/backsound/` yang temanya cocok dengan isi video (contoh 03_karya: "Sambas Kote Budaye", karena bertema budaya dan muncul juga sebagai karya di aplikasi). `assemble.py --music <file>` mengurus semuanya:
- **Narasi tidak boleh kalah oleh musik.** Musik diatur 15 LU di bawah loudness narasi, lalu diredam lagi (sidechain, threshold 0,05, rasio 3) setiap kali narasi bicara. Hasil di 03_karya: saat bicara musik rata-rata 20,5 dB di bawah suara (suku kata paling pelan pun masih 12,5 dB), dan naik ke sekitar -32 dBFS di jeda.
- **Tidak boleh mulai dengan diam.** Jeda sunyi di awal lagu dipotong otomatis: lagu dimulai dari titik pertama yang terdengar (di atas -35 dBFS), fade-in hanya 0,12 detik untuk mencegah klik. Contoh: Sambas Kote Budaye dipotong 1,2 detik.
- Fade-out 3 detik di akhir, limiter supaya tidak clipping, lagu di-loop kalau lebih pendek dari video.
- Cek setelah mix: ukur musik yang sudah diredam terhadap narasi (bukan mix dikurangi narasi, karena delay AAC membuat hasilnya keliru). Target selisih saat bicara sekitar 18 sampai 24 dB.
- Lagu di folder backsound adalah karya orang lain (versi karaoke dari YouTube). Sebelum publikasi, pastikan izinnya dan cantumkan kredit lagu di caption postingan.

## Sound effect (SFX)
Setiap video diberi efek suara di momen yang memang bermakna, bukan di setiap partikel dekoratif. Semua suara disintesis sendiri oleh `sfx.py` (asli, tanpa urusan lisensi); salinannya ada di `asset_library/sfx/`.
| Jenis | Kapan | Puncak |
|---|---|---|
| whoosh | setiap transisi adegan (puncak tepat di potongan, bergeser kiri ke kanan mengikuti garis cahaya) | -16 dBFS |
| pop | chip atau kartu muncul (pergantian chip berurutan 1 sampai 3 dB lebih pelan) | -20 |
| blip | label kecil, node, atau gelembung "?" muncul | -25 |
| tap | ketukan jari di layar ponsel | -23 |
| chime | poin penting: nama fitur, reveal besar, frasa kunci | -21 |
| sparkle | ledakan percikan, logo pembuka | -24 |
| claps | tepuk tangan ("Keprok atuh!") | -19 |
| swell | iris CTA penutup (udara naik, akor berkilau saat reveal) | -18 |
- Cue ditulis di daftar `SFX` pada `render_video.py` dengan waktu yang sama dengan `t0` animasinya, jadi suara jatuh tepat di frame elemennya muncul. Whoosh transisi ditambahkan otomatis dari potongan adegan.
- `python3 render_video.py sfx` menulis `sfx.json`, lalu `assemble.py` mencampurnya di atas narasi dan backsound (`--no-sfx` untuk melewati).
- Efek tidak boleh menutupi narasi: 100 ms paling keras tiap efek tetap 11 sampai 15 dB di bawah median suara narasi (03_karya: 11,1 sampai 15,2 dB). Efek tidak diredam karena pendek dan potongan adegan selalu jatuh di jeda.

## Encode
Per adegan: libx264 crf 19. Akhir: crf 18 preset medium, AAC 192k. Tidak ada batas ukuran file.

## Kosakata adegan
Judul + logo, daftar kebutuhan + chibi laptop, zoom peta dengan chip bergantian, pin + rute jalan chibi, reveal produk sunset + ponsel 3D, jaringan avatar dan node, ponsel "satu aplikasi", kartu peluang UMKM, tangga kemajuan + chibi lari, jaringan di atas peta, kalimat dedikasi, tagline + CTA.

## Koleksi aset
Setiap kali membuat video, gambar dan video yang diberikan layak dikoleksi supaya bisa dipakai lagi suatu hari nanti kalau memang layak ditampilkan.
- Tulis `assets_meta.json` di folder input: deskripsi singkat dan jujur tiap aset, tag, timestamp untuk rekaman layar, dan catatan (misalnya ada wajah orang sungguhan, atau bagian yang harus dipotong).
- Jalankan `collect_assets.py`. Gambar dan video disalin ke `content_video/asset_library/images` dan `videos`, aset kembar dilewati berdasarkan hash, lalu `catalog.json` dan `catalog.md` diperbarui.
- Audio narasi dan file yang sudah ada di Asset Pack tidak dikoleksi.
- Sebelum minta screenshot baru, cek dulu `asset_library/catalog.md`.
