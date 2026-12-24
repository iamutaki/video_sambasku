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

## Riset media sosial
Tanggal riset: 2026-12-25

| Sumber publik | Temuan dan kaitannya dengan penonton | Tagar pilihan |
|---|---|---|
| [YouTube, 3 Maret 2025](https://www.youtube.com/watch?v=BCVS7jGfgkU) | Tutorial aplikasi belajar bahasa membahas menu leaderboard. “Papan peringkat” merupakan padanan yang diusulkan sebagai tagar Indonesia. | #papanperingkat |
| [Reddit, r/duolingo](https://www.reddit.com/r/duolingo/comments/1r2vkbk/leaderboard_q/) | Dalam percakapan publik tentang aplikasi lain, pengguna bingung membandingkan poin profil dan skor kompetisi. Balasan menyoroti periode penghitungan. Gunakan kebingungan itu sebagai pembuka, tanpa meminjam aturan aplikasinya. | - |
| [YouTube, 27 Maret 2023](https://www.youtube.com/watch?v=Shac678W75k) | Penanda bahasa Sambas memperjelas bahasa yang dibantu para kontributor. | #bahasasambas |
| [YouTube, 24 November 2021](https://www.youtube.com/watch?v=8m-7pXMVRYg) | Judul membahas pelestarian bahasa daerah lewat kegiatan bersama. Frasa “bahasa daerah” menjadi usulan tagar untuk konteks kontribusi. | #bahasadaerah |

Arah caption: Pertanyaan tentang selisih poin di aplikasi belajar bahasa mengilhami contoh peringkat yang berubah saat berganti minggu. Jadwal reset dan lokasi Riwayat mengikuti aturan SambasKu. Tiga besar hanya ilustrasi. Penutup menawarkan target pribadi agar pemula juga bisa menjawab.

Rujukan yang dapat diperiksa berasal dari YouTube dan Reddit. Akses TikTok dan Facebook Reels terbatas. Hasil Instagram belum cukup untuk perbandingan. Contoh ini menunjukkan pilihan kata dan konteks, tanpa klaim tren terkini.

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

## File suara

[ElevenLabs](elevenlabs.txt) untuk dialog bertag. [VoiceStudio](voicestudio.txt) untuk teks bersih per giliran.

### Giliran VoiceStudio
| Baris di `voicestudio.txt` | Pembicara | Profil |
|---|---|---|
| 1 | Ibnul | `orang_5` |
| 4-5 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 8 | Arman | `orang_4` |
| 11 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 14 | Ibnul | `orang_5` |
| 17-20 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 23 | Arman | `orang_4` |
| 26 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 29 | Ibnul | `orang_5` |
| 32-33 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 36 | Arman | `orang_4` |
| 39 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 42 | Arman | `orang_4` |
| 45-50 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 53 | Ibnul | `orang_5` |

## Catatan rekaman

Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 31`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). **Ibnul** = suara lawan bicara 08 dan 09. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah MAKOLI dan KEPROK cukup baris kosong. Ucapan: "MAKOLI INA NAK NGAPAKANNYA" (ma-ko-li i-na nak nga-pa-kan-nya), "SambasKu" (sam-bas-ku), "Baleho" (ba-le-ho), "Peringkat Mingguan" normal.

### Suara penonton
- `crowd_wow` setelah MAKOLI INA NAK NGAPAKANNYA (reveal poin).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak empat kalimat lawan bicara.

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

## Teks unggahan (tidak dibacakan)

- Usulan cover · Senin, poinku ke mana?
- [Caption dan tagar siap salin](caption.txt)
- Komentar pertama · Bantu kamus bisa dimulai dari satu perbaikan arti kata yang kamu tahu.
- Kredit mengikuti rencana `sambas_kote_budaye.mp3`. Cocokkan dengan musik versi akhir sebelum unggah.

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
