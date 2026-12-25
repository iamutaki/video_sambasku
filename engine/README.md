# engine

Kode produksi bersama untuk semua episode sejak 12. Episode hanya menulis `videos/NN_slug/work/scripts/render_video.py`
(knob + adegan). Aturan gaya dan produksi: `../SKILL.md`.

## Mulai episode

```bash
python engine/new_episode.py 13_nama_fitur "Judul Video"      # dari content_video/
cd videos/13_nama_fitur                                        # semua perintah di bawah dari sini
```

Bisa juga lewat aplikasi [SambasKu Studio](https://github.com/sambasku/studio): episode baru dari satu clue, bahan (seret atau tempel), naskah, dan langkah produksi di bawah.

Naskah episode ditulis di `narasi.md` folder episode (kerangkanya dibuat `new_episode.py`, aturan di `../skill/narasi.md`). Audio narasi, screenshot, dan rekaman masuk ke `input/`. Peran screenshot per episode di `work/roles.json`.

Tulis dialog bertag di `elevenlabs.txt`. Dari folder episode, jalankan `python3 ../../engine/voicestudio.py narasi.md` untuk menghasilkan `voicestudio.txt` dan tabel giliran di `narasi.md`. Untuk salin manual, ikuti rentang baris dan profil di tabel itu. Opsi `--print` hanya menampilkan teks. Dari akar repo, `python3 engine/check_narasi.py --voice-only videos/*/narasi.md` memeriksa kedua file dan tabel di semua arsip tanpa menerapkan aturan kreatif baru pada naskah lama.

Mulai episode 23, `check_narasi.py` juga mencocokkan isi tiap dialog di `## Naskah` dengan `elevenlabs.txt`. Tag, tanda baca, huruf besar, dan angka yang dieja (`25` dan `dua puluh lima`) dianggap sama; kata yang hilang atau berubah menghasilkan FAIL.

Untuk teks unggahan, isi catatan riset di `narasi.md` dan tulis `caption.txt` sesuai [panduan copywriting](../skill/copywriting.md#7-riset-pasar-caption-dan-tagar). Dari folder episode, jalankan `python3 ../../engine/check_narasi.py --copy --post narasi.md`. Pemeriksaan unggahan aktif otomatis mulai episode 35 atau saat ada `caption.txt` atau bagian riset. Pakai `--post` untuk memeriksa kelengkapan unggahan episode lama juga.

Setelah QA lulus, ikuti [evaluasi produksi](../skill/pelajaran.md#memperbarui-notesmd). Jalankan `python3 engine/check_notes.py` dari akar proyek untuk memeriksa format kotak, rujukan aturan di `SKILL.md`, dan tautan ke setiap retro di `videos/*/narasi.md`. Periksa sendiri bukti pada tiap centang.

## Urutan perintah (dari folder episode)

`P=../../.venv-video/bin/python`, Whisper pakai Python yang punya `openai-whisper` (mis. pyenv 3.12.9).

| Langkah | Perintah |
|---|---|
| Suara VoiceStudio (MCP) | dari `content_video/`: `.venv-video/bin/python engine/vs_generate.py NN [--dry]` -> `input/voicestudio/` (klip per baris + `VoiceStudio_NN_jeda.wav`), `work/voice_main/lawan.wav`, `speakers.json`, `script.txt` (tanpa tighten dan speakers.py) |
| Uji dengar engine TTS | dari `content_video/`: `~/.pyenv/versions/3.12.9/bin/python engine/vs_abtest.py NN` (sekali per engine aktif) -> `input/voicestudio/abtest/index.html` |
| Rapatkan jeda | `$P ../../engine/tighten.py --dry`, lalu tanpa `--dry` |
| Transkripsi | `python ../../engine/transcribe.py` -> `work/asr.json` (angka sudah dieja oleh `asrfix.py`), `asr_whisper.json`, `asr.txt` |
| Tanpa Whisper (sandbox Claude web) | `python ../../engine/asr_estimate.py` sesudah `analyze_audio.py`: `asr.json` perkiraan dari naskah dan jeda; `asr.json` yang sudah ada tidak ditimpa |
| Eja angka di transkrip lama | `python ../../engine/asrfix.py --dry`, lalu tanpa `--dry` |
| Sapuan penanda (sebelum render penuh) | `$P work/scripts/render_video.py marks [STEP] [T0 T1]` |
| Jeda + waktu kata | `$P ../../engine/analyze_audio.py` -> `work/pauses.json` |
| Potongan di ketukan musik | `$P ../../engine/beats.py <lagu>.mp3` -> `work/beats.json` (`off` = kembali ke jeda), sesudah `targets.json` final |
| Dua suara | `$P ../../engine/speakers.py 1:napi 8:napi` -> `speakers.json`, `voice_main.wav`, `voice_lawan.wav` |
| Rekaman layar | `$P ../../engine/vidmap.py input/REKAMAN.mp4` -> `work/vid/`, `vid_map.json`, `frames/vid_map.jpg` |
| Koordinat penanda | `$P ../../engine/locate.py vid@48.6 "Kirim usulan"` (lihat bawah) |
| Privasi | `$P ../../engine/privacy.py` (cek), `$P ../../engine/privacy.py burn` (bakar blur ke input sebelum commit) |
| Stills + audit | `$P work/scripts/render_video.py frames 3.5 12 --guides --marks` |
| Cek tiga detik pertama | `$P work/scripts/render_video.py hook` |
| Audit komposisi | `$P work/scripts/render_video.py frames $($P ../../engine/comp_audit.py times)` lalu `$P ../../engine/comp_audit.py stills`; mp4 akhir: `comp_audit.py "work/Nama.mp4"` |
| Wajah | `$P ../../engine/char4.py faceqa` |
| Render | `$P work/scripts/render_video.py all` |
| Gabung + cover + QA | `$P ../../engine/assemble.py "SambasKu Judul v1.mp4" --music <lagu>.mp3` (nama saja dicari di `asset_library/backsound`, sejak 22; path juga boleh) |
| Caption | `$P ../../engine/capt.py work/script.txt "work/SambasKu Judul v1.mp4" "work/SambasKu Judul v1 captions.mp4"` |
| Koleksi aset | `$P ../../engine/collect_assets.py` |

## Bersihkan episode selesai

`clean_episodes.py` (di `content_video/`, permintaan Tuan 2026-12-24) menghapus hasil build, cache, dan video jadi dari episode yang `metadata.json`-nya `{"status": true}` (true = selesai dan videonya sudah diunggah). Episode baru dibuat dengan `false`; ubah ke `true` sesudah Tuan mengunggah videonya.

```bash
./clean.sh                 # lihat dulu, belum menghapus (sama dengan python3 clean_episodes.py)
./clean.sh --delete        # hapus sungguhan; tambah nomor episode untuk memilih (11 16)
```

- **Dihapus** (di `work/`): `build*/`, `frames/`, `vid/`, `vid2/`, `env.npy`, `words.json`, `locate_cache.json`, dan video jadi (`*.mp4`, tidak ada salinannya di git); juga `__pycache__` dan `.DS_Store`.
- **Disimpan:** semua yang lain, termasuk cover (acuan untuk konten berikutnya; tanpa cover, video jadinya ditahan), `input/`, `assets/`, suara, dan `work/vid_raw/` (screenshot asli sebelum diblur, satu-satunya salinan). File yang di-track git tidak pernah dihapus.
- **Merender lagi episode yang sudah bersih:** langsung `render_video.py`. Yang punya rekaman layar (03 sampai 06, 11, 12, 16) perlu frame rekamannya dulu, kalau tidak berhenti dengan `FileNotFoundError ... work/vid/f00001.jpg`. Dari folder episode:
  - 11, 12, 16, dan episode baru: `$P ../../engine/vidmap.py input/REKAMAN.mp4`. Episode 12 dipakai cek engine, jadi jalankan ini dulu sesudah dibersihkan.
  - 03 sampai 06 memakai frame yang dibesarkan: `mkdir -p work/vid && ffmpeg -i input/REKAMAN.mp4 -vf "fps=30,scale=589:1280" -q:v 3 work/vid/f%05d.jpg`. Ukurannya `589:1280` untuk 03 dan 04 (04 pakai `-q:v 2`), `589:1301` untuk 05 dan 06. Di 06, `buat_pantun.mp4` ke `vid` dan `listing_dan_baca_pantun.mp4` ke `vid2`.

## Isi

| File | Isi |
|---|---|
| `config.py` | path (`input/`, `work/` dari folder kerja; aset, font, geo dari engine), peran screenshot, durasi |
| `kit_base.py`, `kit_motion.py` | kanvas, waktu adegan dari `targets.json`, easing, teks, ponsel 3D |
| `scene_kit.py` | semua helper adegan (sejak 15: `chibi()`, `picwin()`, `pic_pt()`; sejak 16: mood latar `bg4(g,'teal'|'plum'|'maroon')`, grid kanvas `BG_GRID='lines'` / `grid_bg()`, `kwords()` teks hook per kata, `closeup()` L5, `hswap()` judul berganti, ikon `male`/`female`/`pencil`/`link`; sejak 18: UI gambar ulang `finger_at()` jari di titik kanvas, `panel()` kartu kaca pop dengan `fill`/`line` opsional, `ctag()` pil teks berpusat, dipindah dari 16 dan 17; sejak 20: `flame()` api streak, `share_card()` baris tujuan bagikan generik, dipindah dari 17; `hlpic()` sorotan di atas `picwin` yang selalu dipotong ke jendela dan dicek `--marks`, dari 15 dan 20; `loupe` yang menutupi targetnya sendiri dilaporkan `MARK!`); dijalankan di namespace episode (`boot.kit`), default knob di bagian bawah; sejak 34: jam baris dialog `line(i)`, `lt(i, bagian, detik)`, `lw(i, 'kata', detik)` dari `speakers.json`, supaya waktu adegan ikut bergeser saat rekaman asli masuk |
| `card_look.py` | tata letak kartu, pilihan sejak 35 (judul besar rata kiri, latar polos per mood, tokoh di depan lingkaran warna): `card_scene()`, `card_text()`, `card_line()`, `accent()`, `hi()`, `card_cover()`; dimuat setelah `scene_kit` lewat `kit(globals(), 'card_look')`, episode tanpa baris itu tidak berubah; aturan di `skill/visual.md` |
| `card_draw.py` | sejak 36: gambar kecil pendamping gaya kartu, dimuat setelah `card_look`: `face()` dan `nobody()` (avatar), `flat()` kartu polos, `put()`, `hand()`, `badge()`, `cross()`, `bang()`, `phone()` ponsel lebar, serta teks Gufron untuk pratinjau tanpa suara (`SAMBASKU_PREVIEW=1`) |
| `scene_main.py` | transisi, drift, grade, `frame4`, render paralel, cue SFX (`thin_cues`, plafon opsional `SFX_MAX_PM` lewat `cap_cues`; sejak 20 barisan `tick` dihitung satu momen lewat `moments()`), cover, CLI `frames/all/sfx/cover/marks` (sejak 20 `marks` = sapuan penanda tiap 0,1 dtk lewat `mark_visible()`) |
| `boot.py` | `kit(globals(), nama)`: memuat `scene_kit` / `scene_main` ke dalam `render_video.py` |
| `asrfix.py` | eja angka Whisper (`15`, `6 .000`) menjadi kata naskah (`lima belas`, `enam ribu`) dengan waktu dibagi, hanya kalau katanya ada di `script.txt` (sejak 20, dipanggil `transcribe.py`); sejak 22 juga memecah seruan yang ditulis Whisper sebagai satu kata (`Makoliina` -> `MAQOLI INA!`) ke ejaan naskah |
| `locate.py` | koordinat penanda dari OCR: `ui()`, `tap_at()`, mode `check` dan `grid` |
| `glyphs.py` | font berpenjaga: karakter tanpa glyph (simbol, emoji) menghentikan render, plus pindai string sebelum render |
| `char4.py`, `props.py`, `mapl.py`, `layout.py` | karakter, properti ilustrasi (sejak 15 juga laptop, padlock, safe, jar, printer, hand; sejak 16 smartphone; sejak 22 magnifier, paperplane, funnel, bulb `lit=`), peta, area aman |
| `mockui.py` | sejak 22: gambar ulang layar aplikasi (tema gelap forui) sebagai PNG 1080x2347 ukuran screenshot, untuk layar yang belum direkam: `Mock()` lalu `status`, `header`, `field`, `button`, `row`, `divider`, `cover`, `dim`, `sheet`, `save`. Teks persis dari ARB; tulis `->` untuk panah (Poppins tanpa glyph panah). Hasilnya dipakai lewat `roles.json` seperti screenshot biasa, jadi `ui()` OCR tetap jalan; sejak 34: `avatar()`, `switch()`, dan ikon `pen`, `bell`, `chat`, `heart`, `repeat`, `flag`, `userplus`, `usercheck`, `eye`, `pin` |
| `moods.py` | lima ekspresi perasaan (`worried`, `proud`, `sheepish`, `cheeky`, `relieved`) dan data alis per pose `BROWS` (sejak 2026-12-24) |
| `beats.py` | ketukan backsound dan penggeseran potongan; juga `onset()` dan `library()` yang dipakai `assemble.py` |
| `sfx.py`, `assemble.py`, `capt.py`, `qa.py` | suara, gabung akhir, caption, QA |
| `comp_audit.py` | audit komposisi (sejak 16): isi zona konten, bobot presenter, tata letak standar berturut-turut, keluarga warna latar, frame kosong di potongan |
| `apiref.py` | rujukan helper tanpa membaca engine: `apiref.py` (daftar modul), `apiref.py scene_kit` (signature satu modul), `apiref.py say` (cari nama), `apiref.py work/scripts/render_video.py` (helper episode) |
| `sheet.py` | lembar kontak still: `sheet.py [T ...]` menggabungkan `work/frames/f_*.png` jadi `work/frames/sheet.jpg` |
| `templates/render_video.py`, `templates/strategy.md` | kerangka episode untuk `new_episode.py` |
| `content.py` | antrean editorial (sejak 2026-12-25): `audit`, `dashboard`, `init`, `record`, `review`. Panduan di `../skill/content.md` |
| `performance.py` | format dan pemeriksaan `performance.json` (angka per platform, 24 jam, 72 jam, 7 hari), dipakai `content.py` |
| `variants.py` | pratinjau turunan dari `variants.json`: dua potongan tanpa suara, story, poster, carousel ke `work/build_variants/`; `--png` memakai Chrome lokal |
| `templates/dashboard.html`, `templates/card.html` | tampilan dashboard lokal dan kartu turunan |
| `assets/`, `fonts/`, `geo/` | sprite semua karakter, Poppins, kecamatan Sambas (GeoJSON GADM tidak di-track) |

## Penanda akurat (ringkas)

Teks: `ui('vid@T','Label')` / `tap_at(...)` di adegan, tanpa angka. Ikon: `locate.py grid` lalu `locate.py check
--tap x,y`. Di luar ponsel: `mark(...)` setelah `mphone()`. Target terlihat: `view_on(...)`. Bukti:
`frames ... --marks` tanpa `MARK?`/`MARK!`. Detail di `../SKILL.md` bagian "Indikator akurat".

### Kursor ketukan (setelah episode 26)

Untuk screenshot dan rekaman, isi `taps` seperti biasa. `screen4()` menggambar cincin kuning di belakang kursor.
Untuk UI yang digambar langsung di kanvas, panggil `finger_at(im, px, py, g, t)`.
Keduanya memakai `_tap_hand()` dan `_finger_sprite()` di `scene_kit.py`. Titik acuan `FG_TIP` mengikuti ujung telunjuk
saat kursor mengecil dan berputar. Cek still episode 12 pada 6.30, 50.00 dan 54.35 detik untuk posisi kiri, kanan dan bawah.

### Gerak kamera dan panel

Template `new_episode.py` menyalakan `SMOOTH_MOTION=True`. Script lama yang belum punya pengaturan ini
tetap memakai gerak sebelumnya. Uji dari episode yang sudah punya audio dan data kerja dengan
`$P ../../engine/check_motion.py`.

- `screen4()` dan `phone_crop()` mempertahankan pecahan piksel saat menggeser layar dan memetakan penanda.
  `camera_scale()` dipakai bersama oleh kamera dan tanda silang `--marks`.
- Kamera menggabungkan drift dengan zoom terkuat dari `PUNCH` dan `REACT` dalam sekali pengubahan ukuran.
  Jika zoom otomatis akan beririsan dengan `READ` atau `CALM`, hanya zoom otomatis itu yang dilewati.
  Reaksi presenter dan `PUNCH` yang dijadwalkan tetap berjalan.
- `stack` mencapai tengah layar tepat di batas adegan. `vnav(g,t,A,B,'sheet')` menggeser panel dari bawah.
  Tambahkan `sheet_y=` dalam piksel sumber jika masih ada halaman di atas panel. Saat menutup,
  balik A dan B lalu pakai `'unsheet'` dengan `sheet_y` yang sama. Tampilkan penanda di luar ponsel
  setelah transisi selesai agar posisinya mengikuti layar tujuan.

### Akting, morph, dan ketukan (sejak 2026-12-24)

Gunakan `REACTION_MARKS=False` di skrip episode untuk meniadakan simbol di sekitar kepala selama reaksi. Ekspresi dan gerak tubuh tetap berjalan. Bawaan `True` menjaga tampilan episode lama.

Template menyalakan `ACTING=True` dan `CROWD='stadium'`. Bawaan engine tetap `False` dan `'rows'`, jadi episode lama
tidak berubah. Sesudah mengubah `moods.py`, `char4.py`, `morph()`, `crowd()` atau `beats.py`, jalankan dari folder
episode yang sudah punya data kerja: `$P ../../engine/check_acting.py` (sekitar 15 detik).

- `GAZE` (presenter) dan `LGAZE` (lawan bicara) mengarahkan wajah ke objek: `(mulai, selesai, x, y)`, -1 sampai 1 menurut layar.
  Kosong = perilaku lama. Hitungannya di `char4.gaze_at()`, cara pakainya di `../skill/content.md` "Gerak".
- `ACTING`: `duo_mix()` penuh sejak frame 0 kalau `DUO` mulai dari 0, dan `char4.listen()` menggerakkan yang diam.
- `moods.draw()` hanya mengubah isi wajah, tidak pernah siluetnya. `REACT` menerima `(t, jenis, detik)`.
- `morph()` memakai `MORPH[i]`. Blur gerak dimatikan di transisi ini karena membuat tulisan tampak dobel.
- `BEATS` berisi waktu ketukan dan `bt(t)` mencari yang terdekat. Kalau `targets.json` berubah sesudahnya, potongan
  kembali ke jeda dan ada catatan di stderr: jalankan `beats.py` lagi.

### Pemeriksaan aset

Dari folder episode yang sudah punya audio dan `work/targets.json`, jalankan `$P ../../engine/check_assets.py`.
Pemeriksaan mencakup semua chibi HD, dua ukuran properti, perbedaan gembok dan kalender, penonton bawaan,
batas caption saat tepuk tangan, ekspresi Baim dan frame akhir reaksi. Gunakan juga `$P ../../engine/char4.py faceqa`
untuk memeriksa proporsi dan melihat hasilnya di `work/frames/face_qa.png`.

- `chibi()` mencari salinan di `engine/assets/hd` dulu, lalu `asset_library/sprites_hd/<karakter>/chibi/`.
  Lokasi koleksi bisa diatur lewat `SAMBASKU_LIBRARY`. Pose yang tersedia berbeda antar karakter.
- `crowd()` memakai tujuh karakter berbeda secara bawaan. `CROWD_FRONT` dan `CROWD_BACK` khusus episode tetap diutamakan.
  Warna manset tiap karakter ada di `_CUFF`. `claps_at()` menerima warna lewat `sleeve`.
- `prop(im, 'calendar', ...)` memajukan tanda centang dua kali. Gunakan `day=0` sampai `day=27` untuk menahan satu kotak.
  `props.get('calendar', w, day=...)` menghasilkan gambar statis. Indeks ini hanya ilustrasi urutan hari.
- Pada mode HD, `char4.smooth_hd()` menghaluskan garis bertangga Arman saat sprite dimuat.
  Gambar asli dan posisi acuan wajah tetap sama.
- Sprite Ibnul memakai sheet baru sejak 2026-12-24. `ink` di `CHARS` mengatur wajah bergaris tinta, `band` di `JOINTS`
  menggerakkan lengan sebagai lapisan di atas rambut. Mode `SAMBASKU_PIXEL=1` (`assets/px/`) masih berisi Ibnul yang lama.

## Paket skill untuk Claude web

`.venv-video/bin/python web_skill/build.py` (dari `content_video/`) membuat `web_skill/sambasku-video-style.zip`, di bawah 30 MB, untuk diunggah di Claude web. Batas Claude web 200 file, jadi yang ikut hanya karakter di `CAST` (Gufron dan Arman, permintaan Tuan 2026-12-25), 17 naskah terbaru, dan sebagian screenshot; urutan isinya di `PLAN`. Semuanya file yang di-track git. Video, backsound, dan peta GADM tidak ikut. Buat ulang dan unggah lagi setiap kali aturan atau engine berubah. Petunjuk khusus web ada di `web_skill/SKILL.web.md`, uji pasang di `web_skill/scripts/smoke_test.py`.

## Mengubah engine

Yang generik (helper, ikon, efek, suara, perbaikan bug, cek QA) masuk ke sini dulu, bukan ke file episode; episode hanya
berisi isi khusus video itu atau permintaan khusus Tuan untuk video itu. Ikon selalu vektor di `scene_kit.py`, tidak
pernah karakter Unicode (Poppins tidak punya glyph-nya). Perubahan di sini berlaku untuk semua episode sejak 12. Setelah mengubah, bandingkan still `videos/12_layanan_publik`
sebelum dan sesudah (`render_video.py frames ...`): harus sama kecuali memang perubahan yang dimaksud.
