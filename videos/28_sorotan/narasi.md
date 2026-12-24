---
episode: 28_sorotan
judul: "Kamus bisa FYP?"
fitur: Sorotan (kartu "Sorotan" di beranda Kamus, `hot_topics`): enam tab yang digeser (Terpopuler, Baru, Dikomentari, Usulan, Dicari warga, Perlu dicek); tiga tab pertama untuk melihat yang lagi rame, Usulan menunjukkan kata baru yang menunggu peninjauan, dua tab terakhir menunggu bantuan warga (Dicari warga membuka form usulan yang sudah terisi, Perlu dicek membuka makna yang dapat downvote); ketuk judul kartu = halaman penuh, ikon Atur tampilan = jendela 24 jam, 7 hari, 30 hari terakhir
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 86 dengan satu take ElevenLabs)
jumlah_kata: 171
tempo_kata_per_detik: 2.0 (perkiraan satu take ElevenLabs, acuan 14)
audio: (menunggu take ElevenLabs dari Tuan, keputusan 2026-12-24; jangan generate VoiceStudio)
video: (belum)
backsound: kapal_belon.mp3 (bergilir: 25 kapal_belon, 26 sambas_teladan, 27 betantang_mate)
presenter: gufron
lawan: rino
pemeran: gufron (presenter), rino (lawan bicara dominan: bertanya apakah kamus bisa FYP, mengira Sorotan cuma tontonan, menagih kapan katanya masuk Terpopuler, menutup dengan pertanyaan komentar), santri (menebak kata terpopuler adalah kata emak waktu marah), baim (merasa pantunnya di grup juga sering kena downvote); tiga suara murid + Mamaguf
status: draf
---

# Kamus bisa FYP?

Episode fitur, sudut dipilih Tuan (2026-12-24): **"kata lagi rame"**. Fitur yang belum pernah punya episode sendiri: kartu **Sorotan** di beranda Kamus (judul panjang di ARB "Sorotan hari ini"; di kartu dan halaman penuh tertulis "Sorotan"). Drama episode = Rino mengira yang bisa FYP cuma video joget, lalu mengira Sorotan cuma papan tontonan; jawabannya (dua tab terakhir justru menunggu bantuan warga) dibalik dengan `MAQOLI INA`.

Seruan titik balik memakai `MAQOLI INA` (pilihan Tuan, 2026-12-24) untuk info paling menarik: kartu tontonan ternyata papan tugas. Bergiliran dengan 27 INAMA SYUDUDU, 25 INAMA SYUDUDU, 24 ASKOLI MAKOLI INA INA NYA (26 juga MAQOLI INA, jadi 29 sebaiknya kembali ke seruan lain).

## Brainstorming (bahan, tidak dibacakan)

**Kenapa sekarang:** Sorotan sudah jadi kandidat sejak 19 ("butuh rekaman saat kartu terisi"). Data hidup 2026-12-24 menunjukkan kartunya terisi: 5 dari 6 tab punya 10 baris, jadi syarat itu terpenuhi.

**Data hidup (`curl -s "https://api.sambasku.com/api/v1/hot-topics?window_days=1&limit=10"`, 2026-12-24):**
- Terpopuler (`viewed`): 10 baris, teratas "kolong" (8), "Awam" (7), "kesale'an" (6), "Marang" (6), "osom" (5).
- Baru (`verified`): 10 baris (melatus, bagong, rende'k, mutel, lantek, ...).
- Dikomentari (`commented`): **0 baris** (kosong juga di jendela 7 hari).
- Usulan (`proposed`): 10 baris (5 di jendela 24 jam, 5 diisi dari 7 hari terakhir, `backfill_used`).
- Dicari warga (`searched`): 10 baris (anjek, mokel, an suah, ...).
- Perlu dicek (`check`): 10 baris (begajik, Jendele, Tiberangau, ...).
- Angka dan kata ini berubah tiap hari, jadi **tidak dibacakan**. Hook menahan jawaban "kata apa yang lagi rame", lalu jawabannya dibaca dari rekaman Tuan (layar, bukan suara).

**Apa itu Sorotan (kode dan ARB, 2026-12-24):**
- Kartu di beranda Kamus (`home_search_page.dart:273`, `HotTopicsCard`). Judul kartu "Sorotan" (`hotTopicsTitleShort`) + chevron; ketuk judul = halaman penuh (`hotTopicsOpenFullList` "Lihat semua sorotan").
- Enam chip tab berurutan (`hot_topics_card.dart`): Terpopuler ("Halaman kata yang paling sering dibuka warga"), Baru ("Baru diverifikasi - 10 terbaru"), Dikomentari ("Lemma yang baru dikomentari"), Usulan ("Usulan kata menunggu peninjauan"), Dicari warga ("Dicari warga dan belum ada di kamus"), Perlu dicek ("Makna yang dapat downvote dari warga"). Isi kartu digeser seperti carousel (`PageView`), chip ikut aktif; dua kolom, maksimal 10 baris.
- Ketuk baris (`hot_topics_list_tile.dart` `_navigateHotTopic`): Dicari warga = form usulan (`/contribute?lemma=...&miss_id=...`, form terisi kata itu); Usulan = halaman kata yang belum diverifikasi; Terpopuler, Baru, Dikomentari = halaman kata; Perlu dicek = halaman kata dengan makna itu difokuskan (di sana ada baris vote makna, `meaning_vote_row.dart`).
- Halaman penuh (`hot_topics_page.dart`): judul "Sorotan 24 jam terakhir" / "Sorotan 7 hari terakhir" / "Sorotan 30 hari terakhir"; ikon pengaturan di kanan atas membuka lembar "Atur tampilan": "Jendela waktu" (24 jam terakhir, 7 hari terakhir, 30 hari terakhir; default 24 jam) dan "Jumlah baris" (10, 25, 50, 75, 100). Baris di luar jendela diberi badge "Luar jendela"; kalau jendela 24 jam sepi, diisi dari 7 hari terakhir ("Sebagian dari 7 hari terakhir.").
- Tab kosong: "Belum ada data" + penjelasan per tab (mis. "Belum ada lemma yang baru dikomentari.").

**Sudut cerita (satu sudut per episode):**
- A. **Kata lagi rame (dipilih Tuan):** hook "kamus bisa FYP?", tur cepat enam tab, titik balik: dua tab terakhir menunggu bantuanmu.
- B. Satu kartu, banyak tugas (Sorotan sebagai papan tugas warga): jadi isi babak 3, bukan sudut utama.
- C. Atur tampilan (jendela waktu, jumlah baris): terlalu teknis untuk satu episode; cukup satu kalimat di babak 4.

**Kandidat episode berikutnya:** (a) Komunitas ("Daftarkan komunitasmu"; cek form `community/proposals`), (b) Wisata atau Kuliner (ubin Eksplorasi; cek jumlah data dan "Tambah Foto"), (c) Bekesah (butuh aturan blur cerita warga), (d) Dikomentari + komentar di halaman kata, setelah tab itu terisi, (e) Baleho (hanya kalau Tuan mengizinkan membahas harga).

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `RINO:` = lawan bicara dominan (busurnya: penasaran soal FYP, mengira cuma tontonan, lalu ingin katanya masuk Terpopuler, lalu menantang penonton). Murid lain menyela: `SANTRI:` (tebakan kata emak), `BAIM:` (pantun kena downvote). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

RINO: Ketua, kamus bisa FYP juga?
Bisa, dan nggak perlu joget!
PENONTON: (tertawa)

Muridku sekalian, buka beranda Kamus, cari kartu Sorotan.
Isinya kata yang lagi rame.
Tab Terpopuler, halaman kata yang paling sering dibuka warga.
SANTRI: Pasti kata emak waktu marah, Ketua?
Itu populer di rumah!
Geser ke Baru dan Dikomentari, yang baru diverifikasi dan dikomentari.
Di Usulan, kata baru menunggu peninjauan.

RINO: Jadi cuma buat ditonton, Ketua?
MAQOLI INA!
PENONTON: Ooooh!
Dua tab terakhir justru menunggu bantuanmu.
Dicari warga, kata yang belum ada di kamus.
Ketuk satu, form usulannya langsung terbuka.
Perlu dicek, makna yang dapat downvote dari warga.
BAIM: Kayak pantunku di grup, Ketua.
Bedanya, di sini dibantu, bukan dirujak!

Ketuk judul Sorotan, lalu ikon Atur tampilan.
Pilih 24 jam, 7 hari, atau 30 hari terakhir.
Yang rame hari ini, bisa kamu bantu hari ini juga.
BETUL APA BETUL?
PENONTON: BETULLL!

RINO: Kapan kataku masuk Terpopuler, Ketua?
Usulkan dulu, biar warga bisa membukanya!
Siapa tahu besok giliran kata kampungmu.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Lihat yang rame, bantu yang kosong, bersama SambasKu.
RINO: Menurutmu, kata Sambas apa yang besok paling dicari? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 21), atau lewat VoiceStudio (`/start-voicestudio episode 28`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Rino** = programmer muda, santai, cepat penasaran (suara yang sama dengan 15, 21, 23, dan 27). **Santri** = polos, sopan (suara yang sama dengan 17, 23, dan 26). **Baim** = jenaka (suara yang sama dengan 18, 24, dan 26). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah MAQOLI INA dan KEPROK cukup baris kosong. Ucapan: "MAQOLI INA" (ma-qo-li i-na), "FYP" (ef-wai-pi), "SambasKu" (sam-bas-ku).

```
Rino: [curious] Ketua, kamus bisa FYP juga?
Mamaguf: [laughing] Bisa, dan nggak perlu JOGET!

Mamaguf: [warmly] Muridku sekalian, buka beranda Kamus, cari kartu SOROTAN.
Mamaguf: [excited] Isinya kata yang lagi RAME.
Mamaguf: [teaching] Tab TERPOPULER, halaman kata yang paling sering dibuka warga.
Santri: [innocently] Pasti kata EMAK waktu marah, Ketua?
Mamaguf: [laughing] Itu populer di RUMAH!
Mamaguf: [teaching] Geser ke BARU dan DIKOMENTARI, yang baru diverifikasi dan dikomentari.
Mamaguf: [cheerful] Di USULAN, kata baru menunggu peninjauan.

Rino: [doubtful] Jadi cuma buat DITONTON, Ketua?
Mamaguf: [shouting] MAQOLI INA!

Mamaguf: [excited] Dua tab terakhir justru menunggu BANTUANMU.
Mamaguf: [teaching] DICARI WARGA, kata yang belum ada di kamus.
Mamaguf: [energetic] Ketuk satu, form usulannya LANGSUNG terbuka.
Mamaguf: [teaching] PERLU DICEK, makna yang dapat downvote dari warga.
Baim: [sheepish] Kayak PANTUNKU di grup, Ketua.
Mamaguf: [playfully] Bedanya, di sini DIBANTU, bukan dirujak!

Mamaguf: [teaching] Ketuk judul Sorotan, lalu ikon Atur tampilan.
Mamaguf: [teaching] Pilih 24 JAM, 7 HARI, atau 30 HARI terakhir.
Mamaguf: [energetic] Yang rame HARI INI, bisa kamu bantu hari ini juga.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Rino: [hopeful] Kapan KATAKU masuk Terpopuler, Ketua?
Mamaguf: [cheerful] USULKAN dulu, biar warga bisa membukanya!
Mamaguf: [warmly] Siapa tahu besok giliran kata KAMPUNGMU.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Lihat yang RAME, bantu yang KOSONG, bersama SambasKu.
Rino: [playfully] Menurutmu, kata Sambas apa yang besok PALING dicari? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "nggak perlu joget" (punchline hook).
- `crowd_ooh` setelah MAQOLI INA (kartu tontonan ternyata menunggu bantuan).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (laugh babak 1, ooh babak 3, BETUL babak 4, KEPROK babak 6). Lelucon emak (babak 2) dan pantun dirujak (babak 3) cukup bunyi lelucon (`boing`, `scratch`) tanpa keramaian.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Rino** = `orang_5`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Santri** = `orang_2`, **Baim** = `orang_1`.

1. **Rino** -> `orang_5`

```
Ketua, kamus bisa fyp juga?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bisa, dan nggak perlu joget!

Muridku sekalian, buka beranda Kamus, cari kartu sorotan.
Isinya kata yang lagi rame.
Tab terpopuler, halaman kata yang paling sering dibuka warga.
```

3. **Santri** -> `orang_2`

```
Pasti kata emak waktu marah, Ketua?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Itu populer di rumah!
Geser ke baru dan dikomentari, yang baru diverifikasi dan dikomentari.
Di usulan, kata baru menunggu peninjauan.
```

5. **Rino** -> `orang_5`

```
Jadi cuma buat ditonton, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Maqoli ina!

Dua tab terakhir justru menunggu bantuanmu.
Dicari warga, kata yang belum ada di kamus.
Ketuk satu, form usulannya langsung terbuka.
Perlu dicek, makna yang dapat downvote dari warga.
```

7. **Baim** -> `orang_1`

```
Kayak pantunku di grup, Ketua.
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bedanya, di sini dibantu, bukan dirujak!

Ketuk judul Sorotan, lalu ikon Atur tampilan.
Pilih 24 jam, 7 hari, atau 30 hari terakhir.
Yang rame hari ini, bisa kamu bantu hari ini juga.
Betul apa betul? ...
```

9. **Rino** -> `orang_5`

```
Kapan kataku masuk Terpopuler, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Usulkan dulu, biar warga bisa membukanya!
Siapa tahu besok giliran kata kampungmu.

Keprok atuh!

Lihat yang rame, bantu yang kosong, bersama SambasKu.
```

11. **Rino** -> `orang_5`

```
Menurutmu, kata Sambas apa yang besok paling dicari? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 27, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: daftar layar dan statusnya di [`requirement.md`](requirement.md); waktunya dipetakan `vidmap.py` setelah rekaman masuk. **Privasi:** isi Sorotan hanya kata kamus (lemma dan kata yang dicari), tanpa nama warga; tetap cek baris "Dicari warga" dan "Perlu dicek" yang tampil di rekaman: kata kasar atau isian yang terlihat seperti nama orang tidak dibesarkan dengan loupe. Halaman kata yang dibuka bisa memuat nama pengusul atau komentar: diblur (`assets_meta.json` + `privacy.py burn`).

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = **kartu Sorotan** (rekaman, dan versi vektor sederhana enam chip untuk adegan gambar): muncul sebagai "feed FYP" di hook, digeser di babak 2, berbalik jadi papan tugas di babak 3, dan kembali di penutup.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | RINO: kamus bisa FYP juga?; bisa, nggak perlu joget! | `L1` poster | `sun` | Frame 0 bergerak: ponsel generik dengan feed video vertikal digulir cepat (ikon hati dan nada, tanpa logo aplikasi sungguhan), lalu feed berhenti di kartu kata kamus; `kwords` "KAMUS BISA FYP?" ("FYP" kuning); Duo Rino `think` lalu Gufron `laugh`; chibi kecil berjoget lalu dicoret silang | (awal) | `whoosh`, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, buka beranda Kamus, cari kartu Sorotan; isinya kata yang lagi rame | `L6` UI zoom, `PIP` | `navy` | Rekaman beranda Kamus digulir pelan sampai kartu "Sorotan"; loupe ke judul "Sorotan" dan baris chip tab | `match` (kartu kata di feed hook mengecil jadi kartu Sorotan) | `tap`, `pop` |
| 3 | Tab Terpopuler, halaman kata paling sering dibuka | `L2` layar penuh | `teal` | Rekaman kartu di tab Terpopuler; sorotan baris peringkat 1 (kata apa pun yang tampil hari rekaman, ini jawaban hook) dan subjudul "{count}× dibuka"; chip kecil "jawaban hook" tanpa angka dibacakan | `whip` | `pop`, `sparkle` |
| 4 | SANTRI: pasti kata emak waktu marah?; itu populer di rumah! | `L5` close-up lalu `L4` | `maroon` | Close-up Santri `open` (maks 1,2 dtk) + gelembung; panel kanan: ikon sandal jepit melayang dan tanda seru merah (tanpa kata kasar), Gufron menepis | `cut` | `blip`, `scratch` |
| 5 | Geser ke Baru dan Dikomentari; Di Usulan, kata baru menunggu peninjauan | `L6` UI zoom | `plum` | Rekaman: jari menggeser isi kartu, chip "Baru", "Dikomentari", "Usulan" menyala bergantian (sinkron kata); blurb abu di bawah chip disorot ("Baru diverifikasi - 10 terbaru", "Lemma yang baru dikomentari", "Usulan kata menunggu peninjauan"). Kalau Dikomentari kosong, tahan sebentar di "Belum ada data" tanpa komentar narasi | `stack` | `swish` per geser |
| 6 | RINO: jadi cuma buat ditonton?; MAQOLI INA! | `L4` lalu `L3` | `maroon` | Kiri: Rino `arms` dengan popcorn vektor + gelembung; lalu jeda + `bigchip` MAQOLI INA, kartu Sorotan vektor berbalik (flip) jadi papan tugas berpaku | `glitch` | `chime`, `crowd_ooh` |
| 7 | Dua tab terakhir menunggu bantuanmu; Dicari warga; ketuk satu, form usulan terbuka | `L6` UI zoom | `teal` | Rekaman: chip "Dicari warga" diketuk, blurb "Dicari warga dan belum ada di kamus", jari telunjuk mengetuk satu baris, form usulan terbuka dengan kolom kata sudah terisi (loupe ke kolom itu) | `match` (papan tugas dari beat 6 jadi chip "Dicari warga") | `tap`, `pop` |
| 8 | Perlu dicek, makna yang dapat downvote; BAIM: kayak pantunku di grup; bedanya dibantu, bukan dirujak! | `L4` split | `plum` | Kanan: rekaman chip "Perlu dicek", baris "{count}× perlu di cek", lalu halaman kata dengan makna difokuskan dan baris vote; kiri: Baim `think` + gelembung, kertas pantun kecil dilempari jempol ke bawah, lalu jempol ke bawah berubah jadi tangan menolong | `whip` | `blip`, `boing` |
| 9 | Ketuk judul Sorotan, ikon Atur tampilan; pilih 24 jam, 7 hari, 30 hari | `L2` layar penuh | `navy` | Rekaman: ketuk judul "Sorotan", halaman "Sorotan 24 jam terakhir", ketuk ikon pengaturan, lembar "Atur tampilan" naik, pilih "7 hari terakhir" (judul berganti "Sorotan 7 hari terakhir") | `iris` | `tap`, `tick` |
| 10 | Yang rame hari ini, bisa kamu bantu hari ini juga | `L1` | `sun` | Kartu Sorotan vektor: kiri tiga chip "lihat" (mata), kanan dua chip "bantu" (tangan) menyala; kalender sobek "HARI INI" | `stack` | `pop` beruntun, `sparkle` |
| 11 | BETUL APA BETUL? + BETULLL! | `L3` | `sun` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Rino, Santri, Baim: Ibnul, Napi, Arman, Enggar) | `sweep` | `sparkle`, `crowd_betul` |
| 12 | RINO: kapan kataku masuk Terpopuler?; usulkan dulu; besok giliran kata kampungmu | `L4` split | `teal` | Kiri: Rino `point` menunjuk papan peringkat kosong "1"; kanan: kartu kata baru meluncur naik ke papan peringkat, peta kecamatan Sambas dengan satu pin berkedip ("kata kampungmu") | `match` (baris peringkat dari beat 3 jadi papan peringkat) | `blip`, `whoosh` |
| 13 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: lihat yang rame, bantu yang kosong; RINO: kata apa yang besok paling dicari? | `L1` | `navy` | Ponsel feed dari hook kembali, kini berhenti di kartu Sorotan; kartu komentar "Kata apa yang besok paling dicari?" dengan kursor berkedip (loop ke hook) | `stack` | `swell` |

Transisi berurutan: (awal), match, whip, cut, stack, glitch, match, whip, iris, stack, sweep, match, cut, stack. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (kartu kata jadi kartu Sorotan, papan tugas jadi chip Dicari warga, baris peringkat jadi papan peringkat); `sweep` 1, `glitch` 1. MAQOLI INA (beat 6), BETUL (beat 11), KEPROK (beat 13): BETUL dan KEPROK berjarak satu babak isi (beat 12, tiga kalimat).

**Cek audit komposisi rencana:** tata letak L1, L6, L2, L5/L4, L6, L4/L3, L6, L4, L2, L1, L3, L4, L3, L1 (L1 3 dari 14, tidak ada kode sama lebih dari 2 berturut-turut); presenter keluar penuh di beat 3 dan 9; latar 5 keluarga (sun 4, navy 3, teal 3, plum 2, maroon 2; terbanyak 29 persen).

**Momen lucu (minimal 3, tersebar):** FYP tanpa joget (beat 1), kata emak waktu marah (beat 4), pantun di grup dirujak (beat 8), kapan kataku masuk Terpopuler (beat 12). Babak penjelasan Atur tampilan (beat 9) sengaja lurus.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Buka beranda Kamus, cari kartu Sorotan | `home_search_page.dart:273` (`HotTopicsCard` di beranda); judul kartu ARB `hotTopicsTitleShort` "Sorotan" (`hot_topics_card.dart`) |
| Isinya kata yang lagi rame di kamus | enam tab dari `GET /api/v1/hot-topics` (`hot_topics_repository.dart`), default jendela 24 jam (`HotTopicsPrefs.defaultWindowDays = 1`) |
| Tab Terpopuler, halaman kata yang paling sering dibuka warga | ARB `hotTopicsTabHits` "Terpopuler", `hotTopicsTabHitsBlurb` "Halaman kata yang paling sering dibuka warga"; subjudul `hotTopicsViewCount` "{count}× dibuka" |
| Geser ke Baru dan Dikomentari | isi kartu `PageView` dengan chip sinkron (`hot_topics_card.dart`, komentar kelas); urutan tab Terpopuler, Baru, Dikomentari, Usulan, Dicari warga, Perlu dicek |
| Baru = kata yang baru diverifikasi, Dikomentari = kata yang baru dikomentari | `hotTopicsTabVerifiedBlurb` "Baru diverifikasi - 10 terbaru"; `hotTopicsTabCommentedBlurb` "Lemma yang baru dikomentari" |
| Di Usulan, kata baru yang menunggu peninjauan | `hotTopicsTabProposedBlurb` "Usulan kata menunggu peninjauan" |
| Dicari warga, kata yang belum ada di kamus | `hotTopicsTabSearchedBlurb` "Dicari warga dan belum ada di kamus" |
| Ketuk satu, form usulannya langsung terbuka | `hot_topics_list_tile.dart:57` (`HotSearchedItem` -> `/contribute?lemma=...&search_in=...&miss_id=...`, form terisi kata itu; sama dengan alur 22) |
| Perlu dicek, makna yang dapat downvote dari warga | `hotTopicsTabCheck` "Perlu dicek", `hotTopicsTabCheckBlurb` "Makna yang dapat downvote dari warga"; ketuk = halaman kata dengan `meaningId` difokuskan (`hot_topics_list_tile.dart:76`), di sana ada baris vote makna (`meaning_vote_row.dart`) |
| Ketuk judul Sorotan, lalu ikon Atur tampilan | judul kartu dibungkus `GestureDetector` -> `HotTopicsRouter.path` (`hot_topics_card.dart`, `hotTopicsOpenFullList`); halaman penuh punya ikon `slidersHorizontal` -> `showHotTopicsSettingsSheet`, judul lembar `hotTopicsSettingsTitle` "Atur tampilan" |
| Pilih 24 jam, 7 hari, atau 30 hari terakhir | `HotTopicsPrefs.allowedWindowDays = [1, 7, 30]`; ARB `hotTopicsSettingsWindow24h` "24 jam terakhir", `...7d` "7 hari terakhir", `...30d` "30 hari terakhir" |
| Kartu terisi hari ini (bukan dibacakan) | `curl -s "https://api.sambasku.com/api/v1/hot-topics?window_days=1&limit=10"` (2026-12-24): Terpopuler, Baru, Usulan, Dicari warga, Perlu dicek masing-masing 10 baris; Dikomentari 0. Angka dan kata hanya di tabel ini |
| "Kamus bisa FYP", "kata emak waktu marah", "pantun dirujak" | lelucon karangan, bukan klaim data |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Sudut dan seruan dari Tuan (2026-12-24):** "kata lagi rame", seruan titik balik `MAQOLI INA` (sama dengan 26; 27 memakai INAMA).
- **Jawaban hook dibaca dari layar, bukan dibacakan:** kata teratas Terpopuler berganti tiap hari, jadi narasi tidak menyebut katanya. Video menyorot baris peringkat 1 yang tampil di rekaman Tuan.
- **Dikomentari masih kosong (2026-12-24):** narasi tetap menyebutnya satu kali karena tabnya ada di layar; kalau saat rekaman sudah terisi, lebih bagus. Kalau masih kosong, adegan cukup lewat cepat di "Belum ada data".
- **"Downvote"** dipakai persis seperti teks aplikasi ("Makna yang dapat downvote dari warga"), walau kata Inggris.
- **Lelucon "kata emak waktu marah"** tidak menampilkan kata kasar apa pun; visualnya sandal jepit dan tanda seru.
- **Suara ElevenLabs:** empat suara (Mamaguf, Rino, Santri, Baim). Kolom ElevenLabs di tabel "Suara karakter" `skill/karakter.md` masih kosong untuk ketiganya: pakai suara yang sama dengan episode sebelumnya.
- **Suara VoiceStudio (person target):** Gufron `gufron`, Rino `orang_5`, Santri `orang_2`, Baim `orang_1`; tidak ada profil yang dipakai dua karakter (Ibnul dan Enggar tidak bersuara), jadi frontmatter `voicestudio:` tidak perlu. Generate: `/start-voicestudio episode 28`, perkirakan `--speed 1.1` supaya di bawah 90 dtk.
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Backsound:** `kapal_belon.mp3` (giliran; 26 sambas_teladan, 27 betantang_mate).

## Pola yang dipakai
- Hook = pertanyaan lucu yang menempelkan istilah medsos ke kamus ("FYP"), punchline langsung dari Gufron; jawaban "kata apa yang rame" ditahan sampai tab Terpopuler dan dibaca dari layar; penutup feed dari hook kembali berhenti di kartu Sorotan (loop).
- Tur tab cepat (satu kalimat per tab, sinkron chip yang menyala), lalu titik balik "cuma tontonan?" yang mengubah kartu jadi papan tugas.
- Seruan titik balik **`MAQOLI INA`** setelah pertanyaan murid, dengan `crowd_ooh`; urutan MAQOLI babak 3, BETUL babak 4, KEPROK babak 6.
- Callback keinginan murid di babak sebelum KEPROK (kataku masuk Terpopuler), dijawab dengan ajakan mengusulkan.
