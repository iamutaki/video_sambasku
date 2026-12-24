---
episode: 26_kata_hari_ini
judul: "Status WhatsApp-mu isinya foto kopi terus?"
fitur: Kata hari ini (kartu paling atas di beranda Kamus, satu kata per tanggal WIB, sama untuk semua orang), Bookmark (ikon di halaman detail kata, daftar di Profil > Bookmark, wajib masuk), dan Bagikan kartu (halaman detail kata, "Buat kartu untuk cerita IG, WhatsApp, dan lainnya": latar Galeri atau Kamera, Font, Rasio, lalu Simpan atau Bagikan); sudut: satu kata Sambas sehari untuk statusmu
tanggal: 2026-12-23
durasi_detik: 78
jumlah_kata: 170
tempo_kata_per_detik: 2.18
audio: input/narasi.mp3
video: work/SambasKu Kata Hari Ini v1 captions.mp4
backsound: sambas_teladan.mp3 (bergilir: 23 sambas_teladan, 24 betantang_mate, 25 kapal_belon)
presenter: gufron
lawan: arman
pemeran: gufron (presenter), arman (lawan bicara dominan: status WhatsApp-nya foto kopi terus dan sepi penonton, menagih "terus statusku gimana?", menutup dengan pertanyaan komentar), santri (mengira Kata hari ini sama dengan Tujuman), baim (bertanya soal belum masuk akun, lalu soal foto kopi); tiga suara murid + Mamaguf
status: video v1
---

# Status WhatsApp-mu isinya foto kopi terus?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Tiga fitur kecil yang tinggal di jalur yang sama dan belum pernah dibahas: kartu **Kata hari ini** di beranda Kamus, **Bookmark** untuk menyimpan kata, dan **Bagikan kartu** untuk membuat kartu kata bergambar. Drama episode = status WhatsApp Arman isinya foto kopi terus dan sepi yang lihat; jawabannya (kartu kata Sambas dengan latar fotomu sendiri) ditahan sampai seruan `JOPE BE!`, lalu foto kopi Arman kembali sebagai latar kartunya.

Seruan info paling menarik memakai `JOPE BE!`, di momen before/after: tadinya status foto kopi, sekarang kartu kata Sambas.

## Brainstorming (bahan, tidak dibacakan)

**Kandidat episode 26 (riset 2026-12-23, metode episode 19):**
- Kandidat dari Brainstorming 25: (a) Kata hari ini + Bookmark, (b) Sorotan hari ini, (c) Bekesah, (d) Voice room di Chat, (e) Tutur Adat lanjutan.
- Sorotan hari ini: dua tabnya sudah dibahas (22, 13) dan isinya bergantung data harian. Bekesah butuh aturan blur cerita warga. Voice room statusnya belum pasti. Tutur Adat lanjutan menunggu entri pertama.
- **Dipilih: Kata hari ini + Bookmark + Bagikan kartu** karena (1) ketiganya belum pernah jadi episode (grep `videos/*/narasi.md`: "kata hari ini" hanya muncul di 17 sebagai teks Tujuman), (2) satu jalur yang wajar dari beranda: lihat, buka, simpan, bagikan, (3) Bagikan kartu memberi visual kuat (kartu kata dengan latar foto sendiri), (4) tidak bergantung jumlah data, jadi tidak ada angka yang dibanggakan.
- **Kandidat episode berikutnya:** (a) Sorotan hari ini (kartu beranda; butuh rekaman saat kartu terisi), (b) Bekesah (butuh akun dan aturan blur konten warga), (c) Voice room di Chat (cek dulu apakah aktif di produksi), (d) Tutur Adat lanjutan setelah entri pertama tayang, (e) halaman detail kata secara utuh (komentar, foto, Usulkan, vote) kalau Tuan ingin episode tutorial kamus.

**Apa itu Kata hari ini, Bookmark, dan Bagikan kartu (kode, ARB, dan API, 2026-12-23):**
- Kata hari ini: `WordOfDayCard` (`word_of_day_card.dart`) adalah sliver pertama di umpan beranda Kamus (`home_search_page.dart:270`), di atas Sorotan hari ini. Isinya ikon matahari, lemma, terjemahan, definisi, dan chip tanggal di pojok kanan atas, di atas gambar latar. Ketuk = buka halaman detail kata.
- Pemilihan kata (`api/src/modules/word/application/use-cases/get-word-of-day.use-case.ts`): deterministik per tanggal WIB ("satu tanggal untuk semua user Indonesia"), dari kata yang sudah terbit, disimpan di `app_settings` per tanggal. Kata yang baru diverifikasi dalam 7 hari mendapat penanda "baru minggu ini" (`dictWordOfDayShownToday`). `curl https://api.sambasku.com/api/v1/words/today` (2026-12-23): lemma "Awam".
- Beda dengan Tujuman (17): kata harian Tujuman beda tiap pemain dan harus ditebak; Kata hari ini sama untuk semua orang dan langsung ditunjukkan.
- Bookmark: `BookmarkButton` di halaman detail kata (`word_detail_page.dart:1347`, semantik `bookmarkAdd` "Simpan kata ke bookmark" / `bookmarkRemove`). Belum masuk: toast "Masuk dulu untuk menyimpan kata" (`dictLoginToSave`) lalu ke halaman masuk. Daftar di Profil, menu "Bookmark" (`profileBookmarks`, rute `/bookmarks`, judul `bookmarkTitle`); kosong: "Belum ada kata tersimpan." + "Tekan ikon bookmark di halaman detail kata."
- Bagikan kartu: baris "Bagikan kartu" / "Buat kartu untuk cerita IG, WhatsApp, dan lainnya" di halaman detail kata (`dictShareCard`, `dictShareCardSubtitle`, `word_detail_page.dart:1733`) membuka lembar bagikan (`share_sheet.dart`): bagian "Latar" ("Tanpa latar", "Explorer", "Galeri", "Kamera"), "Makna", "Rasio", "Font", "Editor", lalu tombol "Simpan" (toast "Tersimpan di galeri") dan "Bagikan" (lembar bagikan sistem). Tidak wajib masuk.

**Sudut cerita (satu sudut per episode):**
- A. **Satu kata Sambas sehari untuk statusmu (dipilih):** status foto kopi diganti kartu kata; Kata hari ini sebagai sumber, Bookmark sebagai koleksi, Bagikan kartu sebagai puncak.
- B. Sudut "belajar tanpa buku, lima detik sehari": lebih umum, kurang punya puncak visual.
- C. Sudut "kata yang sama untuk semua orang, jadi bahan obrolan grup": dipakai sebagai satu kalimat fakta, bukan sudut utama.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ARMAN:` = lawan bicara dominan (busurnya: status sepi, penasaran, lalu menantang penonton). Murid lain menyela: `SANTRI:` (Kata hari ini vs Tujuman), `BAIM:` (belum masuk akun, foto kopi). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ARMAN: Ketua, status WhatsApp-ku isinya foto kopi terus.
Pantas yang lihat cuma tiga orang!
PENONTON: (tertawa)

Muridku sekalian, ganti statusmu dengan satu kata Sambas setiap hari.
Buka Kamus, kartu bergambar paling atas itulah kata hari ini.
Katanya berganti setiap hari, dan sama untuk semua orang.
SANTRI: Sama kayak Tujuman, Ketua?
Beda, kata Tujuman kamu tebak, yang ini langsung kelihatan.

Ketuk kartunya, halaman kata terbuka dengan artinya.
Suka katanya? Ketuk ikon bookmark untuk menyimpan.
Semua kata simpananmu terkumpul di Profil, menu Bookmark.
BAIM: Kalau belum masuk akun, Ketua?
Masuk dulu, baru kata bisa disimpan.

ARMAN: Terus statusku gimana, Ketua?
JOPE BE!
PENONTON: Wooow!
Di halaman kata, ketuk Bagikan kartu.
Pilih latar dari galeri atau kamera, atur font dan rasionya.
Simpan ke galeri, atau bagikan langsung ke cerita IG dan WhatsApp.

Satu kata sehari, setahun ratusan kata Sambas nempel di kepala.
BETUL APA BETUL?
PENONTON: BETULLL!

BAIM: Foto kopinya masih boleh, Ketua?
Boleh, jadikan latar kartunya!
Kopinya tetap tampil, penontonmu ikut belajar.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Mulai satu kata sehari bersama SambasKu.
ARMAN: Kata Sambas apa yang pertama mau kamu pasang di status? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 21), atau lewat VoiceStudio (`/start-voicestudio episode 26`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19, 22, 24, dan 25). **Santri** = polos, sopan (suara yang sama dengan 17 dan 23). **Baim** = jenaka (suara yang sama dengan 18 dan 24). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah JOPE BE dan KEPROK cukup baris kosong. Ucapan: "JOPE BE" (jo-pe be), "bookmark" (buk-mark), "SambasKu" (sam-bas-ku).

```
Arman: [sighing] Ketua, status WhatsApp-ku isinya FOTO KOPI terus.
Mamaguf: [teasing] Pantas yang lihat cuma TIGA orang!

Mamaguf: [warmly] Muridku sekalian, ganti statusmu dengan SATU KATA SAMBAS setiap hari.
Mamaguf: [teaching] Buka Kamus, kartu bergambar paling atas itulah KATA HARI INI.
Mamaguf: [cheerful] Katanya berganti SETIAP HARI, dan sama untuk SEMUA orang.
Santri: [curious] Sama kayak Tujuman, Ketua?
Mamaguf: [playfully] BEDA, kata Tujuman kamu tebak, yang ini langsung kelihatan.

Mamaguf: [teaching] Ketuk kartunya, halaman kata terbuka dengan artinya.
Mamaguf: [cheerful] Suka katanya? Ketuk ikon BOOKMARK untuk menyimpan.
Mamaguf: [reassuring] Semua kata simpananmu terkumpul di Profil, menu Bookmark.
Baim: [curious] Kalau BELUM masuk akun, Ketua?
Mamaguf: [calm] Masuk dulu, baru kata bisa disimpan.

Arman: [impatient] Terus STATUSKU gimana, Ketua?
Mamaguf: [shouting] JOPE BE!

Mamaguf: [excited] Di halaman kata, ketuk BAGIKAN KARTU.
Mamaguf: [energetic] Pilih latar dari GALERI atau KAMERA, atur font dan rasionya.
Mamaguf: [excited] Simpan ke galeri, atau bagikan langsung ke cerita IG dan WHATSAPP.

Mamaguf: [energetic] Satu kata sehari, setahun RATUSAN kata Sambas nempel di kepala.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Baim: [hopeful] Foto KOPINYA masih boleh, Ketua?
Mamaguf: [laughing] BOLEH, jadikan latar kartunya!
Mamaguf: [cheerful] Kopinya tetap tampil, PENONTONMU ikut belajar.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Mulai SATU KATA SEHARI bersama SambasKu.
Arman: [playfully] Kata Sambas apa yang PERTAMA mau kamu pasang di status? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "Pantas yang lihat cuma tiga orang!" (punchline hook).
- `crowd_wow` setelah JOPE BE (kartu kata dengan latar fotomu sendiri).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (laugh babak 1, wow babak 4, BETUL babak 5, KEPROK babak 7). Lelucon foto kopi di babak 6 cukup `boing` tanpa keramaian, supaya tidak menempel ke KEPROK.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Arman** = `orang_4`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Santri** = `orang_2`, **Baim** = `orang_1`.

1. **Arman** -> `orang_4`

```
Ketua, status WhatsApp-ku isinya foto kopi terus.
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Pantas yang lihat cuma tiga orang!

Muridku sekalian, ganti statusmu dengan satu kata sambas setiap hari.
Buka Kamus, kartu bergambar paling atas itulah kata hari ini.
Katanya berganti setiap hari, dan sama untuk semua orang.
```

3. **Santri** -> `orang_2`

```
Sama kayak Tujuman, Ketua?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Beda, kata Tujuman kamu tebak, yang ini langsung kelihatan.

Ketuk kartunya, halaman kata terbuka dengan artinya.
Suka katanya? Ketuk ikon bookmark untuk menyimpan.
Semua kata simpananmu terkumpul di Profil, menu Bookmark.
```

5. **Baim** -> `orang_1`

```
Kalau belum masuk akun, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Masuk dulu, baru kata bisa disimpan.
```

7. **Arman** -> `orang_4`

```
Terus statusku gimana, Ketua?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Jope BE!

Di halaman kata, ketuk bagikan kartu.
Pilih latar dari galeri atau kamera, atur font dan rasionya.
Simpan ke galeri, atau bagikan langsung ke cerita IG dan whatsapp.

Satu kata sehari, setahun ratusan kata Sambas nempel di kepala.
Betul apa betul? ...
```

9. **Baim** -> `orang_1`

```
Foto kopinya masih boleh, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Boleh, jadikan latar kartunya!
Kopinya tetap tampil, penontonmu ikut belajar.

Keprok atuh!

Mulai satu kata sehari bersama SambasKu.
```

11. **Arman** -> `orang_4`

```
Kata Sambas apa yang pertama mau kamu pasang di status? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 25, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: daftar layar dan statusnya di [`requirement.md`](requirement.md); waktunya dipetakan `vidmap.py` setelah rekaman masuk. **Privasi:** halaman detail kata bisa memuat komentar, foto, dan nama kontributor atau verifikator; nama dan foto profil warga diblur (`assets_meta.json` + `privacy.py burn`). Status WhatsApp di video digambar ulang vektor (bukan screenshot WhatsApp sungguhan, bukan logo resmi), mengikuti pelajaran 5.

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = **cangkir kopi Arman**: foto status yang sepi di hook, lalu kembali sebagai latar kartu kata di babak 6 dan CTA.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ARMAN: status WhatsApp foto kopi terus; pantas yang lihat cuma tiga orang! | `L1` poster | `sun` | Frame 0 bergerak: ponsel generik dengan status bergaya pesan singkat (digambar ulang) berisi cangkir kopi beruap, lalu kopi lagi, lalu kopi lagi (tiga status bergeser cepat); ikon mata dengan angka "3" berdenyut di "tiga orang"; Duo Arman `sad` + gelembung; `kwords` "FOTO KOPI TERUS?" ("KOPI" kuning) | (awal) | `whoosh`, `pop` x3, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, ganti statusmu dengan satu kata Sambas; buka Kamus, kartu paling atas = kata hari ini | `L6` UI zoom, `PIP` | `navy` | Rekaman beranda Kamus; jari telunjuk menunjuk kartu Kata hari ini (ikon matahari, lemma, chip tanggal); loupe ke lemma | `match` (cangkir kopi berputar jadi ikon matahari di kartu) | `pop`, `tick` |
| 3 | Katanya berganti setiap hari, sama untuk semua orang | `L1` | `teal` | Kalender kecil membalik halaman, di tiap halaman kartu kata berganti (lemma digambar dari kata hari itu, `curl /api/v1/words/today`); tiga ponsel kecil di bawah menampilkan kartu yang sama bersamaan | `whip` | `flip` beruntun |
| 4 | SANTRI: sama kayak Tujuman?; beda, Tujuman ditebak, ini langsung kelihatan | `L4` split | `plum` | Kiri: Santri `think` + gelembung; kanan: dua kartu berdampingan, kiri petak Tujuman berisi tanda tanya (digambar ulang dari aset 17), kanan kartu Kata hari ini terbuka; centang di kanan | `stack` | `blip`, `pop` |
| 5 | Ketuk kartu, halaman kata terbuka; ketuk ikon bookmark; terkumpul di Profil, menu Bookmark | `L6` UI zoom | `navy` | Rekaman: ketuk kartu, halaman detail kata, jari mengetuk ikon bookmark (ikon terisi + kilat kecil), lalu rekaman Profil > "Bookmark" dengan daftar kata tersimpan | `iris` | `tap`, `pop`, `tick` |
| 6 | BAIM: kalau belum masuk akun?; masuk dulu, baru bisa disimpan | `L4` split | `teal` | Kiri: Baim `open` + gelembung; kanan: toast "Masuk dulu untuk menyimpan kata" (rekaman atau gambar ulang teks persis ARB), lalu gembok terbuka | `cut` | `blip`, `lock` |
| 7 | ARMAN: terus statusku gimana?; JOPE BE! | `L5` close-up lalu `L3` | `maroon` | Close-up Arman `impatient` (maks 1,2 dtk) memegang ponsel dengan status kopi, lalu jeda + `bigchip` JOPE BE dengan sparkle | `glitch` | `riser`, `sparkle`, `crowd_wow` |
| 8 | Di halaman kata, ketuk Bagikan kartu; pilih latar galeri atau kamera, atur font dan rasio | `L2` layar penuh | `plum` | Rekaman: baris "Bagikan kartu" / "Buat kartu untuk cerita IG, WhatsApp, dan lainnya" diketuk, lembar bagikan terbuka; chip "Galeri" dan "Kamera" disorot, latar berganti, "Font" dan "Rasio" diubah, kartu ikut berubah | `match` (ponsel Arman membesar jadi layar rekaman) | `tap`, `swish` beruntun |
| 9 | Simpan ke galeri, atau bagikan ke cerita IG dan WhatsApp | `L1` | `teal` | Tombol "Simpan" lalu toast "Tersimpan di galeri"; tombol "Bagikan" melempar kartu ke ponsel status generik (digambar ulang, tanpa logo resmi); ikon mata kini berdenyut naik | `stack` | `tap`, `whoosh` |
| 10 | Satu kata sehari, setahun ratusan kata nempel di kepala | `L1` | `navy` | Kartu kata kecil berjatuhan seperti kalender harian dan menumpuk jadi tumpukan tinggi di samping kepala Arman yang mengangguk; teks "SATU KATA SEHARI" | `sweep` | `pop` beruntun, `sparkle` |
| 11 | BETUL APA BETUL? + BETULLL! | `L3` | `sun` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Arman, Santri, Baim) | `whip` | `sparkle`, `crowd_betul` |
| 12 | BAIM: foto kopinya masih boleh?; boleh, jadikan latar!; kopinya tetap tampil, penontonmu ikut belajar | `L4` split | `maroon` | Kiri: Baim `hopeful` lalu `laugh`; kanan: foto kopi dari hook meluncur masuk jadi latar kartu kata (lemma kata hari ini di atasnya) | `match` (cangkir kopi dari hook) | `blip`, `boing`, `pop` |
| 13 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: mulai satu kata sehari; ARMAN: kata apa yang pertama dipasang di status? | `L1` | `teal` | Ponsel status generik kini berisi kartu kata berlatar kopi, ikon mata ramai; kartu komentar "Kata pertama di statusmu?" dengan kursor berkedip (loop ke hook) | `stack` | `swell` |

Transisi berurutan: (awal), match, whip, stack, iris, cut, glitch, match, stack, sweep, whip, match, cut, stack. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (kopi jadi ikon matahari, ponsel Arman jadi layar rekaman, foto kopi jadi latar kartu); `sweep` 1, `glitch` 1. JOPE BE (beat 7), BETUL (beat 11), KEPROK (beat 13): BETUL dan KEPROK berjarak satu babak isi (beat 12, tiga kalimat).

**Cek audit komposisi rencana:** tata letak L1, L6, L1, L4, L6, L4, L5/L3, L2, L1, L1, L3, L4, L3, L1 (L1 5 dari 14, tidak ada kode sama lebih dari 2 berturut-turut); presenter keluar penuh di beat 5 dan 8; latar 5 keluarga (sun 3, navy 3, teal 4, plum 2, maroon 2; terbanyak 29 persen).

**Momen lucu (minimal 3, tersebar):** status kopi yang dilihat tiga orang (beat 1), Santri mengira sama dengan Tujuman (beat 4), Arman menagih "terus statusku gimana?" (beat 7), foto kopi jadi latar kartu (beat 12), penutup kata pertama di status (beat 14).

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Kartu bergambar paling atas di beranda Kamus = kata hari ini | `home_search_page.dart:270` (`WordOfDayCard` sliver pertama umpan beranda, sebelum `PinnedHomeBanner` dan `HotTopicsCard`); `word_of_day_card.dart` (gambar latar, ikon matahari, lemma, terjemahan, definisi, chip tanggal) |
| Berganti setiap hari, sama untuk semua orang | `api/src/modules/word/application/use-cases/get-word-of-day.use-case.ts`: deterministik per tanggal WIB, "satu tanggal untuk semua user Indonesia"; ARB `dictWordOfDayRotates` "Ditampilkan hari ini, berganti setiap hari"; `curl -s https://api.sambasku.com/api/v1/words/today` (2026-12-23): "Awam" |
| Tujuman ditebak, kata hari ini langsung kelihatan | Tujuman: `videos/17_tujuman/narasi.md` (kata harian beda tiap pemain, ditebak dengan 6 nyawa); kartu Kata hari ini menampilkan lemma dan artinya langsung |
| Ketuk kartu, halaman kata terbuka dengan artinya | `word_of_day_card.dart:117` (`onTap` push `DictionaryRouter.detail`) |
| Ketuk ikon bookmark untuk menyimpan | `word_detail_page.dart:1347` (`BookmarkButton`); ARB `bookmarkAdd` "Simpan kata ke bookmark" |
| Terkumpul di Profil, menu Bookmark | `profile_page.dart:130` (`profileBookmarks` "Bookmark", rute `/bookmarks`); `bookmark_page.dart` (`bookmarkTitle` "Bookmark") |
| Masuk dulu, baru kata bisa disimpan | `word_detail_page.dart` (`_toggle`: belum masuk = toast `dictLoginToSave` "Masuk dulu untuk menyimpan kata" lalu `/login`); `bookmarkLoginRequired` "Masuk dulu untuk melihat kata tersimpan" |
| Ketuk Bagikan kartu | ARB `dictShareCard` "Bagikan kartu", `dictShareCardSubtitle` "Buat kartu untuk cerita IG, WhatsApp, dan lainnya" (`word_detail_page.dart:1733`, `openWordShareSheet`) |
| Latar dari galeri atau kamera, atur font dan rasio | `share_sheet.dart`: `shareSectionBackdrop` "Latar" dengan `shareChipGallery` "Galeri", `shareChipCamera` "Kamera" (juga "Tanpa latar", "Explorer"); `shareSectionFont` "Font"; `shareSectionRatio` "Rasio" |
| Simpan ke galeri, atau bagikan | `share_sheet.dart:1560` `shareSave` "Simpan" (toast `shareSavedToGallery` "Tersimpan di galeri"), `:1572` `shareShare` "Bagikan" (lembar bagikan sistem) |
| Setahun ratusan kata | hitungan sederhana: satu kata per hari = 365 kata per tahun (kata harian dipilih dari kata yang sudah terbit) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Fitur dipilih sendiri (mode mandiri):** Kata hari ini + Bookmark + Bagikan kartu, satu jalur dari beranda Kamus. Kandidat lain dicatat di Brainstorming.
- **"Cuma tiga orang" dan foto kopi Arman** adalah lelucon karangan untuk hook, bukan klaim data. Status WhatsApp digambar ulang generik tanpa logo resmi; nama WhatsApp dan IG hanya diucapkan karena memang tertulis di aplikasi ("Buat kartu untuk cerita IG, WhatsApp, dan lainnya").
- **Kata yang tampil di kartu** mengikuti hari rekaman Tuan (kata hari ini berganti tiap tanggal WIB). Visual beat 3 dan 12 memakai kata dari rekaman itu, bukan kata karangan.
- **"Explorer" di lembar bagikan** tidak disebut (anggaran kata); kalau Tuan ingin, ganti "galeri atau kamera" dengan "galeri, kamera, atau Explorer".
- **Seruan `JOPE BE!`** dipakai untuk info paling menarik (kartu kata dengan latar fotomu sendiri); 25 memakai YAK BAYAK, 24 JAH GAJAH.
- **Suara ElevenLabs:** empat suara (Mamaguf, Arman, Santri, Baim). Arman sama dengan 19, 22, 24, 25; Santri sama dengan 17 dan 23; Baim sama dengan 18 dan 24. Kolom ElevenLabs di tabel "Suara karakter" `skill/karakter.md` masih kosong untuk ketiganya.
- **Suara VoiceStudio (person target):** Gufron `gufron`, Arman `orang_4`, Santri `orang_2`, Baim `orang_1`; tidak ada profil yang dipakai dua karakter (Enggar tidak tampil), jadi frontmatter `voicestudio:` tidak perlu. `orang_1` dan `gufron` kadang membocorkan kata dari rekaman referensinya di awal klip (uji 2026-12-23): dengarkan baris Baim dan baris Gufron, ulangi dengan `vs_generate.py 26 --only N` kalau perlu. Generate: `/start-voicestudio episode 26`, perkirakan `--speed 1.1` supaya di bawah 90 dtk.
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Backsound:** `sambas_teladan.mp3` (giliran; 24 betantang_mate, 25 kapal_belon).

## Pola yang dipakai
- Hook = kebiasaan kecil yang akrab dan agak memalukan (status foto kopi yang sepi), punchline dari Gufron ("cuma tiga orang"); jawabannya (kartu kata Sambas untuk status) ditahan sampai seruan; foto kopi kembali sebagai latar kartu (babak 6) dan di CTA (loop ke hook).
- Tiga fitur kecil dijahit jadi satu jalur pengguna (lihat, simpan, bagikan), bukan tur fitur; satu sudut: status harianmu.
- Seruan info paling menarik **`JOPE BE!`** dipicu pertanyaan lawan bicara ("Terus statusku gimana?"), dengan `crowd_wow`; urutan JOPE BE babak 4, BETUL babak 5, KEPROK babak 7.
- Fakta pembeda ditaruh di mulut murid (Santri: "Sama kayak Tujuman?"), menyambung ke episode 17.


## Produksi v1 (24 Desember 2026)

Hasil lokal ada di `work/`. Versi dengan caption bernama `SambasKu Kata Hari Ini v1 captions.mp4`, versi tanpa caption `SambasKu Kata Hari Ini v1.mp4` dan sampulnya [SambasKu Kata Hari Ini v1 cover.jpg](work/SambasKu%20Kata%20Hari%20Ini%20v1%20cover.jpg).

- Audio ElevenLabs dari Tuan, satu take 78 detik. Pemeriksaan jeda tidak menemukan bagian yang perlu dipangkas. Jeda 59,68-61,51 detik dipakai untuk respons penonton. Whisper menggabungkan JOPE BE sehingga batas kedua kata di `work/asr.json` dibagi pada 43,04 detik. Transkrip asli tetap di `work/asr_whisper.json`.
- Lima screenshot dari Tuan menampilkan Semari, artinya kemarin. Wajah dan nama akun pada beranda serta nama verifikator di halaman kata diblur sebelum masuk koleksi. Dua deteksi tambahan di beranda adalah maskot dan ikon menu.
- Layar Aksi dibuka lewat titik tiga. Di akhir alur berbagi, pilih Bagikan ke aplikasi lain. Petunjuk Profil > Bookmark, gembok dan status kopi Arman dibuat sebagai ilustrasi. Lihat [daftar bahan](requirement.md).
- Musik dari koleksi lokal. Untuk caption postingan, cantumkan kredit Karaoke Lagu Sambas "Sambas Teladan" by Indra Syahnilam, DC Karaoke. Efek menggunakan WAV lokal dari `asset_library/sfx/` dan rekaman kerumunan di `samples/`. Cue whip dan paper memakai whoosh.wav.

### Waktu dialog

| Detik | Pemeran | Kalimat |
|---|---|---|
| 0.00-4.41 | Arman | Ketua, status WhatsApp-ku isinya foto kopi terus. |
| 4.71-6.95 | Gufron | Pantas yang lihat cuma tiga orang! |
| 7.22-11.63 | Gufron | Muridku sekalian, ganti statusmu dengan satu kata Sambas setiap hari. |
| 11.87-15.71 | Gufron | Buka Kamus, kartu bergambar paling atas itulah kata hari ini. |
| 15.97-19.20 | Gufron | Katanya berganti setiap hari, dan sama untuk semua orang. |
| 19.46-20.85 | Santri | Sama kayak Tujuman, Ketua? |
| 21.10-25.49 | Gufron | Beda, kata Tujuman kamu tebak, yang ini langsung kelihatan. |
| 25.73-28.85 | Gufron | Ketuk kartunya, halaman kata terbuka dengan artinya. |
| 29.09-32.28 | Gufron | Suka katanya? Ketuk ikon bookmark untuk menyimpan. |
| 32.28-35.87 | Gufron | Semua kata simpananmu terkumpul di Profil, menu Bookmark. |
| 36.17-37.78 | Baim | Kalau belum masuk akun, Ketua? |
| 37.78-40.65 | Gufron | Masuk dulu, baru kata bisa disimpan. |
| 40.65-42.37 | Arman | Terus statusku gimana, Ketua? |
| 42.65-43.44 | Gufron | JOPE BE! |
| 43.44-46.13 | Gufron | Di halaman kata, ketuk Bagikan kartu. |
| 46.36-50.27 | Gufron | Pilih latar dari galeri atau kamera, atur font dan rasionya. |
| 50.27-54.02 | Gufron | Simpan ke galeri, atau bagikan langsung ke cerita IG dan WhatsApp. |
| 54.30-58.33 | Gufron | Satu kata sehari, setahun ratusan kata Sambas nempel di kepala. |
| 58.57-59.68 | Gufron | BETUL APA BETUL? |
| 61.51-63.82 | Baim | Foto kopinya masih boleh, Ketua? |
| 63.82-66.90 | Gufron | Boleh, jadikan latar kartunya! |
| 66.90-70.06 | Gufron | Kopinya tetap tampil, penontonmu ikut belajar. |
| 70.06-71.11 | Gufron | KEPROK ATUH! |
| 71.33-73.76 | Gufron | Mulai satu kata sehari bersama SambasKu. |
| 73.76-78.00 | Arman | Kata Sambas apa yang pertama mau kamu pasang di status? Tulis di komentar! |

### Pemeriksaan v1

Naskah 170 kata PASS. Semua kata cocok dengan transkrip setelah pemisahan JOPE BE. Pemeriksaan wajah dan sapuan penanda lulus. Audit komposisi MP4 lulus dengan median isi 39%. QA versi tanpa caption dan versi karaoke lulus pada 1080x1920, 30 fps, 78 detik, -14,0 LUFS dan puncak -1,3 dBTP. Video memakai 47 cue suara.

## Retro produksi (24 Desember 2026)

| Temuan | Tindakan | File |
|---|---|---|
| Balon dialog Arman dan Baim serta label contoh masuk pita caption. | Audit tata letak menangkapnya. Naikkan balon ke y 1130 dan label ke y 1101. | `work/scripts/render_video.py` |
| Titik tengah kartu Semari berada pada maskot. | OCR membaca tanggal pada kartu. Ketuk bagian tanggal dan bingkai kartu utuh saat perkenalan. | `work/scripts/render_video.py` |
| Kotak gabungan Font dan Rasio melewati tulisan Editor. Audit MP4 mengukur isi adegan 11 sebesar 19%. | Sorot masing-masing baris saat disebut, tampilkan lebar editor penuh dan pakai latar terang. Audit akhir adegan 11 mencapai 84%. | `work/scripts/render_video.py`, `skill/visual.md` |
| Ilustrasi kopi dari pembuka kembali dengan terjemahan Semari. | Tandai sebagai contoh status Arman. Cek antrean helper, tidak ada helper lokal episode lama yang perlu dipindahkan. | `work/scripts/render_video.py` |
