# Requirement episode 19: Usaha

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `usaha_daftar.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-23 (`input/` baru berisi suara VoiceStudio, belum ada rekaman layar).

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [ ] **1. Daftar Usaha** (wajib, beat 2 dan 14): tab Eksplorasi > ubin "Usaha" > halaman daftar (judul, kolom cari, chips kategori), digulir sampai ujung supaya "masih sedikit" terlihat jujur.
- [ ] **2. Form "Usulkan usaha"** (wajib, beat 4 dan 5): ketuk "Usulkan usaha", isi beberapa field ("Nama usaha", "Kategori", "No. HP") dan unggah satu foto. Tidak perlu dikirim.
- [ ] **3. Klaim dan "Usaha saya"** (wajib, beat 7): sheet "Klaim usaha ini" dari tombol "Ini usaha saya" (cukup dibuka), lalu halaman "Usaha saya".
- [ ] **4. Detail satu usaha, bagian "Aksi"** (wajib, beat 10 dan 12): terlihat "Tandai lokasi di peta", "Tambah foto", "Usulkan perubahan".
- [ ] **5. Peta dan foto** (wajib, beat 10 dan 11): "Tandai lokasi di peta" terbuka (peta dengan pin), lalu halaman "Foto usaha" dengan "Tambah foto".
- [ ] **6. "Usulkan perubahan" atau "Laporkan masalah"** (opsional, beat 12): terbuka sekilas.

## Kalau layar tidak ada
Daftar, form, sheet klaim, dan peta digambar ulang dengan teks persis dari ARB (seperti episode 17), dan itu dicatat saat produksi.

## Privasi
Nama usaha nyata di daftar adalah data publik katalog, boleh tampil. Wajah orang di foto pengunjung diblur (`assets_meta.json` + `privacy.py burn`) sebelum commit.
