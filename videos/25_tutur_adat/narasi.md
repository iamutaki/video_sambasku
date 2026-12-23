---
episode: 25_tutur_adat
judul: "Petuah nenek cuma tinggal di ingatan?"
fitur: Tutur Adat (chip di beranda Kamus): catatan adat, peribahasa, dan idiom Melayu Sambas; kategori Serapah, Pantan, Punji, Syair (dan Lainnya); catatan adat di produksi masih kosong dan peribahasa terverifikasi baru segelintir, diakui jujur; ajakan menulis lewat "Tambah Tuturan" (Judul, Kategori, Isi), usul peribahasa dan idiom lengkap dengan "Makna", usulan ditinjau dulu, status di "Usulan Tutur Adat Saya"; chip "Pantang Larang" dan "Pepatah" masih "Soon"
tanggal: 2026-12-23
durasi_detik: (belum, perkiraan 84 sampai 90 dengan VoiceStudio di speed 1.1)
jumlah_kata: 167
tempo_kata_per_detik: 1.8 (perkiraan VoiceStudio, acuan 19)
audio: (belum)
video: (belum)
backsound: kapal_belon.mp3 (bergilir: 22 kapal_belon, 23 sambas_teladan, 24 betantang_mate)
presenter: gufron
lawan: enggar
pemeran: gufron (presenter), enggar (lawan bicara dominan: bangga neneknya hafal puluhan petuah adat, ternyata semuanya hanya "di kepala nenek", minder karena merasa tidak pandai menulis, menutup dengan pertanyaan komentar), napi (bertanya arti Punji), arman (mengira Pantang Larang yang belum dibuka berarti bebas larangan); tiga suara murid + Mamaguf
status: draf
---

# Petuah nenek cuma tinggal di ingatan?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur yang pintunya ada di beranda Kamus tapi belum pernah dibahas: **Tutur Adat**. Drama episode = Enggar bangga neneknya hafal puluhan petuah adat, lalu ketahuan semuanya hanya tersimpan "di kepala nenek"; dibalik dengan `INAMA SYUDUDU!` setelah keberatan "Tapi aku nggak pandai menulis": tulis saja seperti nenek mengucapkannya. Sudutnya jujur: catatan adatnya masih kosong, jadi episode ini ajakan mengisi (pola 12, 13, 19).

Seruan titik balik memakai `INAMA SYUDUDU!` sesuai tabel seruan (penyangkalan setelah TAPI), bergiliran dengan 22 MAQOLI INA, 23 INAMA SYUDUDU, 24 ASKOLI MAKOLI INA INA NYA. `MUS ALAS KAKI` dan `WA IYA KALI` belum dipakai karena nuansanya masih menunggu penjelasan Tuan.

## Brainstorming (bahan, tidak dibacakan)

**Kandidat episode 25 (riset 2026-12-23, metode episode 19):**
- Kandidat dari Brainstorming 24: (a) Sorotan hari ini, (b) Kata hari ini + Bookmark, (c) Bekesah, (d) Tutur Adat, (e) Voice room di Chat.
- Sorotan hari ini: dua tabnya sudah dibahas (Dicari warga di 22, Perlu dicek di 13) dan isinya bergantung data harian. Kata hari ini + Bookmark: tipis (satu kartu dan satu daftar simpan). Bekesah: butuh aturan blur untuk cerita warga. Voice room: status produksi belum pasti.
- **Dipilih: Tutur Adat** karena (1) belum pernah jadi episode, (2) chip-nya tampil di beranda Kamus tanpa flag (`action_chips_row.dart`), (3) isinya budaya Sambas yang paling rawan hilang (tuturan yang hanya diucapkan), (4) datanya masih kosong, jadi cocok dengan sudut jujur + ajakan warga mengisi, bukan pamer angka.
- **Kandidat episode berikutnya:** (a) Kata hari ini + Bookmark digabung ("satu kata sehari, simpan yang kamu suka"), (b) Sorotan hari ini (kartu beranda; butuh rekaman saat kartu terisi), (c) Bekesah (butuh akun dan aturan blur konten warga), (d) Voice room di Chat (cek dulu apakah aktif di produksi), (e) Tutur Adat lanjutan setelah entri pertama tayang (detail entri, tepuk apresiasi, komentar, "Usulkan perbaikan").

**Apa itu Tutur Adat (kode, ARB, dan API, 2026-12-23):**
- Pintu: chip "Tutur Adat" (ikon gulungan) di baris aksi beranda Kamus (`action_chips_row.dart:177`, ARB `tuturAdatChip`), membuka halaman "Tutur Adat" (`tutur_adat_list_page.dart`) dengan subjudul "Catatan adat, peribahasa, dan idiom Melayu Sambas." (`tuturAdatHeroSubtitle`), pencarian "Cari tutur adat...", filter "Semua" + kategori.
- Kategori dari API (`GET /api/v1/tutur-adat/categories`): Serapah, Pantan, Punji, Syair, Lainnya. Arti tiap kategori tidak dibacakan (tidak ada di kode, dan tidak boleh dikarang); Napi bertanya, Gufron mengarahkan ke nenek.
- Baris chip hub (`tutur_adat_action_chips.dart`): "Tambah Tuturan" (wajib masuk), "Peribahasa", "Idiom", "Pantang Larang" dan "Pepatah" berlabel "Soon" (ketuk = toast "Segera hadir", `exploreComingSoon`).
- Form "Usulkan Tutur Adat" (`tutur_adat_contribution_page.dart`): "Judul" (contoh "Serapah membuka majlis"), "Kategori", "Tag (pisahkan koma)", "Isi" (editor, tersimpan di draft lokal), tombol "Kirim Usulan".
- Peribahasa dan Idiom: daftar dari kamus (`word_type`, hanya yang terverifikasi), kosong: "Belum ada {type} di sini. Kamu bisa mengusulkan yang pertama."; form "Usulkan {type}" dengan kolom "Makna"; setelah kirim: "Usulan terkirim. Menunggu tinjauan."
- Status usulan di "Usulan Tutur Adat Saya": Menunggu, Disetujui, Ditolak, Perlu revisi. Usulan Tutur Adat ditinjau lewat rute admin (`/api/v1/admin/tutur-adat`, `ReviewTuturAdatContributionUseCase`).
- Detail entri punya tepuk apresiasi (clap), Komentar, dan "Usulkan perbaikan"; tidak dibahas karena belum ada entri yang tayang.
- Fitur baru: halaman Peribahasa/Idiom masuk 2026-12-06 (`4bc390df`), ikon chip beranda 2026-12-15 (`fb63f664`), versi aplikasi di repo 1.3.1+96.

**Sudut cerita (satu sudut per episode):**
- A. **Petuah nenek jangan cuma di ingatan, ayo tulis (dipilih):** akui kosong, ajak warga menulis tuturan, peribahasa, dan idiom.
- B. Sudut "kenali kategori adat" (Serapah, Pantan, Punji, Syair): butuh penjelasan arti dari Tuan atau penutur; kandidat episode setelah ada entri.
- C. Sudut Peribahasa dan Idiom sebagai kuis ("tebak artinya"): data idiom lumayan, peribahasa baru lima; kandidat kalau datanya sudah bertambah.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ENGGAR:` = lawan bicara dominan (busurnya: bangga, ketahuan, minder, lalu menantang penonton). Murid lain menyela: `NAPI:` (arti Punji), `ARMAN:` (Pantang Larang belum dibuka). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ENGGAR: Ketua, nenekku hafal puluhan petuah adat Sambas!
Wah, ditulis di mana, Enggar?
ENGGAR: Di kepala nenek, Ketua.
PENONTON: (tertawa)

Muridku sekalian, petuah begitu jangan cuma tinggal di ingatan.
Di beranda Kamus, ketuk Tutur Adat.
Isinya catatan adat, peribahasa, dan idiom Melayu Sambas.
Kategorinya ada Serapah, Pantan, Punji, sampai Syair.
NAPI: Punji itu apa, Ketua?
Tanya nenekmu, lalu tulis di sini!

Jujur saja, catatan adatnya masih kosong.
Peribahasa terverifikasi juga baru segelintir.
ENGGAR: Tapi aku nggak pandai menulis, Ketua.
INAMA SYUDUDU!
PENONTON: Ooooh!
Ketuk Tambah Tuturan, isi judul, kategori, dan isinya.
Tulis saja seperti nenek mengucapkannya.
Peribahasa dan idiom juga bisa diusulkan, lengkap maknanya.

Setiap usulan ditinjau dulu sebelum tayang.
Pantau statusnya di Usulan Tutur Adat Saya.
Petuah yang kamu tulis hari ini bisa dibaca cucu kita nanti.
BETUL APA BETUL?
PENONTON: BETULLL!

ARMAN: Pantang Larang belum dibuka, berarti bebas larangan dong, Ketua?
Larangannya tetap ada, halamannya yang belum!
Sambil menunggu, isi yang sudah terbuka dulu.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Tulis petuah nenekmu di Tutur Adat bersama SambasKu.
ENGGAR: Nenek atau kakek, siapa yang paling rajin kasih petuah? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 21), atau lewat VoiceStudio (`/start-voicestudio episode 25`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Enggar** = kalem dan sopan, sedikit cemas lalu lega (suara yang sama dengan 16, 22, dan 24). **Napi** = semangat (suara yang sama dengan 20 dan 23). **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19, 22, dan 24). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA dan KEPROK cukup baris kosong. Ucapan: "INAMA SYUDUDU" (i-na-ma syu-du-du), "Punji" (pun-ji), "Pantan" (pan-tan), "SambasKu" (sam-bas-ku).

```
Enggar: [proud] Ketua, nenekku hafal PULUHAN petuah adat Sambas!
Mamaguf: [curious] Wah, ditulis di mana, Enggar?
Enggar: [sheepish] Di KEPALA nenek, Ketua.

Mamaguf: [warmly] Muridku sekalian, petuah begitu jangan cuma tinggal di INGATAN.
Mamaguf: [teaching] Di beranda Kamus, ketuk TUTUR ADAT.
Mamaguf: [cheerful] Isinya catatan adat, PERIBAHASA, dan IDIOM Melayu Sambas.
Mamaguf: [teaching] Kategorinya ada Serapah, Pantan, Punji, sampai Syair.
Napi: [curious] Punji itu apa, Ketua?
Mamaguf: [playfully] Tanya NENEKMU, lalu tulis di sini!

Mamaguf: [honest] Jujur saja, catatan adatnya masih KOSONG.
Mamaguf: [calm] Peribahasa terverifikasi juga baru SEGELINTIR.
Enggar: [worried] Tapi aku nggak pandai MENULIS, Ketua.
Mamaguf: [shouting] INAMA SYUDUDU!

Mamaguf: [energetic] Ketuk TAMBAH TUTURAN, isi judul, kategori, dan isinya.
Mamaguf: [warmly] Tulis saja SEPERTI NENEK mengucapkannya.
Mamaguf: [cheerful] Peribahasa dan idiom juga bisa diusulkan, lengkap MAKNANYA.

Mamaguf: [reassuring] Setiap usulan DITINJAU dulu sebelum tayang.
Mamaguf: [teaching] Pantau statusnya di Usulan Tutur Adat Saya.
Mamaguf: [energetic] Petuah yang kamu tulis HARI INI bisa dibaca CUCU kita nanti.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Arman: [cheeky] Pantang Larang belum dibuka, berarti BEBAS LARANGAN dong, Ketua?
Mamaguf: [laughing] Larangannya TETAP ADA, halamannya yang belum!
Mamaguf: [cheerful] Sambil menunggu, isi yang sudah terbuka dulu.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Tulis petuah nenekmu di TUTUR ADAT bersama SambasKu.
Enggar: [playfully] NENEK atau KAKEK, siapa yang paling rajin kasih petuah? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "Di kepala nenek, Ketua." (punchline hook).
- `crowd_ooh` setelah INAMA SYUDUDU (titik balik: cukup tulis seperti nenek mengucapkannya).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (laugh babak 1, ooh babak 3, BETUL babak 4, KEPROK babak 6). Lelucon Arman di babak 5 cukup `boing` tanpa keramaian, supaya tidak menempel ke KEPROK.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Enggar** = `orang_2`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Napi** = `orang_3`, **Arman** = `orang_4`.

1. **Enggar** -> `orang_2`

```
Ketua, nenekku hafal puluhan petuah adat Sambas!
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Wah, ditulis di mana, Enggar?
```

3. **Enggar** -> `orang_2`

```
Di kepala nenek, Ketua.
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, petuah begitu jangan cuma tinggal di ingatan.
Di beranda Kamus, ketuk tutur adat.
Isinya catatan adat, peribahasa, dan idiom Melayu Sambas.
Kategorinya ada Serapah, Pantan, Punji, sampai Syair.
```

5. **Napi** -> `orang_3`

```
Punji itu apa, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tanya nenekmu, lalu tulis di sini!

Jujur saja, catatan adatnya masih kosong.
Peribahasa terverifikasi juga baru segelintir.
```

7. **Enggar** -> `orang_2`

```
Tapi aku nggak pandai menulis, Ketua.
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Inama syududu!

Ketuk tambah tuturan, isi judul, kategori, dan isinya.
Tulis saja seperti nenek mengucapkannya.
Peribahasa dan idiom juga bisa diusulkan, lengkap maknanya.

Setiap usulan ditinjau dulu sebelum tayang.
Pantau statusnya di Usulan Tutur Adat Saya.
Petuah yang kamu tulis hari ini bisa dibaca cucu kita nanti.
Betul apa betul? ...
```

9. **Arman** -> `orang_4`

```
Pantang Larang belum dibuka, berarti bebas larangan dong, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Larangannya tetap ada, halamannya yang belum!
Sambil menunggu, isi yang sudah terbuka dulu.

Keprok atuh!

Tulis petuah nenekmu di tutur adat bersama SambasKu.
```

11. **Enggar** -> `orang_2`

```
Nenek atau kakek, siapa yang paling rajin kasih petuah? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 24, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: daftar layar dan statusnya di [`requirement.md`](requirement.md); waktunya dipetakan `vidmap.py` setelah rekaman masuk. **Privasi:** daftar Tutur Adat masih kosong, jadi hampir tidak ada data warga; kalau saat direkam sudah ada entri atau usulan orang lain, nama dan foto profil penulisnya diblur (`assets_meta.json` + `privacy.py burn`).

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = **gulungan petuah** (sama dengan ikon chip Tutur Adat): muncul di gelembung pikiran Enggar, kosong di babak jujur, terisi baris tulisan di CTA. Tulisan di gulungan berupa garis coretan, bukan kalimat Sambas sungguhan.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ENGGAR: nenekku hafal puluhan petuah!; ditulis di mana?; ENGGAR: di kepala nenek | `L1` poster | `sun` | Frame 0 bergerak: gelembung pikiran raksasa berisi puluhan gulungan kecil yang berputar masuk; `kwords` "DITULIS DI MANA?" ("DI MANA" kuning); Duo Enggar `proud` lalu `sheepish` + gelembung; di "kepala nenek" gulungan-gulungan menumpuk sampai gelembung pikiran menggembung | (awal) | `whoosh`, `pop` beruntun, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, jangan cuma di ingatan; di beranda Kamus ketuk Tutur Adat | `L6` UI zoom, `PIP` | `navy` | Rekaman beranda Kamus, jari telunjuk mengetuk chip "Tutur Adat"; loupe ke ikon gulungan dan labelnya | `match` (satu gulungan dari gelembung jadi ikon chip) | `tap`, `pop` |
| 3 | Isinya catatan adat, peribahasa, idiom; kategori Serapah, Pantan, Punji, Syair | `L2` layar penuh | `teal` | Rekaman halaman "Tutur Adat": subjudul "Catatan adat, peribahasa, dan idiom Melayu Sambas." disorot, lalu chip filter kategori disorot bergantian tepat di tiap kata (dari `wt()`) | `whip` | `tick` beruntun |
| 4 | NAPI: Punji itu apa?; tanya nenekmu, lalu tulis di sini! | `L4` split | `plum` | Kiri: Napi `think` + gelembung; kanan: chip "Punji" membesar dengan tanda tanya, lalu ikon telinga (dengar dari nenek) bergeser jadi ikon pensil | `stack` | `blip`, `pop` |
| 5 | Jujur, catatan adat masih kosong; peribahasa baru segelintir | `L1` | `navy` | Rekaman daftar kosong "Belum ada entri" / "Kamu bisa mengusulkan yang pertama." dengan loupe; gulungan hero terbuka dan kosong, debu tipis berhembus; sekilas daftar Peribahasa yang pendek. Tanpa angka besar | `iris` | `whoosh` pelan |
| 6 | ENGGAR: tapi aku nggak pandai menulis; INAMA SYUDUDU! | `L5` close-up lalu `L3` | `maroon` | Close-up Enggar `worried` (maks 1,2 dtk) memegang pensil yang gemetar, lalu jeda + `bigchip` INAMA SYUDUDU | `cut` | `chime`, `crowd_ooh` |
| 7 | Ketuk Tambah Tuturan, judul, kategori, isi; tulis seperti nenek mengucapkannya | `L6` UI zoom | `plum` | Rekaman chip "Tambah Tuturan" lalu form "Usulkan Tutur Adat": "Judul", "Kategori", "Isi" disorot berurutan; gelembung ucapan kecil (suara nenek, ikon saja) berubah jadi baris teks di kolom Isi | `match` (pensil gemetar Enggar jadi kursor di kolom Isi) | `tap`, `type` |
| 8 | Peribahasa dan idiom juga bisa diusulkan, lengkap dengan makna | `L4` split | `teal` | Kiri: chip "Peribahasa" dan "Idiom" bergantian; kanan: rekaman form "Usulkan Peribahasa" dengan kolom "Makna" disorot | `whip` | `pop`, `tap` |
| 9 | Setiap usulan ditinjau dulu; pantau di Usulan Tutur Adat Saya | `L1` | `navy` | Kartu usulan meluncur ke antrean, cap status "Menunggu" berganti "Disetujui" (teks persis ARB); rekaman halaman "Usulan Tutur Adat Saya" | `stack` | `whoosh`, `stamp` |
| 10 | Satu petuah hari ini bisa dibaca cucu nanti | `L1` | `plum` | Kartu "Disetujui" menggulung jadi gulungan hero yang bercahaya, berpindah dari tangan Enggar ke kepala-kepala karakter kita bergantian (Ibnul, Santri, Baim) di sepanjang garis | `match` (kartu Disetujui jadi gulungan) | `sparkle`, `pop` beruntun |
| 11 | BETUL APA BETUL? + BETULLL! | `L3` | `sun` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Enggar, Napi, Arman) | `sweep` | `sparkle`, `crowd_betul` |
| 12 | ARMAN: Pantang Larang belum dibuka, bebas larangan?; larangannya tetap ada, halamannya yang belum!; isi yang sudah terbuka dulu | `L4` split | `maroon` | Kiri: Arman `open` + gelembung, lalu `shock` di jawaban; kanan: rekaman chip "Pantang Larang" dengan label "Soon", ketuk, toast "Segera hadir"; papan larangan vektor tetap tegak, di sampingnya kerucut "segera hadir"; lalu tiga chip yang sudah buka menyala | `glitch` | `blip`, `boing`, `tap` |
| 13 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: tulis petuah nenekmu di Tutur Adat; ENGGAR: nenek atau kakek? | `L1` | `teal` | Gulungan dari hook kembali, kini penuh baris tulisan dan cap "TERTULIS"; kartu komentar dua tombol "NENEK" vs "KAKEK" bergoyang bergantian (loop ke hook) | `stack` | `swell` |

Transisi berurutan: (awal), match, whip, stack, iris, cut, match, whip, stack, match, sweep, glitch, cut, stack. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (gulungan jadi ikon chip, pensil jadi kursor, kartu Disetujui jadi gulungan); `sweep` 1, `glitch` 1. INAMA (beat 6), BETUL (beat 11), KEPROK (beat 13): BETUL dan KEPROK berjarak satu babak isi (beat 12, tiga kalimat).

**Cek audit komposisi rencana:** tata letak L1, L6, L2, L4, L1, L5/L3, L6, L4, L1, L1, L3, L4, L3, L1 (L1 5 dari 14, tidak ada kode sama lebih dari 2 berturut-turut); presenter keluar penuh di beat 3 dan 7; latar 5 keluarga (sun 3, navy 3, teal 3, plum 3, maroon 2; terbanyak 21 persen).

**Momen lucu (minimal 3, tersebar):** "di kepala nenek" (beat 1), "Punji itu apa? Tanya nenekmu!" (beat 4), Arman mengira bebas larangan (beat 12), penutup nenek vs kakek (beat 14). Babak jujur (beat 5) sengaja tenang.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Di beranda Kamus, ketuk Tutur Adat | `mobile/lib/features/dictionary/presentation/widgets/action_chips_row.dart:174` (chip `tuturAdatChip` "Tutur Adat", ikon `scrollText`, push `TuturAdatRouter.list`), tanpa flag |
| Isinya catatan adat, peribahasa, dan idiom Melayu Sambas | ARB `tuturAdatHeroSubtitle` "Catatan adat, peribahasa, dan idiom Melayu Sambas." (`tutur_adat_list_page.dart:162`) |
| Kategori Serapah, Pantan, Punji, Syair | `curl -s https://api.sambasku.com/api/v1/tutur-adat/categories` (2026-12-23): serapah, pantan, punji, syair, lainnya |
| Catatan adatnya masih kosong | `curl -s "https://api.sambasku.com/api/v1/tutur-adat/entries?limit=50"` (2026-12-23): `items: []`. Cek ulang sebelum posting |
| Peribahasa yang terverifikasi baru segelintir | `curl -s "https://api.sambasku.com/api/v1/words?word_type=peribahasa&is_verified=true&limit=5"` (2026-12-23): 5 item, `has_more: false`. Angka hanya di tabel ini, tidak dibacakan |
| Ketuk Tambah Tuturan, isi judul, pilih kategori, tulis isinya | `tutur_adat_action_chips.dart` (chip `tuturAdatChipCatatanBaru` "Tambah\nTuturan", wajib masuk); form `tuturAdatContributeTitle` "Usulkan Tutur Adat": `tuturAdatFieldTitle` "Judul", `tuturAdatFieldCategory` "Kategori", `tuturAdatFieldBody` "Isi", `tuturAdatSubmitButton` "Kirim Usulan"; `tuturAdatFieldRequired` "Judul, kategori, dan isi wajib diisi" |
| Peribahasa dan idiom bisa diusulkan, lengkap dengan makna | Chip "Peribahasa" dan "Idiom" (`wordTypePeribahasa`, `wordTypeIdiom`); `phrase_contribute_page.dart`: `tuturAdatPhraseContributeTitle` "Usulkan {type}", `tuturAdatPhraseMaknaLabel` "Makna" |
| Setiap usulan ditinjau dulu sebelum tayang | `tuturAdatPhraseSubmitSuccess` "Usulan terkirim. Menunggu tinjauan."; status `tuturAdatStatusPending` "Menunggu"; API `register-tutur-adat-routes.ts` (`ReviewTuturAdatContributionUseCase`, rute `/api/v1/admin/tutur-adat`) |
| Status dipantau di Usulan Tutur Adat Saya | ARB `tuturAdatMyContributionsTitle` "Usulan Tutur Adat Saya" (`tutur_adat_my_contributions_page.dart`, dibuka dari header `tutur_adat_list_page.dart:143`); status Menunggu, Disetujui, Ditolak, Perlu revisi |
| Pantang Larang belum dibuka | `tutur_adat_action_chips.dart`: chip `tuturAdatChipPantangLarang` "Pantang\nLarang" (dan "Pepatah") `soon: true`, label `tuturAdatChipSoon` "Soon", ketuk = toast `exploreComingSoon` "Segera hadir" |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Fitur dipilih sendiri (mode mandiri):** Tutur Adat, belum pernah jadi episode. Kandidat lain dicatat di Brainstorming.
- **Pastikan Tutur Adat sudah ada di build yang Tuan pakai:** halamannya baru masuk repo mobile pada 2026-12-06 sampai 2026-12-15 (versi repo 1.3.1+96). Kalau chip "Tutur Adat" belum tampil di aplikasi yang terpasang, rekam dari build uji, atau tunda episode ini sampai rilis.
- **"Masih kosong" adalah fakta hari ini (2026-12-23):** kalau sebelum posting sudah ada catatan adat yang tayang, baris "Jujur saja, catatan adatnya masih kosong." perlu diganti (mis. "masih sedikit sekali"). Agent akan cek ulang `curl` saat produksi.
- **Arti kategori tidak dibacakan:** Serapah, Pantan, Punji, dan Syair hanya disebut namanya; arti Punji sengaja dijawab "Tanya nenekmu" supaya tidak ada arti yang dikarang. Kalau Tuan ingin Gufron menjelaskan satu kategori, beri penjelasannya dan satu kalimat bisa ditambah, dengan memangkas kalimat lain (naskah sudah 167 kata, batas satu take sekitar 170).
- **"Puluhan petuah" nenek Enggar** adalah cerita karangan untuk hook, bukan klaim data. Di layar petuahnya digambar sebagai gulungan berisi coretan, bukan kalimat Sambas sungguhan.
- **Seruan `INAMA SYUDUDU!`** dipakai setelah keberatan "Tapi aku nggak pandai menulis" (penyangkalan setelah TAPI), sesuai tabel seruan; 24 memakai ASKOLI, 23 INAMA, 22 MAQOLI INA.
- **Suara ElevenLabs:** empat suara (Mamaguf, Enggar, Napi, Arman). Enggar sama dengan 16, 22, dan 24; Napi sama dengan 20 dan 23; Arman sama dengan 19, 22, dan 24. Kolom ElevenLabs di tabel "Suara karakter" `skill/karakter.md` masih kosong untuk ketiganya.
- **Suara VoiceStudio (person target):** Gufron `gufron`, Enggar `orang_2`, Napi `orang_3`, Arman `orang_4`; tidak ada profil yang dipakai dua karakter (Santri tidak bersuara), jadi frontmatter `voicestudio:` tidak perlu. `orang_3` dan `gufron` kadang membocorkan kata dari rekaman referensinya di awal klip (uji 2026-12-23): dengarkan baris Napi (9) dan baris Gufron, ulangi dengan `vs_generate.py 25 --only N` kalau perlu. Generate: `/start-voicestudio episode 25`, perkirakan `--speed 1.1` supaya di bawah 90 dtk.
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Backsound:** `kapal_belon.mp3` (giliran; 23 sambas_teladan, 24 betantang_mate).

## Pola yang dipakai
- Hook = kebanggaan keluarga yang lucu dan akrab (nenek hafal puluhan petuah) dengan punchline "di kepala nenek"; jawabannya (tulis di Tutur Adat, seperti nenek mengucapkannya) ditahan sampai seruan; penutup adu pilihan nenek vs kakek menyambung ke hook (gulungan kembali, kini terisi).
- Sudut jujur untuk fitur yang datanya kosong (pola 12, 13, 19): diakui di babak 3 dengan nada tenang, langsung disusul ajakan mengisi; angka hanya di tabel Fakta.
- Seruan titik balik **`INAMA SYUDUDU!`** setelah keberatan lawan bicara ("Tapi aku nggak pandai menulis"), dengan `crowd_ooh`; urutan INAMA babak 3, BETUL babak 4, KEPROK babak 6.
- Arti kategori adat tidak dikarang: pertanyaan murid dibalik jadi ajakan ("Tanya nenekmu, lalu tulis di sini!").
- Empat episode berurutan membentuk alur warga: 22 cari (Dicari warga), 23 periksa (verifikator), 24 tanya (Ruang Diskusi), 25 tulis (Tutur Adat).
