# Requirement episode 42: Bisa Kasih Saran ke SambasKu Tanpa Login?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-26. Cek rekaman dan layar lewat `engine/content.py audit`.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [ ] **1. Halaman Eksplorasi, bagian bawah sampai kartu "Punya kritik atau saran?" terlihat** (wajib, beat 3-4): gulir pelan dari atas Eksplorasi sampai kartu Kritik & Saran, jeda di kartu.
- [ ] **2. Halaman Kritik & Saran dalam keadaan belum login/tamu** (wajib, beat 5,8): terlihat judul "Kritik & Saran", teks pengantar, info "Masukan kamu dikirim sebagai Anonim", info "Login kalau mau melampirkan gambar pendukung", kolom "Kritik atau saran", dan tombol "Kirim Masukan". Jangan kirim formnya.
- [ ] **3. Halaman Kritik & Saran dalam keadaan sudah login** (opsional, beat 8): terlihat field lampiran gambar aktif (bisa tambah gambar). Jangan kirim formnya.

## Kalau layar tidak ada
- Beat 3-4 bisa digambar ulang dari UI (kartu CTA bawah Eksplorasi) kalau rekaman tidak ada, tapi lebih baik screenshot asli.
- Beat 8 split guest/login bisa digambar ulang dari teks ARB kalau salah satu kondisi tidak bisa direkam.

## Privasi
- Jangan tampilkan nama/email akun nyata saat merekam mode login; pakai akun uji atau blur identitas kalau terlihat.
- Jangan kirim masukan sungguhan berisi data pribadi saat merekam.
