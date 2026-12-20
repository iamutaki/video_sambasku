# Riwayat narasi

Arsip semua narasi video SambasKu, satu file Markdown per episode (`<episode>.md`, mis. `03_karya.md`). Gunanya: sebelum menulis narasi episode baru, pelajari dulu narasi sebelumnya (struktur, panjang, tempo, seruan Sambas, tagline, CTA), baru tulis naskah, lalu generate voice.

## Karakter narasi (wajib)
| Seruan | Kapan dipakai |
|---|---|
| `KEPROK ATUH!` | sebelum konten berakhir (menjelang CTA) |
| `BETUL APA BETUL?` | saat ingin konfirmasi ke penonton (episode lama: `BETUL TIDAK?`) |
| `INAMA SYUDUDU!` | hanya di titik balik before/after yang benar-benar penting: penyangkalan, atau setelah TAPI, NAMUN, KECUALI |
| `MAKOLI INI`, `ASKOLI MAKOLI INA INA NYA`, `MAKOLI INA NAK NGAPAKANNYA` | hanya untuk informasi paling menarik (before/after), bukan tiap info |
| Ajakan berkomentar | kalimat paling akhir narasi: pertanyaan terbuka yang mudah dijawab dan terkait topik episode, supaya penonton tertarik menulis komentar |

- **Hook wajib di detik 1 sampai 3 (aturan Tuan).** Kalimat pertama harus bikin penasaran: pertanyaan yang belum terjawab, pernyataan mengejutkan, atau situasi lucu yang belum selesai (mis. "Ape sih jambal ye?", "Aplikasi ini cuma nongkrong di HP kamu?"). Bukan salam, perkenalan, atau nama aplikasi. Sapaan "Warga Sambas sekalian" boleh menyusul sesudah hook. Jawaban hook baru diberikan di tengah atau akhir video (open loop), supaya orang bertahan sampai jawabannya muncul.
- **Kalimat berbahasa Sambas wajib dibaca dengan aksen dan logat Sambas (aturan Tuan, 06_pantun).** Pantun, dialog, atau contoh kalimat Sambas ditulis dalam ejaan Sambas (mis. *paggi*, *malli*, *daan*, *panton*) dan dibaca berlogat Sambas: konsonan ganda tegas, *a* akhir tetap *a*. Di ElevenLabs beri tag `[Sambas Malay accent]` dan generate ulang sampai pas; kalau tetap meleset, rekam baris itu dengan penutur Sambas.
- **Penutup wajib mengajak berkomentar.** Urutannya: `KEPROK ATUH!`, CTA ("Mari ... bersama SambasKu"), lalu kalimat terakhir berupa pertanyaan ke penonton. Pertanyaannya spesifik dan gampang dijawab dalam satu-dua kata atau satu pengalaman (mis. "Lagu Sambas apa yang paling kamu suka? Tulis di komentar ya!", "Kamu pernah ke tempat ini? Ceritakan di komentar!"), bukan pertanyaan umum seperti "bagaimana menurutmu?". Di video, pertanyaan ini tampil sebagai chip/teks di area aman sampai detik terakhir.
- **Nada manusiawi:** sapa penonton dengan "kamu", pakai kalimat sehari-hari, jelaskan aturan dengan aksi konkret ("pencet panah atas") dan angka sederhana (poin), bukan istilah sistem ("selisih", "ambang", "unique voters", "otomatis"). Pelajaran dari draf pertama 04_verifikasi yang terasa kaku.
- **Hemat seruan (masukan Tuan, 05_tambah_kata):** `INAMA SYUDUDU!` dan `ASKOLI`/`MAKOLI` hanya untuk poin yang benar-benar penting, yaitu titik balik before/after (kondisi lama vs yang baru, masalah vs solusi). Jangan ditaburkan di tiap info; episode tutorial langkah demi langkah boleh tanpa seruan itu sama sekali. Varian yang disetujui: sapaan "Warga Sambas sekalian", `BETUL APA BETUL?` untuk konfirmasi.
- Tulis seruan dengan huruf kapital, di baris sendiri atau dengan jeda sebelum dan sesudahnya.
- Seruan adalah tanda baca emosi: jangan dua seruan berdekatan, jangan di tengah kalimat fakta.
- Ejaan baku seruan mengikuti tabel ini (03_karya masih memakai "inama sududu"; episode baru memakai `INAMA SYUDUDU!`).

## Generate voice (ElevenLabs)
Nuansa diatur dari tiga tempat. Naskah di file episode tetap versi bersih; versi bertag ditulis di bagian "Naskah untuk ElevenLabs" episode itu.

1. **Model:** pakai model yang mendukung audio tag (Eleven v3, atau penerusnya kalau sudah ada di akunmu). Model lama tidak membaca tag dan bisa mengucapkan tag-nya.
2. **Suara:** pakai suara yang SAMA dengan episode sebelumnya (lihat frontmatter `audio`), supaya penonton mengenali narator. Kalau perlu membuat suara baru lewat Voice Design, deskripsikan: narator konten edukasi media sosial, bahasa Indonesia dengan logat Melayu Sambas (Kalimantan Barat), hangat, ceria, akrab seperti ngobrol dengan teman, tempo sedang, rekaman studio kering tanpa gema.
3. **Pengaturan:** stability di tengah (v3: "Natural"; "Creative" kalau ingin lebih ekspresif tapi kurang konsisten, hindari "Robust" karena tag kurang berpengaruh). Jangan tambah gema atau efek ruangan di ElevenLabs: gema sound card ditambahkan di `assemble.py`, dan suara harus kering supaya level musik dihitung benar.
4. **Cara menulis naskah untuk ElevenLabs:**
   - Emosi lewat tag di awal kalimat: `[warmly]`, `[cheerful]`, `[excited]`, `[curious]`, `[serious]`, `[dramatic]`, `[reassuring]`, `[pause]`. Satu tag per kalimat cukup; terlalu banyak tag membuat suara labil.
   - Penekanan lewat HURUF KAPITAL (seruan Sambas, angka penting).
   - Jeda lewat baris kosong (jeda panjang, dipakai di sekitar seruan) dan titik tiga `...` (jeda gantung).
   - Tag ditulis dalam bahasa Inggris; kalimatnya tetap bahasa Indonesia.
5. **Pengucapan istilah Sambas:** dengarkan dulu seruan (SYUDUDU, ASKOLI, KEPROK). Kalau salah ucap, buat Pronunciation Dictionary dengan aturan alias (mis. tulisan yang dieja sesuai bunyi), atau tulis ulang ejaannya di naskah ElevenLabs saja. Aturan alias peka huruf besar kecil, jadi buat untuk bentuk KAPITAL yang dipakai di naskah.
6. **Pilih take:** generate 2-3 kali, pilih yang seruannya paling hidup dan temponya mendekati 2 kata/detik. Unduh MP3/WAV kualitas tertinggi, simpan sebagai narasi di folder `input` episode.

## Alur episode baru
1. Baca semua file di folder ini, terutama bagian "Pola yang dipakai" dan "Catatan untuk episode berikutnya".
2. Tulis naskah baru di `<episode>.md` dengan frontmatter `status: draf`. Jaga panjang dan tempo mendekati episode sebelumnya (03_karya: 88 detik, 179 kata, sekitar 2 kata per detik), kecuali memang ingin berbeda.
3. Setelah naskah disetujui, generate voice dari bagian "Naskah" (satu kalimat per baris; jeda antarbaris jadi jeda bicara, tempat potongan adegan).
4. Setelah video jadi, lengkapi: waktu per kalimat (dari Whisper, `transcribe.py` + `capt.py` menulis `work/words.json`), audio, video, backsound, status.
5. Setelah posting, isi "Catatan untuk episode berikutnya" dengan apa yang berhasil dan yang tidak.

## Format file
Frontmatter: `episode`, `judul`, `fitur`, `tanggal`, `durasi_detik`, `jumlah_kata`, `tempo_kata_per_detik`, `audio`, `video`, `backsound`, `status` (`draf` / `voice jadi` / `video jadi` / `diposting`).
Bagian: `Naskah` (teks persis yang dibacakan, satu kalimat per baris), `Struktur dan waktu` (tabel waktu, beat, kalimat), `Pola yang dipakai`, `Istilah Sambas` (istilah lokal dan artinya), `Catatan untuk episode berikutnya`.

## Daftar episode
| Episode | Fitur | Durasi | Kata | Status |
|---|---|---|---|---|
| [03_karya](03_karya.md) | Karya (musik, film, buku) | 88 dtk | 179 | video jadi |
| [04_verifikasi](04_verifikasi.md) | Periksa Kata (voting, verifikasi) | 75 dtk | 175 | video jadi (v1) |
| [05_tambah_kata](05_tambah_kata.md) | Tambah Kata (usul kata baru) | 80 dtk | 194 | video jadi (v1) |
| [06_pantun](06_pantun.md) | Pantun (tulis 4 baris + cek rima, atau rekam suara; berbalas) | 102 dtk | 217 | video jadi (v1) |
