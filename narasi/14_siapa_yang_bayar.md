---
episode: 14_siapa_yang_bayar
judul: "SambasKu gratis tanpa iklan. Siapa yang bayar?"
fitur: Sponsor & Tim (Komunitas), logo "Didukung oleh" di layar pembuka, lencana Sponsor di usaha, donasi dan pendanaan
tanggal: 2026-12-22
durasi_detik: (belum, target 75 sampai 85)
jumlah_kata: 180
tempo_kata_per_detik: 2.1 (perkiraan)
audio: (belum)
video: (belum)
backsound: betantang_mate.mp3 (izin: lagu daerah publik, ditetapkan Tuan; usul, bergantian: 11 betantang_mate, 12 kapal_belon, 13 sambas_teladan)
presenter: gufron
lawan: ibnul
figuran: baim (donatur), napi (pendukung pendanaan), arman (pemilik usaha sponsor), santri (tim dan verifikator)
status: draf naskah, menunggu cek Tuan
---

# SambasKu gratis tanpa iklan. Siapa yang bayar?

Episode transparansi. Penonton memakai SambasKu gratis dan tanpa iklan yang mengganggu, tapi jarang ada yang tahu bahwa rilis di Play Store dan App Store, server, dan domain ada ongkosnya. Drama episode ini = rasa penasaran "siapa yang bayar?", dibalik oleh INAMA (bukan iklan), lalu dijawab tiga lapis dukungan: donasi warga, pendukung yang memberi pendanaan, dan sponsor bulanan. Jawaban hook ("logo kecil yang tiap hari kamu lewati") = baris **Didukung oleh** di layar pembuka. Karakter figuran memerankan tiap lapis dukungan, jadi ide abstrak "pendanaan" punya wajah.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter**. Baris `IBNUL:` = lawan bicara. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata). Baim, Napi, Arman, dan Santri tampil sebagai figuran tanpa suara (lihat "Catatan untuk Tuan" kalau ingin mereka bersuara).

IBNUL: Wak, SambasKu kan gratis, tanpa iklan. Kok bisa ada di Play Store dan App Store? Siapa yang bayar?
Pertanyaan mahal! Jawabannya di logo kecil yang tiap hari kamu lewati.

Warga Sambas sekalian, rilis aplikasi itu ada ongkosnya.
Akun developer Google, sekali bayar.
Akun developer Apple, bayar lagi tiap tahun.
Belum lagi server dan domain, tiap bulan.

IBNUL: Pasti dari iklan, ya?
INAMA SYUDUDU!
PENONTON: Ooooh!
Nggak ada iklan yang mengganggu. Yang menjaganya ada tiga.

Pertama, donasi dari warga yang peduli.
Kedua, para pendukung yang memberi pendanaan.
Ketiga, sponsor yang mendanai biaya operasional tiap bulan.

IBNUL: Terus, sponsornya dapat apa, Wak?
Sponsor Emas ke atas, logo usahanya tampil di layar pembuka, di bawah tulisan Didukung oleh.
Itu logo kecil tadi!
Usahanya juga dapat lencana Sponsor, dan namanya tercantum di halaman Sponsor dan Tim.
Ada empat tingkat: Perak, Emas, Intan, Mustika.
Tapi satu janji kami: tidak ada arti kata yang dibayar. Kamus tetap jujur.
BETUL APA BETUL?
PENONTON: BETULLL!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Mau ikut mendukung? Buka Komunitas, lalu Sponsor dan Tim.
Yuk, jaga bahasa Sambas bersama SambasKu.
Menurutmu, usaha Sambas mana yang cocok jadi sponsor? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Generate per baris seperti 09 sampai 13. **Mamaguf** = suara ElevenLabs **mamaguf** (penjelas tetap, ditetapkan Tuan), dibawakan Gufron di layar. **Ibnul** = suara tetap Ibnul (08, 09, 11, 13), bahasa Indonesia santai tanpa tag aksen. Label tidak memilih suara: pastikan dropdown setiap baris berisi suara yang benar sebelum generate. Presenter menggebu-gebu; bagian biaya sedikit lebih tenang sebagai kontras. Baris `PENONTON:` tidak masuk dialog: setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik), setelah INAMA dan KEPROK cukup baris kosong.

```
Ibnul: [curious] Wak, SambasKu kan gratis, tanpa iklan. [confused] Kok bisa ada di Play Store dan App Store? Siapa yang bayar?
Mamaguf: [laughs] Pertanyaan mahal! [mysterious] Jawabannya di logo kecil yang tiap hari kamu lewati.

Mamaguf: [confident] Warga Sambas sekalian, rilis aplikasi itu ada ongkosnya.
Mamaguf: [serious] Akun developer Google, sekali bayar.
Mamaguf: [serious] Akun developer Apple, bayar lagi TIAP TAHUN.
Mamaguf: [slowly] Belum lagi server dan domain, tiap bulan.

Ibnul: [suspicious] Pasti dari iklan, ya?
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [firmly] Nggak ada iklan yang mengganggu. [warmly] Yang menjaganya ada tiga.

Mamaguf: [warmly] Pertama, donasi dari warga yang peduli.
Mamaguf: [grateful] Kedua, para pendukung yang memberi pendanaan.
Mamaguf: [proud] Ketiga, sponsor yang mendanai biaya operasional TIAP BULAN.

Ibnul: [curious] Terus, sponsornya dapat apa, Wak?
Mamaguf: [excited] Sponsor Emas ke atas, logo usahanya tampil di layar pembuka, di bawah tulisan Didukung oleh.
Mamaguf: [playfully] Itu logo kecil tadi!
Mamaguf: [energetic] Usahanya juga dapat lencana Sponsor, dan namanya tercantum di halaman Sponsor dan Tim.
Mamaguf: [confident] Ada empat tingkat: Perak, Emas, Intan, Mustika.
Mamaguf: [sincere] Tapi satu janji kami: tidak ada arti kata yang dibayar. [firmly] Kamus tetap jujur.
Mamaguf: [playfully] BETUL APA BETUL? [long pause]


Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [energetic] Mau ikut mendukung? Buka Komunitas, lalu Sponsor dan Tim.
Mamaguf: [excited] Yuk, jaga bahasa Sambas bersama SambasKu.
Mamaguf: [curious] Menurutmu, usaha Sambas mana yang cocok jadi sponsor? [cheerful] Tulis di komentar ya!
```

### Suara penonton
- `crowd_ooh` setelah INAMA SYUDUDU.
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib; kerumunan ikut bertepuk).
Tiga momen, di bawah batas 5.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `narasi/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Ibnul**, **Mamaguf (Gufron, suara penjelas)**.

1. **Ibnul**

```
Wak, SambasKu kan gratis, tanpa iklan. Kok bisa ada di Play Store dan App Store? Siapa yang bayar?
```

2. **Mamaguf (Gufron, suara penjelas)**

```
Pertanyaan mahal! Jawabannya di logo kecil yang tiap hari kamu lewati.

Warga Sambas sekalian, rilis aplikasi itu ada ongkosnya.
Akun developer Google, sekali bayar.
Akun developer Apple, bayar lagi TIAP TAHUN.
Belum lagi server dan domain, tiap bulan.
```

3. **Ibnul**

```
Pasti dari iklan, ya?
```

4. **Mamaguf (Gufron, suara penjelas)**

```
INAMA SYUDUDU!

Nggak ada iklan yang mengganggu. Yang menjaganya ada tiga.

Pertama, donasi dari warga yang peduli.
Kedua, para pendukung yang memberi pendanaan.
Ketiga, sponsor yang mendanai biaya operasional TIAP BULAN.
```

5. **Ibnul**

```
Terus, sponsornya dapat apa, Wak?
```

6. **Mamaguf (Gufron, suara penjelas)**

```
Sponsor Emas ke atas, logo usahanya tampil di layar pembuka, di bawah tulisan Didukung oleh.
Itu logo kecil tadi!
Usahanya juga dapat lencana Sponsor, dan namanya tercantum di halaman Sponsor dan Tim.
Ada empat tingkat: Perak, Emas, Intan, Mustika.
Tapi satu janji kami: tidak ada arti kata yang dibayar. Kamus tetap jujur.
BETUL APA BETUL? ...


KEPROK ATUH!

Mau ikut mendukung? Buka Komunitas, lalu Sponsor dan Tim.
Yuk, jaga bahasa Sambas bersama SambasKu.
Menurutmu, usaha Sambas mana yang cocok jadi sponsor? Tulis di komentar ya!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 13 berlaku: anti-diam (frame 0 bergerak), transisi bervariasi tanpa jenis sama berturut-turut, jari bukan lingkaran, penonton = kepala karakter kita, penanda lewat `ui()`/`tap_at()` dan lolos `frames --marks`, ikon vektor, `SFX_MAX_PM=38`. Gufron presenter sepanjang video; Ibnul masuk lewat `DUO` tiga kali (hook, keberatan, pertanyaan "dapat apa"). **Figuran tanpa suara** masuk sebagai chibi/bust dengan gelembung ikon, bukan gelembung kata: Baim = donatur, Napi = pendukung pendanaan, Arman = pemilik usaha sponsor, Santri = tim dan verifikator. Mereka tidak ikut di kerumunan saat tampil sebagai figuran.

| # | Beat / kalimat | Visual | Transisi masuk | Suara |
|---|---|---|---|---|
| 1 | IBNUL: gratis tanpa iklan, kok bisa ada di Play Store dan App Store? | Frame 0 bergerak: dua lencana toko (digambar vektor generik, bukan logo resmi) berputar masuk, tanda tanya kuning berdenyut, Ibnul `think` lalu `point` | - | `pop`, `blip` |
| 2 | Pertanyaan mahal! Jawabannya di logo kecil | Kaca pembesar menyapu bagian bawah layar pembuka yang buram (open loop), `teaser` "jawabannya di logo kecil ini" | `zoom` | `whoosh` |
| 3-5 | Akun developer Google sekali bayar, Apple tiap tahun | Dua kartu tagihan: "Google Play Developer, US$25, sekali" dan "Apple Developer Program, US$99, per tahun" (angka di layar saja); kartu Apple berputar ulang tiap tahun (kalender membalik) | `sweep` | `kaching`, `paper` |
| 6 | Server dan domain, tiap bulan | Ikon vektor server, globe, foto, gelombang suara (penyimpanan) jatuh ke tumpukan tagihan bulanan; penghitung bulan berputar | `stack` | `tick` beruntun |
| 7 | IBNUL: pasti dari iklan, ya? | Duo: Ibnul curiga, gelembung; HP mockup penuh banner iklan karangan (jelas contoh, abu-abu) | `cut` | `blip` |
| 8 | INAMA SYUDUDU! | `HOLD` singkat, banner iklan dicoret dan pecah, `bigchip` INAMA, reaksi `shock` | `glitch` | `riser`, `impact`, `crowd_ooh` |
| 9 | Tanpa iklan. Yang menjaganya ada tiga | Chip "tanpa iklan yang mengganggu", tiga slot kosong bernomor muncul | `whip` | `swell` kecil |
| 10 | Pertama, donasi warga | **Baim** masuk (chibi walk) membawa hati vektor, memasukkannya ke slot 1, label "Donasi warga" | `match` | `warm` |
| 11 | Kedua, pendukung yang memberi pendanaan | **Napi** masuk membawa amplop/koin vektor ke slot 2, label "Pendukung pendanaan" | `sweep` | `kaching` |
| 12 | Ketiga, sponsor tiap bulan, biaya operasional | **Arman** masuk dengan papan "Logo usahamu" ke slot 3, label "Sponsor bulanan"; kalender bulanan berputar di belakang, tagihan beat 6 tercoret satu per satu | `zoom` | `success` |
| 13 | IBNUL: sponsornya dapat apa? | Duo singkat, gelembung tanda tanya | `cut` | `blip` |
| 14 | Emas ke atas, logo di layar pembuka "Didukung oleh". Itu logo kecil tadi! | **Layar pembuka digambar ulang** (logo SambasKu, tagline `splashTagline`, baris `splashSupportedBy` "Didukung oleh" dengan slot logo bertingkat: Mustika 2 besar di atas, Intan 3, Emas 5); kaca pembesar beat 2 kembali dan buramnya hilang (jawaban hook); slot diisi logo karangan "Logo usahamu" | `iris` | `chime`, `sparkle` |
| 15 | Lencana Sponsor di direktori + halaman Sponsor dan Tim | Kartu usaha di daftar dengan lencana Sponsor berwarna tier; lalu halaman Sponsor & Tim (hero, judul `aboutSponsorsSectionTitle`), **Santri** muncul di tab Tim | `stack` | `pop` |
| 16 | Empat tingkat: Perak, Emas, Intan, Mustika | Empat lencana berbaris naik ukuran, warna tier dari aplikasi; `chip_seq` per nama tingkat | `whip` | `tick` per lencana |
| 17 | Satu janji: tidak ada arti kata yang dibayar | Kartu kata (mis. "umbut") dengan gembok/perisai hijau, koin yang mendekat memantul pergi; chip "Kamus tetap jujur" | `dip` | `thump` kecil, `warm` |
| 18 | BETUL APA BETUL? + BETULLL! | `bigchip` + `crowd()` (Ibnul, Gufron keluar; kerumunan Baim, Napi, Santri, Arman) | `cut` | `crowd_betul` |
| 19 | KEPROK ATUH! | Chip besar, kerumunan bertepuk tangan | `stack` | `claps`, `crowd_cheer` |
| 20 | CTA: Komunitas, lalu Sponsor dan Tim + pertanyaan komentar | Kartu CTA dengan layar Komunitas (kartu Sponsor), judul "Jaga bahasa Sambas", chip "bersama SambasKu"; chip komentar "Usaha Sambas mana yang cocok jadi sponsor?"; frame terakhir = dua lencana toko bertanda tanya seperti frame 0 (loop) | `iris` | `swell` |

Transisi: zoom, sweep, stack, cut, glitch, whip, match, sweep, zoom, cut, iris, stack, whip, dip, cut, stack, iris. Tidak ada jenis sama berturut-turut; `sweep` 2 dari 17.

**Bahan yang dibutuhkan dari Tuan:**
1. Rekaman atau screenshot **layar pembuka** yang sedang menampilkan "Didukung oleh" (kalau sudah ada sponsor tayang). Kalau belum ada atau sponsor belum mengizinkan logonya tampil di video, layar pembuka digambar ulang dengan slot "Logo usahamu".
2. Rekaman **Komunitas -> kartu Sponsor -> halaman Sponsor & Tim** (dan tab Tim), sekitar 10 detik. Kalau tidak ada, digambar ulang dari ARB seperti episode 13.
3. Opsional: screenshot kartu usaha yang punya **lencana Sponsor** di daftar dan detail usaha.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Akun developer Google Play dibayar sekali (US$25) | Halaman pendaftaran Google Play Console (biaya pendaftaran satu kali) |
| Apple Developer Program dibayar tiap tahun (US$99 per tahun) | developer.apple.com/programs (keanggotaan tahunan) |
| Biaya operasional: domain, server, honorarium | `aboutSponsorsTooltip` (`mobile/lib/l10n/app_id.arb`) |
| SambasKu tidak memakai iklan yang mengganggu (tanpa pop-up, tanpa banner yang menutupi layar) | `docs/sponsor/SPONSOR_DECK.md` bagian 5 "Janji kami" |
| Dukungan masuk dari donasi (perorangan atau usaha, boleh anonim) dan sponsor; dicatat di buku kas | `docs/api/68-api-cashflow-admin.md` 3.1a (donatur_tipe), 3.3 (refund donasi) |
| Logo sponsor tampil di layar pembuka di bawah "Didukung oleh", hanya untuk sponsor yang terhubung ke usaha dengan tingkat Emas, Intan, atau Mustika | `docs/sponsor/SPONSOR_DECK.md` 3.1; ARB `splashSupportedBy`; `mobile/lib/shared/splash/presentation/splash_sponsor_slot.dart` |
| Slot splash: Mustika 2 logo paling besar di atas, Intan 3, Emas 5 | `SPONSOR_DECK.md` 3.1 |
| Lencana Sponsor di daftar dan detail usaha, semua tingkat termasuk Perak | `SPONSOR_DECK.md` 3.2; ARB `sponsorBadgeTitle*` |
| Nama pendukung tercantum di halaman Sponsor & Tim, dibuka dari Komunitas | `SPONSOR_DECK.md` 3.3; `community_list_page.dart` (kartu tim/sponsor -> `AboutRouter.sponsorshipTeam`); ARB `aboutSponsorsSectionTitle` "Sponsor & Mitra" |
| Empat tingkat: Perak, Emas, Intan, Mustika | `SPONSOR_DECK.md` 4; ARB `sponsorBadgeTitlePerak` sampai `Mustika` |
| Tidak ada arti kata yang dibayar | `SPONSOR_DECK.md` 5 "Kami tidak jual makna kata"; `docs/MONETIZE_PLAN.md` (sponsored arti kata = terlarang) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Status rilis:** naskah menganggap SambasKu sudah tayang di **Play Store dan App Store**. Kalau salah satunya belum, kalimat hook dan beat 3 sampai 5 kusesuaikan.
- **Sponsor dan donatur nyata:** naskah tidak menyebut nama siapa pun. Kalau ada sponsor atau donatur yang setuju disebut atau logonya tampil di video, kirim nama dan logonya (dengan izin mereka), lalu satu baris terima kasih bisa ditambahkan sebelum BETUL APA BETUL. Tanpa izin, layar pembuka memakai slot karangan "Logo usahamu".
- **Harga paket:** sengaja tidak diucapkan. `SPONSOR_DECK.md` menulis harga awal Perak Rp75rb sampai Mustika Rp200rb per bulan, tapi formulir sponsorship di aplikasi masih "segera hadir". Kalau harga mau disebut, misalnya "mulai tujuh puluh lima ribu sebulan", bilang saja.
- **Cara donasi:** kartu "Donatur" di Komunitas masih halaman "segera hadir", dan blok Saweria/GitHub sudah diganti formulir. Karena itu CTA mengarah ke **Komunitas, lalu Sponsor dan Tim** (ada CTA "Lihat peluang kerja sama"). Kalau ada jalur donasi aktif (rekening, QRIS, Saweria), sebutkan dan CTA kutambah.
- **Angka biaya developer** (US$25 sekali, US$99 per tahun) hanya tampil di layar, tidak diucapkan, supaya tetap benar meski kurs berubah.
- **Figuran bersuara (opsional):** Baim, Napi, Santri, dan Arman belum punya suara tetap. Kalau Tuan memilih suaranya, tiap figuran bisa mendapat satu celetukan pendek saat masuk (mis. Baim: "Aku donasi!", Arman: "Usahaku jadi sponsor!"), menambah sekitar 8 kata. Tanpa suara, mereka tetap tampil dengan gelembung ikon.
- **Lencana toko:** digambar vektor generik (ikon segitiga putar dan apel tidak dipakai), karena logo resmi Google Play dan App Store punya aturan merek sendiri. Kalau mau memakai badge resmi "Get it on Google Play" / "Download on the App Store", pakai file resmi dari panduan merek masing-masing.
- **Backsound:** usul `betantang_mate.mp3` (terakhir dipakai di 11). Silakan ganti.

## Pola yang dipakai
- Hook = pertanyaan uang yang ada di kepala penonton ("siapa yang bayar?"), jawabannya ditahan sampai beat 14 lewat benda nyata di aplikasi (baris "Didukung oleh" di layar pembuka): open loop dengan bukti layar.
- Biaya ditunjukkan sebagai tagihan yang menumpuk (sekali, tahunan, bulanan), lalu dibalik INAMA terhadap tebakan paling umum (iklan).
- Tiga lapis dukungan, satu karakter per lapis: abstrak jadi wajah (Baim donasi, Napi pendanaan, Arman sponsor), Santri mewakili tim yang merawat isi.
- Janji "tidak ada arti kata yang dibayar" sebagai penutup kepercayaan sebelum BETUL APA BETUL.
- Akhir menyambung ke awal (loop): "usaha Sambas mana yang cocok jadi sponsor?" mengalir ke hook "siapa yang bayar?".
