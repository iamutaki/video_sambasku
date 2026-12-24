# Requirement episode 26: Status WhatsApp-mu isinya foto kopi terus?

## Bahan produksi v1, 24 Desember 2026

Tuan mengirim lima screenshot 588 x 1280 dan satu audio ElevenLabs 78 detik. Detail waktu dialog ada di [speakers.json](work/speakers.json).

- [x] Beranda Kamus, kartu Semari tanggal 24 Des 2026 di `input/home.png`.
- [x] Halaman kata, arti kemarin dan ikon bookmark kosong di `input/detail.png`.
- [x] Menu Aksi dengan pilihan Bagikan kartu di `input/aksi.png`.
- [x] Editor dengan Galeri, Kamera, Rasio, Font, Simpan dan Bagikan di `input/editor.png`.
- [x] Pilihan Linimasa, Jinye dan Bagikan ke aplikasi lain di `input/tujuan.png`.

Ketukan dan gerak kamera dibuat di renderer. Untuk Profil > Bookmark dipakai petunjuk teks. Gembok menggambarkan syarat masuk akun. Status kopi Arman adalah ilustrasi. Tidak ada rekaman perubahan ikon, daftar tersimpan, toast, atau hasil ekspor kartu. Tidak ada konten yang diposting.

## Daftar rekaman awal untuk referensi

Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Semua layar sebaiknya direkam di hari yang sama, supaya kata di kartu Kata hari ini sama dengan kata yang disimpan dan dibagikan.

- [ ] **1. Beranda Kamus dengan kartu Kata hari ini** (wajib, beat 2 dan 3): kartu bergambar paling atas terlihat utuh (lemma, arti, chip tanggal), diam 2 detik, lalu ketuk kartunya.
- [ ] **2. Halaman detail kata dari kartu itu + ikon bookmark** (wajib, beat 5): halaman terbuka, lalu ketuk ikon bookmark sampai ikonnya terisi. Pakai akun uji yang sudah masuk.
- [ ] **3. Profil > menu "Bookmark"** (wajib, beat 5): daftar kata tersimpan dengan kata tadi di dalamnya.
- [ ] **4. Toast "Masuk dulu untuk menyimpan kata"** (opsional, beat 6): ketuk ikon bookmark dalam keadaan belum masuk akun. Kalau repot (harus keluar akun), toast digambar ulang dengan teks persis ARB.
- [ ] **5. "Bagikan kartu" dan lembar bagikan** (wajib, beat 8 dan 9): di halaman detail kata gulir ke "Bagikan kartu" / "Buat kartu untuk cerita IG, WhatsApp, dan lainnya", ketuk, lalu di lembar bagikan ganti "Latar" ke "Galeri" (pakai foto benda biasa, sebaiknya **foto secangkir kopi**, supaya menyambung ke cerita), ubah "Font" dan "Rasio" sekali, lalu ketuk "Simpan" sampai muncul "Tersimpan di galeri". Tombol "Bagikan" cukup diketuk sampai lembar bagikan sistem muncul, lalu batalkan (jangan benar-benar memposting).
- [ ] **6. Kartu hasil simpanan** (opsional, beat 9, 12, 14): file gambar kartu dari galeri (hasil "Simpan" di poin 5), dipakai utuh di video.

## Kalau layar tidak ada
Status WhatsApp, ikon mata, dan ponsel status selalu digambar ulang vektor generik (bukan screenshot WhatsApp, tanpa logo resmi). Toast login dan toast "Tersimpan di galeri" bisa digambar ulang dengan teks persis ARB, dan itu dicatat saat produksi. Kartu Kata hari ini, halaman detail kata, dan lembar bagikan sebaiknya direkam, karena itu inti episode.

## Privasi
Halaman detail kata bisa memuat komentar, foto, dan nama kontributor atau verifikator warga: nama dan foto profil mereka diblur, isi komentar tidak dibesarkan dengan loupe (`assets_meta.json` + `privacy.py burn` sebelum commit, repo publik). Foto latar kartu jangan berisi wajah orang, dokumen, atau alamat. Lembar bagikan sistem bisa menampilkan nama kontak atau grup WhatsApp Tuan: jangan direkam, atau dipotong dan diblur.
