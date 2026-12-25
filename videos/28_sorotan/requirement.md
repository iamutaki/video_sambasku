# Requirement episode 28: Kamus bisa FYP?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `sorotan_kartu.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa 25 Desember 2026. Ada 1 berkas MP3 di `input/asli/` dengan total durasi mentah 105,4 detik. Semua bisa dibaca sampai akhir. Isi dialog dan urutan rekaman masih perlu diperiksa. Belum ada gambar atau rekaman layar di `input/`.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Kartu Sorotan sedang terisi (cek 2026-12-24: lima tab berisi 10 baris, "Dikomentari" kosong), jadi rekam secepatnya.

- [ ] **1. Beranda Kamus sampai kartu "Sorotan"** (wajib, beat 2): mulai dari atas beranda, gulir pelan sampai kartu "Sorotan" dengan baris chip tab terlihat utuh. Tahan 2 detik.
- [ ] **2. Tab "Terpopuler" di kartu** (wajib, beat 3): tab pertama, tahan 2 detik supaya baris peringkat 1 dan "× dibuka" terbaca.
- [ ] **3. Geser isi kartu: "Baru", "Dikomentari", "Usulan"** (wajib, beat 5): geser isi kartu dengan jari (bukan ketuk chip) satu per satu, tahan sekitar 1,5 detik di tiap tab. "Dikomentari" yang masih "Belum ada data" tetap direkam.
- [ ] **4. Tab "Dicari warga" lalu ketuk satu baris** (wajib, beat 7): ketuk chip "Dicari warga", tahan, lalu ketuk satu baris sampai form usulan terbuka dengan kata itu sudah terisi. **Jangan kirim** formnya. Pilih baris yang kata-katanya sopan.
- [ ] **5. Tab "Perlu dicek" lalu ketuk satu baris** (wajib, beat 8): ketuk chip "Perlu dicek", tahan, lalu ketuk satu baris sampai halaman kata terbuka dengan maknanya difokuskan; gulir sedikit sampai tombol vote makna terlihat. Tidak perlu menekan vote.
- [ ] **6. Halaman penuh "Sorotan" + "Atur tampilan"** (wajib, beat 9): kembali ke beranda, ketuk judul "Sorotan" di kartu, tunggu halaman "Sorotan 24 jam terakhir", ketuk ikon pengaturan di kanan atas, lembar "Atur tampilan" naik, pilih "7 hari terakhir", lalu tunggu judulnya berganti "Sorotan 7 hari terakhir". Sesudahnya boleh dikembalikan ke 24 jam.

## Kalau layar tidak ada
Feed video di hook, popcorn, sandal jepit, papan tugas, papan peringkat, dan peta pin selalu digambar ulang vektor (tanpa logo aplikasi medsos sungguhan). Kalau rekaman 3 atau 6 tidak ada, chip tab dan lembar "Atur tampilan" bisa digambar ulang dengan teks persis ARB, dan itu dicatat saat produksi. Rekaman 1, 2, 4, dan 5 sebaiknya ada, karena itu inti episode (jawaban hook dan dua tab yang menunggu bantuan).

## Privasi
Isi Sorotan hanya kata kamus dan kata yang dicari warga, tanpa nama. Tetap periksa sebelum merekam: kalau di "Dicari warga" atau "Perlu dicek" tampil kata kasar atau isian yang terlihat seperti nama orang, jangan ketuk baris itu (agent juga tidak membesarkannya dengan loupe). Halaman kata yang dibuka bisa memuat nama pengusul atau komentar: diblur (`assets_meta.json` + `privacy.py burn` sebelum commit, repo publik).
