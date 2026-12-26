# Requirement episode 24: Nemu tulisan Sambas yang nggak kamu paham?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `ruang_diskusi_form.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa 25 Desember 2026. Ada 1 berkas MP3 di `input/asli/` dengan total durasi mentah 90,5 detik. Semua bisa dibaca sampai akhir. Isi dialog dan urutan rekaman masih perlu diperiksa. Belum ada gambar atau rekaman layar di `input/`.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca. Pakai akun uji yang sudah masuk (form dan balasan wajib login).

- [x] **1. Beranda Kamus, chip "Ruang Diskusi"** (wajib, beat 2): baris chip terlihat jelas, lalu ketuk "Ruang Diskusi". Berkas: `input/tempel_2026-12-26_01-47-22.png`.
- [x] **2. Hub "Diskusi" dengan dua tab** (wajib, beat 3): segmen "Chat" dan "Ruang Diskusi" terlihat; pindah dari Chat ke Ruang Diskusi sekali. Berkas: `input/tempel_2026-12-26_01-47-27.png`.
- [x] **3. "Mulai thread baru…" dan form "Mulai diskusi"** (wajib, beat 4 dan 6): ketuk "Mulai thread baru…", tampilkan kolom "Deskripsi", "Rekam suara (opsional)", dan "Foto (opsional, maks 4)". Ketik satu pertanyaan contoh, tambahkan satu foto benda biasa (bukan dokumen pribadi), lalu tekan "Rekam suara" dan rekam 2 sampai 3 detik sampai muncul "Rekaman siap". **Jangan kirim** (supaya tidak ada thread uji yang tayang ke warga). Berkas: `input/tempel_2026-12-26_01-47-30.png`, `input/tempel_2026-12-26_01-47-34.png`.
- [x] **4. Halaman "Bantuan Saya"** (wajib, beat 7): dari ikon papan klip di header tab Ruang Diskusi. Berkas: `input/tempel_2026-12-26_01-47-38.png`.
- [x] **5. Peringatan di Chat** (wajib, beat 10): tab Chat dengan teks "Chat ini publik. Jangan kirim data pribadi." terlihat. Cukup bagian peringatan dan kolom "Tulis pesan…"; isi obrolan warga tidak perlu ikut. Berkas: `input/tempel_2026-12-26_01-47-27.png`.
- [x] **6. Satu thread dengan balasan suara** (opsional, beat 6): detail thread yang punya balasan rekaman suara, untuk menunjukkan "Rekam balasan suara". Kalau tidak ada, kartu balasan digambar ulang. Berkas: `input/tempel_2026-12-26_01-47-46.png`, `input/tempel_2026-12-26_01-47-42.png`.

## Kalau layar tidak ada
Kartu balasan (teks dan suara) dan halaman "Bantuan Saya" digambar ulang vektor dengan teks persis dari ARB, dan itu dicatat saat produksi. Form "Mulai diskusi" sebaiknya direkam, karena itu inti episode.

## Privasi
Ruang Diskusi dan Chat berisi nama, foto profil, dan tulisan warga sungguhan. Di semua rekaman: nama dan foto profil warga diblur, isi pesan warga tidak dibesarkan dengan loupe dan tidak dibacakan (`assets_meta.json` + `privacy.py burn` sebelum commit, repo publik). Foto contoh di form jangan berisi dokumen, wajah, atau alamat.
