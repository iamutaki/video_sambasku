---
name: sambasku-video-style
description: Panduan gaya video promo SambasKu portrait 1080x1920 untuk TikTok, Reels, dan Shorts (area aman, presenter kartun sebagai pemanis, mockup screenshot lebar, backsound musik, sound effect, caption karaoke, koleksi aset). Pakai saat membuat atau merevisi video SambasKu dari narasi + screenshot aplikasi.
---

# Panduan Gaya Video SambasKu (v6)

Format: **portrait 1080x1920, 30 fps**, untuk TikTok, Instagram Reels, dan YouTube Shorts sekaligus. Token mesin-baca ada di `style_tokens.json`; angka tata letak ada di `engine/layout.py`. Video SambasKu berorientasi screenshot: yang harus terbaca adalah layar aplikasi, bukan presenter.

## Cara membaca panduan ini (hemat token, wajib)
Berlaku untuk semua agent (Claude Code, Hermes, Cursor, OpenCode); aturan kerja umum ada di `AGENTS.md`. File ini hanya inti: struktur, alur kerja, checklist aturan wajib, dan peta bagian. Isi lengkap setiap aturan ada di `skill/*.md`. Baca file rujukan sesuai tahap, jangan semuanya sekaligus.

| Tahap | Baca |
|---|---|
| Strategi, turunan, persiapan tayang, evaluasi performa | `skill/content.md`, hanya bagian yang sedang dikerjakan |
| Naskah | `skill/narasi.md`, `skill/copywriting.md`, tabel pemeran di `skill/karakter.md`, `skill/pelajaran.md` bagian A, daftar episode `videos/README.md` |
| Rencana adegan dan kode | `skill/pelajaran.md` (wajib sejak 16), `skill/retensi.md`, `skill/visual.md` |
| Caption, musik, SFX | `skill/audio.md` |
| Sprite, karakter baru, wajah | `skill/karakter.md` |
| Fakta aplikasi (warna, tagline, judul layar) | `skill/app_facts.md` |
| Retro setelah video jadi | `skill/pelajaran.md` "Retro per episode" |

Kebiasaan hemat token (masukan Tuan, 2026-12-22): sesi panjang mengirim ulang seluruh konteks di setiap langkah, jadi konteks kecil = biaya kecil.
- **Satu sesi per tahap:** naskah, produksi sampai QA PASS dan retro, revisi. Setelah commit + push, mulai sesi baru (`/clear` di Claude Code, `/new` di Hermes). Serah terimanya `videos/NN_slug/narasi.md` (frontmatter `status`) dan `git log`.
- **Signature helper:** `python engine/apiref.py` (daftar modul), `apiref.py scene_kit` (semua signature satu modul), `apiref.py say` (cari nama), `apiref.py work/scripts/render_video.py` (helper episode). Jangan grep berulang ke `engine/`.
- **Fakta aplikasi:** `skill/app_facts.md` dulu. Grep `mobile/` hanya untuk yang belum ada, lalu tambahkan temuannya ke file itu. "Pelajari mobile" dari Tuan = folder proyek mobile yang dipilih di Settings Studio, hanya dibaca (cara mencarinya: `skill/app_facts.md`).
- **Cek still pakai lembar kontak:** `python ../../engine/sheet.py 6.9 8.3 12` (atau tanpa argumen = semua `work/frames/f_*.png`) menggabungkan still jadi satu gambar `work/frames/sheet.jpg`. Buka frame penuh hanya kalau audit atau lembar kontak menunjukkan masalah, atau untuk membaca teks kecil.
- **Jangan baca `render_video.py` episode lain utuh:** `grep -n "^def S" FILE`, lalu `sed -n` adegan yang mirip saja.
- **Output perintah panjang dipotong:** `| tail -20`, `| grep -E "FAIL|WARN|UNSAFE"`.
- **Revisi dikumpulkan:** satu daftar revisi per putaran, satu render per putaran.
- **Aturan baru ditulis di file rujukan yang sesuai** (`skill/*.md`), lalu satu baris di checklist di bawah kalau sifatnya wajib. Jangan menambah bagian panjang di file inti ini, dan jangan menyimpan aturan hanya di memori atau skill pribadi agent (lihat `AGENTS.md` "Satu sumber kebenaran").

## Struktur folder dan engine (sejak 13, wajib)
- `engine/` = satu-satunya kode produksi bersama: semua script (`assemble.py`, `capt.py`, `char4.py`, `sfx.py`, `vidmap.py`, `locate.py`, ...), `scene_kit.py` (semua helper adegan: ponsel, chip, kartu, loupe, crowd, CTA, ...), `scene_main.py` (transisi, render paralel, cover, CLI), sprite (`engine/assets`), font, dan data peta (`engine/geo`). Peta isinya: `engine/README.md`.
- `videos/NN_slug/` = satu episode: `input/` (audio, screenshot, rekaman) dan `work/` (hasil kerja). Di `work/scripts/` hanya ada **`render_video.py` berisi knob + adegan** (acuan: `videos/12_layanan_publik`, sekitar 200 baris). Episode baru: `python engine/new_episode.py 13_nama "Judul"`. **Jangan menyalin `work/scripts`, `assets`, atau `fonts` dari episode lain.**
- Semua script engine dijalankan dari folder episode: `python ../../engine/tighten.py --dry`, `python ../../engine/assemble.py ...`; adegan: `python work/scripts/render_video.py frames ...`. Python: `../../.venv-video/bin/python`.
- **Shared dulu (aturan Tuan, wajib):** setiap perubahan atau penambahan yang generik masuk ke `engine/` lebih dulu, bukan ke file episode. Generik = bisa dipakai episode lain: helper adegan, ikon, properti, efek gerak, transisi, suara, perbaikan bug, cek QA, aturan tata letak. Yang tetap di `render_video.py` episode hanya isi khusus video itu: waktu, teks, susunan adegan, pilihan pose/reaksi, dan permintaan Tuan yang memang khusus untuk video itu (sebutkan di komentar: "khusus NN, permintaan Tuan").
  - Ragu generik atau tidak: buat di engine dengan parameter yang default-nya mempertahankan perilaku lama, lalu pakai dari episode.
  - Helper engine yang perlu beda di satu episode: tambah parameter di engine dulu; mendefinisikan ulang helper di episode (setelah baris `kit(globals(),'scene_kit')`) hanya untuk permintaan khusus video itu.
  - Menemukan bug di episode mana pun: perbaiki di engine, bukan hanya di episode yang sedang dikerjakan.
  - Setelah mengubah engine: still `videos/12_layanan_publik` harus sama seperti sebelumnya (kecuali memang perubahan yang dimaksud), lalu catat helper atau aturan barunya di file rujukan yang sesuai (`skill/*.md`) dan `engine/README.md`.
  - Episode 03 sampai 11 beku: jangan menambal script lamanya untuk fitur baru.
- `videos/NN_slug/metadata.json` = penanda selesai dan sudah diunggah (`{"status": true|false}`). Build, cache, dan video jadi episode yang `true` dihapus dengan `./clean.sh --delete` dari `content_video/`; cover disimpan sebagai acuan (`engine/README.md` "Bersihkan episode selesai").
- Layar episode didaftarkan di `work/roles.json` (`{"peran": ["kata di nama file"]}`), bukan di `engine/config.py`.
- Episode 03 sampai 11 dibekukan dengan salinan script masing-masing (versi engine saat itu); jangan dipakai sebagai template.

## Alur kerja singkat
0. **Bahan episode dulu, baru riset:** kalau folder episode sudah ada (mis. `videos/08_data_dan_statistik/`), pelajari SEMUA screenshot dan rekaman di sana sebelum riset atau menulis naskah: buat lembar kontak, catat layar apa saja yang tersedia (alur, label, angka yang tampil), dan pakai angka dari screenshot sebagai fakta utama. Lalu baca alur fiturnya di kode `mobile/lib/features/<fitur>` (halaman, tab, batas seperti jumlah pembanding, teks ARB `mobile/lib/l10n/app_id.arb`). Baru riset sumber luar untuk melengkapi dan mengecek silang. Naskah hanya menjanjikan layar yang benar-benar ada di folder itu; kalau butuh layar lain, minta ke Tuan, jangan dikarang.
0. **Narasi:** anggaran kata menurut format voice dan bukti klaim publik ada di "Pelajaran 14 dan 15" poin 1 sampai 4. Sebelum menulis naskah dan generate voice, pelajari riwayat di `videos/*/narasi.md` (satu Markdown per episode, di folder episodenya: naskah, waktu per kalimat, struktur, pola, istilah Sambas, catatan). Tulis naskah baru di `videos/<episode>/narasi.md`, dan setelah video jadi lengkapi waktu, audio, video, dan statusnya, juga barisnya di `videos/README.md` (lihat `skill/narasi.md` "Alur naskah episode baru").
1. Tulis wilayah blur wajah dan nama akun orang biasa di `assets_meta.json`, cek dengan `privacy.py`, lalu bakar blurnya ke input dengan `privacy.py burn` (repo publik), baru koleksi aset (lihat "Koleksi aset" dan "Privasi").
2. Klip per baris: transkripsi tiap klip dan rakit dengan perakit klip ("Pelajaran 14 dan 15" poin 2). (Sejak 10) Rapatkan jeda narasi dulu: `tighten.py` (lihat "Kualitas video" poin 1). Lalu transkripsi narasi dengan Whisper (`transcribe.py`, lihat "Caption karaoke"); baca `asr.txt` untuk tahu apa yang diucapkan.
3. Cari jeda narasi (`analyze_audio.py`), rencanakan adegan, tulis `targets.json`, lalu geser potongan ke ketukan musik (`beats.py`).
4. Tulis adegan di `render_video.py` (plus `COVER` dan cue SFX khusus), cek stills dengan `render_video.py frames ... --guides --marks` sampai audit bersih (tanpa `UNSAFE`, `CAPTION`, `MARK?`, `MARK!`), lalu sapuan penanda `render_video.py marks` sampai `clean`. Semua penanda (sorotan, ketukan, panah, lingkaran, loupe) mengikuti "Indikator akurat". Rencanakan isi untuk setiap rentang lebih dari 2 detik tanpa elemen baru (lihat "Anti-diam"). Sebelum render penuh, cek proporsi wajah semua karakter yang tampil (`work/frames/face_qa.png`, lihat "Proporsi wajah"). Tata letak, OCR, dan still di batas adegan mengikuti "Pelajaran 14 dan 15" poin 7 sampai 16. Komposisi (isi, bobot presenter, tata letak bergilir, warna per babak) dicek dengan `comp_audit.py` ("Audit motion designer sosmed" G).
5. Render (`render_video.py all`, paralel per potongan 2 detik), lalu `assemble.py "Nama.mp4" --music <lagu>`: narasi + backsound + SFX, normalisasi -14 LUFS, **cover**, dan **QA** otomatis.
6. Caption: `capt.py work/script.txt "work/Nama.mp4" "work/Nama captions.mp4"` dari folder episode (`assemble.py` cukup nama file, hasilnya di `work/`; `capt.py` butuh path lengkap). Audio ikut tersalin, QA otomatis.
7. Baca hasil QA dan lembar kontaknya, jalankan `comp_audit.py` pada mp4 akhir, periksa dengan mata ("Pelajaran 14 dan 15" poin 11 dan 19), baru serahkan video + cover.
8. **Retro (wajib, sejak 20).** Setelah QA lulus, periksa antrean helper, catat satu pola yang berhasil dan isi tabel "Retro produksi" di `narasi.md`. Perbarui [notes.md](notes.md) dan cocokkan tiap penerapan dengan checklist di bawah sebelum commit `Skill: retro NN`. Ikuti [panduan evaluasi](skill/pelajaran.md#retro-per-episode-wajib-sejak-20).

## Aturan wajib ringkas (checklist)
Satu baris per aturan; penjelasan, angka lengkap, dan contohnya ada di file yang disebut. Ragu = baca file itu.

### Naskah

Rujukan (`skill/narasi.md`, `skill/pelajaran.md` A)
- **Strategi konten.** Mulai episode 23, isi `strategy.md` sebelum menulis naskah: satu penonton, satu tujuan, satu ukuran, dan hipotesis yang bisa diuji. Cek dengan `engine/content.py audit NN` (`skill/content.md`).
- Durasi 60 sampai 90 detik. Satu take sekitar 2,0 kata/dtk (maks 175 kata untuk 85 dtk), klip per baris sekitar 1,75 kata/dtk. Lebih dari dua suara: klip per baris.
- Hook penasaran di detik 1 sampai 3, jawabannya ditahan. Penutup = pertanyaan komentar adu pilihan yang menyambung ke hook (loop).
- **Pembuka dan penutup.** Pastikan masalah terdengar dan terlihat dalam 3 detik, kata pertama beda dari episode sebelumnya (jangan selalu "Ketua,"), pertanyaan penutup bisa dijawab orang yang belum memasang aplikasi. Cek dengan `check_narasi.py --copy`.
- **Riset unggahan.** Setiap kali menulis narasi, catat sumber media sosial dan alasan pemilihan tagar di `narasi.md`. Tulis `caption.txt` siap salin dengan `#sambasku` sekali dan tagar lain sesuai riset. Ikuti `skill/copywriting.md` bagian 7 dan cek dengan `check_narasi.py --copy --post`.
- Minimal 3 momen lucu yang tersebar; satu lelucon = satu bunyi lelucon + `REACT`.
- Narasi dan dialog bahasa Indonesia santai (sejak 13 v2). Seruan khas hemat, hanya di titik balik. `BETUL APA BETUL?` selalu diikuti `PENONTON: BETULLL!` dan berjarak satu babak dari `KEPROK ATUH!`. Sejak 2026-12-24: `INAMA SYUDUDU!` dan `MAQOLI INA` dieliminasi bertahap (tidak dipakai mulai episode 35); pakai `YAK BAYAK!`/`JAH GAJAH!` untuk ekspresif dan `BUSSSSONG DIH!` untuk sumpahan kebenaran (`skill/narasi.md`).
- Narasi dua orang: Gufron presenter, sapaan "Muridku sekalian", murid memanggil "Ketua". `DEMNNNN BRO!!!!` selalu Gufron. Dialog lawan bicara 2 sampai 4 momen.
- **Naskah suara.** Tulis dialog bertag di `elevenlabs.txt`. Jalankan `engine/voicestudio.py` untuk membuat teks bersih di `voicestudio.txt` dan tabel giliran di `narasi.md`. Periksa dengan `check_narasi.py --voice-only`.
- **Pilihan rekaman.** Pakai take ElevenLabs yang sudah ada di `input/` atau `input/asli/`. Jika belum ada suara, tanya Tuan dulu sebelum memilih ElevenLabs atau VoiceStudio lewat MCP (`/start-voicestudio episode NN`, `engine/vs_generate.py`, `skill/narasi.md`).
- Satu karakter memakai satu suara tetap. Catat karakter baru di "Suara karakter" dalam `skill/karakter.md` sebelum membuat suara.
- **Jenis kelamin.** Baca `asset_library/characters.json` dan kolom Jenis kelamin di `skill/karakter.md` sebelum menulis naskah. Cek dengan `check_narasi.py`.
- Naskah hanya menjanjikan layar yang ada di folder episode; layar yang harus direkam Tuan ditulis di `videos/NN_slug/requirement.md` (checklist + status, sejak 19), bukan di "Catatan untuk Tuan". Klaim publik (rilis, URL, angka, lisensi) dibuktikan dengan alat dan dicatat di tabel Fakta.
- Data yang masih sedikit tidak dibangga-banggakan sebagai angka (terasa lebay); sudutnya ajakan warga terlibat mengisi (masukan Tuan, 19).
- Tabel "Struktur dan visual" punya kolom Transisi, Tata letak (`L1` sampai `L6`), dan Warna (`navy`/`teal`/`plum`/`maroon`/`sun`).
- `python3 engine/check_narasi.py videos/NN_slug/narasi.md` tanpa FAIL sebelum serah naskah dan sebelum generate voice; setiap WARN diperbaiki atau dijelaskan di "Catatan untuk Tuan".

### Adegan dan gerak

Rujukan (`skill/retensi.md`, `skill/pelajaran.md`, `skill/visual.md`)
- Hook = poster: frame 0 sudah bergerak, satu subjek besar (sekitar 480 px), ekspresi kuat, teks hook kinetik 3 sampai 6 kata.
- **Tiga detik pertama.** Jalankan `render_video.py hook` sampai bebas FAIL sebelum render penuh. Pastikan lawan bicara dan teks hook sudah ada di frame 0, pembicara pertama berekspresi dalam 1 dtk.
- **Ekspresi dialog.** Pakai satu ekspresi sesuai kalimat (`worried`, `proud`, `sheepish`, `cheeky`, `relieved`). Di template baru, `ACTING=True` menggerakkan lawan yang mendengarkan. Cek reaksi keduanya di `DUO` (`skill/karakter.md`).
- **Gerak kamera.** Template baru memakai `SMOOTH_MOTION=True`. Pertahankan gerak halus saat menggeser layar dan periksa tepi panel saat transisi (`skill/visual.md`).
- Tidak ada diam lebih dari 1,5 dtk di zona konten (kecuali `HOLD`). Adegan lebih dari 4 dtk punya daftar ketukan, satu perubahan paling lambat tiap 1,5 dtk.
- Satu fokus per momen; easing dari `style_tokens.json`; elemen keluar juga dianimasikan.
- Transisi dipilih per beat, tidak ada jenis sama berturut-turut, `sweep` maks sepertiga, minimal 3 transisi dibawa objek (`match` atau `morph`; `morph` maks 2).
- **Fokus visual.** Gunakan satu objek utama per adegan (sekitar 560 px atau isi zona minimal 30%). Target median isi video minimal 30%. Teks buatan sendiri minimal 28 px, teks kunci minimal 40 px. Perbesar bukti di layar jika perlu.
- Tata letak bergilir: kode yang sama maks 3 berturut-turut, `L1` maks separuh adegan. Latar min 3 keluarga warna.
- Area aman: di bawah y 840 batasnya x 64 sampai 880 (pusat 472). Pita judul (y < 540) hanya untuk judul dan chip. Baris paling bawah selesai di y 1130.
- **Ketepatan penanda.** Ambil target dari `ui()` atau `locate.py`. Saat layar diperbesar, sorot teks dengan `mode='text'`. Akhiri penanda sebelum pindah adegan dan cek sapuan `marks` tiap 0,1 detik.
- **Sorotan kontrol.** Jika ada judul di antara dua kontrol, bingkai masing-masing saat disebut. Untuk editor gelap, tampilkan lebar penuh dan coba latar terang di luar ponsel. Jauhkan label dan balon dialog dari pita caption (`skill/visual.md`).
- **Judul dan label.** Letakkan chip di bawah judul pada y 520. Periksa tumpang tindih di lembar kontak (`skill/pelajaran.md` poin 33).
- **Sambungan akhir.** Saat gambar pembuka muncul kembali di akhir, cegah ukuran nol sebelum mengubah skala (`skill/pelajaran.md` poin 31).
- **Kursor ketukan.** Gunakan sarung tangan putih bermanset kuning, telunjuk di tepi kiri kepalan. Cek ujung jari tepat di target dan rotasi pergelangan menjaga manset di area aman (`skill/retensi.md`).
- **Sprite baru.** Tidak ada putih di celah rambut dan tepinya halus; cek semua pose diperbesar di latar magenta dan terang (`skill/karakter.md`).
- Tanpa emboss: tanpa rim light dan bayangan yang digeser. Efek kedalaman baru tanya Tuan dulu.
- Momen serius (keselamatan, nomor darurat) tanpa lelucon. Wajah orang biasa diblur (`assets_meta.json` + `privacy.py`).
- Baris lawan bicara tanpa caption karaoke (`nocap`), jadi wajib punya gelembung `say()`.

### Suara

Rujukan (`skill/audio.md`)
- **Jeda dan waktu dialog.** Pertahankan jeda respons penonton minimal 1,2 detik saat merapatkan audio. Jika rekaman diganti, petakan waktu adegan per baris lalu audit ulang (`skill/pelajaran.md` poin 32).
- **Transkrip.** Periksa hasil `asrfix.py` untuk angka dan seruan yang menyatu. Cocokkan kata dan waktunya dengan naskah sebelum membuat caption karaoke.
- SFX sekitar 25 sampai 40 per menit (`SFX_MAX_PM`), hanya momen penting yang bersuara. `MUSIC_DIP` sebelum punchline dan reveal.
- Potongan digeser ke ketukan musik dengan `engine/beats.py <lagu>.mp3` sebelum menulis adegan; `assemble.py --music` memakai lagu yang sama.
- Backsound bergilir dari `asset_library/backsound/catalog.json`; jangan dipublikasikan sebelum `status` = `izin`. Hasil -14 LUFS, true peak -1 dBTP. SFX sintetis tanpa gelombang kotak.

### Engine

- **Alat bersama.** Cari dulu fungsi yang sudah ada, misalnya `hlpic`, `finger_at`, `panel` dan `ctag`. Pindahkan fungsi yang dipakai lintas episode ke `engine/` dengan default lama, lalu cek still `videos/12_layanan_publik`. Episode 03 sampai 11 beku.

### Sebelum render penuh dan sebelum serah

- `render_video.py frames ... --guides --marks` bersih (tanpa `UNSAFE`, `CAPTION`, `MARK?`, `MARK!`), termasuk still di `BND[i] - 0,1` dan `BND[i] + 0,1`. Sapuan `render_video.py marks` `clean` (sejak 20). `face_qa.png` dicek. `comp_audit.py` stills dan mp4 tanpa `WARN` yang tidak dijelaskan.
- QA `assemble.py` dan `capt.py` semua PASS, lembar kontak diperiksa dengan mata, plus 2 sampai 3 frame dari mp4 akhir di momen yang baru diperbaiki.
- **Pemeriksaan sebelum tayang.** Setelah QA kedua video PASS, periksa sendiri versi tanpa suara, privasi, fakta, kredit, komposisi, dan cover, lalu catat dengan `engine/content.py review NN --confirm ...`. Ulangi kalau video, cover, naskah, caption, atau strategi berubah. Keputusan tayang tetap dari Tuan (`skill/content.md`).
- Render ulang satu adegan: `find work/build -name 'sNN*' -delete`, lalu `render_video.py all`.

### Setelah serah

- **Riwayat perbaikan.** Di sesi yang sama, catat tindakan tiap temuan dalam retro. Di [notes.md](notes.md), gunakan `[x]` untuk perubahan yang sudah diterapkan dan terverifikasi, disertai bukti serta tautan ke aturan aktif di sini. Gunakan `[ ]` untuk usulan atau pekerjaan yang belum terverifikasi.
- **Evaluasi performa.** Setelah tayang, simpan angka dari Tuan untuk 24 jam, 72 jam, dan 7 hari dengan `engine/content.py record`. Kosongkan yang tidak diketahui, bandingkan hanya platform, format, dan jendela yang sama, lalu bawa satu percobaan ke episode berikutnya (`skill/content.md`).
- Perbarui aturan yang belum mencakup perbaikan sesuai izin di `AGENTS.md`. Jika alat atau aturan lama sudah cukup, rujuk aturan itu. Cocokkan isi secara manual dan jalankan `python3 engine/check_notes.py` sebelum menutup retro.

## QA otomatis
`qa.py` jalan otomatis setelah `assemble.py` dan `capt.py`. Yang dicek: 1080x1920 30 fps, ada stream audio, durasi sama dengan narasi, loudness -14 LUFS (toleransi 1), true peak maksimal -1 dBTP, terdengar sejak detik pertama, tidak ada sunyi lebih dari 1 detik, dan tidak ada frame hitam. Mulai 09 ditambah cek anti-diam (lihat "Anti-diam"). Hasilnya `PASS`/`WARN`/`FAIL` plus lembar kontak satu frame per adegan di `frames/qa_<nama>.jpg`. Video belum boleh diserahkan selama ada `FAIL` (pengecekan ini lahir dari bug caption tanpa suara di v1 sampai v4).

## Render dan encode
- Render paralel: tiap adegan dipotong per 2 detik dan dikerjakan `jumlah core - 2` proses (`SAMBASKU_JOBS` untuk mengubah), lalu potongan disambung per adegan. Bisa dilanjutkan kalau terhenti.
- Per potongan: libx264 crf 19. Akhir: crf 18 preset medium, AAC 192k. Audio dinormalisasi ke **-14 LUFS** dengan limiter true peak **-1 dBTP** (target normalisasi TikTok, Reels, dan Shorts). Tidak ada batas ukuran file.

## Git
Kode bersama di `engine/` (termasuk sprite `engine/assets` dan font) di-track sekali; episode hanya men-track `input/`, `work/scripts/render_video.py`, data kerja kecil (json, txt), dan cover. Repo `content_video` tidak men-track video (supaya tidak butuh Git LFS): semua `*.mp4`/`*.mov`, folder `work/build*`, `work/frames`, `work/vid`, data peta GADM, dan mp3 backsound ada di `.gitignore`. Script, `SKILL.md`, token, input gambar, narasi, katalog, SFX, dan cover tetap di-track. Backup video dilakukan terpisah.

## Kosakata adegan
Judul + logo, daftar kebutuhan + chibi laptop, zoom peta dengan chip bergantian, pin + rute jalan chibi, reveal produk sunset + ponsel 3D, jaringan avatar dan node, ponsel "satu aplikasi", kartu peluang UMKM, tangga kemajuan + chibi lari, jaringan di atas peta, kalimat dedikasi, tagline + CTA.

## Koleksi aset
Setiap kali membuat video, gambar dan video yang diberikan layak dikoleksi supaya bisa dipakai lagi suatu hari nanti kalau memang layak ditampilkan.
- Tulis `assets_meta.json` di folder input: deskripsi singkat dan jujur tiap aset, tag, timestamp untuk rekaman layar, dan catatan (misalnya ada wajah orang sungguhan, atau bagian yang harus dipotong).
- Jalankan `collect_assets.py`. Gambar dan video disalin ke `content_video/asset_library/images` dan `videos`, aset kembar dilewati berdasarkan hash, lalu `catalog.json` dan `catalog.md` diperbarui.
- Audio narasi dan file yang sudah ada di `asset_library` (logo, sprite, contoh_input) tidak dikoleksi.
- Sebelum minta screenshot baru, cek dulu `asset_library/catalog.md`.

## Peta bagian
Rujukan lama ke `SKILL.md "Nama bagian"` (di naskah, komentar kode, dan skill lain) dicari di tabel ini.

| Bagian | File |
|---|---|
| Struktur folder dan engine (sejak 13, wajib) | `SKILL.md` |
| Alur kerja singkat | `SKILL.md` |
| Pembuatan narasi | `skill/narasi.md` |
| Copywriting (hook, baris, penutup, cover, caption unggahan) | `skill/copywriting.md` |
| Karakter visual | `skill/visual.md` |
| Karakter (pemeran) | `skill/karakter.md` |
| Warna | `skill/visual.md` |
| Tipografi | `skill/visual.md` |
| Tata letak (portrait sosmed, area aman) | `skill/visual.md` |
| Gerak | `skill/visual.md` |
| Retensi (wajib, mulai episode 06) | `skill/retensi.md` |
| Kualitas video (aturan Tuan, sejak 10, wajib) | `skill/retensi.md` |
| Transisi bervariasi (wajib, mulai episode 08) | `skill/visual.md` |
| Narasi dua suara (POV, untuk momen tertentu) | `skill/narasi.md` |
| Presenter bersemangat (karakter narator) | `skill/narasi.md` |
| Suara penonton (keramaian) | `skill/narasi.md` |
| Anti-diam (wajib, mulai episode 09) | `skill/retensi.md` |
| Disiplin gerak profesional (wajib, mulai episode 13) | `skill/retensi.md` |
| Indikator akurat (wajib, mulai episode 13) | `skill/retensi.md` |
| Pelajaran 14 dan 15 (wajib, mulai episode 16) | `skill/pelajaran.md` |
| Audit motion designer sosmed (wajib, mulai episode 16) | `skill/pelajaran.md` |
| Retro per episode (wajib, sejak 20) | `skill/pelajaran.md` dan [riwayat perbaikan](notes.md) |
| Motion tambahan (saran, dipakai bertahap) | `skill/visual.md` |
| Presenter | `skill/karakter.md` |
| Proporsi wajah (wajib, mulai episode 09) | `skill/karakter.md` |
| Caption karaoke | `skill/audio.md` |
| Efek suara narasi (sound card) | `skill/audio.md` |
| Backsound musik | `skill/audio.md` |
| Sound effect (SFX) | `skill/audio.md` |
| Privasi (blur wajah dan nama, `privacy.py burn`) | `skill/visual.md` |
| Cover | `skill/visual.md` |
| QA otomatis | `SKILL.md` |
| Render dan encode | `SKILL.md` |
| Git | `SKILL.md` |
| Kosakata adegan | `SKILL.md` |
| Koleksi aset | `SKILL.md` |
| Kedalaman tanpa emboss | `skill/retensi.md` (Anti-diam poin 4) |
| Kit episode | `skill/retensi.md` (Anti-diam poin 4) |
| Variasi tata letak | `skill/retensi.md` (Anti-diam poin 7) |
| Naskah warna per babak | `skill/retensi.md` (Disiplin gerak poin 7) |
| Jari, bukan sekadar lingkaran | `skill/retensi.md` (Retensi) |
| Jebakan saat menulis naskah | `skill/narasi.md` |
| Jebakan produksi lain | `skill/pelajaran.md` (Pelajaran 14 dan 15 bagian F) |
| Suara karakter | `skill/karakter.md` |
| Fakta aplikasi | `skill/app_facts.md` |
