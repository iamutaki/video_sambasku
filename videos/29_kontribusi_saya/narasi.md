---
episode: 29_kontribusi_saya
judul: "Usulanmu sudah sampai mana?"
fitur: Kontribusi Saya (Profil > Aktivitas saya > Kontribusi Saya): daftar semua usulan dengan jenis (usul kata baru, usul perubahan, usul contoh, usul pengucapan) dan status (Menunggu pengecekan, Disetujui, Ditolak, Dikoreksi), ketuk untuk detail (tanggal kirim, tanggal ditinjau, kode alasan, catatan peninjau), usulan ditolak bisa dibaca lalu dikirim lagi, usulan disetujui tayang dan menambah poin level; riwayat tetap tersimpan
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 165
tempo_kata_per_detik: (belum, perkiraan 1,9 dengan speed 1.1, acuan 22)
audio: (belum, menunggu take ElevenLabs dari Tuan)
video: (belum)
backsound: sambas_kote_budaye.mp3 (izin; bergilir: 05 memakai, 22 kapal_belon, 23 sambas_teladan)
presenter: gufron
lawan: ibnul
pemeran: gufron (presenter), ibnul (lawan bicara dominan: sudah mengirim beberapa usulan tapi belum ada kabar, lalu lega setelah tahu ditolak bukan akhir cerita), arman (bertanya apakah semua usulan tercatat, lalu khawatir soal status ditolak)
status: draf (butuh suara ElevenLabs dari Tuan; layar memakai screenshot yang sudah ada, tanpa rekaman baru)
---

# Usulanmu sudah sampai mana?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur **Kontribusi Saya** belum pernah dibahas di episode mana pun (`grep -i "kontribusi saya" videos/*/narasi.md` kosong). Layarnya sudah ada di koleksi: daftar Kontribusi Saya (`videos/05_tambah_kata/input/kontribusi_saya.jpg`) dan tab Profil dengan Aktivitas saya (`profil_saya.jpg`), jadi episode ini tidak butuh rekaman baru. Drama episode = Ibnul sudah mengirim usulan dan tidak tahu statusnya, lalu dijelaskan bahwa semua tercatat, status apa pun punya langkah lanjutnya, dan ditolak bukan akhir cerita. Seruan titik balik memakai `MAKOLI INI` (22 memakai MAQOLI INA, 23 INAMA SYUDUDU).

## Brainstorming (bahan, tidak dibacakan)

**Kenapa fitur ini (riset 2026-12-24, metode episode 19 sampai 22):**
- Kandidat dari `mobile/lib/features` yang belum jadi episode: Kontribusi Saya (`my_contributions`), Notifikasi, Komentar saya, Vote saya, Simpan kata (sudah ada di 26). Kontribusi Saya dipilih karena tiap warga yang mengusulkan pasti bertanya "sudah sampai mana", dan layar daftarnya sudah ada.
- Notifikasi dan Komentar saya tidak punya screenshot di koleksi, jadi dilewati dulu.
- Hubungan dengan episode lain: 05 (Tambah Kata) membahas cara mengusulkan, 22 (Dicari warga) membahas usulan kata yang dicari orang, 23 (verifikator) membahas siapa yang memeriksa. 29 mengisi bagian yang hilang: setelah kirim, lihat statusnya.

**Apa itu Kontribusi Saya (kode dan ARB, 2026-12-24):**
- Jalur: tab Profil, bagian "Aktivitas saya", baris "Kontribusi Saya" (`profileMyContributions`). Judul halaman "Kontribusi Saya" (`myContributionsTitle`).
- Daftar: satu baris per usulan dengan judul (kata yang diusulkan) dan subtitle "jenis · status · tanggal" (`mySubmissionSubtitle`). Jenis: Usul kata baru, Usul perubahan, Usul contoh, Usul pengucapan (`mySubmissionKind*`, terlihat di screenshot).
- Status (`mySubmissionStatusLabel`): `Menunggu pengecekan` (pending), `Disetujui`, `Ditolak`, `Dikoreksi`.
- Untuk status Ditolak, subtitle menambahkan cuplikan catatan peninjau maksimal 60 karakter (`submissionReviewSnippet`).
- Detail usulan (`my_contribution_detail_page.dart`): Status, Jenis, Dikirim, Ditinjau, Aksi, Kode alasan, Alasan perubahan, Catatan peninjau, dan tombol "Buka kata" (`myContributionOpenWord`).
- Kosong: "Belum ada usulan" dan "Usul kata baru atau perubahan akan muncul di sini." (`myContributionsEmpty`, `myContributionsEmptyBody`). Belum masuk: login diperlukan (`myContributionsLoginRequired`).
- Poin: kata baru yang disetujui menambah poin level (`api/src/modules/leveling/domain/leveling.ts`, sama dengan 22). Tidak dibacakan angkanya.

**Sudut cerita (satu sudut per episode):**
- A. **Usulan kamu tercatat, tinggal lihat statusnya (dipilih):** pertanyaan "sudah sampai mana?" dijawab dengan langkah lanjut untuk tiap status.
- B. Sudut "ditolak itu gagal": sengaja dibalik, ditolak bukan akhir cerita karena catatan peninjau bisa dibaca dan usulan bisa dikirim lagi. Dipakai sebagai momen lucu dan bagian penutup, tidak sebagai sudut utama.
- C. Sudut "poin level dari usulan": sudah dibahas di 20 (Level, gelar), jadi hanya disebut sebagai akibat disetujui.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `IBNUL:` = lawan bicara dominan. Murid lain menyela: `ARMAN:`. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

IBNUL: Ketua, aku sudah kirim beberapa usulan kata, kok belum ada kabarnya?
Tenang, Ibnul. Usulanmu tidak hilang. Semuanya tercatat.
IBNUL: Tercatat di mana?

Muridku sekalian, buka Profil, lalu ketuk Aktivitas saya.
Pilih Kontribusi Saya.
ARMAN: Semua usulanku juga ada di sana, Ketua?
Ada. Usul kata baru, usul perubahan, sampai usul contoh dan pengucapan.
IBNUL: Termasuk yang salah ketik?
Termasuk, Ibnul. Tetap tercatat.

Ada empat status: Menunggu pengecekan, Disetujui, Ditolak, dan Dikoreksi.
MAKOLI INI!
PENONTON: Wooow!
Ketuk salah satu usulan, lalu lihat detailnya.
Ada tanggal kirim, tanggal ditinjau, dan catatan dari peninjau.

ARMAN: Kalau ditolak, berarti gagal, Ketua?
Jangan dulu. Baca Catatan reviewer. Perbaiki, lalu kirim lagi.
IBNUL: Oh, jadi ditolak bukan akhir cerita.
Betul. Kalau disetujui, usulanmu tayang, dan poin levelmu ikut bertambah.
BETUL APA BETUL?
PENONTON: BETULLL!

ARMAN: Terus, kalau sudah tayang, aku masih bisa lihat usulanku?
Bisa. Kontribusi Saya tetap menyimpan riwayatmu.
IBNUL: Berarti aku bisa pantau terus, ya!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cek Kontribusi Saya, lihat usulanmu sudah sampai status apa.
Mari rawat kamus Sambas bersama SambasKu.
IBNUL: Usulan terakhirmu sudah sampai status apa? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 29`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Ibnul** = suara lawan bicara 08 dan 09. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah MAKOLI INI dan KEPROK cukup baris kosong. Ucapan: "MAKOLI INI" (ma-ko-li i-ni), "SambasKu" (sam-bas-ku), "Kontribusi Saya" normal.

```
Ibnul: [frustrated] Ketua, aku sudah kirim beberapa usulan kata, kok belum ada KABARNYA?
Mamaguf: [reassuring] Tenang, Ibnul. Usulanmu TIDAK hilang. Semuanya tercatat.
Ibnul: [curious] Tercatat di MANA?

Mamaguf: [warmly] Muridku sekalian, buka Profil, lalu ketuk AKTIVITAS SAYA.
Mamaguf: [teaching] Pilih KONTRIBUSI SAYA.
Arman: [doubtful] Semua usulanku juga ada di sana, Ketua?
Mamaguf: [cheerful] Ada. Usul kata baru, usul perubahan, sampai usul contoh dan pengucapan.
Ibnul: [laughs] Termasuk yang SALAH KETIK?
Mamaguf: [reassuring] Termasuk, Ibnul. Tetap tercatat.

Mamaguf: [teaching] Ada empat status: MENUNGGU PENGECEKAN, DISETUJUI, DITOLAK, dan DIKOREKSI.
Mamaguf: [shouting] MAKOLI INI!
Mamaguf: [excited] Ketuk salah satu usulan, lalu lihat detailnya.
Mamaguf: [energetic] Ada tanggal kirim, tanggal ditinjau, dan CATATAN dari peninjau.

Arman: [worried] Kalau DITOLAK, berarti gagal, Ketua?
Mamaguf: [serious] Jangan dulu. Baca Catatan reviewer. Perbaiki, lalu kirim lagi.
Ibnul: [relieved] Oh, jadi ditolak BUKAN akhir cerita.
Mamaguf: [confident] Betul. Kalau DISETUJUI, usulanmu tayang, dan poin levelmu ikut bertambah.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]

Arman: [curious] Terus, kalau sudah tayang, aku masih bisa lihat usulanku?
Mamaguf: [reassuring] Bisa. Kontribusi Saya tetap menyimpan riwayatmu.
Ibnul: [happy] Berarti aku bisa pantau terus, ya!

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Cek Kontribusi Saya, lihat usulanmu sudah sampai status apa.
Mamaguf: [warmly] Mari rawat kamus Sambas bersama SambasKu.
Ibnul: [playfully] Usulan terakhirmu sudah sampai status APA? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_wow` setelah MAKOLI INI (ada status yang tidak disangka banyak).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak tiga kalimat lawan bicara (Arman, Ibnul, Mamaguf). Lelucon "Termasuk yang salah ketik?" cukup bunyi `boing` tanpa keramaian.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Ibnul** = `orang_5`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Arman** = `orang_4`.

1. **Ibnul** -> `orang_5`

```
Ketua, aku sudah kirim beberapa usulan kata, kok belum ada kabarnya?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tenang, Ibnul. Usulanmu tidak hilang. Semuanya tercatat.
```

3. **Ibnul** -> `orang_5`

```
Tercatat di mana?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, buka Profil, lalu ketuk aktivitas saya.
Pilih kontribusi saya.
```

5. **Arman** -> `orang_4`

```
Semua usulanku juga ada di sana, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Ada. Usul kata baru, usul perubahan, sampai usul contoh dan pengucapan.
```

7. **Ibnul** -> `orang_5`

```
Termasuk yang salah ketik?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Termasuk, Ibnul. Tetap tercatat.

Ada empat status: menunggu pengecekan, disetujui, ditolak, dan dikoreksi.
Makoli ini!
Ketuk salah satu usulan, lalu lihat detailnya.
Ada tanggal kirim, tanggal ditinjau, dan catatan dari peninjau.
```

9. **Arman** -> `orang_4`

```
Kalau ditolak, berarti gagal, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Jangan dulu. Baca Catatan reviewer. Perbaiki, lalu kirim lagi.
```

11. **Ibnul** -> `orang_5`

```
Oh, jadi ditolak bukan akhir cerita.
```

12. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Betul. Kalau disetujui, usulanmu tayang, dan poin levelmu ikut bertambah.
Betul apa betul? ...
```

13. **Arman** -> `orang_4`

```
Terus, kalau sudah tayang, aku masih bisa lihat usulanku?
```

14. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bisa. Kontribusi Saya tetap menyimpan riwayatmu.
```

15. **Ibnul** -> `orang_5`

```
Berarti aku bisa pantau terus, ya!
```

16. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Keprok atuh!

Cek Kontribusi Saya, lihat usulanmu sudah sampai status apa.
Mari rawat kamus Sambas bersama SambasKu.
```

17. **Ibnul** -> `orang_5`

```
Usulan terakhirmu sudah sampai status apa? Tulis di komentar!
```
## Struktur dan visual (rencana)
Aturan 09 sampai 23, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py`. Semua layar memakai screenshot yang sudah ada (`kontribusi_saya.jpg`, `profil_saya.jpg`, `usulan_karya_saya.jpg` dari 11) atau digambar ulang dengan gaya yang sama seperti 22. Tidak ada rekaman baru.

Kode tata letak: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom. Hero berulang = **daftar usulan** yang berubah jadi empat kartu status.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | IBNUL: belum ada kabarnya?; tercatat di mana? | `L1` poster | `navy` | Frame 0 bergerak: amplop kosong dengan tanda tanya meluncur keluar dari layar ponsel; Duo Ibnul `shock` + gelembung | (awal) | `whoosh`, `boing` |
| 2 | Buka Profil, Aktivitas saya, Kontribusi Saya | `L6` UI zoom, `PIP` | `teal` | Rekaman tab Profil dari `profil_saya.jpg`: jari telunjuk mengetuk "Kontribusi Saya" (sorotan dari `ui()`) | `match` (amplop jadi ikon kontribusi) | `tap`, `pop` |
| 3 | ARMAN: semua usulanku ada?; termasuk salah ketik | `L4` split | `plum` | Kiri: Arman `think` + gelembung; kanan: daftar Kontribusi Saya (`kontribusi_saya.jpg`) bergulir, kartu "salah ketik" ikut terbawa | `whip` | `blip`, `boing` kecil |
| 4 | MAKOLI INI! (empat status) | `L3` kinetik | `sun` | `bigchip` "MAKOLI INI!" berdenyut; empat chip status muncul: Menunggu pengecekan, Disetujui, Ditolak, Dikoreksi | `cut` | `riser`, `chime`, `crowd_wow` |
| 5 | Ketuk usulan, lihat detail: tanggal kirim, ditinjau, catatan | `L2` layar penuh | `teal` | Digambar ulang dari layar detail: kartu status, tanggal, dan kotak "Catatan reviewer"; loupe ke kotak catatan | `match` (chip status jadi kartu detail) | `pop`, `tick` |
| 6 | ARMAN: ditolak berarti gagal?; jangan dulu, baca catatan, kirim lagi | `L6` UI zoom | `maroon` | Loupe ke baris "Ditolak" di daftar dengan cuplikan catatan; panah melingkar dari "Ditolak" kembali ke "Kirim lagi" | `stack` | `scratch`, `tick` |
| 7 | IBNUL: oh, bukan akhir cerita; disetujui tayang, poin ikut bertambah | `L1` | `navy` | Ibnul `laugh` + gelembung; chip "Disetujui" berubah jadi bintang kecil dan naik ke bilah level (sekilas) | `whip` | `sparkle`, `chime` |
| 8 | BETUL APA BETUL? + BETULLL! | `L3` | `teal` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Ibnul, Arman) | `sweep` | `sparkle`, `crowd_betul` |
| 9 | ARMAN: sudah tayang, masih bisa dilihat?; IBNUL: berarti bisa pantau terus | `L4` split | `plum` | Kiri: Arman `point` + gelembung; kanan: daftar Kontribusi Saya dengan status Disetujui dan tanggal, bagian bawah menyala | `stack` | `scratch`, `pop` |
| 10 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 11 | CTA: cek Kontribusi Saya; rawat kamus; IBNUL: status apa? tulis di komentar! | `L1` | `sun` | Ikon Kontribusi Saya di Profil dengan centang; kartu komentar dua tombol "Sudah disetujui" vs "Masih menunggu" bergoyang bergantian; `loop` ke hook (amplop kembali) | `iris` | `swell` |

Transisi berurutan: (awal), match, whip, cut, match, stack, whip, sweep, stack, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (ikon, chip, kartu). MAKOLI INI (beat 4), BETUL (beat 8), KEPROK (beat 10): BETUL dan KEPROK berjarak dua beat isi (beat 9).

**Momen lucu (minimal 3, tersebar):** Ibnul "tercatat di mana?" + amplop kosong (beat 1), "termasuk yang salah ketik?" + kartu terbawa (beat 3), Ibnul "bukan akhir cerita" + bintang naik (beat 7), penutup status apa, tulis di komentar (beat 11).

## Fakta dan sumbernya
| Klaim di naskah | Sumber |
|---|---|
| Jalur Profil > Aktivitas saya > Kontribusi Saya | `profil_saya.jpg` (layar), `profileMyContributions` di `app_id.arb` |
| Empat status: Menunggu pengecekan, Disetujui, Ditolak, Dikoreksi | `mySubmissionStatusLabel` di `my_contribution_labels.dart`, `reviewStatus*` di `app_id.arb` |
| Jenis: usul kata baru, perubahan, contoh, pengucapan | `kontribusi_saya.jpg` (layar), `mySubmissionKind*` |
| Cuplikan catatan peninjau untuk status Ditolak | `submissionReviewSnippet` (maks 60 karakter) |
| Detail: Status, Jenis, Dikirim, Ditinjau, Kode alasan, Catatan peninjau | `my_contribution_detail_page.dart`, `myContribution*` |
| Usulan disetujui tayang dan menambah poin level | `api/src/modules/leveling/domain/leveling.ts` (sama dengan 22) |
| Riwayat tetap tersimpan | Daftar memuat usulan lama dengan tanggal (`kontribusi_saya.jpg`) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Tanpa rekaman baru (sesuai permintaan Tuan):** semua layar memakai `kontribusi_saya.jpg` dan `profil_saya.jpg` yang sudah ada, plus layar detail, dan sheet status yang digambar ulang seperti di 22. Kalau mau layar asli detail usulan, cukup satu tangkapan layar ditambahkan nanti; episode tetap bisa jalan tanpanya.
- **Yang perlu Tuan siapkan: take ElevenLabs** (satu take utuh, atau per baris lewat VoiceStudio). Suara: **Mamaguf** = suara Gufron, **Ibnul** = suara lawan bicara 08 dan 09, **Arman** = suara 19.
- **Dikoreksi** hanya disebut namanya di naskah. Arti persisnya (apa yang dibetulkan peninjau) belum saya cek di kode; kalau Tuan ingin menjelaskannya, tambahkan satu kalimat setelah beat 4.
- **Seruan titik balik `MAKOLI INI`** (22 memakai MAQOLI INA, 23 INAMA SYUDUDU). `MUS ALAS KAKI` dan `WA IYA KALI` belum dipakai sampai Tuan menjelaskan nuansanya.
- **Backsound:** `sambas_kote_budaye.mp3` (izin, giliran).
- **Panjang:** target 82 sampai 88 dtk. Cek dengan `check_narasi.py`; kalau perlu, pendekkan "Cek Kontribusi Saya, lihat usulanmu sudah sampai status apa." dan jangan membuang "Tetap tercatat." (menjaga jarak BETUL dan KEPROK).

## Pola yang dipakai
- Hook = pengalaman umum (sudah mengusulkan, belum ada kabar) dari mulut lawan bicara; jawabannya ditahan sampai titik balik `MAKOLI INI`.
- Penutup menyambung ke hook lewat pertanyaan status: "Usulan terakhirmu sudah sampai status apa?" (loop ke "belum ada kabarnya").
- Fitur dijelaskan sebagai alur sebab akibat (kirim, tercatat, status, langkah lanjut), bukan daftar tombol; angka poin tidak dibacakan.
