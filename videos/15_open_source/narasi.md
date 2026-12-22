---
episode: 15_open_source
judul: "Kode SambasKu dipajang di internet? Sengaja!"
fitur: open source SambasKu (kode aplikasi, web, API terbuka GPL v3 di GitHub), dataset kosakata SQLite publik (CC BY-SA 4.0), Kamus Bahasa Sambas PDF gratis (rilis v8 di GitHub 2026-12-22, dibuat pipeline GitHub Actions; kamus.sambasku.com belum live), kredit kolektif "Warga Sambas"
tanggal: 2026-12-22
durasi_detik: 90.5 (27 klip per baris dipercepat 1,12x; target awal 75 sampai 85, tanpa percepatan 103,5)
jumlah_kata: 180
tempo_kata_per_detik: 1.99 setelah dipercepat 1,12x (klip per baris mentah 1,74)
audio: videos/15_open_source/input/ElevenLabs_15_jeda.wav (dirakit work/compose_clips.py dari 26 klip ElevenLabs di input/asli; "BETUL APA BETUL?" dipotong dari ujung klip [proud] Dua)
video: videos/15_open_source/work/SambasKu Open Source v1 captions.mp4
backsound: kapal_belon.mp3 (dipakai, bergantian: 11 betantang_mate, 12 kapal_belon, 13 sambas_teladan, 14 betantang_mate)
presenter: gufron
lawan: rino
pemeran: gufron (presenter), rino (lawan bicara dominan: programmer yang awalnya khawatir lalu jadi pembuat; hook, keberatan, "bikin aplikasi sendiri", pertanyaan kredit, pertanyaan komentar), baim (selaan resep sambal), santri (cetak PDF buat nenek), napi (selaan lisensi); lima suara
status: video v1
---

# Kode SambasKu dipajang di internet? Sengaja!

Episode transparansi lanjutan 14 (dari "siapa yang bayar" ke "siapa yang punya"). Banyak orang mengira kode dan data aplikasi itu harta yang harus dikunci. SambasKu malah membukanya: kode aplikasi di GitHub, kosakata dalam database SQLite, dan kamus PDF gratis yang dibuat otomatis oleh pipeline GitHub. Drama episode = rasa khawatir "nanti dicuri orang!", dibalik jadi "justru sengaja", lalu dibuktikan tiga hal yang bisa dipegang penonton: **kode terbuka, data terbuka, kamus PDF**. Puncaknya: 2.685 entri di kamus itu hasil kontribusi warga, dan kreditnya satu nama bersama, "Warga Sambas".

## Brainstorming (bahan, tidak dibacakan)

**Open source itu apa (versi warung kopi):**
- Kode sumber (resep) dibuka untuk umum: boleh dilihat, dipakai, diubah, dan dibagikan lagi, dengan syarat lisensi.
- Analogi utama: **resep warung yang ditempel di dinding**. Siapa pun boleh membaca dan memasak, boleh mengusulkan bumbu yang lebih pas, tapi kalau menjual ulang resep itu, wajib menyebut asalnya dan ikut membagikan resepnya.
- Bukan berarti "tanpa aturan" atau "tanpa pemilik": ada lisensi. Bukan juga berarti semua dibuka: data pribadi pengguna tetap tertutup.

**Yang diterapkan SambasKu (cek di GitHub org `sambasku`, Verified, 27 repositori):**
| Lapisan | Repo | Status | Lisensi |
|---|---|---|---|
| Aplikasi HP | `mobile` (Flutter/Dart) | publik | GPL v3 |
| Server | `api` (TypeScript) | publik | GPL v3 |
| Situs | `web` | publik | GPL v3 |
| Konsol admin | `console` | publik | GPL v3 |
| Data kamus | `database` (dataset SQLite, rilis `database.sqlite.gz` + SHA256) | publik | CC BY-SA 4.0 |
| Kamus PDF | `kamus-sambas-pdf` (Typst, pipeline GitHub Actions "Generate & Release Kamus PDF": unduh dataset, build PDF, rilis; jadwal Senin 00:00 WIB) | publik, **rilis v8** (`Kamus-Bahasa-Sambas-v8.pdf`, 1,29 MB, 2026-12-22); domain kamus.sambasku.com dan Pages belum live | CC BY-SA 4.0 (karya turunan data) |
| Pendukung | `leaderboard`, `images`, `http`, `dagu-sync`, `reference` | publik | beragam |
| Pengekspor dataset | `sqlite` | privat | (pipeline internal, berisi akses production) |

**Kenapa dibuka (alasan yang bisa diucapkan):**
1. **Bahasa milik bersama.** Kosakata ditulis dan diperiksa warga, jadi hasilnya kembali ke warga, bukan dikunci satu perusahaan.
2. **Tidak hilang.** Kalau suatu hari aplikasinya berhenti, data dan kodenya tetap ada, bisa diunduh dan dilanjutkan siapa saja.
3. **Bisa dicek.** Siapa pun bisa memeriksa: tidak ada data pribadi di dataset, tidak ada "arti kata titipan".
4. **Memancing karya baru.** Pelajar, guru, peneliti, dan programmer bisa membuat game, stiker, kuis, atau riset dari dataset yang sama.

**Yang sengaja TIDAK dibuka (penting untuk rasa aman):** tabel `users`, email, password, sesi, OTP, token, kontribusi pending, vote, bookmark, komentar. Dataset hanya kata yang sudah `published` dan terverifikasi.

**Sudut cerita yang ditimbang:**
- A. **"Nanti dicuri!" lalu "Sengaja!"** (dipakai): khawatir yang wajar, dibalik INAMA. Lucu, gampang dipahami.
- B. "Kamus offline di HP kamu itu dari mana?": seru untuk pengguna, tapi terlalu teknis untuk satu video.
- C. Kamus PDF buat nenek/guru: hangat, tapi lebih cocok jadi satu beat (dipakai di beat 9).
- D. Seri dua bagian (open source, lalu ajakan programmer): disimpan kalau Tuan mau episode khusus developer.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `RINO:` = lawan bicara dominan (permintaan Tuan: Rino paling sering muncul). Rino programmer berkacamata dengan chibi laptop, busurnya: khawatir kodenya dicolong, kaget datanya juga dibuka, lalu semangat membuat aplikasi sendiri dan menutup dengan pertanyaan komentar. Murid lain menyela sekali saja: `BAIM:` (resep sambal), `SANTRI:` (cetak PDF buat nenek), `NAPI:` (lisensi). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

RINO: Ketua, kode SambasKu dipajang di internet? Nanti dicolong orang!
Justru sengaja! Namanya open source.

Muridku sekalian, open source itu kayak resep warung yang ditempel di dinding.
Siapa aja boleh baca, boleh masak, boleh bantu memperbaiki.
BAIM: Resep sambal mamaku juga, Ketua?
Itu tetap rahasia!
Kode aplikasi, web, sampai servernya terbuka di GitHub.

RINO: Tapi data kamusnya pasti dikunci, kan?
INAMA SYUDUDU!
PENONTON: Ooooh!
Kosakatanya juga kami bagikan, dalam bentuk database SQLite.
Isinya cuma kata, makna, dan contoh. Tanpa akun, tanpa email.
RINO: Aku bisa bikin aplikasi sendiri, dong!
Boleh! Asal sebut sumbernya.

Nah, ini paling seru.
Kamus Bahasa Sambas versi PDF juga sudah rilis, gratis.
SANTRI: Bisa dicetak buat nenek, Ketua?
Bisa! Teksnya bisa dicari.
Dua ribu enam ratus lebih entri, hasil kontribusi nyata warga.
BETUL APA BETUL?
PENONTON: BETULLL!

RINO: Terus, nama kita dapat tempat, Ketua?
Di halaman kredit, satu nama bersama: Warga Sambas.
Yang memakai wajib sebut sumber dan berbagi dengan lisensi sama.
NAPI: Jadi nggak bisa diaku-aku, ya!
Tepat! Bahasa kita milik bersama.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Unduh PDF-nya di GitHub, terus tambah kata di SambasKu.
RINO: Datanya bebas. Kamu bikin game tebak kata atau stiker WhatsApp? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate per baris seperti 09 sampai 14. **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Baim**, **Santri**, **Napi** = suara yang dipakai di 14. **Rino** = suara baru dan paling sering bicara di episode ini (programmer muda, santai, cepat panik lalu cepat semangat), **wajib dipilih Tuan dulu** dan dicatat di tabel "Suara karakter" `skill/karakter.md`. Label tidak memilih suara: cek dropdown setiap baris. Presenter menggebu; bagian lisensi sedikit lebih tenang sebagai kontras. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik), setelah INAMA dan KEPROK cukup baris kosong.

```
Rino: [worried] Ketua, kode SambasKu dipajang di internet? [gasps] Nanti dicolong orang!
Mamaguf: [laughs] Justru SENGAJA! [mysterious] Namanya open source.

Mamaguf: [confident] Muridku sekalian, open source itu kayak resep warung yang ditempel di dinding.
Mamaguf: [warmly] Siapa aja boleh baca, boleh masak, boleh bantu memperbaiki.
Baim: [curious] Resep sambal mamaku juga, Ketua?
Mamaguf: [firmly] Itu tetap RAHASIA!
Mamaguf: [proud] Kode aplikasi, web, sampai servernya terbuka di GitHub.

Rino: [suspicious] Tapi data kamusnya pasti dikunci, kan?
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [excited] Kosakatanya juga kami bagikan, dalam bentuk database SQLite.
Mamaguf: [reassuring] Isinya cuma kata, makna, dan contoh. Tanpa akun, tanpa email.
Rino: [excited] Aku bisa bikin aplikasi sendiri, dong!
Mamaguf: [cheerful] Boleh! Asal sebut sumbernya.

Mamaguf: [mysterious] Nah, ini paling seru.
Mamaguf: [excited] Kamus Bahasa Sambas versi PDF juga SUDAH RILIS, gratis.
Santri: [politely] Bisa dicetak buat nenek, Ketua?
Mamaguf: [warmly] Bisa! Teksnya bisa dicari.
Mamaguf: [proud] Dua ribu enam ratus lebih entri, hasil kontribusi nyata WARGA.
Mamaguf: [playfully] BETUL APA BETUL? [long pause]


Rino: [curious] Terus, nama kita dapat tempat, Ketua?
Mamaguf: [warmly] Di halaman kredit, satu nama bersama: Warga Sambas.
Mamaguf: [serious] Yang memakai wajib sebut sumber dan berbagi dengan lisensi sama.
Napi: [excited] Jadi nggak bisa diaku-aku, ya!
Mamaguf: [proud] Tepat! Bahasa kita milik BERSAMA.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Unduh PDF-nya di GitHub, terus tambah kata di SambasKu.
Rino: [playfully] Datanya bebas. Kamu bikin game tebak kata atau stiker WhatsApp? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_ooh` setelah INAMA SYUDUDU.
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Rino**, **Mamaguf (Gufron, suara penjelas)**, **Baim**, **Santri**, **Napi**.

1. **Rino**

```
Ketua, kode SambasKu dipajang di internet? Nanti dicolong orang!
```

2. **Mamaguf (Gufron, suara penjelas)**

```
Justru SENGAJA! Namanya open source.

Muridku sekalian, open source itu kayak resep warung yang ditempel di dinding.
Siapa aja boleh baca, boleh masak, boleh bantu memperbaiki.
```

3. **Baim**

```
Resep sambal mamaku juga, Ketua?
```

4. **Mamaguf (Gufron, suara penjelas)**

```
Itu tetap RAHASIA!
Kode aplikasi, web, sampai servernya terbuka di GitHub.
```

5. **Rino**

```
Tapi data kamusnya pasti dikunci, kan?
```

6. **Mamaguf (Gufron, suara penjelas)**

```
INAMA SYUDUDU!

Kosakatanya juga kami bagikan, dalam bentuk database SQLite.
Isinya cuma kata, makna, dan contoh. Tanpa akun, tanpa email.
```

7. **Rino**

```
Aku bisa bikin aplikasi sendiri, dong!
```

8. **Mamaguf (Gufron, suara penjelas)**

```
Boleh! Asal sebut sumbernya.

Nah, ini paling seru.
Kamus Bahasa Sambas versi PDF juga SUDAH RILIS, gratis.
```

9. **Santri**

```
Bisa dicetak buat nenek, Ketua?
```

10. **Mamaguf (Gufron, suara penjelas)**

```
Bisa! Teksnya bisa dicari.
Dua ribu enam ratus lebih entri, hasil kontribusi nyata WARGA.
BETUL APA BETUL? ...
```

11. **Rino**

```
Terus, nama kita dapat tempat, Ketua?
```

12. **Mamaguf (Gufron, suara penjelas)**

```
Di halaman kredit, satu nama bersama: Warga Sambas.
Yang memakai wajib sebut sumber dan berbagi dengan lisensi sama.
```

13. **Napi**

```
Jadi nggak bisa diaku-aku, ya!
```

14. **Mamaguf (Gufron, suara penjelas)**

```
Tepat! Bahasa kita milik BERSAMA.

KEPROK ATUH!

Unduh PDF-nya di GitHub, terus tambah kata di SambasKu.
```

15. **Rino**

```
Datanya bebas. Kamu bikin game tebak kata atau stiker WhatsApp? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 14 berlaku: anti-diam (frame 0 bergerak), transisi bervariasi tanpa jenis sama berturut-turut, jari bukan lingkaran, penonton = kepala karakter kita, penanda lewat `ui()`/`tap_at()` dan lolos `frames --marks`, ikon vektor, `SFX_MAX_PM=38`. Gufron presenter sepanjang video; **Rino tokoh paling dominan**: lawan bicara di `DUO` (hook, keberatan, "bikin aplikasi", pertanyaan kredit, pertanyaan komentar), dan di beat tanpa dialognya tetap tampil kecil (chibi laptop di pojok, reaksi `shock`/`laugh`/`cheer`) supaya hampir selalu ada di layar. Laptop di frame 0 adalah laptop Rino, jadi kode di layar = kode yang ia lindungi lalu ia pakai. Murid penyela lain (Baim, Santri, Napi) masuk sekali sebagai bust kiri dengan gelembung bernama (pola 14). Mulut mengikuti suara yang bicara (`speakers.py`, lima suara).

| # | Beat / kalimat | Visual | Transisi masuk | Suara |
|---|---|---|---|---|
| 1 | RINO: kode dipajang di internet? Nanti dicolong orang! | Frame 0 bergerak: blok kode vektor (baris berwarna, bukan kode asli) berjalan di layar laptop, papan "PAMERAN" berkedip; pada "dicolong" muncul tangan maling kartun mengendap ke arah laptop Rino, Rino memeluk laptopnya `shock` | - | `pop`, `alarm` pendek |
| 2 | Justru sengaja! Namanya open source | Gufron menepis tangan maling (`boing`), laptop berputar jadi pintu terbuka bertuliskan "open source", `teaser` "nanti ada kamus PDF-nya" | `zoom` | `scratch`, `whoosh` |
| 3 | Muridku sekalian, resep warung di dinding; boleh baca, masak, memperbaiki | Dinding warung vektor dengan kertas resep tertempel; tiga ikon muncul bergiliran di kertas: mata (baca), wajan (masak), obeng (perbaiki) | `sweep` | `tick` x3 |
| 4 | BAIM: resep sambal mamaku juga? Itu tetap rahasia! | Baim masuk menunjuk; toples sambal digembok rantai muncul di sebelah kertas resep, cap "RAHASIA" merah, REACT `laugh` | `whip` | `boing`, `stamp` |
| 5 | Kode aplikasi, web, sampai server terbuka di GitHub | **`github_org_profile.png`** (profil org SambasKu, lencana Verified) lalu **`github_repos.png`** digulir pelan; `ui()` menyorot `mobile`, `api`, `web` berlabel "Public" dan lisensi GPL v3; chip "27 repositori" | `stack` | `pop` per sorotan |
| 6 | RINO: tapi data kamusnya pasti dikunci, kan? | Duo: Rino curiga sambil membetulkan kacamata; brankas besar bergembok bertuliskan "Kamus" | `cut` | `blip` |
| 7 | INAMA SYUDUDU! Kosakata dibagikan, database SQLite | `HOLD` singkat, gembok brankas pecah, `bigchip` INAMA, reaksi `shock`; pintu brankas terbuka dan kartu kata berhamburan keluar; lalu **`readme_database_erd.png`** dengan sorotan judul "SambasKu Database (public dataset)" | `glitch` | `riser`, `impact`, `crowd_ooh` |
| 8 | Isinya cuma kata, makna, contoh. Tanpa akun, tanpa email. RINO: bikin aplikasi sendiri! Boleh, asal sebut sumber | ERD digeser, `ui()` menyorot tabel `words`, `meanings`, `examples`; tiga ikon tercoret: profil, amplop, gembok kunci ("tidak ikut"); Rino (sudah di layar sejak beat 6) melompat ke chibi laptop dan mengetik cepat, layar laptopnya menampilkan aplikasi kartun mini berisi satu kata; chip "sebut sumber" | `match` | `success`, `keyboard` cepat |
| 9 | Nah, paling seru: kamus PDF sudah rilis, gratis. SANTRI: dicetak buat nenek? Bisa, teks bisa dicari | **Motion pipeline** digambar ulang dari **`github_pipeline_pdf.png`** (jangan tampilkan kotak "Annotations"): pipa vektor horizontal dengan tiga stasiun berlabel langkah asli "Download dataset", "Build PDF", "Publish GitHub release"; tumpukan kartu kata dari brankas beat 7 masuk ke pipa, tiap stasiun berputar lalu centang hijau menyala bergantian (`ui()` per centang), chip "otomatis"; di ujung pipa **`cover_kamus_pdf.webp`** (sampul biru, Dataset v8, 2685 entri) meluncur keluar berputar ke tengah, lalu kartu **`github_release_pdf_v8.png`** menyusul dengan `ui()` menyorot lencana "Latest" dan aset `Kamus-Bahasa-Sambas-v8.pdf`. Rino (chibi laptop, pojok) bersorak `cheer`. Lalu Santri masuk, printer vektor mencetak halaman dan nenek kartun (siluet, tanpa wajah nyata) memakai kacamata baca; kaca pembesar menyorot kata di halaman (teks bisa dicari) | `iris` | `whoosh` pipa, `tick` x3, `success`, `printer`, `chime` |
| 10 | Dua ribu enam ratus lebih entri, hasil kontribusi warga. BETUL APA BETUL? + BETULLL! | Angka "2.685 entri" menghitung naik dari 0 (`ui()` di sampul), puluhan kepala karakter kita kecil menyusun lingkaran mengelilingi sampul; `bigchip` + `crowd()` | `zoom` | `tick` beruntun, `crowd_betul` |
| 11 | RINO: nama kita dapat tempat? Halaman kredit: Warga Sambas | Duo singkat (Rino), lalu **`readme_kamus_pdf.png`** dengan `ui()` di butir "Halaman kredit: satu baris kolektif Warga Sambas"; baris kredit digambar ulang besar "Warga Sambas" berkilau | `sweep` | `blip`, `sparkle` |
| 12 | Wajib sebut sumber, berbagi dengan lisensi sama. NAPI: nggak bisa diaku-aku! Tepat, milik bersama | Dua ikon lisensi vektor generik (orang + panah lingkaran), label "CC BY-SA 4.0"; Napi masuk menunjuk; seseorang kartun menempelkan cap "PUNYAKU" di sampul, cap memantul jatuh (`boing`); chip "milik bersama" | `stack` | `stamp`, `boing` |
| 13 | KEPROK ATUH! | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: unduh PDF di GitHub, tambah kata di SambasKu; RINO: game tebak kata atau stiker WhatsApp? | Kartu CTA: cuplikan `github_release_pdf_v8.png` (judul "Kamus Bahasa Sambas v8" + aset PDF) dengan teks `github.com/sambasku` + HP mockup SambasKu (layar Tambah Kata); dua kartu adu ("Game tebak kata" vs "Stiker WhatsApp", ikon vektor generik, bukan logo resmi) bergoyang seperti polling di layar laptop Rino, Rino `cheer` menunjuk ke penonton, chip komentar; frame terakhir = laptop berisi blok kode seperti frame 0 (loop) | `iris` | `swell` |

Transisi: zoom, sweep, whip, stack, cut, glitch, match, iris, zoom, sweep, stack, cut, iris. Tidak ada jenis sama berturut-turut. BETUL APA BETUL (beat 10) dan KEPROK ATUH (beat 13) terpisah dua beat berisi 5 kalimat (sekitar 12 detik), sesuai aturan jarak.

**Bahan (sudah di `videos/15_open_source/input/`, dari Tuan 2026-12-22):**
1. `readme_kamus_pdf.png` (903x652): README repo `kamus-sambas-pdf`, untuk beat 11 (butir halaman kredit).
2. `cover_kamus_pdf.webp` (1383x2000): sampul PDF Dataset v8 (2026-12-16), 2685 entri, untuk beat 9 dan 10.
3. `github_org_profile.png` (673x184): profil org SambasKu (Verified), untuk beat 5.
4. `github_repos.png` (814x1000): daftar 27 repositori, untuk beat 5. Catatan: baris `sqlite` berlabel **Private**; jangan disorot sebagai "terbuka" (lihat catatan Tuan).
5. `readme_database_erd.png` (885x988): README repo `database` + ERD publik, untuk beat 7 dan 8.
6. `github_release_pdf_v8.png` (574x512): halaman rilis "Kamus Bahasa Sambas v8" (Latest, aset `Kamus-Bahasa-Sambas-v8.pdf`), untuk beat 9 dan 14.
7. `github_pipeline_pdf.png` (846x883): run #1 "Generate & Release Kamus PDF" (semua langkah hijau, 19 dtk), acuan motion pipeline beat 9. Kotak "Annotations: 5 errors and 2 warnings" di atas jangan ikut tampil (crop atau gambar ulang langkahnya saja).

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Org GitHub `sambasku` Verified, 27 repositori | screenshot Tuan `github_org_profile.png`, `github_repos.png` |
| Kode aplikasi (`mobile`), server (`api`), situs (`web`), konsol (`console`) publik, lisensi GPL v3 | screenshot repo; `LICENSE` di tiap repo (GNU GPL Version 3) |
| Kosakata dibagikan sebagai database SQLite (`database.sqlite.gz`, rilis per versi + `SHA256SUMS`) | `database/README.md` "URL stabil"; `database/out/manifest.json` |
| Dataset hanya korpus `published` + terverifikasi: lemma, makna, terjemahan, contoh, media, relasi | `database/README.md` paragraf pembuka dan tabel scope |
| Dataset tanpa tabel users, email, password, sesi, OTP, token, vote, komentar | `database/README.md` "Yang tidak dilakukan di repo ini" |
| Data kamus berlisensi CC BY-SA 4.0 (wajib sebut sumber, berbagi dengan lisensi sama) | `database/LICENSE`; `kamus-sambas-pdf/README.md` "Kredit & lisensi" |
| Kamus PDF gratis, teks bisa dicari (bukan scan), dibangun dari dataset | `kamus-sambas-pdf/README.md` (fitur build) |
| Kamus PDF sudah rilis: GitHub release v8 "Kamus Bahasa Sambas v8" (Latest), aset `Kamus-Bahasa-Sambas-v8.pdf` 1,29 MB, 2026-12-22 | screenshot Tuan `github_release_pdf_v8.png`; `gh release view v8 -R sambasku/kamus-sambas-pdf` |
| PDF dibuat otomatis oleh pipeline GitHub Actions: unduh dataset, build PDF (Typst), publish release; run #1 sukses (manual), jadwal mingguan Senin 00:00 WIB (`cron 0 17 * * 0`) | screenshot Tuan `github_pipeline_pdf.png`; `.github/workflows/` di `kamus-sambas-pdf` |
| kamus.sambasku.com belum live (DNS belum ada, Pages 404 per 2026-12-22) | `dig`, `curl`, API Pages |
| Dataset SQLite sudah rilis publik (Dataset v8 Latest, 2026-12-16; v6, v7 sebelumnya) | `gh release list -R sambasku/database` |
| 2.685 entri (Dataset v8, 2026-12-16) | sampul PDF `cover_kamus_pdf.webp` |
| Halaman kredit = satu baris kolektif "Warga Sambas" | `kamus-sambas-pdf/README.md` "Isi kamus" |

## Catatan untuk Tuan (cek sebelum generate voice)
- **"Hasil kontribusi nyata warga":** diucapkan sesuai permintaan Tuan. Kalau sebagian entri awal berasal dari impor tim atau rujukan kamus lama, kalimatnya bisa dilunakkan jadi "dikumpulkan dan diperiksa bersama warga".
- **Kamus PDF sudah rilis di GitHub (2026-12-22), domain belum:** naskah bilang "sudah rilis" dan CTA "unduh PDF-nya di GitHub". kamus.sambasku.com belum resolve (DNS CNAME `kamus` belum ada) dan Pages masih 404 walau langkah "Deploy Pages" hijau, jadi URL itu belum diucapkan. Prasyarat di README PDF: CNAME `kamus` -> `sambasku.github.io` (DNS only), aktifkan Pages, lalu Enforce HTTPS. Kalau domain sudah hidup sebelum video diunggah, CTA bisa jadi "Unduh di kamus.sambasku.com" (ElevenLabs: "kamus titik sambasku titik com").
- **"Diperbarui tiap minggu"** tidak diucapkan: jadwal mingguan sudah ada di workflow tapi baru jalan sekali (manual), dan rilis baru hanya terbit kalau dataset berubah. Motion pipeline cukup menunjukkan "otomatis".
- **Annotations di screenshot pipeline** (5 error, 2 peringatan) tidak ditampilkan di video; mungkin perlu dicek di repo PDF.
- **Angka entri:** 2.685 diambil dari sampul v8. Kalau saat render sudah ada v9 dengan angka lain, ganti angka di layar; kalimat "dua ribu enam ratus lebih" aman selama masih di rentang itu.
- **Repo `sqlite` privat:** di screenshot berlabel Private. Naskah sengaja bilang "kode aplikasi, web, sampai servernya", bukan "semua kode", supaya tidak ada yang menuding. Kalau Tuan mau menjelaskan alasannya (pipeline ekspor dari production), bisa jadi satu chip kecil, bukan kalimat.
- **"Servernya":** maksudnya repo `api`. Kalau Tuan lebih suka "API-nya", ganti; "server" dipilih karena lebih akrab untuk penonton awam.
- **Rino dominan (permintaan Tuan, 2026-12-22):** Rino menggantikan Ibnul sebagai lawan bicara; Ibnul tidak tampil di 15. Rino punya 5 dari 8 baris non-Gufron.
- **Suara Rino:** karakter baru (2026-12-22), suaranya belum ada di tabel dan kini paling banyak bicara, jadi pilihannya penting. Pilihkan suara ElevenLabs yang berbeda dari mamaguf, Baim, Santri, dan Napi.
- **Logo pihak lain:** GitHub, WhatsApp, dan ikon CC tampil sebagai ikon vektor generik atau di dalam screenshot asli, bukan logo resmi yang digambar ulang.
- **Backsound:** usul `kapal_belon.mp3` (terakhir di 12). Silakan ganti.
- **Seri lanjutan (opsional):** sudut D di brainstorming, "ajakan programmer pakai dataset SambasKu", bisa jadi episode 16 kalau Tuan mau.

## Pola yang dipakai
- Hook = kekhawatiran yang wajar ("nanti dicolong orang!"), dijawab cepat "justru sengaja", lalu dibuktikan bertahap (kode, data, PDF), dengan teaser PDF di awal sebagai open loop.
- Analogi dapur yang akrab (resep warung di dinding) menggantikan istilah teknis "lisensi" dan "kode sumber", dengan pengecualian lucu (resep sambal mama tetap rahasia) yang sekaligus menjelaskan bahwa data pribadi tetap tertutup.
- INAMA membalik tebakan paling umum (data pasti dikunci); BETUL di bukti terkuat (2.685 entri hasil warga); KEPROK menunggu sesudah lisensi (berjarak dua beat).
- Rasa memiliki: kredit satu nama bersama "Warga Sambas" + "nggak bisa diaku-aku" (share-alike dijelaskan lewat celetukan, bukan pasal).
- Nuansa kocak: tangan maling ditepis, sambal digembok, Santri cetak buat nenek, cap "PUNYAKU" memantul jatuh, dan penutup adu pilihan "game tebak kata atau stiker WhatsApp?".
- Satu tokoh dominan dengan busur cerita (Rino): khawatir kodenya dicolong, kaget datanya dibuka, jadi pembuat, lalu menantang penonton membuat sesuatu. Penonton ikut berubah bersama Rino.
- Akhir menyambung ke awal (loop): "datanya bebas" mengalir ke hook "dipajang di internet?".
