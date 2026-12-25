# Requirement episode 36: Follow warga, bukan cuma artis

Bahan yang harus disiapkan Tuan sebelum produksi. Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor adegan merujuk tabel "Struktur dan visual" di sana. Simpan bahan di `input/`, lalu centang barisnya.

Diperiksa terakhir: 2026-12-25. Tidak ada bahan yang menghalangi video final. Layar 2 dan 3 memakai gambar ulang berlabel "Ilustrasi".

## Suara

- [x] Dialog Napi, Santri, dan Mamaguf dari [elevenlabs.txt](elevenlabs.txt), satu take utuh tanpa musik dan gema. Rekaman ElevenLabs 2026-12-25 ada di `input/asli/`.

## Layar yang harus direkam

Lebar 1080 px kalau bisa, tema bebas. Tahan sekitar dua detik di setiap layar.

- [x] **1. Profil publik dengan Level, pengikut, dan Aktivitas terbaru** (wajib, adegan 2, 3, 5): memakai `videos/20_level_gelar/input/profile_public.jpg`, sudah diblur. Gelarnya diganti jadi "Ahli" mengikuti aplikasi terbaru, ikon gerigi dihapus.
- [ ] **2. Profil warga lain dengan tombol Ikuti** (disarankan, adegan 2, 3, 5, 10): buka profil orang lain dari akunmu, tahan di gelar dan tombol "Ikuti", ketuk sampai jadi "Mengikuti", lalu gulir ke "Aktivitas terbaru".
- [ ] **3. Halaman Bekesah setelah mengikuti** (opsional, adegan 11): tahan di satu tulisan.

## Kalau layar tidak ada

Layar 2 dan 3 sudah digambar ulang oleh [mocks.py](work/scripts/mocks.py) dengan teks dari ARB, diberi label "Ilustrasi": `input/mock_warga.png`, `mock_warga_diikuti.png`, `mock_bekesah.png`. Kalau rekaman aslinya datang, ganti gambarnya di `work/roles.json` dan sesuaikan koordinat di adegan 3, 5, 10, dan 11.

## Privasi

Pilih akun yang pemiliknya sudah setuju. Nama, username, dan foto profil semua orang diblur dan dibakar (`assets_meta.json` + `privacy.py burn`) sebelum masuk Git. Isi tulisan Bekesah warga tidak dibesarkan dan tidak dibacakan.
