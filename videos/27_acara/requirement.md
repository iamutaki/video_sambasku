# Requirement episode 27: Ketinggalan festival lagi?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `acara_form.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa 25 Desember 2026. Ada 1 berkas MP3 di `input/asli/` dengan total durasi mentah 90,4 detik. Semua bisa dibaca sampai akhir. Isi dialog dan urutan rekaman masih perlu diperiksa. Belum ada gambar atau rekaman layar di `input/`.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Pakai akun uji yang sudah masuk ("Berencana hadir" dan daftar "Usulan acara" wajib login).

- [ ] **1. Tab Eksplorasi, ubin "Acara"** (wajib, beat 2): ubin terlihat jelas, lalu ketuk "Acara".
- [ ] **2. Halaman "Acara"** (wajib, beat 2 dan 5): subjudul "Festival, pameran, dan kegiatan di Sambas" dan daftar acara; gulir pelan sampai habis.
- [ ] **3. Kalender acara** (wajib, beat 3): ketuk "Tampilkan kalender acara", tunjukkan tanggal yang bertanda, lalu ketuk satu tanggal sampai lembar "Acara {tanggal}" muncul.
- [ ] **4. Detail satu acara + "Berencana hadir"** (wajib, beat 4): pilih acara yang masih "Akan datang", gulir ke tile "Berencana hadir", ketuk sampai jumlah "orang berencana hadir" berubah. Boleh dibatalkan lagi sesudahnya ("Batal rencana").
- [ ] **5. Form "Usulkan acara"** (wajib, beat 7 dan 8): dari ikon tambah di header. Tampilkan teks pembuka "Isi nama, kategori, dan tanggal mulai...", isi "Nama acara" contoh, pilih "Kategori", pilih "Tanggal mulai", lalu gulir ke "Poster acara" (tambahkan satu gambar poster buatan sendiri atau gambar benda biasa) dan "Sumber resmi". **Jangan kirim** (supaya tidak ada usulan uji di antrean peninjau).
- [ ] **6. Halaman "Usulan acara"** (opsional, beat 9): dari ikon papan klip di header. Kalau kosong pun tetap berguna.
- [ ] **7. "Tambah Foto Acara" dan "Komentar"** (opsional, beat 12): di halaman acara yang sudah lewat, gulir ke bagian "Foto" dan "Komentar"; cukup tunjukkan tombolnya, jangan unggah.

## Kalau layar tidak ada
Grup obrolan, stiker, poster festival, rumah-rumah, dan kartu PANITIA selalu digambar ulang vektor (tanpa logo WhatsApp, tanpa nama grup sungguhan). Layar "Usulan kamu sudah terkirim", cap status ("Menunggu", "Disetujui"), dan halaman "Usulan acara" bisa digambar ulang dengan teks persis ARB, dan itu dicatat saat produksi. Halaman Acara, kalender, dan form "Usulkan acara" sebaiknya direkam, karena itu inti episode.

## Privasi
Halaman acara memuat poster, foto warga, komentar, nama pengusul, dan penyelenggara sungguhan. Nama dan foto profil warga diblur, wajah orang biasa di poster atau foto acara diblur, dan isi komentar tidak dibesarkan dengan loupe (`assets_meta.json` + `privacy.py burn` sebelum commit, repo publik). Isi form contoh jangan berisi nama orang sungguhan, nomor HP, atau alamat rumah.
