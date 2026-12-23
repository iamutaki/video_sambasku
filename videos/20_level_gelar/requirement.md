# Requirement episode 20: Gelarmu masih Peninjau?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `level_sheet.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-23 (4 screenshot sudah masuk: `profile_self.jpg`, `profile_public.jpg`, `level_preview.jpg`, `pencapaian_list.jpg`).

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [x] **1. Profil dan profil publik** (wajib, beat 3 dan 14): tab Profil, ketuk foto profil sampai profil publik terbuka (sampul dengan Level dan Lencana). Ada: `profile_self.jpg`, `profile_public.jpg` (Level 11 Tetua). Rekaman gerak ketukannya opsional.
- [x] **2. Sheet Level** (wajib, beat 3 dan 8): gelar, progres poin, streak, dan teks penjelasan poin. Ada: `level_preview.jpg`.
- [ ] **3. Halaman Pencapaian** (wajib, beat 11): bagian "Dimiliki" sudah ada di `pencapaian_list.jpg`; yang masih kurang: gulir ke bagian "Belum dibuka" sampai satu lencana terkunci menampilkan "Progres: n/target".
- [ ] **4. Bingkai dan kartu** (wajib, beat 12): pemilih bingkai profil (pasang satu bingkai, muncul "Bingkai profil diperbarui") dan "Kartu pencapaian" (cukup dibuka, tidak perlu dibagikan).
- [x] **5. Akun di Level 2 ke atas** dengan minimal satu lencana: terpenuhi (Level 11, 15 lencana).

## Kalau layar tidak ada
Pemilih bingkai dan kartu pencapaian digambar ulang dengan teks persis dari ARB (`achievement*`), dan itu dicatat saat produksi.

## Privasi
Foto profil, nama, dan username di keempat screenshot sudah ditandai blur di `input/assets_meta.json`; dibakar dengan `privacy.py burn` sebelum commit. Rekaman baru dari akun yang sama diperlakukan sama.
