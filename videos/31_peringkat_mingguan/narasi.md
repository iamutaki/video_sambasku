---
episode: 31_peringkat_mingguan
judul: "Siapa kontributor teratas minggu ini?"
fitur: Peringkat Mingguan (tab Baleho, slide kedua): podium tiga teratas dan daftar di bawahnya; poin dari usul kata baru (5), usul perbaikan (3), bonus usulan diterima (2), dan verifikasi tiap keputusan (2, khusus verifikator); usulan ditolak mencabut poinnya; verifikasi usul sendiri tidak dapat poin; reset tiap Senin 00.00 WIB dan minggu lalu tersimpan di Riwayat; peringkat 1 sampai 25 bisa membagikan posisinya ke feed
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 157
tempo_kata_per_detik: (belum, perkiraan 1,9 dengan speed 1.1, acuan 22)
audio: (belum, menunggu take ElevenLabs dari Tuan)
video: (belum)
backsound: sambas_kote_budaye.mp3 (izin; 29 sudah memakai, 30 sambas_teladan; pilih yang belum dipakai episode terakhir)
presenter: gufron
lawan: ibnul
pemeran: gufron (presenter), ibnul (lawan bicara dominan: merasa sudah banyak membantu dan penasaran posisinya), arman (bertanya soal poin ditolak dan reset, lalu semangat pamer posisi)
status: draf (butuh suara ElevenLabs dari Tuan; layar dari screenshot pencapaian yang sudah ada dan digambar ulang, tanpa rekaman baru)
---

# Siapa kontributor teratas minggu ini?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md), lanjutan dari 30 (Baleho) lewat slide kedua tab Baleho. Fitur **Peringkat Mingguan** belum punya episode sendiri: 20 hanya menyebut lencana Sepuluh Besar Mingguan dan Juara Mingguan. Drama episode = Ibnul merasa sudah banyak membantu kamus dan penasaran posisinya, lalu Arman bertanya soal aturan poin, dan penutupnya adu pamer posisi di feed. Seruan titik balik memakai `MAKOLI INA NAK NGAPAKANNYA` (belum pernah dipakai di episode lain).

## Brainstorming (bahan, tidak dibacakan)

**Kenapa fitur ini (riset 2026-12-24):**
- Peringkat Mingguan ada di tab Baleho (`balehoWeeklyLeaderboardTitle`, "Peringkat Mingguan"), dan 30 baru membahas papan promosi. Sudut papan peringkat belum pernah jadi episode.
- Hubungan dengan episode lain: 20 membahas level dan lencana (Sepuluh Besar Mingguan, Juara Mingguan), 22 dan 23 membahas usulan dan verifikasi. 31 menjelaskan dari mana angka peringkat itu datang.

**Apa itu Peringkat Mingguan (kode dan ARB, 2026-12-24):**
- Podium: tiga teratas (`balehoLeaderboardPodiumTitle`, `LeaderboardPodiumSection`), daftar peringkat 4 dan seterusnya di bawahnya (`weekly_leaderboard_list.dart`).
- Poin (`api/src/modules/leaderboard/domain/utils/iso-week.ts`, sama dengan `balehoPointsGuide*` di aplikasi): usul kata baru +5 (`LEADERBOARD_CREATE_SUBMIT_POINTS`), usul perbaikan +3 (`LEADERBOARD_EDIT_SUBMIT_POINTS`), bonus +2 kalau usulan disetujui atau dikoreksi verifikator (`LEADERBOARD_APPROVE_POINTS`), verifikator +2 tiap keputusan terima atau tolak (`LEADERBOARD_VERIFICATION_POINTS`).
- Aturan adil: usulan ditolak tidak dapat poin dan poinnya ikut dicabut; memverifikasi usul sendiri tidak dapat poin; akun sistem tidak ikut peringkat (`balehoPointsGuideRule*`).
- Reset: skor di-reset tiap Senin 00:00 WIB, minggu yang sudah lewat dibekukan di tab Riwayat (`balehoPointsGuideRuleReset`).
- Bagikan: peringkat 1 sampai 25 bisa membagikan posisi ke feed (`LEADERBOARD_SHARE_MAX_RANK` = 25, `balehoLeaderboardShareCta`).
- Tabel poin dan contoh hitungan ada di halaman "Cara dapat poin" (`baleho_leaderboard_points_page.dart`). Angkanya di naskah ini diambil dari konstanta, bukan dari teks layar.

**Sudut cerita (satu sudut per episode):**
- A. **Dari mana poin datang, dan kenapa adil (dipilih):** aturan poin dijelaskan lewat pertanyaan lawan bicara, lalu penutup pamer posisi.
- B. Sudut "lencana Sepuluh Besar": sudah ada di 20 (pencapaian), tidak diulang.
- C. Sudut "podium hanya tiga": terlalu sempit, dipakai sebagai satu kalimat.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `IBNUL:` = lawan bicara dominan. `ARMAN:` = pertanyaan pendukung. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

IBNUL: Ketua, minggu ini aku sudah banyak bantu kamus. Aku peringkat berapa?
Tenang, Ibnul. Kita lihat papan Peringkat Mingguan.
Muridku sekalian, buka tab Baleho, lalu pilih Peringkat Mingguan.
ARMAN: Yang di atas itu siapa, Ketua?
Tiga teratas tampil di podium. Sisanya ada di daftar di bawahnya.
IBNUL: Poinnya dari mana aja?

Usul kata baru dapat 5 poin. Usul perbaikan kata dapat 3 poin.
Usulan yang diterima dapat bonus 2 poin.
MAKOLI INA NAK NGAPAKANNYA!
PENONTON: Wooow!
Verifikator yang memutuskan terima atau tolak juga dapat 2 poin.

ARMAN: Kalau usulanku ditolak, poinnya gimana?
Ikut dicabut. Jadi tulis yang benar-benar kamu tahu.
IBNUL: Verifikasi usul sendiri dapat poin nggak?
Tidak. Biar adil.
BETUL APA BETUL?
PENONTON: BETULLL!

ARMAN: Papannya direset kapan?
Setiap Senin pukul 00.00 WIB. Minggu lalu tetap tersimpan di Riwayat.
ARMAN: Yang peringkat 1 sampai 25 bisa pamer, dong!
Betul, posisinya bisa dibagikan ke feed.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cek Peringkat Mingguan, lihat posisimu minggu ini.
Mari bantu kamus Sambas setiap hari.
IBNUL: Kamu masuk papan minggu ini? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 31`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). **Ibnul** = suara lawan bicara 08 dan 09. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah MAKOLI dan KEPROK cukup baris kosong. Ucapan: "MAKOLI INA NAK NGAPAKANNYA" (ma-ko-li i-na nak nga-pa-kan-nya), "SambasKu" (sam-bas-ku), "Baleho" (ba-le-ho), "Peringkat Mingguan" normal.

```
Ibnul: [frustrated] Ketua, minggu ini aku sudah banyak bantu kamus. Aku peringkat BERAPA?
Mamaguf: [reassuring] Tenang, Ibnul. Kita lihat papan PERINGKAT MINGGUAN.
Mamaguf: [warmly] Muridku sekalian, buka tab BALEHO, lalu pilih PERINGKAT MINGGUAN.
Arman: [curious] Yang di atas itu siapa, Ketua?
Mamaguf: [teaching] Tiga teratas tampil di PODIUM. Sisanya ada di daftar di bawahnya.
Ibnul: [curious] Poinnya dari mana aja?

Mamaguf: [teaching] Usul kata baru dapat LIMA poin. Usul perbaikan kata dapat TIGA poin.
Mamaguf: [confident] Usulan yang diterima dapat BONUS dua poin.
Mamaguf: [shouting] MAKOLI INA NAK NGAPAKANNYA!
Mamaguf: [excited] Verifikator yang memutuskan terima atau tolak juga dapat dua poin.

Arman: [worried] Kalau usulanku DITOLAK, poinnya gimana?
Mamaguf: [serious] Ikut DICABUT. Jadi tulis yang benar-benar kamu tahu.
Ibnul: [curious] Verifikasi usul sendiri dapat poin nggak?
Mamaguf: [reassuring] Tidak. Biar ADIL.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]

Arman: [curious] Papannya direset kapan, Ketua?
Mamaguf: [teaching] Setiap Senin pukul nol nol WIB. Minggu lalu tetap tersimpan di Riwayat.
Arman: [happy] Yang peringkat satu sampai dua puluh lima bisa PAMER, dong!
Mamaguf: [confident] Betul, posisinya bisa dibagikan ke feed.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Cek Peringkat Mingguan, lihat posisimu minggu ini.
Mamaguf: [warmly] Mari bantu kamus Sambas setiap hari.
Ibnul: [playfully] Kamu masuk papan minggu ini? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_wow` setelah MAKOLI INA NAK NGAPAKANNYA (reveal poin).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak empat kalimat lawan bicara.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Ibnul** = `orang_5`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Arman** = `orang_4`.

1. **Ibnul** -> `orang_5`

```
Ketua, minggu ini aku sudah banyak bantu kamus. Aku peringkat berapa?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tenang, Ibnul. Kita lihat papan peringkat mingguan.
Muridku sekalian, buka tab baleho, lalu pilih peringkat mingguan.
```

3. **Arman** -> `orang_4`

```
Yang di atas itu siapa, Ketua?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tiga teratas tampil di podium. Sisanya ada di daftar di bawahnya.
```

5. **Ibnul** -> `orang_5`

```
Poinnya dari mana aja?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Usul kata baru dapat lima poin. Usul perbaikan kata dapat tiga poin.
Usulan yang diterima dapat bonus dua poin.
Makoli ina nak ngapakannya!
Verifikator yang memutuskan terima atau tolak juga dapat dua poin.
```

7. **Arman** -> `orang_4`

```
Kalau usulanku ditolak, poinnya gimana?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Ikut dicabut. Jadi tulis yang benar-benar kamu tahu.
```

9. **Ibnul** -> `orang_5`

```
Verifikasi usul sendiri dapat poin nggak?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tidak. Biar adil.
Betul apa betul? ...
```

11. **Arman** -> `orang_4`

```
Papannya direset kapan, Ketua?
```

12. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Setiap Senin pukul nol nol wib. Minggu lalu tetap tersimpan di Riwayat.
```

13. **Arman** -> `orang_4`

```
Yang peringkat satu sampai dua puluh lima bisa pamer, dong!
```

14. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Betul, posisinya bisa dibagikan ke feed.

Keprok atuh!

Cek Peringkat Mingguan, lihat posisimu minggu ini.
Mari bantu kamus Sambas setiap hari.
```

15. **Ibnul** -> `orang_5`

```
Kamu masuk papan minggu ini? Tulis di komentar!
```
## Struktur dan visual (rencana)
Aturan 09 sampai 30, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py`. Hero: `baleho_weekly_hero.webp` (dari 14, sudah di koleksi) dan lencana podium dari `videos/20_level_gelar/input/pencapaian_list.jpg` (lencana Sepuluh Besar Mingguan dan Juara Mingguan). Papan dan kartu poin digambar ulang dari fakta kode. Tidak ada rekaman baru.

Kode tata letak: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom. Hero berulang = **podium** yang naik tiap kali ada poin masuk.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | IBNUL: aku peringkat berapa? | `L1` poster | `navy` | Frame 0 bergerak: podium tiga kotak kosong dengan tanda tanya; Duo Ibnul `shock` + gelembung | (awal) | `whoosh`, `boing` |
| 2 | Buka tab Baleho, pilih Peringkat Mingguan | `L6` UI zoom, `PIP` | `teal` | Tab Baleho menyala di bar bawah, chip "Peringkat Mingguan" disorot dengan jari telunjuk | `match` (tab jadi podium) | `tap`, `pop` |
| 3 | ARMAN: yang di atas siapa?; tiga teratas di podium | `L4` split | `plum` | Kiri: Arman `think` + gelembung; kanan: podium 1-2-3 dengan lencana dari `pencapaian_list.jpg` naik satu per satu | `whip` | `blip`, `chime` kecil |
| 4 | Poin: kata baru 5, perbaikan 3, bonus 2 | `L2` layar penuh | `teal` | Tabel poin digambar ulang: tiga baris dengan angka besar (+5, +3, +2) muncul dari bawah | `stack` | `tick`, `pop` beruntun |
| 5 | MAKOLI INA NAK NGAPAKANNYA!; verifikator dapat dua poin | `L3` kinetik | `sun` | `bigchip` "MAKOLI INA NAK NGAPAKANNYA!" berdenyut; chip "+2" berjatuhan ke kartu verifikator | `cut` | `riser`, `chime`, `crowd_wow` |
| 6 | ARMAN: ditolak, poinnya gimana?; ikut dicabut | `L6` UI zoom | `maroon` | Loupe ke baris "Ditolak" dengan chip "-2" keluar dari bilah poin | `glitch` | `scratch`, `thud` |
| 7 | IBNUL: verifikasi sendiri dapat poin?; tidak, biar adil | `L1` | `navy` | Ibnul `think` + gelembung; kartu "Usul sendiri" dicoret silang, lalu timbangan seimbang (ikon vektor) | `whip` | `boing`, `sparkle` |
| 8 | BETUL APA BETUL? + BETULLL! | `L3` | `teal` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Ibnul, Arman) | `sweep` | `sparkle`, `crowd_betul` |
| 9 | ARMAN: direset kapan?; tiap Senin, minggu lalu di Riwayat | `L4` split | `plum` | Kiri: Arman `point` + gelembung; kanan: kalender mingguan, panah mundur ke kartu "Riwayat" | `stack` | `pop`, `tick` |
| 10 | ARMAN: bisa pamer, dong!; feed | `L6` UI zoom | `navy` | Loupe ke tombol "Bagikan posisiku ke feed" dengan lencana peringkat satu; kartu feed kecil meluncur keluar | `match` (tombol jadi kartu feed) | `whoosh`, `pop` |
| 11 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 12 | CTA: cek Peringkat Mingguan; IBNUL: masuk papan? tulis di komentar! | `L1` | `sun` | Podium dengan satu kotak kosong menyala; kartu komentar dua tombol "Masuk" vs "Belum" bergoyang bergantian; `loop` ke hook | `iris` | `swell` |

Transisi berurutan: (awal), match, whip, stack, cut, glitch, whip, sweep, stack, match, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (tab, tombol, podium). BETUL (beat 8) dan KEPROK (beat 11) berjarak dua beat isi (beat 9 dan 10).

**Momen lucu (minimal 3, tersebar):** Ibnul "aku peringkat berapa?" dengan podium kosong (beat 1), chip "-2" saat usulan ditolak (beat 6), kartu "Usul sendiri" dicoret (beat 7), Arman "bisa pamer, dong!" (beat 10).

## Fakta dan sumbernya
| Klaim di naskah | Sumber |
|---|---|
| Tab Baleho, slide Peringkat Mingguan | `balehoWeeklyLeaderboardTitle` di `app_id.arb`, `baleho_weekly_leaderboard_page.dart` |
| Podium tiga teratas | `balehoLeaderboardPodiumTitle`, `LeaderboardPodiumSection` (`weekly_leaderboard_list.dart`) |
| Usul kata baru 5, perbaikan 3, bonus 2, verifikator 2 | `api/src/modules/leaderboard/domain/utils/iso-week.ts` |
| Ditolak mencabut poin; verifikasi sendiri tidak dapat poin | `balehoPointsGuideRuleRejected`, `balehoPointsGuideRuleSelfVerify` |
| Reset Senin 00.00 WIB; Riwayat | `balehoPointsGuideRuleReset` |
| Bagikan posisi peringkat 1 sampai 25 | `LEADERBOARD_SHARE_MAX_RANK` = 25, `balehoLeaderboardShareCta` |
| Lencana Sepuluh Besar Mingguan, Juara Mingguan | `videos/20_level_gelar/input/pencapaian_list.jpg` (koleksi 20) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Tanpa rekaman baru:** papan dan kartu poin digambar ulang dari fakta kode. Lencana memakai screenshot yang sudah ada.
- **Yang perlu Tuan siapkan: take ElevenLabs** (satu take utuh, atau per baris). Suara: **Mamaguf** = suara Gufron, **Arman** = suara 19, **Ibnul** = suara 08 dan 09.
- **Angka poin dari konstanta kode**, bukan dari layar. Kalau Tuan mengubah konstanta di API, naskah ikut diubah.
- **Seruan titik balik `MAKOLI INA NAK NGAPAKANNYA`** (belum pernah dipakai). `MUS ALAS KAKI` dan `WA IYA KALI` belum dipakai sampai Tuan menjelaskan nuansanya.
- **Backsound:** `sambas_kote_budaye.mp3` (izin, giliran).
- **Panjang:** target 82 sampai 88 dtk. Cek dengan `check_narasi.py`.

## Pola yang dipakai
- Hook = pertanyaan lawan bicara yang penasaran ("aku peringkat berapa?"), jawaban aturan poin ditahan sampai titik balik.
- Penutup menyambung ke hook lewat pertanyaan papan ("Kamu masuk papan minggu ini?", loop ke podium kosong).
- Fitur dijelaskan sebagai sebab akibat (usul, poin, peringkat, reset), bukan daftar tombol.
