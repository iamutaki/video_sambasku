---
episode: 34_ikuti_bekesah
judul: "Ikuti dulu, baru Bekesah muncul"
fitur: Ikuti (profil publik: tombol Ikuti, hitungan pengikut dan mengikuti, Notifikasi Bekesah untuk orang yang kamu ikuti, Berhenti mengikuti dengan konfirmasi) dan Bekesah (tulisan pendek: feed hanya dari orang yang kamu ikuti, Tulis Bekesah dengan #tag, huruf tebal, dan lokasi opsional, 10 Bekesah per jam, komentar, reaksi Suka, Bagikan ulang yang tetap menunjuk ke Bekesah asli)
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 153
tempo_kata_per_detik: (belum, perkiraan 1,9 dengan speed 1.1, acuan 22)
audio: (belum, menunggu take ElevenLabs dari Tuan)
video: (belum)
backsound: sambas_teladan.mp3 (izin; 32 dan 30 sudah memakai sambas_teladan, 33 sambas_kote_budaye; pilih yang belum dipakai episode terakhir: cek catatan 31 sampai 33 sebelum memilih)
presenter: gufron
lawan: arman
pemeran: gufron (presenter), arman (lawan bicara dominan: sudah ikut membaca Bekesah tapi halamannya kosong, lalu ingin menulis sendiri), ibnul (satu pertanyaan penutup)
status: draf (butuh suara ElevenLabs dari Tuan; profil dari screenshot yang sudah ada di koleksi (20), Bekesah digambar ulang dari kode, tanpa rekaman baru)
---

# Ikuti dulu, baru Bekesah muncul

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur **Ikuti** dan **Bekesah** belum pernah jadi episode fitur. Keduanya saling terkait: halaman Bekesah hanya menampilkan tulisan dari orang yang kamu ikuti. Drama episode = Arman sudah membuka Bekesah tapi halamannya kosong, lalu dijelaskan bahwa ia harus mengikuti orang dulu. Seruan titik balik memakai `ASKULU KULU`.

## Brainstorming (bahan, tidak dibacakan)

**Kenapa dua fitur ini (riset 2026-12-24):**
- Bekesah dan Ikuti belum pernah jadi episode. Keduanya tersambung, jadi satu episode cukup.
- Layar profil publik dengan hitungan pengikut dan mengikuti sudah ada di koleksi: `videos/20_level_gelar/input/profile_public.jpg` (wajah sudah diblur di koleksi).
- Layar Bekesah tidak ada di koleksi, jadi digambar ulang dari teks dan kode, seperti 22 dan 33.

**Apa itu Ikuti (ARB, 2026-12-24):**
- Tombol di profil orang lain: "Ikuti" (`profileFollowAction`); setelah mengikuti: "Mengikuti" (`profileFollowingAction`).
- Hitungan: "pengikut" dan "mengikuti" (`profileFollowersLabel`, `profileFollowingLabel`), lihat `profile_public.jpg`.
- Notifikasi Bekesah per profil: judul "Notifikasi Bekesah", subjudul "Kabari saat ada Bekesah baru" (`profileFollowNotifyTitle`, `profileFollowNotifySubtitle`).
- Berhenti: konfirmasi "Berhenti mengikuti?" dengan "Kamu tidak akan lagi mengikuti {name}." (`profileUnfollowConfirmTitle`, `profileUnfollowConfirmBody`).
- Harus masuk dulu: "Masuk dulu ya untuk mengikuti" (`profileFollowLoginFirst`).
- Orang yang mengikutimu muncul sebagai notifikasi "Pengikut baru" (`notificationTypeUserFollowed`), sudah dibahas di 33.

**Apa itu Bekesah (ARB, kode, dan API, 2026-12-24):**
- Halaman feed: judul "Bekesah" (`bekesahTitle`). Kosong: "Ikuti seseorang dulu supaya Bekesah-nya muncul di sini" (`bekesahEmptyFollowing`). Harus masuk untuk melihat (`bekesahLoginRequired`).
- Tulis: judul "Tulis Bekesah", petunjuk "Tulis di sini. Pakai #tag dan **tebal**." (`bekesahComposeTitle`, `bekesahComposeHint`), tombol Kirim.
- Batas: teks maksimal 4000 karakter (`bekesahValidationBodyMax`). Batas buat: 10 Bekesah per jam (`BEKESAH_CREATE_QUOTA` = 10, `BEKESAH_CREATE_QUOTA_MS` = satu jam, `api/src/modules/bekesah/domain/entities/bekesah.entity.ts`).
- Lokasi opsional: "Tambah lokasi", pin di peta, nama tempat opsional (`bekesahLocationAdd`, `bekesahLocationLabel`). Label maksimal 80 karakter.
- HTML, judul, dan tabel tidak boleh dipakai (`bekesahValidationHtml`, `bekesahValidationHeading`).
- Komentar: "Tulis komentar", maksimal 500 karakter (`bekesahCommentHint`, `bekesahCommentTooLong`).
- Reaksi: Suka, tahan tombol untuk pilih reaksi (`bekesahReactionLove`, `bekesahReactionHint`).
- Bagikan ulang: "Bagikan ulang", tetap ada tautan "Lihat Bekesah asli" (`bekesahRepost`, `bekesahOpenOriginal`). Bagikan ulang tidak memakai kuota 10 per jam (`repost-bekesah.use-case.ts`).

**Sudut cerita (satu sudut per episode):**
- A. **Halaman Bekesah isinya dari orang yang kamu ikuti (dipilih):** pertanyaan "kenapa kosong?" dijawab dengan langkah Ikuti, lalu fitur menulis dijelaskan.
- B. Sudut "Bekesah dan kuota 10 per jam": angka ini dipakai sebagai satu kalimat di bagian menulis, bukan judul.
- C. Sudut "Notifikasi Bekesah": dipakai sebagai satu kalimat, karena 33 sudah membahas lonceng.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ARMAN:` = lawan bicara dominan. `IBNUL:` = satu pertanyaan penutup. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ARMAN: Ketua, aku sudah buka Bekesah, kok kosong?
Muridku sekalian, Bekesah hanya muncul dari orang yang kamu ikuti.
Buka profil seseorang, lalu ketuk Ikuti.
ARMAN: Gampang, ya?
Gampang. Lalu atur Notifikasi Bekesah, supaya kamu dikabari.

IBNUL: Terus, bisa berhenti ikut?
Bisa. Ada konfirmasi dulu, Berhenti mengikuti?
ASKULU KULU!
PENONTON: Wooow!
Setelah mengikuti, tulisan mereka muncul di halaman Bekesah.

ARMAN: Aku mau nulis juga, Ketua.
Ketuk Tulis Bekesah. Boleh pakai #tag, huruf tebal, dan lokasi.
Teksnya maksimal empat ribu karakter.
Sepuluh Bekesah per jam, jadi tulis yang berbobot.
IBNUL: Bisa dibagikan ulang?
Bisa. Bagikan ulang tetap menunjuk ke Bekesah asli.

BETUL APA BETUL?
PENONTON: BETULLL!

ARMAN: Yang suka tulisanku, gimana?
Tahan tombol Suka untuk pilih reaksi, lalu tulis komentar, maksimal lima ratus karakter.
IBNUL: Komentarnya dibaca semua orang?
Komentar muncul di bawah tulisan, terbuka untuk semua pembaca.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ikuti orang yang tulisannya kamu suka, lalu lihat kabarnya tiap hari.
Mari hidupkan Bekesah di SambasKu bersama.
IBNUL: Siapa yang akan kamu ikuti pertama? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 34`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). **Ibnul** = suara lawan bicara 08 dan 09. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah ASKULU dan KEPROK cukup baris kosong. Ucapan: "ASKULU KULU" (as-ku-lu ku-lu), "SambasKu" (sam-bas-ku), "Bekesah" (be-ke-sah), "Notifikasi" normal.

```
Arman: [curious] Ketua, aku sudah buka BEKESAH, kok KOSONG?
Mamaguf: [warmly] Muridku sekalian, Bekesah hanya muncul dari orang yang kamu IKUTI.
Mamaguf: [teaching] Buka profil seseorang, lalu ketuk IKUTI.
Arman: [doubtful] Gampang, ya?
Mamaguf: [cheerful] Gampang. Lalu atur NOTIFIKASI BEKESAH, supaya kamu dikabari.

Ibnul: [curious] Terus, bisa berhenti ikut?
Mamaguf: [reassuring] Bisa. Ada konfirmasi dulu, BERHENTI MENGIKUTI?
Mamaguf: [shouting] ASKULU KULU!
Mamaguf: [excited] Setelah mengikuti, tulisan mereka muncul di halaman Bekesah.

Arman: [happy] Aku mau nulis juga, Ketua.
Mamaguf: [teaching] Ketuk TULIS BEKESAH. Boleh pakai #tag, huruf TEBAL, dan lokasi.
Mamaguf: [serious] Teksnya maksimal empat ribu karakter.
Mamaguf: [confident] Sepuluh Bekesah per jam, jadi tulis yang berbobot.
Ibnul: [curious] Bisa dibagikan ulang?
Mamaguf: [reassuring] Bisa. Bagikan ulang tetap menunjuk ke Bekesah ASLI.

Mamaguf: [shouting] BETUL APA BETUL? [long pause]

Arman: [curious] Yang suka tulisanku, gimana?
Mamaguf: [teaching] Tahan tombol SUKA untuk pilih reaksi, lalu tulis komentar, maksimal lima ratus karakter.
Ibnul: [curious] Komentarnya dibaca semua orang?
Mamaguf: [confident] Komentar muncul di bawah tulisan, terbuka untuk semua pembaca.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Ikuti orang yang tulisannya kamu suka, lalu lihat kabarnya tiap hari.
Mamaguf: [warmly] Mari hidupkan Bekesah di SambasKu bersama.
Ibnul: [playfully] Siapa yang akan kamu ikuti pertama? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_wow` setelah ASKULU KULU (reveal: tulisan mereka muncul setelah diikuti).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak tiga kalimat lawan bicara.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Arman** = `orang_4`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Ibnul** = `orang_5`.

1. **Arman** -> `orang_4`

```
Ketua, aku sudah buka bekesah, kok kosong?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, Bekesah hanya muncul dari orang yang kamu ikuti.
Buka profil seseorang, lalu ketuk ikuti.
```

3. **Arman** -> `orang_4`

```
Gampang, ya?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Gampang. Lalu atur notifikasi bekesah, supaya kamu dikabari.
```

5. **Ibnul** -> `orang_5`

```
Terus, bisa berhenti ikut?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bisa. Ada konfirmasi dulu, berhenti mengikuti?
Askulu kulu!
Setelah mengikuti, tulisan mereka muncul di halaman Bekesah.
```

7. **Arman** -> `orang_4`

```
Aku mau nulis juga, Ketua.
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Ketuk tulis bekesah. Boleh pakai #tag, huruf tebal, dan lokasi.
Teksnya maksimal empat ribu karakter.
Sepuluh Bekesah per jam, jadi tulis yang berbobot.
```

9. **Ibnul** -> `orang_5`

```
Bisa dibagikan ulang?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bisa. Bagikan ulang tetap menunjuk ke Bekesah asli.

Betul apa betul? ...
```

11. **Arman** -> `orang_4`

```
Yang suka tulisanku, gimana?
```

12. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tahan tombol suka untuk pilih reaksi, lalu tulis komentar, maksimal lima ratus karakter.
```

13. **Ibnul** -> `orang_5`

```
Komentarnya dibaca semua orang?
```

14. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Komentar muncul di bawah tulisan, terbuka untuk semua pembaca.

Keprok atuh!

Ikuti orang yang tulisannya kamu suka, lalu lihat kabarnya tiap hari.
Mari hidupkan Bekesah di SambasKu bersama.
```

15. **Ibnul** -> `orang_5`

```
Siapa yang akan kamu ikuti pertama? Tulis di komentar!
```
## Struktur dan visual (rencana)
Aturan 09 sampai 33, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py`. Profil dari `videos/20_level_gelar/input/profile_public.jpg` (sudah diblur di koleksi, dipakai apa adanya). Halaman Bekesah, kartu tulisan, dan form digambar ulang dari kode. Tidak ada rekaman baru.

Kode tata letak: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom. Hero berulang = **dua kartu orang** yang saling terhubung dengan garis; garis menyala saat diikuti.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ARMAN: Bekesah kok kosong? | `L1` poster | `navy` | Frame 0 bergerak: halaman Bekesah kosong dengan ikon kosong bergoyang; Duo Arman `think` + gelembung | (awal) | `whoosh`, `boing` |
| 2 | Hanya dari orang yang kamu ikuti; buka profil, ketuk Ikuti | `L6` UI zoom, `PIP` | `teal` | Profil dari `profile_public.jpg` dengan hitungan pengikut; jari telunjuk mengetuk tombol Ikuti | `match` (kartu profil jadi tombol) | `tap`, `pop` |
| 3 | ARMAN: gampang?; atur Notifikasi Bekesah | `L4` split | `plum` | Kiri: Arman `open` + gelembung; kanan: baris "Notifikasi Bekesah" dengan sakelar menyala | `whip` | `blip`, `tick` |
| 4 | IBNUL: bisa berhenti?; konfirmasi; ASKULU KULU! | `L3` kinetik | `sun` | `bigchip` "ASKULU KULU!" berdenyut; dialog konfirmasi "Berhenti mengikuti?" melayang lalu hilang | `cut` | `riser`, `chime`, `crowd_wow` |
| 5 | Setelah mengikuti, tulisan mereka muncul | `L2` layar penuh | `teal` | Halaman Bekesah digambar ulang: dua kartu tulisan muncul, garis dari profil menyala ke kartu | `stack` | `pop`, `tick` |
| 6 | ARMAN: aku mau nulis; tulis Bekesah, #tag, tebal, lokasi | `L6` UI zoom | `maroon` | Loupe ke form Tulis Bekesah: contoh "#tag" dan "**tebal**" tampil berwarna; ikon pin lokasi kecil | `glitch` | `scratch`, `tick` |
| 7 | Empat ribu karakter; sepuluh per jam; bagikan ulang | `L1` | `navy` | Penghitung "10 per jam" dengan bar yang terisi; kartu bagikan ulang dengan tautan "Lihat Bekesah asli" | `whip` | `tick`, `chime` |
| 8 | BETUL APA BETUL? + BETULLL! | `L3` | `teal` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Arman, Ibnul) | `sweep` | `sparkle`, `crowd_betul` |
| 9 | ARMAN: yang suka gimana?; tahan Suka; komentar 500 karakter | `L4` split | `plum` | Kiri: Arman `point` + gelembung; kanan: tombol Suka dengan pilihan reaksi melayang, lalu kolom komentar | `stack` | `pop`, `tick` |
| 10 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 11 | CTA: ikuti orang yang kamu suka; IBNUL: siapa yang diikuti pertama? | `L1` | `sun` | Dua kartu orang dengan garis menyala; kartu komentar dua tombol "Kawan lama" vs "Penulis baru" bergoyang bergantian; `loop` ke hook | `iris` | `swell` |

Transisi berurutan: (awal), match, whip, cut, stack, glitch, whip, sweep, stack, cut, iris. Tidak ada jenis sama berturut-turut; satu `match` dibawa objek (kartu profil jadi tombol). BETUL (beat 8) dan KEPROK (beat 10) berjarak satu beat isi (beat 9).

**Momen lucu (minimal 3, tersebar):** Arman "Bekesah kok kosong?" dengan ikon kosong bergoyang (beat 1), Arman "gampang, ya?" dengan jari telunjuk mengetuk Ikuti (beat 2), Ibnul "bisa berhenti?" dengan dialog konfirmasi yang lucu (beat 4), Arman "yang suka gimana?" dengan pilihan reaksi melayang (beat 9).

## Fakta dan sumbernya
| Klaim di naskah | Sumber |
|---|---|
| Tombol Ikuti, hitungan pengikut dan mengikuti | `profileFollowAction`, `profileFollowersLabel`, `profileFollowingLabel`, `profile_public.jpg` |
| Notifikasi Bekesah per profil | `profileFollowNotifyTitle`, `profileFollowNotifySubtitle` |
| Berhenti mengikuti dengan konfirmasi | `profileUnfollowConfirmTitle`, `profileUnfollowConfirmBody` |
| Feed hanya dari orang yang diikuti | `bekesahEmptyFollowing`, `list-following-bekesah.use-case.ts` |
| Teks maksimal 4000 karakter | `bekesahValidationBodyMax` |
| 10 Bekesah per jam | `BEKESAH_CREATE_QUOTA` = 10, `BEKESAH_CREATE_QUOTA_MS` = 60 menit (`bekesah.entity.ts`) |
| #tag dan **tebal** | `bekesahComposeHint` |
| Lokasi opsional dengan pin | `bekesahLocationAdd`, `bekesahLocationLabel` |
| Komentar maksimal 500 karakter | `bekesahCommentTooLong` |
| Reaksi Suka, tahan untuk pilih | `bekesahReactionLove`, `bekesahReactionHint` |
| Bagikan ulang menunjuk ke asli | `bekesahRepost`, `bekesahOpenOriginal`, `repost-bekesah.use-case.ts` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Profil dari koleksi:** `profile_public.jpg` (episode 20) dipakai apa adanya, dengan wajah sudah diblur di koleksi. Bekesah digambar ulang dari kode.
- **Tidak ada rekaman baru.** Kalau Tuan ingin layar asli Bekesah, screenshot Android bisa menggantikan gambar ulang.
- **Yang perlu Tuan siapkan: take ElevenLabs** (satu take utuh, atau per baris). Suara: **Mamaguf** = suara Gufron, **Arman** = suara 19, **Ibnul** = suara 08 dan 09.
- **Seruan `ASKULU KULU`** (dipakai di 24, 30, dan 34, sesuai permintaan Tuan).
- **Tidak ada aturan privasi Bekesah** yang dibahas. Naskah hanya menyebut yang ada di kode. Kalau Tuan ingin ajakan menjaga privasi (mis. lokasi), tambahkan satu kalimat.
- **Backsound:** `sambas_teladan.mp3`. Cek catatan 31 sampai 33 dulu: 33 memakai `sambas_kote_budaye.mp3`, 32 `sambas_teladan`. Kalau 32 sudah memakainya, ganti ke backsound lain yang belum dipakai.
- **Panjang:** target 82 sampai 88 dtk. Cek dengan `check_narasi.py`.

## Pola yang dipakai
- Hook = pertanyaan lawan bicara yang bingung ("Bekesah kok kosong?"), jawaban ditahan sampai titik balik.
- Penutup menyambung ke hook lewat pertanyaan orang yang akan diikuti (loop ke halaman kosong).
- Fitur dijelaskan sebagai alur (ikuti, muncul, tulis, reaksi), bukan daftar tombol.
