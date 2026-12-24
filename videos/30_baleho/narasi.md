---
episode: 30_baleho
judul: "Kotak kosong ini bisa kamu isi"
fitur: Baleho (baliho): tab ketiga berisi papan promosi 4 kolom x 6 baris; kotak Tersedia dipilih dengan ketuk satu kotak atau seret beberapa sekaligus (persegi panjang, sisi panjang maks 4 kotak, sisi pendek maks 2); pesan lewat Lanjut pesan, isi konten (satu atau beberapa gambar yang bergantian), pilih 1 sampai 30 hari, kode teman opsional; pesanan menunggu pengecekan lalu tayang setelah pembayaran; pemesanan lewat Android, iOS hanya melihat papan; slide kedua Ruang komunitas berisi pintasan gratis untuk warga
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 174
tempo_kata_per_detik: (belum, perkiraan 1,9 dengan speed 1.1, acuan 22)
audio: (belum, menunggu take ElevenLabs dari Tuan)
video: (belum)
backsound: sambas_teladan.mp3 (izin; bergilir: 23 sambas_teladan dipakai, 29 sambas_kote_budaye, 22 kapal_belon; pilih yang belum dipakai episode terakhir)
presenter: gufron
lawan: arman
pemeran: gufron (presenter), arman (lawan bicara dominan: bingung kenapa ada kotak kosong, khawatir iklan masuk kamus, lalu tertarik memasang usahanya), ibnul (satu pertanyaan penutup)
status: draf (butuh suara ElevenLabs dari Tuan; layar papan digambar ulang dari fakta kode, tanpa rekaman baru)
---

# Kotak kosong ini bisa kamu isi

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur **Baleho** (baliho, papan promosi) belum punya episode fitur sendiri: 14 hanya menyebutnya sebagai salah satu sumber dana. Episode ini membahas cara kerja papannya dari sisi pengguna. Drama episode = Arman melihat banyak kotak kosong dan curiga itu iklan yang menyelip di kamus, lalu dijawab: papan itu berdiri sendiri, bisa diisi siapa pun yang punya akun, dan ruang gratisnya ada di slide kedua. Seruan titik balik memakai `ASKOLI MAKOLI INA INA NYA` (dipakai sekali di 24).

## Brainstorming (bahan, tidak dibacakan)

**Kenapa fitur ini (riset 2026-12-24):**
- Baleho adalah tab ke-3 di bawah (`navBaleho`, urutan Home, Eksplorasi, Baleho, Kontribusi, Profil), dan belum pernah jadi episode fitur.
- Ada dua sisi di tab ini: papan promosi berbayar (slide 1, "Promosi") dan slide "Ruang komunitas" (slide 2, pintasan gratis). Episode ini memakai dua-duanya tanpa angka harga.
- Peringkat Mingguan (`balehoWeeklyLeaderboard*`, poin dari usulan) juga ada di tab ini. Kandidat episode 31, tidak dibahas di sini supaya satu episode satu sudut.

**Apa itu Baleho (kode dan ARB, 2026-12-24):**
- Papan: 4 kolom x 6 baris (`BalehoBoard.prototypeCols/Rows`). Sel kosong bertanda "Tersedia" (`balehoSlotAvailable`), sel yang sedang dipesan dan dicek bertanda "Dipesan" (`balehoSlotHeld`), kotak pesanan yang menunggu bertanda "Menunggu" (`balehoPendingBadge`).
- Mulai: tombol "Mulai Promosi" (`balehoEnterPickMode`), lalu "Ketuk atau seret sel kosong" (`balehoSelectionHint`).
- Bentuk: 1x1 default; sisi panjang maks 4 dan sisi pendek maks 2 (`docs/BALEHO.md` bagian 4). Area 3x3 ditolak.
- Form: Lanjut pesan, konten (`balehoContentSection`, `balehoFrameLabel` "Slide {n}"), hari tayang 1 sampai 30 (`balehoDaysLabel`, `_kMinDays` 1 dan `_kMaxDays` 30 di `baleho_book_page.dart`), kode teman opsional (`balehoReferralLabel`).
- Frame: satu booking bisa banyak gambar yang bergantian otomatis, 1 aksi per frame (`docs/BALEHO.md` bagian 6).
- Setelah konfirmasi: "Pesananmu masih menunggu pengecekan. Belum bisa dibuka publik." (`balehoPlacementPendingHint`). Tayang setelah verifikasi dan pembayaran selesai (`balehoPricingPointReach`).
- Platform: pemesanan hanya di Android (`BalehoRouter.bookingAvailable`, alasannya kebijakan toko iOS). iOS hanya menampilkan papan. Naskah menyebut ini supaya tidak menjanjikan pesan dari iPhone.
- Slide 2 "Ruang komunitas": "Ini ruang pengumuman komunitas di SambasKu. Isinya pintasan dan info untuk warga, disusun komunitas atau admin." (`balehoSlideInternalBody`). Naskah memendekkannya.
- Tarif tidak diucapkan: nilainya dari server dan bisa berubah. Tarif sudah dibahas di 14 secara umum.

**Sudut cerita (satu sudut per episode):**
- A. **Kotak kosong itu bisa kamu isi (dipilih):** cara kerja papan dari sisi pengguna, dengan kecurigaan "iklan masuk kamus" dijawab di awal.
- B. Sudut "papan milik warga, bukan iklan": terlalu dekat dengan 14 (dana) dan terdengar seperti pembelaan.
- C. Sudut "Peringkat Mingguan": lanjutan untuk episode 31.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ARMAN:` = lawan bicara dominan. `IBNUL:` = satu pertanyaan penutup. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ARMAN: Ketua, di tab Baleho ada banyak kotak kosong. Itu buat apa?
Muridku sekalian, itu papan Baleho, ruang promosi SambasKu.
ARMAN: Papan iklan? Jangan-jangan iklan nyelip di kamus?
Tenang. Kamus tetap bersih. Baleho berdiri sendiri.
IBNUL: Terus, siapa yang bisa pasang?

Siapa saja yang punya akun SambasKu, untuk usaha atau acara.
ASKOLI MAKOLI INA INA NYA!
PENONTON: Wooow!
Kotak kosong itu bisa kamu isi dengan promosimu sendiri.

Ketuk satu kotak kosong, atau seret beberapa sekaligus.
ARMAN: Bentuknya bebas, Ketua?
Bebas, asal persegi panjang. Sisi panjang paling banyak empat kotak, sisi pendek paling banyak dua.
Lalu pilih lama tayang, satu sampai tiga puluh hari.
Isi kontenmu, bisa beberapa gambar.
IBNUL: Pesannya lewat Android ya, Ketua?

Betul, lewat aplikasi Android. Di iPhone, papannya cuma bisa dilihat.
Pesanan dicek dulu. Tayang setelah pembayaran selesai.
BETUL APA BETUL?
PENONTON: BETULLL!

ARMAN: Yang gratis ada nggak?
Ada. Geser ke sisi kedua, Ruang komunitas.
Isinya pintasan dan info untuk warga.
ARMAN: Keren juga. Usahaku bisa nongol dong!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cek tab Baleho, lihat kotak mana yang masih kosong.
Mari ramaikan SambasKu bersama.
IBNUL: Kotak mana yang mau kamu isi? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 30`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). **Ibnul** = suara lawan bicara 08 dan 09. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah ASKOLI dan KEPROK cukup baris kosong. Ucapan: "ASKOLI MAKOLI INA INA NYA" (as-ko-li ma-ko-li i-na i-na nya), "SambasKu" (sam-bas-ku), "Baleho" (ba-le-ho), "Android" normal.

```
Arman: [curious] Ketua, di tab Baleho ada banyak kotak KOSONG. Itu buat apa?
Mamaguf: [excited] Muridku sekalian, itu papan BALEHO, ruang promosi SambasKu.
Arman: [doubtful] Papan iklan? Jangan-jangan iklan nyelip di KAMUS?
Mamaguf: [reassuring] Tenang. Kamus tetap BERSIH. Baleho berdiri SENDIRI.
Ibnul: [curious] Terus, siapa yang bisa pasang?

Mamaguf: [warmly] Siapa saja yang punya akun SambasKu, untuk usaha atau acara.
Mamaguf: [shouting] ASKOLI MAKOLI INA INA NYA!
Mamaguf: [excited] Kotak kosong itu bisa kamu isi dengan promosimu sendiri.

Mamaguf: [teaching] Ketuk satu kotak kosong, atau seret beberapa sekaligus.
Arman: [curious] Bentuknya bebas, Ketua?
Mamaguf: [confident] Bebas, asal PERSEGI PANJANG. Sisi panjang paling banyak empat kotak, sisi pendek paling banyak dua.
Mamaguf: [teaching] Lalu pilih lama tayang, satu sampai tiga puluh hari.
Mamaguf: [energetic] Isi kontenmu, bisa beberapa gambar.
Ibnul: [curious] Pesannya lewat ANDROID ya, Ketua?

Mamaguf: [reassuring] Betul, lewat aplikasi Android. Di iPhone, papannya cuma bisa DILIHAT.
Mamaguf: [serious] Pesanan dicek dulu. Tayang setelah pembayaran selesai.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]

Arman: [curious] Yang gratis ada nggak, Ketua?
Mamaguf: [warmly] Ada. Geser ke sisi kedua, RUANG KOMUNITAS.
Mamaguf: [teaching] Isinya pintasan dan info untuk warga.
Arman: [happy] Keren juga. Usahaku bisa nongol dong!

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Cek tab Baleho, lihat kotak mana yang masih KOSONG.
Mamaguf: [warmly] Mari ramaikan SambasKu bersama.
Ibnul: [playfully] Kotak mana yang mau kamu isi? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_wow` setelah ASKOLI MAKOLI INA INA NYA (reveal: kotak kosong bisa diisi).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak empat kalimat lawan bicara.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Arman** = `orang_4`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Ibnul** = `orang_5`.

1. **Arman** -> `orang_4`

```
Ketua, di tab Baleho ada banyak kotak kosong. Itu buat apa?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, itu papan baleho, ruang promosi SambasKu.
```

3. **Arman** -> `orang_4`

```
Papan iklan? Jangan-jangan iklan nyelip di kamus?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tenang. Kamus tetap bersih. Baleho berdiri sendiri.
```

5. **Ibnul** -> `orang_5`

```
Terus, siapa yang bisa pasang?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Siapa saja yang punya akun SambasKu, untuk usaha atau acara.
Askoli makoli ina ina nya!
Kotak kosong itu bisa kamu isi dengan promosimu sendiri.

Ketuk satu kotak kosong, atau seret beberapa sekaligus.
```

7. **Arman** -> `orang_4`

```
Bentuknya bebas, Ketua?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bebas, asal persegi panjang. Sisi panjang paling banyak empat kotak, sisi pendek paling banyak dua.
Lalu pilih lama tayang, satu sampai tiga puluh hari.
Isi kontenmu, bisa beberapa gambar.
```

9. **Ibnul** -> `orang_5`

```
Pesannya lewat android ya, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Betul, lewat aplikasi Android. Di iPhone, papannya cuma bisa dilihat.
Pesanan dicek dulu. Tayang setelah pembayaran selesai.
Betul apa betul? ...
```

11. **Arman** -> `orang_4`

```
Yang gratis ada nggak, Ketua?
```

12. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Ada. Geser ke sisi kedua, ruang komunitas.
Isinya pintasan dan info untuk warga.
```

13. **Arman** -> `orang_4`

```
Keren juga. Usahaku bisa nongol dong!
```

14. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Keprok atuh!

Cek tab Baleho, lihat kotak mana yang masih kosong.
Mari ramaikan SambasKu bersama.
```

15. **Ibnul** -> `orang_5`

```
Kotak mana yang mau kamu isi? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 29, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py`. Papan digambar ulang dari fakta kode (4x6, sel Tersedia, area persegi panjang, chip "Menunggu"). Logo tab bar dan ikon Baleho dari aset yang sudah ada (`mobile` ikon tab, sama seperti 14). Hero dari `videos/14_siapa_yang_bayar/input/baleho_weekly_hero.webp`. Tidak ada rekaman baru.

Kode tata letak: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom. Hero berulang = **papan 4x6** yang sel-selnya berubah dari kosong ke terisi.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ARMAN: banyak kotak kosong, itu buat apa? | `L1` poster | `navy` | Frame 0 bergerak: papan 4x6 penuh kotak kosong menyala satu per satu; Duo Arman `think` + gelembung | (awal) | `whoosh`, `pop` beruntun |
| 2 | ARMAN: iklan nyelip di kamus?; tenang, kamus bersih | `L4` split | `plum` | Kiri: Arman `think` + gelembung bertanda tanya; kanan: layar kamus bersih, papan Baleho terpisah di tab ketiga (ikon tab menyala) | `whip` | `boing`, `chime` kecil |
| 3 | Siapa yang bisa pasang; ASKOLI MAKOLI INA INA NYA! | `L3` kinetik | `sun` | `bigchip` "ASKOLI MAKOLI INA INA NYA!" berdenyut; kotak kosong pertama berubah jadi ikon usaha | `cut` | `riser`, `chime`, `crowd_wow` |
| 4 | Ketuk satu kotak atau seret beberapa | `L6` UI zoom, `PIP` | `teal` | Rekaman papan digambar ulang: jari telunjuk menyeret area 2x1 di papan; chip ukuran "2x1" muncul dan sel menyala | `match` (kotak jadi area) | `tap`, `pop` |
| 5 | ARMAN: bentuknya bebas?; persegi panjang, sisi panjang maks empat | `L2` layar penuh | `teal` | Grid pilihan dengan bingkai persegi panjang, lalu bingkai 4x1 dan 2x3 dicoba; kotak 3x3 dicoret silang | `stack` | `scratch`, `tick` |
| 6 | Lama tayang satu sampai tiga puluh hari; isi konten, bisa beberapa gambar | `L1` | `navy` | Form digambar ulang: slider hari (1 sampai 30) dan kolom konten dengan tiga thumbnail bergantian (auto-slide) | `whip` | `tick`, `blip` |
| 7 | IBNUL: pesannya lewat Android?; betul, di iPhone cuma dilihat | `L4` split | `maroon` | Kiri: Ibnul `point` + gelembung; kanan: dua ponsel kecil, Android dengan tombol pesan menyala, iPhone dengan papan abu-abu (hanya lihat) | `glitch` | `blip`, `tap` |
| 8 | Pesanan menunggu pengecekan, tayang setelah dibayar; BETUL APA BETUL? | `L3` | `sun` | Chip "Menunggu" di kotak pesanan, lalu kotak berubah jadi tayang; `betul()` dan kerumunan kepala karakter (tanpa Gufron, Arman, Ibnul) | `sweep` | `sparkle`, `crowd_betul` |
| 9 | ARMAN: yang gratis ada?; geser ke Ruang komunitas; pintasan dan info warga | `L6` UI zoom | `plum` | Loupe ke chip "Ruang komunitas" di slide kedua; papan kecil berisi pintasan (ikon sederhana, tanpa teks kecil) | `match` (chip jadi papan) | `pop`, `tick` |
| 10 | ARMAN: keren juga, usahaku bisa nongol dong! | `L4` split | `navy` | Kiri: Arman `open` + gelembung; kanan: kotak usaha Arman (ikon warung vektor) masuk ke sel kosong dengan kilau | `stack` | `sparkle`, `chime` |
| 11 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 12 | CTA: cek tab Baleho; ramaikan SambasKu; IBNUL: kotak mana? tulis di komentar! | `L1` | `sun` | Papan 4x6 dengan satu kotak berkedip; kartu komentar dua tombol "Kiri atas" vs "Kanan bawah" bergoyang bergantian; `loop` ke hook | `iris` | `swell` |

Transisi berurutan: (awal), whip, cut, match, stack, whip, glitch, sweep, match, stack, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (kotak, area, papan). BETUL (beat 8) dan KEPROK (beat 11) berjarak dua beat isi (beat 9 dan 10).

**Momen lucu (minimal 3, tersebar):** Arman "iklan nyelip di kamus?" (beat 2), Arman "bentuknya bebas?" dengan kotak 3x3 dicoret (beat 5), Ibnul "pesannya lewat Android?" dan iPhone abu-abu (beat 7), usaha Arman masuk ke kotak kosong (beat 10).

## Fakta dan sumbernya
| Klaim di naskah | Sumber |
|---|---|
| Tab ketiga: Home, Eksplorasi, Baleho, Kontribusi, Profil | `docs/BALEHO.md` bagian 2, `navBaleho` di `app_id.arb` |
| Papan 4 kolom x 6 baris | `mobile/lib/features/baleho/domain/baleho_models.dart` (`prototypeCols`, `prototypeRows`) |
| Bentuk persegi panjang, sisi panjang maks 4, sisi pendek maks 2 | `docs/BALEHO.md` bagian 4 |
| Lama tayang 1 sampai 30 hari | `baleho_book_page.dart` (`_kMinDays`, `_kMaxDays`) |
| Banyak gambar bergantian (frame) | `docs/BALEHO.md` bagian 6 |
| Pesanan menunggu pengecekan, tayang setelah verifikasi dan pembayaran | `balehoPlacementPendingHint`, `balehoPricingPointReach` |
| Pemesanan hanya Android, iOS hanya melihat papan | `BalehoRouter.bookingAvailable` (`baleho_router.dart`) |
| Ruang komunitas: pintasan dan info warga | `balehoSlideInternalBody` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Tanpa rekaman baru:** papan dan form digambar ulang dari fakta kode, seperti 22. Rekaman layar asli papan Baleho (Android) bisa ditambahkan nanti sebagai opsi, lihat `requirement.md`.
- **Yang perlu Tuan siapkan: take ElevenLabs** (satu take utuh, atau per baris). Suara: **Mamaguf** = suara Gufron, **Arman** = suara 19, **Ibnul** = suara 08 dan 09.
- **Tarif tidak diucapkan**, karena nilainya dari server dan bisa berubah. Kalau Tuan ingin angka, beri tahu sumbernya.
- **Platform:** naskah menyebut pemesanan lewat Android. Kalau Tuan mengubah kebijakan iOS, beri tahu supaya beat 7 ikut diubah.
- **Seruan titik balik `ASKOLI MAKOLI INA INA NYA`** (dipakai di 24 sekali). `MUS ALAS KAKI` dan `WA IYA KALI` belum dipakai sampai Tuan menjelaskan nuansanya.
- **Backsound:** `sambas_teladan.mp3` (izin, giliran).
- **Panjang:** target 82 sampai 88 dtk. Cek dengan `check_narasi.py`.

## Pola yang dipakai
- Hook = pertanyaan dari lawan bicara yang membuat penasaran ("itu buat apa?"), jawaban ditahan sampai titik balik.
- Penutup menyambung ke hook lewat pertanyaan kotak mana ("Kotak mana yang mau kamu isi?" lalu loop ke kotak kosong).
- Fitur dijelaskan sebagai alur (pilih, isi, pesan, tunggu pengecekan, tayang), bukan daftar tombol.
