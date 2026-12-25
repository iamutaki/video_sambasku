# Requirement episode 38: Buak: mata besar atau burung hantu?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-25. Belum ada bahan di `input/`.

## Suara

- [ ] Dialog Rino, Baim, dan Mamaguf dari [elevenlabs.txt](elevenlabs.txt), satu take utuh tanpa musik dan gema (atau VoiceStudio kalau Tuan memilihnya).

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Rekam dalam keadaan online (tombol "Usulkan makna baru" tidak tampil saat detail memakai kamus lokal).

- [ ] **1. Detail kata "Buak" dengan MAKNA (2)** (wajib, beat 2, 3, 5): cari "buak" di Cari Kata, buka entrinya, tahan sekitar dua detik di daftar makna (1 mata yang besar, 2 burung hantu, ikon terverifikasi).
- [ ] **2. Tombol "+ Usulkan makna baru"** (wajib, beat 7): dari layar 1 gulir ke bawah daftar makna sampai tombolnya terlihat, lalu ketuk (dalam keadaan sudah masuk akun).
- [ ] **3. Form "Tambah makna"** (wajib, beat 8): tahan di form kosong (Terjemahan Indonesia, Definisi, Kelas kata (opsional)), lalu ketik isian contoh dan perlihatkan tombol "Kirim usulan". **Jangan kirim formnya.** Isian contoh akan diberi label "contoh, tidak dikirim" di video.
- [ ] **4. Pesan setelah kirim "Admin meninjau dulu. Isi yang tayang belum berubah."** (opsional, beat 9): hanya kalau Tuan memang punya arti yang benar untuk diusulkan pada kata lain. Kalau tidak, teks ini digambar ulang dari ARB.

## Kalau layar tidak ada

- Layar 1 dan 2: digambar ulang dengan `engine/mockui.py` mengikuti tata letak `asset_library/images/04_verifikasi_detail_lemma.jpg` (judul MAKNA (2), nomor makna, ikon terverifikasi, tombol "+ Usulkan makna baru"), isi Buak dari API produksi, diberi label "Ilustrasi".
- Layar 3: form digambar ulang dari ARB (`suggestCategoryAddMeaning`, `suggestTranslationField`, `suggestDefinitionLabel`, `suggestDefinitionPlaceholder`, `suggestWordClassLabel`, `suggestPreSubmitContributorCta`), diberi label "Ilustrasi".
- Layar 4: chip "Admin meninjau dulu" dari ARB `suggestAfterSubmitQueued`.

## Privasi

Detail kata bisa menampilkan nama pengusul atau kontributor per makna ("oleh ...", "Diusulkan oleh ..."). Nama akun orang biasa diblur dan dibakar (`assets_meta.json` + `privacy.py burn`) sebelum masuk Git; "Dataset CSV" atau nama sumber kamus tidak perlu diblur. Jangan tampilkan notifikasi, avatar, atau data akun Tuan.
