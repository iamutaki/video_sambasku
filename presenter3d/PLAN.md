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
| 3 | Wajah: mata, alis, kedip, 4 bentuk mulut (shape key) | selesai, disetujui |
| 4 | Rig + pose: menunjuk, terbuka, berpikir, lipat tangan, angguk, gerak lengan dari narasi | selesai |
| 5 | Integrasi pipeline: render RGBA per frame, gabung ke adegan, lingkaran PIP | berikutnya |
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
  (depan, 3/4, samping, belakang + potongan character sheet) dan PNG RGBA per sudut.
- Acuan utama (revisi atas permintaan Tuan): `presenter3d/ref/character_sheet.png`
  (salinan `asset_library/contoh_input/character_sheet.png`). Warna di `palette.py`
  disampel dari sheet ini.
- Struktur script:
  - `palette.py`: warna dari character sheet, pasangan terang/bayangan.
  - `materials.py`: toon 2 nada (Diffuse, Shader to RGB, ColorRamp konstan,
    Emission) + outline inverted hull (Solidify normal terbalik + backface culling).
  - `build_model.py`: `build()` mengosongkan scene lalu membangun semua objek.
  - `preview.py`: lampu, kamera ortho, render, lembar pratinjau, cek alpha.
- Objek: `P_Head` (+ leher), `P_Face` (lihat tahap 3), `P_Hair_Cap`, `P_Hair_Strands` (36 helai bezier menempel
  kepala, jatuh sampai dada, 1 mesh: slot 0 cokelat tua, slot 1 karamel ~22%),
  `P_Torso_Tee` (+ lengan kaos), `P_Arm_L/R`, `P_Hand_L/R`, `P_Legs` (celana arang
  longgar), `P_Shoe_L/R` (sneaker hitam, sol + toe cap krem, tali putih).
  Skala 1 unit = 1 tinggi kepala, kaki di z=0, wajah ke -Y, lengan A-pose 24 derajat.
- Color management `Standard` supaya warna keluar persis palet. Lampu matahari
  tanpa bayangan jatuh (bayangan EEVEE bikin bintik di ambang toon).
- Waktu: build + 4 render 540x920 sekitar 2,5 dtk (render pertama ~1 dtk karena
  shader, berikutnya ~0,25 dtk). Piksel identik antar-run (hash PNG beda karena metadata).
- Fitur wajah ditempel ke permukaan kepala lewat `on_face(x, z, lift)` /
  `head_surface_y(x, z)`.

## Hasil tahap 3

- `face.py`: satu objek `P_Face` (mata, kelopak, alis, hidung, mulut, gigi, lidah,
  goatee) dari satu fungsi parametrik dengan topologi tetap, jadi tiap variasi jadi
  shape key. Bagian yang tak tampak (iris saat kedip, rongga mulut saat tutup)
  dibenamkan ke dalam kepala, bukan dihapus.
- Shape key (0..1, bisa dicampur): `Blink`, `Eyes_Happy` (^^), `Eyes_Wide`,
  `Brow_Up`, `Brow_Frown`, `Mouth_Small`, `Mouth_Mid`, `Mouth_Wide`, `Mouth_O`.
  Basis = mata terbuka + senyum tertutup. Tingkat mulut sama dengan pipeline 2D
  (`char4.py`: closed < 0,12, small < 0,35, mid < 0,7, wide), goatee ikut turun
  saat mulut terbuka. Helper `set_expression(obj, **nilai)`.
- `preview_face.py`: lembar 8 ekspresi + deretan kepala sheet acuan
  (`out/stage3_faces.png`, ~4 dtk).
- `anim_test.py`: klip uji 3 dtk 15 fps (bicara, kedip, tertawa, kaget),
  `out/stage3_anim.mp4`, ~9 dtk termasuk build.
- Catatan: mata masih bulat sederhana (belum almond berkelopak seperti
  sheet); `Brow_Frown` simetris, pose berpikir mungkin butuh alis asimetris per sisi.

## Hasil tahap 4

- Objek baru/berubah: `P_Arm_L/R` = tabung bersegmen (bisa ditekuk), `P_Sleeve_L/R`
  (lengan kaos, ikut lengan atas), `P_Hand_L/R` (`hands.py`: mitten + jempol +
  telunjuk, shape key `Hand_Point`, `Hand_Open`), `P_Rig` (armature). `build()`
  sekarang ikut membangun rig.
- `rig.py`:
  - Tulang: root > hips > spine > neck > head; spine > upper_arm > forearm > hand
    (.L = +X, .R = -X).
  - Bobot kulit procedural: rambut membaur kepala ke badan menurut tinggi, siku
    membaur halus, leher membaur ke tulang leher.
  - Pose = target pergelangan + kutub siku (IK dua tulang analitis), arah tangan +
    putaran telapak, shape key tangan, ekspresi wajah, sudut angguk.
    `POSES`: idle, point, open, think, arms, nod (sisi tangan mengikuti sheet:
    menunjuk = tangan kanan karakter, terbuka dan berpikir = tangan kiri).
  - `apply_pose(objs, nama, gest, prev, t)`: transisi halus dari pose sebelumnya.
  - `gesture(nama, u, g, aksen, amplop)` = port `char4.gesture` (a1, a2, lift,
    nod, tilt), jadi tahap 5 tinggal memberi aksen dan amplop dari `char4._envs`
    narasi asli.
- `preview_pose.py`: lembar 6 pose x (depan, 3/4) + potongan pose sheet
  (`out/stage4_poses.png`, ~6,5 dtk).
- `anim_pose_test.py`: klip 8 dtk 15 fps (`out/stage4_anim.mp4`, ~30 dtk): pose
  berganti dengan blend 0,3 dtk + kedip saat ganti, gesture lengan dan angguk dari
  amplop sintetis, lip-flap 4 tingkat.
- Catatan tahap 5: lip-flap di atas ekspresi pose ditulis manual di klip uji
  (mulut dari amplop menimpa mulut pose); pindahkan ke satu fungsi bersama.
  Lipat tangan berada di perut (lengan chibi pendek, tidak sampai dada seperti
  sheet). Belum ada tulang kaki (cukup untuk presenter bust; pose jalan/lari
  chibi butuh kaki).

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
