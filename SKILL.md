---
name: sambasku-video-style
description: Panduan gaya video promo SambasKu portrait 1080x1920 untuk TikTok, Reels, dan Shorts (area aman, presenter pixel-art sebagai pemanis, mockup screenshot lebar, backsound musik, sound effect, caption karaoke, koleksi aset). Pakai saat membuat atau merevisi video SambasKu dari narasi + screenshot aplikasi.
---

# Panduan Gaya Video SambasKu (v5)

Format: **portrait 1080x1920, 30 fps**, untuk TikTok, Instagram Reels, dan YouTube Shorts sekaligus. Token mesin-baca ada di `style_tokens.json`; angka tata letak ada di `engine/layout.py`. Video SambasKu berorientasi screenshot: yang harus terbaca adalah layar aplikasi, bukan presenter.

## Struktur folder dan engine (sejak 13, wajib)
- `engine/` = satu-satunya kode produksi bersama: semua script (`assemble.py`, `capt.py`, `char4.py`, `sfx.py`, `vidmap.py`, `locate.py`, ...), `scene_kit.py` (semua helper adegan: ponsel, chip, kartu, loupe, crowd, CTA, ...), `scene_main.py` (transisi, render paralel, cover, CLI), sprite (`engine/assets`), font, dan data peta (`engine/geo`). Peta isinya: `engine/README.md`.
- `videos/NN_slug/` = satu episode: `input/` (audio, screenshot, rekaman) dan `work/` (hasil kerja). Di `work/scripts/` hanya ada **`render_video.py` berisi knob + adegan** (acuan: `videos/12_layanan_publik`, sekitar 200 baris). Episode baru: `python engine/new_episode.py 13_nama "Judul"`. **Jangan menyalin `work/scripts`, `assets`, atau `fonts` dari episode lain.**
- Semua script engine dijalankan dari folder episode: `python ../../engine/tighten.py --dry`, `python ../../engine/assemble.py ...`; adegan: `python work/scripts/render_video.py frames ...`. Python: `../../.venv-video/bin/python`.
- **Shared dulu (aturan Tuan, wajib):** setiap perubahan atau penambahan yang generik masuk ke `engine/` lebih dulu, bukan ke file episode. Generik = bisa dipakai episode lain: helper adegan, ikon, properti, efek gerak, transisi, suara, perbaikan bug, cek QA, aturan tata letak. Yang tetap di `render_video.py` episode hanya isi khusus video itu: waktu, teks, susunan adegan, pilihan pose/reaksi, dan permintaan Tuan yang memang khusus untuk video itu (sebutkan di komentar: "khusus NN, permintaan Tuan").
  - Ragu generik atau tidak: buat di engine dengan parameter yang default-nya mempertahankan perilaku lama, lalu pakai dari episode.
  - Helper engine yang perlu beda di satu episode: tambah parameter di engine dulu; mendefinisikan ulang helper di episode (setelah baris `kit(globals(),'scene_kit')`) hanya untuk permintaan khusus video itu.
  - Menemukan bug di episode mana pun: perbaiki di engine, bukan hanya di episode yang sedang dikerjakan.
  - Setelah mengubah engine: still `videos/12_layanan_publik` harus sama seperti sebelumnya (kecuali memang perubahan yang dimaksud), lalu catat helper atau aturan barunya di SKILL.md dan `engine/README.md`.
  - Episode 03 sampai 11 beku: jangan menambal script lamanya untuk fitur baru.
- Layar episode didaftarkan di `work/roles.json` (`{"peran": ["kata di nama file"]}`), bukan di `engine/config.py`.
- Episode 03 sampai 11 dibekukan dengan salinan script masing-masing (versi engine saat itu); jangan dipakai sebagai template.

## Alur kerja singkat
0. **Bahan episode dulu, baru riset:** kalau folder episode sudah ada (mis. `videos/08_data_dan_statistik/`), pelajari SEMUA screenshot dan rekaman di sana sebelum riset atau menulis naskah: buat lembar kontak, catat layar apa saja yang tersedia (alur, label, angka yang tampil), dan pakai angka dari screenshot sebagai fakta utama. Lalu baca alur fiturnya di kode `mobile/lib/features/<fitur>` (halaman, tab, batas seperti jumlah pembanding, teks ARB `mobile/lib/l10n/app_id.arb`). Baru riset sumber luar untuk melengkapi dan mengecek silang. Naskah hanya menjanjikan layar yang benar-benar ada di folder itu; kalau butuh layar lain, minta ke Tuan, jangan dikarang.
0. **Narasi:** sebelum menulis naskah dan generate voice, pelajari riwayat di `narasi/` (satu Markdown per episode: naskah, waktu per kalimat, struktur, pola, istilah Sambas, catatan). Tulis naskah baru di `narasi/<episode>.md`, dan setelah video jadi lengkapi waktu, audio, video, dan statusnya (lihat `narasi/README.md`).
1. Koleksi aset yang diberikan (lihat "Koleksi aset"), tulis wilayah blur wajah di `assets_meta.json`, cek dengan `privacy.py` (lihat "Privasi").
2. (Sejak 10) Rapatkan jeda narasi dulu: `tighten.py` (lihat "Kualitas video" poin 1). Lalu transkripsi narasi dengan Whisper (`transcribe.py`, lihat "Caption karaoke"); baca `asr.txt` untuk tahu apa yang diucapkan.
3. Cari jeda narasi (`analyze_audio.py`), rencanakan adegan, tulis `targets.json`.
4. Tulis adegan di `render_video.py` (plus `COVER` dan cue SFX khusus), cek stills dengan `render_video.py frames ... --guides --marks` sampai audit bersih (tanpa `UNSAFE`, `CAPTION`, `MARK?`, `MARK!`). Semua penanda (sorotan, ketukan, panah, lingkaran, loupe) mengikuti "Indikator akurat". Rencanakan isi untuk setiap rentang lebih dari 2 detik tanpa elemen baru (lihat "Anti-diam"). Sebelum render penuh, cek proporsi wajah semua karakter yang tampil (`work/frames/face_qa.png`, lihat "Proporsi wajah").
5. Render (`render_video.py all`, paralel per potongan 2 detik), lalu `assemble.py "Nama.mp4" --music <lagu>`: narasi + backsound + SFX, normalisasi -14 LUFS, **cover**, dan **QA** otomatis.
6. Caption: `capt.py work/script.txt "work/Nama.mp4" "work/Nama captions.mp4"` dari folder episode (`assemble.py` cukup nama file, hasilnya di `work/`; `capt.py` butuh path lengkap). Audio ikut tersalin, QA otomatis.
7. Baca hasil QA dan lembar kontaknya, baru serahkan video + cover.

## Pembuatan narasi
Narasi ditulis sebelum voice di-generate, dengan mempelajari riwayat di `narasi/` dulu. Karakter narasi SambasKu memakai seruan bahasa Sambas di titik-titik tertentu:

| Seruan | Kapan dipakai |
|---|---|
| `KEPROK ATUH!` | sebelum konten berakhir (menjelang CTA) |
| `BETUL APA BETUL?` | saat ingin konfirmasi ke penonton |
| `INAMA SYUDUDU!` | saat ada penyangkalan, atau setelah mengucapkan TAPI, NAMUN, KECUALI |
| Ajakan berkomentar | kalimat paling akhir narasi: pertanyaan terbuka yang mudah dijawab dan terkait topik episode, supaya penonton tertarik menulis komentar |

- **Hook wajib di detik 1 sampai 3:** kalimat pertama narasi harus bikin penasaran (pertanyaan, pernyataan mengejutkan, situasi lucu yang belum selesai), bukan salam atau perkenalan. Jawabannya ditunda (open loop). Detail di `narasi/README.md`.
- **Penutup wajib mengajak berkomentar.** Urutannya: `KEPROK ATUH!`, CTA ("Mari ... bersama SambasKu"), lalu kalimat terakhir berupa pertanyaan ke penonton. Pertanyaannya spesifik dan gampang dijawab dalam satu-dua kata atau satu pengalaman (mis. "Lagu Sambas apa yang paling kamu suka? Tulis di komentar ya!", "Kamu pernah ke tempat ini? Ceritakan di komentar!"), bukan pertanyaan umum seperti "bagaimana menurutmu?". Di video, pertanyaan ini tampil sebagai chip/teks di area aman sampai detik terakhir.
- **Nada manusiawi:** sapa penonton dengan "kamu", kalimat sehari-hari, aturan dijelaskan lewat aksi konkret ("pencet panah atas") dan angka sederhana (poin), bukan istilah sistem ("selisih", "ambang", "otomatis").
- **Voice:** prompt ElevenLabs (model dengan audio tag, tag emosi per kalimat, KAPITAL untuk tekanan, baris kosong untuk jeda, suara kering tanpa gema) ada di `narasi/README.md` bagian "Generate voice (ElevenLabs)".
- **Dua template voice (aturan Tuan, sejak 11, wajib):** setiap naskah punya bagian `## Naskah untuk ElevenLabs` (dengan `[tag]` dan label pembicara) DAN `## Naskah untuk VoiceStudio` (aplikasi lokal; membacakan `[tag]` dan label sebagai teks, jadi keduanya dibuang). Bagian VoiceStudio tidak pernah diketik tangan: jalankan `python3 narasi/voicestudio.py narasi/NN_nama.md` setiap kali naskah ElevenLabs selesai atau berubah. Alat itu membuang tag, mengganti `[long pause]` dengan `...`, memecah per pembicara (satu blok = satu suara), dan gagal kalau masih ada `[`, `]`, atau label.
- Seruan ditulis dengan huruf kapital di naskah supaya pengisi suara atau TTS membacanya dengan penekanan, dan diberi baris sendiri atau jeda sebelum dan sesudahnya.
- **Hemat seruan:** `INAMA SYUDUDU!` (dan `ASKOLI`/`MAKOLI` bila dipakai) hanya untuk poin yang benar-benar penting, yaitu titik balik before/after. Episode tutorial langkah demi langkah boleh tanpa seruan itu (acuan: `narasi/05_tambah_kata.md`).
- Seruan adalah tanda baca emosi, bukan informasi: jangan menumpuk dua seruan berdekatan, dan jangan menaruhnya di tengah kalimat yang berisi fakta.
- Di video, momen seruan diberi visual dan suara: `KEPROK ATUH!` dengan chip besar + tepuk tangan, `INAMA SYUDUDU!` dengan jeda dan chime sebelum reveal, `BETUL APA BETUL?` dengan gelembung "?", seruan informasi menarik dengan sparkle.
- Struktur, tempo, dan pola lain mengikuti `narasi/README.md` dan episode sebelumnya.

## Karakter visual
Dark navy bergaya "data story" (peta, wilayah emas yang menyala, kamera zoom, panel kaca, chip kuning) dengan presenter pixel-art di paling bawah sebagai pemanis. Gerak rapi dan terukur, tidak ada elemen yang goyang tanpa alasan.

## Karakter (pemeran)
Nama karakter terpisah dari peran. **Peran** ada dua: **presenter** (membawakan baris narator) dan **lawan bicara** (suara kedua di narasi dua orang). **Karakter** adalah sprite dengan nama tetap. Setiap karakter boleh mengisi peran mana pun; per episode, peran dicatat di frontmatter naskah (`presenter: gufron`, `lawan: ibnul`).

| Karakter | Sosok | Sprite | Pose di kode | Catatan |
|---|---|---|---|---|
| **Ibnul** (dulu "presenter SambasKu") | anak muda berambut panjang, kaus gelap | `asset_library/sprites(_hd)/ibnul/{bust,head,chibi}` | `ibnul_point`, `ibnul_arms`, `ibnul_open`, `ibnul_think` | wajah acuan (`FACE_REF` 92); di `work/assets/` bust-nya tetap di folder akar (`bust_*.png`, `hd/bust_*.png`) |
| **Gufron** (dulu "tokoh kedua" / "tetua") | tetua Melayu berpeci hitam, rambut dan janggut kelabu, baju koko hitam bersulam hijau, selendang hijau, memegang mikrofon di `point` dan `open` | `asset_library/sprites(_hd)/gufron/{bust,head,chibi}` | `gufron_point`, `gufron_arms`, `gufron_open`, `gufron_think` | satu-satunya yang berseru `DEMNNNN BRO!!!!`; skala 0,851 supaya kepalanya sebanding dengan Ibnul; reaksi tidak menghapus mulut sprite (kumis); di `work/assets/gufron/` dan `work/assets/hd/gufron/` |
| **Baim** | anak muda berpeci hitam, rambut pendek kelabu di samping, kemeja hijau zaitun, celana hitam, sepatu kanvas | `asset_library/sprites(_hd)/baim/{bust,head,chibi}` | `baim_point` (jempol), `baim_arms` (mata kanan mengedip), `baim_open`, `baim_think` | skala 0,95; di `work/assets/baim/` dan `work/assets/hd/baim/`; chibi: walk, run, cheer (tanpa laptop) |
| **Napi** | anak muda berambut hitam pendek, hoodie krem, kumis tipis, celana kargo hitam | `asset_library/sprites(_hd)/napi/{bust,head,chibi}` | `napi_point`, `napi_arms`, `napi_open`, `napi_think` | skala 0,88 (fitur wajahnya 1,24x Ibnul); iris cokelat; di `work/assets/napi/` dan `work/assets/hd/napi/`; chibi: walk, run, cheer (tanpa laptop) |
| **Santri** | anak muda berpeci hitam, baju Melayu toska dengan bros berantai, kain samping | `asset_library/sprites(_hd)/santri/{bust,head,chibi}` | `santri_point`, `santri_arms`, `santri_open`, `santri_think` | skala 1,0; sheet potret 1182x1330 (`panel_x=358`); chibi: walk, run, cheer (tanpa laptop) |
| **Arman** | anak muda pixel art, kacamata hitam di kepala, polo bermotif, celana jin sobek, sandal, caping | `asset_library/sprites(_hd)/arman/{bust,head,chibi}` | `arman_point`, `arman_arms` (mata kanan mengedip, caping di punggung), `arman_open` (mata kiri mengedip, memegang caping), `arman_think` (memakai caping) | skala 1,0; `skin_cheek` (dahi tertutup rambut/caping); chibi: walk, run, laptop (tanpa cheer; figur duduk di atap tidak dipakai karena membawa potongan seng) |

- **Bawaan peran:** narasi satu orang = Ibnul sebagai presenter. Narasi dua orang (aturan Tuan, sejak 08) = Gufron presenter, Ibnul lawan bicara. Tuan bisa menukar per episode.
- **Di kode** (`engine/char4.py`): pose bernama `<karakter>_<pose>`. `CHARS` mencatat per karakter `scale` dan `erase_mouth`; `MEAS` mencatat ukuran wajah per pose (lihat "Proporsi wajah"). `char_of()` dan `pose_kind()` memecah nama pose, jadi gestur, `REACT`, dan `faceqa` berlaku untuk semua karakter. Peran ditentukan di `render_video.py`: `CUES` = presenter, `LCUES` = lawan bicara (`flip=1`, menghadap presenter).
- **Menambah karakter baru** (dari character sheet Tuan):
  1. Potong dan bersihkan: `.venv-video/bin/python asset_library/sprites/cut_sheet.py SHEET.png <nama> [slot=nomor ...]`. Skrip mencari semua figur di sheet otomatis (panel badan penuh dan palet diabaikan), menomorinya per baris, memotong latar krem (termasuk celah di antara kaki), mengupas tepi dengan `defringe.py` tanpa memakan sol sepatu putih atau ujung bawah baju, lalu menyimpan ke `sprites/<nama>/{raw,bust,head,chibi,sheet}/`. Kalau susunan sheet berbeda (mis. Baim: kepala tertawa di figur 2, dua chibi jalan), atur dengan `head_laugh=2 chibi_run=10 chibi_cheer=11 chibi_laptop=none`. Ukuran sheet bebas: sheet diskalakan (rasio tetap) supaya tinggi bust sama dengan Ibnul (320 px). Kalau panel badan penuh menempel ke bust pertama (Santri), beri `panel_x=<x di sheet asli>`: cari kolom tempat piksel non-latar turun tajam. Lihat `raw/_contact.png` di latar gelap, lalu satu kali di latar magenta (serpihan terang terlihat jelas) sebelum lanjut. Jangan pakai `sprclean.py` untuk baju terang (hoodie krem Napi, kemeja krem Arman ikut terhapus).
  2. (Hanya kalau sheet punya garis putih ala stiker seperti Gufron: `defringe.py` dengan `floor_shadow` sudah ditangani `cut_sheet.py`.)
  3. HD: `asset_library/sprites_hd/bleed.py` lalu `upscayl-bin -n digital-art-4x -s 4` ke `sprites_hd/<nama>/`.
  4. Rig: daftarkan `<nama>_point/arms/open/think` di `POSES` (titik mata `L`/`R`, mulut `M`, `wink`, `mouth_open`), `JOINTS` (lengan: `c` pangkal di bawah, `t` ujung tangan), `MEAS` (mata = bbox semua yang bukan kulit, `mw`, `e2m`, `face`, dan `mh` kalau sprite sudah menggambar mulut terbuka lebar supaya reaksi menghapusnya utuh), dan `CHARS` (`scale`, `erase_mouth`, `skin_cheek` kalau dahi tertutup rambut atau topi: warna kelopak dan penghapus mata diambil dari pipi, bukan 34 px di atas mata). Baca titik kasar dari grid wajah 3x, lalu ukur otomatis. Lebar wajah tidak bisa diukur langsung kalau rambut menutupi pipi (Ibnul) atau pipi tanpa garis gelap (Napi); pakai rasio fitur wajah (jarak antarmata dan mata ke mulut) terhadap Ibnul. `scale`: jajarkan bust `point` semua karakter di garis mata dan samakan kesan besar kepala (selisih paling banyak 15 persen). Sheet yang digambar di kanvas 1536 seperti Ibnul biasanya sekitar 0,9 sampai 1,0.
  5. Salin `sprites/<nama>/bust/*.png` ke `engine/assets/<nama>/` dan versi HD ke `engine/assets/hd/<nama>/` (sekali, berlaku untuk semua episode). Jalankan `python ../../engine/char4.py faceqa` dari folder episode (harus PASS), lihat `work/frames/face_qa.png` (kedip menutup mata, sisa mulut asli tidak terlihat saat `shock`/`laugh`), lalu satu still dua karakter.
  6. Tambahkan barisnya di tabel ini.
- **Catatan Gufron:** sheet asli `asset_library/sprites/gufron/sheet/character_sheet_asli.png` (1248x832), diperbesar ke 1536x1024. Jangan jalankan `sprclean.py` padanya (rambut kelabunya ikut hilang); pakai `defringe.py`, yang mengupas garis putih dari luar ke dalam sampai garis gelap, dan untuk chibi juga membuang lantai krem/bayangan di antara kaki. Di `gufron_arms` dan `gufron_open` kedua matanya terpejam tersenyum, jadi `wink` berupa daftar dua titik.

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
- **Ikon digambar, bukan diketik (wajib, pelajaran 11):** Poppins tidak punya glyph simbol dan emoji (♪ ✓ ✔ → ★ ❤ 🔥 👉 dan sejenisnya). Karakter seperti itu tergambar sebagai kotak bersilang (`.notdef`) tanpa error; di hook 11 not musik `'\u266a'` muncul sebagai kotak-kotak melayang. Ikon selalu vektor: `glyph()`/`icon()`/`icon10()` di `engine/scene_kit.py` (mis. `note`, `notes`, `check`, `heart`, `chat`, `mic`, `plus`) atau `props.py`. Ikon yang belum ada dibuat di sana (shared), bukan diganti karakter Unicode. Tanda baca biasa (titik tengah, kutip lengkung, huruf beraksen) aman.
- Engine menjaganya otomatis (`engine/glyphs.py`): `frames`/`all`/`cover` memeriksa semua string di `render_video.py` dan `work/script.txt` lebih dulu (baris `GLYPH` lalu berhenti), dan setiap teks yang digambar dengan font engine berhenti dengan nama karakternya kalau glyph-nya tidak ada. Jangan memuat font sendiri dengan `ImageFont.truetype` di episode (melewati penjaga); pakai `font(sz, wt)`.

## Tata letak (portrait sosmed, area aman)
TikTok, Reels, dan Shorts menimpa video dengan UI: tab dan pencarian di atas, nama akun, caption, dan musik di bawah, tombol suka, komentar, dan bagikan di kanan. Tata letak memakai margin paling ketat dari ketiganya.
- **Area aman** (teks, chip, label, CTA, visual utama): x 64 sampai 1016, y 270 sampai 1250; mulai y 840 ke bawah x maksimal 880 (kolom tombol). Di luar itu hanya latar, peta, confetti, properti dekoratif, dan presenter. Baris selebar layar (chip panjang, tiga kartu) harus selesai di atas y 840.
- 0 sampai 6 px: progress bar kuning di atas (dekoratif, tertutup status bar di ponsel).
- y 290: baris atas, chip header di kiri dan logo kecil di kanan.
- y 380: judul. y 466: chip kuning.
- y 560 sampai 1130: konten (peta, ponsel, kartu) berpusat di titik fokus (540,845), tempat mata pertama kali jatuh.
- Ponsel besar dan terpotong: skala dasar 0,95 (sekitar 480 px lebar, naik dari 0,80 karena layar 400 px terasa kecil di tengah, aturan Tuan sejak 10), tepi atas di y 545, bagian bawah memudar di y 1050 sampai 1140 (di atas pita caption), jadi hanya bagian atas yang tampil. Layarnya di-zoom dan dipotong ke bagian yang penting (zoom 1,0 sampai 1,15 supaya teks di tepi tidak terpotong). Digambar sebelum teks supaya chip tetap di atas. Layar ponsel 476x1034, bezel 14. Kanvas perspektif `phone_crop` ikut membesar sesuai skala, jadi bingkai ponsel tidak terpotong pada skala di atas 1.
- y 1145 sampai 1245: pita caption karaoke. Teks adegan tidak boleh masuk ke sini.
- Presenter hanya pemanis, bukan informasi: diletakkan paling bawah dengan ukuran v5 (skala 2,4, titik tengah mata di (540,1500)). Rambutnya mulai sekitar y 1256, tepat di bawah area aman, dan boleh tertutup UI platform. Jangan taruh informasi di presenter dan jangan kecilkan konten demi presenter.
- **Adegan screenshot (satu ponsel), daftar `PIP` di `render_video.py`:** presenter turun dan memudar, lalu muncul lingkaran berisi wajahnya (radius 60, cincin kuning 6 px) **di dalam area aman**, kiri bawah zona konten (pusat 128,1060), tepat di atas pita caption dan di kiri ponsel lebar (aturan Tuan, sejak 10: posisi lama 160,1330 di bawah pita caption tertimpa teks caption TikTok dan avatar love yang beterbangan naik); jangan taruh konten lain (mis. `teaser`, kartu) di x < 200 dan y 990 sampai 1135 saat adegan PIP; gerak mulut dan kedip tetap jalan, transisi 0,7 detik di potongan adegan. Ponsel jadi **lebar: skala 1,35 (sekitar 680 px, x 200 sampai 880)**, tepat sampai batas kolom tombol, memudar di y 1170 sampai 1290. Karena tidak ada ruang di samping ponsel, label penjelas (mis. Penyanyi, Aransemen) ditaruh di dalam layar, rata kanan di ujung baris yang disorot (26 px). Adegan dua ponsel atau tanpa screenshot tetap memakai presenter besar di bawah.
- Pill sumber peta: dua baris, kiri bawah area konten di (64,1066).
- Cek dengan `render_video.py frames ... --guides`: area merah = tidak aman, biru = pita caption, tanda hijau = titik fokus. Audit harus bersih dari baris `UNSAFE` dan `CAPTION`.
- Angka margin platform adalah perkiraan (Shorts 288/192/672/48 dari Google, Reels sekitar 269/65/672, TikTok sekitar 220/150/440/40) dan bisa berubah saat aplikasi didesain ulang.

## Gerak
- Easing: expo-out untuk masuk, cubic in-out untuk kamera dan transisi, overshoot untuk pop. Tidak ada gerak linear.
- **Transisi antar-adegan:** pilih dari kosakata di bagian "Transisi bervariasi" sesuai beat narasi. Garis cahaya diagonal (0,36 detik, kemiringan 260 px) hanya salah satunya, bukan default untuk semua potongan. Presenter tetap di atas dan tidak ikut bertransisi.
- Setiap elemen masuk pada momen narasi (awal jeda atau frasa), jeda antar-elemen 0,4 sampai 0,9 detik.
- Kamera peta: keyframe (waktu, lon, lat, skala, y). Urutan khas: provinsi, masuk ke kabupaten, pin pantai, kota, lalu keluar lagi.
- Selalu ada "hidup" kecil: ponsel melayang pelan, glow wilayah berdenyut, garis putus-putus mengalir.
- Penutup: tagline di atas sunset + confetti, lalu CTA muncul dengan efek cincin (iris) sambil presenter memudar.

## Retensi (wajib, mulai episode 06)
Tujuannya: penonton tidak scroll di 3 detik pertama dan tidak bosan di adegan screenshot yang panjang. Helper ada di `engine/scene_kit.py`; contoh pemakaian di `videos/12_layanan_publik/work/scripts/render_video.py`.
- **Hook visual di frame pertama:** detik 0 sampai 3 menampilkan visual yang paling bikin penasaran atau lucu, selaras dengan kalimat hook (bukan logo + peta). Logo boleh muncul belakangan.
- **Open loop:** `teaser(im,txt,g,t0,t1)` menampilkan chip kecil "bonus ... di akhir" (kiri bawah area konten) di awal video, menunjuk ke bagian bonus yang memang ada di akhir.
- **Perubahan visual tiap 2 sampai 3 detik:** adegan screenshot tidak boleh diam lebih dari sekitar 3 detik. Gerakkan kamera di dalam layar dengan `vk(g,[(t,(cx,top,zoom)),...])` (zoom ke elemen yang sedang disebut, lalu geser ke elemen berikutnya; zoom 1,1 sampai 1,5), dan beri `wide(...,taps=[...])` supaya ponsel memantul kecil saat ketuk.
- **Jari, bukan sekadar lingkaran:** `screen4` menggambar jari yang masuk 0,55 dtk sebelum ketukan, menekan, lalu keluar (`FINGER=True`). Cukup isi daftar `taps` seperti biasa.
- **Lelucon punya bunyi dan reaksi:** di kata punchline, tambahkan SFX lelucon (`scratch`, `crickets`, `kaching`, `boing`, `flutter`, lihat `sfx.py`) dan reaksi presenter `laugh` atau `confused` di `REACT`. Untuk kalimat lucu di adegan PIP, presenter keluar dari lingkaran lewat `POPOUT=[(t0,t1)]`.
- Satu lelucon = satu bunyi lelucon. Bunyi lelucon menang atas bunyi lain di momen yang sama (`SFX_RANK` 7).

## Kualitas video (aturan Tuan, sejak 10, wajib)
Hasil belajar dari 09 dan 10 (129 dan 136 detik).
1. **Durasi 60 sampai 90 detik.** Naskah 150 sampai 180 kata (09: 270, 10: 213, terlalu panjang). Topik besar dipecah jadi seri ("Bagian 1/2"), bukan dipadatkan. Jumlah kata adalah tuas utamanya: `tighten.py` hanya merapatkan jeda (jeda di atas 0,55 dtk jadi 0,55 dtk, bagian tengahnya dibuang; jeda 1,5 dtk atau lebih dan `--keep T` dibiarkan untuk suara penonton), di audio 10 hanya hemat 3,6 dtk. Jalankan sebelum langkah lain: `python work/scripts/tighten.py --dry` lalu tanpa `--dry`; file asli pindah ke `input/asli/`.
2. **Satu teks untuk satu kalimat.** Baris lawan bicara sudah tampil di gelembung (`say`), jadi caption karaoke tidak tampil di rentang itu (`render_video.py` menulis `nocap` ke `timing.json` dari `speakers.json`, `capt.py` melewatinya). Judul (`htxt` di `HEAD_Y`) berisi kata kunci 2 sampai 4 kata, bukan salinan kalimat narasi, karena kalimatnya sudah ada di caption.
3. **Layar dan bukti tidak kecil.** Screenshot atau ponsel yang jadi visual utama minimal sekitar 400 px lebar (ponsel dasar 0,95, polaroid utama sekitar 410 px, ponsel CTA 0,9); yang 300 px atau kurang terasa kecil di tengah (aturan Tuan, setelah 10). **Bukti harus terbaca di HP.** Teks screenshot yang jadi bukti (tanggal, angka, rating, nama) minimal sekitar 36 px di kanvas. Screenshot penuh di kartu hanya sekitar 13 px, jadi bagian pentingnya diperbesar dengan `loupe(im,key,rect,g,t0,t1,cx,cy,scale)`: potongan sumber diperbesar 3 sampai 4 kali dalam bingkai emas, muncul sinkron kata. Contoh: 10 S4 dan S5 (tanggal postingan, "800an", versi 1.4.2, 4,7 dan 500+). `key` boleh juga gambar (mis. `vframe(t)`, frame rekaman): 12 S2, S9, S12.
4. **Backsound bergilir dan berizin.** Jangan satu lagu untuk semua episode (03 sampai 10 semuanya "Sambas Kote Budaye"). Pilih dari `asset_library/backsound/catalog.json` yang temanya cocok, catat di `used_in`, dan jangan publikasikan selama `status` belum `izin`: platform bisa membisukan video. Prioritas: lagu dengan izin tertulis pembuatnya, atau musik bebas royalti yang lisensinya jelas.
5. **Akhir menyambung ke awal (loop).** Kalimat terakhir (pertanyaan komentar) ditulis supaya mengalir ke hook pembuka, dan frame terakhir mirip frame pertama (warna latar, posisi judul). Penonton yang menonton ulang tanpa sadar menambah jumlah tonton.
6. **Satu karakter, satu suara tetap.** Setiap karakter punya suara ElevenLabs sendiri yang dipakai terus (daftar di `narasi/README.md` "Suara karakter"). Dalam satu video, dua karakter tidak boleh memakai suara yang sama; kalau suara karakter belum dipilih Tuan, tanyakan sebelum generate.

## Transisi bervariasi (wajib, mulai episode 08)
Masukan Tuan setelah 07: transisi dan suaranya terlalu monoton (semua potongan memakai garis cahaya + whoosh yang sama). Aturannya:
- **Transisi dipilih dari beat narasi, bukan dipukul rata.** Isi `TRANS={indeks_potongan:'jenis'}` di `render_video.py`; potongan yang tidak diisi memakai `sweep`.
- **Tidak boleh jenis yang sama dua kali berturut-turut**, dan `sweep` paling banyak sekitar sepertiga dari seluruh potongan.
- **Tidak semua potongan berbunyi.** Sekitar sepertiga potongan sengaja sunyi atau hanya memakai bunyi elemen yang masuk (pop, tap). Whoosh yang sama di tiap potongan justru membuat telinga cepat bosan.
- **Arah bunyi ikut arah gerak:** whip ke kiri = pan kanan ke kiri, zoom masuk = nada naik, keluar = nada turun. Tiap cue whoosh diberi variasi pitch dan panjang acak kecil (sekitar 10 persen) supaya tidak terdengar seperti salinan.

| Jenis | Gerak | Kapan dipakai | Bunyi |
|---|---|---|---|
| `sweep` | garis cahaya diagonal (yang sekarang) | ganti topik ringan | whoosh |
| `whip` | geser cepat horizontal + motion blur, 0,25 dtk | daftar/tur cepat (ubin ke ubin, langkah ke langkah) | `whip` pendek, arah ikut gerak |
| `zoom` | masuk menembus elemen yang diketuk, adegan baru tumbuh dari titik itu | membuka fitur, masuk ke detail | tap lalu `zoomin` (nada naik) |
| `match` | bentuk yang sama menyambung dua adegan (ubin bulat jadi ikon bulat, ponsel jadi kartu) | sambungan visual yang sama maknanya | tanpa whoosh, cukup pop/blip |
| `cut` | potong keras tepat di kata, tanpa efek | punchline, seruan, kejutan | sunyi sebentar, atau bunyi lelucon |
| `dip` | layar menggelap/blur 0,4 dtk + musik turun | sebelum titik balik (`INAMA SYUDUDU!`), sebelum jawaban hook | `riser` lalu `impact` di reveal |
| `glitch` | RGB split + geser patahan 0,2 dtk | penyangkalan, "ternyata salah", mitos vs fakta | `glitch` |
| `stack` | kartu baru menumpuk/menyingkap kartu lama (seperti membalik halaman) | langkah 1-2-3, urutan proses | `paper` (desis kertas) |
| `iris` | cincin membuka | hanya CTA penutup | swell |

- **Musik ikut bercerita:** di `dip` dan sebelum punchline, backsound dipotong/ditekan 0,5 sampai 1 detik (efek "rekaman berhenti"), lalu masuk lagi tepat di reveal. Sunyi singkat terasa lebih keras daripada SFX apa pun.
- **Status (ada sejak 08):** `render_video.py` punya `TRANS`, `TWK` (durasi per jenis: sweep 0,36, whip 0,30, zoom 0,40, dip 0,50, glitch 0,26, stack 0,42, iris 0,60, cut/match 0) dan `TSND` (bunyi per jenis: sweep `whoosh`, whip `whip`, zoom `zoomin`, dip `riser`, glitch `glitch`, stack `paper`, iris `swell` -4 dB; cut senyap). Fungsi `trans(kind,A,B,p,fi)` menggambar semuanya; `sfx.py` punya bunyi `whip`, `zoomin`, `riser`, `impact`, `glitch`, `paper`. QA tambahan (manual): tidak ada jenis berturut-turut, `sweep` paling banyak sepertiga potongan.

## Narasi dua suara (POV, untuk momen tertentu)
Narator tunggal sepanjang video terasa seperti iklan. Untuk 2 sampai 4 momen per video, pakai suara kedua atau sudut pandang lain. Selebihnya tetap narasi biasa.
- **Pembagian peran (aturan Tuan, sejak 08, wajib):** setiap video yang memakai narasi dua orang, **Gufron menjadi presenter** dan membawakan semua baris narator (suara narator yang biasa). **Ibnul menjadi lawan bicara** yang membawakan baris berlabel namanya, `IBNUL:` (suara kedua, berlogat Sambas). Baris tanpa label = presenter. Video narasi satu orang tetap memakai Ibnul sebagai presenter. Naskah sebelum 09 memakai label `TOKOH2:` untuk lawan bicara. Lihat "Karakter (pemeran)".
  - Saat menulis naskah: lawan bicara yang lebih muda memanggil presenter "Wak"; presenter tidak memanggil lawannya "Wak".
  - Di kode: `CUES` presenter memakai pose `gufron_*`, `LCUES` lawan memakai pose `ibnul_*` dengan `flip=1` (menghadap presenter), cover memakai pose `gufron_point`.
- **Lawan bicara:** satu karakter tetap (Ibnul, lihat pembagian peran), berbicara Sambas penuh, sementara presenter (Gufron) yang paham aplikasinya. Lawan bicara mengucapkan pertanyaan atau keberatan yang ada di kepala penonton. Peran per episode diputuskan Tuan.
- **Momen yang cocok:**
  - **Hook:** lawan bicara bertanya atau salah paham ("Amping tu ape? Kerupuk?"), presenter menjawab "Nah, tonton sampai habis".
  - **Keberatan sebelum titik balik:** "Tapi kan ribet, harus ...", lalu `INAMA SYUDUDU!` dari presenter. Keberatan dari mulut orang lain lebih wajar daripada narator membantah dirinya sendiri.
  - **Punchline:** satu baris celetukan lawan bicara setelah info lucu, lebih lucu daripada narator yang melucu sendiri.
  - **Penutup:** lawan bicara yang mengajukan pertanyaan komentar ke penonton.
- **Format POV lain** (tanpa lawan bicara):
  - Teks layar "POV: kamu baru pulang kampung dan ..." sebagai hook, narasi dari sudut pandang "kamu".
  - Gelembung chat bergaya pesan singkat (dua orang mengobrol) dibacakan bergantian.
  - "Suara hati": bisikan pendek bertag `[whispers]` di tengah kalimat narator.
  - Balasan komentar: hook memakai kartu komentar penonton (karangan, ditulis jelas sebagai contoh) lalu dijawab di video.
- **Aturan:** tiap giliran lawan bicara paling banyak 2 baris pendek. Jangan lebih dari 3 kali pindah pembicara berturut-turut. Kalimat Sambas lawan bicara tetap ejaan Sambas dan logat Sambas.
- **Bunyi e = é (e taling), bukan e pepet (aturan Tuan, sejak 09, wajib).** Di kalimat Sambas, huruf e dibaca é seperti pada *sate* atau *enak*, terutama e yang menggantikan a: *kite*, *same*, *ape*, *mane*, *mertue*, *samekan*, *bacenye*, *agek*. Kalau dibaca e pepet (seperti *emas*), logatnya jadi Melayu Pontianak atau Melayu Malaysia. Caranya: naskah tampil dan caption tetap ejaan Tuan (tanpa tanda), tapi di naskah ElevenLabs e itu ditulis **é** (*kité*, *samékan*, *mertué*) dan diberi tag `[Sambas Malay accent, pronounce e as é]`. Saat menyusun naskah, daftar kata yang diberi é untuk dicek Tuan. Cek hasil generate dengan telinga; kalau masih terdengar pepet, generate ulang atau rekam dengan penutur Sambas.
- **Visual:** lawan bicara masuk dari sisi kiri bawah, presenter bergeser ke kanan. Saat ia bicara, kamera bergeser sedikit ke arahnya (shot-reverse-shot), presenter sedikit meredup, dan muncul gelembung ucapan dengan label nama. Gerak mulut mengikuti suara yang sedang bicara.
- **Status kode (ada sejak 08):**
  - **Suara per pembicara:** generate per baris di ElevenLabs, lalu gabungkan dengan jeda di timeline dan simpan juga `work/voice_main.wav` (presenter saja) dan `work/voice_lawan.wav` (lawan saja) di timeline yang sama, plus `work/speakers.json` (`role`, `t0`, `t1`, teks per baris). `render_video.py` membuat envelope terpisah (`ENV_M`, `ENV_L`), jadi mulut tiap karakter hanya bergerak saat suaranya sendiri.
  - **Dua karakter di layar:** `DUO=[(t0,t1),...]` (hanya di adegan non-PIP): lawan masuk dari kiri ke x `LAW_X` 300, presenter bergeser kanan `DUO_DX` 170. Lawan punya `LCUES` (pose), `LREACT` (reaksi sendiri), dan ritme kedip sendiri (`seed`). `char4.render_presenter(..., react=, seed=)` mendukung itu; semua karakter memakai keluarga gestur yang sama.
  - **Gelembung ucapan:** `say(im,txt,g,t0,t1,w=...)` di kiri bawah zona konten (ekor ke kepala lawan), bunyi `blip`. Baris presenter tidak perlu gelembung (headline sudah membawa isinya).
  - **Peran:** lihat "Pembagian peran" di atas (Gufron = presenter, Ibnul = lawan). Pola kodenya ada di `videos/12_layanan_publik/work/scripts/render_video.py` (`CUES`, `LCUES`, `REACT`, `LREACT`, `DUO`).
  - **Audio gabungan satu file (sejak 10):** kalau voice datang sebagai satu komposisi ElevenLabs (bukan klip per baris), jalankan `analyze_audio.py`, lalu `python ../../engine/speakers.py BARIS:KARAKTER ...` (mis. `1:arman 8:santri 13:napi 22:baim`, nomor baris di `work/script.txt` yang dibawakan lawan bicara). Skrip menjajarkan kata Whisper ke baris naskah (kata salah dengar dibagi rata ke kata naskah di celah yang sama), mengunci batas baris ke segmen bicara, lalu menulis `speakers.json` (`role`, `char`, `t0`, `t1`) dan memecah audio jadi `voice_main.wav` / `voice_lawan.wav` dengan memotong di tengah jeda antarpembicara. Cek daftar waktunya: setiap baris harus jatuh di segmen bicaranya sendiri.
  - **Lawan bicara berganti karakter (sejak 10):** `LCUES` boleh berisi pose karakter berbeda (`arman_*`, lalu `santri_*`, ...). Ganti karakter saat lawan sedang di luar layar (di antara jendela `DUO`, minimal 0,5 dtk sebelum jendela berikutnya), satu karakter per jendela. Pola: `videos/10_bukan_fomo/work/scripts/render_video.py`.
  - **ASR per baris:** kalau jumlah kata Whisper per klip sama dengan total, petakan kata ke baris secara berurutan dan jepit waktunya ke rentang klip (lebih akurat daripada Whisper pada audio gabungan, yang suka memulai kata di dalam jeda).

## Presenter bersemangat (karakter narator)
Presenter SambasKu menyampaikan sesuatu dengan semangat menggebu-gebu, seperti MC yang memanaskan penonton, bukan pembaca berita.
- **Naskah:** kalimat pendek dan berenergi, banyak tanda seru di momen penting, pertanyaan retoris ke penonton ("Kamu tahu nggak?"), tekanan pada angka dan kata kunci (KAPITAL), dan pola tiga ketukan ("Tulis, rekam, kirim!"). Tetap satu partikel santai per kalimat dan tanpa em dash.
- **Voice:** tag ElevenLabs condong ke `[excited]`, `[energetic]`, `[enthusiastic]`, dan `[shouting]` khusus untuk seruan; stability "Creative" bila suara masih datar; tempo sekitar 2,4 sampai 2,6 kata/detik. Bagian fakta atau cerita boleh turun sebentar (`[storytelling]`) supaya puncak semangatnya terasa (kontras).
- **Visual:** di kata yang ditekan, presenter memakai hentakan tangan dan anggukan lebih besar. Di seruan dan respons penonton, presenter melompat kecil atau mengepalkan tangan, dengan reaksi `jump`/`sparkle`. Penguatan amplitudo gesture di `char4.py` (`accent()`, `gesture()`) dibuat saat episode berikutnya.

## Suara penonton (keramaian)
Narasi dibuat terasa seperti panggung: ada penonton yang ikut bereaksi. Jenis suara ada di `sfx.py` (`crowd_*`). Kalau ada file rekaman di `asset_library/sfx/samples/<jenis>.wav|mp3`, file itu yang dipakai; kalau tidak, `sfx.py` memakai pengganti sintetis (contoh dengar: `asset_library/sfx/crowd_demo_sintetis.wav`).

| Jenis | Kapan | Wajib? |
|---|---|---|
| `crowd_betul` | tepat setelah narator bilang `BETUL APA BETUL?`, keramaian menjawab "BETULLL!" dengan sangat semangat | wajib setiap ada BETUL APA BETUL |
| `crowd_cheer` | momen heboh: hasil yang mengesankan, `KEPROK ATUH!` (menggantikan `claps` biasa) | ya, di KEPROK ATUH |
| `crowd_wow` | reveal yang bikin kagum (angka besar, fitur keren, jawaban hook) | pilihan |
| `crowd_ooh` | twist atau titik balik (`INAMA SYUDUDU!`), info mengejutkan | pilihan |
| `crowd_laugh` | setelah punchline (bersama bunyi lelucon) | pilihan, perlu file sampel |

- **Wajib tertulis di naskah (aturan Tuan, 08):** suara penonton BUKAN hanya urusan mixing. Di bagian "Naskah" setiap episode, tulis barisnya dengan label `PENONTON:` tepat di momennya, mis. `PENONTON: BETULLL!` setelah `BETUL APA BETUL?` (wajib, tanpa kecuali), `PENONTON: (sorak + tepuk tangan)` setelah `KEPROK ATUH!`, `PENONTON: Wooow!`, `PENONTON: Ooooh!`. Baris `PENONTON:` tidak dihitung sebagai kata narasi dan tidak dibaca narator. Tabel visual mencatat jenis `crowd_*` di baris yang sama.
- **Di naskah ElevenLabs:** baris `PENONTON:` TIDAK dimasukkan ke dialog (satu suara tidak bisa jadi kerumunan). Gantinya, kalimat sebelumnya diberi jeda: `BETUL APA BETUL?` diikuti `[long pause]` dan baris kosong (sekitar 1,5 detik, cukup untuk "BETULLL!" yang panjang), seruan lain cukup baris kosong. Prompt untuk menghasilkan suara penontonnya ditulis di blok terpisah "Suara penonton (ElevenLabs Sound Effects)" di file episode, dan hasilnya disimpan ke `asset_library/sfx/samples/<jenis>.mp3`.
- **Saat produksi:** cue `crowd_*` di `render_video.py` diletakkan dari waktu Whisper kalimat sebelumnya (akhir kata "BETUL?" + 0,15 detik). Cek di QA bahwa jeda narasi setelah BETUL APA BETUL minimal 1,2 detik; kalau voice terlalu rapat, minta generate ulang baris itu. Saat menulis `work/script.txt` untuk caption, buang baris `PENONTON:` (bukan suara narator, Whisper tidak akan menemukannya); teks "BETULLL!" tampil lewat chip visual, bukan caption karaoke.
- **Hemat:** paling banyak sekitar 5 suara keramaian per video, dan jangan dua berturut-turut dalam 4 detik. Kalau semuanya diramaikan, tidak ada yang terasa heboh.
- **Level:** `crowd_betul` -15, `crowd_cheer` -17, `crowd_wow`/`crowd_laugh` -18, `crowd_ooh` -19 dBFS puncak. Suara keramaian jatuh di jeda narasi, jadi boleh lebih keras dari SFX biasa, tetapi backsound tetap ditekan di bawahnya.
- **Sampel dari Tuan (08):** `sfx.sample()` memotong rekaman panjang `MAXLEN` detik setelah puncaknya dengan fade 0,35 dtk (betul 1,9, wow 1,6, ooh 1,4, cheer 2,4, laugh 1,6), supaya muat di jeda narasi. Nama file alternatif lewat `ALIAS` (mis. `crowd_woow` untuk `crowd_wow`). Cek file baru dengan MD5 (file kembar) dan Whisper (kata "betul" terdengar).
- **Rekaman asli lebih baik:** pengganti sintetis hanya agar pipeline jalan. Untuk "BETULLL!" yang berlogat Sambas, paling bagus rekam 5 sampai 10 teman berteriak bersama (atau satu orang direkam beberapa kali lalu ditumpuk), simpan sebagai `crowd_betul.wav`. Alternatif: ElevenLabs Sound Effects dengan prompt seperti *"Large excited crowd of Indonesian people shouting 'Betul!' together in unison, very energetic, rally audience answering a host, 2 seconds, dry, no music"* (wow: *"big audience going woooow in amazement"*, ooh: *"audience gasping ooooh at a surprising twist"*, cheer: *"crowd cheering and applauding wildly, hyped"*, laugh: *"studio audience laughing heartily, sitcom laugh track"*). Cek syarat lisensi paket ElevenLabs sebelum dipakai di konten komersial, lalu catat di `asset_library/catalog.json`.

- **Penonton di layar = karakter kita, bukan siluet (aturan Tuan, sejak 09):** setiap kali penonton tampil (`BETULLL!`, sorak `KEPROK ATUH!`, dan momen keramaian lain), kerumunan digambar dari karakter yang ada (lihat "Karakter (pemeran)"), memakai sprite kepala-bahu `head_smile` / `head_laugh`. Karakter yang sedang bicara di adegan itu (presenter dan lawan bicara) tidak ikut di kerumunan. Kalau butuh lebih banyak orang, pakai ulang karakter yang ada (dicerminkan).
  - **Kode** (`crowd(im,g,hops,y)` di `engine/scene_kit.py`): `CROWD_FRONT` 4 kepala besar (180 px), `CROWD_BACK` 3 kepala versi cermin lebih kecil (140 px) dan lebih gelap (0,72) untuk kedalaman. Bahu memudar di 24 persen bawah supaya tidak terlihat garis potong. Sebelum `hops` tersenyum dan bergoyang pelan; di setiap waktu `hops` berganti wajah tertawa dan melompat bergantian (depan 44 px, belakang 32 px). Kepala berakhir di atas pita caption.
  - **Tepuk tangan (aturan Tuan, sejak 10):** setiap kali suara tepuk tangan (`claps`) berbunyi, kerumunan ikut bertepuk: `crowd(...,claps=(t0,t1))` memanggil `claps_at()`, sepasang tangan warna kulit karakternya di depan dada (di bawah dagu, tidak menutup wajah), bertemu 4,5 kali per detik dengan fase berbeda per orang, kilat putih kecil di tiap tepukan, muncul dan hilang 0,15 dtk. Contoh: 10 S12 `claps=(126.14,CTA_T)`.
  - **Aset per video:** salin `asset_library/sprites_hd/<nama>/head/head_*.png` ke `work/assets/hd/<nama>/` (kepala Ibnul di `work/assets/hd/head_*.png`). Ganti isi `CROWD_FRONT`/`CROWD_BACK` kalau pembicaranya berbeda (mis. Baim presenter: Baim keluar dari kerumunan, Ibnul atau Gufron masuk).

## Anti-diam (wajib, mulai episode 09)
Ukuran gerak di zona konten (y 270 sampai 1250) per detik, video 07 dan 08: iramanya sudah cepat (sekitar 16 sampai 17 potongan besar per menit), tapi sekitar seperlima durasi layar nyaris diam. 07: 19 dari 91 detik, termasuk **detik 0 sampai 2 di hook**. 08: 23 dari 122 detik, yaitu dialog (11-13), grafik (63-65), dan menunggu jawaban (92-95, 98-100). Lubang diam itu tempat penonton menggeser video. Aturan di bawah menutupnya.

1. **Tidak ada diam lebih dari 1,5 detik** di zona konten. Isi dengan salah satu: kamera pelan mendorong masuk, zoom ke angka di layar, jari menunjuk, sorotan berpindah, atau elemen kecil yang muncul. Pengecualian hanya jeda dramatis yang sengaja (mis. hold sebelum INAMA atau sebelum jawaban dibuka). Tandai di `render_video.py` dengan `HOLD=[(t0,t1),...]`, maksimal 1,0 detik per hold dan 3 hold per video.
2. **Hook bergerak dari frame pertama:** frame 0 sudah dalam keadaan bergerak (angka sedang berputar naik, kamera sedang zoom, objek sedang jatuh). Jangan mulai dari layar tenang lalu baru masuk animasi. Hook 08 (titik-titik 559 yang memenuhi kotak) adalah contoh yang baik; hook 07 (lesung baru bergerak di detik 2) contoh yang buruk.
3. **Menunggu jawaban = ketegangan, bukan jeda:** saat penonton menunggu reveal (kartu jawaban, angka tersembunyi), isi dengan drum roll kecil (SFX `drumroll`, belum ada di `sfx.py`), batang atau angka "?" yang bergetar atau berputar seperti undian, kamera pelan mendorong ke baris yang akan dibuka, dan karakter mendekat atau mencondongkan badan. Reveal ditutup `impact` dan punch-in.
4. **Layar ponsel selalu hidup:** di adegan screenshot, layar tidak boleh diam lebih dari 1,5 detik sambil presenter bicara. Pakai `vk` dengan pan pelan yang terus jalan (geser 40 sampai 80 px sumber per 2 detik), sorotan yang berpindah mengikuti kata yang diucapkan (waktu dari `asr.json`), dan untuk grafik: animasi "menggambar ulang" (topeng yang membuka garis/batang dari kiri ke kanan di atas screenshot, 0,6 sampai 1,0 detik). Kalau fiturnya punya animasi asli, minta rekaman layar ke Tuan, jangan hanya screenshot.
   - **Rekaman layar diputar, bukan screenshot (sejak 12):** kalau ada rekaman, jalankan dulu `python ../../engine/vidmap.py input/REKAMAN.mp4` dari folder episode. Skrip mengekstrak 30 fps ke `work/vid/`, mencatat peristiwa (`scroll` + dy, `change` = layar/sheet berganti, `tap` = calon ketukan dari ripple/efek tekan dengan titik x,y) ke `work/vid_map.json`, dan membuat lembar `work/frames/vid_map.jpg` (cincin emas = calon ketukan; cek, karena ketukan tanpa efek visual tidak tertangkap). Di adegan: `vclip(g,g0,src0,view,speed=1.0)` memutar rekaman dari detik `src0` saat adegan di `g0`; jari muncul otomatis di ketukan `vid_map.json` yang masuk potongan (atau berikan `taps=[(detik_rekaman,(x,y))]` sendiri). `speed` 1,5 sampai 2 untuk scroll panjang, 0 = tahan satu frame. Jangan sampai potongan ikut menampilkan pusat kontrol/notifikasi HP (cek lembar).
   - **Kedalaman tanpa emboss (aturan Tuan, setelah 12):** jangan ada cahaya berarah (rim light) atau bayangan yang digeser; keduanya terbaca sebagai emboss/deboss dan bertabrakan dengan gaya flat bergaris tepi tebal. `depth_char()` kini mengembalikan karakter apa adanya; pemisah karakter dari latar cukup glow lembut tanpa arah di belakangnya (`presenter()`). `pa_sh()` = `pa()` + halo samar tepat di belakang lapisan (tanpa geser, `HALO_OP` 0,16, `HALO_BLUR` 22) untuk kartu, chip, bubble, HP, loupe. `fg_bokeh()` (titik cahaya parallax di tepi) tetap. Tanya Tuan dulu sebelum menambah efek kedalaman lain.
   - **Kit episode (sejak 12):** episode baru menyalin skrip episode terbaru dan hanya menulis ulang bagian episode (`CUES`/`REACT`/`DUO`, adegan tengah, `CTA`, `TRANS`, `SFX`, `COVER`). Potongan yang selalu sama sudah jadi fungsi: `betul(im,g,t_tanya,t_jawab)`, `keprok(g,ts,t_keprok)` (tepuk tangan + iris ke `cta_card()`), `cta_card()` dari dict `CTA` (title, chip, screen, comment, loop), `loop_back()` (0,75 dtk terakhir kembali ke tampilan hook: navy + properti + sirene, atau elemen hook apa saja lewat `CTA["loop"]["draw"]=fungsi(im,g,t_masuk)` sejak 13, aturan 5). Waktu diambil dengan `wt('kata', after)` dari `asr.json`, bukan dihitung manual.
   - **Waktu kata dipangkas ke sisi bicara (sejak 12):** Whisper meregangkan kata melewati jeda (apalagi jeda penonton yang disisipkan). `analyze_audio.py` kini memangkas tiap kata di `asr.json` ke sisi bicara dari setiap jeda; jalankan setelah `transcribe.py`. Visem (char4) dan caption memakai waktu ini.
   - **Ponsel besar di adegan rekaman:** adegan yang menampilkan rekaman layar masuk `PIP` (presenter jadi lingkaran), `mphone()` otomatis memakai skala lebar 1,35. Adegan dengan reaksi presenter penting (sad, DEMN) tetap tanpa PIP. Minta rekaman layar resolusi penuh (lebar 1080 px), bukan versi kecil 384 px, supaya teks tidak lembek saat di-zoom.
   - **Properti ilustrasi (sejak 12):** `props.py` menggambar properti bergaya karakter (flat, garis tepi gelap tebal): `ambulance`, `firetruck`, `pin`, `phone`, `chat` (pengganti logo aplikasi pesan, jangan pakai logo merek), `cross`, `siren`. Di adegan: `prop(im,'ambulance',cx,cy,w,g,t0,t1,lights=0.25)` (muncul memantul, berayun pelan, lampu merah/biru bergantian), `siren_glow(im,g,t0,t1)` (cahaya darurat merah/biru bergantian di tepi kiri/kanan layar). Lembar contoh: `python work/scripts/props.py out.png`. Suara pendampingnya di `sfx.py`: `siren` (raungan dua nada, pelan) dan `ring` (dering telepon pendek saat nomor diketuk).
   - **Pin kecamatan:** `kec_pin(im,g,'paloh',t0,label=True|'l'|'r'|False)` di atas kamera peta (`CAMK`, `comp_map`): pin di centroid + area kecamatan tersorot. Data 19 kecamatan di `engine/geo/kecamatan_sambas.json|geojson` (bersama; `work/geo/` episode menang kalau ada) (dari repo `data/` SambasKu, CC BY-SA 4.0; id = slug nama dengan tanda hubung, mis. `jawai-selatan`, `teluk-keramat`, `sajingan-besar`). Pin berdekatan (Pemangkat, Semparuk, Tebas): label `'l'`/`'r'` atau zoom lebih dekat. Poligonnya tidak masuk git (`**/geo/*.geojson` diabaikan): dari folder `content_video/`: `cp ../data/regions.geojson engine/geo/kecamatan_sambas.geojson`; tanpa file itu pin tetap muncul, hanya tanpa sorotan area.
   - **Momen serius = tenang (sejak 12):** info keselamatan (nomor darurat 119, dsb.) TIDAK dibuat lucu: tanpa SFX lelucon, tanpa REACT lucu, tanpa `demn`, tanpa bokeh. `emergency_card(im,g,t0,t1,number,title,lines)`: kartu putih kontras tinggi x 200-880, nomor merah besar, masuk geser pelan tanpa pantulan, adegan di belakangnya meredup. Daftarkan rentangnya di `CALM=[(t0,t1)]` (mematikan `fg_bokeh`). Angka/nomor di kartu wajib terverifikasi sumber resmi (tabel Fakta naskah).
   - **Tampilan akhir (sejak 12):** `GRADE=dict(grain=2.0,sat=1.04,warm=0.0)` per episode di `render_video.py` (grain luma halus 2 px yang juga menyamarkan banding gradasi navy; `warm` + ke oranye, - ke biru; 0 = mati). Caption tetap bersih karena ditempel `capt.py` sesudahnya. QA aman: `qa.py` menjalankan `hqdn3d` sebelum mengukur gerak (grain menambah < 0,05 dari ambang diam 0,6). Transisi selain `whip` diberi motion blur 3 sampel (`MBLUR`, `SHUTTER=0.5`). **60 fps**: `SAMBASKU_FPS=60` di depan `render_video.py`, `capt.py` (dan `assemble.py`); waktu render 2x, pakai hanya kalau ada gerak cepat yang patah-patah.
5. **Kamera seluruh frame tidak pernah benar-benar diam:** drift halus 1 sampai 2 persen per adegan (Ken Burns: zoom pelan atau geser, arah berganti tiap adegan) di lapisan adegan, sebelum karakter digambar (pixel art tidak di-resample). Ditambah punch-in 3 sampai 5 persen di kata kunci (bukan hanya saat `REACT`), paling banyak sekali per 6 detik.
6. **Karakter ikut berpindah:** variasi posisi presenter, bukan hanya di bawah atau lingkaran PIP: masuk dari samping, menunjuk ke elemen di layar (lengan dan mata mengarah ke objek), mengintip dari balik kartu saat lelucon. Di dialog, shot-reverse-shot: kamera bergeser 2 sampai 3 persen ke arah yang sedang bicara, yang diam sedikit meredup. Presenter mengangguk kecil saat lawan bicara, dan lawan bereaksi kecil (kepala miring, alis) di setiap angka besar.
7. **Variasi tata letak tiap 2 sampai 3 adegan:** susunan header + headline + chip + ponsel jangan dipakai lebih dari 3 adegan berturut-turut. Selingi dengan angka besar layar penuh, split-screen sebelum/sesudah, kartu bertumpuk, atau teks kinetik satu kata per ketukan.
8. **Jembatan antaradegan (`match`):** minimal sekali per video, elemen dari adegan sebelumnya terbawa ke adegan berikutnya (angka hook terbang ke kartu jawaban, ikon fitur membesar jadi layar, chip berubah jadi judul). Ini jenis transisi yang paling membuat cerita terasa menyambung.
9. **Musik ikut bercerita:** backsound diturunkan (sekitar -12 dB) atau dipotong 0,5 sampai 1 detik sebelum punchline atau reveal, lalu masuk lagi tepat di reveal (`MUSIC_DIP=[(t0,t1),...]` di `render_video.py`, dibaca `assemble.py`; belum ada di kode).

- **Prioritas episode 09:** nomor 1, 2, 3, dan 5 dulu (murah, langsung menutup lubang diam yang terukur). Nomor 4, 6, 7, 8, dan 9 bertahap.
- **Status kode (ada sejak 09):** drift `DRIFT`, `PUNCH`, `HOLD`, `MUSIC_DIP` di `render_video.py` (ditulis ke `work/timing.json`, dibaca `assemble.py` dan `qa.py`); cek gerak di `qa.py` (`motion()`). Episode 09: 1,6 persen detik diam.
- **Cek otomatis (dibuat di 09):** `qa.py` menghitung beda antarframe rata-rata di zona konten (video diperkecil ke 108x192, 10 fps, grayscale, baris 27 sampai 125) per detik. Detik dengan nilai di bawah 0,6 = nyaris diam. GAGAL kalau ada rentang diam lebih dari 1,5 detik di luar `HOLD`, atau kalau detik 0 sampai 1 nyaris diam. Laporan juga mencetak persentase detik diam (target di bawah 8 persen) dan jumlah potongan besar per menit.
- **Saat merencanakan adegan:** dari `targets.json` dan `asr.json`, tandai setiap rentang kalimat lebih dari 2 detik tanpa elemen baru, lalu beri isi (aturan 1, 4, atau 5) sebelum menulis kode adegan.

## Disiplin gerak profesional (wajib, mulai episode 13)
Arah Tuan setelah 12: naik kelas lewat disiplin gerak, bukan efek tambahan (efek kedalaman baru tetap tanya Tuan dulu, lihat "Kedalaman tanpa emboss").

1. **Satu fokus per momen.** Dalam satu saat hanya satu elemen yang bergerak masuk atau menarik mata. Saat loupe, kartu kunci, atau seruan muncul, elemen lain (ponsel, properti, chip lama) berhenti berayun dan meredup sekitar 30 persen sampai momen itu selesai. Jangan menumpuk judul + chip + properti + loupe + jari yang masuk bersamaan; beri jeda 0,2 sampai 0,4 dtk antarmasuk.
2. **Kosakata easing (motion tokens).** Durasi dan kurva baku disimpan di `style_tokens.json` dan dipakai helper, bukan angka acak per adegan:
   - info / UI: masuk cepat dan mantap (ease-out, 0,3 sampai 0,4 dtk, tanpa pantulan);
   - lucu / seru (seruan Sambas, DEMN, stiker): pantulan (overshoot) 0,45 sampai 0,55 dtk;
   - serius (119, keselamatan): pelan dan halus (ease-in-out, 0,5 sampai 0,7 dtk), tanpa pantulan;
   - **keluar juga dianimasikan** (0,2 sampai 0,3 dtk, ease-in), bukan hilang begitu saja saat ganti adegan.
3. **Transisi dibawa objek.** Dahulukan transisi yang termotivasi sebelum jenis efek di `TRANS`: match cut bentuk (pin membesar jadi lingkaran adegan berikut, ponsel adegan sebelumnya jadi ponsel CTA) dan objek yang berkelana sebagai benang merah (mis. ambulans hook melintas antaradegan). Rancang dari naskah: tabel "Struktur dan visual" menyebut objek penyambung tiap potongan. Efek transisi (sweep, whip, dst.) untuk potongan yang tidak punya objek penyambung; aturan tanpa jenis sama berturut-turut tetap berlaku.
4. **Potongan jatuh di ketukan musik.** Deteksi tempo/beat backsound; potongan adegan dan pop besar digeser ke beat terdekat bila selisihnya maksimal sekitar 0,1 dtk dan tidak memotong kata. Narasi tetap yang utama: kalau beat terlalu jauh, potongan ikut jeda narasi.
5. **Akting karakter.** Mata presenter menatap ke yang sedang dibahas (ponsel, jari yang mengetuk, kartu), tidak selalu ke kamera. Reaksi besar didahului antisipasi kecil (menarik diri sebentar sebelum kaget). Pergantian pose disambung gerak kepala atau satu langkah transisi, bukan potongan keras. Dikerjakan bertahap di `char4.py`, cek `faceqa`.
6. **UI kunci digambar ulang tajam.** Rekaman layar diminta resolusi penuh (lebar 1080 px). Untuk momen kunci (tombol yang diketuk, angka yang berubah, chip filter), elemen UI itu digambar ulang sebagai vektor tajam tepat di atas rekaman lalu dianimasikan (tombol tertekan, angka berganti). Teks dan label harus sama persis dengan aplikasi (cek ARB), bukan karangan.
7. **Naskah warna per babak.** Warna ikut emosi cerita, bukan navy di semua adegan: tegang (merah-biru) di hook, netral terang di momen serius, hijau harapan saat solusi berhasil, emas hangat di penutup. Ditulis di tabel "Struktur dan visual" naskah dan diterapkan lewat latar per adegan + `GRADE` per babak (bukan satu grade untuk seluruh video).
8. **Hierarki suara.** Hanya momen penting yang bersuara: seruan, ketukan jari, transisi, penonton, bukti kunci. Pop chip dan label kecil diam atau sangat pelan. Target sekitar 25 sampai 40 SFX per menit (12 masih sekitar 55); cek jumlah di keluaran `assemble.py` (`sfx: N cues`).

**Alat yang sudah ada (dari 12), pakai di setiap episode:**
- **Ponsel diam saat dibaca:** daftar `READ=[(t0,t1)]` (ketukan, loupe, penghitung); `mphone()` meredam ayunan idle ke nol di rentang itu.
- **Navigasi di dalam rekaman:** jangan lompat keras antarpotongan rekaman. `vnav(g,t,A,B,kind,dur)` dengan A/B = fungsi layar: `push` (halaman baru dari kanan), `sheet` / `unsheet` (bottom sheet naik / turun), `fade` (potongan rekaman yang mirip).
- **Presenter tetap berakting di PIP:** lingkaran memantul saat ada `REACT`; di momen kunci adegan rekaman, presenter keluar penuh lewat `POPOUT=[(t0,t1)]` bersama reaksi (12: `sparkle` di "langsung menelepon", `jump` di "Kirim usulan").
- **Pose bermakna:** `point` = menunjuk layar atau penonton, `open` = menjelaskan, `think` = pertanyaan, `arms` = mendengarkan atau pasrah. Flip hanya di jendela `DUO`. Reaksi sesuai kalimat: skeptis = `think` + `confused` (bukan `sad`), panik = `shock` berulang.
- **SFX:** `SFX_GAP` di `thin_cues` menjarangkan suara kecil (pop dan blip minimal 3 dtk, sparkle 2,5, paper 2); pop otomatis berganti nada (5 variasi). Gerak penting wajib bersuara: `tick` (penghitung, tiap angka), `success` (sesuatu jadi beres: pin hijau, status tayang), `warm` (momen hangat/manusiawi), `ring` (nomor diketuk), `siren` (darurat).
- **Belum ada:** arah mata presenter ke objek (perlu pupil bergerak di `char4.py`); kerjakan bersama poin 5.

Urutan penerapan: 1, 2, 4, 8 = perubahan kode tanpa bahan baru (kerjakan dulu, sebelum produksi 13); 3 dan 7 = dirancang di naskah sejak awal; 5 dan 6 = bertahap.

## Indikator akurat (wajib, mulai episode 13)
Sorotan (`hls`), ketukan jari (`taps`), panah, lingkaran, kotak, dan garis loupe harus tepat di elemen yang dimaksud. Penyebab meleset selama ini: koordinat dibaca dari gambar dengan mata/vision (sering meleset 30 sampai 200 px, apalagi teks kecil), ruang koordinat tertukar (piksel screenshot vs layar ponsel vs kanvas), rekaman sudah pindah layar saat penanda tampil, dan target berada di bagian ponsel yang memudar.

1. **Koordinat tidak pernah ditebak dari gambar.** Semua penanda ditulis dalam piksel SUMBER (screenshot atau frame rekaman yang tampil di ponsel). Angka itu didapat dari `engine/locate.py` (OCR tesseract), bukan dari vision. Larangan ini berlaku juga untuk agen lain (Hermes, subagent): perkiraan "plus minus 20 px" tidak diterima.
2. **Target bertulisan: tanpa angka sama sekali** di adegan. `ui('vid@48.6','Kirim usulan')` memberi kotak elemennya (tombol, field, chip), `tap_at('vid@48.6','Kirim usulan')` memberi titik tengahnya; `mode='below'` = field kosong di bawah label itu, `mode='row'` = baris selebar layar, `nth=` kalau teksnya muncul lebih dari sekali. `'vid@T'` = frame yang sama dengan `vframe(T)`; screenshot pakai nama peran atau file. Teks yang tidak ada di layar menghentikan render dengan daftar teks terdekat.
3. **Target tanpa tulisan** (ikon, plus, field tanpa label): `python ../../engine/locate.py grid vid@T` (penggaris 50 px), pilih angka, lalu buktikan dengan `python ../../engine/locate.py check vid@T --tap x,y --rect x0,y0,x1,y1` (membacakan teks di sekitarnya dan menggambar penanda seperti saat render).
4. **Penanda di luar layar ponsel** (panah dari samping, lingkaran, kotak): `mark(im,g,t0,t1,at,'arrow'|'ring'|'box',side=...)` dipanggil SETELAH `mphone()`/`wide()`. `at` tetap piksel sumber; `phone_pt()` memetakannya lewat transformasi ponsel yang sebenarnya (skala, ayunan, perspektif), jadi penanda ikut bergerak bersama ponsel. Loupe: `src='phone'` untuk garis dari tempat aslinya. Jangan menulis koordinat kanvas untuk menunjuk isi ponsel.
5. **Target harus terlihat:** `view=view_on('vid@T',at)` menaruh target di bagian ponsel yang tidak memudar (`wide=True` di adegan PIP).
6. **Cek wajib sebelum render penuh:** `render_video.py frames <waktu penanda> --guides --marks`. Setiap penanda dicetak dengan teks yang terbaca di bawahnya pada frame yang benar-benar tampil (`MARK`), plus tanda silang merah di still. `MARK?` = tidak ada teks di bawahnya (layar sudah pindah, atau memang ikon: buktikan dengan `check`), `MARK!` = target tidak terlihat di ponsel. Video belum boleh dirender penuh selama ada `MARK?` yang belum dijelaskan atau `MARK!`.
7. Hasil OCR dicache di `work/locate_cache.json`; frame rekaman yang berbeda (waktu lain) dicari ulang, jadi tulis waktu frame yang sama dengan yang tampil saat penanda muncul.

## Motion tambahan (saran, dipakai bertahap)
- **Tipografi kinetik:** judul tidak selalu muncul utuh; kata kunci boleh muncul per kata sinkron ASR, dan kata yang ditekan narator diberi skala sedikit lebih besar atau warna kuning.
- **Punch-in dan getar:** zoom cepat 5 sampai 8 persen ke layar di kata penting, dan getar kamera kecil (2 sampai 4 px, 0,2 dtk) di `impact` seperti INAMA. Hemat: paling banyak 3 kali per video.
- **Squash and stretch + follow-through:** chip dan kartu memipih sedikit saat mendarat lalu bergoyang sekali; elemen kecil (ikon, label) menyusul 0,05 sampai 0,1 dtk sesudah induknya, tidak muncul serentak.
- **Antisipasi:** elemen besar mundur atau mengecil sedikit sebelum melesat keluar.
- **Parallax:** saat kamera bergerak, latar, kartu, dan partikel depan bergerak dengan kecepatan berbeda supaya ada kedalaman.
- **Interupsi pola tiap 8 sampai 10 detik:** ganti sesuatu yang besar, mis. warna latar/mood, presenter pindah sisi atau close-up wajah, kartu layar penuh, atau satu frame tahan (hold) tanpa gerak sesaat sebelum reveal. Kontras diam dan gerak lebih terasa daripada gerak terus.
- **Potong di ketukan musik:** deteksi beat backsound, lalu geser potongan adegan dan pop besar ke ketukan terdekat (maksimal 0,15 dtk dari kata narasi).
- **Presenter melihat ke elemen:** arah pandang dan tunjuk ke elemen yang sedang dibahas, bukan selalu ke kamera.
- **Akhir yang menyambung ke awal (loop):** frame terakhir mirip frame pertama supaya video terasa berulang mulus saat diputar ulang (07 sudah melakukan ini lewat kartu lesung).

## Presenter
- 4 pose: `point` (menunjuk, menyebut sesuatu), `open` (menjelaskan), `think` (pertanyaan/masalah), `arms` (sambutan/penutup). Masing-masing bisa dicerminkan.
- Pose ganti di awal jeda bicara (dikurangi 0,14 detik): crossfade 0,12 detik + sedikit squash.
- Mulut mengikuti volume narasi, kedip tiap 2,6 sampai 4,4 detik, lengan bergerak mengikuti suara.
- Pose yang sama jangan lebih dari sekitar 8 detik, dan jangan ulang pose+arah yang sama berurutan.
- **Kualitas gerak (rig yang ditingkatkan, berlaku mulai episode baru; sprite tidak diubah):**
  - Mulut memakai 4 bentuk (viseme) yang diperbarui tiap 2 frame, dari envelope suara yang dihaluskan. Tidak berkedip-kedip lagi: 23 pergantian per detik turun jadi 6.
  - Tekanan suku kata dideteksi dari narasi. Di situ tangan menghentak dan kepala mengangguk kecil serta sedikit miring (hanya kepala, pivot di leher; lebih tenang di pose `think`).
  - Ganti pose tanpa crossfade (crossfade membuat bayangan ganda di pixel art): badan merunduk 0,09 detik, pergantian tegas disamarkan kedipan, lalu memantul.
  - Kedipan cepat menutup, pelan membuka, sekitar 1 dari 5 kedip dua kali. Napas melambat saat narator jeda.
  - Angka penyetelan ada di `char4.py` (`MOUTH_LEVELS`, `gesture()`, `render_presenter()`), dokumentasinya di `references/rig.md` skill.
- **Sprite HD (default mulai episode 05):** presenter dan chibi memakai `asset_library/sprites_hd/`, yaitu sprite yang di-upscale 4x dengan Upscayl (model `digital-art-4x`). Sprite sudah ada di `engine/assets/hd/` (dan versi biasa di `engine/assets/`) untuk semua episode; karakter baru atau sprite yang diperbarui disalin dari `sprites_hd/<nama>/` ke `engine/assets/hd/<nama>/` sekali saja. Sprite HD dikecilkan ke ukuran layar, jadi tepinya tajam dan tidak buram. Sprite baru atau potongan ulang wajib lewat `sprites_hd/bleed.py` dulu sebelum di-upscale. Tanpa langkah itu, latar krem character sheet muncul sebagai halo putih di sisi dan celah rambut. Nama dan proporsi file HD harus sama dengan sprite aslinya, karena posisi mata, mulut, dan sendi diukur dari sprite asli.
- **Reaksi lelucon (mulai episode 06):** `laugh` (mata ^^, tertawa, dua lompatan kecil, punch-in 4 persen) untuk punchline, `confused` (tanda "?" muncul di sekitar kepala, kepala bergoyang pelan) untuk momen bengong/bingung. Keduanya lewat `REACT`, seperti reaksi seruan.
- **Ekspresi "DEMNNNN BRO!!!!" (mulai episode 09, permintaan Tuan):** **selalu diucapkan Gufron** (aturan Tuan, 2026-12-21, berlaku mulai episode 10; di 09 masih Ibnul), saat ia kesal atau terheran-heran. Kalau Gufron presenter, ekspresinya masuk `REACT`; kalau lawan bicara, masuk `LREACT`. Kalau video narasi satu orang butuh momen DEMN, Gufron masuk sebentar (`DUO` atau potongan PIP) khusus untuk seruan itu. Saat DEMN, pose Gufron `gufron_point`, `gufron_open`, atau `gufron_arms`; jangan `gufron_think` (tangannya menutupi mulut teriak). Reaksi `demn` sudah dicek di keempat pose Gufron (`faceqa`).
  - **Kode** (`engine/char4.py`, `demn()` di `engine/scene_kit.py`): reaksi `(t,'demn')` di `REACT`/`LREACT` (`char4.py`): alis miring tajam, mata menyipit, mulut berteriak, tanda urat marah merah yang berdenyut di kepala, tetes keringat, badan tersentak lalu bergetar, punch-in 7 persen, durasi 1,6 dtk. Ditambah `demn(im,g,t0,cx,cy)` di `render_video.py`: balon komik kuning berduri dengan teks "DEMNNNN BRO!!!!" miring, muncul memantul, bergetar, lalu mengecil; mendaftarkan cue `impact`. Posisi default (540, 1040) di atas kepala presenter; di adegan `DUO` pakai `cx` sekitar 470 (lawan berdiri di x 300).
  - **Naskah:** tulis persis `DEMNNNN BRO!!!!` di baris sendiri, diucapkan Gufron (baris presenter kalau ia presenter, baris `GUFRON:` kalau ia lawan bicara), dengan suara Gufron. Di ElevenLabs beri tag `[frustrated]` (kesal) atau `[shocked]` (heran), dan panjangkan "DEMNNNN". Caption karaoke ikut menampilkannya.
  - **Takaran:** paling banyak sekali per video, untuk momen kesal/heran yang sungguhan (angka mengejutkan, cara lama yang ribet, tebakan yang meleset). Bukan pengganti seruan Sambas, dan jangan dalam 5 detik dari `INAMA SYUDUDU!` supaya dua kejutan tidak bertabrakan.
- **Reaksi seruan (mulai episode 05):** setiap seruan Sambas mendapat reaksi presenter di waktu `bigchip`-nya, lewat daftar `REACT` di `render_video.py`. `sparkle` untuk MAKOLI INI / ASKOLI MAKOLI INA INA NYA (bintang di mata dan sekitar kepala, lompat kecil). `shock` untuk INAMA SYUDUDU (mata O_O, mulut O, tanda "!", tetes keringat, sentak dan guncang; tetap terlihat di lingkaran PIP). `jump` untuk KEPROK ATUH (mata ^^, tawa, konfeti, lompat maksimal 80 px supaya potongan bawah bust tidak terlihat). Setiap reaksi juga diberi punch-in kamera, tapi yang di-zoom hanya adegannya, bukan presenter, supaya sprite tidak buram.

## Proporsi wajah (wajib, mulai episode 09)
Mata, mulut, dan kedipan digambar sebagai overlay di atas sprite (`char4.py`). Sampai 08 ukurannya satu nilai untuk semua karakter, padahal tiap sprite berbeda. Hasilnya: kedipan dan mulut Gufron kebesaran, mata reaksi Ibnul kekecilan, dan saat dialog kepala Gufron tampil sekitar 37 persen lebih besar. Mulai 09, ukuran ikut wajah masing-masing karakter.

Hasil ukur di sprite asli (piksel sprite, sebelum skala `K`):

| Pose | Mata (L / R, lebar x tinggi iris gelap) | Lebar wajah di garis mata | Jarak mata ke mulut |
|---|---|---|---|
| `ibnul_point` / `_arms` / `_open` / `_think` | 25-34 x 16-25 | 89-109 (think 152 karena tangan di dagu) | 36-38 |
| `gufron_point` / `gufron_think` | 16-25 x 10-16 | 124-126 | 44-52 |
| `gufron_arms` / `gufron_open` | mata terpejam (titik `wink`) | 112-126 | 43-44 |

Overlay yang sekarang tetap: kotak kedip/wink 26 x 18, mulut terbuka lebar sekitar 36, stempel reaksi `EYE_SHOCK` sekitar 17 dan `MOUTH_LAUGH` sekitar 21 (semua dalam piksel sprite).

Aturan:
- **Ukur, jangan pakai konstanta:** setiap pose di `POSES` mencatat ukuran mata (`eye=(w,h)`, dari bbox iris gelap) dan lebar mulut (`mw`, dari garis bibir; untuk Gufron, celah di bawah kumis). Ukur sekali dengan skrip saat sprite baru masuk, simpan di `POSES`, dan pakai di semua overlay.
- **Kedip:** kotak kelopak = bbox mata yang terukur + 2 px per sisi, bukan 26 x 18. Kelopak tidak boleh menutupi alis, kacamata, atau rambut (Gufron: alis tebal tepat di atas mata).
- **Mulut:** lebar overlay paling besar 1,0 x `mw` (mulut terbuka lebar), 0,7 x `mw` (sedang), 0,5 x `mw` (kecil). Tinggi bukaan paling besar 0,35 x jarak mata ke mulut. Mulut Gufron tidak boleh melewati kumis dan janggut: lebih baik kecil dan terlihat di celah kumis daripada lingkaran gelap di atas janggut.
- **Stempel reaksi** (`EYE_SHOCK`, `EYE_JOY`, `MOUTH_O`, `MOUTH_LAUGH`, tanda `!`, keringat, `?`): diskalakan per karakter supaya lebar mata reaksi 0,9 sampai 1,2 x lebar mata terukur. Caranya: ukuran piksel stempel `n` per karakter = `round(lebar_mata_terukur * K / lebar_pola)`, bukan satu `NPX` global. Efek di sekitar kepala ikut skala lebar wajah.
- **Skala antarkarakter:** saat dua karakter tampil bersama (`DUO`), kepala harus sebanding. Skala per karakter = `K * 92 / lebar_wajah_terukur` (92 = wajah Ibnul di `ibnul_point`), boleh dilebihkan sampai 1,1x untuk Gufron supaya terasa lebih senior. Selisih lebar wajah di layar maksimal 15 persen. Titik jangkar mata (`PRES_EYE`, `LAW_X`) tetap, jadi tata letak tidak berubah.
- **Lingkaran PIP:** potongan wajah untuk lingkaran (`pip()`) diambil dari lebar wajah terukur (wajah mengisi sekitar 70 persen diameter), bukan kotak tetap `crop((320,20,760,460))`. Peci Gufron tidak boleh terpotong, dan wajah Ibnul tidak boleh terlalu kecil di dalam lingkaran.
- **Status kode (ada sejak 09; wajah HD sejak 10, lihat di bawah):** `char4.py` `MEAS` (ukuran terukur per pose), `CHARS` (skala dan `erase_mouth` per karakter; Gufron 0,851), `stamp_n()` (stempel mata, mulut, efek per karakter), `pip_box()` (PIP dari wajah), `python char4.py faceqa` menulis `work/frames/face_qa.png` dan keluar 1 kalau gagal.
- **QA wajib sebelum render penuh** (`char4.py` `__main__` diperluas): lembar kontak semua pose (`ibnul_point` ... `gufron_think`, normal dan dicerminkan) x (diam, mulut kecil/sedang/lebar, kedip setengah/penuh, `shock`, `laugh`, `sparkle`). Wajah dipotong dan diperbesar 3x supaya ukuran terlihat. Ditambah cek angka: bbox kelopak dan mata reaksi 0,9 sampai 1,3 x bbox mata terukur, lebar mulut tidak lebih dari `mw`. Simpan sebagai `work/frames/face_qa.png`. Kalau ada yang gagal, perbaiki dulu sebelum `render_video.py all`.
- Satu still `frames --guides` di momen `DUO` juga dicek: kepala presenter dan lawan sebanding, dan mata keduanya sejajar kurang lebih (selisih tinggi garis mata maksimal 20 px).

- **Wajah HD digambar halus, fitur asli dihapus bersih (aturan Tuan, sejak 10).** Keluhan di video 10: sisa putih mata saat kedip (Arman), mulut bicara menimpa senyum asli sehingga tampak seperti kumis atau taring (Santri, Baim), reaksi tertawa berpola piksel kasar dengan mata wink yang beda sendiri, dan peci/rambut terpotong rata. Aturannya (`char4.py`):
  - **Kanvas pose** `CW,CH=1080,1020`, titik mata `AY=370`: ruang 370 px di atas mata, karena peci Baim dan rambut Napi sampai sekitar 300 px di atas mata pada K 2,4. Sebelumnya 270 px dan kepala terpotong rata.
  - **Mata, wink, dan mulut diukur dari sprite** (`_blob`): piksel yang bukan kulit di sekitar titik `L`/`R`/`wink`/`M`. Mata dipotong elips seukuran mata (alis dan helai rambut tidak ikut); mulut = potongan terbesar plus potongan sebaris (senyum piksel yang putus), tanpa hidung dan garis dagu. Hasilnya dicek di `face_qa.png`.
  - **Menghapus = inpaint, bukan elips warna kulit** (`_inpaint`): hanya piksel fitur itu (+ 1,3 x K px tepi) diisi dari kulit sekitarnya mengikuti gradasi. Kerutan, alis, dan bulu mata di sekelilingnya disembunyikan dari inpaint supaya tidak tercoreng (Gufron). Elips (`_erase`) hanya cadangan kalau deteksi gagal.
  - **Mulut bicara pada sprite bermulut terbuka** (`mouth_open=True`, bukan Gufron): mulut gambar aslinya yang bergerak (bibir atas tetap, tinggi ikut suara 0,45 sampai 1,0), jadi gayanya tidak pernah berubah di tengah kata. Sprite bermulut tertutup memakai elips mulut, dipusatkan di mulut terukur.
  - **Kedip:** mata dihapus, lalu garis kelopak melengkung halus; kedip setengah = bagian mata di bawah kelopak dikembalikan dari sprite (potongan rapi).
  - **Reaksi HD** (`_react_hd`, digambar 4x lalu diperkecil): `shock` mata bulat + mulut O, `laugh`/`jump` mata ^ + mulut tertawa (gigi atas, lidah), `demn` alis miring + mata menyipit + mulut berteriak. Semua mata, termasuk yang sedang wink, dihapus dan digambar ulang sehingga pose wink tertawa dengan dua mata yang sama. Stempel piksel tetap untuk mode piksel dan efek di sekitar kepala (`!`, keringat, bintang).
  - **Ukuran karakter:** Santri 0,92 (anak muda, sedikit lebih kecil dari pria dewasa).
- **Ekspresi gambar sheet, bukan overlay (aturan Tuan, sejak 12).** Saat reaksi `shock`, `laugh`/`jump`, dan `sad`, wajah bust (alis, mata, hidung, mulut) diganti dengan kepala ekspresi dari character sheet sendiri (`_expr_swap` di `char4.py`), jadi reaksinya gambar ilustrator. `sparkle`, `confused`, dan `demn` tetap memakai gambar `_react_hd`.
  - **Kepala per karakter** (`sprites_hd/<nama>/head/`): `smile`, `laugh` (dari `cut_sheet.py`), `calm` (mata terpejam, untuk `sad`) dan `shock` (dari `asset_library/sprites/cut_heads.py NAMA SHEET`, lalu `bleed.py` + `upscayl-bin -n digital-art-4x -s 4`). Salin ke `work/assets/hd/<nama>/` (Ibnul: `work/assets/hd/`).
  - **Penyelarasan:** `EXPR_HEAD` = titik mata kiri, mata kanan, mulut pada `head_smile` (px sprite = HD/4); kepala lain diselaraskan otomatis (phase correlation bagian atas kepala). Affine 3 titik ke mata dan mulut bust.
  - **Mask:** elips dari atas alis sampai bawah mulut (pose `think`: berhenti di atas tangan di dagu), dipotong bentuk wajah kepala ekspresi DAN bentuk wajah bust (convex hull kulit), jadi rambut, peci, dan kacamata Arman tidak tersentuh. Mata dan mulut asli di-inpaint dulu supaya tidak ada mata ganda. Warna kulit disamakan dengan gain per kanal dari piksel yang kulit di kedua sisi.
  - Masuk dan keluar dengan potong langsung, seperti animasi gambar tangan (fade memperlihatkan wajah kosong setengah jalan); keluar 0,12 dtk sebelum `REACT_DUR` habis. Karakter baru: tambahkan barisnya di `EXPR_HEAD` dan potong `calm`/`shock`. Pose yang hasilnya jelek di `face_qa`: masukkan ke `EXPR_SKIP` (kembali ke reaksi gambar).
  - **`sad`** (baru, 1,8 dtk): mata terpejam ala kepala `calm`, bahu turun 10 px lalu naik. Untuk momen kecewa, misalnya "Sian data ambulan, Wak."
- **Gestur badan (sejak 12):** (1) **condong saat bertanya**: di kata berakhiran "?" (dari `asr.json`) dan 0,5 dtk sebelumnya, kepala miring 4 derajat dan turun sedikit, hanya kalau karakter itu yang bicara (`question_at`). (2) **Squash-stretch** saat reaksi: `shock` memanjang lalu memantul, `demn` tertekan, `jump` meregang di udara. (3) **Follow-through**: bagian di atas mata (rambut, peci) tertinggal sekitar 0,12 dtk dari miringnya kepala (`_nod(top=...)`), paling banyak 2,5 derajat.
- **Mulut mengikuti bunyi (visem, sejak 12).** Keras-pelan suara karakter itu tetap menentukan seberapa terbuka mulutnya (diam kalau bukan dia yang bicara); bentuknya dari huruf yang sedang diucapkan menurut `work/asr.json` (waktu kata whisper dibagi rata ke hurufnya). `VISEME` di `char4.py`: a lebar dan tinggi, e/i melebar pendek, o bulat, u kecil membulat, w membulat, m/b/p bibir tertutup, f/v hampir tertutup, konsonan lain setengah terbuka dan ikut separuh bentuk vokal di sebelahnya. Sprite bermulut terbuka menyempit/melebarkan mulut gambarnya sendiri. Tanpa `asr.json` bentuknya netral seperti dulu. `mouth_at()` kini mengembalikan `(bukaan, (faktor lebar, faktor tinggi))`; angka biasa tetap diterima.


## Caption karaoke
Pill gelap (8,14,40,222), Poppins Bold 50, tinggi 100, maksimal 4 kata dan lebar 680 px per potongan (supaya tidak kena kolom tombol), kata yang sedang diucapkan kuning (255,214,10), sisanya putih, di y 1195 dalam pita caption. Butuh teks narasi asli.
- **Timing per kata dari Whisper**, bukan perkiraan. `transcribe.py` (dijalankan dengan Python yang punya `openai-whisper`, mis. pyenv 3.12.9; model `turbo`, offline setelah unduhan pertama) menulis `asr.json` dan `asr.txt`. `capt.py` mencocokkan kata naskah ke kata Whisper (03_karya: 170 dari 179 kata cocok langsung); kata Sambas yang salah dengar mendapat waktu dari tetangganya. Tanpa `asr.json`, `capt.py` kembali ke perkiraan dari jeda (bisa meleset sampai 0,5 detik).
- **Seruan Sambas** (MAKOLI, INAMA SYUDUDU, ASKOLI, ...) sering diberi waktu 0,3 sampai 0,5 detik terlalu awal oleh Whisper. Cocokkan dengan segmen suara `analyze_audio.py`: ambil waktu seruan dan kata sesudahnya dari batas segmen, koreksi `asr.json` (simpan aslinya sebagai `asr_whisper.json`), baru jalankan `capt.py`. Waktu adegan di sekitar seruan juga diambil dari segmen itu.
- Potongan adegan (`targets.json`) hanya ditarik ke jeda yang terdeteksi kalau jedanya dalam 0,3 detik (`SNAP` di `kit_base.py`); kalau tidak, waktu target dipakai apa adanya. Pendeteksi jeda (-28 dB) melewatkan jeda pendek di sekitar seruan, dan tanpa batas ini potongan bisa melompat ke tengah seruan.
- Jangan beri naskah sebagai prompt Whisper: itu membuat Whisper berhalusinasi kalimat naskah di awal. Kata berdurasi nol dibuang.

## Efek suara narasi (sound card)
Narasi diberi warna seperti memakai sound card vokal, preset `soundcard` di `assemble.py` (aktif default; `--voice-fx none` untuk suara kering):
- potong dengung rendah (highpass 80 Hz), kompresi ringan (rasio 2,5), presence +2 dB di 3,2 kHz;
- **gema kecil**: tiga pantulan pendek 40, 70, dan 110 ms yang makin pelan (0,20 / 0,12 / 0,06), supaya suara terasa hidup tanpa kehilangan kejelasan.
- Suara diproses dulu ke `build/voice.wav`, lalu level musik, ducking, dan loudness dihitung dari suara yang sudah diproses. Kalau dihitung dari suara mentah, musik jadi sekitar 5 dB terlalu keras. 03_karya: suara tetap 19,8 dB di atas musik saat bicara.
- Kalau gema terasa kurang atau berlebihan, ubah angka decay di `VOICE_FX`. Jangan menaikkan decay di atas sekitar 0,3, karena kata-kata mulai saling menimpa.

## Backsound musik
Setiap video memakai satu lagu latar dari `content_video/asset_library/backsound/` yang temanya cocok dengan isi video (contoh 03_karya: "Sambas Kote Budaye", karena bertema budaya dan muncul juga sebagai karya di aplikasi). `assemble.py --music <file>` mengurus semuanya:
- **Narasi tidak boleh kalah oleh musik.** Musik diatur 15 LU di bawah loudness narasi, lalu diredam lagi (sidechain, threshold 0,05, rasio 3) setiap kali narasi bicara. Hasil di 03_karya: saat bicara musik rata-rata 20,5 dB di bawah suara (suku kata paling pelan pun masih 12,5 dB), dan naik ke sekitar -32 dBFS di jeda.
- **Tidak boleh mulai dengan diam.** Jeda sunyi di awal lagu dipotong otomatis: lagu dimulai dari titik pertama yang terdengar (di atas -35 dBFS), fade-in hanya 0,12 detik untuk mencegah klik. Contoh: Sambas Kote Budaye dipotong 1,2 detik.
- Fade-out 3 detik di akhir, limiter supaya tidak clipping, lagu di-loop kalau lebih pendek dari video.
- Cek setelah mix: ukur musik yang sudah diredam terhadap narasi (bukan mix dikurangi narasi, karena delay AAC membuat hasilnya keliru). Target selisih saat bicara sekitar 18 sampai 24 dB.
- Lagu di folder backsound adalah lagu daerah Sambas versi karaoke dari YouTube. Tuan menetapkan (2026-12-22) semuanya boleh dipakai tanpa izin tertulis karena lagu publik: `status` di `asset_library/backsound/catalog.json` = `izin` (sumber dan pengunggah tetap dicatat). Lagu baru yang ditambahkan mulai dengan `belum` sampai Tuan menetapkan; `assemble.py` memberi peringatan selama statusnya bukan `izin`. Tetap cantumkan kredit lagu di caption postingan dan pakai bergiliran antarepisode. File mp3-nya tidak di-track git.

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
| crowd_* | reaksi penonton, lihat bagian "Suara penonton" | -15 sampai -19 |
- **Cue otomatis dari helper:** `ychip`/`card` mendaftarkan pop, `label`/`wnode`/`qbubble` blip, `burst` sparkle, ketukan layar tap, dan setiap potongan adegan whoosh, dengan waktu `t0` animasinya. Jadi kalau waktu adegan digeser, suaranya ikut bergeser sendiri. Pergantian chip berurutan otomatis 3 dB lebih pelan.
- **Penjarangan otomatis (`thin_cues`):** cue sejenis yang berjarak kurang dari 0,4 detik dihitung satu barisan dan berbunyi sekali di awalnya (deretan node = satu blip; ketukan 0,6 detik tetap terpisah). Di satu momen hanya satu suara utama yang dipakai (chime > claps/swell > tap > pop > blip); sparkle dan whoosh boleh menemani. 03_karya: 85 cue mentah jadi 56, maksimal 2 suara per detik.
- Daftar `SFX` di `render_video.py` hanya untuk yang tidak bisa diketahui helper: chime di poin penting, claps, swell CTA, sparkle logo.
- **Cache adegan:** `render_video.py all` hanya merender adegan yang belum punya `build/sNN.mp4` (laporan "0 chunks" = semua dipakai ulang). Setelah mengubah kode sebuah adegan, hapus `build/sNN.mp4` dan `build/sNN.sfx.json` adegan itu dulu; setelah mengubah helper bersama atau `layout.py`, hapus semua `build/s*`.
- `render_video.py all` mengumpulkan cue tiap adegan (`build/sNN.sfx.json`) lalu menulis `sfx.json`; `assemble.py` mencampurnya (`--no-sfx` untuk melewati). `render_video.py sfx` menulis ulang `sfx.json` tanpa render.
- Efek tidak boleh menutupi narasi: 100 ms paling keras tiap efek tetap 11 sampai 15 dB di bawah median suara narasi (03_karya: 11,1 sampai 15,2 dB). Efek tidak diredam karena pendek dan potongan adegan selalu jatuh di jeda.

## Privasi (blur wajah)
- Yang diblur: orang biasa, yaitu avatar profil, foto unggahan pengguna, dan thumbnail artikel yang memuat orang. Yang **tidak** diblur: karya kreator yang sedang dikreditkan (cover, video musik di Karya), karena justru itu pesannya, dan wajah kartun (maskot, ilustrasi).
- Wilayah blur ditulis per file di `assets_meta.json` (`"blur": [{"box": [x0,y0,x1,y1], "shape": "circle"|"rect", "t": [t0,t1]}]`, koordinat piksel file itu; `t` khusus video). `privacy.py` menerapkannya saat screenshot atau frame rekaman dimuat (pixelate + blur); salinan di asset library tetap asli.
- `python3 privacy.py` mencetak wilayah yang diblur dan **saran** wajah yang belum tertutup dari detektor YuNet (`engine/assets/models/face_detection_yunet_2023mar.onnx`, lisensi MIT). Saran tidak diterapkan otomatis karena detektor juga menangkap wajah kartun; periksa lalu tambahkan yang memang orang sungguhan.

## Cover
Setiap video selesai, `assemble.py` otomatis membuat `"<nama> cover.jpg"` (1080x1920) lewat `render_video.py cover`. Isinya diatur di `COVER` pada `render_video.py`: judul, chip, layar yang ditampilkan, latar, dan pose presenter. Grid profil memotong cover ke 3:4 di tengah (y 240 sampai 1680), jadi logo, judul, chip, ponsel, dan wajah presenter harus ada di situ; teks tetap di area aman. Contoh 03_karya: logo, "Karya dari Sambas" 88 px, chip "musik, film, buku", ponsel lebar halaman Karya, presenter menunjuk.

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
