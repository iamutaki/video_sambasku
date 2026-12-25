# Perkembangan video SambasKu

Catatan ini merangkum perubahan yang bisa dipakai lagi. Klik nama aturan untuk membukanya di [SKILL.md](SKILL.md). Klik judul episode untuk melihat evaluasi lengkap, termasuk koreksi yang hanya berlaku di video itu.

`[x]` berarti penerapannya sudah diperiksa dan aturannya ada di skill utama. `[ ]` menandai pekerjaan yang masih terbuka. Hasil audit teknis dan angka penonton dicatat terpisah.

## Masih terbuka

Temuan review 25 Desember 2026. Pindahkan butir ke riwayat setelah tindakan dan buktinya tersedia.

- [ ] **Periksa isi rekaman yang sudah masuk.** Episode 23, 24, 25, 27 dan 28 punya MP3 di `input/asli/`. Jumlah dan durasinya sudah dicatat di `requirement.md`. Cocokkan dialog dan urutannya dengan naskah sebelum produksi. Layar wajibnya belum ada.
- [ ] **Periksa tempo [episode 28](videos/28_sorotan/narasi.md).** Simulasi pemangkasan jeda memperkirakan durasi turun dari 105,4 ke 100,9 detik. Target produksi maksimal 90 detik. Durasi akhir belum diuji.

## Perbaikan lintas episode

### 25 Desember 2026

- [x] [Strategi konten](SKILL.md#naskah), [Pemeriksaan sebelum tayang](SKILL.md#sebelum-render-penuh-dan-sebelum-serah) dan [Evaluasi performa](SKILL.md#setelah-serah). Tiga aturan ini masuk checklist inti atas izin Tuan, dengan cara kerja di [panduan konten](skill/content.md). [Alat konten](engine/content.py) diuji di salinan terpisah. QA yang gagal dan angka performa yang keliru ditolak. Status siap tayang batal saat caption atau video berubah.
- [x] [Naskah suara](SKILL.md#naskah). [Pemeriksa naskah](engine/check_narasi.py) sekarang membandingkan isi tiap dialog, bukan hanya urutan pembicara. Teks lama episode 30, 31 dan 32 ditolak, termasuk “lalu perbaiki” yang hilang. Setelah diselaraskan, episode 23 sampai 35 lulus.
- [x] [Pilihan rekaman](SKILL.md#naskah). `requirement.md` episode 23, 24, 25, 27 dan 28 tidak lagi menyebut folder kosong. [Audit konten](engine/content.py) menghitung 30 rekaman yang masuk dan layar wajib yang belum ada.
- [x] [Ekspresi dialog](SKILL.md#adegan-dan-gerak). `GAZE` dan `LGAZE` mengarahkan wajah ke objek yang dibahas. [Uji ekspresi](engine/check_acting.py) lulus untuk kedua arah. Dengan opsi kosong, 14 gambar episode 12 dari detik 0 sampai 74 tetap identik.
- [x] [Ekspresi dialog](SKILL.md#adegan-dan-gerak). Opsi `REACTION_MARKS=False` mempertahankan ekspresi wajah tanpa simbol di sekitar kepala. Diperiksa pada gambar pratinjau [episode 35](videos/35_mode_offline/narasi.md) saat Baim dan Gufron berdialog. Dengan opsi bawaan, gambar episode 12 di detik 0, 1 dan 2,5 tetap identik.

- [x] [Riwayat perbaikan](SKILL.md#setelah-serah). Setiap evaluasi produksi punya ringkasan di sini. [Pemeriksa catatan](engine/check_notes.py) mencocokkan rujukan aturan dan menelusuri evaluasi yang belum tercatat.
- [x] [Naskah suara](SKILL.md#naskah). Pisahkan dialog bertag untuk ElevenLabs dan teks bersih untuk VoiceStudio. Tabel giliran tetap di `narasi.md`. [Pemeriksaan suara](engine/check_narasi.py) lulus di 33 folder. Seluruh 290 giliran VoiceStudio yang sudah ada tetap sama.
- [x] [Riset unggahan](SKILL.md#naskah). [Template episode baru](engine/new_episode.py) menyediakan `caption.txt`. Saat menulis narasi, simpan sumber riset di `narasi.md`. Uji pemeriksa menolak caption kosong, `#sambasku` yang hilang dan tagar tambahan tanpa baris sumber. Relevansi tetap dinilai dengan membaca unggahannya.
- [x] [Riset unggahan](SKILL.md#naskah). [Panduan caption](skill/copywriting.md#menulis-captiontxt) memakai teks polos tanpa ikon dan emoji. [Pemeriksa unggahan](engine/check_narasi.py) menolak ikon di pembuka dan kredit musik. Caption episode 23 sampai 34 sudah dibersihkan tanpa mengubah tagar atau informasi lagu.

### 24 Desember 2026

Perubahan berikut tersedia untuk produksi baru setelah episode 26. Video yang sudah jadi tetap menggunakan versi saat dirender.

- [x] [Pembuka dan penutup](SKILL.md#naskah). Dari 21 naskah episode 14 sampai 34, 18 diawali “Ketua”. Laporan [`--copy`](engine/check_narasi.py) kini memperlihatkan pengulangan, isi tiga detik pertama dan pertanyaan penutup sebelum rekaman.
- [x] [Kursor ketukan](SKILL.md#adegan-dan-gerak). Telunjuk sarung tangan putih berada di sisi kiri kepalan. Pergelangan berputar di tepi layar supaya manset tetap terlihat. [Panduan penunjuk](skill/retensi.md) menjelaskan cara mengecek posisi ketukan.
- [x] [Gerak kamera](SKILL.md#adegan-dan-gerak). [Template](engine/templates/render_video.py) mengaktifkan `SMOOTH_MOTION` agar kamera bisa bergerak kurang dari satu piksel per langkah. [Uji gerak](engine/check_motion.py) memeriksa pergeseran layar dan transisi panel.
- [x] [Ekspresi dialog](SKILL.md#adegan-dan-gerak). Dengan `ACTING`, lawan bicara bisa menoleh, mencondongkan tubuh dan mengangguk sambil mendengar. [Uji ekspresi](engine/check_acting.py) memeriksa gerak kedua karakter.
- [x] [Tiga detik pertama](SKILL.md#adegan-dan-gerak). Perintah [`render_video.py hook`](engine/scene_main.py) memeriksa kehadiran tokoh dan teks sejak bingkai pertama serta waktu reaksi pembicara.

## Evaluasi per video

### [36 · Follow warga · v2](videos/36_follow_warga/narasi.md#retro-produksi-25-desember-2026) · 25 Desember 2026

- [x] [Jeda dan waktu dialog](SKILL.md#suara). Waktu adegan ditulis per baris dialog dengan `lt()` dan `lw()`, jadi adegan pratinjau langsung mengikuti rekaman asli. Nota sobek yang hilang 0,2 detik sebelum potongan kini bertahan sampai adegan berganti. Rinciannya di [poin 32](skill/pelajaran.md).
- [x] [Fokus visual](SKILL.md#adegan-dan-gerak). Gambar utama di tiga adegan diperbesar. Audit komposisi: tokoh yang lebih berat dari isi turun dari 9 ke 8 adegan dari 16, median isi 50%.
- [x] [Alat bersama](SKILL.md#engine). Gambar kecil gaya kartu dipindahkan ke [card_draw.py](engine/card_draw.py) dan dipakai di seluruh episode ini.
- [x] [Sprite baru](SKILL.md#adegan-dan-gerak). Garis luar Napi, Gufron, dan Santri di v1 bergerigi. Versi HD ketiganya dibuat ulang dengan [rematte.py](asset_library/sprites_hd/rematte.py) dan dipakai di v2. Cek wajah lulus dan posisi mata serta mulut tidak bergeser.

### [26 · Kata hari ini · v1](videos/26_kata_hari_ini/narasi.md#retro-produksi-24-desember-2026) · 24 Desember 2026

- [x] [Sorotan kontrol](SKILL.md#adegan-dan-gerak). Bingkai gabungan Font dan Rasio memotong judul Editor. Keduanya kini disorot bergantian sesuai ucapan. Setelah editor ditampilkan penuh dengan latar terang, isi zona konten adegan 11 naik dari 19% ke 84% dalam audit komposisi.

### [22 · Dicari warga · v1](videos/22_dicari_warga/narasi.md#retro-produksi-2026-12-24-setelah-qa-pass-v1) · 24 Desember 2026

- [x] [Transkrip](SKILL.md#suara). [`asrfix.py`](engine/asrfix.py) memisahkan seruan yang terbaca sebagai satu kata. Pada episode 22, waktu hasil otomatis berbeda 0,03 detik dari koreksi manual.
- [x] [Ketepatan penanda](SKILL.md#adegan-dan-gerak). Sorot teks saat kamera memperbesar layar dan akhiri sorotan sebelum berganti adegan. Sapuan penanda pada 890 bingkai selesai tanpa temuan.

### [21 · Beta · v1](videos/21_beta/narasi.md#retro-produksi-2026-12-23-setelah-qa-pass-v1) · 23 Desember 2026

- [x] [Pilihan rekaman](SKILL.md#naskah). Rekaman ElevenLabs di `input/asli/` sempat terlewat. Alur sekarang memeriksa dua lokasi sebelum meminta suara baru. Video v1 memakai rekaman Tuan.
- [x] [Judul dan label](SKILL.md#adegan-dan-gerak). Lembar kontak memperlihatkan label menabrak judul pada dua adegan. Jika ada judul, posisi label di bawahnya dipindah ke y 520.

### [20 · Level dan gelar · v1](videos/20_level_gelar/narasi.md#retro-produksi-v1-2026-12-23) · 23 Desember 2026

- [x] [Ketepatan penanda](SKILL.md#adegan-dan-gerak). Pemeriksaan beberapa gambar melewatkan sorotan yang melayang saat layar bergulir. Sapuan setiap 0,1 detik menangkap kesalahan pada versi lama dan lulus setelah koreksi.
- [x] [Transkrip](SKILL.md#suara). Angka yang dikenali sebagai digit dicocokkan dengan ejaan naskah. Selisih waktu terhadap koreksi manual maksimal 0,05 detik pada uji episode 20.

### [19 · Usaha · v5](videos/19_usaha/narasi.md#retro-produksi-v5-2026-12-23-suara-elevenlabs-setelah-qa-pass) · 23 Desember 2026

- [x] [Jeda dan waktu dialog](SKILL.md#suara). Jeda penonton 1,36 detik sempat terpangkas menjadi 0,55 detik. [Pemangkas jeda](engine/tighten.py) kini mempertahankan jeda mulai 1,2 detik. Saat mengganti rekaman, waktu adegan dipetakan ulang per baris. Versi v5 lulus QA.

### [19 · Usaha · v4](videos/19_usaha/narasi.md#retro-produksi-2026-12-23-setelah-qa-pass-v4) · 23 Desember 2026

- [x] [Sambungan akhir](SKILL.md#adegan-dan-gerak). Render sempat berhenti pada detik 76,53 ketika kartu pembuka muncul kembali dengan ukuran nol. Penggambaran sekarang menunggu ukuran yang valid. Versi v4 lulus QA.

## Sebelum evaluasi rutin

- [x] **23 Desember 2026 · Episode 18.** [Alat bersama](SKILL.md#engine). Penunjuk ketukan, panel, dan label yang dipakai berulang dipindahkan ke [engine](engine/scene_kit.py) sebagai `finger_at`, `panel` dan `ctag`.
- [x] **22 Desember 2026 · Episode 14 dan 15.** [Fokus visual](SKILL.md#adegan-dan-gerak). [Audit komposisi](skill/pelajaran.md#audit-motion-designer-sosmed-wajib-mulai-episode-16) mengukur median isi zona konten 22% dan 27%. Sejak episode 16, satu objek utama mendapat ruang lebih besar dengan target median minimal 30%.
