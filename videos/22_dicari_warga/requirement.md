# Requirement episode 22: Kata yang kamu cari nggak ketemu?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `dicari_warga_daftar.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-24 (`input/` hanya berisi take ElevenLabs, belum ada rekaman). Video v1 diproduksi dengan layar 1 dari screenshot beranda yang sudah ada (asset library, dipotong ke menu) dan layar 2 sampai 4 **digambar ulang** (`engine/mockui.py`, teks persis ARB, hero asli aplikasi, daftar dari API publik 2026-12-24). Kalau rekaman di bawah masuk, v2 bisa memakai rekaman aslinya.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [ ] **1. Beranda Kamus** (wajib, beat 2 dan 5): baris chip (Cari Kata, Tambah Kata, Ruang Diskusi, Dicari warga, Periksa kata, Tutur Adat) terlihat jelas.
- [ ] **2. Pencarian kosong** (wajib, beat 2): ketuk Cari Kata, ketik kata yang belum ada di kamus, sampai layar "Tidak ada kata untuk ..." dengan "Belum ada di kamus. Usulkan supaya bisa dicari orang lain." dan tombol "Usul kata ini" / "Koreksi ejaan".
- [ ] **3. Halaman "Dicari warga"** (wajib, beat 5 dan 6): ketuk chip Dicari warga; hero, petunjuk, dan daftar kata digulir pelan supaya baris "Indonesia → Sambas · n× dicari" terbaca.
- [ ] **4. Sheet aksi dan form terisi** (wajib, beat 7 dan 8): ketuk satu kata di daftar, sheet aksi muncul (nama kata, "Usul kata ini", "Koreksi ejaan"), pilih "Usul kata ini" sampai form usulan terbuka dengan kolom kata sudah terisi. **Jangan kirim formnya**, supaya kata itu tidak turun dari daftar karena usulan uji.

## Kalau layar tidak ada
Layar yang kurang digambar ulang vektor dengan teks persis dari ARB, dan itu dicatat saat produksi.

## Privasi
Isi daftar berasal dari ketikan warga dan berubah tiap hari. Sebelum merekam, lihat dulu daftarnya; kalau ada kata yang janggal atau tidak pantas tampil, ketuk baris lain dan bagian itu dipotong saat produksi. Daftar ini tidak memuat nama orang, jadi tidak perlu blur.
