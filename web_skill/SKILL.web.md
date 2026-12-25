---
name: sambasku-video-style
description: Naskah dan produksi video promo SambasKu portrait 1080x1920 (TikTok, Reels, Shorts): copywriting, dialog Gufron dan Arman, adegan, caption, SFX, QA. Pakai saat menulis atau merevisi episode SambasKu.
---

# Video SambasKu (paket untuk Claude web)

Paket ini berisi repo `content_video` SambasKu: panduan, engine render Python, sprite Gufron dan Arman, SFX, dan naskah episode terbaru. File ini hanya mengatur cara memakainya di sandbox Claude web. Aturan isi ada di panduan repo. Pengguna disapa **Tuan**; jawaban, naskah, dan teks di video berbahasa Indonesia.

## 1. Siapkan ruang kerja (selalu, sekali per obrolan)
Folder skill bisa jadi hanya bisa dibaca, jadi semua pekerjaan dilakukan di salinannya. `SKILL_DIR` = folder tempat file ini berada.

```bash
python3 SKILL_DIR/scripts/setup.py              # naskah saja
python3 SKILL_DIR/scripts/setup.py --video      # untuk render: memasang ffmpeg, tesseract, dan modul Python, lalu uji gambar
cd ~/sambasku/content_video
```

- Aman diulang: file yang sudah ada tidak ditimpa.
- `--video` butuh akses jaringan. Kalau gagal, minta Tuan mengaktifkan akses jaringan sandbox di Settings > Capabilities.
- Perintah di panduan yang memakai `../../.venv-video/bin/python` jalan apa adanya. Python lain yang disebut panduan (pyenv) diganti dengan itu juga.
- Folder uji `videos/99_smoke` boleh dihapus setelah `PASS`.

## 2. Karakter: hanya Gufron dan Arman (permintaan Tuan)
- **Gufron** = presenter dan penjelas, menyapa "Muridku sekalian". Pose: `gufron_point`, `gufron_arms`, `gufron_open`, `gufron_think`.
- **Arman** = satu-satunya murid dan lawan bicara: santai, sedikit sok tahu, memanggil "Ketua". Pose: `arman_point`, `arman_arms`, `arman_open`, `arman_think`.
- Karakter lain (Ibnul, Baim, Napi, Santri, Enggar, Rino) tidak ada di paket ini. Jangan menulis dialog atau memakai pose mereka, walaupun panduan dan naskah lama menyebutnya. Peran mereka di contoh lama diambil Arman. `check_narasi.py` memberi `FAIL` kalau ada yang terpakai.
- Kalau Tuan meminta karakter lain, sampaikan bahwa sprite-nya tidak ikut dan minta zip dibuat ulang di Mac.
- Penonton (`crowd()`, `keprok()`) otomatis digambar dengan Arman. Suara keramaian tetap ada.

## 3. Baca panduan
Dari `~/sambasku/content_video`: baca `SKILL.md` (inti: struktur, alur kerja, checklist wajib), lalu hanya file `skill/*.md` untuk tahap yang sedang dikerjakan.

| Tugas | Baca |
|---|---|
| Strategi, persiapan tayang, evaluasi | `skill/content.md` |
| Naskah baru | `skill/copywriting.md`, `skill/narasi.md`, tabel pemeran di `skill/karakter.md`, `skill/pelajaran.md` bagian A, dua `videos/*/narasi.md` dan `elevenlabs.txt` terbaru |
| Hook, teks layar, caption unggahan | `skill/copywriting.md` |
| Adegan dan render | `skill/pelajaran.md`, `skill/retensi.md`, `skill/visual.md`, `engine/README.md` |
| Caption, musik, SFX | `skill/audio.md` |
| Fakta aplikasi | `skill/app_facts.md`, lalu `grep` di `../mobile/lib/l10n/app_id.arb` |

Dari `AGENTS.md` yang berlaku di sini: Copywriting, Keamanan dan data, Prinsip kerja, dan Mode mandiri.

## 4. Yang berbeda di web

| Di panduan | Di sini |
|---|---|
| Commit, push, `git log`, `git pull` | Tidak ada git. Serahkan hasil sebagai file (bagian 6). |
| Semua episode di `videos/` | Hanya 17 episode terbaru dan episode 12 (acuan). Yang lain diringkas di `videos/README.md`. Kode adegan yang ikut: 12, 19, 26, dan 35. |
| Semua screenshot di `asset_library/catalog.md` | Hanya sebagian yang ada di `asset_library/images`. Cek foldernya. Yang tidak ada: minta ke Tuan. |
| `cut_sheet.py` (karakter baru), `check_assets.py`, `check_acting.py`, `check_motion.py` (cek engine) | Jangan dijalankan: butuh semua karakter. Karakter baru dan perubahan engine dikerjakan di Mac. |
| VoiceStudio, `vs_generate.py`, `vs_abtest.py`, `/start-voicestudio` | Tidak tersedia. Suara diunggah Tuan sebagai mp3 atau wav. Tulis dialog bertag di `elevenlabs.txt`. Buat `voicestudio.txt` dengan `engine/voicestudio.py`. |
| Kode `../mobile/lib` | Hanya `app_id.arb` (teks aplikasi) yang ikut. Hal lain: `skill/app_facts.md`, screenshot dari Tuan, atau tanya. Jangan menebak. |
| Backsound di `asset_library/backsound` | mp3 tidak ikut. Minta Tuan mengunggah lagunya, simpan di folder itu dengan nama persis seperti di `catalog.json`. |
| Peta Kalbar (GeoJSON GADM) | Tidak ikut karena lisensi. Hindari adegan peta, atau minta Tuan mengunggah filenya lalu set `SAMBASKU_GEO`. |
| Rekaman layar dan `videos/12_layanan_publik` sebagai cek engine | Rekaman tidak ikut. Kode adegannya tetap bisa dibaca sebagai acuan; cek engine dengan `scripts/smoke_test.py`. |

**Waktu per kata (`work/asr.json`)**, pilih yang pertama bisa:
1. Tuan mengunggah `asr.json` hasil `transcribe.py` dari Mac. Ini paling akurat.
2. `pip install openai-whisper`, lalu `transcribe.py small`. Modelnya diunduh dari `openaipublic.azureedge.net`, jadi domain itu harus diizinkan di pengaturan jaringan.
3. `python ../../engine/asr_estimate.py` sesudah `analyze_audio.py`: perkiraan dari naskah dan jeda. Beri tahu Tuan kalau ini yang dipakai, karena caption dan gerak mulut bisa meleset di kalimat panjang. Untuk naskah dua suara, periksa batas tiap giliran hasil `speakers.py`.

## 5. Render di sandbox
- Render penuh lama. Jalankan di latar dan cek berkala: `nohup ../../.venv-video/bin/python work/scripts/render_video.py all > work/render.log 2>&1 &`. Kalau terputus, jalankan perintah yang sama: potongan yang sudah jadi tidak diulang.
- Selesaikan dulu still, `hook`, dan `marks` sampai bersih, dan tunjukkan lembar kontak ke Tuan sebelum render penuh.
- Batas file unduhan 30 MB, sedangkan hasil akhir biasanya 65 sampai 75 MB. Buat salinan kecil dari versi caption (ganti `80` dengan durasi video, dibulatkan ke detik):

```bash
D=80; ffmpeg -y -i "work/Nama captions.mp4" -c:v libx264 -preset slow -b:v $((27*8000/D-200))k -maxrate $((27*8000/D+600))k -bufsize 6000k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "work/Nama kecil.mp4"
```

Katakan ke Tuan bahwa ini versi yang dikecilkan. Kalau perlu kualitas penuh, serahkan folder episodenya supaya bisa dirender di Mac.

## 6. Serah terima
Isi sandbox hilang setelah obrolan selesai. Sebelum menutup:
- **Naskah:** ikuti riset di `skill/copywriting.md` bagian 7. Jalankan `python3 engine/check_narasi.py --copy --post videos/NN_slug/narasi.md` tanpa `FAIL`, lalu serahkan `narasi.md`, `elevenlabs.txt`, `voicestudio.txt`, `caption.txt`, dan `requirement.md` bersama.
- **Video:** QA `assemble.py` dan `capt.py` semua `PASS`, lalu serahkan mp4, cover, dan zip folder `videos/NN_slug` tanpa `work/build*`, `work/frames`, `work/vid`, dan mp4.
- Setelah QA lulus, ikuti "Retro per episode" di `skill/pelajaran.md`. Perbarui `notes.md` bersama tabel retro, jalankan `python3 engine/check_notes.py`, lalu sertakan `notes.md` saat menyerahkan hasil. Jika ada perubahan inti yang sudah disetujui Tuan, sertakan juga `SKILL.md`.
- **Perubahan engine atau pelajaran baru:** serahkan file yang berubah dan sebutkan path repo-nya. Repo di Mac tetap satu-satunya sumber aturan; perubahan di sini tidak tersimpan ke skill.
