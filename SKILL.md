---
name: sambasku-video-style
description: Panduan gaya video promo SambasKu portrait 1080x1920 untuk TikTok, Reels, dan Shorts (area aman, presenter pixel-art sebagai pemanis, mockup screenshot lebar, backsound musik, sound effect, caption karaoke, koleksi aset). Pakai saat membuat atau merevisi video SambasKu dari narasi + screenshot aplikasi.
---

# Panduan Gaya Video SambasKu (v5)

Format: **portrait 1080x1920, 30 fps**, untuk TikTok, Instagram Reels, dan YouTube Shorts sekaligus. Token mesin-baca ada di `style_tokens.json`; angka tata letak ada di `scripts/layout.py` pada skill `sambasku-presenter-video`. Video SambasKu berorientasi screenshot: yang harus terbaca adalah layar aplikasi, bukan presenter.

## Alur kerja singkat
0. **Narasi:** sebelum menulis naskah dan generate voice, pelajari riwayat di `narasi/` (satu Markdown per episode: naskah, waktu per kalimat, struktur, pola, istilah Sambas, catatan). Tulis naskah baru di `narasi/<episode>.md`, dan setelah video jadi lengkapi waktu, audio, video, dan statusnya (lihat `narasi/README.md`).
1. Koleksi aset yang diberikan (lihat "Koleksi aset"), tulis wilayah blur wajah di `assets_meta.json`, cek dengan `privacy.py` (lihat "Privasi").
2. Transkripsi narasi dengan Whisper (`transcribe.py`, lihat "Caption karaoke"); baca `asr.txt` untuk tahu apa yang diucapkan.
3. Cari jeda narasi (`analyze_audio.py`), rencanakan adegan, tulis `targets.json`.
4. Tulis adegan di `render_video.py` (plus `COVER` dan cue SFX khusus), cek stills dengan `render_video.py frames ... --guides` sampai audit bersih.
5. Render (`render_video.py all`, paralel per potongan 2 detik), lalu `assemble.py "Nama.mp4" --music <lagu>`: narasi + backsound + SFX, normalisasi -14 LUFS, **cover**, dan **QA** otomatis.
6. Caption: `capt.py script.txt "Nama.mp4" "Nama captions.mp4"` (audio ikut tersalin, QA otomatis).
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
- Seruan ditulis dengan huruf kapital di naskah supaya pengisi suara atau TTS membacanya dengan penekanan, dan diberi baris sendiri atau jeda sebelum dan sesudahnya.
- **Hemat seruan:** `INAMA SYUDUDU!` (dan `ASKOLI`/`MAKOLI` bila dipakai) hanya untuk poin yang benar-benar penting, yaitu titik balik before/after. Episode tutorial langkah demi langkah boleh tanpa seruan itu (acuan: `narasi/05_tambah_kata.md`).
- Seruan adalah tanda baca emosi, bukan informasi: jangan menumpuk dua seruan berdekatan, dan jangan menaruhnya di tengah kalimat yang berisi fakta.
- Di video, momen seruan diberi visual dan suara: `KEPROK ATUH!` dengan chip besar + tepuk tangan, `INAMA SYUDUDU!` dengan jeda dan chime sebelum reveal, `BETUL APA BETUL?` dengan gelembung "?", seruan informasi menarik dengan sparkle.
- Struktur, tempo, dan pola lain mengikuti `narasi/README.md` dan episode sebelumnya.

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

## Retensi (wajib, mulai episode 06)
Tujuannya: penonton tidak scroll di 3 detik pertama dan tidak bosan di adegan screenshot yang panjang. Helper ada di `render_video.py` (salin `work/scripts` dari `05_tambah_kata`, contoh pemakaian ada di adegan 05).
- **Hook visual di frame pertama:** detik 0 sampai 3 menampilkan visual yang paling bikin penasaran atau lucu, selaras dengan kalimat hook (bukan logo + peta). Logo boleh muncul belakangan.
- **Open loop:** `teaser(im,txt,g,t0,t1)` menampilkan chip kecil "bonus ... di akhir" (kiri bawah area konten) di awal video, menunjuk ke bagian bonus yang memang ada di akhir.
- **Perubahan visual tiap 2 sampai 3 detik:** adegan screenshot tidak boleh diam lebih dari sekitar 3 detik. Gerakkan kamera di dalam layar dengan `vk(g,[(t,(cx,top,zoom)),...])` (zoom ke elemen yang sedang disebut, lalu geser ke elemen berikutnya; zoom 1,1 sampai 1,5), dan beri `wide(...,taps=[...])` supaya ponsel memantul kecil saat ketuk.
- **Jari, bukan sekadar lingkaran:** `screen4` menggambar jari yang masuk 0,55 dtk sebelum ketukan, menekan, lalu keluar (`FINGER=True`). Cukup isi daftar `taps` seperti biasa.
- **Lelucon punya bunyi dan reaksi:** di kata punchline, tambahkan SFX lelucon (`scratch`, `crickets`, `kaching`, `boing`, `flutter`, lihat `sfx.py`) dan reaksi presenter `laugh` atau `confused` di `REACT`. Untuk kalimat lucu di adegan PIP, presenter keluar dari lingkaran lewat `POPOUT=[(t0,t1)]`.
- Satu lelucon = satu bunyi lelucon. Bunyi lelucon menang atas bunyi lain di momen yang sama (`SFX_RANK` 7).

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
- **Sprite HD (default mulai episode 05):** presenter dan chibi memakai `asset_library/sprites_hd/`, yaitu sprite yang di-upscale 4x dengan Upscayl (model `digital-art-4x`). Per video salin `sprites_hd/{presenter,head,chibi}/*.png` ke `work/assets/hd/`. Sprite HD dikecilkan ke ukuran layar, jadi tepinya tajam dan tidak buram. Sprite baru atau potongan ulang wajib lewat `sprites_hd/bleed.py` dulu sebelum di-upscale. Tanpa langkah itu, latar krem character sheet muncul sebagai halo putih di sisi dan celah rambut. Nama dan proporsi file HD harus sama dengan sprite aslinya, karena posisi mata, mulut, dan sendi diukur dari sprite asli.
- **Reaksi lelucon (mulai episode 06):** `laugh` (mata ^^, tertawa, dua lompatan kecil, punch-in 4 persen) untuk punchline, `confused` (tanda "?" muncul di sekitar kepala, kepala bergoyang pelan) untuk momen bengong/bingung. Keduanya lewat `REACT`, seperti reaksi seruan.
- **Reaksi seruan (mulai episode 05):** setiap seruan Sambas mendapat reaksi presenter di waktu `bigchip`-nya, lewat daftar `REACT` di `render_video.py`. `sparkle` untuk MAKOLI INI / ASKOLI MAKOLI INA INA NYA (bintang di mata dan sekitar kepala, lompat kecil). `shock` untuk INAMA SYUDUDU (mata O_O, mulut O, tanda "!", tetes keringat, sentak dan guncang; tetap terlihat di lingkaran PIP). `jump` untuk KEPROK ATUH (mata ^^, tawa, konfeti, lompat maksimal 80 px supaya potongan bawah bust tidak terlihat). Setiap reaksi juga diberi punch-in kamera, tapi yang di-zoom hanya adegannya, bukan presenter, supaya sprite tidak buram.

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
- Lagu di folder backsound adalah karya orang lain (versi karaoke dari YouTube). Status izinnya dicatat di `asset_library/backsound/catalog.json` (`status`: `belum` atau `izin`, plus sumber dan pengunggah). Selama statusnya bukan `izin`, `assemble.py` memberi peringatan: TikTok, Reels, dan Shorts bisa membisukan video karena Content ID. Sebelum publikasi, dapatkan izin atau pakai lagu yang aman, dan cantumkan kredit lagu di caption postingan. File mp3-nya tidak di-track git.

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
- **Cue otomatis dari helper:** `ychip`/`card` mendaftarkan pop, `label`/`wnode`/`qbubble` blip, `burst` sparkle, ketukan layar tap, dan setiap potongan adegan whoosh, dengan waktu `t0` animasinya. Jadi kalau waktu adegan digeser, suaranya ikut bergeser sendiri. Pergantian chip berurutan otomatis 3 dB lebih pelan.
- **Penjarangan otomatis (`thin_cues`):** cue sejenis yang berjarak kurang dari 0,4 detik dihitung satu barisan dan berbunyi sekali di awalnya (deretan node = satu blip; ketukan 0,6 detik tetap terpisah). Di satu momen hanya satu suara utama yang dipakai (chime > claps/swell > tap > pop > blip); sparkle dan whoosh boleh menemani. 03_karya: 85 cue mentah jadi 56, maksimal 2 suara per detik.
- Daftar `SFX` di `render_video.py` hanya untuk yang tidak bisa diketahui helper: chime di poin penting, claps, swell CTA, sparkle logo.
- `render_video.py all` mengumpulkan cue tiap adegan (`build/sNN.sfx.json`) lalu menulis `sfx.json`; `assemble.py` mencampurnya (`--no-sfx` untuk melewati). `render_video.py sfx` menulis ulang `sfx.json` tanpa render.
- Efek tidak boleh menutupi narasi: 100 ms paling keras tiap efek tetap 11 sampai 15 dB di bawah median suara narasi (03_karya: 11,1 sampai 15,2 dB). Efek tidak diredam karena pendek dan potongan adegan selalu jatuh di jeda.

## Privasi (blur wajah)
- Yang diblur: orang biasa, yaitu avatar profil, foto unggahan pengguna, dan thumbnail artikel yang memuat orang. Yang **tidak** diblur: karya kreator yang sedang dikreditkan (cover, video musik di Karya), karena justru itu pesannya, dan wajah kartun (maskot, ilustrasi).
- Wilayah blur ditulis per file di `assets_meta.json` (`"blur": [{"box": [x0,y0,x1,y1], "shape": "circle"|"rect", "t": [t0,t1]}]`, koordinat piksel file itu; `t` khusus video). `privacy.py` menerapkannya saat screenshot atau frame rekaman dimuat (pixelate + blur); salinan di asset library tetap asli.
- `python3 privacy.py` mencetak wilayah yang diblur dan **saran** wajah yang belum tertutup dari detektor YuNet (`assets/models/face_detection_yunet_2023mar.onnx`, lisensi MIT). Saran tidak diterapkan otomatis karena detektor juga menangkap wajah kartun; periksa lalu tambahkan yang memang orang sungguhan.

## Cover
Setiap video selesai, `assemble.py` otomatis membuat `"<nama> cover.jpg"` (1080x1920) lewat `render_video.py cover`. Isinya diatur di `COVER` pada `render_video.py`: judul, chip, layar yang ditampilkan, latar, dan pose presenter. Grid profil memotong cover ke 3:4 di tengah (y 240 sampai 1680), jadi logo, judul, chip, ponsel, dan wajah presenter harus ada di situ; teks tetap di area aman. Contoh 03_karya: logo, "Karya dari Sambas" 88 px, chip "musik, film, buku", ponsel lebar halaman Karya, presenter menunjuk.

## QA otomatis
`qa.py` jalan otomatis setelah `assemble.py` dan `capt.py`. Yang dicek: 1080x1920 30 fps, ada stream audio, durasi sama dengan narasi, loudness -14 LUFS (toleransi 1), true peak maksimal -1 dBTP, terdengar sejak detik pertama, tidak ada sunyi lebih dari 1 detik, dan tidak ada frame hitam. Hasilnya `PASS`/`WARN`/`FAIL` plus lembar kontak satu frame per adegan di `frames/qa_<nama>.jpg`. Video belum boleh diserahkan selama ada `FAIL` (pengecekan ini lahir dari bug caption tanpa suara di v1 sampai v4).

## Render dan encode
- Render paralel: tiap adegan dipotong per 2 detik dan dikerjakan `jumlah core - 2` proses (`SAMBASKU_JOBS` untuk mengubah), lalu potongan disambung per adegan. Bisa dilanjutkan kalau terhenti.
- Per potongan: libx264 crf 19. Akhir: crf 18 preset medium, AAC 192k. Audio dinormalisasi ke **-14 LUFS** dengan limiter true peak **-1 dBTP** (target normalisasi TikTok, Reels, dan Shorts). Tidak ada batas ukuran file.

## Git
Repo `content_video` tidak men-track video (supaya tidak butuh Git LFS): semua `*.mp4`/`*.mov`, folder `work/build*`, `work/frames`, `work/vid`, data peta GADM, dan mp3 backsound ada di `.gitignore`. Script, `SKILL.md`, token, input gambar, narasi, katalog, SFX, dan cover tetap di-track. Backup video dilakukan terpisah.

## Kosakata adegan
Judul + logo, daftar kebutuhan + chibi laptop, zoom peta dengan chip bergantian, pin + rute jalan chibi, reveal produk sunset + ponsel 3D, jaringan avatar dan node, ponsel "satu aplikasi", kartu peluang UMKM, tangga kemajuan + chibi lari, jaringan di atas peta, kalimat dedikasi, tagline + CTA.

## Koleksi aset
Setiap kali membuat video, gambar dan video yang diberikan layak dikoleksi supaya bisa dipakai lagi suatu hari nanti kalau memang layak ditampilkan.
- Tulis `assets_meta.json` di folder input: deskripsi singkat dan jujur tiap aset, tag, timestamp untuk rekaman layar, dan catatan (misalnya ada wajah orang sungguhan, atau bagian yang harus dipotong).
- Jalankan `collect_assets.py`. Gambar dan video disalin ke `content_video/asset_library/images` dan `videos`, aset kembar dilewati berdasarkan hash, lalu `catalog.json` dan `catalog.md` diperbarui.
- Audio narasi dan file yang sudah ada di `asset_library` (logo, sprite, contoh_input) tidak dikoleksi.
- Sebelum minta screenshot baru, cek dulu `asset_library/catalog.md`.
