# Requirement episode 31: Siapa kontributor teratas minggu ini?

Bahan yang harus disiapkan Tuan sebelum produksi. Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat merujuk tabel "Struktur dan visual" di sana. Simpan bahan di `input/`, lalu centang barisnya.

Diperiksa terakhir: 2026-12-25. Belum ada suara di `input/`. Tidak ada rekaman layar baru yang wajib.

## Suara

- [ ] **Take suara Ibnul, Arman, dan Mamaguf (Gufron)** dari [elevenlabs.txt](elevenlabs.txt), satu take utuh tanpa musik dan gema, atau per baris lewat VoiceStudio.

## Layar

Lebar 1080 px kalau bisa, tema bebas. Tahan sekitar dua detik di setiap layar. Yang opsional tidak menghalangi produksi.

- [x] **1. Hero Baleho** (sudah ada, pendukung visual): memakai `videos/14_siapa_yang_bayar/input/baleho_weekly_hero.webp`.
- [x] **2. Lencana Sepuluh Besar Mingguan dan Juara Mingguan** (sudah ada, beat 3): memakai `videos/20_level_gelar/input/pencapaian_list.jpg`.
- [ ] **3. Halaman "Peringkat Mingguan"** (opsional, beat 2 dan 3): buka tab Baleho, pilih Peringkat Mingguan, tahan di "Podium minggu ini", lalu gulir pelan.

## Kalau layar tidak ada

Podium, tabel poin, kartu Riwayat, dan tombol "Bagikan posisiku ke feed" digambar ulang dari kode dan ARB.

## Privasi

Peringkat memuat nama, username, dan foto warga. Semuanya diblur dan dibakar (`assets_meta.json` + `privacy.py burn`) sebelum masuk Git.
