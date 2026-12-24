---
episode: 32_komunitas
judul: "Komunitasmu sudah ada di SambasKu?"
fitur: Komunitas (Eksplorasi > Komunitas): daftar komunitas, organisasi, dan perkumpulan di Sambas dengan kategori (Seni & Budaya, Bahasa, Pendidikan, UKM, Lainnya) dan pencarian; daftarnya masih kosong sehingga warga bisa jadi yang pertama; Usul Komunitas (tanda plus) dengan nama, kategori, dan deskripsi minimal 10 huruf, logo menyusul; ditinjau tim; Usulan Saya dengan status Menunggu, Disetujui, Ditolak, Dibatalkan; lencana Mitra Resmi untuk komunitas mitra
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 155
tempo_kata_per_detik: (belum, perkiraan 1,9 dengan speed 1.1, acuan 22)
audio: (belum, menunggu take ElevenLabs dari Tuan)
video: (belum)
backsound: sambas_teladan.mp3 (izin; 30 sudah memakai sambas_teladan, 31 sambas_kote_budaye; pilih yang belum dipakai episode terakhir)
presenter: gufron
lawan: arman
pemeran: gufron (presenter), arman (lawan bicara dominan: punya sanggar tari di kampung yang belum terdaftar, bertanya soal akun dan formulir), ibnul (satu pertanyaan penutup)
status: draf (butuh suara ElevenLabs dari Tuan; layar daftar dari screenshot yang sudah ada di koleksi, formulir dan detail digambar ulang, tanpa rekaman baru)
---

# Komunitasmu sudah ada di SambasKu?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur **Komunitas** (grup warga dan kegiatan bersama) belum pernah jadi episode fitur. Layar daftarnya ada di koleksi: `videos/14_siapa_yang_bayar/input/home_komunitas.jpg`, dengan judul "Komunitas", Sorotan, kolom cari, chip kategori, dan kosong "Belum ada komunitas terdaftar" dengan tombol Usul Komunitas. Drama episode = Arman punya sanggar tari di kampung yang belum ada di aplikasi, dan bertanya apakah harus jadi anggota resmi dulu. Seruan titik balik memakai `INAMA SYUDUDU!` untuk penyangkalan.

## Brainstorming (bahan, tidak dibacakan)

**Kenapa fitur ini (riset 2026-12-24):**
- Komunitas adalah salah satu dari 12 ubin Eksplorasi (`exploreCategoryKomunitas`) dan belum disebut di episode fitur mana pun. 14 hanya menyebut Sponsor & Tim dan logo "Didukung oleh" di halaman Komunitas.
- Layar daftarnya sudah ada dan kosong, jadi episode mengajak warga mengisi, sama seperti 19 (Usaha) dan 27 (Acara). Sudutnya dibuat beda: fokus ke pertanyaan "harus jadi anggota dulu?" dan ke proses tinjau, bukan ke isi data.
- Yang tidak dibahas: sorotan dan lencana Mitra Resmi (tidak ada contoh di koleksi), dan Sponsor (sudah di 14).

**Apa itu Komunitas (kode dan ARB, 2026-12-24):**
- Halaman daftar (`community_list_page.dart`): judul "Komunitas", subjudul "Komunitas, organisasi, dan perkumpulan di Sambas" (`communityListSubtitle`), Sorotan (`communityFeaturedSection`), kolom "Cari nama komunitas…" (`communitySearchHint`), chip kategori: Semua, Seni & Budaya, Bahasa, Pendidikan, UKM, Lainnya.
- Kosong: "Belum ada komunitas terdaftar" dengan ajakan "Punya komunitas atau tahu komunitas di Sambas? Boleh kamu usulkan." (`communityOrgEmpty`, `communityOrgEmptyHint`).
- Usul (`community_contribute_page.dart`): tombol plus di kanan atas, judul "Usul Komunitas". Isi: Nama Komunitas (minimal 2 huruf), Kategori, Deskripsi (minimal 10 huruf, `communityContributeDescRequired`), logo "opsional, menyusul" (`communityContributeLogoHint`). Catatan: "Usulanmu akan ditinjau tim sebelum tampil di daftar komunitas." Tombol "Kirim Usulan". Harus masuk dulu (`communityContributeLoginGate`).
- Usulan Saya (`community_proposals_page.dart`): status Menunggu, Disetujui, Ditolak, Dibatalkan (`communityProposalStatus*`). Ditolak menampilkan catatan peninjau. Batalkan usulan minta konfirmasi dulu: "Usulan yang dibatalkan tidak akan masuk antrean tinjauan tim."
- Detail (`community_detail_page.dart`): Kategori, Kecamatan, tombol Hubungi (`communityOrgContact`), dan lencana "Mitra Resmi" untuk komunitas mitra (`communityBadgeOfficialPartner`).

**Sudut cerita (satu sudut per episode):**
- A. **Komunitasmu belum terdaftar? Kamu bisa jadi yang pertama (dipilih):** pertanyaan lawan bicara soal akun dan anggota dijawab, lalu proses tinjau dijelaskan.
- B. Sudut "mitra resmi": tidak ada contoh di koleksi dan terlalu dekat dengan 14, jadi hanya disebut sebagai satu kalimat.
- C. Sudut "daftar yang kosong": dipakai sebagai kalimat pembuka, bukan judul.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ARMAN:` = lawan bicara dominan. `IBNUL:` = satu pertanyaan penutup. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ARMAN: Ketua, sanggar tari di kampungku belum ada di SambasKu. Bisa didaftarkan?
Tentu bisa, Arman. Daftarnya masih kosong, kamu bisa jadi yang pertama.
Muridku sekalian, buka tab Eksplorasi, lalu ketuk Komunitas.
ARMAN: Harus masuk akun dulu, Ketua?
Betul, masuk akun dulu ya. Lalu ketuk tanda plus, pilih Usul Komunitas.

ARMAN: Harus jadi anggota resmi dulu, Ketua?
INAMA SYUDUDU!
PENONTON: Wooow!
Tidak perlu. Siapa pun yang tahu komunitasnya boleh mengusulkan.

IBNUL: Isi apa saja, Ketua?
Nama komunitas, kategori, dan deskripsi singkat, minimal sepuluh huruf.
Logo boleh menyusul, nanti saja.
Usulanmu ditinjau tim dulu sebelum tampil.
Jadi tidak langsung tampil, tapi pasti dicek.

ARMAN: Kalau ditolak, gimana?
Baca catatannya dulu di Usulan Saya, lalu perbaiki.
BETUL APA BETUL?
PENONTON: BETULLL!

IBNUL: Kalau sudah tampil, ada tanda khusus, nggak?
Komunitas mitra resmi punya lencana sendiri, Ibnul.
ARMAN: Keren, sanggarku nanti bisa dicari orang!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cek Eksplorasi, ketuk Komunitas, lalu lihat siapa yang sudah berkumpul.
Mari daftarkan komunitas di kampungmu.
IBNUL: Komunitas apa yang mau kamu usulkan? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 32`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). **Ibnul** = suara lawan bicara 08 dan 09. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah INAMA dan KEPROK cukup baris kosong. Ucapan: "INAMA SYUDUDU" (i-na-ma syu-du-du), "SambasKu" (sam-bas-ku), "Komunitas" normal.

```
Arman: [curious] Ketua, sanggar tari di kampungku belum ada di SambasKu. Bisa didaftarkan?
Mamaguf: [warmly] Tentu bisa, Arman. Daftarnya masih KOSONG, kamu bisa jadi yang PERTAMA.
Mamaguf: [teaching] Muridku sekalian, buka tab EKSPLORASI, lalu ketuk KOMUNITAS.
Arman: [doubtful] Harus masuk akun dulu, Ketua?
Mamaguf: [reassuring] Betul, masuk akun dulu ya. Lalu ketuk tanda PLUS, pilih USUL KOMUNITAS.

Arman: [worried] Harus jadi anggota resmi dulu, Ketua?
Mamaguf: [shouting] INAMA SYUDUDU!
Mamaguf: [excited] Tidak perlu. Siapa pun yang tahu komunitasnya boleh mengusulkan.

Ibnul: [curious] Isi apa saja, Ketua?
Mamaguf: [teaching] Nama komunitas, kategori, dan deskripsi singkat, minimal sepuluh huruf.
Mamaguf: [cheerful] Logo boleh menyusul, nanti saja.
Mamaguf: [serious] Usulanmu ditinjau tim dulu sebelum tampil.
Mamaguf: [reassuring] Jadi tidak langsung tampil, tapi pasti dicek.

Arman: [worried] Kalau DITOLAK, gimana?
Mamaguf: [teaching] Baca catatannya dulu di USULAN SAYA.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]

Ibnul: [curious] Kalau sudah tampil, ada tanda khusus, nggak?
Mamaguf: [confident] Komunitas mitra resmi punya LENCANA sendiri, Ibnul.
Arman: [happy] Keren, sanggarku nanti bisa dicari orang!

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Cek Eksplorasi, ketuk Komunitas, lalu lihat siapa yang sudah berkumpul.
Mamaguf: [warmly] Mari daftarkan komunitas di kampungmu.
Ibnul: [playfully] Komunitas apa yang mau kamu usulkan? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_wow` setelah INAMA SYUDUDU (penyangkalan: tidak perlu jadi anggota resmi).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak tiga kalimat lawan bicara.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Arman** = `orang_4`, **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Ibnul** = `orang_5`.

1. **Arman** -> `orang_4`

```
Ketua, sanggar tari di kampungku belum ada di SambasKu. Bisa didaftarkan?
```

2. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Tentu bisa, Arman. Daftarnya masih kosong, kamu bisa jadi yang pertama.
Muridku sekalian, buka tab eksplorasi, lalu ketuk komunitas.
```

3. **Arman** -> `orang_4`

```
Harus masuk akun dulu, Ketua?
```

4. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Betul, masuk akun dulu ya. Lalu ketuk tanda plus, pilih usul komunitas.
```

5. **Arman** -> `orang_4`

```
Harus jadi anggota resmi dulu, Ketua?
```

6. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Inama syududu!
Tidak perlu. Siapa pun yang tahu komunitasnya boleh mengusulkan.
```

7. **Ibnul** -> `orang_5`

```
Isi apa saja, Ketua?
```

8. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Nama komunitas, kategori, dan deskripsi singkat, minimal sepuluh huruf.
Logo boleh menyusul, nanti saja.
Usulanmu ditinjau tim dulu sebelum tampil.
Jadi tidak langsung tampil, tapi pasti dicek.
```

9. **Arman** -> `orang_4`

```
Kalau ditolak, gimana?
```

10. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Baca catatannya dulu di usulan saya.
Betul apa betul? ...
```

11. **Ibnul** -> `orang_5`

```
Kalau sudah tampil, ada tanda khusus, nggak?
```

12. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Komunitas mitra resmi punya lencana sendiri, Ibnul.
```

13. **Arman** -> `orang_4`

```
Keren, sanggarku nanti bisa dicari orang!
```

14. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Keprok atuh!

Cek Eksplorasi, ketuk Komunitas, lalu lihat siapa yang sudah berkumpul.
Mari daftarkan komunitas di kampungmu.
```

15. **Ibnul** -> `orang_5`

```
Komunitas apa yang mau kamu usulkan? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 31, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py`. Layar daftar dari `videos/14_siapa_yang_bayar/input/home_komunitas.jpg` (sudah di koleksi, kosong). Formulir Usul dan Usulan Saya digambar ulang dari fakta kode. Tidak ada rekaman baru.

Kode tata letak: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom. Hero berulang = **kursi kosong** di daftar komunitas yang terisi satu per satu.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ARMAN: sanggar tari belum ada, bisa didaftarkan? | `L1` poster | `navy` | Frame 0 bergerak: lima lingkaran kosong di daftar komunitas, satu berkedip; Duo Arman `think` + gelembung | (awal) | `whoosh`, `pop` |
| 2 | Daftarnya kosong, kamu jadi yang pertama; tab Eksplorasi, ketuk Komunitas | `L6` UI zoom, `PIP` | `teal` | Tile Komunitas di Eksplorasi disorot dengan jari telunjuk; daftar kosong dengan ikon kelompok dari `home_komunitas.jpg` | `match` (lingkaran kosong jadi ubin) | `tap`, `pop` |
| 3 | ARMAN: harus masuk akun dulu? betul; tanda plus, usul komunitas | `L4` split | `plum` | Kiri: Arman `think` + gelembung; kanan: tanda plus di kanan atas menyala, sheet "Usul Komunitas" meluncur naik | `whip` | `blip`, `tap` |
| 4 | ARMAN: anggota resmi dulu? INAMA SYUDUDU! | `L3` kinetik | `sun` | `bigchip` "INAMA SYUDUDU!" berdenyut; siluet orang tanpa seragam melangkah masuk tanpa pintu | `cut` | `riser`, `chime`, `crowd_wow` |
| 5 | Isi nama, kategori, deskripsi minimal sepuluh huruf; logo menyusul | `L2` layar penuh | `teal` | Form digambar ulang: kolom Nama, chip kategori (Seni & Budaya terpilih), kolom deskripsi dengan penghitung huruf | `stack` | `tick`, `pop` |
| 6 | Ditinjau tim dulu; ARMAN: kalau ditolak? baca catatan di Usulan Saya | `L6` UI zoom | `maroon` | Loupe ke daftar Usulan Saya: status Menunggu, lalu baris Ditolak dengan catatan peninjau | `glitch` | `scratch`, `tick` |
| 7 | BETUL APA BETUL? + BETULLL! | `L3` | `teal` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Arman, Ibnul) | `sweep` | `sparkle`, `crowd_betul` |
| 8 | IBNUL: ada tanda khusus?; lencana mitra resmi; ARMAN: bisa dicari orang | `L4` split | `plum` | Kiri: Ibnul `point` + gelembung; kanan: kartu komunitas dengan lencana "Mitra Resmi" (vektor) dan Arman `open` | `stack` | `pop`, `sparkle` |
| 9 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 10 | CTA: cek Eksplorasi, Komunitas; daftarkan komunitas kampungmu; IBNUL: komunitas apa? tulis di komentar! | `L1` | `sun` | Daftar komunitas dengan satu kursi yang terisi; kartu komentar dua tombol "Kesenian" vs "Pendidikan" bergoyang bergantian; `loop` ke hook | `iris` | `swell` |

Transisi berurutan: (awal), match, whip, cut, stack, glitch, sweep, stack, cut, iris. Tidak ada jenis sama berturut-turut; satu `match` dibawa objek (lingkaran jadi ubin). BETUL (beat 7) dan KEPROK (beat 9) berjarak satu beat isi (beat 8).

**Momen lucu (minimal 3, tersebar):** daftar kosong dengan lingkaran berkedip (beat 1), siluet orang masuk tanpa pintu saat "INAMA SYUDUDU!" (beat 4), Arman "keren, sanggarku bisa dicari!" dengan kartu lencana (beat 8), penutup pilihan komunitas (beat 10).

## Fakta dan sumbernya
| Klaim di naskah | Sumber |
|---|---|
| Tile Komunitas di Eksplorasi | `exploreCategoryKomunitas` di `app_id.arb`, `home_komunitas.jpg` |
| Daftar kosong "Belum ada komunitas terdaftar" | `communityOrgEmpty`, `communityOrgEmptyHint` |
| Usul Komunitas lewat tanda plus | `community_contribute_page.dart`, `communityContributeTitle` |
| Nama minimal 2 huruf, deskripsi minimal 10 huruf | `communityContributeNameRequired`, `communityContributeDescRequired` |
| Logo opsional, menyusul | `communityContributeLogoHint` |
| Ditinjau tim sebelum tampil | `communityContributeNote` |
| Usulan Saya: Menunggu, Disetujui, Ditolak, Dibatalkan | `communityProposalStatus*`, `community_proposals_page.dart` |
| Lencana Mitra Resmi | `communityBadgeOfficialPartner`, `community_detail_page.dart` |
| Harus masuk akun untuk mengusulkan | `communityContributeLoginGate` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Tanpa rekaman baru:** daftar memakai `home_komunitas.jpg` yang sudah ada. Formulir dan Usulan Saya digambar ulang dari kode.
- **Daftar masih kosong di layar.** Naskah berkata "kamu bisa jadi yang pertama", jadi tidak menjanjikan isi daftar. Kalau daftar sudah terisi saat produksi, beat 2 perlu diganti.
- **Yang perlu Tuan siapkan: take ElevenLabs** (satu take utuh, atau per baris). Suara: **Mamaguf** = suara Gufron, **Arman** = suara 19, **Ibnul** = suara 08 dan 09.
- **Lencana Mitra Resmi:** naskah hanya menyebut lencana itu ada, tidak cara mendapatkannya (belum saya cek di API). Kalau Tuan ingin dijelaskan, beri tahu aturannya.
- **Seruan `INAMA SYUDUDU`** sudah dipakai di 21, 23, 25, dan 27. Dipakai di sini untuk penyangkalan (tidak perlu jadi anggota resmi). Kalau Tuan ingin rotasi lain, `MAQOLI INA` atau `ASKOLI MAKOLI INA INA NYA` bisa menggantikannya.
- **Backsound:** `sambas_teladan.mp3` (izin, giliran).
- **Panjang:** target 82 sampai 88 dtk. Cek dengan `check_narasi.py`.

## Pola yang dipakai
- Hook = pertanyaan lawan bicara yang punya masalah nyata ("sanggar tari belum ada, bisa didaftarkan?"), jawaban ditahan sampai penyangkalan.
- Penutup menyambung ke hook lewat pertanyaan komunitas apa yang mau diusulkan (loop ke daftar kosong).
- Fitur dijelaskan sebagai alur (buka, usul, ditinjau, tampil), bukan daftar tombol.
