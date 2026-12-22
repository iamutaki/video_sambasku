# Panduan narasi

**Lokasi file (aturan Tuan, sejak 16, wajib):** naskah setiap episode ada di folder episodenya sendiri, `videos/<episode>/narasi.md` (mis. `videos/03_karya/narasi.md`), bersama `input/` dan `work/`, untuk episode lama maupun yang akan dibuat. Folder `narasi/` ini hanya berisi yang dipakai bersama: panduan ini (aturan, "Suara karakter", daftar episode), `check.py`, dan `voicestudio.py`. Jangan menaruh naskah episode di `narasi/`.

Gunanya riwayat: sebelum menulis narasi episode baru, pelajari dulu narasi sebelumnya (struktur, panjang, tempo, seruan Sambas, tagline, CTA), baru tulis naskah, lalu generate voice.

## Karakter narasi (wajib)
| Seruan | Kapan dipakai |
|---|---|
| `KEPROK ATUH!` | sebelum konten berakhir (menjelang CTA) |
| `BETUL APA BETUL?` | saat ingin konfirmasi ke penonton (episode lama: `BETUL TIDAK?`) |
| `INAMA SYUDUDU!` | hanya di titik balik before/after yang benar-benar penting: penyangkalan, atau setelah TAPI, NAMUN, KECUALI |
| `MAKOLI INI`, `ASKOLI MAKOLI INA INA NYA`, `MAKOLI INA NAK NGAPAKANNYA` | hanya untuk informasi paling menarik (before/after), bukan tiap info |
| Ajakan berkomentar | kalimat paling akhir narasi: pertanyaan terbuka yang mudah dijawab dan terkait topik episode, supaya penonton tertarik menulis komentar |

- **Hook wajib di detik 1 sampai 3 (aturan Tuan).** Kalimat pertama harus bikin penasaran: pertanyaan yang belum terjawab, pernyataan mengejutkan, atau situasi lucu yang belum selesai (mis. "Jambal itu apa sih?", "Aplikasi ini cuma nongkrong di HP kamu?"). Bukan salam, perkenalan, atau nama aplikasi. Sapaan tetap Gufron **"Muridku sekalian"** (sejak 14, menggantikan "Warga Sambas sekalian") boleh menyusul sesudah hook. Jawaban hook baru diberikan di tengah atau akhir video (open loop), supaya orang bertahan sampai jawabannya muncul.
- **Narasi berbahasa Indonesia santai (aturan Tuan, sejak 13 v2, wajib).** Semua kalimat narasi, termasuk dialog Ibnul, ditulis dalam bahasa Indonesia sehari-hari (*kamu*, *nggak*, *gimana*, *aja*), bukan bahasa atau logat Sambas. Alasannya: ElevenLabs belum bisa logat Sambas, hasilnya terdengar Melayu Pontianak atau Melayu Malaysia dan mengecewakan. Yang tetap Sambas hanya seruan khas (`INAMA SYUDUDU!`, `BETUL APA BETUL?`, `KEPROK ATUH!`), panggilan murid ke Gufron (*Ketua*, sejak 14; sebelumnya *Wak*), dan kata Sambas yang jadi pokok bahasan (lemma seperti *umbut*, *sunsong*). Pantun atau contoh kalimat Sambas tampil sebagai teks di layar; kalau harus dibacakan, rekam dengan penutur Sambas. Tag `[Sambas Malay accent]` tidak dipakai lagi.
- **Kalimat berbahasa Sambas (06 sampai 13 v1; sejak 13 v2 hanya untuk rekaman penutur Sambas).** Pantun, dialog, atau contoh kalimat Sambas ditulis dalam ejaan Sambas (mis. *paggi*, *malli*, *daan*, *panton*) dan dibaca berlogat Sambas: konsonan ganda tegas, dan bunyi mengikuti ejaan Tuan persis (pantun 06: *budaya*, *daan*; dialog 08: *bacenye*, *Jawabannye*, *agek*, *mane*, *balom tantu*). Jangan menebak aturan ejaan sendiri; tulis draf, lalu minta Tuan mengecek. Di ElevenLabs beri tag `[Sambas Malay accent]` dan generate ulang sampai pas; kalau tetap meleset, rekam baris itu dengan penutur Sambas.
- **Bunyi e = é (e taling), bukan e pepet (sejak 09; sejak 13 v2 hanya untuk rekaman penutur Sambas dan naskah lama).** Di kalimat Sambas, huruf e dibaca é seperti pada *sate* atau *enak*, terutama e yang menggantikan a: *kite*, *same*, *ape*, *mane*, *mertue*, *samekan*, *bacenye*, *agek*. Kalau dibaca e pepet (seperti *emas*), logatnya jadi Melayu Pontianak atau Melayu Malaysia. Caranya: naskah tampil dan caption tetap ejaan Tuan (tanpa tanda), tapi di naskah ElevenLabs e itu ditulis **é** (*kité*, *samékan*, *mertué*) dan diberi tag `[Sambas Malay accent, pronounce e as é]`. Saat menyusun naskah, daftar kata yang diberi é untuk dicek Tuan. Cek hasil generate dengan telinga; kalau masih terdengar pepet, generate ulang atau rekam dengan penutur Sambas.
- **`BETUL APA BETUL?` dan `KEPROK ATUH!` tidak berdempetan (aturan Tuan, sejak 14, wajib).** Keduanya seruan puncak dengan suara penonton; kalau berurutan langsung (episode 12 dan 13), nuansanya menumpuk dan terasa seperti satu teriakan panjang. Taruh `BETUL APA BETUL?` tepat setelah klaim terkuat di tengah isi (mis. janji atau bukti utama), lalu beri minimal satu babak isi (sekitar 3 kalimat atau 10 detik) sebelum `KEPROK ATUH!` yang menjelang CTA. Saat menyusun naskah, cek jaraknya; tabel visual mencatat jarak beat keduanya.
- **Sapaan tetap Gufron: "Muridku sekalian" (aturan Tuan, sejak 14, wajib).** Gufron tampil sebagai guru; sebaliknya murid (lawan bicara dan karakter lain) memanggil Gufron **"Ketua"** (aturan Tuan, sejak 14; sebelumnya "Wak"). Sapaannya ke penonton "Muridku sekalian" (menggantikan "Warga Sambas sekalian" di 03 sampai 13), dipakai sekali sesudah hook. Ajakan seperti "Warga Sambas, ayo ..." di tengah atau penutup tetap boleh.
- **Narasi banyak orang (aturan Tuan, sejak 14).** Selain presenter dan lawan bicara, karakter lain (Baim, Napi, Santri, Arman) boleh bersuara saat mereka memerankan sesuatu di cerita (mis. empat sumber dana). Aturannya: satu baris pendek per kemunculan (3 sampai 9 kata), label nama kapital (`BAIM:`), satu karakter satu suara (isi tabel "Suara karakter" `narasi/README.md` sebelum generate). Roll call (beberapa karakter memperkenalkan diri berurutan) dihitung satu giliran, jadi tidak melanggar batas 3 kali pindah pembicara; di luar roll call batas itu tetap. Pertanyaan komentar penutup boleh dibawakan karakter lain. Visual: bust masuk dari kiri bergantian dengan gelembung bernama, mulut mengikuti suara (`speakers.py` dengan banyak suara), yang bicara tidak ikut kerumunan.
- **Gufron sang guru, murid ikut terlibat (aturan Tuan, sejak 14).** Saat Gufron menjelaskan (biaya, aturan, langkah), sisipkan 2 sampai 4 selaan murid (Ibnul, Baim, Napi, Santri, Arman): pertanyaan pendek atau tebakan yang ada di kepala penonton ("Apple, Ketua?", "Makin tinggi, makin besar?"), lalu Gufron menjawab. Selaan 2 sampai 5 kata, murid memanggil "Ketua", tidak lebih dari 3 kali pindah pembicara berturut-turut, dan sebarkan selaan ke beberapa murid (jangan satu orang terus). Penjelasan panjang tanpa selaan lebih dari sekitar 4 kalimat = tanda perlu murid.
- **Nuansa: lucu, kocak, memancing jari dan pikiran untuk berkomentar (aturan Tuan, sejak 14, wajib).** Narasi SambasKu bukan iklan atau ceramah. Setiap naskah punya minimal 3 momen lucu, tersebar (bukan menumpuk di akhir), dan fakta tetap benar. Alat yang dipakai:
  - **Tebakan konyol murid** yang salah tapi masuk akal ("Ketua jual sawah, ya?"), lalu Gufron membalas singkat ("Sawah aman!").
  - **Plesetan dan permainan kata** dari isi episode (Apple jadi "apel mahal").
  - **Pengakuan jujur yang lucu** dan celetukan pendek ("Kayak aku!"), termasuk menertawakan kekurangan sendiri tanpa menyalahkan orang.
  - **Visual lelucon** di detik yang sama (papan DIJUAL dilempar, apel berlabel harga raksasa) + SFX lelucon (`boing`, `scratch`).
  - **Pertanyaan komentar yang memancing**: adu pilihan A atau B, tebakan, atau pengalaman pribadi yang bisa dijawab satu kata dan membuat orang ingin membela jawabannya ("Warung kopi atau toko emas, mana duluan jadi sponsor?"), bukan pertanyaan umum.
  - Batas: humor tidak merendahkan orang, suku, agama, atau budaya; tidak mengejek penutur yang salah ejaan; tidak membuat klaim palsu demi lucu.
- **Penutup wajib mengajak berkomentar.** Urutannya: `KEPROK ATUH!`, CTA ("Mari ... bersama SambasKu"), lalu kalimat terakhir berupa pertanyaan ke penonton. Pertanyaannya spesifik dan gampang dijawab dalam satu-dua kata atau satu pengalaman (mis. "Lagu Sambas apa yang paling kamu suka? Tulis di komentar ya!", "Kamu pernah ke tempat ini? Ceritakan di komentar!"), bukan pertanyaan umum seperti "bagaimana menurutmu?". Di video, pertanyaan ini tampil sebagai chip/teks di area aman sampai detik terakhir.
- **Presenter bersemangat menggebu-gebu (masukan Tuan, setelah 07).** Kalimat pendek berenergi, tanda seru di momen penting, pertanyaan retoris, pola tiga ketukan; bagian fakta boleh lebih tenang sebagai kontras. Detail di `SKILL.md` bagian "Presenter bersemangat".
- **Penonton ikut menjawab (wajib tertulis di naskah).** Setiap `BETUL APA BETUL?` langsung diikuti baris `PENONTON: BETULLL!` di bagian Naskah; momen heboh lain boleh diberi `PENONTON: (sorak + tepuk tangan)`, `PENONTON: Wooow!`, `PENONTON: Ooooh!`. Baris `PENONTON:` tidak dihitung kata dan tidak dibaca narator. Di naskah ElevenLabs, kalimat sebelumnya diberi `[long pause]` + baris kosong (sekitar 1,5 detik), lalu prompt suara penontonnya ditulis di blok "Suara penonton (ElevenLabs Sound Effects)". Detail di `SKILL.md` bagian "Suara penonton".
- **Nada manusiawi:** sapa penonton dengan "kamu", pakai kalimat sehari-hari, jelaskan aturan dengan aksi konkret ("pencet panah atas") dan angka sederhana (poin), bukan istilah sistem ("selisih", "ambang", "unique voters", "otomatis"). Pelajaran dari draf pertama 04_verifikasi yang terasa kaku.
- **Hemat seruan (masukan Tuan, 05_tambah_kata):** `INAMA SYUDUDU!` dan `ASKOLI`/`MAKOLI` hanya untuk poin yang benar-benar penting, yaitu titik balik before/after (kondisi lama vs yang baru, masalah vs solusi). Jangan ditaburkan di tiap info; episode tutorial langkah demi langkah boleh tanpa seruan itu sama sekali. Varian yang disetujui: sapaan tetap Gufron "Muridku sekalian" (sejak 14; sebelumnya "Warga Sambas sekalian"), `BETUL APA BETUL?` untuk konfirmasi.
- Tulis seruan dengan huruf kapital, di baris sendiri atau dengan jeda sebelum dan sesudahnya.
- Seruan adalah tanda baca emosi: jangan dua seruan berdekatan, jangan di tengah kalimat fakta.
- Ejaan baku seruan mengikuti tabel ini (03_karya masih memakai "inama sududu"; episode baru memakai `INAMA SYUDUDU!`).

- **Ekspresi "DEMNNNN BRO!!!!" (mulai 09, permintaan Tuan).** Gufron (selalu Gufron, aturan Tuan sejak 10) boleh berseru `DEMNNNN BRO!!!!` sekali per video saat kesal atau terheran-heran (angka mengejutkan, cara lama yang ribet, tebakan meleset). Tulis persis di baris sendiri; Kalau Gufron presenter, tulis sebagai baris presenter; kalau Gufron lawan bicara, beri label `GUFRON:`. Tag ElevenLabs `[frustrated]` atau `[shocked]`. Jangan dalam 5 detik dari `INAMA SYUDUDU!`. Detail visual di `SKILL.md` bagian "Presenter".
- **Dua suara untuk momen tertentu (masukan Tuan, setelah 07).** Boleh 2 sampai 4 momen per video berupa dialog presenter dengan lawan bicara (hook pertanyaan, keberatan sebelum `INAMA SYUDUDU!`, celetukan punchline, atau pertanyaan komentar). Di naskah, baris lawan bicara diberi label nama karakternya (mis. `IBNUL:`); baris tanpa label = presenter. Peran dicatat di frontmatter (`presenter: gufron`, `lawan: ibnul`). Naskah sebelum 09 memakai label `TOKOH2:`. Tiap giliran lawan bicara paling banyak 2 baris pendek. Detail visual ada di `SKILL.md` bagian "Narasi dua suara". **Pembagian peran (aturan Tuan, sejak 08):** kalau narasinya dua orang, Gufron (tetua berpeci) menjadi presenter (membawakan baris narator dengan suara narator biasa), dan Ibnul menjadi lawan bicara yang membawakan baris `IBNUL:` (suara kedua). Daftar karakter: `SKILL.md` bagian "Karakter (pemeran)". Lawan bicara yang lebih muda memanggil presenter "Wak", bukan sebaliknya.

- **Durasi 60 sampai 90 detik, naskah 150 sampai 180 kata (aturan Tuan, sejak 10).** Hitung kata sebelum generate voice. Kalau lebih, pangkas kalimat yang mengulang, atau pecah jadi seri ("Bagian 1/2"). Detail di `SKILL.md` "Kualitas video".
- **Akhir menyambung ke awal (loop, sejak 10).** Pertanyaan komentar di kalimat terakhir ditulis supaya mengalir ke kalimat pembuka (mis. diakhiri dengan topik yang jadi pertanyaan hook), jadi video terasa berulang mulus.
- **Satu karakter, satu suara (sejak 10).** Pakai suara tetap per karakter di tabel "Suara karakter" di bawah; dua karakter dalam satu video tidak boleh bersuara sama.

## Suara karakter
Isi nama suara ElevenLabs (Voice Library / voice ID) yang dipakai tetap untuk setiap karakter. Kosong = belum dipilih Tuan: tanyakan sebelum generate.

| Karakter | Suara ElevenLabs | Catatan |
|---|---|---|
| Gufron | **mamaguf** (suara narator 03 sampai 12) | presenter dan penjelas; tetua, hangat, menggebu. Ditetapkan Tuan (2026-12-22): yang menjelaskan selalu suara mamaguf |
| Ibnul | suara lawan bicara 08 dan 09 | bahasa Indonesia santai (sejak 13 v2) |
| Baim | (belum dipilih) | jenaka |
| Napi | (belum dipilih) | semangat |
| Santri | (belum dipilih) | polos, sopan |
| Arman | (belum dipilih) | santai, sedikit sok tahu |
| Enggar | (belum dipilih) | kalem, sopan, sedikit cemas lalu lega; lawan dominan di 16 |
| Rino | (belum dipilih; dipakai di 15) | programmer muda, santai, cepat panik lalu cepat semangat |

## Generate voice (ElevenLabs)
Nuansa diatur dari tiga tempat. Naskah di file episode tetap versi bersih; versi bertag ditulis di bagian "Naskah untuk ElevenLabs" episode itu.

1. **Model:** pakai model yang mendukung audio tag (Eleven v3, atau penerusnya kalau sudah ada di akunmu). Model lama tidak membaca tag dan bisa mengucapkan tag-nya.
2. **Suara:** pakai suara yang SAMA dengan episode sebelumnya (lihat frontmatter `audio`), supaya penonton mengenali narator. Kalau perlu membuat suara baru lewat Voice Design, deskripsikan: narator konten edukasi media sosial, bahasa Indonesia santai dengan logat netral (bukan logat Melayu), hangat, ceria, akrab seperti ngobrol dengan teman, tempo sedang, rekaman studio kering tanpa gema.
3. **Pengaturan:** stability di tengah (v3: "Natural"; "Creative" kalau ingin lebih ekspresif tapi kurang konsisten, hindari "Robust" karena tag kurang berpengaruh). Jangan tambah gema atau efek ruangan di ElevenLabs: gema sound card ditambahkan di `assemble.py`, dan suara harus kering supaya level musik dihitung benar.
4. **Cara menulis naskah untuk ElevenLabs:**
   - Emosi lewat tag di awal kalimat: `[warmly]`, `[cheerful]`, `[excited]`, `[curious]`, `[serious]`, `[dramatic]`, `[reassuring]`, `[pause]`. Satu tag per kalimat cukup; terlalu banyak tag membuat suara labil.
   - Penekanan lewat HURUF KAPITAL (seruan Sambas, angka penting).
   - Jeda lewat baris kosong (jeda panjang, dipakai di sekitar seruan) dan titik tiga `...` (jeda gantung).
   - Tag ditulis dalam bahasa Inggris; kalimatnya tetap bahasa Indonesia.
5. **Pengucapan istilah Sambas:** dengarkan dulu seruan (SYUDUDU, ASKOLI, KEPROK). Kalau salah ucap, buat Pronunciation Dictionary dengan aturan alias (mis. tulisan yang dieja sesuai bunyi), atau tulis ulang ejaannya di naskah ElevenLabs saja. Aturan alias peka huruf besar kecil, jadi buat untuk bentuk KAPITAL yang dipakai di naskah.
6. **Dua template, jangan tertukar (aturan Tuan, sejak 11):** setiap naskah punya dua bagian siap tempel:
   - `## Naskah untuk ElevenLabs`: dengan tag emosi `[...]` dan label pembicara (`Mamaguf:`, `Ibnul:`), untuk Text to Dialogue. Label = nama suara ElevenLabs yang dipakai (penjelas selalu `Mamaguf:`, sejak 13; naskah sampai 12 memakai `Narrator:`). Suara tetap dipilih di dropdown setiap baris giliran: labelnya hanya penanda, bukan pemilih suara, jadi cek tiap baris Mamaguf memang memakai suara mamaguf sebelum generate.
   - `## Naskah untuk VoiceStudio` (aplikasi lokal): VoiceStudio membacakan isi kurung siku dan label pembicara sebagai kata, jadi versi ini tanpa keduanya, satu blok kode per giliran pembicara (tempel satu blok dengan suara karakter itu, urut dari atas). Emosi dan logat diatur dari pilihan suara atau preset di aplikasinya; ejaan é, KAPITAL, dan baris kosong tetap.
   Versi VoiceStudio dibuat otomatis, jangan diketik atau diedit tangan: `python3 narasi/voicestudio.py videos/NN_nama/narasi.md` (tulis ulang setiap kali naskah ElevenLabs berubah; `--print` untuk melihat saja).
7. **Naskah dua suara:** pakai fitur dialog multi-pembicara ElevenLabs (Text to Dialogue di v3) dengan suara narator yang sama dan satu suara tetap untuk lawan bicara, supaya jeda antar-pembicara alami. Kalau tidak tersedia, generate per pembicara lalu gabungkan, dan simpan juga file per pembicara di `input` supaya gerak mulut bisa dipisah.
7. **Pilih take:** generate 2-3 kali, pilih yang seruannya paling hidup dan temponya mendekati 2 kata/detik. Unduh MP3/WAV kualitas tertinggi, simpan sebagai narasi di folder `input` episode.

## Alur episode baru
1. Baca narasi episode sebelumnya (`videos/*/narasi.md`, minimal dua terbaru), terutama bagian "Pola yang dipakai" dan "Catatan untuk episode berikutnya".
1. Kalau folder episode sudah ada di `content_video/videos/<episode>/`, pelajari dulu semua screenshot/rekaman di sana (lembar kontak), lalu alur fitur di `mobile/lib/features/`, baru riset sumber luar. Angka di screenshot = fakta utama; sumber luar untuk melengkapi dan cek silang. Tabel visual hanya memakai layar yang ada.
2. Tulis naskah baru di `videos/<episode>/narasi.md` dengan frontmatter `status: draf`. `python engine/new_episode.py <episode> "Judul"` membuat kerangkanya; kalau folder episode sudah ada (mis. hanya berisi `input/`), perintah itu tetap menambahkan `narasi.md` tanpa menimpa apa pun. Jaga panjang dan tempo mendekati episode sebelumnya (03_karya: 88 detik, 179 kata, sekitar 2 kata per detik), kecuali memang ingin berbeda. **Anggaran kata ikut format voice (sejak 16):** satu take utuh sekitar 2,0 kata/dtk (14: 170 kata = 83,4 dtk), klip per baris sekitar 1,75 kata/dtk (15: 180 kata = 103,5 dtk, terpaksa dipercepat 1,12x). Target 85 dtk: satu take maksimal 175 kata, klip per baris maksimal 150 kata. Klaim publik (rilis, URL, domain, angka) dibuktikan dengan perintah (`gh`, `curl`, `dig`) dan dicatat di tabel Fakta sebelum naskah final. Detail di SKILL.md "Pelajaran 14 dan 15".
2. Jalankan `python3 narasi/check.py videos/<episode>/narasi.md` (jumlah kata, BETUL/PENONTON, jarak BETUL dan KEPROK, sinkron VoiceStudio, tanpa em/en dash). FAIL diperbaiki dulu; WARN diperbaiki atau dijelaskan di "Catatan untuk Tuan".
3. Setelah naskah disetujui, generate voice dari bagian "Naskah" (satu kalimat per baris; jeda antarbaris jadi jeda bicara, tempat potongan adegan).
4. Setelah video jadi, lengkapi: waktu per kalimat (dari Whisper, `transcribe.py` + `capt.py` menulis `work/words.json`), audio, video, backsound, status.
5. Setelah posting, isi "Catatan untuk episode berikutnya" dengan apa yang berhasil dan yang tidak.

## Format file
Frontmatter: `episode`, `judul`, `fitur`, `tanggal`, `durasi_detik`, `jumlah_kata`, `tempo_kata_per_detik`, `audio`, `video`, `backsound`, `status` (`draf` / `voice jadi` / `video jadi` / `diposting`).
Bagian: `Naskah` (teks persis yang dibacakan, satu kalimat per baris), `Struktur dan waktu` (tabel waktu, beat, kalimat), `Pola yang dipakai`, `Istilah Sambas` (istilah lokal dan artinya), `Catatan untuk episode berikutnya`.

## Daftar episode
| Episode | Fitur | Durasi | Kata | Status |
|---|---|---|---|---|
| [03_karya](../videos/03_karya/narasi.md) | Karya (musik, film, buku) | 88 dtk | 179 | video jadi |
| [04_verifikasi](../videos/04_verifikasi/narasi.md) | Periksa Kata (voting, verifikasi) | 75 dtk | 175 | video jadi (v1) |
| [05_tambah_kata](../videos/05_tambah_kata/narasi.md) | Tambah Kata (usul kata baru) | 80 dtk | 194 | video jadi (v1) |
| [06_pantun](../videos/06_pantun/narasi.md) | Pantun (tulis 4 baris + cek rima, atau rekam suara; berbalas) | 102 dtk | 217 | video jadi (v1) |
| [07_eksplorasi](../videos/07_eksplorasi/narasi.md) | Eksplorasi (tur 12 fitur) + Ensiklopedia (tradisi Ngamping) | 92 dtk | 202 | video jadi (v1) |
| [08_data_dan_statistik](../videos/08_data_dan_statistik/narasi.md) | Data & Statistik (Open Data Sambas) + dialog Gufron dan Ibnul | 123 dtk | 230 | video jadi v1 |
| [09_kenapa_sambas](../videos/09_kenapa_sambas/narasi.md) | Buat apa aplikasi tentang Sambas? (jawaban untuk yang meremehkan) | 129 dtk | 270 | video jadi v1 |
| [10_bukan_fomo](../videos/10_bukan_fomo/narasi.md) | SambasKu cuma FOMO ikut tren AI? Cek jejaknya dari 2019 | 136 dtk | 213 | video jadi v2 |
| [11_usulkan_karya](../videos/11_usulkan_karya/narasi.md) | Usulkan Karya (warga mengisi katalog lagu, film, buku) | 86 dtk | 179 | video jadi v1 |
| [12_layanan_publik](../videos/12_layanan_publik/narasi.md) | Layanan Publik: nomor ambulans masih kosong, ajakan mengusulkan | 75 dtk | 153 | video jadi |
| [13_ajakan_periksa](../videos/13_ajakan_periksa/narasi.md) | Periksa Kata: ribuan makna antre, ajakan memeriksa (Sudah pas / Perlu dicek ulang) | 84 dtk | 178 | video jadi |
| [14_siapa_yang_bayar](../videos/14_siapa_yang_bayar/narasi.md) | Transparansi dana: akun developer Google dan Apple, server dan domain; tiga penjaga: donasi, Baleho, sponsor; slot "Didukung oleh" masih kosong | 85,8 | 170 | v1 dirender |
| [15_open_source](../videos/15_open_source/narasi.md) | Open source: kode aplikasi, web, API terbuka (GPL v3), dataset kosakata SQLite (CC BY-SA 4.0), Kamus Bahasa Sambas PDF (rilis v8 di GitHub, pipeline otomatis); kredit "Warga Sambas"; Rino dominan | 90,5 dtk | 180 | video v1 |
| [16_bejelujor](../videos/16_bejelujor/narasi.md) | Bejelujor, aplikasi silsilah keluarga: akses dari Eksplorasi, Mode Lokal dan Cloud, kolaborasi (Editor/Pembaca, khusus Cloud), tambah relasi (tahan kartu atau tombol tambah), Export/Impor GEDCOM; Enggar dominan | perkiraan 87-91 dtk | 152 | draf |
