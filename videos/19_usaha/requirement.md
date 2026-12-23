# Requirement episode 19: Usaha

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `usaha_daftar.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-23, selesai - video v5 jadi dengan suara ElevenLabs (`work/SambasKu Usaha v5.mp4`, QA PASS); v4 memakai suara VoiceStudio. `input/` dicek ulang sebelum render.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [x] **1. Daftar Usaha** (wajib, beat 2 dan 14): `input/usa_listing.jpg` + `input/filter_usaha.jpg` (baris ubin "Usaha" ada di `home_eksplorasi.jpg`).
- [x] **2. Form "Usulkan usaha"** (wajib, beat 4 dan 5): `input/form_usaha_up.jpg` + `input/form_usaha_bottom.jpg` (field sudah terisi sebagian oleh Tuan, tidak dikirim).
- [ ] **3. Klaim dan "Usaha saya"** (wajib, beat 7): tidak ada rekaman; sheet "Klaim usaha ini" dan halaman "Usaha saya" DIGAMBAR dengan teks persis dari ARB (lihat "Kalau layar tidak ada").
- [x] **4. Detail satu usaha, bagian "Aksi"** (wajib, beat 10 dan 12): `input/usa_detail_bottom.jpg` ("Tambah foto", "Usulkan perubahan", "Ini usaha saya" terlihat) + `input/usa_detail_main.jpg`.
- [ ] **5. Peta dan foto** (wajib, beat 10 dan 11): tidak ada rekaman; prompt "Tandai lokasi di peta" DIGAMBAR di atas peta kecamatan Sambas (engine `comp_map` + `kec_pin`), halaman "Foto usaha" DIGAMBAR dari ARB.
- [ ] **6. "Usulkan perubahan" atau "Laporkan masalah"** (opsional, beat 12): tidak ada rekaman; tombolnya cukup ditandai di screenshot detail, sheet tidak dibuka.

## Kalau layar tidak ada
Daftar, form, sheet klaim, dan peta digambar ulang dengan teks persis dari ARB (seperti episode 17), dan itu dicatat saat produksi.

## Privasi
Nama usaha nyata di daftar adalah data publik katalog, boleh tampil. Wajah orang di foto pengunjung diblur (`assets_meta.json` + `privacy.py burn`) sebelum commit.
