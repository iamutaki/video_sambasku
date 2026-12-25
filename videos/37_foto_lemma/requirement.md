# Requirement episode 37: Kamus butuh fotomu

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-25 (dari kode `../mobile` branch `staging`, belum ada screenshot). Cek rekaman dan layar lewat `engine/content.py audit`.

## Suara

- [ ] Dialog Ibnul dan Mamaguf dari [elevenlabs.txt](elevenlabs.txt), satu take utuh tanpa musik dan gema.

## Layar yang harus direkam

Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Semua layar diambil dalam keadaan daring (bukan mode offline) supaya slot "Tambah foto" tampil.

- [ ] **1. Detail kata talok tanpa foto** (wajib, beat 0, 1, 5, 10): cari "talok" di Kamus, tahan sekitar dua detik di slot "Tambah foto" di kanan kata, lalu gulir sedikit supaya makna "telur" terbaca.
- [ ] **2. Detail kata emping dengan foto** (wajib, beat 3): cari "emping", tahan di fotonya, buka pratinjau fotonya, lalu tutup.
- [ ] **3. Form Tambah foto sampai antrean usulan** (disarankan, beat 6, 7, 10): dari slot "Tambah foto", pemilih foto langsung terbuka; pilih satu foto telur, kirim usulannya (boleh dibatalkan sebelum kirim kalau tidak mau mengirim), lalu buka daftar usulan yang berstatus "Menunggu pengecekan".
- [ ] **4. Jinye dengan tombol Jadikan foto lemma** (opsional, beat 12): buka unggahan Jinye terbit milik akun sendiri yang ada fotonya, ketuk menu lalu "Jadikan foto lemma" sampai sheet pilih foto terbuka (tidak perlu dikirim).

## Kalau layar tidak ada

Layar 1, 2, dan 4 bisa digambar ulang dengan mocks.py bertanda "Ilustrasi" memakai teks dari ARB. Layar 3 (pemilih foto dan antrean) paling bagus direkam asli karena geraknya banyak; kalau tidak ada, alurnya diringkas jadi kartu ilustrasi.

## Privasi

Rekam dari akun sendiri. Nama akun dan foto profil diblur. Foto telur atau mie ayam boleh buatan sendiri. Kalau memakai unggahan Jinye orang lain sebagai contoh, pilih yang pemiliknya sudah setuju, blur identitasnya, dan jangan membesarkan komentarnya.
