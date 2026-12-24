# Caption, musik, dan SFX

Rujukan dari `SKILL.md` (inti). Kapan dibaca: Saat mengatur caption, backsound, efek suara narasi, dan SFX.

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

### Potongan di ketukan musik (sejak 2026-12-24)
Dari folder episode, sesudah `targets.json` final dan sebelum menulis adegan: `python ../../engine/beats.py <lagu>.mp3`.
- Yang digeser potongannya, paling jauh 0,12 dtk dan hanya di dalam jeda yang sama. Suara tidak pernah digeser dan tidak ada kata yang terpotong. Awal lagu juga dimajukan paling banyak dua ketukan supaya lebih banyak potongan yang pas.
- Hasilnya `work/beats.json`; adegan memakainya otomatis lewat `BND`. Untuk pop besar pakai `bt(t)`, yang mengembalikan ketukan terdekat dalam 0,12 dtk, atau `t` itu sendiri kalau tidak ada.
- Rakit dengan lagu yang sama. `assemble.py` memberi peringatan kalau `--music` berbeda dari `beats.json`.
- Tidak semua potongan akan kena, dan itu wajar. Lagu tanpa ketukan jelas ditolak dan potongannya tetap di jeda. `beats.py off` mengembalikan semuanya.
- `targets.json` berubah sesudahnya: jalankan lagi.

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
