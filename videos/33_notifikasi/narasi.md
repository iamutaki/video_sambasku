---
episode: 33_notifikasi
judul: "Usulanmu disetujui, kamu tahu nggak?"
fitur: Notifikasi (ikon lonceng dengan jumlah belum dibaca, daftar kabar): status usulan Disetujui, Ditolak, Dikoreksi; vote, komentar, balasan, pengikut baru; Baleho disetujui, ditolak, hampir berakhir; pengumuman; Tandai semua telah dibaca; hanya untuk akun yang sudah masuk; belum ada notifikasi sampai usulan ditinjau
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 155
tempo_kata_per_detik: (belum, perkiraan 1,9 dengan speed 1.1, acuan 22)
audio: (belum, menunggu take ElevenLabs dari Tuan)
video: (belum)
backsound: sambas_kote_budaye.mp3 (izin; 31 sudah memakai, 30 sambas_teladan; pilih yang belum dipakai episode terakhir)
presenter: gufron
lawan: enggar
pemeran: gufron (presenter), enggar (lawan bicara dominan: usulan kata sudah disetujui tapi baru tahu tiga hari kemudian, cemas lalu lega), ibnul (satu pertanyaan penutup)
status: draf (butuh suara ElevenLabs dari Tuan; layar lonceng dan daftar digambar ulang dari kode, tanpa rekaman baru)
---

# Usulanmu disetujui, kamu tahu nggak?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur **Notifikasi** belum pernah jadi episode fitur, padahal 29 (Kontribusi Saya) dan 31 menyebut Profil > Aktivitas saya > Notifikasi. Drama episode = Enggar baru tahu usulannya disetujui tiga hari kemudian, lalu ditunjukkan bahwa kabar seperti itu muncul di lonceng. Seruan titik balik memakai `MAQOLI INA`.

## Brainstorming (bahan, tidak dibacakan)

**Kenapa fitur ini (riset 2026-12-24):**
- Notifikasi belum punya episode, dan 29 menjanjikan kabar status usulan yang tidak dijelaskan di sana. Episode ini mengisi bagian itu.
- Tidak ada screenshot notifikasi di koleksi. Layar digambar ulang dari teks dan kode, seperti 22 dan 30.
- Sudut lain (Vote, Komentar, Pengikut baru) hanya disebut sebagai daftar jenis kabar, tidak dibahas satu per satu.

**Apa itu Notifikasi (ARB dan kode, 2026-12-24):**
- Ikon lonceng dengan jumlah belum dibaca (`notificationBellUnreadSemantics`), judul "Notifikasi" (`notificationTitle`).
- Kosong: "Belum ada notifikasi" dengan "Status usulan yang sudah direview akan muncul di sini." (`notificationEmpty`, `notificationEmptyBody`).
- Hanya untuk akun yang masuk (`notificationLoginRequired`: "Masuk dulu untuk melihat notifikasi").
- Jenis kabar: Disetujui, Ditolak, Dikoreksi (`notificationTypeApproved/Rejected/Corrected`), Vote, Komentar, Balasan, Pengikut baru (`notificationTypeUserFollowed`), Pengumuman, Baleho disetujui, ditolak, dan hampir berakhir (`notificationTypeBalehoEndingSoon`).
- Tindakan: Tandai semua telah dibaca (`notificationMarkAllRead`), Buka, Salin tautan, Lihat gambar.
- Labelnya di `mobile/lib/features/notification/presentation/notification_labels.dart`.

**Sudut cerita (satu sudut per episode):**
- A. **Kabar usulanmu muncul di lonceng (dipilih):** pengalaman umum menunggu hasil tanpa tahu, dijawab dengan jenis kabar dan tandai dibaca.
- B. Sudut "notifikasi Baleho": sudah ada di 30 sebagai kabar, dan 30 belum menjelaskannya. Hanya satu kalimat di naskah.
- C. Sudut "matikan notifikasi": tidak ada pengaturan notifikasi di koleksi kode yang sudah dicek, jadi tidak dipakai.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ENGGAR:` = lawan bicara dominan. `IBNUL:` = satu pertanyaan penutup. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ENGGAR: Ketua, usulan kataku sudah disetujui, tapi aku baru tahu tiga hari kemudian.
Muridku sekalian, makanya ada ikon lonceng.
ENGGAR: Lonceng? Ada angka di situ, ya?
Angka itu jumlah kabar yang belum dibaca. Ketuk, lalu lihat daftarnya.
IBNUL: Isinya apa saja?

Usulanmu disetujui, ditolak, atau dikoreksi, semuanya masuk di sini.
MAQOLI INA!
PENONTON: Wooow!
Ada juga vote, komentar, balasan, dan pengikut baru.
Jadi kamu tidak perlu terus mengecek satu per satu.

ENGGAR: Kalau usulanku ditolak?
Notifikasinya tetap datang.
Usulanmu tetap tercatat di Kontribusi Saya.
ENGGAR: Lega deh.
Tandai semua telah dibaca, supaya angkanya kembali kosong.
IBNUL: Berarti aku tidak akan ketinggalan lagi, ya?
BETUL APA BETUL?
PENONTON: BETULLL!

ENGGAR: Baleho juga ada kabarnya?
Ada. Baleho disetujui, ditolak, atau hampir berakhir, semuanya lewat lonceng juga.
IBNUL: Hampir berakhir? Biar tidak kelewatan.
ENGGAR: Oke, aku mau masuk akun dulu supaya kabarnya sampai.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cek lonceng di aplikasi, lalu lihat kabar apa yang menunggumu.
Mari ikuti perkembangan kamus Sambas bersama SambasKu.
IBNUL: Kabar apa yang paling kamu tunggu? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 33`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Enggar** = kalem dan sopan (suara yang sama dengan 16). **Ibnul** = suara lawan bicara 08 dan 09. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah MAQOLI dan KEPROK cukup baris kosong. Ucapan: "MAQOLI INA" (ma-qo-li i-na), "SambasKu" (sam-bas-ku), "Baleho" (ba-le-ho), "Notifikasi" normal.

```
Enggar: [worried] Ketua, usulan kataku sudah DISETUJUI, tapi aku baru tahu tiga hari kemudian.
Mamaguf: [warmly] Muridku sekalian, makanya ada ikon LONCENG.
Enggar: [curious] Lonceng? Ada angka di situ, ya?
Mamaguf: [teaching] Angka itu jumlah kabar yang belum dibaca. Ketuk, lalu lihat daftarnya.
Ibnul: [curious] Isinya apa saja?

Mamaguf: [confident] Usulanmu disetujui, ditolak, atau dikoreksi, semuanya masuk di sini.
Mamaguf: [shouting] MAQOLI INA!
Mamaguf: [excited] Ada juga vote, komentar, balasan, dan pengikut baru.
Mamaguf: [reassuring] Jadi kamu tidak perlu terus mengecek satu per satu.

Enggar: [worried] Kalau usulanku DITOLAK?
Mamaguf: [reassuring] Notifikasinya tetap datang.
Mamaguf: [teaching] Usulanmu tetap tercatat di Kontribusi Saya.
Enggar: [relieved] Lega deh.
Mamaguf: [teaching] Tandai semua telah DIBACA, supaya angkanya kembali kosong.
Ibnul: [playfully] Berarti aku tidak akan ketinggalan lagi, ya?
Mamaguf: [shouting] BETUL APA BETUL? [long pause]

Enggar: [curious] Baleho juga ada kabarnya?
Mamaguf: [teaching] Ada. Baleho disetujui, ditolak, atau hampir berakhir, semuanya lewat lonceng juga.
Ibnul: [curious] Hampir berakhir? Biar tidak kelewatan.
Enggar: [happy] Oke, aku mau masuk akun dulu supaya kabarnya sampai.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Cek lonceng di aplikasi, lalu lihat kabar apa yang menunggumu.
Mamaguf: [warmly] Mari ikuti perkembangan kamus Sambas bersama SambasKu.
Ibnul: [playfully] Kabar apa yang paling kamu tunggu? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_wow` setelah MAQOLI INA (reveal: semua kabar masuk di satu tempat).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak tiga kalimat lawan bicara.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Enggar** = `orang_2`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Ibnul** = `orang_5`.

1. **Enggar** -> `orang_2`

```
Ketua, usulan kataku sudah disetujui, tapi aku baru tahu tiga hari kemudian.
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, makanya ada ikon lonceng.
```

3. **Enggar** -> `orang_2`

```
Lonceng? Ada angka di situ, ya?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Angka itu jumlah kabar yang belum dibaca. Ketuk, lalu lihat daftarnya.
```

5. **Ibnul** -> `orang_5`

```
Isinya apa saja?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Usulanmu disetujui, ditolak, atau dikoreksi, semuanya masuk di sini.
Maqoli ina!
Ada juga vote, komentar, balasan, dan pengikut baru.
Jadi kamu tidak perlu terus mengecek satu per satu.
```

7. **Enggar** -> `orang_2`

```
Kalau usulanku ditolak?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Notifikasinya tetap datang.
Usulanmu tetap tercatat di Kontribusi Saya.
```

9. **Enggar** -> `orang_2`

```
Lega deh.
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tandai semua telah dibaca, supaya angkanya kembali kosong.
```

11. **Ibnul** -> `orang_5`

```
Berarti aku tidak akan ketinggalan lagi, ya?
```

12. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Betul apa betul? ...
```

13. **Enggar** -> `orang_2`

```
Baleho juga ada kabarnya?
```

14. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Ada. Baleho disetujui, ditolak, atau hampir berakhir, semuanya lewat lonceng juga.
```

15. **Ibnul** -> `orang_5`

```
Hampir berakhir? Biar tidak kelewatan.
```

16. **Enggar** -> `orang_2`

```
Oke, aku mau masuk akun dulu supaya kabarnya sampai.
```

17. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Keprok atuh!

Cek lonceng di aplikasi, lalu lihat kabar apa yang menunggumu.
Mari ikuti perkembangan kamus Sambas bersama SambasKu.
```

18. **Ibnul** -> `orang_5`

```
Kabar apa yang paling kamu tunggu? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 32, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py`. Tidak ada screenshot notifikasi di koleksi, jadi lonceng dan daftar digambar ulang dari teks dan kode. Tidak ada rekaman baru.

Kode tata letak: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom. Hero berulang = **lonceng** dengan angka yang turun tiap kabar dibaca.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ENGGAR: disetujui, tapi baru tahu tiga hari kemudian | `L1` poster | `navy` | Frame 0 bergerak: lonceng besar bergoyang dengan angka "3" yang berkedip; Duo Enggar `shock` + gelembung | (awal) | `whoosh`, `boing` |
| 2 | Muridku sekalian, ikon lonceng; angka itu kabar belum dibaca | `L6` UI zoom, `PIP` | `teal` | Ikon lonceng di header disorot dengan jari telunjuk; angka berkurang dari 3 ke 0 | `match` (lonceng jadi daftar) | `tap`, `tick` |
| 3 | IBNUL: isinya apa saja?; disetujui, ditolak, dikoreksi | `L4` split | `plum` | Kiri: Ibnul `think` + gelembung; kanan: daftar kabar digambar ulang dengan tiga baris status (Disetujui, Ditolak, Dikoreksi) | `whip` | `blip`, `pop` |
| 4 | MAQOLI INA! (vote, komentar, balasan, pengikut baru) | `L3` kinetik | `sun` | `bigchip` "MAQOLI INA!" berdenyut; ikon vote, komentar, balasan, dan pengikut berjatuhan ke lonceng | `cut` | `riser`, `chime`, `crowd_wow` |
| 5 | ENGGAR: kalau ditolak? notifikasinya tetap datang; lega | `L6` UI zoom | `maroon` | Loupe ke baris "Ditolak" di daftar kabar; kabar itu tetap ada di daftar, tidak hilang | `glitch` | `scratch`, `sparkle` |
| 6 | Tandai semua telah dibaca; angka kembali kosong; IBNUL: tidak ketinggalan lagi | `L1` | `navy` | Tombol "Tandai semua telah dibaca" ditekan; lonceng kembali tanpa angka dan Ibnul `laugh` | `whip` | `tap`, `chime` |
| 7 | BETUL APA BETUL? + BETULLL! | `L3` | `teal` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Enggar, Ibnul) | `sweep` | `sparkle`, `crowd_betul` |
| 8 | ENGGAR: Baleho juga ada kabarnya?; disetujui, ditolak, hampir berakhir | `L4` split | `plum` | Kiri: Enggar `open` + gelembung; kanan: baris Baleho dengan ikon papan (vektor) dan tiga status kecil | `stack` | `pop`, `tick` |
| 9 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 10 | CTA: cek lonceng; ikuti perkembangan kamus; IBNUL: kabar apa yang kamu tunggu? | `L1` | `sun` | Lonceng besar dengan angka "1" berkedip; kartu komentar dua tombol "Usulan" vs "Baleho" bergoyang bergantian; `loop` ke hook | `iris` | `swell` |

Transisi berurutan: (awal), match, whip, cut, glitch, whip, sweep, stack, cut, iris. Tidak ada jenis sama berturut-turut; satu `match` dibawa objek (lonceng jadi daftar). BETUL (beat 7) dan KEPROK (beat 9) berjarak satu beat isi (beat 8).

**Momen lucu (minimal 3, tersebar):** Enggar "lonceng? ada angka?" (beat 2), ikon vote dan komentar berjatuhan ke lonceng (beat 4), Ibnul "tidak ketinggalan lagi" dengan angka kembali kosong (beat 6), penutup kabar apa yang kamu tunggu (beat 10).

## Fakta dan sumbernya
| Klaim di naskah | Sumber |
|---|---|
| Ikon lonceng dengan jumlah belum dibaca | `notificationBellUnreadSemantics` |
| Judul Notifikasi | `notificationTitle` |
| Kosong: status usulan yang sudah direview muncul di sini | `notificationEmpty`, `notificationEmptyBody` |
| Hanya untuk akun yang masuk | `notificationLoginRequired` |
| Disetujui, Ditolak, Dikoreksi | `notificationTypeApproved`, `notificationTypeRejected`, `notificationTypeCorrected` |
| Vote, komentar, balasan, pengikut baru | `notificationTypeVote`, `notificationTypeComment`, `notificationTypeUserFollowed` |
| Baleho disetujui, ditolak, hampir berakhir | `notificationTypeBalehoApproved`, `notificationTypeBalehoRejected`, `notificationTypeBalehoEndingSoon` |
| Tandai semua telah dibaca | `notificationMarkAllRead` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Tanpa rekaman baru:** tidak ada screenshot notifikasi di koleksi. Lonceng dan daftar digambar ulang dari teks dan kode. Posisi ikon lonceng di header belum saya cek, jadi naskah hanya menyebut "ikon lonceng".
- **Kalau Tuan punya screenshot notifikasi,** beri tahu saya dan beat 2 dan 3 bisa memakainya.
- **Yang perlu Tuan siapkan: take ElevenLabs** (satu take utuh, atau per baris). Suara: **Mamaguf** = suara Gufron, **Enggar** = suara 16, **Ibnul** = suara 08 dan 09.
- **Pengaturan notifikasi** (matikan atau atur per jenis) tidak dibahas, karena belum saya temukan di kode.
- **Seruan `MAQOLI INA`** sudah dipakai di 22, 26, dan 28. Dipakai di sini untuk info paling menarik (semua kabar di satu tempat). Seruan `ASKULU KULU` tidak dipakai, sesuai permintaan Tuan.
- **Backsound:** `sambas_kote_budaye.mp3` (izin, giliran).
- **Panjang:** target 82 sampai 88 dtk. Cek dengan `check_narasi.py`.

## Pola yang dipakai
- Hook = pengalaman umum (usulan disetujui, tapi tidak tahu) dari mulut lawan bicara; jawabannya ditahan sampai titik balik.
- Penutup menyambung ke hook lewat pertanyaan kabar yang ditunggu (loop ke lonceng).
- Fitur dijelaskan sebagai alur (lonceng, daftar, tandai dibaca), bukan daftar tombol.
