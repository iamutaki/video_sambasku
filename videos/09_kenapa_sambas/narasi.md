---
episode: 09_kenapa_sambas
judul: "Buat apa aplikasi tentang Sambas? Jawaban untuk yang meremehkan"
fitur: SambasKu secara umum (kamus + usul kata, Eksplorasi, ekosistem open source GitHub)
tanggal: 2026-12-21
durasi_detik: 128.70 (12 klip ElevenLabs digabung, jeda untuk suara penonton)
jumlah_kata: 270
tempo_kata_per_detik: 2.1 (270 kata / 128,7 dtk termasuk jeda penonton)
audio: videos/09_kenapa_sambas/input/narasi_09.wav (gabungan klip di input/ElevenLabs_Creative_Agent_Generations; per pembicara di work/voice_main.wav dan work/voice_lawan.wav)
video: videos/09_kenapa_sambas/work/SambasKu Kenapa Sambas v1.mp4 (+ captions, cover)
backsound: sambas_kote_budaye.mp3 (izin: belum)
presenter: gufron
lawan: ibnul
status: video jadi v1
---

# Buat apa aplikasi tentang Sambas? Jawaban untuk yang meremehkan

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (suara narator biasa). `IBNUL:` = lawan bicara, dibawakan **Ibnul** (suara kedua, logat Sambas). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata). Hook (baris 1-2) = komentar meremehkan yang dibacakan dengan nada sinis.

Buat apa bikin aplikasi tentang Sambas?
Emang siapa yang mau belajar bahasa Sambas? Emang ada apa di Sambas?
IBNUL: DEMNNNN BRO!!!!
IBNUL: Usah samekan sudut pandang kite dengan sudut pandang urang yang penasaran dengan sambas!

Komentar seperti ini sering muncul. Kita jawab satu per satu.
Siapa yang mau belajar bahasa Sambas? Banyak!
Banyak orang datang ke Sambas: perantau yang bekerja di sini, guru dan tenaga kesehatan yang bertugas di desa, wisatawan yang penasaran.
Ada juga menantu dari luar yang mau akrab dengan mertua.
IBNUL: Biar daan salah paham agek dengan mertue!
PENONTON: (tertawa)
Di SambasKu ada kamus bahasa Sambas, lengkap dengan arti dan cara bacanya.
Kata yang belum ada, warga sendiri yang mengusulkan dan memeriksa.

Ada apa di Sambas? Buka tab Eksplorasi.
Wisata, kuliner khas, usaha warga, acara, sampai karya musik dan film anak Sambas.
Ada juga ensiklopedia sejarah dan tradisi, berbalas pantun, sampai data tiap kecamatan.

Lalu, buat apa aplikasinya?
Supaya bahasa dan budaya Sambas tidak cuma tersimpan di ingatan, tapi tercatat dan bisa dipakai siapa saja.
Tapi SambasKu bukan aplikasi milik satu orang.
INAMA SYUDUDU!
PENONTON: Ooooh!
SambasKu itu open source. Kode aplikasinya terbuka di GitHub, siapa pun boleh melihat dan ikut memperbaiki.
Data wilayah, tempat, dan kuliner juga terbuka, boleh dipakai ulang asal menyebut sumbernya.
Manfaatnya? Semua bisa diperiksa bersama, dan tidak hilang walau pembuatnya berhenti. Siapa pun bisa melanjutkan.
Jadi bahasa, budaya, dan cerita Sambas dijaga bersama, oleh warganya sendiri.

Orang luar boleh bilang Sambas kecil. Bagi kita, Sambas itu rumah.
Rumah sendiri, kita yang jaga. BETUL APA BETUL?
PENONTON: BETULLL!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cari SambasKu, lalu mulai dari satu kata Sambas yang kamu tahu.
Kata Sambas apa yang paling susah diterjemahkan? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Pakai **Text to Dialogue** (Eleven v3) atau generate per baris seperti 08 (lebih mudah dipilih take-nya). **Narrator** = suara narator yang sama dengan 03 sampai 08, dibawakan Gufron di layar. **Ibnul** = suara kedua yang dipakai lawan bicara di 08, berlogat Sambas.

Presenter **menggebu-gebu** (lihat `SKILL.md` "Presenter bersemangat"). Dua baris hook dibaca **sinis dan meremehkan**, seperti menirukan komentar orang, lalu `DEMNNNN BRO!!!!` meledak kesal (panjangkan "DEMNNNN"). Baris IBNUL berbahasa Sambas dibaca persis sesuai ejaan Tuan. Baris `PENONTON:` tidak masuk dialog: setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik), setelah lelucon mertua, INAMA, dan KEPROK cukup baris kosong.

```
Narrator: [mocking] [sarcastic] Buat apa bikin aplikasi tentang Sambas?
Narrator: [mocking] Emang siapa yang mau belajar bahasa Sambas? [scoffs] Emang ada apa di Sambas?
Ibnul: [frustrated] [shouting] DEMNNNN BRO!!!!
Ibnul: [Sambas Malay accent, pronounce e as é] [passionate] Usah samékan sudut pandang kité dengan sudut pandang urang yang penasaran dengan Sambas!

Narrator: [warmly] Komentar seperti ini sering muncul. [confident] Kita jawab satu per satu.
Narrator: [curious] Siapa yang mau belajar bahasa Sambas? [excited] Banyak!
Narrator: [storytelling] Banyak orang datang ke Sambas: perantau yang bekerja di sini, guru dan tenaga kesehatan yang bertugas di desa, wisatawan yang penasaran.
Narrator: [playfully] Ada juga menantu dari luar yang mau akrab dengan mertua.
Ibnul: [Sambas Malay accent, pronounce e as é] [laughs] Biar daan salah paham agék dengan mertué!

Narrator: [enthusiastic] Di SambasKu ada kamus bahasa Sambas, lengkap dengan arti dan cara bacanya.
Narrator: [proud] Kata yang belum ada, warga sendiri yang mengusulkan dan memeriksa.

Narrator: [curious] Ada apa di Sambas? [energetic] Buka tab Eksplorasi.
Narrator: [excited] Wisata, kuliner khas, usaha warga, acara, sampai karya musik dan film anak Sambas.
Narrator: [excited] Ada juga ensiklopedia sejarah dan tradisi, berbalas pantun, sampai data tiap kecamatan.

Narrator: [serious] Lalu, buat apa aplikasinya?
Narrator: [sincere] Supaya bahasa dan budaya Sambas tidak cuma tersimpan di ingatan, tapi tercatat dan bisa dipakai siapa saja.
Narrator: [mysterious] Tapi SambasKu bukan aplikasi milik satu orang.
Narrator: [dramatic] INAMA SYUDUDU!

Narrator: [excited] SambasKu itu open source. [confident] Kode aplikasinya terbuka di GitHub, siapa pun boleh melihat dan ikut memperbaiki.
Narrator: [enthusiastic] Data wilayah, tempat, dan kuliner juga terbuka, boleh dipakai ulang asal menyebut sumbernya.
Narrator: [curious] Manfaatnya? [confident] Semua bisa diperiksa bersama, dan tidak hilang walau pembuatnya berhenti. Siapa pun bisa melanjutkan.
Narrator: [sincere] Jadi bahasa, budaya, dan cerita Sambas dijaga bersama, oleh warganya sendiri.

Narrator: [warmly] Orang luar boleh bilang Sambas kecil. [proud] Bagi kita, Sambas itu rumah.
Narrator: [passionate] Rumah sendiri, kita yang jaga. [playfully] BETUL APA BETUL? [long pause]


Narrator: [shouting] KEPROK ATUH!

Narrator: [energetic] Cari SambasKu, lalu mulai dari satu kata Sambas yang kamu tahu.
Narrator: [curious] Kata Sambas apa yang paling susah diterjemahkan? [cheerful] Tulis di komentar ya!
```

### Suara penonton
Pakai rekaman yang sudah ada di `asset_library/sfx/samples/` (dari 08): `crowd_laugh` (lelucon mertua), `crowd_ooh` (INAMA), `crowd_betul`, `crowd_cheer` (KEPROK). Empat momen, di bawah batas 5.

## Struktur dan visual (rencana)
Mengikuti aturan episode 09: **anti-diam** (tidak ada layar diam lebih dari 1,5 detik, hook bergerak dari frame pertama, drift kamera 1-2 persen), **proporsi wajah** per karakter, transisi tanpa jenis berturut-turut.

| # | Kalimat | Visual | Transisi masuk | Suara |
|---|---|---|---|---|
| 1-2 | Komentar meremehkan (hook) | Frame 0 sudah bergerak: kartu-kartu komentar berjatuhan dan bertumpuk cepat (ditulis jelas "contoh komentar", tanpa nama dan foto orang): "Buat apa aplikasi tentang Sambas?", "Siapa yang mau belajar bahasa Sambas?", "Emang ada apa di Sambas?". Gufron (presenter) membaca dengan wajah mengejek (`gufron_think`) | - | `pop` per kartu, `paper` |
| 3 | IBNUL: DEMNNNN BRO!!!! | Lawan bicara masuk dari kiri, reaksi `demn` + balon `demn()`; kartu komentar terpental | `cut` | `impact` |
| 4 | IBNUL: Jangan samakan sudut pandang... | Dua kacamata/lensa: "orang luar" (buram, abu-abu) vs "kita" (tajam, berwarna, peta Sambas berkilau); gelembung ucapan lawan | - | `whoosh` kecil |
| 5 | Kita jawab satu per satu | Tiga kartu pertanyaan berjajar bernomor 1-3, kartu 1 menyala | `stack` | `chime` |
| 6-8 | Siapa yang mau belajar bahasa Sambas? Banyak! (pendatang: perantau, guru dan tenaga kesehatan, wisatawan, menantu) | Kartu 1 membesar; peta Sambas dengan panah-panah masuk dari luar, lalu ikon muncul berurutan sinkron kata: koper (perantau), papan tulis (guru), stetoskop (tenaga kesehatan), kamera (wisatawan), cincin/rumah mertua (menantu) | `zoom` | `pop` berurutan |
| 9 | IBNUL: Biar daan salah paham agek same mertue! | Duo: lawan tertawa (`laugh`), presenter tertawa; gelembung ucapan | `cut` | `crowd_laugh` |
| 10-11 | Kamus + usul kata + periksa | Rekaman/screenshot: `04_verifikasi_detail_lemma` (arti + cara baca), lalu `05_tambah_kata_bulk_usulkan` dan `04_verifikasi_periksa_list` (warga mengusulkan dan memeriksa); jari mengetuk, sorotan pindah sinkron kata | `whip` | `tap` |
| 12-14 | Ada apa di Sambas? Eksplorasi | `08_data_dan_statistik_mobile_home_eksplorasi`: kamera loncat ubin ke ubin sinkron kata (Wisata, Kuliner, Usaha, Acara, Karya, Ensiklopedia, Pantun, Data & Statistik), tiap ubin disorot 0,6 dtk | `sweep` | `tap` per 2 ubin |
| 15-16 | Lalu, buat apa aplikasinya? Tercatat, bisa dipakai siapa saja | Kartu 3 menyala; kata-kata Sambas melayang dari gelembung pikiran (ingatan) masuk ke buku/kartu kamus yang tersusun rapi | `dip` | `riser` |
| 17-18 | Tapi bukan milik satu orang -> INAMA SYUDUDU! | Satu ikon orang memeluk kotak bergembok (musik turun, `MUSIC_DIP`), lalu `bigchip` INAMA dan gembok terbuka; reaksi presenter `shock` | `glitch` | `chime`, `crowd_ooh` |
| 19 | SambasKu itu open source, kode di GitHub | Kartu repo GitHub ilustrasi (tanpa screenshot pribadi): `sambasku/mobile`, `sambasku/api`, `sambasku/web` dengan label lisensi GPL v3; ikon mata (melihat) dan obeng (memperbaiki) muncul sinkron kata | `iris` | `pop` |
| 20 | Data wilayah, tempat, kuliner terbuka | Kartu `sambasku/data` (CC BY-SA 4.0): 19 kecamatan, 195 desa/kelurahan, peta kecamatan kecil; chip "sebut sumbernya" | - | `blip` |
| 21 | Manfaatnya: diperiksa bersama, tidak hilang, bisa dilanjutkan | Tiga kartu manfaat berurutan (kaca pembesar, perisai, tangan estafet); banyak avatar warga mengalir masuk ke logo SambasKu | `stack` | `pop` berurutan |
| 22 | Dijaga bersama oleh warganya | Logo SambasKu di tengah, ikon kamus/eksplorasi/pantun/data mengorbit | - | `swell` kecil |
| 20-21 | Sambas kecil -> Sambas itu rumah | Peta Kalimantan Barat zoom ke Sambas (`comp_map`), label "kecil?" dicoret lalu ikon rumah berdenyut di Sambas | `zoom` | `pop` |
| 22 | BETUL APA BETUL? + PENONTON: BETULLL! | Chip + `qbubble`, lalu `bigchip` "BETULLL!" + penonton melompat (`crowd()`) | `cut` | `crowd_betul` |
| 23 | KEPROK ATUH! | Chip besar, presenter + lawan lompat | `stack` | `claps`, `crowd_cheer` |
| 24-25 | CTA + komentar | Kartu CTA (iris): logo, "Mulai dari satu kata", kartu komentar "Kata Sambas apa yang paling susah diterjemahkan?" | iris di dalam adegan | `swell` |

Transisi: cut, stack, zoom, cut, whip, sweep, dip, glitch, iris, stack, zoom, cut, stack (tanpa jenis berturut-turut, sweep 1 kali).

**Layar yang dibutuhkan:** semua sudah ada di `asset_library/images` dan `asset_library/videos` (detail lemma, usul kata, periksa kata, Eksplorasi, ilustrasi Ngamping dari 07). Kalau Tuan punya layar baru (mis. pencarian kamus yang menampilkan pelafalan), taruh di `videos/09_kenapa_sambas/` sebelum produksi.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Kamus bahasa Sambas dengan arti; pelafalan/rekaman cara baca sebagai kontribusi | `videos/05_tambah_kata/narasi.md` (isian makna, pelafalan); event `contribution.audio` / `contribution.pron` (AGENTS.md) |
| Kata yang belum ada diusulkan warga, lalu diperiksa (voting/verifikasi) warga | `videos/05_tambah_kata/narasi.md`, `videos/04_verifikasi/narasi.md` |
| Eksplorasi berisi Wisata, Kuliner, Usaha, Acara, Karya, Ensiklopedia, Pantun, Data & Statistik (dan lainnya) | `videos/07_eksplorasi/narasi.md`, screenshot `08_data_dan_statistik_mobile_home_eksplorasi` |
| Karya berisi musik dan film (dan buku) | `videos/03_karya/narasi.md` |
| Ensiklopedia: sejarah, tokoh, budaya, tradisi | `videos/07_eksplorasi/narasi.md` |
| Data tiap kecamatan (Open Data Sambas) | `videos/08_data_dan_statistik/narasi.md` |
| Kode aplikasi SambasKu terbuka di GitHub: `github.com/sambasku/mobile`, `sambasku/api`, `sambasku/web`, publik, lisensi GNU GPL v3 (boleh dilihat, diubah, dan dibagikan ulang dengan lisensi yang sama) | `gh repo view` (dicek 2026-12-21); berkas `LICENSE` di tiap repo |
| Data terbuka di `github.com/sambasku/data`, lisensi CC BY-SA 4.0 (boleh dipakai ulang asal menyebut sumber dan dibagikan dengan lisensi sama): wilayah 19 kecamatan dan 195 desa/kelurahan, tempat (`places.json`), kuliner (`cuisines.json`) | `data/README.md`, `data/LICENSE` |
| Data kamus TIDAK ada di repo data publik, jadi naskah tidak mengklaim kamus sebagai data terbuka | isi repo `sambasku/data` (dicek 2026-12-21) |
| Manfaat open source: bisa diperiksa bersama (transparan), tidak bergantung pada satu pembuat, bisa dilanjutkan orang lain (lisensi GPL v3 menjamin hak itu) | sifat lisensi GPL v3 dan CC BY-SA 4.0 |
| Pendatang (perantau yang bekerja, guru dan tenaga kesehatan yang bertugas, wisatawan, menantu dari luar) sebagai yang butuh belajar bahasa Sambas | gambaran umum (arahan Tuan), bukan klaim angka |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Ejaan Sambas** baris IBNUL sudah dikoreksi Tuan (2026-12-21): "Usah samekan sudut pandang kite dengan sudut pandang urang yang penasaran dengan sambas!" dan "Biar daan salah paham agek dengan mertue!" (koreksi Tuan, 2026-12-21).
- **Revisi Tuan (2026-12-21):** jawaban "siapa yang mau belajar" diganti jadi orang yang datang ke Sambas (perantau dan lainnya); bagian Ngamping dibuang karena kurang relevan, diganti penjelasan ekosistem open source dan manfaatnya (jadi titik balik `INAMA SYUDUDU!`).
- **Bunyi é (aturan Tuan):** di naskah ElevenLabs kata Sambas ditulis dengan é: *samékan*, *kité*, *agék*, *mertué*. Cek daftar ini; *dengan* dan *penasaran* sengaja tidak diberi é karena sama dengan bahasa Indonesia.
- **"Sudut pandang orang ..."**: diputuskan Tuan: "urang yang penasaran dengan sambas".
- **Pembagian peran:** dalam tema ini lawan bicara (Ibnul) tidak awam, justru yang membela Sambas dengan `DEMNNNN BRO!!!!`. Yang meremehkan adalah "orang" dari komentar, dibacakan narator dengan nada sinis. Kalau Tuan ingin komentar itu dibacakan suara ketiga (orang luar), generate dua baris hook dengan suara lain dan beri tahu saat produksi.
- **Contoh komentar di hook** adalah karangan, ditulis jelas sebagai contoh, tanpa nama atau foto orang sungguhan.

## Pola yang dipakai
- Hook = komentar meremehkan (format POV "balasan komentar" di `SKILL.md` "Narasi dua suara"), jawabannya ditunda lewat tiga pertanyaan bernomor.
- `DEMNNNN BRO!!!!` sekali, di detik awal; `INAMA SYUDUDU!` sekali di titik balik "Tapi SambasKu bukan aplikasi milik satu orang" -> open source (jauh lebih dari 5 detik dari DEMNNNN).
- Tiga pertanyaan dijawab berurutan dari yang paling ringan (siapa) ke yang paling dalam (buat apa), ditutup kalimat emosional "Sambas itu rumah".
- Penutup ajakan komentar yang mudah dijawab dan bisa memancing banyak kata Sambas di kolom komentar.

## Catatan produksi v1 (2026-12-21)
- **Audio:** 12 klip ElevenLabs (beberapa baris per klip), dipotong heningnya lalu digabung dengan jeda: 1,45 dtk untuk tawa penonton setelah "mertue", 1,35 dtk untuk "Ooooh" setelah INAMA, 1,75 dtk untuk "BETULLL!", 1,1 dtk untuk sorak KEPROK. Whisper mendengar "Terima kasih" di ujung klip CTA; itu halusinasi (energi 7,1 sampai 8,2 dtk = "Tulis di komentar ya"), klip tidak dipotong.
- **Peran:** Gufron = presenter (suara narator), Ibnul = lawan bicara (DEMNNNN BRO!!!!, "Usah samekan...", "Biar daan salah paham...").
- **Aturan 09 pertama kali dipakai:** proporsi wajah (`char4.py`: `MEAS`, `CHARS` Gufron 0,851, stempel reaksi per karakter, PIP dari wajah terukur, `char4.py faceqa` PASS) dan anti-diam (drift 1,5 persen per adegan, `PUNCH` di kata kunci, `HOLD` sebelum INAMA, `MUSIC_DIP` sebelum INAMA dan BETULLL, cek gerak di `qa.py`).
- **QA:** semua PASS (1080x1920, 30 fps, 128,70 dtk, -14,0 LUFS, true peak -1,0). Detik nyaris diam 1,6 persen (08: 18,9 persen), tanpa rentang diam lebih dari 1,5 dtk, hook bergerak dari detik 0. Caption: 256 dari 270 kata cocok Whisper.
- **Layar:** detail lemma, periksa kata (04), usulkan banyak (05), Eksplorasi (08). Rekaman layar 04/05 tidak dipakai (384x848, butuh masker privasi per frame).
- **Caption:** "Sambas" ditulis huruf besar di baris IBNUL (ejaan Tuan "sambas"), ubah di `work/script.txt` kalau mau persis.

- **Penonton (pembaruan):** kerumunan BETULLL! dan KEPROK ATUH! kini kepala Baim, Napi, Santri, dan Arman (tersenyum lalu tertawa dan melompat), menggantikan siluet. QA ulang semua PASS.
