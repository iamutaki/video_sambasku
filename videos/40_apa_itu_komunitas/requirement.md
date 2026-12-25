# Requirement episode 40: Komunitas itu apa sih?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-25. Belum ada bahan di `input/`. Screenshot lama `home_komunitas.jpg` masih daftar kosong, jadi tidak dipakai sebagai bukti sampel.

## Suara

- [ ] Dialog Napi, Santri, dan Mamaguf dari [elevenlabs.txt](elevenlabs.txt), satu take utuh tanpa musik dan gema (atau VoiceStudio kalau Tuan memilihnya).

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Pakai data yang sama dengan API produksi: kartu Pemangkat Running Community [PRC].

- [ ] **1. Tab Eksplorasi, ubin Komunitas** (wajib, beat 2): tahan di ubin "Komunitas" dengan subjudul "Grup warga dan kegiatan bersama".
- [ ] **2. Daftar Komunitas terisi** (wajib, beat 2, 3): buka Komunitas, tahan di kartu Pemangkat Running Community, chip kategori "Lainnya", kolom "Cari nama komunitas…", dan chip Semua / Seni & Budaya / Bahasa / Pendidikan / UKM / Lainnya. Jangan potong sebelum nama kartu terbaca.
- [ ] **3. Detail Pemangkat Running Community** (wajib, beat 5): ketuk kartunya, tahan di nama, kategori, dan awal deskripsi yang menyebut Pemangkat. Gulir pelan sampai tile "Kategori". Jangan ketuk tautan Instagram di dalam deskripsi.
- [ ] **4. Form Usul Komunitas** (opsional, beat 6): ketuk tanda plus. **Jangan kirim formnya.** Kalau tidak direkam, form disebut satu kalimat saja dan boleh digambar ulang dari ARB.

## Kalau layar tidak ada

- Layar 1: ubin Eksplorasi boleh diambil dari rekaman episode lain yang masih menampilkan label "Komunitas".
- Layar 2 dan 3: digambar ulang dari respons API produksi, diberi label "Ilustrasi". Jangan memakai `home_komunitas.jpg` karena daftar di situ kosong.
- Layar 4: tidak wajib. Episode 32 sudah merinci form; di sini cukup sebut usulan ditinjau dulu.

## Privasi

Logo komunitas bisa memuat wajah atau nama orang. Kalau ada wajah orang biasa, blur dan bakar (`assets_meta.json` + `privacy.py burn`) sebelum masuk Git. Jangan tampilkan notifikasi, avatar, atau data akun Tuan. Jangan mengetuk tautan di deskripsi saat merekam.
