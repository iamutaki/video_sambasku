---
episode: 32_komunitas
judul: "Komunitasmu sudah ada di SambasKu?"
fitur: Komunitas (Eksplorasi > Komunitas): daftar komunitas, organisasi, dan perkumpulan di Sambas dengan kategori (Seni & Budaya, Bahasa, Pendidikan, UKM, Lainnya) dan pencarian; daftarnya masih sedikit sehingga komunitas lain ditunggu; Usul Komunitas (tanda plus) dengan nama, kategori, dan deskripsi minimal 10 huruf, logo menyusul; ditinjau tim; Usulan Saya dengan status Menunggu, Disetujui, Ditolak, Dibatalkan; lencana Mitra Resmi untuk komunitas mitra
tanggal: 2026-12-24
durasi_detik: (belum, perkiraan 82 sampai 88 dengan klip per baris VoiceStudio di speed 1.1)
jumlah_kata: 152
tempo_kata_per_detik: (belum, perkiraan 1,9 dengan speed 1.1, acuan 22)
audio: (belum, menunggu take ElevenLabs dari Tuan)
video: (belum)
backsound: sambas_teladan.mp3 (izin; 30 sudah memakai sambas_teladan, 31 sambas_kote_budaye; pilih yang belum dipakai episode terakhir)
presenter: gufron
lawan: arman
pemeran: gufron (presenter), arman (lawan bicara dominan: punya sanggar tari di kampung yang belum terdaftar, bertanya soal akun dan formulir), ibnul (satu pertanyaan penutup)
status: draf (butuh suara ElevenLabs dari Tuan; kartu daftar, formulir, dan detail digambar ulang kalau tidak ada screenshot baru)
---

# Komunitasmu sudah ada di SambasKu?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Fitur **Komunitas** (grup warga dan kegiatan bersama) belum pernah jadi episode fitur. Layar daftarnya ada di koleksi: `videos/14_siapa_yang_bayar/input/home_komunitas.jpg`, dengan judul "Komunitas", Sorotan, kolom cari, dan chip kategori. Bagian bawahnya masih menampilkan "Belum ada komunitas terdaftar", keadaan lama yang tidak dipakai lagi: sejak 22 Desember 2026 daftarnya sudah terisi. Drama episode = Arman punya sanggar tari di kampung yang belum ada di aplikasi, dan bertanya apakah harus jadi anggota resmi dulu. Seruan titik balik memakai `YAK BAYAK!` untuk penyangkalan.

## Brainstorming (bahan, tidak dibacakan)

**Kenapa fitur ini (riset 2026-12-24):**
- Komunitas adalah salah satu dari 12 ubin Eksplorasi (`exploreCategoryKomunitas`) dan belum disebut di episode fitur mana pun. 14 hanya menyebut Sponsor & Tim dan logo "Didukung oleh" di halaman Komunitas.
- Isi daftarnya masih sedikit, jadi episode mengajak warga mengisi, sama seperti 19 (Usaha) dan 27 (Acara). Sudutnya dibuat beda: fokus ke pertanyaan "harus jadi anggota dulu?" dan ke proses tinjau, bukan ke isi data.
- Yang tidak dibahas: sorotan dan lencana Mitra Resmi (tidak ada contoh di koleksi), dan Sponsor (sudah di 14).

**Apa itu Komunitas (kode dan ARB, 2026-12-24):**
- Halaman daftar (`community_list_page.dart`): judul "Komunitas", subjudul "Komunitas, organisasi, dan perkumpulan di Sambas" (`communityListSubtitle`), Sorotan (`communityFeaturedSection`), kolom "Cari nama komunitas…" (`communitySearchHint`), chip kategori: Semua, Seni & Budaya, Bahasa, Pendidikan, UKM, Lainnya.
- Kalau kosong (bukan keadaan sekarang): "Belum ada komunitas terdaftar" dengan ajakan "Punya komunitas atau tahu komunitas di Sambas? Boleh kamu usulkan." (`communityOrgEmpty`, `communityOrgEmptyHint`).
- Usul (`community_contribute_page.dart`): tombol plus di kanan atas, judul "Usul Komunitas". Isi: Nama Komunitas (minimal 2 huruf), Kategori, Deskripsi (minimal 10 huruf, `communityContributeDescRequired`), logo "opsional, menyusul" (`communityContributeLogoHint`). Catatan: "Usulanmu akan ditinjau tim sebelum tampil di daftar komunitas." Tombol "Kirim Usulan". Harus masuk dulu (`communityContributeLoginGate`).
- Usulan Saya (`community_proposals_page.dart`): status Menunggu, Disetujui, Ditolak, Dibatalkan (`communityProposalStatus*`). Ditolak menampilkan catatan peninjau. Batalkan usulan minta konfirmasi dulu: "Usulan yang dibatalkan tidak akan masuk antrean tinjauan tim."
- Detail (`community_detail_page.dart`): Kategori, Kecamatan, tombol Hubungi (`communityOrgContact`), dan lencana "Mitra Resmi" untuk komunitas mitra (`communityBadgeOfficialPartner`).

**Sudut cerita (satu sudut per episode):**
- A. **Komunitasmu belum terdaftar? Usulkan, meski kamu bukan anggota (dipilih):** pertanyaan lawan bicara soal akun dan anggota dijawab, lalu proses tinjau dijelaskan.
- B. Sudut "mitra resmi": tidak ada contoh di koleksi dan terlalu dekat dengan 14, jadi hanya disebut sebagai satu kalimat.
- C. Sudut "daftar yang masih sedikit": dipakai sebagai satu kalimat, bukan judul. Isi daftarnya dibahas di episode 40.

## Riset media sosial
Tanggal riset: 2026-12-25

| Sumber publik | Temuan dan kaitannya dengan penonton | Tagar pilihan |
|---|---|---|
| [YouTube, 23 September 2024](https://www.youtube.com/watch?v=4hA_IOwTA6s) | Unggahan Kalbar menyandingkan nama sanggar dan tari yang dibawakan. Deskripsi memakai tagar tari Melayu, sesuai contoh pembuka. | #tarimelayu |
| [YouTube, 3 Oktober 2017](https://www.youtube.com/watch?v=lp0G9Lcj3NM) | Nama komunitas dan Kabupaten Sambas muncul bersama dalam judul. Usulkan kata komunitas sebagai penanda jenis kelompok. | #komunitas |
| [YouTube, 20 Januari 2026](https://www.youtube.com/watch?v=bJ5c6nFp2lM) | Dua tagar lokasi pada unggahan tradisi Melayu menghubungkan Sambas dan Kalimantan Barat. Pakai keduanya untuk konteks sanggar setempat. | #sambas #kalimantanbarat |

Arah caption: Sanggar tari menghubungkan nama komunitas dengan kegiatan yang pernah ditonton warga. Contoh ini memudahkan orang menyebut nama kelompok lain di Sambas, termasuk jika mereka bukan anggota. Jangan memberi kesan kelompok dalam rujukan sudah menjadi mitra.

Rujukan yang dapat diperiksa berasal dari YouTube. Akses TikTok dan Facebook Reels terbatas. Hasil Instagram belum cukup untuk perbandingan. Contoh ini menunjukkan pilihan kata dan konteks, tanpa klaim tren terkini.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ARMAN:` = lawan bicara dominan. `IBNUL:` = satu pertanyaan penutup. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ARMAN: Sanggar tari di kampungku belum ada di SambasKu, Ketua. Bisa didaftarkan?
Tentu bisa, Arman. Daftarnya masih sedikit, sanggarmu ditunggu.
Muridku sekalian, buka tab Eksplorasi, lalu ketuk Komunitas.
ARMAN: Harus masuk akun dulu, Ketua?
Betul, masuk akun dulu ya. Lalu ketuk tanda plus, pilih Usul Komunitas.

ARMAN: Harus jadi anggota resmi dulu, Ketua?
YAK BAYAK!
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

## File suara

[ElevenLabs](elevenlabs.txt) untuk dialog bertag. [VoiceStudio](voicestudio.txt) untuk teks bersih per giliran.

### Giliran VoiceStudio
| Baris di `voicestudio.txt` | Pembicara | Profil |
|---|---|---|
| 1 | Arman | `orang_4` |
| 4-5 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 8 | Arman | `orang_4` |
| 11 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 14 | Arman | `orang_4` |
| 17-18 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 21 | Ibnul | `orang_5` |
| 24-27 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 30 | Arman | `orang_4` |
| 33-34 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 37 | Ibnul | `orang_5` |
| 40 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 43 | Arman | `orang_4` |
| 46-49 | Mamaguf (Gufron, suara penjelas) | `gufron` |
| 52 | Ibnul | `orang_5` |

## Catatan rekaman

Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16 sampai 23), atau per baris lewat VoiceStudio (`/start-voicestudio episode 32`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = santai, sedikit sok tahu (suara yang sama dengan 19). **Ibnul** = suara lawan bicara 08 dan 09. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` dan baris kosong (sekitar 1,5 detik); setelah YAK BAYAK dan KEPROK cukup baris kosong. Ucapan: "YAK BAYAK" dibaca seperti tertulis, mengikuti contoh Tuan, "SambasKu" (sam-bas-ku), "Komunitas" normal.

### Suara penonton
- `crowd_wow` setelah YAK BAYAK (penyangkalan: tidak perlu jadi anggota resmi).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. BETUL dan KEPROK berjarak tiga kalimat lawan bicara.

## Struktur dan visual (rencana)
Aturan 09 sampai 31, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py`. Dari `videos/14_siapa_yang_bayar/input/home_komunitas.jpg` hanya dipakai bagian atas (hero, kolom cari, chip kategori); bagian "Belum ada komunitas terdaftar" dipotong karena sudah usang. Kartu daftarnya memakai screenshot terbaru kalau ada, atau digambar ulang dan diberi label "Ilustrasi". Nama komunitas yang sudah tayang tidak dibesarkan, supaya tidak mendahului episode 40. Formulir Usul dan Usulan Saya digambar ulang dari fakta kode.

Kode tata letak: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom. Hero berulang = **kursi kosong** di daftar komunitas yang terisi satu per satu.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ARMAN: sanggar tari belum ada, bisa didaftarkan? | `L1` poster | `navy` | Frame 0 bergerak: daftar komunitas dengan satu kursi terisi dan empat kursi kosong, satu kursi kosong berkedip; Duo Arman `think` + gelembung | (awal) | `whoosh`, `pop` |
| 2 | Daftarnya masih sedikit, sanggarmu ditunggu; tab Eksplorasi, ketuk Komunitas | `L6` UI zoom, `PIP` | `teal` | Tile Komunitas di Eksplorasi disorot dengan jari telunjuk; bagian atas `home_komunitas.jpg`, lalu satu kartu terisi dengan ruang kosong di bawahnya ("Ilustrasi" kalau digambar ulang) | `match` (kursi kosong jadi ubin) | `tap`, `pop` |
| 3 | ARMAN: harus masuk akun dulu? betul; tanda plus, usul komunitas | `L4` split | `plum` | Kiri: Arman `think` + gelembung; kanan: tanda plus di kanan atas menyala, sheet "Usul Komunitas" meluncur naik | `whip` | `blip`, `tap` |
| 4 | ARMAN: anggota resmi dulu? YAK BAYAK! | `L3` kinetik | `sun` | `bigchip` "YAK BAYAK!" berdenyut; siluet orang tanpa seragam melangkah masuk tanpa pintu | `cut` | `riser`, `chime`, `crowd_wow` |
| 5 | Isi nama, kategori, deskripsi minimal sepuluh huruf; logo menyusul | `L2` layar penuh | `teal` | Form digambar ulang: kolom Nama, chip kategori (Seni & Budaya terpilih), kolom deskripsi dengan penghitung huruf | `stack` | `tick`, `pop` |
| 6 | Ditinjau tim dulu; ARMAN: kalau ditolak? baca catatan di Usulan Saya | `L6` UI zoom | `maroon` | Loupe ke daftar Usulan Saya: status Menunggu, lalu baris Ditolak dengan catatan peninjau | `glitch` | `scratch`, `tick` |
| 7 | BETUL APA BETUL? + BETULLL! | `L3` | `teal` | `betul()` + kerumunan kepala karakter (tanpa Gufron, Arman, Ibnul) | `sweep` | `sparkle`, `crowd_betul` |
| 8 | IBNUL: ada tanda khusus?; lencana mitra resmi; ARMAN: bisa dicari orang | `L4` split | `plum` | Kiri: Ibnul `point` + gelembung; kanan: kartu komunitas dengan lencana "Mitra Resmi" (vektor) dan Arman `open` | `stack` | `pop`, `sparkle` |
| 9 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 10 | CTA: cek Eksplorasi, Komunitas; daftarkan komunitas kampungmu; IBNUL: komunitas apa? tulis di komentar! | `L1` | `sun` | Daftar komunitas, kursi kosong dari hook kini terisi sanggar Arman (label "Ilustrasi"); kartu komentar dua tombol "Kesenian" vs "Pendidikan" bergoyang bergantian; `loop` ke hook | `iris` | `swell` |

Transisi berurutan: (awal), match, whip, cut, stack, glitch, sweep, stack, cut, iris. Tidak ada jenis sama berturut-turut; satu `match` dibawa objek (kursi jadi ubin). BETUL (beat 7) dan KEPROK (beat 9) berjarak satu beat isi (beat 8).

**Momen lucu (minimal 3, tersebar):** kursi kosong yang berkedip minta diisi (beat 1), siluet orang masuk tanpa pintu saat "YAK BAYAK!" (beat 4), Arman "keren, sanggarku bisa dicari!" dengan kartu lencana (beat 8), penutup pilihan komunitas (beat 10).

## Fakta dan sumbernya
| Klaim di naskah | Sumber |
|---|---|
| Tile Komunitas di Eksplorasi | `exploreCategoryKomunitas` di `app_id.arb`, `home_komunitas.jpg` |
| Daftarnya masih sedikit | `GET https://api.sambasku.com/api/v1/community/orgs?limit=50`, dicek 2026-12-25: 1 komunitas, `next_cursor` kosong. Cek ulang sebelum produksi |
| Usul Komunitas lewat tanda plus | `community_contribute_page.dart`, `communityContributeTitle` |
| Nama minimal 2 huruf, deskripsi minimal 10 huruf | `communityContributeNameRequired`, `communityContributeDescRequired` |
| Logo opsional, menyusul | `communityContributeLogoHint` |
| Ditinjau tim sebelum tampil | `communityContributeNote` |
| Usulan Saya: Menunggu, Disetujui, Ditolak, Dibatalkan | `communityProposalStatus*`, `community_proposals_page.dart` |
| Lencana Mitra Resmi | `communityBadgeOfficialPartner`, `community_detail_page.dart` |
| Harus masuk akun untuk mengusulkan | `communityContributeLoginGate` |

## Teks unggahan (tidak dibacakan)

- Usulan cover · Sanggarmu sudah terdaftar?
- [Caption dan tagar siap salin](caption.txt)
- Komentar pertama · Boleh sebut nama komunitas dan satu kegiatan khasnya. Simpan nomor pribadi pengurus untuk percakapan privat.
- Kredit mengikuti rencana `sambas_teladan.mp3`. Cocokkan dengan musik versi akhir sebelum unggah.

## Catatan untuk Tuan (cek sebelum generate voice)
- **Layar:** tidak ada rekaman yang wajib. Screenshot daftar terbaru disarankan, bisa sama dengan episode 40. Daftarnya di [requirement.md](requirement.md).
- **Revisi 2026-12-25 (permintaan Tuan):** daftar Komunitas sudah terisi, jadi "masih kosong, kamu bisa jadi yang pertama" diganti "masih sedikit, sanggarmu ditunggu". Pembuka tidak lagi dimulai dengan "Ketua,". Kalau daftarnya sudah ramai saat produksi, kalimat "masih sedikit" perlu ditinjau lagi.
- **Yang perlu Tuan siapkan: take ElevenLabs** (satu take utuh, atau per baris). Suara: **Mamaguf** = suara Gufron, **Arman** = suara 19, **Ibnul** = suara 08 dan 09.
- **Lencana Mitra Resmi:** naskah hanya menyebut lencana itu ada, tidak cara mendapatkannya (belum saya cek di API). Kalau Tuan ingin dijelaskan, beri tahu aturannya.
- **Seruan `YAK BAYAK`** sudah dipakai di 21, 23, 25, dan 27. Dipakai di sini untuk penyangkalan (tidak perlu jadi anggota resmi). Kalau Tuan ingin rotasi lain, `JOPE BE` atau `JAH GAJAH` bisa menggantikannya.
- **Backsound:** `sambas_teladan.mp3` (izin, giliran).
- **Panjang:** target 82 sampai 88 dtk. Cek dengan `check_narasi.py`.

## Pola yang dipakai
- Hook = pertanyaan lawan bicara yang punya masalah nyata ("sanggar tari belum ada, bisa didaftarkan?"), jawaban ditahan sampai penyangkalan.
- Penutup menyambung ke hook lewat pertanyaan komunitas apa yang mau diusulkan (loop ke kursi kosong di daftar).
- Fitur dijelaskan sebagai alur (buka, usul, ditinjau, tampil), bukan daftar tombol.
