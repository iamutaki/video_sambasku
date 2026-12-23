---
episode: 23_jadi_verifikator
judul: "Siapa yang memeriksa kata usulanmu?"
fitur: Jadi verifikator (pengajuan peran pemeriksa usulan warga): apa itu verifikator (menyetujui, menolak dengan alasan, mengoreksi usulan supaya arti dan contoh akurat), syarat minimal 5 pengajuan yang sudah dikirim (disetujui atau ditolak sama saja), menu Profil > Peran > Jadi verifikator, formulir (nama, nomor HP, alamat, akun media sosial, dialek yang dikuasai, alasan), data kontak hanya untuk admin, admin yang memutuskan, masuk ulang lalu Area Verifikator muncul di Profil, badge verifikator dan poin dari meninjau
tanggal: 2026-12-23
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 162
tempo_kata_per_detik: 1.8 (perkiraan klip per baris, acuan 19)
audio: (belum)
video: (belum)
backsound: sambas_teladan.mp3 (bergilir: 20 dan 21 betantang_mate, 22 kapal_belon)
presenter: gufron
lawan: santri
pemeran: gufron (presenter), santri (lawan bicara dominan: bangga usulannya disetujui, penasaran siapa yang memeriksa, mengira tugas itu hanya untuk orang pintar bahasa, menutup dengan pertanyaan komentar), napi (celetukan tetangga dan "dari tukang usul jadi tukang periksa"), rino (khawatir nomor HP tampil di profil); tiga suara murid + Mamaguf
status: draf
---

# Siapa yang memeriksa kata usulanmu?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md), lanjutan alami episode 22: di 22 warga mengusulkan kata dari daftar Dicari warga, di 23 terjawab siapa yang memeriksa usulan itu. Drama episode = Santri bangga usulannya disetujui dan penasaran siapa pemeriksanya, lalu mengira tugas itu milik "orang pintar bahasa"; dibalik dengan `INAMA SYUDUDU!`: verifikator itu warga, dan Santri sendiri bisa mengajukan diri. Sudutnya "dari tukang usul jadi tukang periksa".

Seruan titik balik memakai `INAMA SYUDUDU!` (22 memakai MAQOLI INA), tepat setelah penyangkalan sesuai fungsi aslinya.

## Brainstorming (bahan, tidak dibacakan)

**Kandidat episode 23 (riset 2026-12-23, metode episode 19):**
- Kandidat dari Brainstorming 22: Sorotan hari ini (`hot_topics`), Simpan kata (`bookmark`), Daftar jadi pemeriksa (`verifier_application`), Bekesah, Tutur Adat.
- **Dipilih: Jadi verifikator** karena (1) baru disinggung satu kalimat di episode 04 ("setelah lima usulan, kamu bahkan bisa mengajukan diri jadi verifikator"), belum pernah jadi episode sendiri, (2) teks aplikasinya lengkap (89 teks ARB `verifierApplication*`, halaman "Peran verifikator" yang menerangkan semuanya), (3) menyambung 22 (usul kata) dan 20 (poin) menjadi satu rangkaian: cari, usul, periksa, (4) tidak bergantung jumlah data, jadi aman dari masalah "data sedikit dibangga-banggakan" (masukan Tuan, 19).
- **Kandidat episode berikutnya:** (a) Sorotan hari ini (kartu beranda, tab "Dicari warga", "Usulan", "Terpopuler"; butuh rekaman saat kartu terisi), (b) Simpan kata / bookmark, (c) Bekesah (butuh akun dan aturan blur konten warga), (d) Tutur Adat (menunggu entri terisi).

**Apa itu verifikator (ARB dan kode, 2026-12-23):**
- Halaman "Peran verifikator" (`verifier_role_page.dart`, rute `/verifier-application/about`, tile "Pelajari peran verifikator"): "Apa itu verifikator" = "anggota komunitas yang memeriksa usulan kata warga sebelum entri dianggap terverifikasi di kamus. Peran ini menjaga arti, contoh, dan terjemahan tetap akurat." (`verifierApplicationWhatIsBody`). "Apa yang dilakukan" = "menyetujui usulan yang tepat, menolak dengan alasan jika kurang layak, atau mengoreksi isi agar entri siap tayang" (`verifierApplicationWhatDoBody`). "Yang tidak berubah": tetap bisa mengusulkan kata seperti biasa.
- Syarat: "Minimal 5 pengajuan yang sudah dikirim (usul kata/kontribusi). Disetujui atau ditolak sama saja. Setelah itu isi formulir; admin yang memutuskan." (`verifierApplicationRequirementBody`); API `MIN_VERIFIER_SUBMITTED_CONTRIBUTIONS = 5` (`api/src/modules/verifier-application/domain/entities/verifier-application.entity.ts`), error `VERIFIER_SUBMISSIONS_TOO_LOW`.
- Pintu masuk: tab Profil, grup "Peran", tile "Jadi verifikator" (`profile_page.dart` baris 155 sampai 170, tampil untuk peran kontributor; ARB `profileGroupRole`, `profileBecomeVerifier`). Pintu lain: halaman Tentang, kartu "Mau jadi verifikator?" dengan tombol "Ajukan diri" (`about_page.dart`, ARB `aboutVerifierCta*`).
- Formulir: "Nama lengkap", "Nomor HP", "Alamat", "Media sosial (minimal 1)" dengan screenshot profil, "Dialek yang dikuasai" (Umum, Sambas Kota, Sambas Pesisir, Lainnya), "Alasan" (petunjuk: "Bahasa atau dialek mana yang kamu kuasai, dan kenapa kamu mau meninjau kata orang lain?"), "Foto diri (opsional)", tombol "Kirim pengajuan".
- Privasi: "Nomor HP, alamat, dan foto diri hanya untuk admin, tidak tampil di profil publik." (`verifierApplicationPrivacyNote`).
- Setelah dikirim: "Pengajuan sedang ditinjau"; bisa "Perlu perbaikan" lalu "Kirim ulang"; disetujui = "Selamat, kamu resmi jadi verifikator. Login ulang biar perannya aktif di aplikasi." dan tombol "Masuk ulang" (`verifierApplicationApproved*`, `verifierApplicationReLoginCta`). API mengubah peran jadi `reviewer` (`approve-verifier-application.use-case.ts`).
- Sesudahnya: "Antrean tinjau kemudian muncul di Profil" (`verifierApplicationAfterBody`), tile "Area Verifikator" dengan keterangan "Ada usulan yang menunggu" (`profileReviewArea`, `profileReviewPending`).
- Manfaat: "Badge verifikator di profil, akses antrean tinjau usulan warga, dan keputusanmu membuat entri tampil sebagai Terverifikasi. Meninjau juga menambah poin Ketelitian di leveling." (`verifierApplicationBenefitBody`); bobot poin verifikasi 6 (`api/src/modules/leveling/domain/leveling.ts` baris 13, tidak dibacakan).

**Sudut cerita (satu sudut per episode):**
- A. **Dari tukang usul jadi tukang periksa (dipilih):** verifikator itu warga biasa yang memenuhi syarat sederhana, bukan pakar dari luar.
- B. Sudut "kamus bisa dipercaya karena berlapis" (voting Periksa Kata 13 + verifikator): sudah jadi tema 04 dan 13, cukup satu kalimat.
- C. Sudut dialek (Sambas Kota vs Pesisir): menarik untuk episode sendiri, butuh bahan perbedaan kata dari Tuan; di sini hanya satu kalimat "pilih dialek yang kamu kuasai".

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `SANTRI:` = lawan bicara dominan (busurnya: bangga, ragu diri, lalu menantang penonton). Murid lain menyela: `NAPI:` (celetukan), `RINO:` (privasi nomor HP). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

SANTRI: Ketua, kata usulanku disetujui! Siapa yang memeriksa?
Bisa jadi tetanggamu sendiri, Santri.
NAPI: Tetanggaku? Yang tiap pagi nyetel dangdut itu?
PENONTON: (tertawa)

Muridku sekalian, namanya verifikator.
Tugasnya memeriksa usulan kata warga.
Yang tepat disetujui, yang kurang ditolak dengan alasan, yang hampir pas dikoreksi.
Biar arti dan contohnya tetap akurat.
BETUL APA BETUL?
PENONTON: BETULLL!

SANTRI: Tapi itu tugas orang pintar bahasa, kan, Ketua?
INAMA SYUDUDU!
PENONTON: Ooooh!
Verifikator itu warga, dan kamu bisa mengajukan diri.
Syaratnya minimal lima usulan terkirim, disetujui atau ditolak sama saja.

Buka Profil, di bagian Peran ketuk Jadi verifikator.
Isi nama, nomor HP, alamat, dan akun media sosial.
Pilih dialek yang kamu kuasai, lalu tulis alasanmu.
RINO: Nomor HP-ku nanti tampil di profil, Ketua?
Nggak, itu hanya untuk admin.

Admin yang memutuskan.
Setelah disetujui, masuk ulang, Area Verifikator muncul di Profil.
Ada badge verifikator, dan meninjau juga menambah poin.
NAPI: Wah, dari tukang usul jadi tukang periksa!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ajukan diri, jaga kamus Sambas bersama SambasKu.
SANTRI: Kamu lebih cocok jadi tukang usul atau tukang periksa? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 21), atau per baris lewat VoiceStudio (`/start-voicestudio episode 23`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Santri** = polos dan sopan (suara yang sama dengan 17, 18, dan 21). **Napi** = semangat (suara yang sama dengan 20). **Rino** = programmer muda, cepat panik (suara yang sama dengan 15 dan 21). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA dan KEPROK cukup baris kosong. Ucapan: "verifikator" (ve-ri-fi-ka-tor), "INAMA SYUDUDU" (i-na-ma syu-du-du), "SambasKu" (sam-bas-ku).

```
Santri: [proud] Ketua, kata usulanku DISETUJUI! [curious] Siapa yang memeriksa?
Mamaguf: [playfully] Bisa jadi TETANGGAMU sendiri, Santri.
Napi: [surprised] Tetanggaku? Yang tiap pagi nyetel DANGDUT itu?

Mamaguf: [warmly] Muridku sekalian, namanya VERIFIKATOR.
Mamaguf: [teaching] Tugasnya memeriksa USULAN kata warga.
Mamaguf: [confident] Yang tepat DISETUJUI, yang kurang DITOLAK dengan alasan, yang hampir pas DIKOREKSI.
Mamaguf: [serious] Biar arti dan contohnya tetap AKURAT.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Santri: [doubtful] Tapi itu tugas orang PINTAR bahasa, kan, Ketua?
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [excited] Verifikator itu WARGA, dan kamu bisa mengajukan diri.
Mamaguf: [teaching] Syaratnya minimal LIMA usulan terkirim, disetujui atau ditolak sama saja.

Mamaguf: [energetic] Buka Profil, di bagian Peran ketuk JADI VERIFIKATOR.
Mamaguf: [teaching] Isi nama, nomor HP, alamat, dan akun media sosial.
Mamaguf: [cheerful] Pilih DIALEK yang kamu kuasai, lalu tulis alasanmu.
Rino: [worried] Nomor HP-ku nanti TAMPIL di profil, Ketua?
Mamaguf: [reassuring] Nggak, itu HANYA untuk admin.

Mamaguf: [confident] Admin yang MEMUTUSKAN.
Mamaguf: [excited] Setelah disetujui, masuk ulang, AREA VERIFIKATOR muncul di Profil.
Mamaguf: [happy] Ada BADGE verifikator, dan meninjau juga menambah POIN.
Napi: [excited] Wah, dari tukang USUL jadi tukang PERIKSA!

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [warmly] Ajukan diri, jaga kamus Sambas bersama SambasKu.
Santri: [playfully] Kamu lebih cocok jadi tukang USUL atau tukang PERIKSA? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "Yang tiap pagi nyetel dangdut itu?" (punchline hook).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `crowd_ooh` setelah INAMA SYUDUDU (titik balik).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (laugh babak 1, BETUL akhir babak 2, INAMA babak 3 didahului satu baris Santri, KEPROK babak 6). Urutan sengaja beda dari 22 (22: MAQOLI dulu, BETUL belakangan; 23: BETUL dulu, INAMA sesudahnya). Antara BETUL dan INAMA ada baris Santri (sekitar 3 dtk) ditambah jeda 1,9 dtk, jadi `crowd_betul` dan `crowd_ooh` berjarak lebih dari 4 dtk.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Santri** = `orang_2`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Napi** = `orang_3`, **Rino** = `orang_5`.

1. **Santri** -> `orang_2`

```
Ketua, kata usulanku disetujui! Siapa yang memeriksa?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Bisa jadi tetanggamu sendiri, Santri.
```

3. **Napi** -> `orang_3`

```
Tetanggaku? Yang tiap pagi nyetel dangdut itu?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Muridku sekalian, namanya verifikator.
Tugasnya memeriksa usulan kata warga.
Yang tepat disetujui, yang kurang ditolak dengan alasan, yang hampir pas dikoreksi.
Biar arti dan contohnya tetap akurat.
Betul apa betul? ...
```

5. **Santri** -> `orang_2`

```
Tapi itu tugas orang pintar bahasa, kan, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Inama syududu!

Verifikator itu warga, dan kamu bisa mengajukan diri.
Syaratnya minimal lima usulan terkirim, disetujui atau ditolak sama saja.

Buka Profil, di bagian Peran ketuk jadi verifikator.
Isi nama, nomor HP, alamat, dan akun media sosial.
Pilih dialek yang kamu kuasai, lalu tulis alasanmu.
```

7. **Rino** -> `orang_5`

```
Nomor HP-ku nanti tampil di profil, Ketua?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Nggak, itu hanya untuk admin.

Admin yang memutuskan.
Setelah disetujui, masuk ulang, area verifikator muncul di Profil.
Ada badge verifikator, dan meninjau juga menambah poin.
```

9. **Napi** -> `orang_3`

```
Wah, dari tukang usul jadi tukang periksa!
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Keprok atuh!

Ajukan diri, jaga kamus Sambas bersama SambasKu.
```

11. **Santri** -> `orang_2`

```
Kamu lebih cocok jadi tukang usul atau tukang periksa? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 22, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Catatan untuk Tuan"); waktunya dipetakan `vidmap.py` setelah rekaman masuk. **Privasi:** formulir pengajuan berisi nama, nomor HP, alamat, dan foto diri; yang tampil di video hanya formulir kosong atau isian contoh, data asli diblur (`assets_meta.json` + `privacy.py burn`).

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`. Hero berulang episode ini = **kartu kata usulan** (digambar vektor) yang mendapat stempel "DISETUJUI", lalu **badge verifikator** (perisai bercentang) yang berpindah dari kartu ke dada karakter.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | SANTRI: usulanku disetujui! siapa yang memeriksa?; bisa jadi tetanggamu; NAPI: yang nyetel dangdut? | `L1` poster | `teal` | Frame 0 bergerak: kartu kata raksasa (sekitar 480 px) dihantam stempel "DISETUJUI"; `kwords` "SIAPA YANG PERIKSA?" (kata "PERIKSA" kuning); Duo Santri `open` + gelembung; di "tetanggamu" muncul rumah pixel di pojok, Napi menyela dengan not musik berloncatan dari jendela rumah | (awal) | `stamp`, `whoosh`, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, namanya verifikator; tugasnya memeriksa usulan | `L3` kinetik | `navy` | Kata "VERIFIKATOR" huruf demi huruf, badge perisai bercentang menyala di atasnya | `match` (stempel dari beat 1 berubah jadi badge) | `riser`, `pop` |
| 3 | Yang tepat disetujui, yang kurang ditolak dengan alasan, yang hampir pas dikoreksi; biar arti dan contoh akurat | `L4` split | `plum` | Tiga kartu usulan berjajar (pusat x 200, 472, 745) diberi nasib bergantian: centang hijau, silang dengan catatan alasan, pensil mengoreksi satu huruf; kanan bawah teks "arti · contoh · terjemahan" | `stack` | `pop`, `thud`, `scribble` |
| 4 | BETUL APA BETUL? + BETULLL! | `L3` | `sun` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Santri, Napi, Rino) | `whip` | `sparkle`, `crowd_betul` |
| 5 | SANTRI: tapi itu tugas orang pintar bahasa? INAMA SYUDUDU! | `L5` close-up | `maroon` | Close-up Santri `think` (maks 1,2 dtk) dengan bayangan toga sarjana raksasa di atas kepalanya, lalu `bigchip` INAMA memecah toga itu | `cut` | `riser`, `chime`, `crowd_ooh` |
| 6 | Verifikator itu warga, kamu bisa mengajukan diri; syarat minimal lima usulan terkirim | `L1` | `teal` | Lima kartu usulan masuk satu per satu ke penghitung "1/5 ... 5/5" (dua kartu bercap ditolak tetap dihitung), lalu gembok "Jadi verifikator" terbuka | `match` (kartu usulan dari beat 3) | `tick` beruntun, `unlock` |
| 7 | Buka Profil, bagian Peran, ketuk Jadi verifikator | `L6` UI zoom, `PIP` | `navy` | Rekaman tab Profil, gulir ke grup "Peran", jari telunjuk mengetuk "Jadi verifikator"; loupe ke label grup | `iris` | `tap` |
| 8 | Isi nama, nomor HP, alamat, akun media sosial; pilih dialek, tulis alasan | `L2` layar penuh | `plum` | Rekaman formulir kosong (atau isian contoh) digulir pelan; sorotan bergantian pada "Nama lengkap", "Nomor HP", "Alamat", "Media sosial (minimal 1)", lalu chip dialek "Umum / Sambas Kota / Sambas Pesisir / Lainnya" dan kolom "Alasan" | `stack` | `pop` beruntun |
| 9 | RINO: nomor HP tampil di profil?; nggak, hanya untuk admin | `L4` split | `maroon` | Kiri: Rino `shock` + gelembung; kanan: kartu nomor HP masuk amplop bergembok bertuliskan "ADMIN", catatan "tidak tampil di profil publik" (teks persis `verifierApplicationPrivacyNote` disingkat) | `glitch` | `blip`, `lock` |
| 10 | Admin yang memutuskan; disetujui, masuk ulang, Area Verifikator muncul; badge dan poin | `L1` | `navy` | Kartu status "Pengajuan sedang ditinjau" berubah jadi "Pengajuan disetujui" + tombol "Masuk ulang"; rekaman atau gambar ulang tile "Area Verifikator · Ada usulan yang menunggu"; badge perisai terbang menempel di dada Santri; angka poin naik kecil | `match` (badge dari beat 2) | `whoosh`, `sparkle` |
| 11 | NAPI: dari tukang usul jadi tukang periksa! | `L4` split | `teal` | Napi `point` + gelembung; papan nama "TUKANG USUL" dicoret, diganti "TUKANG PERIKSA" dengan kaca pembesar | `whip` | `scratch`, `pop` |
| 12 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 13 | CTA: ajukan diri, jaga kamus; SANTRI: tukang usul atau tukang periksa? | `L1` | `sun` | Kartu komentar dua tombol "TUKANG USUL" vs "TUKANG PERIKSA" bergoyang bergantian; kartu kata dari hook kembali dan dicap lagi (loop) | `sweep` | `swell`, `stamp` |

Transisi berurutan: (awal), match, stack, whip, cut, match, iris, stack, glitch, match, whip, cut, sweep. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (stempel jadi badge, kartu usulan, badge); `sweep` 1, `glitch` 1. BETUL (beat 4), INAMA (beat 5), KEPROK (beat 12): BETUL dan KEPROK berjarak tiga babak.

**Cek audit komposisi rencana:** tata letak L1, L3, L4, L3, L5, L1, L6, L2, L4, L1, L4, L3, L1 (L1 4 dari 13, tidak ada kode sama berturut-turut); presenter keluar penuh di beat 2, 5, dan 8; latar 5 keluarga (navy 3, teal 3, plum 2, maroon 2, sun 3; terbanyak 23 persen).

**Momen lucu (minimal 3, tersebar):** tetangga yang nyetel dangdut tiap pagi (beat 1), bayangan toga sarjana yang dipecah INAMA (beat 5), Rino panik nomor HP-nya tampil (beat 9), papan "TUKANG USUL" dicoret jadi "TUKANG PERIKSA" (beat 11), penutup adu pilihan (beat 13).

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Usulan kata warga diperiksa sebelum terverifikasi; namanya verifikator | ARB `verifierApplicationWhatIsBody` ("anggota komunitas yang memeriksa usulan kata warga sebelum entri dianggap terverifikasi di kamus") |
| Yang tepat disetujui, yang kurang ditolak dengan alasan, yang hampir pas dikoreksi | ARB `verifierApplicationWhatDoBody` ("menyetujui usulan yang tepat, menolak dengan alasan jika kurang layak, atau mengoreksi isi agar entri siap tayang") |
| Biar arti dan contoh tetap akurat | ARB `verifierApplicationWhatIsBody` ("menjaga arti, contoh, dan terjemahan tetap akurat") |
| Verifikator itu warga, bisa mengajukan diri | ARB `verifierApplicationWhatIsBody` ("anggota komunitas"), `aboutVerifierCtaBody` ("Ajukan diri lewat formulir singkat") |
| Syarat minimal lima usulan terkirim, disetujui atau ditolak sama saja | ARB `verifierApplicationRequirementBody`; `api/src/modules/verifier-application/domain/entities/verifier-application.entity.ts` `MIN_VERIFIER_SUBMITTED_CONTRIBUTIONS = 5`; `assert-contribution-threshold.ts` |
| Profil > Peran > Jadi verifikator | `mobile/lib/features/profile/presentation/pages/profile_page.dart` baris 155 sampai 170 (grup `profileGroupRole` "Peran", tile `profileBecomeVerifier` "Jadi verifikator", rute `/verifier-application`, tampil untuk peran kontributor) |
| Isi nama, nomor HP, alamat, akun media sosial; pilih dialek, tulis alasan | ARB `verifierApplicationFullNameLabel`, `verifierApplicationPhoneLabel`, `verifierApplicationAddressLabel`, `verifierApplicationSocialSection` "Media sosial (minimal 1)", `verifierApplicationDialectLabel` + pilihan Umum / Sambas Kota / Sambas Pesisir / Lainnya, `verifierApplicationReasonLabel` |
| Nomor HP hanya untuk admin, tidak tampil di profil | ARB `verifierApplicationPrivacyNote` ("Nomor HP, alamat, dan foto diri hanya untuk admin, tidak tampil di profil publik.") |
| Admin yang memutuskan | ARB `verifierApplicationRequirementBody` ("admin yang memutuskan"); `approve-verifier-application.use-case.ts` (peran jadi `reviewer`) |
| Setelah disetujui masuk ulang, Area Verifikator muncul di Profil | ARB `verifierApplicationAfterBody`, `verifierApplicationApprovedBody`, `verifierApplicationReLoginCta` "Masuk ulang"; `profile_page.dart` `_ReviewQueueTile` (`profileReviewArea` "Area Verifikator") |
| Ada badge verifikator, meninjau menambah poin | ARB `verifierApplicationBenefitBody` ("Badge verifikator di profil ... Meninjau juga menambah poin Ketelitian di leveling"); `api/src/modules/leveling/domain/leveling.ts` baris 13 `verification: 6` |
| Tetap bisa mengusulkan seperti biasa (tidak dibacakan, catatan) | ARB `verifierApplicationUnchangedBody` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Fitur dipilih sendiri (mode mandiri):** Jadi verifikator, lanjutan 22 (usul kata) dan 04 (yang baru menyinggungnya satu kalimat). Kandidat lain dicatat di Brainstorming.
- **"Bisa jadi tetanggamu sendiri"** adalah kalimat bercanda yang berpijak pada fakta "verifikator = anggota komunitas"; tidak menyebut orang atau jumlah verifikator sungguhan. Kalau Tuan ingin menyebut jumlah verifikator, itu klaim data yang harus Tuan konfirmasi dulu.
- **Seruan titik balik `INAMA SYUDUDU!`** setelah "Tapi ..." (22 memakai MAQOLI INA).
- **Suara ElevenLabs:** empat suara (Mamaguf, Santri, Napi, Rino). Santri sama dengan 17, 18, 21; Napi sama dengan 20; Rino sama dengan 15, 21. Catat nama suaranya di tabel "Suara karakter" `skill/karakter.md` (kolom ElevenLabs masih kosong untuk ketiganya).
- **Suara VoiceStudio (person target):** Gufron `gufron`, Santri `orang_2`, Napi `orang_3`, Rino `orang_5`; tidak ada profil yang dipakai dua karakter (Enggar dan Ibnul tidak tampil), jadi frontmatter `voicestudio:` tidak perlu. `orang_3` termasuk profil yang kadang membocorkan kata dari rekaman referensinya di awal klip (uji 2026-12-23): dengarkan baris Napi (3 dan 21) dan ulangi dengan `vs_generate.py 23 --only N` kalau perlu. Generate: `/start-voicestudio episode 23`, perkirakan `--speed 1.1` supaya di bawah 90 dtk.
- **Layar yang dibutuhkan (rekam lebar 1080 px kalau bisa, pelajaran 16; tema bebas):**
  1. Tab Profil digulir sampai grup "Peran" dengan tile "Jadi verifikator". Tile ini hanya tampil untuk akun berperan kontributor; kalau akun Tuan admin atau verifikator, pakai akun uji, atau rekam pintu lain: halaman Tentang, kartu "Mau jadi verifikator?" dengan tombol "Ajukan diri".
  2. Halaman pengajuan: kartu "Syarat mengajukan", tile "Pelajari peran verifikator", lalu formulir digulir pelan (Nama lengkap, Nomor HP, Alamat, Media sosial, Dialek yang dikuasai, Alasan). **Jangan isi data asli**: biarkan kosong atau pakai isian contoh, dan jangan tekan "Kirim pengajuan".
  3. (Opsional) halaman "Peran verifikator" (Apa itu verifikator, Apa yang dilakukan, Manfaat).
  4. (Opsional) tile "Area Verifikator" di Profil akun verifikator, untuk beat 10. Kalau tidak ada, digambar ulang vektor dengan teks persis ARB.
  Wajah atau nama akun orang lain yang ikut terekam diblur sebelum dipakai (repo publik).
- **Panjang:** 162 kata, `check_narasi.py` PASS tanpa WARN. Anggaran klip per baris (pelajaran A1) 150 kata untuk 85 dtk di speed 1.0; dengan `--speed 1.1` perkiraannya 84 sampai 88 dtk. Kalau rakitan masih di atas 90 dtk, pendekkan "Yang tepat disetujui, yang kurang ditolak dengan alasan, yang hampir pas dikoreksi." (buang "dengan alasan"). Kalau naskah diubah, jalankan ulang `voicestudio.py` dan `check_narasi.py`.
- **Backsound:** `sambas_teladan.mp3` (giliran; 22 memakai kapal_belon).

## Pola yang dipakai
- Hook = rasa bangga kecil ("usulanku disetujui!") yang memancing pertanyaan "siapa yang memeriksa?", jawabannya (kamu sendiri bisa) ditahan sampai INAMA; penutup adu pilihan "tukang usul atau tukang periksa" menyambung ke hook (kartu dicap lagi, loop).
- Lanjutan episode sebelumnya (22 usul kata, 23 periksa usulan): dua episode berurutan membentuk satu alur warga.
- Seruan dibalik urutannya dari 22: BETUL di babak 2 (setelah klaim akurasi), INAMA di babak 3 setelah "Tapi ...", KEPROK babak 6.
- Hook dibuka lawan bicara seperti 22, tapi lawan dominannya berganti (22 Ibnul, 23 Santri) dan pemeran tidak ada yang sama dengan 22.
- Privasi dijelaskan lewat kekhawatiran murid (Rino), dijawab satu kalimat dari teks aplikasi.
