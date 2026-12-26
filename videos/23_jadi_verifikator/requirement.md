# Requirement episode 23: Siapa yang memeriksa kata usulanmu?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `jadi_verifikator_form.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa 25 Desember 2026. Ada 1 berkas MP3 di `input/asli/` dengan total durasi mentah 94,9 detik. Semua bisa dibaca sampai akhir. Isi dialog dan urutan rekaman masih perlu diperiksa. Belum ada gambar atau rekaman layar di `input/`.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [x] **1. Profil > Peran > "Jadi verifikator"** (wajib, beat 7): tab Profil digulir sampai grup "Peran", ketuk "Jadi verifikator". Tile ini hanya tampil untuk akun berperan kontributor; kalau akun Tuan admin atau verifikator, pakai akun uji, atau rekam pintu lain: halaman Tentang, kartu "Mau jadi verifikator?", tombol "Ajukan diri". Berkas: `input/tempel_2026-12-26_01-32-28.png`.
- [x] **2. Halaman pengajuan dan formulir** (wajib, beat 6 dan 8): kartu "Syarat mengajukan", tile "Pelajari peran verifikator", lalu formulir digulir pelan (Nama lengkap, Nomor HP, Alamat, Media sosial, Dialek yang dikuasai, Alasan). **Jangan isi data asli** (biarkan kosong atau pakai isian contoh) dan jangan tekan "Kirim pengajuan". Berkas: `input/tempel_2026-12-26_01-32-34.png`.
- [x] **3. Halaman "Peran verifikator"** (opsional, beat 2 dan 3): Apa itu verifikator, Apa yang dilakukan, Manfaat jadi verifikator. Berkas: `input/tempel_2026-12-26_01-32-38.png`.
- [x] **4. Tile "Area Verifikator"** (opsional, beat 10): di Profil akun verifikator, dengan keterangan "Ada usulan yang menunggu". Berkas: `input/tempel_2026-12-26_01-32-42.png`, `input/tempel_2026-12-26_01-32-45.png`.

## Kalau layar tidak ada
Tile "Area Verifikator" dan kartu status pengajuan digambar ulang vektor dengan teks persis dari ARB, dan itu dicatat saat produksi. Formulir sebaiknya direkam, karena itu inti episode.

## Privasi
Formulir pengajuan berisi nama, nomor HP, alamat, dan foto diri: yang tampil di video hanya formulir kosong atau isian contoh. Kalau data asli ikut terekam, wilayahnya diblur (`assets_meta.json` + `privacy.py burn`) sebelum commit (repo publik).
