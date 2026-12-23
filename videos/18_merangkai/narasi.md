---
episode: 18_merangkai
judul: "Lima kata dalam 90 detik, kamu sanggup?"
fitur: Merangkai, permainan rangkai huruf hex di Eksplorasi > Permainan; tarik jari lewat hex berdempet (minimal 3, maksimal 8 huruf), dicek ke kamus Sambas, flash hijau/merah, mode Bebas tanpa waktu (huruf baru longsor dari atas), mode Tantangan 5 kata dalam 90 detik, bonus combo +5 detik, Main lagi
tanggal: 2026-12-22
durasi_detik: 76.1 (satu take ElevenLabs 74,1 dtk empat suara, plus jeda 0,8 dtk untuk tawa penonton, 0,7 dtk setelah INAMA, 0,5 dtk setelah KEPROK)
jumlah_kata: 156
tempo_kata_per_detik: 2.05 (156 kata / 76,1 dtk)
audio: videos/18_merangkai/input/ElevenLabs_18_jeda.wav (dari satu take di input/asli, jeda disisipkan; dipisah per suara oleh speakers.py)
video: videos/18_merangkai/work/SambasKu Merangkai v1 captions.mp4
backsound: kapal_belon.mp3 (bergantian: 15 kapal_belon, 16 sambas_teladan, 17 betantang_mate)
presenter: gufron
lawan: baim
pemeran: gufron (presenter), baim (lawan bicara dominan: sok yakin menerima tantangan 90 detik, panik, lalu diselamatkan combo; menutup dengan adu pilihan), napi (mau lompat hex), santri (bertanya kalau waktu habis); empat suara
status: video v1
---

# Lima kata dalam 90 detik, kamu sanggup?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md), lanjutan langsung dari 17 Tujuman: Merangkai ada di hub Permainan yang sama. Drama episode = tantangan terbuka di detik pertama ("lima kata dalam sembilan puluh detik, kamu sanggup?"), dijawab lewat Baim yang sok yakin, panik saat waktu menipis, lalu diselamatkan bonus combo. Jawaban hook (Baim berhasil atau tidak) ditunda sampai babak Tantangan.

## Brainstorming (bahan, tidak dibacakan)

**Apa itu Merangkai:**
- Permainan kedua di Eksplorasi > Permainan, sesudah Tujuman. Subjudul "Rangkai huruf hex, temukan kata Sambas", tagline "Sambung hex, rangkai kata." (ARB `merangkaiListSubtitle`, `merangkaiTagline`).
- Papan 6 x 6 hex berhuruf (36 sel, `MERANGKAI_ROWS/COLS` di API). Papan baru selalu ditanami 3 kata tersembunyi (`MERANGKAI_SEED_WORD_COUNT`).

**Cara main (sheet "Cara bermain Merangkai"):**
- "Tarik jari lewat hex yang berdempet (6 arah sisi, bukan lompat)."
- "Lepas jari untuk kirim. Minimal 3 huruf jadi satu kata." Maksimal 8 huruf.
- "Hanya kata di kamus Sambas yang dihitung." Saat dicek muncul "Ngecek kamus...".
- Highlight: biru/teal = hex yang sedang ditarik, flash hijau = kata valid dan masuk daftar, flash merah = bukan kata, sudah ketemu, atau jalur tidak valid.
- Contoh resmi: "Tarik A-R-A lewat sisi hex berdempet, lalu lepas jari."
- Toast: "Kata belum ada di kamus", "Minimal 3 huruf ya", "Kata itu sudah kamu temukan", "Kurang tepat, coba kata dasar {lemma}", "Maksimal 8 huruf per kata", "Jalur hex tidak valid".

**Mode (halaman pilih mode):**
- **Bebas:** "Eksplorasi tanpa batas waktu". Setelah kata ketemu, hex yang dipakai kosong dan huruf di atasnya jatuh ke bawah, huruf baru masuk dari atas (refill `longsor` di API, khusus mode bebas).
- **Tantangan:** "5 kata dalam 90 detik". Hex yang dipakai diganti huruf baru di tempat (refill `replace`). Menang: "Tantangan berhasil!", kalah: "Waktu habis", tombol "Main lagi" dan "Pilih mode".
- **Combo:** tiga kata valid beruntun, masing-masing kurang dari 12 detik dari kata sebelumnya, menambah 5 detik (`MERANGKAI_COMBO_WINDOW_MS`, `MERANGKAI_COMBO_BONUS_SECONDS`); toast "+5 detik bonus combo". Hanya di mode bertimer.
- **Tantangan harian dan papan peringkat ada di kode tapi disembunyikan di rilis** (`merangkaiDailyFeaturesEnabled = false`). Jangan disebut di naskah.

**Sudut cerita:**
- A. **Tantangan 90 detik (dipilih):** hook menantang penonton, Baim jadi wakil penonton yang sok yakin lalu panik; combo jadi titik balik INAMA.
- B. Huruf longsor di mode Bebas, santai sambil menambah kosakata (dipakai sebagai alasan BETUL).
- C. Tim Tujuman lawan tim Merangkai (dipakai sebagai pertanyaan komentar, menyambung ke 17).
- D. Papan peringkat harian: menunggu fitur dibuka di rilis (`merangkaiDailyFeaturesEnabled`). Kandidat konten lanjutan begitu aktif.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `BAIM:` = lawan bicara dominan (busurnya: sok yakin, panik, berhasil, lalu menantang penonton). Murid lain menyela: `NAPI:` (mau lompat hex), `SANTRI:` (kalau waktu habis). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

Lima kata Sambas dalam sembilan puluh detik. Kamu sanggup?
BAIM: Gampang, Ketua! Nyalain waktunya!

Muridku sekalian, ini Merangkai.
Buka Eksplorasi, ketuk Permainan, pilih Merangkai.

Hurufnya tersusun kayak sarang lebah.
Tarik jari lewat hex yang berdempet, minimal tiga huruf.
Lepas jari, kata langsung dicek ke kamus Sambas.
Hijau, kata masuk daftarmu.
Merah? Bukan kata, atau jalurnya lompat.
NAPI: Lompat dikit boleh dong, Ketua?
Ini sarang lebah, bukan main engklek!
PENONTON: (tertawa)

Mau santai? Pilih mode Bebas, tanpa batas waktu.
Tiap kata ketemu, huruf baru longsor dari atas.
Main sebentar, kosakata Sambas-mu nambah.
BETUL APA BETUL?
PENONTON: BETULLL!

Mau deg-degan? Pilih Tantangan, lima kata dalam sembilan puluh detik.
BAIM: Ketua, tinggal dua puluh detik, baru satu kata!
INAMA SYUDUDU!
PENONTON: Ooooh!
Tiga kata beruntun dengan cepat, waktumu nambah lima detik!
BAIM: Lima kata! Tantangan berhasil!

SANTRI: Kalau waktunya habis, Ketua?
Ketuk Main lagi, papan baru menunggu.
Tujuman sehari sekali, Merangkai bisa diulang sepuasnya.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ayo, rangkai kata Sambas sekarang!
BAIM: Kamu tim Tujuman atau tim Merangkai? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 dan 17). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Baim** = suara paling sering di episode ini (jenaka, sok yakin, lalu panik), **Napi** = semangat, **Santri** = polos dan sopan. Pakai suara Baim, Napi, dan Santri yang SAMA dengan episode 17, dan catat di tabel "Suara karakter" `skill/karakter.md`. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA, KEPROK, dan punchline engklek cukup baris kosong. Ucapan: "hex" (heks), "Merangkai" (me-rang-kai), "engklek" (eng-klek).

```
Mamaguf: [excited] LIMA kata Sambas dalam SEMBILAN PULUH detik. Kamu sanggup?
Baim: [smug] Gampang, Ketua! Nyalain waktunya!

Mamaguf: [warmly] Muridku sekalian, ini Merangkai.
Mamaguf: [cheerful] Buka Eksplorasi, ketuk Permainan, pilih Merangkai.

Mamaguf: [curious] Hurufnya tersusun kayak SARANG LEBAH.
Mamaguf: [confident] Tarik jari lewat hex yang berdempet, minimal TIGA huruf.
Mamaguf: [energetic] Lepas jari, kata langsung dicek ke kamus Sambas.
Mamaguf: [happy] HIJAU, kata masuk daftarmu.
Mamaguf: [teasing] MERAH? Bukan kata, atau jalurnya lompat.
Napi: [mischievously] Lompat dikit boleh dong, Ketua?
Mamaguf: [laughs] Ini sarang lebah, bukan main ENGKLEK!

Mamaguf: [relaxed] Mau santai? Pilih mode Bebas, tanpa batas waktu.
Mamaguf: [playfully] Tiap kata ketemu, huruf baru LONGSOR dari atas.
Mamaguf: [warmly] Main sebentar, kosakata Sambas-mu nambah.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Mamaguf: [dramatic] Mau deg-degan? Pilih Tantangan, LIMA kata dalam SEMBILAN PULUH detik.
Baim: [panicked] Ketua, tinggal DUA PULUH detik, baru SATU kata!
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [excited] Tiga kata beruntun dengan cepat, waktumu nambah LIMA detik!
Baim: [triumphant] LIMA kata! Tantangan berhasil!

Santri: [curious] Kalau waktunya habis, Ketua?
Mamaguf: [reassuring] Ketuk Main lagi, papan baru menunggu.
Mamaguf: [cheerful] Tujuman sehari sekali, Merangkai bisa diulang SEPUASNYA.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Ayo, rangkai kata Sambas sekarang!
Baim: [playfully] Kamu tim Tujuman atau tim Merangkai? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "bukan main engklek!" (punchline Gufron atas Napi).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `crowd_ooh` setelah INAMA SYUDUDU.
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (BETUL dan INAMA berjarak satu babak).

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Mamaguf (Gufron, suara penjelas)**, **Baim**, **Napi**, **Santri**.

1. **Mamaguf (Gufron, suara penjelas)**

```
LIMA kata Sambas dalam SEMBILAN PULUH detik. Kamu sanggup?
```

2. **Baim**

```
Gampang, Ketua! Nyalain waktunya!
```

3. **Mamaguf (Gufron, suara penjelas)**

```
Muridku sekalian, ini Merangkai.
Buka Eksplorasi, ketuk Permainan, pilih Merangkai.

Hurufnya tersusun kayak SARANG LEBAH.
Tarik jari lewat hex yang berdempet, minimal TIGA huruf.
Lepas jari, kata langsung dicek ke kamus Sambas.
HIJAU, kata masuk daftarmu.
MERAH? Bukan kata, atau jalurnya lompat.
```

4. **Napi**

```
Lompat dikit boleh dong, Ketua?
```

5. **Mamaguf (Gufron, suara penjelas)**

```
Ini sarang lebah, bukan main ENGKLEK!

Mau santai? Pilih mode Bebas, tanpa batas waktu.
Tiap kata ketemu, huruf baru LONGSOR dari atas.
Main sebentar, kosakata Sambas-mu nambah.
BETUL APA BETUL? ...


Mau deg-degan? Pilih Tantangan, LIMA kata dalam SEMBILAN PULUH detik.
```

6. **Baim**

```
Ketua, tinggal DUA PULUH detik, baru SATU kata!
```

7. **Mamaguf (Gufron, suara penjelas)**

```
INAMA SYUDUDU!

Tiga kata beruntun dengan cepat, waktumu nambah LIMA detik!
```

8. **Baim**

```
LIMA kata! Tantangan berhasil!
```

9. **Santri**

```
Kalau waktunya habis, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)**

```
Ketuk Main lagi, papan baru menunggu.
Tujuman sehari sekali, Merangkai bisa diulang SEPUASNYA.

KEPROK ATUH!

Ayo, rangkai kata Sambas sekarang!
```

11. **Baim**

```
Kamu tim Tujuman atau tim Merangkai? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 17, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`tap_at()` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, grid kanvas `BG_GRID='lines'`, tata letak tanpa judul di beberapa adegan supaya `comp_audit` tidak mencatat lebih dari 3 adegan standar berturut-turut (pelajaran 17). Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Layar yang dibutuhkan"); waktunya dipetakan `vidmap.py` setelah rekaman masuk. Papan hex digambar ulang hanya bila rekaman tidak ada, memakai warna dari `merangkai_hex_board.dart`.

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | Lima kata dalam sembilan puluh detik, kamu sanggup? BAIM: Gampang! Nyalain waktunya! | `L1` poster | `maroon` | Frame 0 bergerak: timer bulat raksasa "1:30" mulai berdetak, lima slot kata kosong di bawahnya; `kwords` "5 KATA / 90 DETIK?" (angka kuning); Duo Baim `point` menepuk dada | (awal) | `tick` beruntun, `whoosh` |
| 2 | Muridku sekalian, ini Merangkai; Eksplorasi > Permainan > Merangkai | `L6` UI zoom, `PIP` | `navy` | Rekaman: Eksplorasi, `tap_at` ubin "Permainan", hub Permainan, `tap_at` baris "Merangkai" (loupe subjudul "Rangkai huruf hex, temukan kata Sambas") | `match` (timer menyusut jadi ikon) | `tap` |
| 3 | Hurufnya tersusun kayak sarang lebah | `L3` kinetik (tanpa judul) | `plum` | Papan hex 6 x 6 tersusun dari tengah ke luar seperti sarang lebah (hex muncul berurutan), satu lebah kartun kecil lewat; label "36 hex" | `zoom` | `pop` beruntun |
| 4 | Tarik jari, minimal tiga huruf; lepas, dicek ke kamus; hijau masuk daftar | `L6` UI zoom, `PIP` | `navy` | Rekaman permainan: jari menarik jalur tiga hex (contoh resmi A-R-A bila ada di papan), chip "Ngecek kamus...", flash hijau, kata masuk daftar; `ui()` untuk penanda | `stack` | `tap`, `success` |
| 5 | Merah? Bukan kata atau jalur lompat. NAPI: Lompat dikit boleh? Bukan main engklek! | `L4` split (tanpa judul) | `teal` | Kiri: jalur yang melompati satu hex, flash merah + toast "Jalur hex tidak valid" (teks ARB); kanan: Napi melompat-lompat di kotak engklek kapur, ditiup peluit; Duo Napi + gelembung | `whip` | `scratch`, `boing`, `crowd_laugh` |
| 6 | Mode Bebas tanpa batas waktu; huruf baru longsor dari atas | `L6`, `PIP` | `plum` | Rekaman halaman pilih mode ("Bebas: Eksplorasi tanpa batas waktu"), lalu papan mode Bebas: kata ketemu, hex kosong, huruf di atasnya jatuh dan huruf baru masuk dari atas (efek debu kecil "longsor") | `sweep` | `whoosh`, `thump` |
| 7 | Main sebentar, kosakata nambah. BETUL APA BETUL? + BETULLL! | `L3` | `navy` | Kata-kata yang ketemu terbang ke buku kecil yang menebal; lalu `betul()` | `match` (daftar kata dari beat 6) | `sparkle`, `crowd_betul` |
| 8 | Pilih Tantangan, lima kata dalam sembilan puluh detik | `L6`, `PIP` | `maroon` | Rekaman pilih "Tantangan: 5 kata dalam 90 detik", timer mulai, progres "0 / 5 kata" | `glitch` | `riser`, `tick` |
| 9 | BAIM: tinggal dua puluh detik, baru satu kata! | `L5` close-up | `maroon` | Close-up Baim `shock` (1,0 dtk), timer merah berdenyut "0:20", progres "1 / 5 kata"; keringat kartun | `zoom` | `alarm` pelan, `tick` cepat |
| 10 | INAMA SYUDUDU! Tiga kata beruntun, waktu nambah lima detik! | `L2` layar penuh | `teal` | `HOLD` singkat, `bigchip` INAMA; tiga kata hijau beruntun dalam hitungan detik, toast asli "+5 detik bonus combo" (rekaman bila tertangkap, atau digambar dengan teks ARB), timer melompat dari 0:12 ke 0:17 | `match` (timer dari beat 9) | `chime`, `crowd_ooh`, `kaching` |
| 11 | BAIM: Lima kata! Tantangan berhasil! | `L1` | `sun` | Layar menang "Tantangan berhasil!" (rekaman), progres "5 / 5 kata", Duo Baim `jump`, konfeti kecil | `cut` | `success` |
| 12 | SANTRI: Kalau waktunya habis? Main lagi, papan baru | `L4` split (tanpa judul) | `navy` | Kiri: layar "Waktu habis" (rekaman), `tap_at` "Main lagi"; kanan: papan baru berputar masuk; Duo Santri + gelembung | `sweep` | `tap`, `whoosh` |
| 13 | Tujuman sehari sekali, Merangkai bisa diulang sepuasnya | `L4` split | `plum` | Kiri: kalender dengan satu petak Tujuman per hari; kanan: ikon ulang berputar di atas papan hex dengan angka main yang terus naik | `whip` | `pop`, `tick` |
| 14 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 15 | CTA: rangkai kata Sambas sekarang; BAIM: tim Tujuman atau tim Merangkai? | `L1` | `sun` | Ponsel dengan papan Merangkai (rekaman) + jalur "Eksplorasi > Permainan > Merangkai"; kartu komentar dua pilihan "Tim Tujuman" (petak hijau) dan "Tim Merangkai" (hex teal) bergantian membesar; `loop` ke hook (timer berdetak) | `iris` | `swell` |

Transisi berurutan: match, zoom, stack, whip, sweep, match, glitch, zoom, match, cut, sweep, whip, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (timer hook jadi ikon, daftar kata jadi buku, timer close-up Baim); `sweep` 2 dari 15. BETUL (beat 7) sebelum INAMA (beat 10), kebalikan urutan 17. BETUL dan KEPROK berjarak empat babak.

**Cek audit komposisi rencana:** beat tanpa judul (3, 5, 12) memecah deret standar; `PIP` di 4 beat rekaman; latar 5 keluarga (navy 4, maroon 3, plum 3, teal 2, sun 3; terbanyak 27 persen, dan navy/teal yang terbaca satu keluarga oleh `comp_audit` total 6 dari 15).

**Momen lucu (minimal 3, tersebar):** Baim sok yakin "Nyalain waktunya!" (hook), Napi mau lompat hex lalu "bukan main engklek!" (beat 5), huruf "longsor" (beat 6), Baim panik "baru satu kata!" (beat 9), penutup adu tim Tujuman lawan Merangkai.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Merangkai ada di Eksplorasi > Permainan, subjudul "Rangkai huruf hex, temukan kata Sambas" | `mobile/lib/features/entertainment/presentation/pages/permainan_list_page.dart` (id `merangkai`, path `/entertainment/merangkai`); ARB `merangkaiTitle`, `merangkaiListSubtitle` |
| Huruf tersusun di papan hex ("sarang lebah"), 6 x 6 | API `api/src/modules/merangkai/domain/merangkai-constants.ts` (`MERANGKAI_ROWS = 6`, `MERANGKAI_COLS = 6`); `mobile/lib/features/merangkai/domain/hex_grid.dart` |
| Tarik jari lewat hex berdempet, bukan lompat; minimal 3 huruf; lepas jari untuk kirim | ARB `merangkaiHowToStepDrag`, `merangkaiHowToStepMin`; `merangkai_constants.dart` (`merangkaiMinWordLen = 3`, `merangkaiMaxWordLen = 8`) |
| Dicek ke kamus Sambas | ARB `merangkaiHowToStepDict`, `merangkaiCheckingWord` ("Ngecek kamus..."); API `lookupLemma` di `merangkai.use-cases.ts` |
| Hijau masuk daftar; merah = bukan kata, sudah ketemu, atau jalur tidak valid | ARB `merangkaiHowToHighlightOk`, `merangkaiHowToHighlightMiss`, toast `merangkaiToastBadPath` |
| Mode Bebas tanpa batas waktu; huruf baru longsor dari atas | ARB `merangkaiModeFree`, `merangkaiModeFreeSubtitle`; API `merangkai.use-cases.ts` (`refillStyle = mode === 'free' ? 'longsor' : 'replace'`), `domain/refill-longsor.ts` (`collapseColumn`: huruf turun per kolom, sel kosong diisi dari atas) |
| Tantangan 5 kata dalam 90 detik, "Tantangan berhasil!", "Waktu habis", "Main lagi" | ARB `merangkaiModeChallenge`, `merangkaiModeChallengeSubtitle`, `merangkaiWinTitle`, `merangkaiLoseTitle`, `merangkaiPlayAgainCta`; API `MERANGKAI_CHALLENGE_TARGET = 5`, `MERANGKAI_CHALLENGE_SECONDS = 90` |
| Tiga kata beruntun dengan cepat menambah 5 detik | API `MERANGKAI_COMBO_WINDOW_MS = 12_000`, `MERANGKAI_COMBO_BONUS_SECONDS = 5`, logika `comboStreak >= 3` hanya di mode bertimer (`merangkai.use-cases.ts`); ARB `merangkaiToastCombo` ("+{seconds} detik bonus combo") |
| Merangkai bisa diulang (tidak dibatasi sekali sehari seperti Tujuman) | Mode Bebas dan Tantangan membuat sesi baru tiap main (`Main lagi`); batas hanya anti spam 300 kiriman per sesi per jam (`MERANGKAI_MAX_SUBMITS_PER_SESSION_WINDOW`); Tujuman satu puzzle harian per pemain (episode 17) |
| Tantangan harian dan papan peringkat TIDAK tampil di rilis | `mobile/lib/features/merangkai/domain/merangkai_constants.dart` (`merangkaiDailyFeaturesEnabled = false`); sengaja tidak disebut |
| API Merangkai hidup di staging | `curl -X POST https://sambasku-staging.iamutaki.com/api/v1/merangkai/sessions -d '{"mode":"free"}'` -> 200, sesi dengan papan 36 huruf, 2026-12-22 |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Dibuat mandiri:** topik, sudut, pemeran, dan naskah dipilih sendiri sesuai izin mode mandiri (AGENTS.md). Semua bisa diganti.
- **Suara:** pakai suara Baim, Napi, dan Santri yang sama dengan episode 17, lalu catat di tabel "Suara karakter" `skill/karakter.md` (Santri, Arman, Baim, Napi, Enggar, dan Rino masih belum tercatat).
- **Sudah rilis?** Merangkai ada di kode dan API staging. Pastikan sudah ada di versi aplikasi yang terpasang di Play Store/App Store sebelum video diunggah.
- **Tantangan harian dan papan peringkat sengaja tidak disebut:** keduanya masih disembunyikan di rilis mobile (`merangkaiDailyFeaturesEnabled = false`). Kalau nanti dibuka, itu bahan episode lanjutan.
- **Layar yang dibutuhkan (rekam lebar 1080 px kalau bisa, pelajaran 16; tema bebas):**
  1. Eksplorasi > ubin Permainan > hub Permainan > Merangkai, sampai halaman pilih mode (Bebas, Tantangan).
  2. Sheet "Cara bermain Merangkai" (cukup dibuka dan digulir).
  3. Mode Bebas: menarik jari untuk beberapa kata, termasuk satu kata valid (flash hijau, huruf longsor dari atas) dan satu jalur yang melompat atau bukan kata (flash merah dan toast).
  4. Mode Tantangan dari awal sampai menang ("Tantangan berhasil!"), idealnya dengan toast "+5 detik bonus combo" (tiga kata cepat beruntun).
  5. Satu Tantangan sampai "Waktu habis", lalu ketuk "Main lagi".
  Kalau rekaman tidak ada, papan hex, combo, dan layar hasil digambar ulang dengan teks ARB (seperti 17), dan itu dicatat di produksi.
- **Klaim "papan baru menunggu":** "Main lagi" memulai sesi baru dengan papan baru (sesi dibuat ulang di API). Kalau di rekaman ternyata papannya sama, baris itu cukup diganti "Ketuk Main lagi, coba sekali lagi."
- **Backsound:** `kapal_belon.mp3` (giliran; 17 memakai betantang_mate).
- **Lawan dominan Baim:** di 17 Baim cuma mau nyontek; di sini ia jadi wakil penonton yang menerima tantangan. Kalau Tuan mau tokoh lain, label `BAIM:` tinggal diganti.

## Catatan produksi v1
- **Bahan dari Tuan:** satu take suara (empat suara, 74,1 dtk). Belum ada rekaman layar atau screenshot Merangkai, jadi navigasi memakai dua screenshot yang sudah ada (Eksplorasi dari `asset_library`, hub Permainan dari 17), dan papan hex, jalur, flash hijau/merah, toast, halaman pilih mode, timer, kartu menang/kalah digambar ulang dengan teks ARB `merangkai*` dan geometri `hex_grid.dart`.
- **Kata di papan** diambil dari lema `published` dataset kamus (aku, kote, bace, kitak, makan). Contoh resmi "A-R-A" tidak dipakai karena "ara" tidak ada di dataset.
- **Timer** digambar seperti aplikasi: "90s", "20s" (bukan "1:30").
- **Waktu Baim "tinggal dua puluh detik"** sampai combo dipercepat secara visual (20s turun ke 12s dalam beberapa detik) supaya cerita muat; angka combo +5 detik sesuai API.
- **Kalau Tuan merekam layar Merangkai** (daftar di "Catatan untuk Tuan"), adegan papan bisa diganti rekaman asli di v2.
- **Suara:** Baim, Napi, dan Santri dipakai sama dengan 17; ID suaranya belum tercatat di `skill/karakter.md` "Suara karakter".

## Pola yang dipakai
- Hook = tantangan langsung ke penonton ("kamu sanggup?") yang diambil alih Baim, bukan pengakuan malu seperti 17; jawabannya (berhasil atau tidak) ditunda ke babak Tantangan (open loop).
- Cara main dengan satu perumpamaan visual (sarang lebah) dan satu lelucon aturan (lompat hex = main engklek), jadi aturan "hex berdempet" diingat lewat tawa.
- BETUL di manfaat mode santai (kosakata nambah), sebelum INAMA (17: sesudah); INAMA membalik kepanikan Baim lewat bonus combo (before/after: kalah jadi menang).
- Penutup adu pilihan "tim Tujuman atau tim Merangkai?" menyambung dua episode permainan dan gampang dijawab satu kata.
