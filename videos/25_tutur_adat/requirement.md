# Requirement episode 25: Petuah nenek cuma tinggal di ingatan?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `tutur_adat_form.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa 25 Desember 2026. Ada 26 berkas MP3 di `input/asli/` dengan total durasi mentah 91,0 detik. Semua bisa dibaca sampai akhir. Isi dialog dan urutan rekaman masih perlu diperiksa. Belum ada gambar atau rekaman layar di `input/`.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Pakai akun uji yang sudah masuk ("Tambah Tuturan" dan form usulan wajib login). Pastikan build yang dipakai sudah punya chip "Tutur Adat" (fitur baru, lihat "Catatan untuk Tuan" di `narasi.md`).

- [x] **1. Beranda Kamus, chip "Tutur Adat"** (wajib, beat 2): baris chip terlihat jelas (geser kalau chip ada di ujung kanan), lalu ketuk "Tutur Adat". Berkas: `input/tempel_2026-12-26_01-49-23.png`.
- [x] **2. Halaman "Tutur Adat"** (wajib, beat 3 dan 5): subjudul "Catatan adat, peribahasa, dan idiom Melayu Sambas.", baris chip ("Tambah Tuturan", "Peribahasa", "Idiom", "Pantang Larang", "Pepatah"), dan filter kategori ("Semua", "Serapah", "Pantan", "Punji", "Syair"). Ketuk beberapa kategori pelan-pelan sampai tampil "Belum ada entri". Berkas: `input/tempel_2026-12-26_01-50-45.png`.
- [x] **3. Chip "Pantang Larang" dengan label "Soon"** (wajib, beat 12): ketuk sekali sampai muncul toast "Segera hadir". Berkas: `input/tempel_2026-12-26_01-50-45.png`.
- [x] **4. "Tambah Tuturan" dan form "Usulkan Tutur Adat"** (wajib, beat 7): ketuk "Tambah Tuturan", tampilkan kolom "Judul", "Kategori", dan "Isi". Isi judul contoh, pilih satu kategori, ketik beberapa kata di "Isi". **Jangan kirim** (supaya tidak ada usulan uji yang masuk antrean admin). Berkas: `input/tempel_2026-12-26_01-50-50.png`, `input/tempel_2026-12-26_01-50-45.png`.
- [x] **5. Daftar "Peribahasa" dan form "Usulkan Peribahasa"** (wajib, beat 5 dan 8): ketuk chip "Peribahasa", gulir daftar sebentar, lalu buka form usulannya sampai kolom "Makna" terlihat. **Jangan kirim.** Berkas: `input/tempel_2026-12-26_01-50-54.png`.
- [x] **6. Halaman "Usulan Tutur Adat Saya"** (opsional, beat 9): dari ikon di header halaman Tutur Adat. Kalau kosong pun tetap berguna. Berkas: `input/tempel_2026-12-26_01-50-58.png`.
- [x] **7. Daftar "Idiom"** (opsional, beat 8): ketuk chip "Idiom", gulir sebentar. Berkas: `input/tempel_2026-12-26_01-51-01.png`.

## Kalau layar tidak ada
Cap status ("Menunggu", "Disetujui"), halaman "Usulan Tutur Adat Saya", dan toast "Segera hadir" bisa digambar ulang vektor dengan teks persis dari ARB, dan itu dicatat saat produksi. Halaman "Tutur Adat" dan form "Usulkan Tutur Adat" sebaiknya direkam, karena itu inti episode. Kalau chip "Tutur Adat" belum ada di build mana pun yang bisa direkam, episode ditunda (jangan digambar ulang seluruhnya).

## Privasi
Daftar Tutur Adat dan Peribahasa berisi tulisan dan nama kontributor. Kalau saat direkam sudah ada entri atau usulan warga lain, nama dan foto profil penulisnya diblur (`assets_meta.json` + `privacy.py burn` sebelum commit, repo publik). Isi form contoh jangan berisi nama orang sungguhan atau data pribadi.
