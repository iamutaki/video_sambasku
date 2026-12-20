# Presenter 3D (Blender lokal)

Tujuan: presenter SambasKu versi 3D gaya mainan/chibi, dirender lokal di Blender,
menggantikan sprite 2D di episode baru. Video 03 dan 04 tidak dirender ulang.

Keputusan (2026-12-20): Tuan memilih Blender lokal setelah simulasi biaya
token (~250-350 rb untuk seluruh tahap). Kerjakan di sesi baru, bertahap, dengan
titik persetujuan di tiap tahap.

## Status

| Tahap | Isi | Status |
|---|---|---|
| 1 | Pasang Blender + uji render headless | selesai |
| 2 | Model dasar: kepala, rambut panjang, badan, kaos hitam, warna dari palet sprite | selesai |
| 3 | Wajah: mata, alis, kedip, 4 bentuk mulut (shape key) | berikutnya |
| 4 | Rig + pose: menunjuk, terbuka, berpikir, lipat tangan, angguk, gerak lengan dari narasi | |
| 5 | Integrasi pipeline: render RGBA per frame, gabung ke adegan, lingkaran PIP | |
| 6 | Animasi eye-catching: lompat (KEPROK ATUH), kaget (INAMA SYUDUDU), mata berbinar (MAKOLI), punch-in kamera | |
| 7 | Klip uji berdampingan + revisi, lalu jadi default + salin ke skill plugin | |

Titik persetujuan: setelah tahap 3 (kepala + wajah). Kalau hasil tidak
memuaskan, berhenti di sana dan pakai jalur 2D (pixel art rapi + animasi naik level).

## Hasil tahap 1

- Blender 5.3.1 via `brew install --cask blender`, CLI `blender` di `/opt/homebrew/bin`.
- Render headless: `blender -b --python script.py`.
- Engine `BLENDER_EEVEE`, `film_transparent=True`, PNG RGBA: alpha benar (0..255).
- Kecepatan stabil 0,47 dtk/frame di 1080x920 (M3 Pro, Metal). Frame pertama
  lebih lambat karena kompilasi shader. Video 75 dtk = 2250 frame, sekitar 18 menit
  satu proses; percepat dengan render paralel per rentang frame atau 15 fps
  untuk presenter (pola "animasi on twos" yang sudah dipakai mulut).

## Hasil tahap 2

- Jalankan dari root `content_video`: `blender -b --python presenter3d/preview.py`.
  Hasil di `presenter3d/out/` (di-ignore, bisa dibuat ulang): `stage2_sheet.png`
  (depan, 3/4, samping, belakang + sprite acuan) dan PNG RGBA per sudut.
- Struktur script:
  - `palette.py`: warna dari `grid.json`, pasangan terang/bayangan.
  - `materials.py`: toon 2 nada (Diffuse, Shader to RGB, ColorRamp konstan,
    Emission) + outline inverted hull (Solidify normal terbalik + backface culling).
  - `build_model.py`: `build()` mengosongkan scene lalu membangun semua objek.
  - `preview.py`: lampu, kamera ortho, render, lembar pratinjau, cek alpha.
- Objek: `P_Head` (+ leher, telinga), `P_Eyes_Temp`, `P_Goatee`, `P_Hair_Cap`,
  `P_Hair_Strands` (28 helai bezier digabung jadi 1 mesh, slot 0 cokelat tua,
  slot 1 karamel), `P_Torso_Tee` (+ lengan kaos), `P_Arm_L/R`, `P_Hand_L/R`,
  `P_Legs`, `P_Shoe_L/R`. Skala 1 unit = 1 tinggi kepala, kaki di z=0, wajah ke -Y,
  lengan A-pose 28 derajat.
- Color management `Standard` supaya warna keluar persis palet. Lampu matahari
  tanpa bayangan jatuh (bayangan EEVEE bikin bintik di ambang toon).
- Waktu: build + 4 render 540x920 sekitar 2,5 dtk (render pertama ~1 dtk karena
  shader, berikutnya ~0,25 dtk). Piksel identik antar-run (hash PNG beda karena metadata).
- Catatan tahap 3: `P_Eyes_Temp` dibuang dan diganti mata/alis/mulut sungguhan;
  pakai `head_front_y(z)` untuk menempel fitur di permukaan wajah. Wajah sekarang
  polos dan agak lebar, jadi alis + mata besar dengan sorot putih (acuan
  `head_smile.png`) yang paling menentukan kemiripan. Poni/helai depan dekat belah
  tengah bisa ditambah supaya garis rambut tidak terlalu rata.

## Acuan karakter

- Sumber gambar: `04_verifikasi/work/assets/` (sprite asli) dan `assets/px/`
  (pixel art rapi, palet 32 warna di `assets/px/grid.json`).
- Ciri wajib: rambut panjang cokelat gelap dengan highlight karamel, belah
  tengah; kulit hangat; mata besar cokelat dengan sorot putih; kaos hitam;
  celana abu gelap, sepatu putih (chibi).
- Posisi di layar tetap sesuai aturan safe zone: presenter pemanis di paling
  bawah, lingkaran PIP saat adegan screenshot (`layout.py`, `char4.py`).

## Cara hemat token

- Mulai di sesi baru, baca file ini dulu.
- Satu lembar pratinjau per putaran (gabungkan sudut/pose jadi satu PNG).
- Model dibangun dari script Python Blender yang disimpan di `presenter3d/`,
  bukan file .blend yang diedit manual, supaya bisa diulang dan ditinjau.

## Alternatif yang tersedia

Mode pixel art rapi 2D sudah jadi (belum default): `SAMBASKU_PIXEL=1`,
`04_verifikasi/work/scripts/sprite_refine.py` + `char4.py`. Pratinjau di
`04_verifikasi/work/frames/pixel_preview/`.
