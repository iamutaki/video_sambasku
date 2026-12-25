# asset_library

- `characters.json`     jenis kelamin tiap karakter (`pria` atau `wanita`). Harus sama dengan kolom di `../skill/karakter.md`.
- `sprites/<karakter>/`  satu folder per karakter (lihat `../SKILL.md` bagian "Karakter (pemeran)"):
  - `ibnul/`   Ibnul: `bust/` 4 pose (point, arms, open, think), `head/` kepala senyum dan tertawa, `chibi/` walk, run, cheer, laptop (setengah badan, dari `cut_laptop.py`), sheet asli di `sheet/` (sama dengan `contoh_input/character_sheet.png`, sejak 2026-12-24), potongan mentah dan letaknya di sheet di `raw/`. Latar transparan sampai ke celah rambut; dicerminkan untuk arah kedua.
  - `santri/`, `arman/`  Santri (berpeci, baju Melayu toska) dan Arman (pixel art, kacamata hitam, caping): `bust/`, `head/`, `chibi/`, sheet asli di `sheet/`, potongan mentah di `raw/`.
  - `enggar/`  Enggar (baju Melayu hitam, songket bersabuk perak): `bust/`, `head/`, `chibi/`, sheet asli di `sheet/`, potongan mentah di `raw/`.
  - `rino/`  Rino (kacamata hitam, kaus hitam, kalung rantai): `bust/`, `head/`, `chibi/`, sheet asli di `sheet/`, potongan mentah di `raw/`.
  - `baim/`, `napi/`  Baim (berpeci, kemeja hijau) dan Napi (hoodie krem): `bust/`, `head/`, `chibi/` (tanpa laptop), sheet asli di `sheet/`, potongan mentah di `raw/`.
  - `gufron/`  Gufron (tetua berpeci): `bust/`, `head/`, `chibi/`, sheet asli di `sheet/`, potongan mentah di `raw/`, pembersih tepi `defringe.py`.
- `sprites/cut_sheet.py`  pemotong sheet karakter baru (lihat SKILL.md).
- `sprites_hd/<karakter>/`  versi HD (Upscayl 4x) dengan susunan yang sama; `bleed.py` menyiapkan potongan untuk Upscayl, `matte_sheet.py` memotong bertepi halus dari sheet yang sudah dibesarkan (Ibnul), `rematte.py` mengganti versi HD karakter lama dengan tepi halus tanpa mengubah ukuran dan posisinya (Napi, Gufron, Santri).
- `logo/`               logo penuh (warna) dan versi putih untuk latar gelap.
- `fonts/`              Poppins Bold, Medium, Regular, Light (SIL OFL 1.1, lihat README di folder itu).
- `contoh_input/`       file asli yang dipakai pada video v5 (screenshot aplikasi, CTA, character sheet, logo).
- `preview/`            kontak sheet pose: tertutup, mulut terbuka, kedip, dan cermin untuk tiap pose. `karakter.png` = jajaran delapan karakter untuk README.
- `images/`, `videos/`   aset yang dikoleksi dari tiap video (lihat `catalog.md`; video tidak di-track git).
- `backsound/`          lagu latar (mp3 tidak di-track git, status izin di `catalog.json`).
- `sfx/`                efek suara sintesis dari `sfx.py`.

Gaya lengkap: `../SKILL.md` dan `../style_tokens.json`.

Tidak termasuk: data peta GeoJSON (turunan GADM, non-komersial, tidak boleh didistribusikan ulang tanpa izin) dan file audio narasi.
Catatan: avatar pada screenshot aplikasi memuat foto orang sungguhan; jangan dipakai di luar konteks aplikasi.
