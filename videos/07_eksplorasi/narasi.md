---
episode: 07_eksplorasi
judul: "Tur 12 fitur Eksplorasi + tradisi Ngamping di Ensiklopedia"
fitur: Eksplorasi (12 kategori) + Ensiklopedia
tanggal: 2026-12-21
durasi_detik: 91.6
jumlah_kata: 202
tempo_kata_per_detik: 2.21
audio: videos/07_eksplorasi/input/07_amping.mp3
video: videos/07_eksplorasi/work/SambasKu Eksplorasi Ngamping v1.mp4 (+ captions, cover)
backsound: sambas_kote_budaye (lisensi: belum)
status: video jadi (v1), belum diposting
---

# Tur 12 fitur Eksplorasi + tradisi Ngamping di Ensiklopedia

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Hook (baris 1-2) wajib bikin penasaran di detik 1-3.

Padi belum jadi beras, sudah ditumbuk jadi camilan.
Namanya apa hayo? Jawabannya ada di SambasKu.

Warga Sambas sekalian, buka tab Eksplorasi.
Sebelum menjawab, intip dulu isinya. Ada dua belas fitur!
Wilayah, kenali kecamatan dan desa di Sambas.
Wisata dan Kuliner, cari destinasi dan makanan khas.
Usaha, temukan UMKM dan jasa lokal.
Acara, festival dan kegiatan terbaru.
Permainan, teka-teki khas Sambas buat yang suka mikir.
Layanan Publik, nomor ambulans dan pemadam per kecamatan. Simpan, siapa tahu penting.
Komunitas, grup warga dan kegiatan bersama.
Bejelujor, catat silsilah keluarga, biar tidak salah panggil sepupu.
Karya dan Pantun? Sudah kita bahas di episode sebelumnya.

Yang terakhir, Ensiklopedia.
Isinya sejarah, tokoh, budaya, dan tradisi Sambas.
Jawaban teka-teki tadi ada di sini: Ngamping!

Ngamping artinya membuat amping.
Padi yang siap panen disangrai, lalu ditumbuk di lesung kayu sampai pipih.
Jadilah amping, camilan khas dari padi.
Dulu, ngamping jadi wujud syukur setelah panen padi.
Tapi tradisinya sempat hampir hilang.
INAMA SYUDUDU!
Untungnya, di Desa Jirak, warga dan pemerintah desa menghidupkannya lagi, sampai jadi pesta amping yang meriah.

Dari padi, jadi tradisi.
Budaya Sambas ternyata seru, BETUL APA BETUL?

KEPROK ATUH!
Baca kisah lengkapnya di Eksplorasi, lalu Ensiklopedia.
Tradisi Sambas apa yang mau kamu baca berikutnya? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Model dengan audio tag, stability Natural, suara narator sama dengan 03 sampai 06. Panduan: `README.md` bagian "Generate voice (ElevenLabs)". Bagian tur dibaca cepat dan ringan (satu ubin satu napas); bagian Ngamping lebih pelan, bercerita. Kata *ngamping*, *amping*, dan *Jirak* dibaca dengan logat Sambas (lihat `README.md`).

```
[curious] Padi belum jadi beras, sudah ditumbuk jadi camilan.
[playfully] Namanya apa hayo? Jawabannya ada di SambasKu.

[warmly] Warga Sambas sekalian, buka tab Eksplorasi.
[playfully] Sebelum menjawab, intip dulu isinya. Ada DUA BELAS fitur!
[fast, cheerful] Wilayah, kenali kecamatan dan desa di Sambas.
Wisata dan Kuliner, cari destinasi dan makanan khas.
Usaha, temukan UMKM dan jasa lokal.
Acara, festival dan kegiatan terbaru.
[teasing] Permainan, teka-teki khas Sambas buat yang suka mikir.
[serious] Layanan Publik, nomor ambulans dan pemadam per kecamatan. [friendly] Simpan, siapa tahu penting.
[cheerful] Komunitas, grup warga dan kegiatan bersama.
[laughs] Bejelujor, catat silsilah keluarga, biar tidak salah panggil sepupu.
[playfully] Karya dan Pantun? Sudah kita bahas di episode sebelumnya.

[excited] Yang terakhir, ENSIKLOPEDIA.
Isinya sejarah, tokoh, budaya, dan tradisi Sambas.
[excited] Jawaban teka-teki tadi ada di sini: [Sambas Malay accent] NGAMPING!

[storytelling] Ngamping artinya membuat amping.
Padi yang siap panen disangrai, lalu ditumbuk di lesung kayu sampai pipih.
[warmly] Jadilah amping, camilan khas dari padi.
[storytelling] Dulu, ngamping jadi wujud syukur setelah panen padi.
[serious] Tapi tradisinya sempat hampir hilang.

[dramatic] INAMA SYUDUDU!

[relieved] Untungnya, di Desa Jirak, warga dan pemerintah desa menghidupkannya lagi, [excited] sampai jadi pesta amping yang meriah.

[warmly] Dari padi, jadi tradisi.
[playfully] Budaya Sambas ternyata seru, BETUL APA BETUL?

[excited] KEPROK ATUH!

[warmly] Baca kisah lengkapnya di Eksplorasi, lalu Ensiklopedia.
[curious] Tradisi Sambas apa yang mau kamu baca berikutnya? [cheerful] Tulis di komentar ya!
```

## Struktur dan visual (rencana)
Ikuti `SKILL.md` bagian "Retensi". Aset: `06_pantun_eksplorasi.jpg` (grid 12 ubin), `videos/03_karya/input/ensiklopedia.jpg` (daftar artikel, ada "Ngamping"), presenter, chibi. Ilustrasi padi, wajan sangrai, dan lesung digambar sendiri (bukan foto). Tanpa rekaman baru.

| # | Kalimat | Beat | Visual yang direncanakan |
|---|---|---|---|
| 1 | Padi belum jadi beras, sudah ditumbuk jadi camilan. | Hook (detik 0) | Frame pertama: setangkai padi masuk ke lesung, alu menumbuk (SFX tumbuk), hasilnya kepingan pipih bertanda "?"; presenter `confused` |
| 2 | Namanya apa hayo? Jawabannya ada di SambasKu. | Open loop | Chip "Namanya apa?" + `qbubble`; `teaser` "jawabannya di Ensiklopedia" |
| 3 | Warga Sambas sekalian, buka tab Eksplorasi. | Jembatan | Ponsel lebar: tab Eksplorasi (peta Jelajahi Sambas + grid) |
| 4 | Sebelum menjawab ... Ada dua belas fitur! | Hitungan | Chip "12 fitur", ubin menyala berurutan cepat |
| 5-13 | Wilayah ... Karya dan Pantun? | Tur kilat | Kamera `vk` loncat ubin ke ubin (sekitar 1,6 dtk), sorot ubin + jari ketuk + chip subjudul dari aplikasi; Layanan Publik: chip merah; Bejelujor: SFX `boing`; Karya & Pantun: dua ubin sekaligus + chip "sudah dibahas" |
| 14-16 | Yang terakhir, Ensiklopedia ... Ngamping! | Masuk fitur + jawaban | Jari ketuk ubin Ensiklopedia, pindah ke screenshot Ensiklopedia: filter disorot, `vk` geser ke artikel "Ngamping", sorot + chime; chip besar "Ngamping!" |
| 17-19 | Ngamping artinya membuat amping ... camilan khas dari padi. | Proses | Tiga kartu langkah bergantian: 1 padi siap panen, 2 disangrai di wajan, 3 ditumbuk di lesung sampai pipih; kepingan amping jatuh |
| 20 | Dulu, ngamping jadi wujud syukur setelah panen padi. | Makna | Kartu "syukur panen", ikon padi + hati |
| 21-22 | Tapi tradisinya sempat hampir hilang. INAMA SYUDUDU! | Titik balik | Kartu memudar abu-abu + SFX `crickets`, lalu `bigchip` INAMA + reaksi `shock` |
| 23 | Untungnya, di Desa Jirak ... pesta amping yang meriah. | Bangkit | Chip "Desa Jirak", kartu "pesta amping" berwarna lagi + confetti kecil + chibi cheer |
| 24-25 | Dari padi, jadi tradisi ... BETUL APA BETUL? | Tutup loop | Kartu hook kembali dengan jawaban "AMPING" di tempat "?"; chip putih BETUL APA BETUL + reaksi `laugh` |
| 26 | KEPROK ATUH! | Seruan | Chip besar + tepuk tangan + confetti, reaksi `jump` |
| 27-28 | Baca kisah lengkapnya ... Tulis di komentar ya! | CTA | Kartu CTA dengan ponsel Ensiklopedia + kartu ajakan komentar sampai frame terakhir |

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Tab Eksplorasi berisi 12 kategori: Wilayah, Wisata, Kuliner, Usaha, Acara, Pantun, Permainan, Ensiklopedia, Layanan Publik, Karya, Komunitas, Bejelujor | screenshot `06_pantun_eksplorasi.jpg` |
| Subjudul tiap kategori (kecamatan dan desa, destinasi, makanan khas, UMKM dan jasa lokal, festival dan kegiatan, teka-teki, nomor ambulans dan pemadam per kecamatan, grup warga dan kegiatan bersama, silsilah keluarga) | ARB `exploreCategory*Subtitle` (`mobile/lib/l10n/app_id.arb`) |
| Ensiklopedia: sejarah, tokoh, budaya, tradisi; ada artikel "Ngamping" (kategori budaya-tradisi) | screenshot `videos/03_karya/input/ensiklopedia.jpg`; ARB `exploreCategoryEnsiklopediaSubtitle` |
| Amping = olahan padi (gabah) siap panen yang disangrai lalu dipipihkan dengan ditumbuk di lesung kayu | [Politeknik Negeri Sambas, jurnal Agroindustri](https://ojs.poltesa.ac.id/index.php/Agroindustri/article/download/436/90) |
| Ngamping adalah tradisi orang Melayu Sambas | Apriyana (2015), "Tradisi Ngamping Orang Melayu Sambas Desa Sebayan" (dirujuk di [jurnal IAI Sambas](https://journal.iaisambas.ac.id/index.php/borneo/article/view/2561)) |
| Rawah amping di Desa Jirak: wujud syukur setelah panen padi; sempat menurun dan terancam hilang (2002-2010), lalu dihidupkan lagi oleh masyarakat dan pemerintah desa, menjadi perayaan meriah "pesta amping" (2011-2023) | [Tradisi Rawah Amping di Desa Jirak Kabupaten Sambas tahun 2002-2023, jurnal IAI Sambas](https://journal.iaisambas.ac.id/index.php/borneo/article/view/2561) |
| Pembuatan amping juga jadi bagian tradisi panen lain di Sambas (Nungas Taon, Desa Gelik) | [InfoPublik](https://infopublik.id/kategori/nusantara/953129/tradisi-nungas-taon-wujud-syukur-dan-kebersamaan-warga-gelik-sambas) |

## Catatan riset
- **Topik sultan dibatalkan** atas masukan Tuan: terlalu sensitif (keluarga kesultanan dan masa kolonial). Bepapas juga tidak dipakai karena berupa ritual tolak bala yang bersinggungan dengan mitos dan agama.
- **Isi artikel Ngamping di aplikasi** belum bisa dicocokkan (API staging hanya berisi artikel uji). Fakta di naskah sengaja yang umum dan bersumber; sebelum posting, Tuan cek artikelnya di aplikasi supaya tidak bertentangan.
- **Kata "camilan":** sumber menyebut amping sebagai makanan tradisional olahan padi; cara makannya (dengan kelapa, gula, dsb.) tidak disebut karena tidak ada sumber yang jelas.
- **Thumbnail artikel** di screenshot Ensiklopedia memuat foto orang (TIDAYU, Zikir Nazam, Besiak, Ngamping): diblur, kecuali potret tokoh sejarah.

## Pola yang dipakai
- **Hook (detik 1-3):** teka-teki ringan ("padi belum jadi beras, sudah ditumbuk jadi camilan. Namanya apa?"). Jawabannya ditahan sampai Ensiklopedia (open loop), lalu ditutup "Dari padi, jadi tradisi".
- **Tur kilat:** satu ubin satu kalimat, kamera pindah tiap sekitar 1,6 dtk; dua lelucon kecil (Layanan Publik "siapa tahu penting", Bejelujor "salah panggil sepupu").
- **Seruan:** `INAMA SYUDUDU!` satu kali di titik balik (tradisi hampir hilang, lalu bangkit jadi pesta), `BETUL APA BETUL?`, `KEPROK ATUH!` sebelum CTA. Tanpa ASKOLI/MAKOLI.
- **Busur cerita:** teka-teki -> Eksplorasi -> tur 12 fitur -> Ensiklopedia -> jawaban (Ngamping) -> proses -> hampir hilang -> bangkit -> CTA.

## Catatan untuk episode berikutnya
- Tur 12 fitur makan 32 dtk (14,2-46,3), lebih panjang dari rencana 20 dtk karena tiap ubin dibaca dengan subjudul. Kalau mau lebih rapat, pangkas subjudul jadi satu-dua kata.
- Ilustrasi lesung, alu, dan kepingan amping digambar di kode (`mortar_card`, SFX baru `thump`), dipakai lagi di penutup dengan jawaban "AMPING" (loop hook ditutup visual).
- Artikel Sultan di screenshot Ensiklopedia sengaja tidak pernah masuk bingkai kamera.
- Whisper menulis "Kepruk atuh"; dikoreksi ke KEPROK di `asr.json` (asli di `asr_whisper.json`).
