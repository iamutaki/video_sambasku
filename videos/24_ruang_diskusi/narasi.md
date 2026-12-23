---
episode: 24_ruang_diskusi
judul: "Nemu tulisan Sambas yang nggak kamu paham?"
fitur: Ruang Diskusi (chip di beranda Kamus, hub "Diskusi" dengan tab Chat dan Ruang Diskusi): Chat untuk ngobrol publik, Ruang Diskusi untuk bertanya; "Mulai thread baru", tulis pertanyaan, lampirkan foto (maks 4), "Rekam suara (opsional)" untuk kata yang hanya diketahui bunyinya, balasan bisa berupa rekaman suara, riwayat di "Bantuan Saya", peringatan "Chat ini publik. Jangan kirim data pribadi."
tanggal: 2026-12-23
durasi_detik: (belum, perkiraan 82 sampai 88 dengan VoiceStudio di speed 1.1)
jumlah_kata: 159
tempo_kata_per_detik: 1.8 (perkiraan VoiceStudio, acuan 19)
audio: (belum)
video: (belum)
backsound: betantang_mate.mp3 (bergilir: 21 betantang_mate, 22 kapal_belon, 23 sambas_teladan)
presenter: gufron
lawan: baim
pemeran: gufron (presenter), baim (lawan bicara dominan: menemukan catatan resep nenek berbahasa Sambas lama, takut salah baca, punya kata yang hanya ia tahu bunyinya, menutup dengan pertanyaan komentar), enggar (bertanya beda Chat dan Ruang Diskusi), arman (mau kirim nomor HP di Chat); tiga suara murid + Mamaguf
status: draf
---

# Nemu tulisan Sambas yang nggak kamu paham?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur yang pintunya ada di beranda Kamus sejak lama tapi belum pernah dibahas: **Ruang Diskusi**. Drama episode = Baim menemukan catatan resep nenek berbahasa Sambas lama dan takut salah baca ("kuenya jadi batu bata"), lalu punya kata yang hanya ia tahu bunyinya; dibalik dengan seruan `ASKOLI MAKOLI INA INA NYA!`: di Ruang Diskusi kamu bisa bertanya pakai rekaman suara. Sudutnya "bingung satu kata, tanya warga", melengkapi 22 (kamus mencatat yang dicari) dan 23 (warga memeriksa usulan).

Seruan informasi paling menarik memakai `ASKOLI MAKOLI INA INA NYA!` (22 MAQOLI INA, 23 INAMA SYUDUDU), di momen before/after: tadinya bingung menulis, sekarang cukup merekam suara.

## Brainstorming (bahan, tidak dibacakan)

**Kandidat episode 24 (riset 2026-12-23, metode episode 19):**
- Kandidat dari Brainstorming 23: Sorotan hari ini (`hot_topics`), Simpan kata (`bookmark`), Bekesah, Tutur Adat; ditambah temuan baru: Ruang Diskusi (`discussion` + `chat`), Kata hari ini.
- Sorotan hari ini kaya tab (Dicari warga, Usulan, Terpopuler, Perlu dicek, Baru, Dikomentari) tapi dua tabnya baru dibahas (22, 13) dan isinya bergantung data harian. Bookmark terlalu tipis (simpan kata, daftar tersimpan) untuk satu episode.
- **Dipilih: Ruang Diskusi** karena (1) belum pernah jadi episode (hanya disebut sebagai salah satu chip di 22; 06_jinye yang belum diproduksi menyebut "Diskusi" milik Jinye, fitur lain), (2) menjawab masalah nyata penonton: tulisan atau ucapan Sambas yang tidak dipahami, (3) punya alat yang jarang di aplikasi kamus: bertanya dan membalas dengan rekaman suara, (4) tidak bergantung jumlah data.
- **Kandidat episode berikutnya:** (a) Sorotan hari ini (kartu beranda; butuh rekaman saat kartu terisi), (b) Kata hari ini + Bookmark digabung ("satu kata sehari, simpan yang kamu suka"), (c) Bekesah (butuh akun dan aturan blur konten warga), (d) Tutur Adat (menunggu entri terisi), (e) Voice room di Chat (opt-in di Pengaturan, cek dulu apakah aktif di produksi: ada teks "Voice room sedang dimatikan.").

**Apa itu Ruang Diskusi (kode dan ARB, 2026-12-23):**
- Pintu: chip "Ruang Diskusi" di baris aksi beranda Kamus (`action_chips_row.dart`, ARB `dictDiscussionChip`, semantik `dictDiscussionSubtitle` "Tanya arti atau bahas kata Sambas bareng warga"), membuka hub "Diskusi" (`discussion_hub_shell.dart`, ARB `discussionHubTitle`) dengan dua tab: "Chat" dan "Ruang Diskusi" (`discussionTabChat`, `discussionTabRooms`; rute `/discussions` dan `/discussions/rooms`).
- Chat: obrolan publik, kolom "Tulis pesan…", peringatan "Chat ini publik. Jangan kirim data pribadi." (`chatPrivacyWarningHint`, `chat_privacy_warning.dart`), ada pencarian dan ping. Voice room ada di kode tapi opt-in dan bisa dimatikan; tidak dibahas.
- Ruang Diskusi (`discussion_feed_page.dart`): daftar thread, tombol "Mulai thread baru…" (`discussionFeedNewThread`), urutan "Terbaru" / "Populer"; kosong: "Kirim foto atau teks yang sulit diterjemahkan supaya warga bisa membantu." (`discussionFeedEmptyBody`).
- Form "Mulai diskusi" (`create_discussion_page.dart`, wajib login): "Deskripsi" dengan petunjuk "Tulis pertanyaan atau cerita kamu di sini. Semakin jelas konteksnya, semakin mudah warga membantu." (maks 1.000 karakter), "Sertakan link dari sosial media", "Rekam suara (opsional)" + "Rekam suara", "Foto (opsional, maks 4)" (`maxImages: 4`).
- Setelah kirim: "Diskusi tayang" atau "Permintaan terkirim, menunggu pengecekan"; "Balasan dibuka setelah permintaan ditayangkan." (`discussionSent*`, `discussionRepliesPendingLocked`). Tidak dibacakan supaya anggaran kata aman; tampil sebagai teks di layar bila terekam.
- Balasan: teks ("Tulis balasan… Tap kata untuk taut lemma.") atau suara ("Rekam balasan suara", `record_discussion_reply_sheet.dart`); membalas wajib masuk.
- "Bantuan Saya" (`my_discussions_page.dart`, ikon papan klip di header tab Ruang Diskusi): riwayat diskusi milikmu.
- Data hidup: `curl "https://api.sambasku.com/api/v1/discussions?limit=5"` mengembalikan thread warga sungguhan (nama, avatar, isi). Isi dan nama warga tidak dikutip di naskah; di rekaman nama dan foto profil diblur.

**Sudut cerita (satu sudut per episode):**
- A. **Bingung satu kata, tanya warga (dipilih):** foto tulisan atau rekaman suara jadi pertanyaan, warga yang paham menjawab.
- B. Sudut Chat sebagai tongkrongan warga Sambas: risiko privasi (isi obrolan sungguhan) dan sulit direkam tanpa wajah atau nama; cukup satu kalimat pembeda dan satu peringatan privasi.
- C. Sudut "kata yang ditaut ke kamus" (Tap kata untuk taut lemma di balasan): detail kecil, kandidat isi episode lain.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `BAIM:` = lawan bicara dominan (busurnya: bingung, takut salah baca, lalu menantang penonton). Murid lain menyela: `ENGGAR:` (beda Chat dan Ruang Diskusi), `ARMAN:` (mau kirim nomor HP di Chat). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

BAIM: Ketua, aku nemu catatan resep nenek, bahasanya Sambas lama!
Nggak paham artinya, Baim?
BAIM: Kalau salah baca, kuenya jadi batu bata!
PENONTON: (tertawa)

Muridku sekalian, ada tempat bertanya: Ruang Diskusi.
Di beranda Kamus, ketuk Ruang Diskusi.
Ada dua tab: Chat dan Ruang Diskusi.
ENGGAR: Bedanya apa, Ketua?
Chat buat ngobrol santai, Ruang Diskusi buat bertanya.

Ketuk Mulai thread baru, tulis pertanyaanmu.
Lampirkan foto catatannya, maksimal empat.
BAIM: Ada kata yang aku cuma tahu bunyinya, Ketua.
ASKOLI MAKOLI INA INA NYA!
PENONTON: Wooow!
Nggak tahu tulisannya? Rekam suaramu.
Warga yang paham bisa membalas, pakai tulisan atau rekaman suara.
Pertanyaanmu tersimpan di Bantuan Saya.

Satu pertanyaanmu bisa menolong warga lain yang bingung kata yang sama.
BETUL APA BETUL?
PENONTON: BETULLL!

ARMAN: Di Chat boleh kirim nomor HP, Ketua?
Jangan. Chat itu publik, jangan kirim data pribadi.
Tanya katanya saja, data dirimu simpan sendiri.
Biar diskusinya aman buat semua.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Bingung satu kata? Tanya di Ruang Diskusi bersama SambasKu.
BAIM: Kamu lebih berani bertanya lewat tulisan atau rekaman suara? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 21), atau lewat VoiceStudio (`/start-voicestudio episode 24`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Baim** = jenaka (suara yang sama dengan 18). **Enggar** = kalem dan sopan (suara yang sama dengan 16 dan 22). **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19 dan 22). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah ASKOLI dan KEPROK cukup baris kosong. Ucapan: "ASKOLI MAKOLI INA INA NYA" (as-ko-li ma-ko-li i-na i-na nya), "SambasKu" (sam-bas-ku), "thread" dibaca "tred".

```
Baim: [excited] Ketua, aku nemu catatan resep nenek, bahasanya Sambas LAMA!
Mamaguf: [curious] Nggak paham artinya, Baim?
Baim: [panicking] Kalau salah baca, kuenya jadi BATU BATA!

Mamaguf: [warmly] Muridku sekalian, ada tempat bertanya: RUANG DISKUSI.
Mamaguf: [teaching] Di beranda Kamus, ketuk Ruang Diskusi.
Mamaguf: [cheerful] Ada DUA tab: Chat dan Ruang Diskusi.
Enggar: [curious] Bedanya apa, Ketua?
Mamaguf: [playfully] Chat buat NGOBROL santai, Ruang Diskusi buat BERTANYA.

Mamaguf: [energetic] Ketuk MULAI THREAD BARU, tulis pertanyaanmu.
Mamaguf: [teaching] Lampirkan foto catatannya, maksimal EMPAT.
Baim: [worried] Ada kata yang aku cuma tahu BUNYINYA, Ketua.
Mamaguf: [shouting] ASKOLI MAKOLI INA INA NYA!

Mamaguf: [excited] Nggak tahu tulisannya? REKAM SUARAMU.
Mamaguf: [cheerful] Warga yang paham bisa membalas, pakai tulisan atau REKAMAN SUARA.
Mamaguf: [reassuring] Pertanyaanmu tersimpan di BANTUAN SAYA.

Mamaguf: [energetic] Satu pertanyaanmu bisa MENOLONG warga lain yang bingung kata yang sama.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Arman: [casual] Di Chat boleh kirim NOMOR HP, Ketua?
Mamaguf: [serious] JANGAN. Chat itu PUBLIK, jangan kirim data pribadi.
Mamaguf: [serious] Tanya katanya saja, data dirimu SIMPAN sendiri.
Mamaguf: [reassuring] Biar diskusinya AMAN buat semua.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Bingung satu kata? Tanya di RUANG DISKUSI bersama SambasKu.
Baim: [playfully] Kamu lebih berani bertanya lewat TULISAN atau REKAMAN SUARA? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "kuenya jadi batu bata!" (punchline hook).
- `crowd_wow` setelah ASKOLI MAKOLI INA INA NYA (bisa bertanya pakai suara).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (laugh babak 1, wow babak 3, BETUL babak 4, KEPROK babak 6). Babak privasi (Arman, nomor HP) adalah momen serius: tanpa bunyi lelucon dan tanpa keramaian, sesuai aturan momen serius.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Baim** = `orang_1`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Enggar** = `orang_2`, **Arman** = `orang_4`.

1. **Baim** -> `orang_1`

```
Ketua, aku nemu catatan resep nenek, bahasanya Sambas lama!
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Nggak paham artinya, Baim?
```

3. **Baim** -> `orang_1`

```
Kalau salah baca, kuenya jadi batu bata!
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, ada tempat bertanya: ruang diskusi.
Di beranda Kamus, ketuk Ruang Diskusi.
Ada dua tab: Chat dan Ruang Diskusi.
```

5. **Enggar** -> `orang_2`

```
Bedanya apa, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Chat buat ngobrol santai, Ruang Diskusi buat bertanya.

Ketuk mulai thread baru, tulis pertanyaanmu.
Lampirkan foto catatannya, maksimal empat.
```

7. **Baim** -> `orang_1`

```
Ada kata yang aku cuma tahu bunyinya, Ketua.
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Askoli makoli ina ina nya!

Nggak tahu tulisannya? Rekam suaramu.
Warga yang paham bisa membalas, pakai tulisan atau rekaman suara.
Pertanyaanmu tersimpan di bantuan saya.

Satu pertanyaanmu bisa menolong warga lain yang bingung kata yang sama.
Betul apa betul? ...
```

9. **Arman** -> `orang_4`

```
Di Chat boleh kirim nomor HP, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Jangan. Chat itu publik, jangan kirim data pribadi.
Tanya katanya saja, data dirimu simpan sendiri.
Biar diskusinya aman buat semua.

Keprok atuh!

Bingung satu kata? Tanya di ruang diskusi bersama SambasKu.
```

11. **Baim** -> `orang_1`

```
Kamu lebih berani bertanya lewat tulisan atau rekaman suara? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 23, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: daftar layar dan statusnya di [`requirement.md`](requirement.md); waktunya dipetakan `vidmap.py` setelah rekaman masuk. **Privasi:** thread dan chat berisi nama, foto profil, dan tulisan warga sungguhan: nama dan foto profil diblur, isi pesan warga tidak dibesarkan dengan loupe (`assets_meta.json` + `privacy.py burn`).

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = **kertas resep nenek** (digambar vektor, tulisan tangan coretan yang tidak terbaca, bukan kalimat Sambas sungguhan) yang difoto, lalu **gelombang suara** dari mikrofon.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | BAIM: nemu catatan resep nenek, Sambas lama!; nggak paham?; BAIM: kuenya jadi batu bata! | `L1` poster | `sun` | Frame 0 bergerak: kertas resep lusuh raksasa (sekitar 480 px) berkibar masuk, tulisan coretan bergoyang; `kwords` "RESEP NENEK?!" (kata "NENEK" kuning); Duo Baim `shock` + gelembung; di "batu bata" kue di loyang berubah jadi bata dan jatuh berdebam | (awal) | `whoosh`, `thud`, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, ada tempat bertanya: Ruang Diskusi; di beranda Kamus ketuk Ruang Diskusi | `L6` UI zoom, `PIP` | `navy` | Rekaman beranda Kamus, jari telunjuk mengetuk chip "Ruang Diskusi"; loupe ke label chip | `match` (kertas resep terlipat jadi ikon chip) | `tap`, `pop` |
| 3 | Ada dua tab: Chat dan Ruang Diskusi; ENGGAR: bedanya apa?; Chat ngobrol, Ruang Diskusi bertanya | `L4` split | `teal` | Kiri: Enggar `think` + gelembung; kanan: rekaman hub "Diskusi" dengan segmen "Chat" / "Ruang Diskusi", sorotan bergantian; ikon gelembung obrolan (Chat) vs tanda tanya besar (Ruang Diskusi) | `whip` | `blip`, `pop` |
| 4 | Ketuk Mulai thread baru, tulis pertanyaan; lampirkan foto, maksimal empat | `L6` UI zoom | `plum` | Rekaman tab Ruang Diskusi: jari mengetuk "Mulai thread baru…", form "Mulai diskusi" terbuka; kertas resep vektor difoto (kilat kamera) lalu masuk ke slot "Foto (opsional, maks 4)", penghitung "1/4" | `stack` | `tap`, `shutter` |
| 5 | BAIM: ada kata yang cuma tahu bunyinya; ASKOLI MAKOLI INA INA NYA! | `L5` close-up lalu `L3` | `maroon` | Close-up Baim `think` (maks 1,2 dtk) dengan gelembung pikiran berisi not musik dan tanda tanya, lalu `bigchip` ASKOLI dengan sparkle | `cut` | `riser`, `sparkle`, `crowd_wow` |
| 6 | Nggak tahu tulisannya? rekam suaramu; warga membalas pakai tulisan atau rekaman suara | `L2` layar penuh | `teal` | Rekaman form: ketuk "Rekam suara", gelombang suara hidup, "Rekaman siap · Ns"; lalu dua kartu balasan masuk dari kanan: satu teks, satu gelombang suara (digambar ulang, tanpa nama warga) | `match` (not musik dari gelembung Baim jadi gelombang suara) | `mic`, `pop` beruntun |
| 7 | Pertanyaanmu tersimpan di Bantuan Saya | `L1` | `navy` | Rekaman ikon papan klip di header, halaman "Bantuan Saya"; kartu pertanyaan Baim meluncur masuk ke daftar | `iris` | `whoosh`, `tick` |
| 8 | Satu pertanyaanmu menolong warga lain yang bingung kata yang sama | `L1` | `plum` | Satu kartu pertanyaan bercabang ke banyak kepala karakter kita yang mengangguk bergantian (Napi, Santri, Rino, Ibnul), garis penghubung menyala | `match` (kartu pertanyaan dari beat 7) | `pop` beruntun |
| 9 | BETUL APA BETUL? + BETULLL! | `L3` | `sun` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Baim, Enggar, Arman) | `sweep` | `sparkle`, `crowd_betul` |
| 10 | ARMAN: boleh kirim nomor HP di Chat?; jangan, chat publik, jangan kirim data pribadi; tanya katanya saja; biar aman | `L4` split | `maroon` | Momen serius, tanpa lelucon: kiri Arman `open` + gelembung; kanan rekaman Chat dengan peringatan "Chat ini publik. Jangan kirim data pribadi." disorot loupe; kartu nomor HP vektor (angka samaran "08xx") ditolak tanda silang, lalu gembok | `glitch` | `blip`, `lock` |
| 11 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 12 | CTA: bingung satu kata? tanya di Ruang Diskusi; BAIM: tulisan atau rekaman suara? | `L1` | `teal` | Kertas resep dari hook kembali, kali ini dengan stiker centang "TERJAWAB"; kartu komentar dua tombol "TULISAN" (pensil) vs "REKAMAN SUARA" (mikrofon) bergoyang bergantian (loop ke hook) | `stack` | `swell` |

Transisi berurutan: (awal), match, whip, stack, cut, match, iris, match, sweep, glitch, cut, stack. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (kertas resep, not musik jadi gelombang suara, kartu pertanyaan); `sweep` 1, `glitch` 1. ASKOLI (beat 5), BETUL (beat 9), KEPROK (beat 11): BETUL dan KEPROK berjarak satu babak isi (beat 10).

**Cek audit komposisi rencana:** tata letak L1, L6, L4, L6, L5/L3, L2, L1, L1, L3, L4, L3, L1 (L1 4 dari 12, tidak ada kode sama lebih dari 2 berturut-turut); presenter keluar penuh di beat 5 dan 6; latar 5 keluarga (navy 2, teal 3, plum 2, maroon 2, sun 3; terbanyak 25 persen).

**Momen lucu (minimal 3, tersebar):** kue jadi batu bata (beat 1), "bedanya apa?" dijawab ngobrol vs bertanya dengan ikon (beat 3), Baim yang cuma tahu bunyinya dengan gelembung not musik (beat 5), penutup tulisan vs rekaman suara (beat 12). Beat 10 sengaja serius.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Ruang Diskusi = tempat bertanya arti kata ke warga | ARB `dictDiscussionSubtitle` "Tanya arti atau bahas kata Sambas bareng warga"; `discussionFeedEmptyBody` "Kirim foto atau teks yang sulit diterjemahkan supaya warga bisa membantu." |
| Di beranda Kamus, ketuk Ruang Diskusi | `mobile/lib/features/dictionary/presentation/widgets/action_chips_row.dart` (chip `dictDiscussionChip` "Ruang\nDiskusi", push `DiscussionRouter.chat`), dipakai `home_search_page.dart:178` |
| Dua tab: Chat dan Ruang Diskusi | `discussion_hub_shell.dart` ("Branch 0 = Chat, 1 = Ruang Diskusi"); ARB `discussionTabChat` "Chat", `discussionTabRooms` "Ruang Diskusi" |
| Chat buat ngobrol, Ruang Diskusi buat bertanya | Chat: `chatEmptyBody` "Jadi yang pertama menyapa warga di sini."; Ruang Diskusi: form "Mulai diskusi", `discussionCreateBodyHint` "Tulis pertanyaan atau cerita kamu di sini..." |
| Ketuk Mulai thread baru, tulis pertanyaan | ARB `discussionFeedNewThread` "Mulai thread baru…" (`discussion_feed_page.dart`), `discussionCreateTitle` "Mulai diskusi", `discussionCreateBodyLabel` "Deskripsi" |
| Lampirkan foto, maksimal empat | `create_discussion_page.dart:440` `maxImages: 4`; ARB `discussionCreatePhotoLabel` "Foto (opsional, maks 4)" |
| Rekam suara kalau tidak tahu tulisannya | ARB `discussionCreateAudioLabel` "Rekam suara (opsional)", `discussionCreateRecordCta` "Rekam suara", `discussionCreateAudioReady` "Rekaman siap · {sec}s" |
| Warga membalas pakai tulisan atau rekaman suara | ARB `discussionReplyHint` "Tulis balasan…", `discussionReplyRecordTitle` "Rekam balasan suara" (`record_discussion_reply_sheet.dart`) |
| Pertanyaanmu tersimpan di Bantuan Saya | `my_discussions_page.dart`, ARB `discussionMyTitle` "Bantuan Saya"; dibuka dari ikon di header tab Ruang Diskusi (`discussion_hub_shell.dart`, `DiscussionRouter.mine`) |
| Chat itu publik, jangan kirim data pribadi | ARB `chatPrivacyWarningHint` "Chat ini publik. Jangan kirim data pribadi." (`chat_privacy_warning.dart:80`) |
| Satu pertanyaan menolong warga lain | Thread Ruang Diskusi tayang publik untuk semua pengguna (`GET /api/v1/discussions`, daftar urut "Terbaru" / "Populer") |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Fitur dipilih sendiri (mode mandiri):** Ruang Diskusi, melengkapi 22 dan 23 (cari, usul, periksa, tanya). Kandidat lain dicatat di Brainstorming.
- **Catatan resep nenek** adalah cerita karangan untuk hook; di layar kertasnya digambar dengan coretan tak terbaca, bukan kalimat Sambas sungguhan, supaya tidak ada ejaan Sambas yang dikarang.
- **Seruan `ASKOLI MAKOLI INA INA NYA!`** dipakai untuk info paling menarik (bertanya pakai suara), sesuai tabel seruan; 22 dan 23 memakai MAQOLI INA dan INAMA SYUDUDU.
- **Moderasi tidak dibacakan:** sebagian pertanyaan tayang langsung, sebagian "menunggu pengecekan" (`discussionSentPending`), dan balasan baru dibuka setelah tayang. Kalau Tuan ingin itu disebut, satu kalimat bisa ditambah di babak 3 (anggaran kata masih muat sampai sekitar 170).
- **Voice room tidak dibahas:** di kode ada voice room di Chat, tapi opt-in di Pengaturan dan bisa dimatikan; kandidat episode sendiri setelah Tuan memastikan statusnya.
- **Suara ElevenLabs:** empat suara (Mamaguf, Baim, Enggar, Arman). Baim sama dengan 18, Enggar sama dengan 16 dan 22, Arman sama dengan 19 dan 22. Catat nama suaranya di tabel "Suara karakter" `skill/karakter.md` (kolom ElevenLabs masih kosong untuk ketiganya).
- **Suara VoiceStudio (person target):** Gufron `gufron`, Baim `orang_1`, Enggar `orang_2`, Arman `orang_4`; tidak ada profil yang dipakai dua karakter (Santri dan Rino tidak tampil), jadi frontmatter `voicestudio:` tidak perlu. `orang_1` termasuk profil yang kadang membocorkan kata dari rekaman referensinya di awal klip (uji 2026-12-23): dengarkan baris Baim (1, 3, 11, 24) dan ulangi dengan `vs_generate.py 24 --only N` kalau perlu. Generate: `/start-voicestudio episode 24`, perkirakan `--speed 1.1` supaya di bawah 90 dtk.
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Backsound:** `betantang_mate.mp3` (giliran; 22 kapal_belon, 23 sambas_teladan).

## Pola yang dipakai
- Hook = benda keluarga yang lucu dan akrab (catatan resep nenek) plus ketakutan konyol (kue jadi batu bata); jawabannya (tanya warga, bahkan pakai suara) ditahan sampai seruan; penutup adu pilihan tulisan vs rekaman suara menyambung ke hook (kertas resep kembali dengan stiker TERJAWAB).
- Seruan informasi paling menarik **`ASKOLI MAKOLI INA INA NYA!`** (pertama kali sejak episode lama), dengan `crowd_wow`; urutan ASKOLI babak 3, BETUL babak 4, KEPROK babak 6.
- Babak privasi dibawakan serius dari pertanyaan murid (Arman), tanpa lelucon dan tanpa keramaian.
- Tiga episode berurutan membentuk alur warga: 22 cari (Dicari warga), 23 periksa (verifikator), 24 tanya (Ruang Diskusi).
