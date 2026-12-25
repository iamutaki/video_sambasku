# Requirement episode 39: Peta Sambas: orang-orangan di peta buat apa?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-25. Belum ada bahan di `input/`.

## Suara

- [ ] Dialog Ibnul, Baim, dan Mamaguf dari [elevenlabs.txt](elevenlabs.txt), satu take utuh tanpa musik dan gema (atau VoiceStudio kalau Tuan memilihnya).

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Rekam dalam keadaan online.

- [ ] **1. Halaman Wilayah tampak penuh** (wajib, beat 1, 2, 4): buka Eksplorasi, ketuk Peta Sambas, tampilkan peta dengan tombol pegman dan tiga tombol di samping (batas kecamatan, pin wisata, pin usaha). Jeda dua detik di peta penuh.
- [ ] **2. Ketuk kecamatan, muat batas desa, lalu Cari desa** (wajib, beat 2, 3): ketuk salah satu kecamatan, tunggu badge "Memuat batas desa" hilang, tampilkan panel bawah dengan jumlah desa. Buka "Cari desa", ketik dua huruf (misalnya "sa"), tampilkan hasil lintas kecamatan. Jangan memilih desa yang memuat data pribadi.
- [ ] **3. Sheet "Gaya peta"** (wajib, beat 4): buka sheet Gaya peta, tampilkan opsi Jalan dan Terain. Kalau Satelit tersedia di build Tuan, boleh ikut tampil, tapi naskah tidak menyebutnya.
- [ ] **4. Pegman diseret ke jalan sampai sheet "Lihat sekitar" muncul** (wajib, beat 1, 5, 6): tahan tombol pegman, seret ke titik dekat jalan di peta, lepas. Tahan dua detik di sheet yang menampilkan jarak snap ("Street View dibuka di jalan terdekat, sekitar ... m dari titik ini"), lima chip (Street View, Maps, Rute, Wisata, Usaha), dan atribusi OpenStreetMap. Kalau bisa, rekam juga sekali melepas di titik jauh dari jalan untuk memperlihatkan teks "Lokasi ini berjarak sekitar ... m dari jalan terdekat."
- [ ] **5. Detail kecamatan dan detail desa** (opsional, beat 8): dari panel kecamatan buka Profil Kecamatan (chip Profil, Desa, Statistik, jumlah desa), lalu buka satu desa untuk menampilkan "Agenda di Desa ...".

## Kalau layar tidak ada

Kalau sheet "Lihat sekitar" belum bisa direkam, agent menggambar ulang sheet dari kode `street_view_confirm_sheet.dart` dan memberi label "Ilustrasi", dengan angka jarak contoh yang jelas bukan data sungguhan. Kalau pegman tidak tampil di build Tuan, kabari sebelum produksi karena hook bergantung pada tombol itu.

## Privasi

Jangan menampilkan alamat rumah pribadi, nomor telepon, atau wajah orang biasa tanpa blur. Pilih kecamatan dan titik jalan umum saat merekam pegman; kalau titiknya dekat rumah, geser ke jalan lain.
