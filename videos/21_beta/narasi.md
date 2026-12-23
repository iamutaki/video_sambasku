---
episode: 21_beta
judul: "Kenapa logo SambasKu ada tulisan BETA?"
fitur: Label BETA di samping wordmark SambasKu: arti versi uji, aplikasi masih dikembangkan (fitur ditambah, data diperiksa), fungsi label sebagai kejujuran dan ajakan lapor, label hanya dipasang di build uji (flavors.dart isBeta => isStaging, aturan toko aplikasi), hilang saat versi final
tanggal: 2026-12-22
durasi_detik: 79.3 (satu take ElevenLabs dari Tuan, tanpa tighten: hemat 0,0 dtk)
jumlah_kata: 161
tempo_kata_per_detik: 2.03 (161 kata / 79,3 dtk, satu take)
audio: videos/21_beta/input/ElevenLabs_audio_elevenlabs-v4_[dramatic] Di s_2026-12-23T09_53_51.mp3
video: videos/21_beta/work/SambasKu Beta v1.mp4 (v1 captions.mp4 + cover.jpg, QA PASS 2026-12-23; 11 adegan, 79,27 dtk; tidak di-track)
backsound: betantang_mate.mp3 (bergilir: 16 sambas_teladan, 17 betantang_mate, 18 kapal_belon, 19 sambas_teladan)
presenter: gufron
lawan: rino
pemeran: gufron (presenter), rino (lawan bicara dominan: programmer muda yang panik mengira logo kena virus, khawatir aplikasi belum bisa dipakai, lalu paham bahwa beta itu tanda tumbuh; menutup dengan pertanyaan fitur yang ditunggu), santri (bertanya kapan label hilang); tiga suara
status: video v1 (screenshot yang sudah ada + badge vektor, belum ada rekaman)
---

# Kenapa logo SambasKu ada tulisan BETA?

Episode "tanya jawab" (bukan episode fitur), dibuat atas arahan Tuan ("pindah ke narasi 21, jelaskan mengapa ada label BETA di logo sambasku", 2026-12-22). Penomoran 20 dilewati sesuai arahan Tuan; tidak ada folder `videos/20_*`. Drama episode = Rino panik melihat label merah BETA (mengira logo kena virus), lalu belajar bahwa beta itu justru tanda aplikasi masih hidup dan tumbuh, plus undangan warga ikut menguji dan melapor. Pola episode 09 (tanya-jawab besar "kenapa harus SambasKu") versi mini.

## Brainstorming (bahan, tidak dibacakan)

**Kenapa ada episode ini:** penonton yang memasang aplikasi atau melihat rekaman video sebelumnya melihat label "BETA" merah kecil di samping logo dan bisa bertanya-tanya; dijawab langsung dengan video.

**Fakta inti (dari kode dan dokumen, 2026-12-22):**
- Label "BETA" = widget `BetaBadge` (`mobile/lib/core/widgets/beta_badge.dart`): chip kecil warna destructive (merah), teks putih 9 px huruf tebal, muncul di samping wordmark "SambasKu" (`BrandWordmark` di `brand_logo.dart`, default `showBetaBadge: true`) di header halaman (Kamus, Eksplorasi, Profil, Aktivitas, Baleho; disembunyikan di sidebar `shell_sidebar.dart`).
- Muncul hanya kalau `F.isBeta`, dan `F.isBeta => isStaging` (`flavors.dart`): label hanya ada di build uji (flavor staging). Komentar kode: "Label BETA di samping wordmark header. Hanya staging: App Store 2.2 menolak build produksi berlabel beta." (aturan toko aplikasi: aplikasi produksi tidak boleh mengaku beta). Perubahan ini commit mobile `5f7e988b` "fix(flavor): label BETA hanya di staging (App Store 2.2)", 3 Des 2026; dipantau di `docs/APPLE_REVIEW_GAP.md` baris 7 dan cek manual `docs/IOS_TES_MANUAL.md` "#7 Build production: tidak ada label BETA".
- Versi Android masih closed testing di toko aplikasi; akses beta tester lewat mail@sambasku.com (`docs/STORE_LISTING.md`).
- Aplikasi masih tumbuh: fitur baru terus lahir (Bejelujor 16, Tujuman 17, Merangkai 18, dan masih berlanjut), data kontribusi warga terus diperiksa (alur verifikasi episode 04).
- Umpan balik warga masuk lewat tombol laporkan/usulkan yang ada di karya, usaha, kamus, dll.

**Sudut cerita (satu sudut per episode):**
- A. **Penjelasan label + undangan ikut menguji (dipilih):** label itu jujur, bukan aib; beta = kesempatan warga melapor dan mengusulkan sebelum final.
- B. Sudut "gebrakan teknis" (aturan toko aplikasi, staging vs produksi): terlalu dalam untuk penonton awam, cukup satu kalimat "label memang hanya untuk versi uji" di naskah.
- C. Sudut sejarah rilis (kapan beta dimulai, kapan final): tanggal tidak dijanjikan di naskah (keputusan rilis milik Tuan).

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `RINO:` = lawan bicara dominan (busurnya: programmer muda, cepat panik lalu cepat semangat). `SANTRI:` = selaan (kapan label hilang). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

Di samping logo SambasKu, ada label merah kecil: BETA.
RINO: Logo kena virus ya, Ketua?!
Bukan virus, Rino. Tanda aplikasi masih tumbuh.

Muridku sekalian, ini arti labelnya.
BETA artinya versi uji.
Aplikasi ini masih dikembangkan, belum final.
RINO: Belum final? Berarti belum bisa dipakai, dong?
INAMA SYUDUDU!
PENONTON: Ooooh!
Kamus, Eksplorasi, sampai permainan: semua sudah jalan.
Yang masih berubah, fitur terus ditambah, data terus diperiksa.

Bejelujor, Tujuman, Merangkai: fitur baru lahir belakangan ini.
Usaha pun terus diisi warga.
Tiap pekan bisa ada kejutan.

RINO: Terus kenapa nggak dibuang saja labelnya, Ketua?
Dipasang justru untuk jujur.
Kalau ada yang berubah atau salah, itu wajar.
Ketik salah, data kurang pas, aplikasi ngadat: laporkan.
Laporanmu jadi bahan perbaikan.
BETUL APA BETUL?
PENONTON: BETULLL!

SANTRI: Kapan labelnya hilang, Ketua?
Saat versi final dirilis, Santri.
Di kode aplikasi, label memang hanya untuk versi uji.
Versi final: bersih, tanpa label.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Kalau bertemu label BETA, anggap ajakan ikut menguji.
Aplikasi tumbuh, kamu saksinya.
RINO: Fitur apa yang kamu tunggu sebelum versi final? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 19). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Rino** = programmer muda, cepat panik lalu cepat semangat (pakai suara Rino yang sama dengan episode 15). **Santri** = polos dan sopan (pakai suara yang sama dengan 17 dan 18). Catat ketiganya di tabel "Suara karakter" `skill/karakter.md` (belum ada yang tercatat di sana). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA dan KEPROK cukup baris kosong. Ucapan: "BETA" dibaca "be-ta", "SambasKu" (sam-bas-ku), "Bejelujor" (be-je-lu-jor), "Tujuman" (tu-ju-man), "Merangkai" normal.

```
Mamaguf: [dramatic] Di samping logo SambasKu, ada label MERAH kecil: BETA.
Rino: [panicking] Logo kena VIRUS ya, Ketua?!
Mamaguf: [laughs] Bukan virus, Rino. Tanda aplikasi masih TUMBUH.

Mamaguf: [warmly] Muridku sekalian, ini arti labelnya.
Mamaguf: [confident] BETA artinya VERSI UJI.
Mamaguf: [cheerful] Aplikasi ini masih dikembangkan, belum final.
Rino: [worried] Belum final? Berarti belum bisa DIPAKAI, dong?
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [energetic] Kamus, Eksplorasi, sampai permainan: semua SUDAH JALAN.
Mamaguf: [reassuring] Yang masih berubah: fitur terus DITAMBAH, data terus DIPERIKSA.

Mamaguf: [excited] Bejelujor, Tujuman, Merangkai: fitur baru LAHIR belakangan ini.
Mamaguf: [cheerful] Usaha pun terus DIISI warga.
Mamaguf: [playfully] Tiap pekan bisa ada KEJUTAN.

Rino: [curious] Terus kenapa nggak DIBUANG saja labelnya, Ketua?
Mamaguf: [serious] Dipasang justru untuk JUJUR.
Mamaguf: [reassuring] Kalau ada yang berubah atau salah, itu WAJAR.
Mamaguf: [cheerful] Ketik salah, data kurang pas, aplikasi NGADAT: laporkan.
Mamaguf: [energetic] Laporanmu jadi bahan PERBAIKAN.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Santri: [curious] Kapan labelnya hilang, Ketua?
Mamaguf: [confident] Saat versi FINAL dirilis, Santri.
Mamaguf: [teaching] Di kode aplikasi, label memang HANYA untuk versi uji.
Mamaguf: [happy] Versi final: bersih, TANPA label.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Kalau bertemu label BETA, anggap AJAKAN ikut menguji.
Mamaguf: [warmly] Aplikasi tumbuh, kamu SAKSINYA.
Rino: [eager] Fitur apa yang kamu TUNGGU sebelum versi final? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "Logo kena virus ya, Ketua?!" (punchline hook).
- `crowd_ooh` setelah INAMA SYUDUDU.
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (INAMA babak 2, BETUL babak 4, KEPROK babak 6). Urutan sengaja dibalik dari 19 (di 19 BETUL dulu baru INAMA) supaya pola antarepisode tidak hafalan.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Rino** = `orang_5`, **Santri** = `orang_2`.

1. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Di samping logo SambasKu, ada label merah kecil: beta.
```

2. **Rino** -> `orang_5`

```
Logo kena virus ya, Ketua?!
```

3. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bukan virus, Rino. Tanda aplikasi masih tumbuh.

Muridku sekalian, ini arti labelnya.
Beta artinya versi uji.
Aplikasi ini masih dikembangkan, belum final.
```

4. **Rino** -> `orang_5`

```
Belum final? Berarti belum bisa dipakai, dong?
```

5. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Inama syududu!

Kamus, Eksplorasi, sampai permainan: semua sudah jalan.
Yang masih berubah: fitur terus ditambah, data terus diperiksa.

Bejelujor, Tujuman, Merangkai: fitur baru lahir belakangan ini.
Usaha pun terus diisi warga.
Tiap pekan bisa ada kejutan.
```

6. **Rino** -> `orang_5`

```
Terus kenapa nggak dibuang saja labelnya, Ketua?
```

7. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Dipasang justru untuk jujur.
Kalau ada yang berubah atau salah, itu wajar.
Ketik salah, data kurang pas, aplikasi ngadat: laporkan.
Laporanmu jadi bahan perbaikan.
Betul apa betul? ...
```

8. **Santri** -> `orang_2`

```
Kapan labelnya hilang, Ketua?
```

9. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Saat versi final dirilis, Santri.
Di kode aplikasi, label memang hanya untuk versi uji.
Versi final: bersih, tanpa label.

Keprok atuh!

Kalau bertemu label beta, anggap ajakan ikut menguji.
Aplikasi tumbuh, kamu saksinya.
```

10. **Rino** -> `orang_5`

```
Fitur apa yang kamu tunggu sebelum versi final? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 19, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Catatan untuk Tuan"); waktunya dipetakan `vidmap.py` setelah rekaman masuk. Episode ini enak produksinya: hanya butuh dua sampai tiga potongan rekaman, sisanya motion graphic.

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = chip "BETA" itu sendiri (dibuat ulang vektor, jangan screenshot untuk yang dianimasikan).

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | Di samping logo ada label merah kecil BETA; RINO: logo kena virus?! bukan virus, tanda tumbuh | `L1` poster | `maroon` | Frame 0 bergerak: wordmark "SambasKu" besar + chip BETA merah berdenyut menarik perhatian; `kwords` "KENAPA BETA?" (kata "BETA" kuning); Duo Rino `panic` + gelembung 4 kata | (awal) | `whoosh`, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian; BETA artinya versi uji | `L3` kinetik | `navy` | Chip BETA membesar jadi hero, teks besar "VERSI UJI" menyusul huruf demi huruf; chip berputar pelan | `match` (chip BETA dari wordmark beat 1 terbang jadi hero) | `pop`, `riser` |
| 3 | Masih dikembangkan, belum final | `L2` layar penuh (tanpa judul) | `teal` | Chip BETA di tengah, kartu-kartu kecil "fitur" menempel dan lepas (tumbuh, belum selesai); `--sparse` disengaja | `stack` | `pop` beruntun |
| 4 | RINO: belum bisa dipakai, dong? INAMA SYUDUDU! | `L5` close-up | `maroon` | Close-up Rino `worry` (maks 1,2 dtk), lalu `bigchip` INAMA; chip "BELUM FINAL?" pecah | `cut` | `riser`, `chime`, `crowd_ooh` |
| 5 | Kamus, Eksplorasi, permainan: semua jalan; fitur ditambah, data diperiksa | `L4` split | `plum` | Kiri: tiga kartu fitur (kamus, peta eksplorasi, kartu permainan) dengan tanda centang; kanan: rekaman header halaman (wordmark + badge BETA), loupe pada badge | `whip` | `sparkle` |
| 6 | Bejelujor, Tujuman, Merangkai: fitur baru lahir; tiap pekan kejutan | `L1` | `teal` | Poster tiga kartu game berjajar melesat masuk dengan label "BARU"; angka episode kecil di pojok (16, 17, 18) | `match` (kartu fitur dari beat 5 meluncur jadi kartu game) | `whoosh`, `pop` |
| 7 | RINO: kenapa nggak dibuang saja labelnya? Dipasang justru untuk jujur | `L4` split | `plum` | Kiri: Rino `shrug` + gelembung; kanan: chip BETA diberi kartu "JUJUR" terpasang seperti medali; tanpa emoji | `glitch` | `boing`, `chime` |
| 8 | Kalau ada yang salah itu wajar; ketik salah, data kurang pas, aplikasi ngadat: laporkan; laporanmu bahan perbaikan | `L6` UI zoom, `PIP` | `navy` | Rekaman tombol "Laporkan" di detail karya atau usaha; chip daftar "ketik salah / data kurang pas / aplikasi ngadat" muncul satu per satu; jari telunjuk menekan | `stack` | `tap`, `pop` beruntun |
| 9 | BETUL APA BETUL? + BETULLL! | `L3` | `navy` | `betul()` + kerumunan; kartu laporan dari beat 8 terbang jadi latar chip BETUL | `match` (kartu laporan) | `sparkle`, `crowd_betul` |
| 10 | SANTRI: kapan labelnya hilang? Saat final; label hanya di versi uji; final bersih tanpa label | `L1` | `teal` | Duo Santri + gelembung kiri; kanan: dua wordmark berdampingan "versi uji (ada BETA)" lalu chip BETA terlepas terbang pergi menyisakan wordmark bersih; rekaman header tanpa badge bila ada | `whip` | `whoosh`, `sparkle` |
| 11 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 12 | CTA: anggap ajakan ikut menguji; aplikasi tumbuh kamu saksinya; RINO: fitur apa yang ditunggu? | `L1` | `sun` | Wordmark bersih + chip BETA kecil duduk manis di pojok seperti stempel; kartu komentar "Fitur yang kutunggu: ___" bergoyang; `loop` ke hook (chip berdenyut) | `iris` | `swell` |

Transisi berurutan: (awal), match, stack, cut, whip, match, glitch, stack, match, whip, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (chip BETA, kartu fitur, kartu laporan); `sweep` tidak dipakai, `glitch` 1. BETUL (beat 9), INAMA (beat 4), KEPROK (beat 11): urutan dibalik dari 19 (INAMA dulu, BETUL belakangan), BETUL dan KEPROK berjarak 2 babak (boleh, minimal satu).

**Cek audit komposisi rencana:** adegan tanpa judul (3) dan `L3` (2, 9, 11) memecah deret standar; `PIP` hanya 1 adegan rekaman penuh (8) plus potongan di 5 dan 10; presenter keluar penuh di beat 3 dan 4 (isi yang menang); latar 5 keluarga (navy 3, teal 3, plum 2, maroon 2, sun 2; terbanyak 25 persen).

**Momen lucu (minimal 3, tersebar):** Rino panik "logo kena virus" (hook), Rino "belum bisa dipakai, dong?" dibalik INAMA (beat 4), Rino "kenapa nggak dibuang saja" + medali kejujuran (beat 7), "aplikasi ngadat" (beat 8), penutup (beat 12).

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Label "BETA" merah kecil di samping wordmark SambasKu di header aplikasi | `mobile/lib/core/widgets/beta_badge.dart` (chip destructive, 9 px, tebal); `brand_logo.dart` `showBetaBadge` default true, terpasang di header Kamus (`home_search_page.dart:147`), Eksplorasi (`explore_page.dart:157`), Profil (`profile_page.dart:408`), Aktivitas (`activity_page.dart:66`) |
| BETA artinya versi uji; aplikasi masih dikembangkan | `flavors.dart` komentar "Label BETA di samping wordmark header"; `docs/STORE_LISTING.md` "Versi Android masih dalam tahap closed testing" |
| Aplikasi sudah jalan: kamus, eksplorasi, permainan | `skill/app_facts.md` tabel fitur; episode 03 sampai 19 membahasnya |
| Fitur terus ditambah: Bejelujor, Tujuman, Merangkai baru lahir | `videos/README.md` episode 16, 17, 18 (fitur-fitur terbaru) |
| Data terus diperiksa; laporan warga jadi bahan perbaikan | Alur verifikasi dan tombol laporkan (episode 04 `videos/04_verifikasi`; ARB `report*` di karya/usaha/kamus) |
| Label hanya dipasang di versi uji (staging); versi produksi tidak berlabel | `flavors.dart:21` `static bool get isBeta => isStaging;` dan komentar "App Store 2.2 menolak build produksi berlabel beta"; commit mobile 5f7e988b "fix(flavor): label BETA hanya di staging (App Store 2.2)"; `docs/APPLE_REVIEW_GAP.md` baris 7; `docs/IOS_TES_MANUAL.md` cek "#7" |
| Versi final: bersih tanpa label | Konsekuensi kode di atas (label hilang saat build produksi/final); keputusan kapan rilis final milik Tuan, tanggal tidak dijanjikan di naskah |
| Badge disembunyikan di sidebar | `shell_sidebar.dart:60` `BrandWordmark(height: 18, showBetaBadge: false)` (tidak dipakai di naskah, catatan produksi saja) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Arahan Tuan (2026-12-22):** episode ini atas permintaan "pindah ke narasi 21, jelaskan mengapa ada label BETA di logo sambasku". Nomor 20 dilewati sesuai arahan; kalau ternyata 20 akan dipakai untuk episode lain, baris README tinggal disisipkan.
- **Sudut dipilih sendiri:** label BETA diterangkan sebagai tanda versi uji + undangan ikut menguji dan melapor. Toko aplikasi tidak disebut nama di naskah (aturan AGENTS: sebut lembaga sungguhan harus iya dulu); kalau Tuan mau menyebut "Play Store" atau "App Store", satu kalimat di babak 5 tinggal ditambah (sudut B di Brainstorming).
- **Tanggal final tidak dijanjikan** di naskah (keputusan rilis Tuan); kalau sudah ada rencana tanggal, bagian "kapan labelnya hilang" bisa diisi lebih konkret.
- **Suara:** tiga suara (Mamaguf, Rino, Santri). Pakai suara Rino yang sama dengan episode 15 dan suara Santri yang sama dengan 17 dan 18, lalu catat ketiganya di tabel "Suara karakter" `skill/karakter.md` (Rino, Santri, dan yang lain masih belum tercatat).
- **Suara VoiceStudio (person target):** Gufron `gufron`, Rino `orang_5`, Santri `orang_2`. Generate: `/start-voicestudio episode 21` (per baris, profil sesuai karakter; peta di tabel "Suara karakter" `skill/karakter.md`).
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Kontak beta tester (mail@sambasku.com)** tidak dimasukkan naskah; kalau Tuan mau, tambahkan di caption/teks layar penutup saja (jangan dibacakan supaya durasi aman).
- **Backsound:** `betantang_mate.mp3` (giliran; 19 memakai sambas_teladan).
- **Lawan dominan Rino:** programmer muda cocok untuk episode teknis (pola 15); kalau Tuan mau tokoh lain, label `RINO:` tinggal diganti.

## Pola yang dipakai
- Hook = detail kecil yang mencolok (label merah di logo) dibesarkan jadi salah paham lucu ("logo kena virus"), jawaban sebenarnya ditahan sampai babak 2; penutup menyambung ke hook (chip BETA muncul lagi sebagai stempel di pojok, loop).
- Struktur tanya-jawab: setiap keberatan Rino (virus, belum bisa dipakai, kenapa nggak dibuang) menjawab satu lapis penjelasan (versi uji, sudah jalan, kejujuran); Santri menutup dengan pertanyaan kapan label hilang.
- Seruan dibalik urutannya dari 19 (INAMA dulu di babak 2, BETUL di babak 4, KEPROK babak 6) supaya pola antarepisode tidak hafalan; INAMA tetap di titik penyangkalan ("belum bisa dipakai, dong?").
- Klaim teknis (label hanya di versi uji) dibuktikan kode dan dicatat di tabel Fakta; tanggal rilis final tidak dijanjikan.

## Produksi v1 (2026-12-23)
- **Arahan Tuan:** "generate 21, gunakan asset yang sudah ada, suara elevenlabs sudah ada". Generate VoiceStudio yang sempat jalan dihentikan; take ElevenLabs Tuan dipakai (dari `input/asli/` dipindah ke `input/`, `tighten.py` hemat 0,0 dtk jadi dipakai apa adanya).
- **Audio:** 79,28 dtk, Whisper turbo cocok 161/161 kata. Take mengucapkan "label memang hanya untuk versi uji", jadi baris naskah 22 diikutkan ke audio (162 jadi 161 kata). `asr.json`: "Bejelujur" jadi Bejelujor. `speakers.py 2:rino 7:rino 14:rino 20:santri 27:rino`. Jeda BETUL 1,97 dtk.
- **Layar:** tanpa rekaman. Dipakai screenshot `asset_library` (`work/roles.json`): Eksplorasi dan detail/daftar usaha (19), Permainan (17), beranda Kamus (03, dipotong ke menu supaya foto warga di "Jinye biak" tidak ikut). Jalur lapor memakai yang benar-benar ada di aplikasi: "Usulkan perubahan" (detail usaha) dan kartu "Punya kritik atau saran?" (Eksplorasi).
- **Digambar ulang:** wordmark = SVG resmi aplikasi (`input/sambasku_wordmark.png`), badge BETA = vektor persis `BetaBadge` (warna, ukuran, posisi). Kartu kode `flavors.dart` / `isBeta => isStaging` = teks kode asli. Sampul: screenshot Eksplorasi asli + badge vektor di posisi header staging.
- **Adegan (BND):** 0 hook 0-10,8 (L1 maroon), 1 arti BETA 10,8-16,15 (L3 navy, match: chip terbang dari logo), 2 dikembangkan 16,15-19,3 (L2 teal), 3 Rino + INAMA 19,3-23,65 (L5 maroon), 4 sudah jalan / masih berubah 23,65-32,25 (L4 plum), 5 fitur baru 32,25-40,75 (L6 PIP teal, match: foto Eksplorasi jadi ponsel), 6 kenapa nggak dibuang + medali JUJUR 40,75-45,85 (L4 plum), 7 laporkan 45,85-54,88 (L6 PIP navy), 8 BETUL 54,88-57,95 (L3 plum, match: kartu kritik jadi chip), 9 kapan hilang + kode + header tanpa label 57,95-68,35 (L1 teal), 10 KEPROK + CTA 68,35-akhir (sun).
- **QA:** `frames --guides --marks` bersih di semua batas adegan dan pop, sapuan `marks` clean (793 frame), `face_qa` PASS, `assemble.py` dan `capt.py` semua PASS (-14,1 LUFS, -1,0 dBTP, 50 cue SFX), `comp_audit` mp4: median isi 34 persen; satu WARN di adegan 7 (13 persen, layar Eksplorasi bertema gelap, catatan 16; alasannya di komentar adegan).
- **Belum:** rekaman header staging dengan badge asli (requirement 1) untuk v2 kalau Tuan mau. Backsound `betantang_mate.mp3` berstatus `izin` (lagu daerah publik); cantumkan kredit lagu di caption postingan.

## Retro produksi (2026-12-23, setelah QA PASS v1)
| Item | Tindakan | File |
|---|---|---|
| Sempat generate VoiceStudio padahal take ElevenLabs sudah ada di `input/asli/` | Aturan baru (Tuan): ada take ElevenLabs = pakai itu; belum ada suara = tanya Tuan dulu | `SKILL.md`, `skill/narasi.md`, `.claude/skills/start-voicestudio/SKILL.md` (commit 8507b11) |
| QA FAIL hook diam 0-2 dtk (logo selesai pop sebelum frame 0) | Sudah ditangkap alat (`qa.py`); diperbaiki dengan pop mulai -0,22 dtk, header naik-turun, kilau, cincin di kata "logo" | - |
| `ctag` di `CHIP_Y` menabrak judul `hswap` (S4, S7), hanya terlihat di lembar kontak | Aturan: chip di bawah judul di y 520 | `skill/pelajaran.md` poin 33 |
| Tag BARU lewat `mark(label=)` tidak muncul | Docstring engine diperjelas + aturan | `engine/scene_kit.py`, `skill/pelajaran.md` poin 34 |
| `comp_audit` isi kecil: logo dan kartu kode melayang (13, 6, 8 persen) | Perluasan catatan 16: bar kaca `LIFT` di belakang logo | `skill/pelajaran.md` catatan 16 |
| Stiker VIRUS? saat pop keluar area aman, foto Eksplorasi tumbuh ke pita caption | Sudah ditangkap alat (`frames --guides`) | - |
| Pola yang berhasil: wordmark resmi dari SVG aplikasi lewat `qlmanage`, badge dari geometri widget | Dicatat sebagai aset dan resep | `skill/app_facts.md` "Label BETA" |

