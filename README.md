# SambasKu Content Video

Repo produksi video promo **SambasKu**, Rumah Digital Bahasa dan Budaya Sambas.

Hasilnya video portrait **1080x1920, 30 fps** untuk TikTok, Instagram Reels, dan YouTube Shorts. Yang harus terbaca di layar adalah aplikasi, bukan presenter. Karakter kartun menemani narasi, menunjuk layar, dan bereaksi.

Repo ini git sendiri, cabang `main`. Video jadi (`*.mp4`) tidak di-track.

## Karakter

Nama karakter tetap. Peran per episode bisa berganti: **presenter** (membawakan narasi) atau **lawan bicara** (suara kedua).

![Delapan karakter SambasKu: Ibnul, Gufron, Baim, Napi, Santri, Arman, Enggar, Rino](asset_library/preview/karakter.png)

Jenis kelamin tiap karakter ada di [asset_library/characters.json](asset_library/characters.json). Sekarang kedelapannya pria.

| Foto | Karakter | Jenis kelamin | Sosok | Watak suara |
|---|---|---|---|---|
| <img src="asset_library/sprites/ibnul/bust/bust_point.png" width="72" alt="Ibnul"> | **Ibnul** | pria | anak muda, rambut cokelat panjang, kaus gelap | bahasa Indonesia santai; presenter bawaan narasi satu orang |
| <img src="asset_library/sprites/gufron/bust/bust_point.png" width="72" alt="Gufron"> | **Gufron** | pria | tetua Melayu berpeci hitam, baju koko hitam | hangat, menggebu; presenter bawaan narasi dua orang; satu-satunya yang berseru `DEMNNNN BRO!!!!` |
| <img src="asset_library/sprites/baim/bust/bust_point.png" width="72" alt="Baim"> | **Baim** | pria | anak muda berpeci, kemeja hijau zaitun | jenaka |
| <img src="asset_library/sprites/napi/bust/bust_point.png" width="72" alt="Napi"> | **Napi** | pria | anak muda, hoodie krem | semangat |
| <img src="asset_library/sprites/santri/bust/bust_point.png" width="72" alt="Santri"> | **Santri** | pria | anak muda berpeci, baju Melayu toska | polos, sopan |
| <img src="asset_library/sprites/arman/bust/bust_point.png" width="72" alt="Arman"> | **Arman** | pria | anak muda pixel art, kacamata di kepala, caping | santai, sedikit sok tahu |
| <img src="asset_library/sprites/enggar/bust/bust_point.png" width="72" alt="Enggar"> | **Enggar** | pria | anak muda, baju Melayu hitam, kain songket | kalem, sopan |
| <img src="asset_library/sprites/rino/bust/bust_point.png" width="72" alt="Rino"> | **Rino** | pria | anak muda berkacamata hitam, kaus hitam | programmer muda, cepat panik lalu cepat semangat |

Bawaan peran:

- narasi satu orang: **Ibnul** presenter
- narasi dua orang: **Gufron** presenter, **Ibnul** lawan bicara

Tuan bisa menukar pemeran per episode. Detail pose, suara, dan sprite ada di [skill/karakter.md](skill/karakter.md).

## Fungsional

Alur satu episode:

1. Pilih sudut dan isi `strategy.md`.
2. Tulis naskah di `narasi.md`, lalu periksa dengan `engine/check_narasi.py`.
3. Siapkan suara (ElevenLabs atau VoiceStudio), screenshot, dan rekaman layar di `input/`.
4. Susun adegan di `work/scripts/render_video.py`.
5. Render, gabung audio, pasang caption karaoke, lalu QA.
6. Serahkan video dan cover. Keputusan tayang dari Tuan.

Yang dikerjakan engine:

- presenter bergerak: mulut ikut suara, kedip, ganti pose, reaksi lelucon dan seruan
- mockup ponsel dari screenshot atau rekaman layar, plus penanda ketukan
- layar aplikasi yang digambar ulang kalau rekaman belum ada (`mockui.py`)
- backsound, sound effect, normalisasi -14 LUFS
- caption karaoke
- cover
- QA otomatis: ukuran, durasi, loudness, sunyi, frame hitam, anti-diam
- blur wajah orang biasa di screenshot
- dashboard antrean episode dan angka performa unggahan

Yang tetap dari Tuan: generate suara ElevenLabs, rekaman layar, screenshot aplikasi, dan keputusan posting.

## Struktur folder

| Path | Isi |
|---|---|
| `SKILL.md` | inti panduan produksi |
| `skill/` | naskah, karakter, visual, audio, retensi, fakta aplikasi |
| `engine/` | kode render bersama semua episode |
| `videos/NN_slug/` | satu folder per episode |
| `videos/README.md` | daftar episode, durasi, status |
| `asset_library/` | sprite, logo, font, backsound, SFX, koleksi aset |
| `web_skill/` | paket skill untuk Claude web |
| `notes.md` | riwayat perbaikan lintas episode |
| `AGENTS.md` | aturan kerja agent di repo ini |

Isi folder episode:

| File | Isi |
|---|---|
| `narasi.md` | naskah, tabel giliran, catatan produksi |
| `elevenlabs.txt` | dialog bertag untuk ElevenLabs |
| `voicestudio.txt` | teks bersih untuk VoiceStudio |
| `caption.txt` | teks unggahan siap salin |
| `requirement.md` | layar yang harus direkam Tuan |
| `strategy.md` | penonton, tujuan, hipotesis |
| `input/` | audio, screenshot, rekaman |
| `work/` | hasil kerja, skrip adegan, cover |

## Mulai

Python produksi: `.venv-video/bin/python`. Perintah engine dijalankan dari folder episode, kecuali yang disebut dari akar repo.

Buat episode baru dari akar repo:

```bash
python engine/new_episode.py 37_nama_fitur "Judul Video"
```

Periksa naskah:

```bash
python3 engine/check_narasi.py videos/37_nama_fitur/narasi.md
```

Lihat antrean episode:

```bash
python3 engine/content.py dashboard
```

Urutan render lengkap ada di [engine/README.md](engine/README.md). Panduan gaya ada di [SKILL.md](SKILL.md).

## Episode selesai

`videos/NN_slug/metadata.json` berisi `{"status": true}` kalau video sudah diunggah. Setelah itu:

```bash
./clean.sh              # lihat dulu, belum menghapus
./clean.sh --delete     # hapus build, cache, dan video jadi
```

Cover tetap disimpan.

## Yang tidak masuk git

- file video
- hasil render sementara (`work/build`, `work/frames`)
- peta GADM (`*.geojson`)
- mp3 backsound
- `dashboard.html` dan angka performa (repo ini publik)
