---
episode: 16_bejelujor
judul: "Silsilah keluargamu cuma ada di kepala nenek?"
fitur: Bejelujor, aplikasi silsilah keluarga (genealogi) di SambasKu; akses dari tab Eksplorasi; Mode Lokal dan Mode Cloud; kolaborasi (undang keluarga lewat username atau tautan, peran Editor dan Pembaca, khusus Mode Cloud); tambah relasi (tahan kartu atau ketuk kartu lalu tombol tambah); Export dan Impor GEDCOM (5.5.1 dan 7.0), bisa dibuka di aplikasi silsilah lain
tanggal: 2026-12-22
durasi_detik: 77.8 (satu take ElevenLabs 76,6 dtk lima suara, plus jeda 0,7 dtk setelah INAMA dan 0,5 dtk setelah KEPROK)
jumlah_kata: 152
tempo_kata_per_detik: 1.95 (152 kata / 77,8 dtk; satu take lebih rapat dari klip per baris)
audio: videos/16_bejelujor/input/ElevenLabs_16_jeda.wav (dari satu take di input/asli, jeda disisipkan; dipisah per suara oleh speakers.py)
video: videos/16_bejelujor/work/SambasKu Bejelujor v1 captions.mp4
backsound: sambas_teladan.mp3 (bergantian: 12 kapal_belon, 13 sambas_teladan, 14 betantang_mate, 15 kapal_belon)
presenter: gufron
lawan: enggar
pemeran: gufron (presenter), enggar (lawan bicara dominan: anak muda berbaju Melayu yang silsilah keluarganya cuma diingat nenek; hook, sepupu ikut mengisi, pertanyaan komentar), baim (selaan HP kecemplung sumur), rino (selaan pindah aplikasi), napi (celetukan kakek buyut go internasional); lima suara
status: video v1
---

# Silsilah keluargamu cuma ada di kepala nenek?

Episode fitur. Banyak keluarga Sambas menyimpan silsilah di ingatan orang tua, di catatan tulisan tangan, atau di grup keluarga yang tenggelam oleh pesan lain. Bejelujor (bahasa Sambas: menelusuri asal usul) memindahkannya ke HP: pohon keluarga yang bisa ditambah lewat satu tahan jari, disimpan lokal atau di cloud, diisi bareng keluarga, dan dibawa ke aplikasi silsilah mana pun lewat GEDCOM. Drama episode = rasa cemas "silsilahnya cuma di kepala nenek", dijawab dengan langkah nyata dari rekaman Tuan, lalu dibalik INAMA terhadap ketakutan "data terkunci di satu aplikasi".

## Brainstorming (bahan, tidak dibacakan)

**Apa itu Bejelujor:**
- Aplikasi silsilah keluarga (genealogy app) di dalam SambasKu. Kategori di Eksplorasi: "Bejelujor", subjudul "Catat silsilah keluarga di perangkatmu" (ARB `exploreCategoryBejelujor`, `exploreCategoryBejelujorSubtitle`).
- Nama dari kosakata Sambas *bejelujor* = menelusuri asal usul (data kosakata komunitas di `csv/002-misterpangalayo`).
- Halaman hub: daftar silsilah (nama, mode, waktu diperbarui, jumlah orang), tombol "Impor GEDCOM" dan "Silsilah baru", ikon amplop = "Undangan" (undangan silsilah yang menunggu).

**Dua mode penyimpanan (sheet "Simpan silsilah di mana?"):**
- **Mode Lokal:** "Hanya tersimpan di perangkat ini." Tanpa login.
- **Mode Cloud:** "Bisa dibuka dan diubah dari akun ini di HP lain." Perlu login ("Login dulu untuk membuat silsilah online."). Silsilah online dipulihkan ke perangkat baru setelah login (`bejelujorHubRehydratedCount`), jadi HP hilang bukan berarti silsilah hilang.
- Bisa pindah: "Jadikan online" (lokal ke cloud, maks 2.000 orang) dan "Jadikan lokal" (salinan server dihapus, anggota lain kehilangan akses).

**Kolaborasi (khusus Mode Cloud, "Anggota hanya untuk silsilah Mode Cloud."):**
- Halaman "Anggota silsilah" (menu ⋯ di pohon, hanya muncul untuk silsilah cloud): "Undang keluarga" lewat username SambasKu, atau "Atau bagikan tautan".
- Peran: **Editor** ("Dapat melihat dan mengubah data.") dan **Pembaca** ("Hanya dapat melihat data."); pemilik bisa mencabut akses dan menyerahkan kepemilikan.
- Undangan masuk di "Undangan silsilah" (ikon amplop di hub): Terima atau Tolak.
- Ada juga "Bagikan Publik" (tautan publik; orang yang masih hidup disamarkan) dan event aktivitas `bejelujor_member_invited`, `bejelujor_tree_shared`. Tidak dibahas di naskah supaya fokus.

**Menambah relasi (rekaman Tuan):**
- **Tahan (tekan lama) kartu seseorang:** daftar relasi langsung muncul: Istri (atau Suami), Anak laki-laki, Anak perempuan, Saudara laki-laki, Saudara perempuan, Ayah, Ibu. Hint di aplikasi: "Tekan lama kartu untuk menambah kerabat."
- **Ketuk kartu:** kartu terpilih (garis putus-putus), muncul dok aksi: tombol tambah (+, "Tambah relasi"), edit, menu, hapus. Tombol tambah membuka daftar relasi yang sama.
- Isi nama (opsional), Simpan, kartu baru langsung tersambung garis.
- Detail orang: Album foto, Linimasa, Jenis kelamin, Lahir dengan "Cara tulis tanggal" (Tepat, Sekitar, Sebelum, Sesudah, Antara), umur otomatis ("Umur hari ini: 35 tahun"), Tempat, Masih hidup, Pasangan, Status perkawinan.

**GEDCOM:**
- GEDCOM = *Genealogical Data Communication*, format file teks terbuka dan standar de facto untuk data silsilah, dibuat FamilySearch sejak 1984. Versi 5.5.1 paling luas dipakai, versi 7.0 terbit 2021.
- Kebanyakan aplikasi dan situs silsilah bisa impor dan ekspor GEDCOM: MyHeritage (menu Import GEDCOM), Ancestry (upload tree dari file GEDCOM), FamilySearch, Gramps (gratis, open source).
- Di Bejelujor: menu ⋯ berisi Galeri foto, Impor GEDCOM, Jadikan online, Gandakan, Export GEDCOM, Hapus. Export: sheet "Ekspor dan privasi" (default aman: orang yang masih hidup tidak ikut diekspor, bisa dipilih ikut), lalu "Pilih format ekspor": GEDCOM 5.5.1, GEDCOM 7.0, GEDCOM X (.json). Impor: GEDCOM 5.5.1 dan 7.0 (file `.ged` UTF-8, maks 2.000 orang), orang dengan nama dan tanggal lahir sama digabung.

**Sudut cerita:**
- A. **Silsilah di kepala nenek (dipilih):** kecemasan yang akrab, dijawab langkah demi langkah dari rekaman.
- B. Mudik dan arisan keluarga: "kamu anaknya siapa?" dijawab pohon di HP (cocok untuk episode lanjutan atau konten Lebaran).
- C. Pindah aplikasi tanpa takut: GEDCOM sebagai "paspor" silsilah (dipakai sebagai babak INAMA).

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ENGGAR:` = lawan bicara dominan (anak muda berbaju Melayu; busurnya: cemas silsilahnya cuma di kepala nenek, senang sepupunya bisa ikut mengisi, lalu menantang penonton di komentar). Murid lain menyela sekali: `BAIM:` (HP kecemplung sumur), `RINO:` (pindah aplikasi), `NAPI:` (kakek buyut go internasional). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

ENGGAR: Ketua, silsilah keluargaku cuma ada di kepala nenek!
Wah, kepala nenek nggak bisa di-backup.

Muridku sekalian, makanya ada Bejelujor.
Artinya menelusuri asal usul, catatan silsilah keluarga.
Buka Eksplorasi, ketuk Bejelujor, lalu Silsilah baru.

Langsung ditanya: simpan di mana?
Mode Lokal, cuma di HP-mu.
Mode Cloud, bisa dibuka di HP lain.
BAIM: Kalau HP-ku kecemplung sumur, Ketua?
Pakai Cloud, tetap aman!

Tambah keluarga? Tahan kartu, pilih istri, anak, ayah, atau ibu.
Atau ketuk kartu, lalu tombol tambah.

ENGGAR: Sepupuku di Pontianak mau ikut ngisi, Ketua!
Bisa! Di Mode Cloud, undang lewat username atau tautan.
Editor bisa ubah, Pembaca cuma lihat.
Satu silsilah, digarap ramai-ramai.
BETUL APA BETUL?
PENONTON: BETULLL!

RINO: Kalau pindah aplikasi, datanya hilang dong?
INAMA SYUDUDU!
PENONTON: Ooooh!
Export aja ke GEDCOM.
GEDCOM itu format standar silsilah sedunia.
Bisa dibuka di MyHeritage, Ancestry, sampai Gramps.
File GEDCOM lama? Tinggal impor.
NAPI: Kakek buyutku go internasional!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ayo, catat silsilahmu!
ENGGAR: Lebih hafal keluarga ayah atau ibu? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate **per baris** seperti 15 (satu klip per baris, nama file menyimpan tag + huruf awal, dirakit `compose_clips.py`). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Enggar** = suara baru dan paling sering bicara di episode ini (anak muda kalem, sopan, sedikit cemas lalu lega), **Rino** dan **Napi** = suara yang dipakai di 15, **Baim** = suara di 14 dan 15. Suara Enggar dan Rino wajib dipilih Tuan dulu dan dicatat di tabel "Suara karakter" `skill/karakter.md`. Label tidak memilih suara: cek dropdown setiap baris. Presenter menggebu; bagian GEDCOM sedikit lebih tenang sebagai kontras. **Satu klip satu baris**, termasuk `BETUL APA BETUL?` (di 15 baris ini ikut di ujung klip lain). Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik), setelah INAMA dan KEPROK cukup baris kosong. Ucapan merek: "MyHeritage" (mai-heritej), "Ancestry" (en-ses-tri), "Gramps" (gremps), "GEDCOM" (jed-kom).

```
Enggar: [worried] Ketua, silsilah keluargaku cuma ada di kepala NENEK!
Mamaguf: [chuckles] Wah, kepala nenek nggak bisa di-backup.

Mamaguf: [warmly] Muridku sekalian, makanya ada Bejelujor.
Mamaguf: [proud] Artinya menelusuri asal usul, catatan silsilah keluarga.
Mamaguf: [cheerful] Buka Eksplorasi, ketuk Bejelujor, lalu Silsilah baru.

Mamaguf: [curious] Langsung ditanya: simpan di MANA?
Mamaguf: [confident] Mode Lokal, cuma di HP-mu.
Mamaguf: [excited] Mode Cloud, bisa dibuka di HP lain.
Baim: [nervous] Kalau HP-ku kecemplung sumur, Ketua?
Mamaguf: [laughs] Pakai Cloud, tetap AMAN!

Mamaguf: [curious] Tambah keluarga? [confident] Tahan kartu, pilih istri, anak, ayah, atau ibu.
Mamaguf: [cheerful] Atau ketuk kartu, lalu tombol tambah.

Enggar: [hopeful] Sepupuku di Pontianak mau ikut ngisi, Ketua!
Mamaguf: [excited] Bisa! Di Mode Cloud, undang lewat username atau tautan.
Mamaguf: [warmly] Editor bisa ubah, Pembaca cuma lihat.
Mamaguf: [playfully] Satu silsilah, digarap RAMAI-RAMAI.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Rino: [worried] Kalau pindah aplikasi, datanya hilang dong?
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [confident] Export aja ke GEDCOM.
Mamaguf: [calm] GEDCOM itu format standar silsilah SEDUNIA.
Mamaguf: [proud] Bisa dibuka di MyHeritage, Ancestry, sampai Gramps.
Mamaguf: [cheerful] File GEDCOM lama? Tinggal impor.
Napi: [excited] Kakek buyutku go INTERNASIONAL!

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Ayo, catat silsilahmu!
Enggar: [playfully] Lebih hafal keluarga ayah atau ibu? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `crowd_ooh` setelah INAMA SYUDUDU.
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Enggar**, **Mamaguf (Gufron, suara penjelas)**, **Baim**, **Rino**, **Napi**.

1. **Enggar**

```
Ketua, silsilah keluargaku cuma ada di kepala NENEK!
```

2. **Mamaguf (Gufron, suara penjelas)**

```
Wah, kepala nenek nggak bisa di-backup.

Muridku sekalian, makanya ada Bejelujor.
Artinya menelusuri asal usul, catatan silsilah keluarga.
Buka Eksplorasi, ketuk Bejelujor, lalu Silsilah baru.

Langsung ditanya: simpan di MANA?
Mode Lokal, cuma di HP-mu.
Mode Cloud, bisa dibuka di HP lain.
```

3. **Baim**

```
Kalau HP-ku kecemplung sumur, Ketua?
```

4. **Mamaguf (Gufron, suara penjelas)**

```
Pakai Cloud, tetap AMAN!

Tambah keluarga? Tahan kartu, pilih istri, anak, ayah, atau ibu.
Atau ketuk kartu, lalu tombol tambah.
```

5. **Enggar**

```
Sepupuku di Pontianak mau ikut ngisi, Ketua!
```

6. **Mamaguf (Gufron, suara penjelas)**

```
Bisa! Di Mode Cloud, undang lewat username atau tautan.
Editor bisa ubah, Pembaca cuma lihat.
Satu silsilah, digarap RAMAI-RAMAI.
BETUL APA BETUL? ...
```

7. **Rino**

```
Kalau pindah aplikasi, datanya hilang dong?
```

8. **Mamaguf (Gufron, suara penjelas)**

```
INAMA SYUDUDU!

Export aja ke GEDCOM.
GEDCOM itu format standar silsilah SEDUNIA.
Bisa dibuka di MyHeritage, Ancestry, sampai Gramps.
File GEDCOM lama? Tinggal impor.
```

9. **Napi**

```
Kakek buyutku go INTERNASIONAL!
```

10. **Mamaguf (Gufron, suara penjelas)**

```
KEPROK ATUH!

Ayo, catat silsilahmu!
```

11. **Enggar**

```
Lebih hafal keluarga ayah atau ibu? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 15, "Pelajaran 14 dan 15", dan **"Audit motion designer sosmed"** (SKILL.md) berlaku: anti-diam (frame 0 bergerak, daftar ketukan untuk adegan lebih dari 4 dtk), transisi bervariasi tanpa jenis sama berturut-turut, jari telunjuk bukan lingkaran, penonton = kepala karakter kita, penanda lewat `ui()`/`tap_at()` dan lolos `frames --marks`, ikon vektor, `SFX_MAX_PM=38`, tata letak di bawah y 840 berpusat di x 472. Komposisi: satu hero per adegan minimal sekitar 560 px atau isi zona 30 persen, teks gambar sendiri minimal 28 px, teks UI rekaman minimal 36 px (digambar ulang kalau sumbernya terlalu kecil). Gufron presenter sepanjang video; **Enggar tokoh paling dominan** (lawan bicara di `DUO`: hook, sepupu, pertanyaan komentar). Murid penyela (Baim, Rino, Napi) masuk sekali sebagai bust kiri dengan gelembung bernama.

Rekaman: `input/bejelujor.mp4` (109 dtk, 384x848, 120 fps). Waktu di kolom Visual = detik rekaman (`vid@T`), dipetakan dengan `vidmap.py`; ketukan dari `vid_map.json`, diverifikasi `frames --marks`. Karena lebar sumbernya hanya 384 px, setiap beat `L6` menggambar ulang elemen UI yang disebut (ubin, sheet mode, daftar relasi, tombol tambah, menu ⋯) tajam di atas rekaman dengan teks ARB persis; rekaman tetap terlihat sebagai konteks.

Kode tata letak dan warna: lihat SKILL "Audit motion designer sosmed" C dan D (`L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`).

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | ENGGAR: silsilah cuma di kepala nenek! Wah, kepala nenek nggak bisa di-backup | `L1` poster | `maroon` | Frame 0 bergerak: gelembung pikiran nenek kartun (siluet generik, bukan wajah nyata) selebar sekitar 620 px berisi pohon keluarga yang goyah, kartu-kartu nama berjatuhan keluar; teks hook kinetik per kata "CUMA DI KEPALA NENEK?" 84 px, "NENEK" kuning; Enggar `shock` menangkapi kartu, tanpa gelembung (caption tampil lewat `CAP_KEEP`); pada "nggak bisa di-backup" muncul jendela kecil generik "Backup" di samping kepala nenek dengan bilah progres yang macet lalu tanda silang, Gufron `laugh` kecil (tenang, bukan panik) | - | `scratch` |
| 2 | Muridku sekalian, makanya ada Bejelujor; artinya menelusuri asal usul, catatan silsilah keluarga | `L3` kinetik (`--sparse`) | `plum` | Pada "makanya" kartu-kartu nama yang berjatuhan tersedot masuk ke satu kartu; kata "BEJELUJOR" 130 px jatuh huruf demi huruf (`kinetic()`), di bawahnya arti "menelusuri asal usul" 44 px; jejak kaki kecil menelusuri garis pohon dari daun ke akar; chip "catatan silsilah keluarga" | `match` (kartu nama dari beat 1 tersedot jadi kartu kata) | `pop`, `tick` |
| 3 | Buka Eksplorasi, ketuk Bejelujor, Silsilah baru | `L6` UI zoom, `PIP` | `navy` | Rekaman `vid@7` sampai `vid@9.5`, kamera zoom 2x ke grid Eksplorasi: ubin "Bejelujor" digambar ulang tajam lalu diketuk (`tap_at('vid@8','Bejelujor')`); hub Bejelujor, zoom ke tombol "Silsilah baru" | `sweep` | ketukan |
| 4 | Langsung ditanya: simpan di mana? Mode Lokal, cuma di HP-mu. Mode Cloud, bisa dibuka di HP lain | `L4` split, `PIP` | `navy` | Jembatan dari beat 3: jari baru mengetuk "Silsilah baru", sheet asli "Simpan silsilah di mana?" naik dari bawah (`vnav` `sheet`, rekaman `vid@11`) tepat di "Langsung ditanya", judul sheet digambar ulang besar; lalu sheet terbelah jadi dua panel berdampingan (teks ARB, digambar ulang): kiri "Mode Lokal" + HP bergembok, kanan "Mode Cloud" + awan dengan dua HP tersambung; panel yang sedang disebut maju, yang lain meredup 30 persen; chip kecil "Cloud perlu login" | `stack` | `tick` x2 |
| 5 | BAIM: HP kecemplung sumur? Pakai Cloud, tetap aman! | `L1` | `teal` | Baim masuk menunjuk; HP kartun selebar sekitar 300 px jatuh ke sumur (`boing` + percikan air), dari awan turun HP baru dan pohon keluarga muncul utuh lagi di layarnya; REACT `laugh` | `whip` | `boing`, `success` |
| 6 | (jembatan, tanpa kalimat) | `L6`, `PIP` | `navy` | Rekaman `vid@17` sampai `vid@29` dipercepat 2x: form "Silsilah baru" diisi (nama silsilah, orang pertama, Laki-laki, "Buat"), lalu kanvas `vid@30` dengan satu kartu | `match` (HP baru dari beat 5 jadi ponsel rekaman) | ketukan |
| 7 | Tambah keluarga? Tahan kartu, pilih istri, anak, ayah, atau ibu | `L6` UI zoom, `PIP` | `navy` | Zoom 2,5x ke kartu `vid@33`: jari menahan kartu (cincin tahan mengisi 0,5 dtk, bukan ketukan biasa), daftar relasi digambar ulang tajam selebar sekitar 560 px ("Istri", "Anak laki-laki", "Ayah", "Ibu" tersorot mengikuti kata yang diucapkan), lalu kartu pasangan tersambung; label "tahan" | `cut` | `tap` panjang, `pop` |
| 8 | Atau ketuk kartu, lalu tombol tambah | `L2` layar penuh, `PIP` | `teal` | Pohon digambar ulang mengisi y 300 sampai 1130: jari mengetuk kartu (garis putus-putus), dok aksi muncul, jari mengetuk tombol tambah (posisi dari `locate.py grid` rekaman `vid@41`), anak "beno" muncul; kartu berikutnya (anak kedua, ayah, menantu, dari `vid@75` sampai `vid@95`) tumbuh satu per satu jadi 6 kartu; penghitung "6 orang" | `glitch` | `tick` per kartu baru |
| 9 | ENGGAR: sepupu di Pontianak mau ikut ngisi! Bisa, di Mode Cloud, undang lewat username atau tautan | `L1` | `plum` | Duo Enggar `sparkle`; peta mini Kalimantan Barat vektor selebar sekitar 560 px dengan titik Sambas dan Pontianak tersambung garis awan; lalu kartu "Undang keluarga" **digambar ulang tajam** dengan teks ARB persis ("Undang lewat username", "Atau bagikan tautan") karena belum ada di rekaman (lihat catatan) | `zoom` | `blip`, `whoosh` |
| 10 | Editor bisa ubah, Pembaca cuma lihat. Satu silsilah, digarap ramai-ramai | `L4` split | `teal` | Dua kartu peran berdampingan (masing-masing sekitar 330 px, teks 32 px): "Editor" (ikon pensil, "Dapat melihat dan mengubah data.") dan "Pembaca" (ikon mata, "Hanya dapat melihat data."); lalu pohon yang sama dikerubungi kepala karakter kita (Baim, Santri, Napi, Rino) yang masing-masing menempelkan satu kartu baru | `sweep` | `pop` beruntun |
| 11 | BETUL APA BETUL? + BETULLL! | `L3` | `navy` | `bigchip` + `crowd()` | `cut` | `crowd_betul` |
| 12 | RINO: pindah aplikasi, datanya hilang? INAMA SYUDUDU! Export aja ke GEDCOM | `L5` close-up lalu `L6` | `maroon` | Close-up Rino `confused` (1,0 dtk) dengan pohon dikurung gembok "satu aplikasi" di belakangnya; `HOLD` singkat, INAMA: gembok pecah; lalu menu ⋯ dari `vid@99` digambar ulang tajam, `ui()` menyorot "Export GEDCOM"; chip "orang yang masih hidup tidak ikut, kecuali kamu pilih" (sheet "Ekspor dan privasi") | `whip` | `riser`, `impact`, `crowd_ooh` |
| 13 | GEDCOM = format standar silsilah sedunia; MyHeritage, Ancestry, Gramps; punya file lama, impor | `L2` layar penuh | `plum` | File `.ged` vektor besar (dokumen dengan pohon kecil, sekitar 300 px) + "GEDCOM = Genealogical Data Communication" + "sejak 1984", lalu file itu terbang ke tiga kartu aplikasi (pusat x 200, 472, 745; nama ditulis teks di kartu generik, **tanpa logo resmi**); sebaliknya file lama masuk ke HP lewat "Impor GEDCOM"; chip "GEDCOM 5.5.1 dan 7.0" | `match` (baris "Export GEDCOM" dari beat 12 berubah jadi ikon file) | `whoosh` x3, `success` |
| 14 | NAPI: kakek buyutku go internasional! | `L5` close-up | `plum` | Close-up Napi tertawa; di sampingnya kartu kakek buyut kartun memakai kacamata hitam dan topi, naik pesawat kertas berputar mengelilingi bola dunia vektor; REACT `laugh` | `zoom` | `boing`, `whoosh` |
| 15 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 16 | CTA: catat silsilahmu di Bejelujor; ENGGAR: lebih hafal keluarga ayah atau ibu? | `L1` | `sun` | Kartu CTA: ponsel dengan pohon 6 kartu dari rekaman (`vid@95`) + jalur "Eksplorasi > Bejelujor"; dua kartu adu "Keluarga ayah" vs "Keluarga ibu" bergoyang seperti polling, Enggar menunjuk penonton, chip komentar; frame terakhir = gelembung pikiran nenek seperti frame 0 (loop) | `iris` | `swell` |

Transisi berurutan: match, sweep, stack, whip, match, cut, glitch, zoom, sweep, cut, whip, match, zoom, cut, iris. Tidak ada jenis sama berturut-turut; `iris` hanya di CTA; tiga `match` dibawa objek (kartu nama, HP baru, baris Export GEDCOM). BETUL APA BETUL (beat 11) dan KEPROK ATUH (beat 15) terpisah tiga beat berisi 7 kalimat (sekitar 15 detik), sesuai aturan jarak.

**Cek audit komposisi rencana:** `L1` di 4 dari 16 beat (maks separuh), tidak ada kode lebih dari 2 kali berturut-turut; latar 5 keluarga (navy 5, teal 3, plum 4, maroon 2, sun 2; terbanyak 31 persen); `PIP` di 5 beat rekaman sehingga presenter tidak mengalahkan isi; close-up di 2 lelucon (beat 12 dan 14); beat 2 dan kinetik lain didaftarkan `--sparse`. Setelah adegan ditulis, buktikan dengan `comp_audit.py stills`.

**Momen lucu (minimal 3, tersebar):** "kepala nenek nggak bisa di-backup" (hook), HP kecemplung sumur (beat 5), "digarap ramai-ramai" dengan kerumunan murid menempel kartu (beat 10), kakek buyut go internasional (beat 14), penutup adu pilihan ayah atau ibu.

**Bahan:**
1. `input/bejelujor.mp4` (dari Tuan, 2026-12-22): rekaman 109 dtk. Isi per detik: 0 sampai 2 layar utama iPhone dan membuka SambasKu, 3 sampai 4 splash, 5 sampai 6 Beranda, 7 sampai 8 Eksplorasi (ubin Bejelujor), 9 sampai 10 hub Bejelujor, 11 sampai 16 sheet "Simpan silsilah di mana?", 17 sampai 29 form "Silsilah baru", 30 sampai 33 kanvas satu kartu, 34 sampai 38 tahan kartu dan tambah Istri, 39 sampai 42 kartu terpilih + dok aksi, 43 sampai 54 detail orang (tanggal lahir 15 Agu 1991, umur 35 tahun), 57 sampai 62 tombol tambah dan anak pertama, 63 sampai 95 anak kedua, ayah, menantu, 99 sampai 107 menu ⋯ (Galeri foto, Impor GEDCOM, Jadikan online, Gandakan, Export GEDCOM, Hapus), 108 layar memudar.
2. Belum ada (lihat catatan): rekaman atau screenshot halaman "Anggota silsilah", sheet "Ekspor dan privasi" dan "Pilih format ekspor", serta hasil impor.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Bejelujor = aplikasi silsilah keluarga di SambasKu, kategori Eksplorasi "Catat silsilah keluarga di perangkatmu" | rekaman Tuan `vid@7` sampai `vid@9`; ARB `exploreCategoryBejelujor`, `exploreCategoryBejelujorSubtitle` |
| *bejelujor* = menelusuri asal usul | data kosakata `csv/002-misterpangalayo` ("Bejelujor, Menelusuri asal usul") |
| Akses: Eksplorasi > Bejelujor > Silsilah baru | rekaman Tuan `vid@7` sampai `vid@11` |
| Mode Lokal "Hanya tersimpan di perangkat ini."; Mode Cloud "Bisa dibuka dan diubah dari akun ini di HP lain." | rekaman `vid@11`; ARB `bejelujorStorageModeLocalDesc`, `bejelujorStorageModeOnlineDesc` |
| Cloud perlu login; silsilah online dipulihkan di perangkat baru | ARB `bejelujorStorageModeLoginRequired`, `bejelujorHubRehydratedCount`; `application/bejelujor_rehydrate_remote.dart` |
| Kolaborasi hanya Mode Cloud; undang lewat username atau tautan; peran Editor (lihat dan ubah) dan Pembaca (hanya lihat) | ARB `bejelujorMembersOfflineOnly`, `bejelujorMembersInviteByUsername`, `bejelujorMembersInviteLinkSection`, `bejelujorMembersInviteEditorHint`, `bejelujorMembersInviteViewerHint` |
| Tahan kartu = tambah kerabat; ketuk kartu lalu tombol tambah ("Tambah relasi") | rekaman `vid@34` dan `vid@57`; `bejelujor_pedigree_node_card.dart` (`onLongPress`), `bejelujor_pedigree_selection_dock.dart` (`onAddRelation`); ARB `bejelujorCanvasLongPressHint`, `bejelujorAddRelation` |
| Pilihan relasi: Istri/Suami, Anak laki-laki, Anak perempuan, Saudara laki-laki, Saudara perempuan, Ayah, Ibu | rekaman `vid@34`; ARB `bejelujorRelation*` |
| Menu ⋯: Impor GEDCOM, Export GEDCOM (juga Galeri foto, Jadikan online, Gandakan, Hapus) | rekaman `vid@99` |
| Export: default orang yang masih hidup tidak ikut; format GEDCOM 5.5.1, 7.0, GEDCOM X | ARB `bejelujorExportLivingHint`; `bejelujor_transfer_format_sheet.dart` |
| Impor: GEDCOM 5.5.1 dan 7.0, file `.ged` UTF-8, maks 2.000 orang, nama + tanggal lahir sama digabung | ARB `bejelujorTransferFormatImportNote`, `bejelujorImportReadFailed`, `bejelujorImportTooLarge`, `bejelujorImportMerged` |
| GEDCOM = Genealogical Data Communication, format file terbuka dan standar de facto data silsilah, dibuat FamilySearch, sejak 1984; 5.5.1 paling luas dipakai, 7.0 terbit 2021 | [Wikipedia: GEDCOM](https://en.wikipedia.org/wiki/GEDCOM) (dicek 2026-12-22) |
| MyHeritage bisa impor GEDCOM (Family Tree > Import GEDCOM) | [MyHeritage Help Center](https://www.myheritage.com/help/en/articles/12852096-how-do-i-upload-import-a-gedcom-file-to-my-family-site-on-myheritage) |
| Ancestry bisa membuat tree dari file GEDCOM dan mengekspornya | [Ancestry Support: Uploading and Downloading Trees](https://help-redir.ancestry.com/hc/en-ca/articles/53933352542867-Uploading-and-Downloading-Trees) |
| Gramps (gratis, open source) impor dan ekspor GEDCOM | [Wikipedia: Gramps](https://en.wikipedia.org/wiki/Gramps_(software)) |
| FamilySearch menerima unggahan GEDCOM | [FamilySearch: How do I upload my GEDCOM file?](https://www.familysearch.org/help/helpcenter/article/how-do-i-upload-my-gedcom-file) |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Lawan bicara Enggar:** dipilih karena baju Melayu dan songketnya cocok dengan tema silsilah dan adat, dan Enggar belum pernah bersuara. Kalau Tuan mau Rino dominan lagi (seperti 15) atau Ibnul, tiga baris `ENGGAR:` tinggal diganti labelnya.
- **Suara belum dipilih:** Enggar dan Rino belum ada di tabel "Suara karakter" (Rino dipakai di 15 tapi belum dicatat). Pilihkan dan catat sebelum generate, supaya klip berikutnya konsisten.
- **Rekaman kolaborasi belum ada:** rekaman Tuan memakai silsilah lokal, jadi menu "Anggota silsilah" tidak muncul. Beat 9 dan 10 sementara digambar ulang tajam dengan teks ARB persis. Kalau sempat, kirim rekaman atau screenshot: silsilah Mode Cloud > ⋯ > Anggota silsilah (Undang keluarga, pilihan Editor/Pembaca, Atau bagikan tautan), plus layar "Undangan silsilah" di HP kedua.
- **Rekaman ekspor dan impor:** sheet "Ekspor dan privasi", "Pilih format ekspor", dan ringkasan hasil impor juga belum terekam. Kalau ada, beat 12 dan 13 bisa memakai layar asli, bukan gambar ulang.
- **Resolusi rekaman:** 384x848 (kecil). Audit motion meminta teks UI minimal 36 px di kanvas, jadi beat `L6` butuh zoom 2 sampai 3 kali, dan sumber 384 px jadi lembek. Rekam ulang dengan lebar 1080 px akan paling bagus; kalau tidak, ubin Bejelujor, sheet Mode Lokal/Cloud, daftar relasi, tombol tambah, dan menu ⋯ digambar ulang tajam di atas rekaman (sudah masuk rencana).
- **Data contoh di rekaman:** nama "bono", "bini", "beno", "bone", "cono", "cinta" adalah data uji, aman ditampilkan. Silsilah "fulan" (Mode Cloud, 19 orang) di hub ikut terlihat sekilas; kalau itu silsilah keluarga asli, kartu itu kuburamkan.
- **Nama aplikasi lain:** MyHeritage, Ancestry, dan Gramps disebut sebagai contoh yang terbukti bisa membuka GEDCOM (sumber di tabel Fakta). Di layar hanya nama dalam kartu generik, tanpa logo resmi.
- **Privasi ekspor:** "orang yang masih hidup tidak ikut, kecuali dipilih" ditampilkan sebagai chip, tidak diucapkan, supaya hemat kata. Kalau Tuan ingin ini ditekankan, bisa jadi satu kalimat pengganti "File GEDCOM lama? Tinggal impor."
- **Fitur lain yang tidak dibahas** (bisa jadi episode lanjutan): Bagikan Publik (tautan publik dengan orang hidup disamarkan), diagram kipas, buku keturunan PDF, gabung orang dobel, riwayat perubahan, galeri foto.
- **Panjang:** 152 kata (revisi pembuka 2026-12-22: "Bahaya!" diganti celetukan tenang, ditambah jembatan "Langsung ditanya: simpan di mana?"; tiga kalimat lain dipadatkan). Dengan klip per baris tanpa percepatan, perkiraannya 87 sampai 91 dtk termasuk jeda penonton ("Pelajaran 14 dan 15" poin 1). Kalau Tuan memilih satu take utuh, perkiraannya sekitar 80 dtk.
- **Backsound:** usul `sambas_teladan.mp3` (terakhir di 13). Silakan ganti.

## Pola yang dipakai
- Hook = kecemasan keluarga yang akrab ("cuma ada di kepala nenek"), dijawab dengan celetukan tenang ("kepala nenek nggak bisa di-backup"), bukan seruan panik; lalu "makanya ada Bejelujor" sebagai sebab-akibat dan arti kata Sambas-nya sebagai jembatan budaya.
- Jembatan ikut alur aplikasi: pilihan Mode Lokal/Cloud masuk lewat pertanyaan yang memang muncul setelah "Silsilah baru" ("Simpan silsilah di mana?"), jadi terasa seperti mengikuti layar, bukan daftar fitur. Pertanyaan Baim menyambung ke celetukan hook (cadangan).
- Tutorial singkat mengikuti rekaman nyata: akses (Eksplorasi), pilihan mode, dua cara menambah relasi (tahan kartu, tombol tambah), pohon tumbuh di layar.
- Selaan murid sebagai pertanyaan di kepala penonton: Baim (HP hilang = alasan Mode Cloud), Enggar (sepupu jauh = alasan kolaborasi), Rino (pindah aplikasi = alasan GEDCOM). Tiap fitur punya "kenapa" yang lucu.
- BETUL di bukti sosial (silsilah digarap ramai-ramai); INAMA membalik ketakutan terkunci di satu aplikasi; KEPROK sesudah GEDCOM (berjarak tiga beat).
- GEDCOM dijelaskan satu kalimat awam ("format standar silsilah sedunia") lalu dibuktikan dengan nama aplikasi yang dikenal; detail versi di layar saja.
- Akhir menyambung ke awal (loop): "lebih hafal keluarga ayah atau ibu?" mengalir ke hook "silsilah di kepala nenek".
