---
episode: 22_dicari_warga
judul: "Kata yang kamu cari nggak ketemu?"
fitur: Dicari warga (kata yang dicari warga tapi belum ada di kamus): pencarian Cari Kata yang kosong menampilkan "Belum ada di kamus" + tombol Usul kata ini / Koreksi ejaan, pencarian kosong tercatat dan tampil di daftar "Dicari warga" (chip di beranda Kamus) dengan arah Indonesia ke Sambas / Sambas ke Indonesia dan jumlah dicari, ketuk kata untuk usul atau koreksi (form langsung terisi), kata turun dari daftar begitu diusulkan, saringan (angka dan simbol tidak dicatat, kata kasar ditahan)
tanggal: 2026-12-23
durasi_detik: 89.0 (satu take ElevenLabs dari Tuan, tanpa tighten: hemat 0,0 dtk)
jumlah_kata: 162
tempo_kata_per_detik: 1.82 (162 kata / 89,0 dtk, satu take)
audio: videos/22_dicari_warga/input/ElevenLabs_audio_composition_2026-12-24T03_44_59.mp3
video: videos/22_dicari_warga/work/SambasKu Dicari warga v1.mp4 (v1 captions.mp4 + cover.jpg, QA PASS 2026-12-24; 13 adegan, 89,00 dtk; tidak di-track)
backsound: kapal_belon.mp3 (bergilir: 18 kapal_belon, 19 sambas_teladan, 20 dan 21 betantang_mate)
presenter: gufron
lawan: ibnul
pemeran: gufron (presenter), ibnul (lawan bicara dominan: kecewa pencariannya kosong, mengira hilang ditelan bumi, mengaku hobi salah ketik, menutup dengan pertanyaan komentar), arman (mengira pencarian sia-sia kalau tidak tahu artinya; bertanya soal kata aneh-aneh), enggar (bertanya apakah yang tahu artinya bisa membantu); tiga suara murid + Mamaguf
status: video v1 (beranda dari screenshot yang ada + layar cari kosong, daftar, sheet, dan form digambar ulang; belum ada rekaman)
---

# Kata yang kamu cari nggak ketemu?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur yang ada di beranda Kamus sejak lama tapi belum pernah dibahas: **Dicari warga**. Drama episode = Ibnul kecewa karena kata yang ia cari kosong dan mengira pencariannya "ditelan bumi", lalu dibalik dengan seruan `MAQOLI INA`: pencarian yang kosong justru tercatat dan jadi daftar pertanyaan untuk warga yang tahu jawabannya. Sudutnya "satu orang mencari, semua orang dapat jawabannya", bukan "data masih kosong, ayo isi" (sudah dipakai 12, 13, 19) dan bukan naik gelar (20).

Seruan titik balik memakai `MAQOLI INA` (21 memakai INAMA SYUDUDU; `MUS ALAS KAKI` dan `WA IYA KALI` belum dipakai karena nuansanya masih menunggu penjelasan Tuan).

## Brainstorming (bahan, tidak dibacakan)

**Kandidat episode 22 (riset 2026-12-23, metode episode 19):**
- Fitur yang belum pernah jadi episode dipilih dari `mobile/lib/features` dan tabel `videos/README.md`. Kandidat: Dicari warga (`search_miss`), Sorotan hari ini (`hot_topics`), Simpan kata (`bookmark`), Daftar jadi pemeriksa (`verifier_application`), Bekesah, Tutur Adat, Ensiklopedia penuh, Acara, Komunitas.
- Cek data produksi: `curl "https://api.sambasku.com/api/v1/search-misses?limit=30"` mengembalikan 30 kata yang sedang tayang (2026-12-23), jumlah dicari 3 sampai 5 kali per kata, dua arah (`lemma` = Sambas ke Indonesia, `translation` = Indonesia ke Sambas). Angkanya kecil, jadi tidak dipakai sebagai kebanggaan (masukan Tuan, 19); yang dijual alurnya.
- **Dipilih: Dicari warga** karena (1) belum pernah disebut di episode mana pun (`grep -i "dicari warga" videos/*/narasi.md` kosong), (2) alurnya lengkap dan bisa direkam tanpa akun khusus (cari kosong, daftar, sheet aksi, form terisi), (3) menyambung episode 05 (Tambah Kata) dan 20 (poin dari kata baru) dari sudut baru: pertanyaan warga yang menunggu dijawab warga lain, (4) hook-nya pengalaman semua orang (cari kata, hasilnya kosong).
- **Kandidat episode berikutnya:** (a) Sorotan hari ini (kartu beranda dengan tab "Dicari warga", "Usulan", "Terpopuler"; butuh rekaman beranda saat kartunya terisi), (b) Simpan kata / bookmark, (c) Daftar jadi pemeriksa (`verifierApp*`, 89 teks ARB; lanjutan 04 dan 13), (d) Bekesah (butuh akun dan aturan blur konten warga), (e) Tutur Adat (menunggu entri terisi).

**Apa itu Dicari warga (kode dan ARB, 2026-12-23):**
- Cari kosong: halaman Cari Kata (`word_list_page.dart`) menampilkan "Tidak ada kata untuk \"{query}\"" (`dictNoMatchFor`), "Belum ada di kamus. Usulkan supaya bisa dicari orang lain." (`dictNotInDictionary`), tombol "Usul kata ini" (`dictProposeThisWord`) dan "Koreksi ejaan" (`dictCorrectSpellingCta`). Keduanya membuka form `/contribute` dengan kata yang dicari sudah terisi (`lemma`, `search_in`, `miss_id`).
- Pencatatan: API mencatat pencarian yang hasilnya 0 ke `search_misses` (`api/src/modules/word/application/use-cases/search-words.use-case.ts`, minimal 2 huruf). Angka polos, simbol, dan satu huruf diulang (`aaa`) tidak dicatat (`isSearchMissJunkTerm`, `api/src/modules/search-miss/domain/quality-gate.ts`). Kata yang dicari lagi menambah hitungan.
- Tayang: kata hanya tampil kalau lolos saringan mutu (huruf, angka, spasi, apostrof, tanda hubung; tanpa URL) dan tidak kena daftar kata terlarang (`resolve-auto-visible.ts`, blocklist komentar); admin juga bisa mengatur tayangnya (`is_visible`, migrasi `0015_search-miss-visibility.sql`: "admin harus izinkan tayang dulu").
- Daftar publik: `GET /api/v1/search-misses` hanya kata yang tayang, belum terpenuhi, dan belum punya usulan yang menunggu; urut dari yang paling sering dicari (`search-miss.repository.impl.ts` baris 304 sampai 330). Jadi begitu ada yang mengusulkan, kata itu turun dari daftar; begitu kata terbit, statusnya terpenuhi (`sync-search-miss-flags.ts`).
- Halaman "Dicari warga" (`search_miss_list_page.dart`): judul "Dicari warga", subjudul hero "Kata-kata yang dicari warga tapi belum ada di kamus.", petunjuk "Pilih kata yang warga cari tapi belum ada, nanti form usulannya terbuka.", baris "{arah} · {n}× dicari" dengan arah "Indonesia → Sambas" atau "Sambas → Indonesia". Ketuk kata membuka sheet: nama kata, "Usul kata ini", "Koreksi ejaan".
- Pintu masuk: chip "Dicari warga" di baris aksi beranda Kamus (`action_chips_row.dart`, bersama Cari Kata, Tambah Kata, Ruang Diskusi, Periksa kata, Tutur Adat) dan di tab Kontribusi (`activity_page.dart`). Kartu "Sorotan hari ini" di beranda juga punya tab "Dicari warga" (tidak disebut di naskah).
- Poin: kata baru yang disetujui 15 poin (`api/src/modules/leveling/domain/leveling.ts`); tidak dibacakan supaya anggaran kata aman, cukup teks kecil di layar beat 9 kalau mau.

**Sudut cerita (satu sudut per episode):**
- A. **Satu orang mencari, semua orang dapat jawabannya (dipilih):** pencarian kosong tidak sia-sia, ia jadi pertanyaan terbuka yang dijawab warga lain.
- B. Sudut "kamus yang belajar dari pencarian" (analitik admin, `admin/search-misses`): terlalu teknis dan menyentuh dasbor admin, tidak dipakai.
- C. Sudut "tebak arti kata yang dicari" (kuis dari daftar): kata di daftar berasal dari ketikan warga dan berubah setiap hari, jadi tidak dijadikan bahan kuis; cukup sebagai visual.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `IBNUL:` = lawan bicara dominan (busurnya: kecewa, mengaku hobi salah ketik, lalu menantang penonton). Murid lain menyela: `ARMAN:` (mengira sia-sia, lalu bertanya soal kata aneh-aneh), `ENGGAR:` (apakah yang tahu bisa membantu). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

IBNUL: Ketua, aku cari kata di kamus, hasilnya kosong!
Kosong itu justru awal cerita, Ibnul.
IBNUL: Terus pencarianku ke mana? Ditelan bumi?
PENONTON: (tertawa)

Muridku sekalian, buka Kamus, ketuk Cari Kata.
Kalau nggak ada, muncul tombol Usul kata ini.
ARMAN: Kalau aku nggak tahu artinya, Ketua?
Tenang, pencarianmu nggak sia-sia.

MAQOLI INA!
PENONTON: Wooow!
Kata yang nggak ketemu masuk daftar Dicari warga.
Di beranda Kamus, ketuk Dicari warga.
Lengkap dengan arah dan berapa kali dicari.

ENGGAR: Yang tahu artinya bisa bantu, Ketua?
Tepat! Ketuk katanya, pilih Usul kata ini.
Formnya langsung terisi.
Kalau ejaannya keliru, pilih Koreksi ejaan.
IBNUL: Salah ketik itu hobiku, Ketua!

Begitu diusulkan, kata itu turun dari daftar.
Setelah disetujui, semua orang bisa menemukannya.
Satu orang mencari, semua dapat jawabannya.
BETUL APA BETUL?
PENONTON: BETULLL!

ARMAN: Kata aneh-aneh ikut tampil, Ketua?
Disaring dulu: angka dan simbol nggak dicatat, kata kasar ditahan.
Jadi daftarnya tetap bersih.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cek Dicari warga, siapa tahu jawabannya ada di kepalamu.
Mari lengkapi kamus Sambas bersama SambasKu.
IBNUL: Kamu tim pencari atau tim penjawab? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 21), atau per baris lewat VoiceStudio (`/start-voicestudio episode 22`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Ibnul** = suara lawan bicara 08 dan 09. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). **Enggar** = kalem dan sopan (suara yang sama dengan 16). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah MAQOLI INA dan KEPROK cukup baris kosong. Ucapan: "MAQOLI INA" (ma-qo-li i-na), "SambasKu" (sam-bas-ku), "Dicari warga" normal.

```
Ibnul: [frustrated] Ketua, aku cari kata di kamus, hasilnya KOSONG!
Mamaguf: [mysterious] Kosong itu justru AWAL cerita, Ibnul.
Ibnul: [dramatic] Terus pencarianku ke mana? DITELAN BUMI?

Mamaguf: [warmly] Muridku sekalian, buka Kamus, ketuk CARI KATA.
Mamaguf: [cheerful] Kalau nggak ada, muncul tombol USUL KATA INI.
Arman: [doubtful] Kalau aku nggak TAHU artinya, Ketua?
Mamaguf: [reassuring] Tenang, pencarianmu nggak SIA-SIA.

Mamaguf: [shouting] MAQOLI INA!

Mamaguf: [excited] Kata yang nggak ketemu masuk daftar DICARI WARGA.
Mamaguf: [energetic] Di beranda Kamus, ketuk Dicari warga.
Mamaguf: [teaching] Lengkap dengan ARAH dan BERAPA KALI dicari.

Enggar: [hopeful] Yang tahu artinya bisa BANTU, Ketua?
Mamaguf: [excited] TEPAT! Ketuk katanya, pilih Usul kata ini.
Mamaguf: [cheerful] Formnya LANGSUNG terisi.
Mamaguf: [teaching] Kalau ejaannya keliru, pilih KOREKSI EJAAN.
Ibnul: [laughs] Salah ketik itu HOBIKU, Ketua!

Mamaguf: [confident] Begitu diusulkan, kata itu TURUN dari daftar.
Mamaguf: [happy] Setelah disetujui, SEMUA orang bisa menemukannya.
Mamaguf: [energetic] Satu orang MENCARI, semua dapat JAWABANNYA.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Arman: [curious] Kata ANEH-ANEH ikut tampil, Ketua?
Mamaguf: [serious] Disaring dulu: angka dan simbol nggak dicatat, kata kasar DITAHAN.
Mamaguf: [reassuring] Jadi daftarnya tetap BERSIH.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Cek Dicari warga, siapa tahu jawabannya ada di KEPALAMU.
Mamaguf: [warmly] Mari lengkapi kamus Sambas bersama SambasKu.
Ibnul: [playfully] Kamu tim PENCARI atau tim PENJAWAB? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "Ditelan bumi?" (punchline hook).
- `crowd_wow` setelah MAQOLI INA (reveal ke mana pencarian pergi).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (laugh babak 1, wow babak 3, BETUL babak 5, KEPROK babak 7). "Salah ketik itu hobiku" cukup bunyi lelucon `boing` tanpa keramaian supaya keramaian tetap hemat. BETUL dan KEPROK berjarak satu babak (Arman dan saringan, sekitar 3 kalimat).

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Ibnul** = `orang_5`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Arman** = `orang_4`, **Enggar** = `orang_2`.

1. **Ibnul** -> `orang_5`

```
Ketua, aku cari kata di kamus, hasilnya kosong!
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Kosong itu justru awal cerita, Ibnul.
```

3. **Ibnul** -> `orang_5`

```
Terus pencarianku ke mana? Ditelan bumi?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, buka Kamus, ketuk cari kata.
Kalau nggak ada, muncul tombol usul kata ini.
```

5. **Arman** -> `orang_4`

```
Kalau aku nggak tahu artinya, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tenang, pencarianmu nggak sia-sia.

Maqoli ina!

Kata yang nggak ketemu masuk daftar dicari warga.
Di beranda Kamus, ketuk Dicari warga.
Lengkap dengan arah dan berapa kali dicari.
```

7. **Enggar** -> `orang_2`

```
Yang tahu artinya bisa bantu, Ketua?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tepat! Ketuk katanya, pilih Usul kata ini.
Formnya langsung terisi.
Kalau ejaannya keliru, pilih koreksi ejaan.
```

9. **Ibnul** -> `orang_5`

```
Salah ketik itu hobiku, Ketua!
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Begitu diusulkan, kata itu turun dari daftar.
Setelah disetujui, semua orang bisa menemukannya.
Satu orang mencari, semua dapat jawabannya.
Betul apa betul? ...
```

11. **Arman** -> `orang_4`

```
Kata aneh-aneh ikut tampil, Ketua?
```

12. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Disaring dulu: angka dan simbol nggak dicatat, kata kasar ditahan.
Jadi daftarnya tetap bersih.

Keprok atuh!

Cek Dicari warga, siapa tahu jawabannya ada di kepalamu.
Mari lengkapi kamus Sambas bersama SambasKu.
```

13. **Ibnul** -> `orang_5`

```
Kamu tim pencari atau tim penjawab? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 21, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Catatan untuk Tuan"); waktunya dipetakan `vidmap.py` setelah rekaman masuk.

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = **kaca pembesar** (ikon pencarian, digambar vektor) yang berubah jadi pesawat kertas (pertanyaan terbang ke warga) lalu kartu kata.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | IBNUL: cari kata, hasilnya kosong!; kosong itu awal cerita; IBNUL: ditelan bumi? | `L1` poster | `maroon` | Frame 0 bergerak: kaca pembesar raksasa (sekitar 480 px) menyapu layar ponsel kosong bertanda tanya; `kwords` "CARI... KOSONG?" (kata "KOSONG" kuning); Duo Ibnul `shock` + gelembung; di "ditelan bumi" kartu kata jatuh ke lubang retak di lantai | (awal) | `whoosh`, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, buka Kamus, ketuk Cari Kata; kalau nggak ada, muncul tombol Usul kata ini | `L6` UI zoom, `PIP` | `navy` | Rekaman: beranda Kamus, jari telunjuk mengetuk chip "Cari Kata", ketik kata yang belum ada, layar "Tidak ada kata untuk ..." ; loupe ke "Belum ada di kamus. Usulkan supaya bisa dicari orang lain." lalu sorotan tombol "Usul kata ini" | `match` (kaca pembesar dari hook mengecil jadi ikon kolom cari) | `tap`, `pop` |
| 3 | ARMAN: kalau aku nggak tahu artinya?; tenang, nggak sia-sia | `L4` split | `plum` | Kiri: Arman `think` + gelembung; kanan: kartu pencarian kosong melipat sendiri jadi pesawat kertas dan siap terbang (teaser reveal) | `whip` | `blip`, `whoosh` kecil |
| 4 | MAQOLI INA! | `L3` kinetik | `sun` | `bigchip` "MAQOLI INA!" berdenyut; pesawat kertas melesat melintasi chip | `cut` | `riser`, `chime`, `crowd_wow` |
| 5 | Kata yang nggak ketemu masuk daftar Dicari warga; di beranda Kamus ketuk Dicari warga | `L2` layar penuh | `teal` | Pesawat kertas mendarat di chip "Dicari warga" di rekaman beranda Kamus; jari telunjuk mengetuk; halaman "Dicari warga" terbuka dengan hero dan subjudul "Kata-kata yang dicari warga tapi belum ada di kamus." | `match` (pesawat kertas jadi chip) | `land`, `tap` |
| 6 | Lengkap dengan arah dan berapa kali dicari | `L6` UI zoom | `navy` | Loupe ke satu baris daftar: "Indonesia → Sambas · {n}× dicari"; dua chip arah (panah kiri dan kanan) bergantian menyala, angka "×" berdetak naik | `stack` | `pop`, `tick` |
| 7 | ENGGAR: yang tahu artinya bisa bantu?; tepat! ketuk katanya, pilih Usul kata ini | `L4` split | `plum` | Kiri: Enggar `open` + gelembung; kanan: rekaman sheet aksi (nama kata, "Usul kata ini", "Koreksi ejaan"), jari telunjuk menekan "Usul kata ini" | `glitch` | `blip`, `tap` |
| 8 | Formnya langsung terisi; kalau ejaan keliru, Koreksi ejaan; IBNUL: salah ketik itu hobiku! | `L1` | `teal` | Rekaman form usulan dengan kolom kata sudah terisi (kilau di kolomnya); chip "Koreksi ejaan"; Duo Ibnul `laugh` + gelembung, papan ketik mini huruf-hurufnya melompat meleset (visual lelucon) | `whip` | `sparkle`, `boing` |
| 9 | Begitu diusulkan turun dari daftar; disetujui semua bisa menemukan; satu mencari semua dapat | `L1` | `navy` | Kartu kata dari form meluncur ke alur tiga langkah: daftar "Dicari warga" (kartu turun dari daftar), stempel "disetujui", lalu kaca pembesar banyak orang menemukannya (avatar karakter kita bermunculan) | `match` (kartu kata dari form beat 8) | `whoosh`, `pop` beruntun |
| 10 | BETUL APA BETUL? + BETULLL! | `L3` | `teal` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Ibnul, Arman, Enggar) | `sweep` | `sparkle`, `crowd_betul` |
| 11 | ARMAN: kata aneh-aneh ikut tampil?; disaring: angka dan simbol tidak dicatat, kata kasar ditahan; daftarnya tetap bersih | `L4` split | `maroon` | Kiri: Arman `point` + gelembung; kanan: corong saringan, kartu "123" dan "@#!" terpental, kartu bertuliskan "***" tertahan di gembok, kartu kata biasa lolos ke daftar | `stack` | `scratch`, `thud`, `chime` |
| 12 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 13 | CTA: cek Dicari warga, jawabannya di kepalamu; lengkapi kamus; IBNUL: tim pencari atau tim penjawab? | `L1` | `sun` | Kaca pembesar dari hook kembali dan menyorot kepala karakter berisi bola lampu; kartu komentar dua tombol "TIM PENCARI" vs "TIM PENJAWAB" bergoyang bergantian; `loop` ke hook (kaca pembesar menyapu layar lagi) | `iris` | `swell` |

Transisi berurutan: (awal), match, whip, cut, match, stack, glitch, whip, match, sweep, stack, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (kaca pembesar, pesawat kertas, kartu kata); `sweep` 1, `glitch` 1. MAQOLI INA (beat 4), BETUL (beat 10), KEPROK (beat 12): BETUL dan KEPROK berjarak satu babak isi (beat 11).

**Cek audit komposisi rencana:** tata letak L1, L6, L4, L3, L2, L6, L4, L1, L1, L3, L4, L3, L1 (L1 4 dari 13, tidak ada kode yang sama lebih dari 2 berturut-turut); `L3` (4, 10, 12) dan `L2` (5) memecah deret standar; presenter keluar penuh di beat 4 dan 5; latar 5 keluarga (navy 3, teal 3, plum 2, maroon 2, sun 3; terbanyak 23 persen).

**Momen lucu (minimal 3, tersebar):** Ibnul "ditelan bumi?" + kartu jatuh ke lubang (beat 1), Arman mengira sia-sia lalu kartunya jadi pesawat (beat 3), Ibnul "salah ketik itu hobiku" + papan ketik meleset (beat 8), kata aneh-aneh terpental dari saringan (beat 11), penutup tim pencari vs tim penjawab (beat 13).

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Cari Kata ada di beranda Kamus | `mobile/lib/features/dictionary/presentation/widgets/action_chips_row.dart` (chip `dictSearchChip` "Cari\nKata"), dipakai di `home_search_page.dart:178` |
| Pencarian kosong menampilkan "belum ada di kamus" dan tombol Usul kata ini | `word_list_page.dart` baris 300 sampai 370; ARB `dictNoMatchFor` "Tidak ada kata untuk \"{query}\"", `dictNotInDictionary` "Belum ada di kamus. Usulkan supaya bisa dicari orang lain.", `dictProposeThisWord` "Usul kata ini" |
| Pencarian yang kosong tercatat ("nggak sia-sia") dan masuk daftar Dicari warga | `api/src/modules/word/application/use-cases/search-words.use-case.ts` (rekam ke `search_misses` kalau hasil 0 dan minimal 2 huruf); `GET /api/v1/search-misses` dipakai `search_miss_remote_datasource.dart` |
| Chip Dicari warga di beranda Kamus | `action_chips_row.dart` chip `feedContributeSearchMiss` "Dicari warga" membuka `SearchMissRouter.list` (`/search-misses`) |
| Tiap kata ada arahnya dan jumlah dicari | `search_miss_list_page.dart` `_missSubtitle`: ARB `searchMissDirectionIdToSbs` "Indonesia → Sambas", `searchMissDirectionSbsToId` "Sambas → Indonesia", `searchMissHitCount` "{count}× dicari"; data hidup `curl -s "https://api.sambasku.com/api/v1/search-misses?limit=30"` (2026-12-23: 30 kata, `hit_count` 3 sampai 5, arah `lemma` dan `translation`) |
| Ketuk kata, pilih Usul kata ini atau Koreksi ejaan; form langsung terisi | `search_miss_list_page.dart` `_openMissActions` (sheet `dictProposeThisWord`, `dictCorrectSpellingCta` "Koreksi ejaan"; push `/contribute?lemma=...&search_in=...&miss_id=...`, `correction=1` untuk koreksi) |
| Begitu diusulkan, kata turun dari daftar | `search-miss.repository.impl.ts` baris 304 sampai 306: daftar publik hanya `is_visible`, `!is_fulfilled`, `!has_pending_contribution`; flag dari `sync-search-miss-flags.ts` |
| Setelah disetujui, semua orang bisa menemukannya | `sync-search-miss-flags.ts` `isLemmaFulfilled` (kata `published` = terpenuhi); kata terbit muncul di pencarian kamus |
| Angka dan simbol tidak dicatat | `api/src/modules/search-miss/domain/quality-gate.ts` `isSearchMissJunkTerm` (semua angka, tanpa huruf, satu huruf diulang 3 kali) dipanggil sebelum `record` |
| Kata kasar ditahan; yang tampil lewat saringan | `resolve-auto-visible.ts` (`passesSearchMissQualityGate` + blocklist kata terlarang, gagal = `is_visible` false); migrasi `0015_search-miss-visibility.sql` (admin mengatur tayang) |
| Kata baru disetujui 15 poin (hanya teks layar opsional, tidak dibacakan) | `api/src/modules/leveling/domain/leveling.ts` baris 7 `word: 15` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Fitur dipilih sendiri (mode mandiri):** Dicari warga belum pernah jadi episode; hook-nya pengalaman umum (cari kata, kosong) dan alurnya lengkap di kode. Kandidat lain dicatat di Brainstorming.
- **Angka tidak dibanggakan:** jumlah kata di daftar dan "×dicari" masih kecil (3 sampai 5), jadi naskah tidak menyebut angka; angka hanya tampil apa adanya di rekaman.
- **Isi daftar berasal dari ketikan warga dan berubah tiap hari.** Sebelum merekam, lihat dulu daftarnya: kalau ada kata yang janggal atau tidak pantas tampil di video, pilih baris lain untuk diketuk, dan potong bagian itu saat produksi. Tidak ada nama orang di daftar ini, jadi tidak perlu blur.
- **Seruan titik balik `MAQOLI INA`** (21 memakai INAMA SYUDUDU). `MUS ALAS KAKI` dan `WA IYA KALI` belum dipakai sampai Tuan menjelaskan nuansanya.
- **Suara ElevenLabs:** empat suara (Mamaguf, Ibnul, Arman, Enggar). Ibnul memakai suara lawan bicara 08 dan 09; Arman dan Enggar memakai suara yang sama dengan 19 dan 16, lalu catat namanya di tabel "Suara karakter" `skill/karakter.md` (kolom ElevenLabs masih kosong untuk keduanya).
- **Suara VoiceStudio (person target):** Gufron `gufron`, Ibnul `orang_5`, Enggar `orang_2`, Arman `orang_4`; tidak ada profil yang dipakai dua karakter (Rino dan Santri tidak tampil), jadi frontmatter `voicestudio:` tidak perlu. Ketiga profil murid termasuk yang bersih di uji 2026-12-23. Generate: `/start-voicestudio episode 22`; perkirakan `--speed 1.1` supaya di bawah 90 dtk (19: 170 kata = 96 dtk di speed 1.0).
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Backsound:** `kapal_belon.mp3` (giliran; 20 dan 21 memakai betantang_mate).
- **Panjang:** 162 kata, `check_narasi.py` PASS tanpa WARN. Anggaran klip per baris (pelajaran A1) 150 kata untuk 85 dtk di speed 1.0; dengan `--speed 1.1` (sekitar 1,9 kata/dtk) perkiraannya 84 sampai 88 dtk. Kalau hasil rakitan masih di atas 90 dtk, pendekkan "Cek Dicari warga, siapa tahu jawabannya ada di kepalamu." ("Jadi daftarnya tetap bersih." jangan dibuang: baris itu menjaga jarak BETUL dan KEPROK). Kalau naskah diubah, jalankan ulang `voicestudio.py` dan `check_narasi.py`.

## Pola yang dipakai
- Hook = pengalaman umum yang mengecewakan (cari kata, kosong) dari mulut lawan bicara, jawaban ("ke mana pencarianku?") ditahan sampai seruan titik balik; penutup menyambung ke hook lewat adu pilihan tim pencari vs tim penjawab (loop, kaca pembesar kembali).
- Hook dibuka lawan bicara (21 dibuka Gufron, 20 dibuka Napi): pola dibuka bergiliran.
- Seruan titik balik **`MAQOLI INA`** di babak 3, BETUL di babak 5, KEPROK di babak 7, dengan satu babak isi di antara BETUL dan KEPROK.
- Hero berulang yang berubah wujud (kaca pembesar, pesawat kertas, kartu kata) membawa tiga transisi `match` dan menyatukan cerita "pertanyaan terbang ke warga".
- Fitur dijelaskan sebagai alur sebab akibat (cari kosong, tercatat, dijawab warga, ditemukan semua orang), bukan daftar tombol; angka data tidak dibacakan (masukan Tuan, 19).

## Produksi v1 (2026-12-24)
- **Arahan Tuan:** "produksi konten episode 22". Take ElevenLabs Tuan dipakai (dari `input/asli/` dipindah ke `input/`), `tighten.py --dry` hemat 0,0 dtk jadi dipakai apa adanya.
- **Audio:** 89,00 dtk, Whisper turbo 163 kata. `asr.json` diperbaiki tangan (`asr_whisper.json` = asli): "Makoliina!" dipecah jadi MAQOLI (23,86-24,31) + INA! (24,31-24,58), Idnul jadi Ibnul, Disarin jadi Disaring, kamu@81,96 jadi kamus. `speakers.py 1:ibnul 3:ibnul 6:arman 12:enggar 16:ibnul 21:arman 27:ibnul`, semua 27 baris cocok.
- **Layar:** tanpa rekaman. Beranda Kamus = potongan `asset_library/images/05_tambah_kata_home_beranda.jpg` (0,0,589,530: chip Cari Kata dan Dicari warga, maskot kartun tidak diblur). Empat layar digambar ulang dengan helper baru `engine/mockui.py` (tema gelap forui, teks persis ARB, 1080x2347 seperti screenshot): cari kosong "sekok" (`dictNoMatchFor`, `dictNotInDictionary`, Usul kata ini, Koreksi ejaan), daftar Dicari warga (CoverHero + 12 kata teratas daftar hidup 2026-12-24 dengan arah dan "× dicari"), sheet aksi, form usulan terisi, dan form koreksi. Semua target lewat OCR `ui()`; chip beranda dua baris dibuktikan `locate.py check`.
- **Props baru** (`engine/props.py`): `magnifier`, `paperplane`, `funnel`, `bulb` (`lit=`). Hero berulang: kaca pembesar (hook dan loop CTA), pesawat kertas (kartu melipat di adegan 2, mendarat di chip Dicari warga di adegan 4), corong saringan (adegan 11).
- **Adegan (BND):** 0 hook 0-10,15 (L1 maroon: kaca pembesar menyapu layar kosong, kartu jatuh ke lubang "ditelan bumi"), 1 Cari Kata 10,15-17,38 (L6 PIP navy, match), 2 Arman 17,38-23,43 (L4 plum, kartu melipat jadi pesawat, whip), 3 MAQOLI INA 23,43-24,96 (L3 sun, cut), 4 Dicari warga 24,96-31,5 (PIP teal, match: pesawat mendarat di chip), 5 arah dan jumlah 31,5-34,9 (L6 PIP navy, stack), 6 Enggar + sheet 34,9-41,39 (L4 plum, glitch), 7 form terisi + Koreksi ejaan 41,39-47,22 (PIP teal, whip), 8 Ibnul "hobi salah ketik" 47,22-50,89 (L5 maroon, papan ketik meleset + stiker, cut), 9 alur turun dari daftar / disetujui / semua menemukan 50,89-61,57 (PIP navy, match), 10 BETUL 61,57-65,45 (L3 teal, sweep), 11 saringan 65,45-75,66 (L4 maroon, stack), 12 KEPROK + CTA 75,66-akhir (sun, cut; loop ke kaca pembesar hook). KEPROK dan CTA digabung dalam satu adegan `keprok()` seperti episode sebelumnya.
- **QA:** `frames --guides --marks` bersih di semua batas adegan dan sekitar 40 titik pop, sapuan `marks` clean (890 frame), `face_qa` PASS, `assemble.py` dan `capt.py` semua PASS (-14,0 LUFS, -0,9 dBTP, 56 cue SFX, caption cocok 159/162 kata), still `12_layanan_publik` identik setelah perubahan engine. `comp_audit` mp4: median isi 40 persen; satu WARN di adegan 1 (15 persen, layar tema gelap, catatan 16; alasannya di komentar adegan). Rentang zona kosong 65,3-65,6 di awal adegan 11 sempat muncul, diperbaiki (corong, judul, dan kartu '123' sudah tampil di potongan), sekarang tidak ada.
- **Belum:** rekaman layar asli (requirement 1 sampai 4) untuk v2 kalau Tuan mau. Backsound `kapal_belon.mp3` berstatus `izin` di `asset_library/backsound/catalog.json`; cantumkan kredit lagu di caption postingan.

## Retro produksi (2026-12-24, setelah QA PASS v1)
| Item | Tindakan | File |
|---|---|---|
| Whisper menulis "Makoliina!" sebagai satu kata, dipecah tangan; pelajaran 26 mengklaim `asrfix` sudah memecahnya padahal kodenya hanya mengeja angka | `asrfix.split_fused` (dipanggil `transcribe.py` lewat `asrfix.fix`): token yang mirip 2 atau 3 kata naskah berurutan dipecah ke ejaan naskah; diuji ke transkrip asli 03 sampai 22 tanpa salah pecah, hasil 22 sama dengan perbaikan tangan (selisih 0,03 dtk); klaim pelajaran 26 dibetulkan | `engine/asrfix.py`, `engine/transcribe.py`, `engine/README.md`, `skill/pelajaran.md` poin 26 |
| `assemble.py --music kapal_belon.mp3` crash (ffmpeg tidak menemukan file, katalog "not listed") | Nama saja dicari di `asset_library/backsound`, path tidak ketemu = pesan jelas | `engine/assemble.py`, `engine/README.md` |
| `MARK!` di S4, S5, S6: penanda yang memudar melewati potongan dipetakan ke ponsel adegan berikutnya; sapuan `marks` crash karena `phone_pt` `None` | Sudah ditangkap alat (sapuan `marks`); aturan `t1 = BND - 0,4` dan guard `if pt:` | `skill/pelajaran.md` poin 35 |
| `MARK!` di view zoom: `ui()` mode `box` mengembalikan tile/baris selebar layar | Aturan: `mode='text'` di view zoom | `skill/pelajaran.md` poin 36 |
| Lembar kontak: beranda dipotong 300 px (separuh ponsel hitam), teks form dan sheet kecil | Aturan tinggi potongan + pecah beat dan zoom | `skill/pelajaran.md` poin 37 |
| `UNSAFE` (goyang `picwin` dan loupe lewat x 880), chip MAQOLI di pita judul | Sudah ditangkap alat (`frames --guides`) | - |
| `comp_audit`: zona kosong 65,3-65,6 di awal adegan 11 (corong pop di ts+0,05); adegan 9 isi 16 persen; tata letak standar 7/13 | Sudah ditangkap alat dan aturan yang ada (Audit poin 3 dan 8); diperbaiki sebelum commit | - |
| SFX `thud` di tabel rencana bukan jenis SFX engine | Diganti `thump` saat produksi; daftar jenis yang benar ada di docstring `engine/sfx.py` (cukup dirujuk, tanpa aturan baru) | - |
| Antrean helper: `obj()`, `wcard()`, `mag_path`, `hook_draw` lokal | Belum dipakai episode lain, tetap lokal | - |
| Pola yang berhasil: layar yang belum direkam digambar ulang utuh sebagai PNG seukuran screenshot, OCR dan audit tetap jalan | Helper generik `engine/mockui.py` + props `magnifier`, `paperplane`, `funnel`, `bulb`; resep dicatat | `engine/mockui.py`, `engine/props.py`, `skill/retensi.md` poin 6, `skill/app_facts.md` "Dicari warga" |

