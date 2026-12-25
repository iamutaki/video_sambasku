# Requirement episode 36: Follow warga, bukan cuma artis

Bahan yang harus disiapkan Tuan sebelum produksi. Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat merujuk tabel "Struktur dan visual" di sana. Simpan bahan di `input/`, lalu centang barisnya.

Diperiksa terakhir: 2026-12-25. Belum ada bahan di `input/`.

## Suara

- [ ] Dialog Napi, Santri, dan Mamaguf dari [elevenlabs.txt](elevenlabs.txt), satu take utuh tanpa musik dan gema. Atau minta dibuat lewat VoiceStudio.

## Layar yang harus direkam

Lebar 1080 px kalau bisa, tema bebas. Tahan sekitar dua detik di setiap layar.

- [x] **1. Profil publik dengan Level, pengikut, dan Aktivitas terbaru** (wajib, beat 1, 3, 4, 6, 13): memakai `videos/20_level_gelar/input/profile_public.jpg`, sudah diblur.
- [ ] **2. Profil warga lain dengan tombol Ikuti** (disarankan, beat 3, 4, 6, 9): buka profil orang lain dari akunmu, tahan di gelar dan tombol "Ikuti", ketuk sampai jadi "Mengikuti", lalu gulir ke "Aktivitas terbaru". Ini sekaligus memastikan isi profil orang lain sama dengan profil sendiri.
- [ ] **3. Halaman Bekesah setelah mengikuti** (opsional, beat 9): tahan di satu tulisan.

## Kalau layar tidak ada

Layar 2 dan 3 digambar ulang dari teks yang tercatat di episode 34 dan diberi label ilustrasi. Isi profil warga lain tetap perlu dipastikan Tuan sebelum rekam suara.

## Privasi

Pilih akun yang pemiliknya sudah setuju. Nama, username, dan foto profil semua orang diblur dan dibakar (`assets_meta.json` + `privacy.py burn`) sebelum masuk Git. Isi tulisan Bekesah warga tidak dibesarkan dan tidak dibacakan.
