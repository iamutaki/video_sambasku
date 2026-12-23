---
episode: 27_acara
judul: "Ketinggalan festival lagi?"
fitur: Acara (Eksplorasi > Acara, "Festival, pameran, dan kegiatan di Sambas"): kalender acara ("Tampilkan kalender acara"), halaman acara dengan "Berencana hadir" (berubah jadi "Hadir" di hari H) dan jumlah warga yang berencana hadir; isinya masih sedikit diakui jujur; ajakan "Usulkan acara" (siapa pun, bukan cuma panitia): nama, kategori, tanggal mulai wajib, yang lain boleh kosong, poster, link sumber resmi; ditinjau dulu, status di "Usulan acara"; sesudah acara: tambah foto dan komentar
tanggal: 2026-12-23
durasi_detik: (belum, perkiraan 84 sampai 90 dengan VoiceStudio di speed 1.1)
jumlah_kata: 168
tempo_kata_per_detik: 1.8 (perkiraan VoiceStudio, acuan 19)
audio: (belum)
video: (belum)
backsound: betantang_mate.mp3 (bergilir: 24 betantang_mate, 25 kapal_belon, 26 sambas_teladan)
presenter: gufron
lawan: napi
pemeran: gufron (presenter), napi (lawan bicara dominan: ketinggalan festival karena poster tenggelam di grup WhatsApp di bawah stiker selamat pagi, bertanya apakah stiker juga diusulkan, menutup dengan pertanyaan komentar), rino (bertanya kalau mau datang), enggar (merasa bukan panitia); tiga suara murid + Mamaguf
status: draf
---

# Ketinggalan festival lagi?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Ubin Eksplorasi yang belum pernah punya episode sendiri (07 hanya tur sekilas): **Acara**. Drama episode = Napi ketinggalan festival karena posternya tenggelam di grup WhatsApp, di bawah seratus stiker selamat pagi; jawabannya (kalender acara, dan siapa pun boleh mengusulkan acara) dibalik dengan `INAMA SYUDUDU!` setelah keberatan Enggar "Tapi aku bukan panitia".

Seruan titik balik memakai `INAMA SYUDUDU!` sesuai tabel seruan (penyangkalan setelah TAPI), bergiliran dengan 24 ASKOLI MAKOLI INA INA NYA, 25 INAMA SYUDUDU, 26 MAQOLI INA.

## Brainstorming (bahan, tidak dibacakan)

**Peta fitur yang belum punya episode sendiri (2026-12-23):** dibandingkan dengan kolom "Fitur" di `videos/README.md` dan `mobile/lib/features/`: Wisata, Kuliner, Wilayah, **Acara**, Komunitas, Bekesah, Baleho, Hashtag, Sorotan hari ini, Jinye (06 masih draf), notifikasi. Sebutan di naskah lama hanya lewat (tur 07, daftar kandidat).

**Data hidup (`curl https://api.sambasku.com/api/v1/...`, 2026-12-23):**
- `events?limit=50`: 3 acara (kategori Keagamaan, Sosial dan Kemasyarakatan, Budaya dan Tradisi; satu akan datang, dua sudah lewat; `going_count` 0, 2, 2).
- `community/orgs?limit=50`: 1 komunitas; `community/categories`: Seni & Budaya, Bahasa, Pendidikan, UKM, Lainnya.
- `bekesah`: wajib token. `baleho/pricing`: harga per petak per hari (urusan bisnis Tuan, tidak dijadikan episode tanpa izin).

**Dipilih: Acara** karena (1) belum punya episode sendiri, (2) fiturnya paling lengkap di antara kandidat (171 teks ARB `event*`: daftar, kalender, status, detail, presensi, foto, komentar, form usulan, daftar usulan), (3) isinya masih sedikit, jadi cocok dengan sudut jujur + ajakan warga mengisi (pola 11, 12, 19), (4) masalahnya nyata dan lucu: info acara tenggelam di grup.

**Kandidat episode berikutnya:** (a) Komunitas ("Daftarkan komunitasmu", baru satu organisasi; cek form `community/proposals`), (b) Wisata atau Kuliner (ubin Eksplorasi; cek jumlah data dan alur "Tambah Foto"), (c) Sorotan hari ini (butuh rekaman saat kartu terisi), (d) Bekesah (butuh aturan blur cerita warga), (e) Baleho (hanya kalau Tuan mengizinkan membahas harga dan pemasangan iklan).

**Apa itu Acara (kode, ARB, dan API, 2026-12-23):**
- Pintu: ubin "Acara" di tab Eksplorasi (`exploreCategoryAcara`, subjudul "Festival, pameran, dan kegiatan"); halaman "Acara" (`event_list_page.dart`, `eventListTitle`, `eventListSubtitle` "Festival, pameran, dan kegiatan di Sambas"), pencarian "Cari acara", filter "Semua" dan status ("Akan datang", "Berlangsung", "Selesai", "Dibatalkan").
- Kalender: tombol "Tampilkan kalender acara" / "Sembunyikan kalender" (`eventCalendarShow`), tanggal bertanda "Ada acara", ketuk tanggal = lembar "Acara {date}".
- Header halaman: ikon papan klip "Usulan acara" (`EventRouter.proposals`) dan ikon tambah "Usulkan acara" (`EventRouter.contribute`); daftar kosong juga punya tombol "Usulkan acara".
- Detail acara (`event_detail_page.dart`): poster, jadwal, "Alamat", "Penyelenggara", "Sumber resmi", "Wisata terkait"; tile presensi "Berencana hadir" sebelum hari H dan "Hadir" setelah tanggalnya tiba (`eventDateReached()`), jumlah "{count} orang berencana hadir" / "{count} orang hadir", wajib masuk; "Foto" + "Tambah Foto Acara" (wajib masuk); "Komentar".
- Form "Usulkan acara" (`event_contribute_page.dart`): pembuka "Isi nama, kategori, dan tanggal mulai. Yang lain boleh dikosongkan. Usulan ditinjau dulu sebelum tayang." (`eventFormIntro`); kolom "Nama acara", "Kategori", "Deskripsi", "Jadwal", "Lokasi" + peta, "Poster acara" ("Bisa lebih dari satu foto. Gambar pertama jadi sampul."), "Penyelenggara", "Sumber resmi" ("Kalau acaranya ada di Facebook, Instagram, atau website, tempel link-nya di sini."), "Kirim usulan". Boleh tanpa masuk akun (komentar kode baris 36; API `register-explore-routes.ts:431` memakai `optionalAuthenticate`).
- Setelah kirim: "Usulan kamu sudah terkirim" + "Tim kami akan meninjaunya dulu. Kalau lolos, acaranya tayang di daftar acara."; status di "Usulan acara": Menunggu, Disetujui, Ditolak, Perlu revisi.

**Sudut cerita (satu sudut per episode):**
- A. **Jangan ketinggalan acara lagi, dan kamu boleh mengusulkannya (dipilih):** kalender untuk melihat, usulan untuk mengisi.
- B. Sudut "hadir bareng warga" (Berencana hadir, foto, komentar): bergantung jumlah acara dan peserta; cukup jadi isi babak 2 dan 5.
- C. Sudut panitia ("promosikan acaramu gratis"): menyempitkan penonton ke panitia, padahal formnya untuk siapa pun.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `NAPI:` = lawan bicara dominan (busurnya: ketinggalan, lalu bercanda soal stiker, lalu menantang penonton). Murid lain menyela: `RINO:` (kalau mau datang), `ENGGAR:` (bukan panitia). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

NAPI: Ketua, aku ketinggalan festival lagi!
Lho, kok bisa, Napi?
NAPI: Posternya tenggelam di grup WhatsApp, di bawah seratus stiker selamat pagi.
PENONTON: (tertawa)

Muridku sekalian, acara di Sambas jangan sampai lewat begitu saja.
Buka Eksplorasi, ketuk Acara.
Isinya festival, pameran, dan kegiatan di Sambas.
Ketuk Tampilkan kalender acara, tanggal yang ada acaranya langsung kelihatan.
RINO: Kalau mau datang, Ketua?
Buka acaranya, ketuk Berencana hadir.
Jumlah warga yang berencana hadir ikut tampil.

Jujur saja, acaranya masih sedikit.
ENGGAR: Tapi aku bukan panitia, Ketua.
INAMA SYUDUDU!
PENONTON: Ooooh!
Siapa pun boleh mengusulkan acara, bukan cuma panitia.
Ketuk tombol tambah, isi nama, kategori, dan tanggal mulai.
Yang lain boleh dikosongkan.
Lampirkan poster, lalu tempel link sumber resminya.

Usulan ditinjau dulu sebelum tayang.
Statusnya bisa dipantau di Usulan acara.
Satu poster yang kamu usulkan, satu kampung jadi tahu.
BETUL APA BETUL?
PENONTON: BETULLL!

NAPI: Stiker selamat paginya diusulkan juga, Ketua?
Itu cukup di grup!
Sesudah acara, tambah foto dan komentarnya.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Jangan ketinggalan lagi, cek Acara bersama SambasKu.
NAPI: Acara di Sambas apa yang paling kamu tunggu tahun depan? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 21), atau lewat VoiceStudio (`/start-voicestudio episode 27`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Napi** = semangat (suara yang sama dengan 20, 23, dan 25). **Rino** = programmer muda, santai (suara yang sama dengan 15, 21, dan 23). **Enggar** = kalem dan sopan, sedikit cemas lalu lega (suara yang sama dengan 16, 22, 24, dan 25). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA dan KEPROK cukup baris kosong. Ucapan: "INAMA SYUDUDU" (i-na-ma syu-du-du), "SambasKu" (sam-bas-ku).

```
Napi: [frustrated] Ketua, aku KETINGGALAN festival lagi!
Mamaguf: [surprised] Lho, kok bisa, Napi?
Napi: [complaining] Posternya tenggelam di grup WhatsApp, di bawah SERATUS stiker selamat pagi.

Mamaguf: [warmly] Muridku sekalian, acara di Sambas jangan sampai LEWAT begitu saja.
Mamaguf: [teaching] Buka Eksplorasi, ketuk ACARA.
Mamaguf: [cheerful] Isinya FESTIVAL, PAMERAN, dan KEGIATAN di Sambas.
Mamaguf: [teaching] Ketuk Tampilkan kalender acara, tanggal yang ada acaranya langsung KELIHATAN.
Rino: [curious] Kalau mau DATANG, Ketua?
Mamaguf: [cheerful] Buka acaranya, ketuk BERENCANA HADIR.
Mamaguf: [reassuring] Jumlah warga yang berencana hadir ikut tampil.

Mamaguf: [honest] Jujur saja, acaranya masih SEDIKIT.
Enggar: [worried] Tapi aku bukan PANITIA, Ketua.
Mamaguf: [shouting] INAMA SYUDUDU!

Mamaguf: [excited] SIAPA PUN boleh mengusulkan acara, bukan cuma panitia.
Mamaguf: [energetic] Ketuk tombol tambah, isi NAMA, KATEGORI, dan TANGGAL MULAI.
Mamaguf: [reassuring] Yang lain boleh DIKOSONGKAN.
Mamaguf: [teaching] Lampirkan poster, lalu tempel link SUMBER RESMINYA.

Mamaguf: [reassuring] Usulan DITINJAU dulu sebelum tayang.
Mamaguf: [teaching] Statusnya bisa dipantau di Usulan acara.
Mamaguf: [energetic] Satu poster yang kamu usulkan, SATU KAMPUNG jadi tahu.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Napi: [cheeky] Stiker SELAMAT PAGINYA diusulkan juga, Ketua?
Mamaguf: [laughing] Itu cukup di GRUP!
Mamaguf: [cheerful] Sesudah acara, tambah FOTO dan KOMENTARNYA.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Jangan ketinggalan lagi, cek ACARA bersama SambasKu.
Napi: [playfully] Acara di Sambas apa yang PALING kamu tunggu tahun depan? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "di bawah seratus stiker selamat pagi" (punchline hook).
- `crowd_ooh` setelah INAMA SYUDUDU (siapa pun boleh mengusulkan).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (laugh babak 1, ooh babak 3, BETUL babak 4, KEPROK babak 6). Lelucon stiker di babak 5 cukup `boing` tanpa keramaian, supaya tidak menempel ke KEPROK.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Napi** = `orang_3`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Rino** = `orang_5`, **Enggar** = `orang_2`.

1. **Napi** -> `orang_3`

```
Ketua, aku ketinggalan festival lagi!
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Lho, kok bisa, Napi?
```

3. **Napi** -> `orang_3`

```
Posternya tenggelam di grup WhatsApp, di bawah seratus stiker selamat pagi.
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, acara di Sambas jangan sampai lewat begitu saja.
Buka Eksplorasi, ketuk acara.
Isinya festival, pameran, dan kegiatan di Sambas.
Ketuk Tampilkan kalender acara, tanggal yang ada acaranya langsung kelihatan.
```

5. **Rino** -> `orang_5`

```
Kalau mau datang, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Buka acaranya, ketuk berencana hadir.
Jumlah warga yang berencana hadir ikut tampil.

Jujur saja, acaranya masih sedikit.
```

7. **Enggar** -> `orang_2`

```
Tapi aku bukan panitia, Ketua.
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Inama syududu!

Siapa pun boleh mengusulkan acara, bukan cuma panitia.
Ketuk tombol tambah, isi nama, kategori, dan tanggal mulai.
Yang lain boleh dikosongkan.
Lampirkan poster, lalu tempel link sumber resminya.

Usulan ditinjau dulu sebelum tayang.
Statusnya bisa dipantau di Usulan acara.
Satu poster yang kamu usulkan, satu kampung jadi tahu.
Betul apa betul? ...
```

9. **Napi** -> `orang_3`

```
Stiker selamat paginya diusulkan juga, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Itu cukup di grup!
Sesudah acara, tambah foto dan komentarnya.

Keprok atuh!

Jangan ketinggalan lagi, cek acara bersama SambasKu.
```

11. **Napi** -> `orang_3`

```
Acara di Sambas apa yang paling kamu tunggu tahun depan? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 26, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: daftar layar dan statusnya di [`requirement.md`](requirement.md); waktunya dipetakan `vidmap.py` setelah rekaman masuk. **Privasi:** halaman acara bisa memuat nama pengusul, foto warga, dan komentar: nama dan foto profil warga diblur, wajah orang biasa di poster atau foto acara diblur (`assets_meta.json` + `privacy.py burn`). Nama acara dan penyelenggara sungguhan tidak dibacakan; di rekaman hanya tampil sebagai isi aplikasi, tidak dibesarkan dengan loupe. Grup WhatsApp di hook digambar ulang generik (tanpa logo resmi, tanpa nama grup sungguhan).

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = **poster acara generik** (digambar vektor: "FESTIVAL" dengan tanggal samaran): tenggelam di bawah tumpukan stiker di hook, muncul di kalender, diunggah di form, dan menyebar ke banyak rumah di babak 4.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | NAPI: ketinggalan festival lagi!; kok bisa?; NAPI: poster tenggelam di bawah seratus stiker selamat pagi | `L1` poster | `sun` | Frame 0 bergerak: ponsel grup obrolan generik (digambar ulang), poster festival muncul lalu tertimbun hujan stiker bunga dan matahari "selamat pagi" yang terus menumpuk; `kwords` "KETINGGALAN LAGI?!" ("LAGI" kuning); Duo Napi `sad` lalu `shock` + gelembung | (awal) | `whoosh`, `pop` beruntun cepat, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, acara jangan lewat; buka Eksplorasi, ketuk Acara; festival, pameran, kegiatan | `L6` UI zoom, `PIP` | `navy` | Rekaman tab Eksplorasi, jari telunjuk mengetuk ubin "Acara"; halaman "Acara" dengan subjudul "Festival, pameran, dan kegiatan di Sambas" disorot | `match` (poster festival tergali dari tumpukan stiker jadi ubin Acara) | `tap`, `pop` |
| 3 | Ketuk Tampilkan kalender acara, tanggal bertanda | `L2` layar penuh | `teal` | Rekaman: ketuk "Tampilkan kalender acara", kalender terbuka, titik "Ada acara" berdenyut, ketuk satu tanggal sampai lembar "Acara {date}" muncul | `whip` | `tap`, `tick` |
| 4 | RINO: kalau mau datang?; ketuk Berencana hadir; jumlah warga ikut tampil | `L4` split | `plum` | Kiri: Rino `open` + gelembung; kanan: rekaman detail acara, jari mengetuk "Berencana hadir", ikon berubah jadi centang, baris "{count} orang berencana hadir" disorot | `stack` | `blip`, `tap`, `pop` |
| 5 | Jujur, acaranya masih sedikit | `L1` | `navy` | Rekaman daftar acara yang pendek (gulir mentok cepat); kalender dengan banyak tanggal kosong, satu dua titik saja; nada tenang, tanpa angka besar | `iris` | `whoosh` pelan |
| 6 | ENGGAR: tapi aku bukan panitia; INAMA SYUDUDU! | `L5` close-up lalu `L3` | `maroon` | Close-up Enggar `worried` (maks 1,2 dtk) dengan kartu "PANITIA" bercoret di dadanya, lalu jeda + `bigchip` INAMA SYUDUDU | `cut` | `chime`, `crowd_ooh` |
| 7 | Siapa pun boleh mengusulkan; ketuk tambah, isi nama, kategori, tanggal mulai; yang lain boleh kosong | `L6` UI zoom | `plum` | Rekaman: ikon tambah di header diketuk, form "Usulkan acara" terbuka; teks pembuka "Isi nama, kategori, dan tanggal mulai..." disorot, lalu "Nama acara", "Kategori", "Tanggal mulai" menyala bergantian; kolom lain meredup | `match` (kartu "PANITIA" berbalik jadi kartu "SIAPA PUN") | `tap`, `type` |
| 8 | Lampirkan poster, tempel link sumber resmi | `L4` split | `teal` | Kiri: poster hero terbang masuk ke slot "Poster acara" ("Gambar pertama jadi sampul"); kanan: rekaman kolom "Sumber resmi" dengan petunjuk Facebook, Instagram, website, link ditempel | `whip` | `swish`, `pop` |
| 9 | Usulan ditinjau dulu; pantau di Usulan acara | `L1` | `navy` | Layar "Usulan kamu sudah terkirim"; kartu usulan meluncur ke antrean, cap status "Menunggu" berganti "Disetujui" (teks persis ARB); rekaman ikon papan klip dan halaman "Usulan acara" | `stack` | `whoosh`, `stamp` |
| 10 | Satu poster yang kamu usulkan, satu kampung jadi tahu | `L1` | `sun` | Poster hero menyebar seperti gelombang ke deretan rumah panggung kecil; tiap rumah menyala dan kepala karakter kita muncul di jendela (Ibnul, Santri, Baim, Arman) | `match` (kartu Disetujui jadi poster yang terbang) | `pop` beruntun, `sparkle` |
| 11 | BETUL APA BETUL? + BETULLL! | `L3` | `sun` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Napi, Rino, Enggar) | `sweep` | `sparkle`, `crowd_betul` |
| 12 | NAPI: stiker selamat paginya diusulkan juga?; itu cukup di grup!; sesudah acara, tambah foto dan komentar | `L4` split | `maroon` | Kiri: Napi `cheeky` menyodorkan stiker bunga, Gufron menepisnya kembali ke ponsel grup; kanan: rekaman "Tambah Foto Acara" dan "Komentar" di halaman acara | `glitch` | `boing`, `blip`, `tap` |
| 13 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: jangan ketinggalan, cek Acara; NAPI: acara apa yang paling ditunggu tahun depan? | `L1` | `teal` | Ponsel grup dari hook kembali, kini poster festival tampil di atas tumpukan stiker dengan cap "TERCATAT"; kalender kecil berdenyut; kartu komentar "Acara yang kamu tunggu?" dengan kursor berkedip (loop ke hook) | `stack` | `swell` |

Transisi berurutan: (awal), match, whip, stack, iris, cut, match, whip, stack, match, sweep, glitch, cut, stack. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (poster jadi ubin, kartu PANITIA jadi SIAPA PUN, kartu Disetujui jadi poster); `sweep` 1, `glitch` 1. INAMA (beat 6), BETUL (beat 11), KEPROK (beat 13): BETUL dan KEPROK berjarak satu babak isi (beat 12, tiga kalimat).

**Cek audit komposisi rencana:** tata letak L1, L6, L2, L4, L1, L5/L3, L6, L4, L1, L1, L3, L4, L3, L1 (L1 5 dari 14, tidak ada kode sama lebih dari 2 berturut-turut); presenter keluar penuh di beat 3 dan 7; latar 5 keluarga (sun 4, navy 3, teal 3, plum 2, maroon 2; terbanyak 29 persen).

**Momen lucu (minimal 3, tersebar):** poster tenggelam di bawah stiker selamat pagi (beat 1), kartu PANITIA berbalik jadi SIAPA PUN (beat 7, visual), Napi mengusulkan stiker selamat pagi (beat 12), penutup acara yang ditunggu (beat 14). Babak jujur (beat 5) sengaja tenang.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Buka Eksplorasi, ketuk Acara | ubin `exploreCategoryAcara` "Acara" (`explore_category.dart`, `skill/app_facts.md` tabel Eksplorasi) |
| Isinya festival, pameran, dan kegiatan di Sambas | ARB `eventListSubtitle` "Festival, pameran, dan kegiatan di Sambas"; `exploreCategoryAcaraSubtitle` "Festival, pameran, dan kegiatan" |
| Tampilkan kalender acara, tanggal yang ada acaranya kelihatan | `event_list_page.dart:250` (`eventCalendarShow` "Tampilkan kalender acara"); `eventCalendarDayHasEventsSemantics` "Ada acara"; `event_day_sheet.dart` (`eventDaySheetTitle` "Acara {date}") |
| Ketuk Berencana hadir, jumlah warga ikut tampil | `event_detail_page.dart:433` (tile presensi: `eventGoingActionPlan` "Berencana hadir" sebelum tanggal, `eventGoingActionAttend` "Hadir" setelah `eventDateReached()`); `eventGoingCountPlan` "{count} orang berencana hadir"; wajib masuk (`event_detail_page.dart:103`) |
| Acaranya masih sedikit | `curl -s "https://api.sambasku.com/api/v1/events?limit=50"` (2026-12-23): 3 acara. Angka hanya di tabel ini, tidak dibacakan |
| Siapa pun boleh mengusulkan acara, bukan cuma panitia | `event_contribute_page.dart:36` ("Form usulan acara. Boleh anonim"); API `register-explore-routes.ts:431` (`/api/v1/event-contributions` dengan `optionalAuthenticate`); kolom "Penyelenggara" opsional, jadi pengusul tidak harus penyelenggara |
| Ketuk tombol tambah, isi nama, kategori, tanggal mulai; yang lain boleh dikosongkan | `event_list_page.dart:207` (ikon `plus`, tooltip `eventContributeTitle` "Usulkan acara"); ARB `eventFormIntro` "Isi nama, kategori, dan tanggal mulai. Yang lain boleh dikosongkan. Usulan ditinjau dulu sebelum tayang." |
| Lampirkan poster, tempel link sumber resmi (petunjuk Facebook, Instagram, website hanya tampil di layar) | ARB `eventFormPosterLabel` "Poster acara", `eventFormPosterHint` "Bisa lebih dari satu foto. Gambar pertama jadi sampul."; `eventFormSourceLabel` "Sumber resmi", `eventFormSourceHint` "Kalau acaranya ada di Facebook, Instagram, atau website, tempel link-nya di sini." |
| Usulan ditinjau dulu sebelum tayang | `eventFormIntro`; `eventProposalSentBody` "Tim kami akan meninjaunya dulu. Kalau lolos, acaranya tayang di daftar acara." |
| Status dipantau di Usulan acara | `event_list_page.dart:203` (ikon `clipboardList`, `eventProposalsTitle` "Usulan acara"); status Menunggu, Disetujui, Ditolak, Perlu revisi (`eventProposalStatus*`) |
| Sesudah acara, tambah foto dan komentar | `event_detail_page.dart:458` ("Tambah Foto Acara", wajib masuk); `eventCommentsTitle` "Komentar", `eventCommentHint` "Tulis komentar tentang acara ini" |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Fitur dipilih sendiri (mode mandiri):** Acara, ubin Eksplorasi yang belum punya episode sendiri. Peta fitur yang tersisa dan kandidat berikutnya ada di Brainstorming.
- **Nama acara sungguhan tidak dibacakan:** tiga acara yang tayang (keagamaan, sosial, budaya) hanya muncul di rekaman sebagai isi aplikasi. Kalau Tuan ingin satu acara disebut sebagai contoh, beri izin dulu (aturan: menyebut lembaga sungguhan).
- **"Masih sedikit" adalah fakta hari ini (3 acara, 2026-12-23):** agent cek ulang `curl` saat produksi.
- **"Seratus stiker selamat pagi"** adalah lelucon karangan untuk hook, bukan klaim data; grup WhatsApp digambar ulang generik tanpa logo dan tanpa nama grup sungguhan.
- **Usulan tanpa masuk akun:** kode dan API mengizinkan usulan acara tanpa login, tapi naskah tidak menyebutnya (cukup "siapa pun, bukan cuma panitia") supaya aman kalau kebijakan itu berubah. "Berencana hadir" dan "Tambah Foto Acara" wajib masuk.
- **Seruan `INAMA SYUDUDU!`** dipakai setelah keberatan "Tapi aku bukan panitia" (penyangkalan setelah TAPI); 26 memakai MAQOLI INA, 25 INAMA, 24 ASKOLI.
- **Suara ElevenLabs:** empat suara (Mamaguf, Napi, Rino, Enggar). Napi sama dengan 20, 23, 25; Rino sama dengan 15, 21, 23; Enggar sama dengan 16, 22, 24, 25. Kolom ElevenLabs di tabel "Suara karakter" `skill/karakter.md` masih kosong untuk ketiganya.
- **Suara VoiceStudio (person target):** Gufron `gufron`, Napi `orang_3`, Rino `orang_5`, Enggar `orang_2`; tidak ada profil yang dipakai dua karakter (Ibnul dan Santri tidak bersuara), jadi frontmatter `voicestudio:` tidak perlu. `orang_3` dan `gufron` kadang membocorkan kata dari rekaman referensinya di awal klip (uji 2026-12-23): dengarkan baris Napi dan baris Gufron, ulangi dengan `vs_generate.py 27 --only N` kalau perlu. Generate: `/start-voicestudio episode 27`, perkirakan `--speed 1.1` supaya di bawah 90 dtk.
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Backsound:** `betantang_mate.mp3` (giliran; 25 kapal_belon, 26 sambas_teladan).

## Pola yang dipakai
- Hook = masalah sehari-hari yang semua orang alami (info penting tenggelam di grup), punchline konkret (seratus stiker selamat pagi); jawabannya ditahan sampai seruan; penutup ponsel grup dari hook kembali dengan poster yang kini tercatat (loop).
- Sudut jujur untuk fitur yang datanya sedikit (pola 11, 12, 19, 25): diakui satu kalimat dengan nada tenang, langsung disusul ajakan mengisi; angka hanya di tabel Fakta.
- Seruan titik balik **`INAMA SYUDUDU!`** setelah keberatan murid ("Tapi aku bukan panitia"), dengan `crowd_ooh`; urutan INAMA babak 3, BETUL babak 4, KEPROK babak 6.
- Callback lelucon hook di babak sebelum KEPROK (stiker selamat pagi), dijawab singkat oleh Gufron.
