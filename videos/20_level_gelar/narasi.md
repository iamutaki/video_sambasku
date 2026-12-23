---
episode: 20_level_gelar
judul: "Gelarmu masih Peninjau?"
fitur: Level, gelar, streak, dan Pencapaian di profil publik (ketuk foto atau nama di tab Profil); 15 level dengan gelar Peninjau sampai Legenda, poin dari karya yang disetujui (kata baru 15, makna 6, usaha 25, dan lainnya), poin turun kalau karya dicabut, streak dengan 1 hari grace, Lencana (terbuka, belum dibuka dengan progres), bingkai profil, Bagikan kartu
tanggal: 2026-12-22
durasi_detik: 80.1 (satu take ElevenLabs 77,8 dtk empat suara, plus jeda 0,8 dtk untuk tawa penonton, 0,3 dtk sebelum dan 0,7 dtk sesudah MAQOLI INA, 0,5 dtk setelah KEPROK)
jumlah_kata: 167
tempo_kata_per_detik: 2.1 (167 kata / 80,1 dtk)
audio: videos/20_level_gelar/input/ElevenLabs_20_jeda.wav (dari satu take di input/asli, jeda disisipkan; dipisah per suara oleh speakers.py)
video: videos/20_level_gelar/work/SambasKu Level Gelar v1 captions.mp4
backsound: betantang_mate.mp3 (bergantian: 17 betantang_mate, 18 kapal_belon, 19 sambas_teladan)
presenter: gufron
lawan: napi
pemeran: gufron (presenter), napi (lawan bicara dominan: kaget Legenda butuh 90 ribu poin, lalu semangat setelah tahu langkah pertamanya dekat; menutup dengan pertanyaan komentar), arman (mengira poin dari rajin buka aplikasi), baim (bertanya kalau karya dicabut); tiga suara murid + Mamaguf
status: video v1
---

# Gelarmu masih Peninjau?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur yang tampil di profil setiap pengguna tapi belum pernah dibahas: level, gelar, streak, dan Lencana. Drama episode = Napi kaget gelar tertinggi butuh sembilan puluh ribu poin, lalu dibalik dengan seruan `MAQOLI INA`: langkah pertama naik gelar cuma butuh satu kata baru plus satu makna. Sudutnya naik gelar lewat karya, bukan "data masih kosong, ayo isi" (sudah dipakai 12, 13, 19).

Seruan titik balik memakai `MAQOLI INA` (masukan Tuan: jangan selalu INAMA SYUDUDU; 17 sampai 19 memakai INAMA).

## Brainstorming (bahan, tidak dibacakan)

**Letak di aplikasi:**
- Level dan Lencana ada di **profil publik**: tab Profil, ketuk foto atau nama (`profile_page.dart` `openPublicProfile`), sampul profil memuat label "Level" dengan lencana angka level dan tombol "Lencana" (`profile_cover_glass_band.dart`, `profile_achievement_hero_button.dart`, ARB `profileCoverLevelLabel`, `profileAchievementBadgesSection`).
- Ketuk Level membuka sheet "Level {level} - {title}" berisi progres "{points} / {next}", "Streak {days} hari", dan dua penjelasan: "Poin dihitung dari karya yang sudah disetujui. Kalau karya dicabut, poin bisa turun." serta "Streak dihitung dari aktivitas 90 hari terakhir (WIB), dengan 1 hari grace." (`profile_leveling_chip.dart`).

**Level dan gelar (`api/src/modules/leveling/domain/leveling.ts`):**
- 15 level. Ambang poin: 0, 20, 80, 200, 600, 1400, 2800, 5000, 8000, 12000, 18000, 27000, 40000, 60000, 90000.
- Gelar per level: Peninjau (1), Pencatat (2), Penyumbang (3), Pengumpul (4), Penggiat (5), Penjaga Jejak (6), Penghubung (7), Pewaris (8), Penjaga Warisan (9), Sesepuh (10), Tetua (11), Pengayom (12), Pelestari (13), Empu (14), Legenda (15).
- Poin per karya yang disetujui: usaha 25, tempat 20, kuliner 20, kata 15, acara 15, artikel 10, makna 6, verifikasi 6, contoh 5, pengucapan 5, foto kata 4, audio kata 4, pantun 3, Jinye 3, edit data 3, upvote diterima 1. Impor massal setengah poin; kata dari bahasa yang datanya sangat sedikit dapat pengali (tidak disebut di naskah).
- Contoh di naskah: kata baru 15 + makna 6 = 21 poin, melewati ambang Level 2 (20 poin) = Pencatat.

**Streak (`streak.ts`):** hari dengan aktivitas menambah streak; satu hari bolong dipakai sebagai grace dan streak lanjut; dua hari bolong berurutan menghentikan streak. Aktivitas yang dihitung luas: kontribusi kata, pantun, komentar, kunjungan tempat dan usaha, bagikan kartu, Jinye, dan lainnya (`STREAK_ACTIVITY_KINDS`).

**Pencapaian (`docs/ACHIEVEMENT.md`, ARB `achievement*`):**
- Halaman "Pencapaian": bagian "Dimiliki" dan "Belum dibuka", ringkasan "{unlocked} dari {total} dibuka", lencana terkunci menampilkan "Progres: {current}/{target}".
- Kategori: Kohort, Kontribusi, Komunitas, Kualitas, Momen. Hadiah bisa berupa bingkai profil ("Bingkai profil diperbarui", "Pilih bingkai yang sudah kamu miliki").
- "Bagikan kartu", caption "Aku baru membuka pencapaian \"{title}\" di SambasKu."
- Katalog lencana diatur admin dan dicek berkala (scan tiap 6 jam), jadi naskah tidak menyebut nama lencana tertentu dan tidak menjanjikan lencana terbuka seketika.

**Sudut cerita:**
- A. **Gelar Legenda terasa jauh, langkah pertama dekat (dipilih):** angka besar sebagai lelucon, contoh kecil yang bisa langsung dicoba sebagai titik balik.
- B. Poin = karya yang disetujui, bukan rajin buka aplikasi (dipakai sebagai selaan Arman).
- C. Kejujuran sistem: poin turun kalau karya dicabut (dipakai sebagai selaan Baim).
- D. Adu gelar antarteman: dipakai di pertanyaan komentar. Papan peringkat mingguan Baleho masih "sedang disiapkan" (ARB `balehoWeeklyLeaderboardComingSoonBody`), jangan dijanjikan.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `NAPI:` = lawan bicara dominan (busurnya: kaget, semangat, lalu menantang penonton). Murid lain menyela: `ARMAN:` (mengira poin dari buka aplikasi), `BAIM:` (kalau karya dicabut). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

NAPI: Ketua, gelarku masih Peninjau. Kapan jadi Legenda?
Legenda? Sembilan puluh ribu poin, Napi.
NAPI: Sembilan puluh ribu? Aku pensiun duluan!
PENONTON: (tertawa)

Muridku sekalian, buka Profil, ketuk foto profilmu.
Di sampul ada Level, ketuk untuk lihat gelar dan poinmu.
Ada lima belas gelar, dari Peninjau sampai Legenda.

ARMAN: Poinnya dari rajin buka aplikasi, Ketua?
Bukan dari scroll, tapi dari karya.
Tambah kata baru, lima belas poin.
Tulis makna, enam poin.
Usulkan usaha, dua puluh lima poin.

MAQOLI INA!
PENONTON: Wooow!
Satu kata baru plus satu makna, kamu langsung naik jadi Pencatat.
Poinnya dihitung dari karya yang sudah disetujui.
BAIM: Kalau karyaku dicabut, Ketua?
Poinnya ikut turun, jadi tetap jujur ya.

Aktif tiap hari, streak-mu jalan.
Bolong sehari masih aman, bolong dua hari putus.
Makin banyak kamu catat, makin naik gelarmu, makin lengkap kamus Sambas.
BETUL APA BETUL?
PENONTON: BETULLL!

Ketuk Lencana, lihat pencapaian yang sudah terbuka.
Yang belum terbuka ada progresnya.
Pasang bingkai di foto profil, lalu Bagikan kartu.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ayo, naikkan gelarmu bersama SambasKu!
NAPI: Gelarmu sekarang apa, Peninjau atau sudah Pencatat? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 19). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Napi** = suara paling sering di episode ini (semangat, gampang kaget), **Arman** = santai dan sok tahu, **Baim** = jenaka. Pakai suara Napi, Arman, dan Baim yang SAMA dengan episode sebelumnya, dan catat di tabel "Suara karakter" `skill/karakter.md`. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah MAQOLI INA, KEPROK, dan punchline "pensiun duluan" cukup baris kosong. Ucapan: "MAQOLI INA" (ma-ko-li i-na, seperti MAKOLI di episode lama), "streak" (strik), "scroll" (skrol).

```
Napi: [whining] Ketua, gelarku masih Peninjau. Kapan jadi LEGENDA?
Mamaguf: [chuckles] Legenda? SEMBILAN PULUH RIBU poin, Napi.
Napi: [shocked] Sembilan puluh RIBU? Aku pensiun duluan!

Mamaguf: [warmly] Muridku sekalian, buka Profil, ketuk foto profilmu.
Mamaguf: [cheerful] Di sampul ada Level, ketuk untuk lihat gelar dan poinmu.
Mamaguf: [proud] Ada LIMA BELAS gelar, dari Peninjau sampai Legenda.

Arman: [smug] Poinnya dari rajin buka aplikasi, Ketua?
Mamaguf: [playfully] Bukan dari scroll, tapi dari KARYA.
Mamaguf: [energetic] Tambah kata baru, LIMA BELAS poin.
Mamaguf: [energetic] Tulis makna, ENAM poin.
Mamaguf: [excited] Usulkan usaha, DUA PULUH LIMA poin.

Mamaguf: [shouting] MAQOLI INA!

Mamaguf: [excited] Satu kata baru plus satu makna, kamu langsung naik jadi PENCATAT.
Mamaguf: [confident] Poinnya dihitung dari karya yang sudah disetujui.
Baim: [worried] Kalau karyaku dicabut, Ketua?
Mamaguf: [reassuring] Poinnya ikut TURUN, jadi tetap jujur ya.

Mamaguf: [cheerful] Aktif tiap hari, streak-mu jalan.
Mamaguf: [playfully] Bolong sehari masih aman, bolong DUA hari putus.
Mamaguf: [passionate] Makin banyak kamu catat, makin naik gelarmu, makin lengkap kamus Sambas.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Mamaguf: [curious] Ketuk Lencana, lihat pencapaian yang sudah terbuka.
Mamaguf: [encouraging] Yang belum terbuka ada progresnya.
Mamaguf: [cheerful] Pasang bingkai di foto profil, lalu Bagikan kartu.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Ayo, naikkan gelarmu bersama SambasKu!
Napi: [playfully] Gelarmu sekarang apa, Peninjau atau sudah Pencatat? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "Aku pensiun duluan!" (punchline Napi).
- `crowd_wow` setelah MAQOLI INA (info paling menarik, bukan twist penyangkalan, jadi `wow` bukan `ooh`).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Napi** = `orang_3`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Arman** = `orang_4`, **Baim** = `orang_1`.

1. **Napi** -> `orang_3`

```
Ketua, gelarku masih Peninjau. Kapan jadi legenda?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Legenda? Sembilan puluh ribu poin, Napi.
```

3. **Napi** -> `orang_3`

```
Sembilan puluh ribu? Aku pensiun duluan!
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, buka Profil, ketuk foto profilmu.
Di sampul ada Level, ketuk untuk lihat gelar dan poinmu.
Ada lima belas gelar, dari Peninjau sampai Legenda.
```

5. **Arman** -> `orang_4`

```
Poinnya dari rajin buka aplikasi, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bukan dari scroll, tapi dari karya.
Tambah kata baru, lima belas poin.
Tulis makna, enam poin.
Usulkan usaha, dua puluh lima poin.

Maqoli ina!

Satu kata baru plus satu makna, kamu langsung naik jadi pencatat.
Poinnya dihitung dari karya yang sudah disetujui.
```

7. **Baim** -> `orang_1`

```
Kalau karyaku dicabut, Ketua?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Poinnya ikut turun, jadi tetap jujur ya.

Aktif tiap hari, streak-mu jalan.
Bolong sehari masih aman, bolong dua hari putus.
Makin banyak kamu catat, makin naik gelarmu, makin lengkap kamus Sambas.
Betul apa betul? ...


Ketuk Lencana, lihat pencapaian yang sudah terbuka.
Yang belum terbuka ada progresnya.
Pasang bingkai di foto profil, lalu Bagikan kartu.

Keprok atuh!

Ayo, naikkan gelarmu bersama SambasKu!
```

9. **Napi** -> `orang_3`

```
Gelarmu sekarang apa, Peninjau atau sudah Pencatat? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 19, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`tap_at()` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, grid kanvas `BG_GRID='lines'`, beberapa adegan tanpa judul supaya `comp_audit` tidak mencatat lebih dari 3 adegan standar berturut-turut. Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Layar yang dibutuhkan"). Nama dan foto akun di rekaman harus akun uji, atau diblur lalu dibakar dengan `privacy.py burn` sebelum commit (repo publik).

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | NAPI: gelarku masih Peninjau, kapan Legenda? Sembilan puluh ribu poin | `L1` poster | `plum` | Frame 0 bergerak: tangga 15 anak tangga menjulang keluar layar, Napi kecil di anak tangga pertama berlabel "Peninjau", puncaknya berkilau "Legenda"; `kwords` "PENINJAU / LEGENDA?"; angka "90.000" jatuh berdebum di puncak; Duo Napi `confused` | (awal) | `whoosh`, `thump` |
| 2 | NAPI: Aku pensiun duluan! | `L5` close-up | `maroon` | Close-up Napi `shock` (1,0 dtk), rambut kartun memutih sebentar lalu kembali, tongkat kecil muncul di tangannya (lelucon untuk diri sendiri) | `zoom` | `boing`, `crowd_laugh` |
| 3 | Buka Profil, ketuk foto profilmu; di sampul ada Level | `L6` UI zoom, `PIP` | `navy` | Rekaman: tab Profil, `tap_at` foto profil, profil publik terbuka, loupe ke label "Level" dan lencana angka di sampul, `tap_at` Level, sheet "Level {level} - {title}" dengan progres poin | `match` (anak tangga jadi lencana angka) | `tap`, `pop` |
| 4 | Ada lima belas gelar, dari Peninjau sampai Legenda | `L3` kinetik (tanpa judul) | `teal` | 15 gelar menggulung cepat seperti papan skor (Peninjau, Pencatat, Penyumbang, ... Empu, Legenda), berhenti dengan kilau di Legenda; angka level kecil di samping tiap gelar | `whip` | `tick` beruntun |
| 5 | ARMAN: dari rajin buka aplikasi? Bukan dari scroll, tapi dari karya | `L4` split (tanpa judul) | `navy` | Kiri: jempol Arman menggulir layar tanpa henti, angka poin diam di 0 (tanda silang kecil); kanan: kartu "karya" (kata, makna, usaha) bercahaya; Duo Arman + gelembung | `sweep` | `scratch` |
| 6 | Kata baru 15, makna 6, usaha 25 poin | `L2` layar penuh | `teal` | Tiga kartu ikon jatuh berurutan tepat di kata kuncinya: "Kata baru +15", "Makna +6", "Usaha +25", angka poin melompat ke atas seperti koin | `stack` | `kaching` per kartu |
| 7 | MAQOLI INA! Satu kata baru plus satu makna, langsung Pencatat | `L1` | `plum` | `HOLD` singkat + `bigchip` "MAQOLI INA!" dengan sparkle; dua kartu (+15, +6) menyatu jadi "21 poin", bilah progres melewati garis "20", Napi naik satu anak tangga, label berganti "Pencatat" | `match` (kartu dari beat 6) | `chime`, `crowd_wow`, `success` |
| 8 | Poin dari karya yang disetujui; BAIM: kalau dicabut? Poin ikut turun | `L6` UI zoom, `PIP` | `navy` | Rekaman sheet Level: loupe ke teks "Poin dihitung dari karya yang sudah disetujui. Kalau karya dicabut, poin bisa turun." (teks ARB persis); Duo Baim cemas + gelembung, angka poin turun pelan | `glitch` | `blip`, `pop` |
| 9 | Aktif tiap hari, streak jalan; bolong sehari aman, dua hari putus | `L4` split | `maroon` | Kalender tujuh hari: hari aktif menyala api; satu hari kosong diberi perisai kecil "grace" (api tetap); dua hari kosong berurutan, api padam; chip "Streak {days} hari" (teks ARB) | `cut` | `tick`, `whoosh` |
| 10 | Makin banyak dicatat, makin naik gelar, makin lengkap kamus. BETUL APA BETUL? | `L3` | `navy` | Tiga ketukan visual: tumpukan kartu kata membesar, Napi naik anak tangga, buku kamus menebal; lalu `betul()` | `zoom` | `sparkle`, `crowd_betul` |
| 11 | Ketuk Lencana; yang belum terbuka ada progresnya | `L6` UI zoom, `PIP` | `teal` | Rekaman: `tap_at` tombol "Lencana" di sampul, halaman "Pencapaian" dengan bagian "Dimiliki" dan "Belum dibuka", loupe ke "Progres: {current}/{target}" pada lencana terkunci | `sweep` | `tap`, `pop` |
| 12 | Pasang bingkai di foto profil, lalu Bagikan kartu | `L4` split (tanpa judul) | `plum` | Kiri: pemilih bingkai, bingkai terpasang di foto profil ("Bingkai profil diperbarui"); kanan: "Kartu pencapaian" dengan tombol "Bagikan" terbang ke kartu chat generik (tanpa logo merek) | `whip` | `success`, `whoosh` |
| 13 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: naikkan gelarmu; NAPI: gelarmu sekarang apa? | `L1` | `sun` | Ponsel dengan sampul profil (rekaman) + jalur "Profil > foto profil > Level"; kartu komentar dua pilihan "Peninjau" dan "Pencatat" bergantian membesar; `loop` ke hook (tangga) | `iris` | `swell` |

Transisi berurutan: zoom, match, whip, sweep, stack, match, glitch, cut, zoom, sweep, whip, cut, iris. Tidak ada jenis sama berturut-turut; dua `match` dibawa objek (anak tangga jadi lencana level, kartu poin jadi 21 poin); `sweep` 2 dari 14. MAQOLI INA (beat 7) sebelum BETUL (beat 10), kebalikan urutan 19. BETUL dan KEPROK berjarak satu babak (beat 11 dan 12, tiga kalimat).

**Cek audit komposisi rencana:** beat tanpa judul (4, 5, 12) memecah deret standar; `PIP` di 3 beat rekaman; latar 5 keluarga (navy 4, plum 3, teal 3, maroon 2, sun 2; terbanyak 29 persen; navy dan teal yang terbaca satu keluarga oleh `comp_audit` total 7 dari 14, perlu dicek saat produksi).

**Momen lucu (minimal 3, tersebar):** Napi kaget 90 ribu poin lalu "pensiun duluan" (hook), Arman mengira poin dari scroll (beat 5), Baim cemas karyanya dicabut (beat 8), bolong dua hari api padam (beat 9), penutup adu gelar.

### Hasil produksi v1 (2026-12-23)
Bahan dari Tuan: satu take ElevenLabs (77,8 dtk) dan empat screenshot (`profile_self`, `profile_public`, `level_preview`, `pencapaian_list`), tanpa rekaman layar. Foto profil, nama, username, dan nama pengguna lain di screenshot sudah diblur dan dibakar (`privacy.py burn`, repo publik). 14 adegan, potongan di `work/targets.json`; SFX 51 cue (sekitar 38 per menit); backsound `betantang_mate.mp3`. QA `assemble.py` dan `capt.py` PASS semua, `comp_audit.py` mp4 PASS semua (isi median 43 persen, 4 keluarga warna, frame kosong 0,1 persen).

| # | Waktu (dtk) | Isi | Tata letak / warna | Transisi |
|---|---|---|---|---|
| 0 | 0 - 8,45 | Tangga 15 level (Peninjau sampai Legenda) sudah bergerak di frame 0, teks hook kinetik, "90.000 poin" jatuh | `L1` poster, plum | (awal) |
| 1 | 8,45 - 12,4 | "90.000" membesar (dibawa dari hook) lalu close-up Napi kaget 1,2 dtk, stiker "pensiun duluan!", penonton tertawa | `L3` + `L5`, maroon | zoom |
| 2 | 12,4 - 19,85 | Screenshot: ketuk foto profil, profil publik + loupe pita Level, ketuk Level, sheet "Level 11 - Tetua" + loupe poin | `L6` PIP, navy | sweep |
| 3 | 19,85 - 23,52 | "15 GELAR" + roller 15 gelar, mulai dari Tetua (dibawa dari sheet), mundur ke Peninjau, maju ke Legenda | `L3` tanpa judul, teal | match |
| 4 | 23,52 - 28,72 | Split: scroll terus (poin 0, dicoret) lawan Karya (kata, makna, usaha); gelembung Arman | `L4` tanpa judul, maroon | whip |
| 5 | 28,72 - 35,5 | Tiga kartu poin: Kata baru +15, Makna +6, Usaha +25 (koin di setiap angka) | `L2` PIP, teal | stack |
| 6 | 35,5 - 41,8 | MAQOLI INA! + penonton wow; kartu +15 dan +6 (dibawa dari 5) menyatu jadi 21 poin, bilah melewati 20 poin, Level 2: Pencatat | `L1`, plum | match |
| 7 | 41,8 - 49,2 | Sheet Level diperbesar: sorotan "Poin dihitung dari karya yang sudah disetujui ... poin bisa turun."; gelembung Baim; "poin turun", "tetap jujur" | `L6` (jendela, bukan PIP), navy | glitch |
| 8 | 49,2 - 54,84 | Kalender tujuh hari: api menyala, perisai "1 hari grace", dua hari bolong dicoret, api padam "streak putus" | `L4`, maroon | cut |
| 9 | 54,84 - 59,6 | Tiga kolom tumbuh: kartu kata menumpuk, tangga kecil didaki, kamus menebal | `L2` tanpa judul, teal | zoom |
| 10 | 59,6 - 62,7 | BETUL APA BETUL? -> BETULLL! | `L3`, navy | cut |
| 11 | 62,7 - 68,05 | Screenshot: ketuk tombol Lencana (13), Pencapaian bagian Dimiliki, loupe "15 dari 17 dibuka" + "2 belum dibuka", sorotan baris Istana Alwatzikhoebillah | `L6` PIP, teal | sweep |
| 12 | 68,05 - 71,0 | Bingkai profil di foto (dibawa dari baris Istana) + kartu pencapaian "Kata Pertama" dengan tombol "Bagikan kartu" diketuk | `L4` tanpa judul, plum | match |
| 13 | 71,0 - 80,1 | KEPROK ATUH! -> CTA "Naikkan gelarmu", "Profil > foto > Level", kartu komentar, loop ke tangga hook | `L1`, sun | cut |

Beda dari rencana: rekaman tidak ada, jadi alur Profil, Level, dan Lencana memakai screenshot dengan navigasi `vnav`. Screenshot Pencapaian tidak memuat lencana terkunci dengan "Progres", jadi kalimat "yang belum terbuka ada progresnya" ditunjukkan lewat "15 dari 17 dibuka" + bilah progresnya dan label "2 belum dibuka" (17 - 15). Pemilih bingkai dan kartu bagikan tidak ada di screenshot: bingkai ditunjukkan dari foto profil berbingkai, kartu pencapaian digambar dengan teks ARB ("Bagikan kartu") dan lencana yang memang dimiliki akun ("Kata Pertama"). Adegan 7 bukan PIP supaya Baim bisa tampil.

### Retro produksi v1 (2026-12-23)
Langkah 8 alur kerja (`skill/pelajaran.md` "Retro per episode"): setiap perbaikan selama produksi 20 dan tindakannya.

| Item saat produksi | Tindakan | File |
|---|---|---|
| Whisper menulis angka sebagai digit (`15`, `6`) dan `Makoliina` sebagai satu kata, `speakers.py` berhenti | Alat: `asrfix.py` mengeja angka otomatis dari `transcribe.py` (diuji: hasilnya sama dengan perbaikan tangan 20, selisih maks 0,05 dtk); seruan satu kata tetap tangan | `engine/asrfix.py`, `engine/transcribe.py`, F26 |
| Dua baris tanpa jeda jatuh ke satu baris di `speakers.json` | Alat: `speakers.py` membelah segmen di celah antarkata | `engine/speakers.py`, F27 |
| Loupe level di 19,3 dtk menutupi baris yang diperbesarnya | Alat: `frames --marks` melaporkan `MARK!` (diuji: menyala pada posisi lama, diam pada posisi sekarang) | `engine/scene_kit.py`, `engine/scene_main.py`, F28 |
| 24 tick roller gelar menghabiskan anggaran `SFX_MAX_PM` | Alat: barisan tick dihitung satu momen (`moments()`), `assemble.py` melaporkan momen | `engine/scene_main.py`, `engine/assemble.py`, F29 |
| Kotak "Dimiliki" melayang di 46 dtk setelah layar Pencapaian digulir (ketahuan di mp4) | Alat: sapuan `render_video.py marks` tiap 0,1 dtk (diuji: bug lama tertangkap di 65,2 sampai 65,7 dtk, versi sekarang `clean`); poin 10 diperluas | `engine/scene_main.py`, poin 10 dan 30 |
| `picbox` ditulis ulang padahal `hlpic` sudah antre sejak 15 | Alat: `hlpic()` di engine, dipotong ke jendela dan dicek `--marks`; poin 18 mencatat pelanggarannya. Episode 20 tetap memakai `picbox` lokal (kurva fade-nya beda), supaya script tetap menghasilkan video v1 | `engine/scene_kit.py`, poin 18 |
| Isi zona di bawah 20 persen di S6, S8, S9 dan S7 di mp4 | Sudah ditangkap alat (`comp_audit.py`); obatnya `panel()`/`glass()`, sudah di "Catatan 16" | - |
| Zona kosong 0,3 dtk di potongan `stack` 28,7 dtk | Sudah ditangkap alat (`comp_audit.py`, E8) | - |
| Label "kamus lengkap" keluar area aman | Sudah ditangkap alat (`UNSAFE`) | - |
| Baris roller keluar dari panelnya | Aturan lama cukup: lembar kontak diperiksa dengan mata (poin 11) | - |
| `$T` tidak dipecah zsh, still tidak dirender di waktu yang dimaksud | Aturan: daftar waktu sebagai array | `skill/pelajaran.md` poin 15 |
| Pola yang berhasil: screenshot dirangkai jadi alur aplikasi dengan `vnav` saat rekaman tidak ada | Dicatat untuk dipakai lagi | `skill/retensi.md` "Navigasi di dalam rekaman" |

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Level dan Lencana ada di profil publik, dibuka dengan mengetuk foto atau nama di tab Profil | `mobile/lib/features/profile/presentation/pages/profile_page.dart` (`openPublicProfile` di `onAvatarTap`, `onNameTap`); `features/user_profile/presentation/widgets/profile_cover_glass_band.dart` (label `profileCoverLevelLabel` "Level", tombol `ProfileAchievementHeroButton` berlabel `profileAchievementBadgesSection` "Lencana") |
| Ketuk Level membuka gelar dan poin | `profile_cover_glass_band.dart` (`openLevelingSheet`); `shared/widgets/profile_leveling_chip.dart` (ARB `levelingSheetTitle` "Level {level} - {title}", `levelingProgress` "{points} / {next}") |
| 15 gelar, Peninjau sampai Legenda | `api/src/modules/leveling/domain/leveling.ts` (`TITLE_CODES`, `MAX_LEVEL = 15`, `titleCodeForLevel`); ARB `levelingTitlePeninjau` sampai `levelingTitleLegenda` |
| Legenda butuh 90.000 poin | `leveling.ts` `LEVEL_THRESHOLDS` (ambang Level 15 = 90000) |
| Poin dari karya, bukan dari membuka aplikasi | `leveling.ts` `POINT_WEIGHTS` (hanya karya dan upvote diterima; tidak ada poin untuk membuka aplikasi) |
| Kata baru 15, makna 6, usaha 25 poin | `leveling.ts` `POINT_WEIGHTS` (`word: 15`, `meaning: 6`, `usaha: 25`) |
| Satu kata baru plus satu makna = naik ke Pencatat | 15 + 6 = 21 poin, melewati ambang Level 2 (20) di `LEVEL_THRESHOLDS`; Level 2 = `pencatat`. Berlaku untuk kata bahasa Sambas biasa (pengali kelangkaan 1,0; impor massal tidak dihitung penuh) |
| Poin dari karya yang disetujui, turun kalau karya dicabut | ARB `levelingSheetHint`; `leveling.ts` ("poin dihitung ulang dari karya, bukan kolom tersimpan") |
| Streak: aktif tiap hari, bolong sehari aman, dua hari putus | `api/src/modules/leveling/domain/streak.ts` (`computeStreakDays`: satu hari bolong = grace, dua hari bolong berurutan = berhenti); ARB `levelingStreakWindowHint` |
| Lencana terbuka dan belum dibuka dengan progres | ARB `achievementOwnedSection`, `achievementLockedSection`, `achievementDetailLockedProgress`; `docs/ACHIEVEMENT.md` |
| Bingkai foto profil, Bagikan kartu | ARB `achievementBorderUpdated`, `achievementBorderPickerSubtitle`, `achievementShareCta` ("Bagikan kartu"); `docs/ACHIEVEMENT.md` (`reward_type: profile_border`, `users.active_border_id`) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Video v1 jadi (2026-12-23):** `work/SambasKu Level Gelar v1 captions.mp4` (80,1 dtk) + cover. Yang perlu Tuan cek: (1) nama akun Tuan ikut diblur di screenshot (aturan nama akun, repo publik); kalau nama Tuan boleh tampil, hapus wilayah blur nama di `input/assets_meta.json`, burn ulang, dan render ulang adegan 2, 7, 11, 13; (2) suara ElevenLabs yang dipakai untuk Napi, Arman, dan Baim belum tercatat di tabel "Suara karakter" `skill/karakter.md`, mohon sebutkan namanya.
- **Dibuat mandiri:** topik, sudut, pemeran, dan naskah dipilih sendiri sesuai izin mode mandiri (AGENTS.md). Semua bisa diganti.
- **Seruan baru `MAQOLI INA`:** dipakai sebagai seruan titik balik menggantikan INAMA SYUDUDU, di momen info paling menarik ("satu kata plus satu makna langsung naik gelar"). Mohon cek ejaan dan cara ucapnya; kalau ElevenLabs salah ucap, tulis ejaan bunyinya di naskah ElevenLabs saja. `MUS ALAS KAKI` dan `WA IYA KALI` sudah dicatat di tabel seruan `skill/narasi.md` sebagai alternatif bergiliran; mohon jelaskan nuansa keduanya (dipakai saat apa), supaya episode berikutnya menaruhnya di momen yang tepat.
- **Suara:** Mamaguf, Napi, Arman, dan Baim. Pakai suara yang sama dengan episode sebelumnya, lalu catat di tabel "Suara karakter" `skill/karakter.md`.
- **Suara VoiceStudio (person target):** Napi `orang_3`, Gufron `gufron`, Arman `orang_4`, Baim `orang_1`. Generate: `/start-voicestudio episode 20` (per baris, profil sesuai karakter; peta di tabel "Suara karakter" `skill/karakter.md`).
- **Nama lencana sengaja tidak disebut:** katalog lencana diatur admin dan dicek berkala (tiap 6 jam), jadi naskah hanya menyebut "pencapaian yang sudah terbuka" dan "progres".
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Backsound:** `betantang_mate.mp3` (giliran; 19 memakai sambas_teladan).
- **Lawan dominan Napi:** belum pernah jadi lawan dominan (17 Santri, 18 Baim, 19 Arman). Kalau Tuan mau tokoh lain, label `NAPI:` tinggal diganti.

## Pola yang dipakai
- Hook = keluhan gelar masih rendah plus angka besar yang lucu ("sembilan puluh ribu poin, aku pensiun duluan"); jawabannya (langkah pertama dekat) ditunda ke seruan titik balik.
- Seruan titik balik **`MAQOLI INA`** (pertama kali, masukan Tuan sejak 20), bukan INAMA SYUDUDU, dengan `crowd_wow`; ditaruh sebelum BETUL (19: sesudah).
- Aturan poin dijelaskan lewat tiga angka konkret yang mudah diingat (15, 6, 25), lalu satu hitungan kecil yang bisa langsung dicoba penonton (15 + 6 = naik gelar).
- Kejujuran sistem dari mulut murid (Baim: "kalau dicabut?"), dijawab singkat tanpa ceramah.
- Penutup adu gelar dua pilihan (Peninjau atau Pencatat), gampang dijawab satu kata dan menyambung ke hook.
