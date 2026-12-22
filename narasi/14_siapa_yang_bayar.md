---
episode: 14_siapa_yang_bayar
judul: "SambasKu gratis. Siapa yang bayar?"
fitur: empat sumber dana (donasi, pendanaan, Baleho, sponsor bulanan); Sponsor & Tim (Komunitas), logo "Didukung oleh" di layar pembuka, lencana Sponsor
tanggal: 2026-12-22
durasi_detik: (belum, target 75 sampai 85)
jumlah_kata: 179
tempo_kata_per_detik: 2.1 (perkiraan)
audio: (belum)
video: (belum)
backsound: betantang_mate.mp3 (izin: lagu daerah publik, ditetapkan Tuan; usul, bergantian: 11 betantang_mate, 12 kapal_belon, 13 sambas_teladan)
presenter: gufron
lawan: ibnul
pemeran: gufron (presenter), ibnul (lawan bicara), baim (donasi), napi (pendanaan + pertanyaan komentar), santri (Baleho), arman (sponsor perorangan); enam suara
status: draf naskah, menunggu cek Tuan
---

# SambasKu gratis. Siapa yang bayar?

Episode transparansi. Penonton memakai SambasKu gratis dan tanpa iklan yang mengganggu, tapi jarang ada yang tahu bahwa rilis di Play Store dan App Store, server, dan domain ada ongkosnya. Drama episode ini = rasa penasaran "siapa yang bayar?", dibalik oleh INAMA (bukan iklan), lalu dijawab empat penjaga: donasi warga, pendukung yang memberi pendanaan, Baleho (papan promosi berbayar di tab sendiri), dan sponsor bulanan. Jawaban hook ("empat penjaga") dibuka satu per satu. Layar pembuka "Didukung oleh" tampil sebagai **ilustrasi**, karena di aplikasi baris itu tersembunyi selama belum ada logo sponsor usaha (`splash_sponsor_slot.dart`: `logos.isEmpty` -> kosong); sponsor saat ini baru perorangan. Empat karakter figuran memerankan empat sumber dana, jadi ide abstrak "pendanaan" punya wajah.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter**. Baris `IBNUL:` = lawan bicara. **Narasi banyak orang (permintaan Tuan), Gufron sebagai guru:** murid menyela saat Gufron menjelaskan (Santri dan Baim di bagian biaya, Napi di bagian tingkat sponsor), dan `BAIM:`, `NAPI:`, `SANTRI:`, `ARMAN:` = empat penjaga, masing-masing memperkenalkan dirinya sendiri dalam satu baris pendek (roll call), lalu Arman menyeletuk dan Napi menutup dengan pertanyaan komentar. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

IBNUL: Ketua, SambasKu kan gratis. Kok bisa ada di Play Store dan App Store? Siapa yang bayar? Jual sawah, ya?
Sawah aman! Jawabannya: empat penjaga.

Muridku sekalian, rilis aplikasi itu ada ongkosnya.
Akun developer Google sekali bayar, Apple tiap tahun.
SANTRI: Apelnya mahal juga, ya.
Belum lagi server, bayarnya tiap bulan.
Ada juga biaya domain, bayarnya tiap tahun.

IBNUL: Pasti dari iklan yang nyelip, ya?
INAMA SYUDUDU!
PENONTON: Ooooh!
Kamus bersih dari iklan. Ini penjaganya.

BAIM: Pertama, aku! Donasi, walau dari uang jajan!
NAPI: Kedua, aku bantu pendanaan.
SANTRI: Ketiga, aku pasang promosi berbayar di Baleho.
ARMAN: Keempat, aku sponsor perorangan, buat biaya operasional tiap bulan.
Tapi arti kata nggak bisa dibeli. Kamus tetap jujur.
BETUL APA BETUL?
PENONTON: BETULLL!

IBNUL: Terus, sponsornya dapat apa, Ketua?
Ada empat tingkat: Perak, Emas, Intan, Mustika.
Semuanya dapat lencana Sponsor.
Mulai Emas, logonya tampil di layar pembuka, di bawah Didukung oleh.
NAPI: Makin tinggi, makin besar, Ketua?
Tepat!
Sayangnya masih kosong. Sponsornya baru perorangan.
ARMAN: Kayak aku!
Logo usahamu bisa jadi yang pertama!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Yuk, jadi pendukung resmi SambasKu lewat Baleho atau Komunitas.
NAPI: Warung kopi atau toko emas, mana duluan jadi sponsor? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate per baris seperti 09 sampai 13. **Mamaguf** = suara ElevenLabs **mamaguf** (penjelas tetap, ditetapkan Tuan), dibawakan Gufron di layar. **Ibnul** = suara tetap Ibnul (08, 09, 11, 13), bahasa Indonesia santai tanpa tag aksen. **Baim** (jenaka), **Napi** (semangat), **Santri** (polos, sopan), **Arman** (santai, sedikit sok tahu) = suara baru, **wajib dipilih Tuan dulu** dan dicatat di tabel "Suara karakter" `narasi/README.md`; enam karakter, enam suara berbeda. Label tidak memilih suara: pastikan dropdown setiap baris berisi suara yang benar sebelum generate. Presenter menggebu-gebu; bagian biaya sedikit lebih tenang sebagai kontras. Baris `PENONTON:` tidak masuk dialog: setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik), setelah INAMA dan KEPROK cukup baris kosong.

```
Ibnul: [curious] Ketua, SambasKu kan gratis. [confused] Kok bisa ada di Play Store dan App Store? Siapa yang bayar? [gasps] Jual sawah, ya?
Mamaguf: [laughs] Sawah aman! [mysterious] Jawabannya: empat penjaga.

Mamaguf: [confident] Muridku sekalian, rilis aplikasi itu ada ongkosnya.
Mamaguf: [serious] Akun developer Google sekali bayar, Apple TIAP TAHUN.
Santri: [sighs] Apelnya mahal juga, ya.
Mamaguf: [slowly] Belum lagi server, bayarnya TIAP BULAN.
Mamaguf: Ada juga biaya domain, bayarnya tiap tahun.

Ibnul: [suspicious] Pasti dari iklan yang nyelip, ya?
Mamaguf: [dramatic] INAMA SYUDUDU!
Mamaguf: [firmly] Kamus bersih dari iklan. [warmly] Ini penjaganya.

Baim: [cheerful] Pertama, aku! Donasi, walau dari uang jajan!
Napi: [proud] Kedua, aku bantu pendanaan.
Santri: [politely] Ketiga, aku pasang promosi berbayar di Baleho.
Arman: [casually] Keempat, aku sponsor perorangan, buat biaya operasional tiap bulan.
Mamaguf: [sincere] Tapi arti kata nggak bisa dibeli. [firmly] Kamus tetap jujur.
Mamaguf: [playfully] BETUL APA BETUL? [long pause]


Ibnul: [curious] Terus, sponsornya dapat apa, Ketua?
Mamaguf: [confident] Ada empat tingkat: Perak, Emas, Intan, MUSTIKA.
Mamaguf: [warmly] Semuanya dapat lencana Sponsor.
Mamaguf: [excited] Mulai Emas, logonya tampil di layar pembuka, di bawah Didukung oleh.
Napi: [excited] Makin tinggi, makin besar, Ketua?
Mamaguf: [proud] Tepat!
Mamaguf: [sad] Sayangnya masih kosong. Sponsornya baru perorangan.
Arman: [laughs] Kayak aku!
Mamaguf: [excited] Logo usahamu bisa jadi yang PERTAMA!

Mamaguf: [shouting] KEPROK ATUH!
Mamaguf: [excited] Yuk, jadi pendukung resmi SambasKu lewat Baleho atau Komunitas.
Napi: [playfully] Warung kopi atau toko emas, mana duluan jadi sponsor? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_ooh` setelah INAMA SYUDUDU.
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib; kerumunan ikut bertepuk).
Tiga momen, di bawah batas 5.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `narasi/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Ibnul**, **Mamaguf (Gufron, suara penjelas)**, **Santri**, **Baim**, **Napi**, **Arman**.

1. **Ibnul**

```
Ketua, SambasKu kan gratis. Kok bisa ada di Play Store dan App Store? Siapa yang bayar? Jual sawah, ya?
```

2. **Mamaguf (Gufron, suara penjelas)**

```
Sawah aman! Jawabannya: empat penjaga.

Muridku sekalian, rilis aplikasi itu ada ongkosnya.
Akun developer Google sekali bayar, Apple TIAP TAHUN.
```

3. **Santri**

```
Apelnya mahal juga, ya.
```

4. **Mamaguf (Gufron, suara penjelas)**

```
Belum lagi server, bayarnya TIAP BULAN.
Ada juga biaya domain, bayarnya tiap tahun.
```

5. **Ibnul**

```
Pasti dari iklan yang nyelip, ya?
```

6. **Mamaguf (Gufron, suara penjelas)**

```
INAMA SYUDUDU!
Kamus bersih dari iklan. Ini penjaganya.
```

7. **Baim**

```
Pertama, aku! Donasi, walau dari uang jajan!
```

8. **Napi**

```
Kedua, aku bantu pendanaan.
```

9. **Santri**

```
Ketiga, aku pasang promosi berbayar di Baleho.
```

10. **Arman**

```
Keempat, aku sponsor perorangan, buat biaya operasional tiap bulan.
```

11. **Mamaguf (Gufron, suara penjelas)**

```
Tapi arti kata nggak bisa dibeli. Kamus tetap jujur.
BETUL APA BETUL? ...
```

12. **Ibnul**

```
Terus, sponsornya dapat apa, Ketua?
```

13. **Mamaguf (Gufron, suara penjelas)**

```
Ada empat tingkat: Perak, Emas, Intan, MUSTIKA.
Semuanya dapat lencana Sponsor.
Mulai Emas, logonya tampil di layar pembuka, di bawah Didukung oleh.
```

14. **Napi**

```
Makin tinggi, makin besar, Ketua?
```

15. **Mamaguf (Gufron, suara penjelas)**

```
Tepat!
Sayangnya masih kosong. Sponsornya baru perorangan.
```

16. **Arman**

```
Kayak aku!
```

17. **Mamaguf (Gufron, suara penjelas)**

```
Logo usahamu bisa jadi yang PERTAMA!

KEPROK ATUH!
Yuk, jadi pendukung resmi SambasKu lewat Baleho atau Komunitas.
```

18. **Napi**

```
Warung kopi atau toko emas, mana duluan jadi sponsor? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 13 berlaku: anti-diam (frame 0 bergerak), transisi bervariasi tanpa jenis sama berturut-turut, jari bukan lingkaran, penonton = kepala karakter kita, penanda lewat `ui()`/`tap_at()` dan lolos `frames --marks`, ikon vektor, `SFX_MAX_PM=38`. Gufron presenter sepanjang video; Ibnul masuk lewat `DUO` tiga kali (hook, keberatan, pertanyaan "dapat apa"). **Empat penjaga bersuara** masuk bergantian sebagai bust di sisi kiri (seperti posisi lawan bicara, `LCUES` per karakter) dengan gelembung ucapan berlabel nama: Baim = donasi, Napi = pendanaan, Santri = promosi di Baleho, Arman = sponsor perorangan. Mulut mengikuti suara yang sedang bicara (`speakers.py` dengan enam suara). Yang sedang bicara di adegan itu tidak ikut kerumunan. Mereka tidak ikut di kerumunan saat tampil sebagai figuran.

| # | Beat / kalimat | Visual | Transisi masuk | Suara |
|---|---|---|---|---|
| 1 | IBNUL: gratis, kok bisa ada di Play Store dan App Store? Siapa yang bayar? Jual sawah, ya? | Frame 0 bergerak: dua lencana toko (vektor generik, bukan logo resmi) berputar masuk, tanda tanya kuning berdenyut; pada "jual sawah" muncul gelembung pikiran Ibnul: petak sawah vektor dengan papan "DIJUAL" | - | `pop`, `boing` |
| 2 | Sawah aman! Jawabannya: empat penjaga | Papan "DIJUAL" dicabut Gufron dan dilempar (celetukan), lalu empat siluet bernomor berdiri di balik logo SambasKu, masih gelap (open loop), `teaser` "empat penjaga, satu per satu" | `zoom` | `scratch`, `whoosh` |
| 3 | Muridku sekalian, developer Google sekali bayar, Apple tiap tahun. SANTRI: Apelnya mahal juga, ya. | Kartu tagihan "Google Play Developer, US$25, sekali" dan "Apple Developer Program, US$99, per tahun" (angka di layar saja); pada celetukan Santri, sebuah apel merah vektor dengan label harga raksasa jatuh di samping kartu Apple (plesetan), Santri menyembul dari kiri bawah | `sweep` | `kaching`, `boing` |
| 4 | Server tiap bulan, domain tiap tahun | Ikon vektor server jatuh ke tumpukan tagihan bulanan (penghitung bulan berputar), lalu kartu domain (globe vektor) berlabel "per tahun" | `stack` | `tick` beruntun |
| 5 | IBNUL: pasti dari iklan yang nyelip, ya? | Duo: Ibnul curiga; HP mockup kamus disesaki banner iklan karangan (jelas contoh, abu-abu) | `cut` | `blip` |
| 6 | INAMA SYUDUDU! Kamus bersih dari iklan | `HOLD` singkat, banner dicoret dan pecah, `bigchip` INAMA, reaksi `shock`; layar kamus kembali bersih | `glitch` | `riser`, `impact`, `crowd_ooh` |
| 7 | Ini penjaganya | Empat siluet beat 2 menyala satu per satu jadi slot bernomor | `whip` | `swell` kecil |
| 8 | BAIM: Pertama, aku! Donasi, walau dari uang jajan! | **Baim** melangkah masuk (bust, kiri) memecahkan celengan ayam vektor, koin receh berhamburan ke slot 1, label "Donasi warga" | `match` | `warm`, `kaching` |
| 9 | NAPI: Kedua, aku bantu pendanaan. | **Napi** menggeser Baim, membawa amplop vektor ke slot 2, label "Pendanaan" | `sweep` | `kaching` |
| 10 | SANTRI: Ketiga, aku pasang promosi berbayar di Baleho. | Tab bar digambar (Home, Eksplorasi, **Baleho**, Kontribusi, Profil), tab Baleho menyala; papan "Baleho SambasKu" (`balehoHeaderTitle`) grid 4x6; **Santri** menarik sel kosong jadi kotak promosinya ("Ingin tampil di sini?", `balehoSlidePromoCaption`), slot 3 berlabel "Baleho" | `zoom` | `pop`, `success` |
| 11 | ARMAN: Keempat, aku sponsor perorangan, rutin tiap bulan. Semuanya menutup biaya operasional. | **Arman** masuk dengan kalender bulanan ke slot 4, label "Sponsor"; Gufron kembali, tagihan beat 4 tercoret satu per satu oleh empat slot yang menyala | `stack` | `success` |
| 12 | Arti kata nggak bisa dibeli. Kamus tetap jujur. BETUL APA BETUL? + BETULLL! | Kartu kata (mis. "umbut") dengan perisai hijau, koin yang mendekat memantul pergi, chip "Kamus tetap jujur"; lalu `bigchip` BETUL + `crowd()` (kerumunan: Baim, Napi, Santri, Arman) | `dip` | `thump` kecil, `crowd_betul` |
| 13 | IBNUL: sponsornya dapat apa? | Duo singkat, gelembung tanda tanya | `cut` | `blip` |
| 14 | Empat tingkat; semua dapat lencana + halaman Sponsor | Empat lencana berbaris naik ukuran (warna tier dari aplikasi, `chip_seq` per nama), lalu kartu usaha berlencana Sponsor di samping halaman Sponsor & Tim (`aboutSponsorsSectionTitle`) | `iris` | `tick` per lencana, `pop` |
| 15 | Mulai Emas, logo di layar pembuka di bawah "Didukung oleh". NAPI: Makin tinggi, makin besar, Ketua? Tepat! | **Ilustrasi** layar pembuka (label kecil "ilustrasi"): logo SambasKu, tagline `splashTagline`, baris "Didukung oleh"; slot terisi bertahap dari bawah dengan logo karangan "Logo usahamu": Emas 5 sedang, Intan 3 besar; **Napi** menyembul bertanya, lalu Mustika 2 paling besar mendarat di atas saat Gufron menjawab "Tepat!" | `whip` | `chime`, `sparkle` |
| 16 | Sayangnya masih kosong, sponsor baru perorangan. ARMAN: Kayak aku! Logo usahamu bisa jadi yang pertama! | Logo ilustrasi memudar, slot kembali kosong bergaris putus-putus, Gufron `sad` (REACT); Arman menyembul dari samping sambil nyengir (celetukan); lalu satu slot paling atas berdenyut kuning dengan chip "Logo usahamu di sini?" | `stack` | `crickets` pendek, lalu `sparkle` |
| 17 | KEPROK ATUH! | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 18 | CTA: jadi pendukung resmi lewat Baleho atau Komunitas (Gufron); NAPI: warung kopi atau toko emas, mana duluan jadi sponsor? pasang di Baleho atau jadi sponsor lewat Komunitas + pertanyaan komentar | Kartu CTA dengan dua layar kecil (papan Baleho, kartu Sponsor di Komunitas), judul "Jadi pendukung resmi", chip "SambasKu"; dua kartu adu ("Warung kopi" vs "Toko emas", ikon vektor) bergoyang seperti polling dengan chip komentar "Mana duluan jadi sponsor?"; frame terakhir = dua lencana toko bertanda tanya seperti frame 0 (loop) | `iris` | `swell` |

Transisi: zoom, sweep, stack, cut, glitch, whip, match, sweep, zoom, stack, dip, cut, iris, whip, stack, cut, iris. Tidak ada jenis sama berturut-turut; `sweep` 2 dari 17. BETUL APA BETUL (beat 12) dan KEPROK ATUH (beat 17) terpisah empat beat, sekitar 20 detik.

**Bahan yang dibutuhkan dari Tuan:**
1. Layar pembuka cukup **ilustrasi** (keputusan Tuan): sponsor usaha belum ada, jadi tidak perlu rekaman.
2. Rekaman **Komunitas -> kartu Sponsor -> halaman Sponsor & Tim**, sekitar 10 detik, dan rekaman **tab Baleho** di Android (papan, lalu menarik sel kosong sampai muncul estimasi biaya), sekitar 10 detik. Kalau tidak ada, digambar ulang dari ARB seperti episode 13.
3. Opsional: screenshot kartu usaha yang punya **lencana Sponsor** di daftar dan detail usaha.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Akun developer Google Play dibayar sekali (US$25) | Halaman pendaftaran Google Play Console (biaya pendaftaran satu kali) |
| Apple Developer Program dibayar tiap tahun (US$99 per tahun) | developer.apple.com/programs (keanggotaan tahunan) |
| Biaya operasional: domain, server, honorarium | `aboutSponsorsTooltip` (`mobile/lib/l10n/app_id.arb`) |
| Server dibayar bulanan, beberapa domain dibayar tahunan | koreksi Tuan (2026-12-22) |
| SambasKu tidak memakai iklan yang mengganggu (tanpa pop-up, tanpa banner yang menutupi layar) | `docs/sponsor/SPONSOR_DECK.md` bagian 5 "Janji kami" |
| Dukungan masuk dari donasi (perorangan atau usaha, boleh anonim) dan sponsor; dicatat di buku kas | `docs/api/68-api-cashflow-admin.md` 3.1a (donatur_tipe), 3.3 (refund donasi) |
| Baris "Didukung oleh" disembunyikan selama belum ada logo; sponsor saat ini baru perorangan, jadi layar pembuka masih kosong | `splash_sponsor_slot.dart` baris 116; keterangan Tuan (2026-12-22) |
| Logo sponsor tampil di layar pembuka di bawah "Didukung oleh", hanya untuk sponsor yang terhubung ke usaha dengan tingkat Emas, Intan, atau Mustika | `docs/sponsor/SPONSOR_DECK.md` 3.1; ARB `splashSupportedBy`; `mobile/lib/shared/splash/presentation/splash_sponsor_slot.dart` |
| Slot splash: Mustika 2 logo paling besar di atas, Intan 3 besar, Emas 5 sedang; Perak tidak tampil di splash | `SPONSOR_DECK.md` 3.1 |
| Lencana Sponsor di daftar dan detail usaha, semua tingkat termasuk Perak | `SPONSOR_DECK.md` 3.2; ARB `sponsorBadgeTitle*` |
| Nama pendukung tercantum di halaman Sponsor & Tim, dibuka dari Komunitas | `SPONSOR_DECK.md` 3.3; `community_list_page.dart` (kartu tim/sponsor -> `AboutRouter.sponsorshipTeam`); ARB `aboutSponsorsSectionTitle` "Sponsor & Mitra" |
| Empat tingkat: Perak, Emas, Intan, Mustika | `SPONSOR_DECK.md` 4; ARB `sponsorBadgeTitlePerak` sampai `Mustika` |
| Baleho = tab ke-3, papan promosi berbayar yang berdiri sendiri, tidak menyisip iklan ke Home atau kamus; tarif per sel 1x1 per hari per slide; pengiklan bayar ke SambasKu | `docs/BALEHO.md` 1, 2, 7; ARB `balehoHeaderTitle`, `balehoPricingUnitLine` |
| Pemesanan Baleho hanya di Android; di iOS papan hanya tampil (bayar di luar App Store) | `docs/APPLE_REVIEW_GAP.md` #4, `BalehoRouter.bookingAvailable` |
| Tidak ada arti kata yang dibayar | `SPONSOR_DECK.md` 5 "Kami tidak jual makna kata"; `docs/MONETIZE_PLAN.md` (sponsored arti kata = terlarang) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Sapaan "Muridku sekalian":** dipakai di 14 sesuai permintaan Tuan (Gufron sebagai guru). Belum aku jadikan aturan tetap; kalau mau jadi sapaan baku Gufron menggantikan "Warga Sambas sekalian", bilang saja.
- **Status rilis:** naskah menganggap SambasKu sudah tayang di **Play Store dan App Store**. Kalau salah satunya belum, kalimat hook dan beat 3 sampai 5 kusesuaikan.
- **Sponsor dan donatur nyata:** naskah tidak menyebut nama siapa pun. Kalau ada sponsor atau donatur yang setuju disebut atau logonya tampil di video, kirim nama dan logonya (dengan izin mereka), lalu satu baris terima kasih bisa ditambahkan sebelum BETUL APA BETUL. Tanpa izin, layar pembuka memakai slot karangan "Logo usahamu".
- **Harga paket:** sengaja tidak diucapkan. `SPONSOR_DECK.md` menulis harga awal Perak Rp75rb sampai Mustika Rp200rb per bulan, tapi formulir sponsorship di aplikasi masih "segera hadir". Kalau harga mau disebut, misalnya "mulai tujuh puluh lima ribu sebulan", bilang saja.
- **Cara donasi:** kartu "Donatur" di Komunitas masih halaman "segera hadir", dan blok Saweria/GitHub sudah diganti formulir. Karena itu CTA mengarah ke **Baleho** dan **sponsor lewat Komunitas** (halaman Sponsor & Tim, CTA "Lihat peluang kerja sama"). Kalau ada jalur donasi aktif (rekening, QRIS, Saweria), sebutkan dan CTA kutambah.
- **Angka biaya developer** (US$25 sekali, US$99 per tahun) hanya tampil di layar, tidak diucapkan, supaya tetap benar meski kurs berubah.
- **Suara empat penjaga:** Baim, Napi, Santri, dan Arman kini bersuara (permintaan Tuan). Suaranya belum ada di tabel "Suara karakter": pilihkan empat suara ElevenLabs yang berbeda dari mamaguf dan Ibnul sebelum generate. Baris mereka pendek (3 sampai 9 kata), jadi bisa juga direkam teman atau keluarga kalau mau terdengar lebih asli.
- **Lencana toko:** digambar vektor generik (ikon segitiga putar dan apel tidak dipakai), karena logo resmi Google Play dan App Store punya aturan merek sendiri. Kalau mau memakai badge resmi "Get it on Google Play" / "Download on the App Store", pakai file resmi dari panduan merek masing-masing.
- **Baleho:** disebut sebagai sumber pemasukan ketiga (koreksi Tuan). Tarif tidak diucapkan (nilainya dari server dan bisa berubah). Pemesanan hanya ada di Android, jadi CTA "pasang di Baleho" diperagakan dengan alur Android; di iOS papannya hanya tampil. Kalau mau ditegaskan di video, chip kecil "pesan lewat Android" bisa ditambah.
- **Urutan empat penjaga:** donasi, pendanaan, Baleho, sponsor. Sponsor sengaja terakhir karena langsung disambung pertanyaan Ibnul "sponsornya dapat apa". Kalau Tuan ingin urutan lain, bilang saja.
- **Backsound:** usul `betantang_mate.mp3` (terakhir dipakai di 11). Silakan ganti.

## Pola yang dipakai
- Hook = pertanyaan uang yang ada di kepala penonton ("siapa yang bayar?"), dijawab bertahap: "empat penjaga" diumumkan di awal sebagai siluet, lalu dibuka satu per satu (open loop bertahap).
- Kelas bersama guru: Gufron menjelaskan, murid menyela dengan pertanyaan yang ada di kepala penonton ("Apple, Ketua?", "Domain juga?", "Makin tinggi, makin besar?"), jadi penjelasan terasa seperti tanya jawab, bukan ceramah.
- Biaya ditunjukkan sebagai tagihan yang menumpuk (sekali, tahunan, bulanan), lalu dibalik INAMA terhadap tebakan paling umum (iklan menyelip di kamus). Iklan tetap ada, tapi di rumahnya sendiri (Baleho), jadi INAMA tidak bertentangan dengan Baleho.
- Empat penjaga, satu karakter per sumber dana, dan mereka memperkenalkan diri sendiri (roll call bersuara): abstrak jadi wajah dan suara (Baim donasi, Napi pendanaan, Santri Baleho, Arman sponsor perorangan). Celetukan Arman "Kayak aku!" mengikat roll call dengan pengakuan slot sponsor usaha yang masih kosong.
- Janji "arti kata nggak bisa dibeli" langsung setelah empat penjaga, dikonfirmasi BETUL APA BETUL; KEPROK menunggu sampai ajakan "logo usahamu bisa jadi yang pertama" (dua seruan tidak berdempetan).
- Kejujuran sebagai daya tarik: slot sponsor yang masih kosong diakui terang-terangan (nada sedih), lalu dibalik jadi peluang.
- Nuansa kocak yang memancing komentar: tebakan konyol ("jual sawah?"), plesetan (Apple jadi apel mahal), celengan uang jajan, pengakuan "kayak aku!", dan penutup adu pilihan "warung kopi atau toko emas?" (gampang dijawab satu kata, dan orang suka membela pilihannya).
- Akhir menyambung ke awal (loop): "mana duluan jadi sponsor?" mengalir ke hook "siapa yang bayar?".
