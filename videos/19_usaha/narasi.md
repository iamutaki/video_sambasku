---
episode: 19_usaha
judul: "Warung paling enak di kampungmu, belum tercatat?"
fitur: Usaha, direktori UMKM dan jasa lokal di Eksplorasi: daftar UMKM dan jasa lokal di Sambas, cari, filter kecamatan, detail dengan status buka dan kontak WhatsApp, Usulkan usaha (nama, kategori, No. HP, foto; boleh anonim, diperiksa admin), Ini usaha saya (klaim pengelolaan dengan bukti, diperiksa admin), Usaha saya, Tandai lokasi di peta, Tambah foto pengunjung, Usulkan perubahan, laporkan
tanggal: 2026-12-22
durasi_detik: 75.9 (v5: satu take ElevenLabs dari Tuan 2026-12-23, setelah tighten; v4 VoiceStudio 77,3)
jumlah_kata: 170
tempo_kata_per_detik: 2.24 (170 kata / 75,9 dtk, ElevenLabs satu take)
audio: videos/19_usaha/input/ElevenLabs_19_rapat.wav (asli: input/asli/ElevenLabs_19.mp3; tighten --keep 35.7 menjaga jeda BETUL 1,36 dtk). Audio VoiceStudio v4 dihapus Tuan
video: videos/19_usaha/work/SambasKu Usaha v5.mp4 (v5 captions.mp4 + cover.jpg, suara ElevenLabs; 13 adegan, 75,9 dtk). v4 = suara VoiceStudio
backsound: sambas_teladan.mp3 (bergantian: 15 kapal_belon, 16 sambas_teladan, 17 betantang_mate, 18 kapal_belon)
presenter: gufron
lawan: arman
pemeran: gufron (presenter), arman (lawan bicara dominan: sok tahu bahwa usaha kampung tak perlu didata, lalu paling semangat mengusulkan warung favoritnya; menutup dengan ajakan komentar), santri (bertanya apakah warga desa sebelah boleh ikut); tiga suara
status: video jadi v5 (suara ElevenLabs, QA PASS 2026-12-23)
---

# Warung paling enak di kampungmu, belum tercatat?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Revisi v2 setelah masukan Tuan (2026-12-22): jumlah data masih sedikit, jadi jangan dibangga-banggakan ("90 usaha" terasa lebay); sudut episode diganti jadi **ajakan warga terlibat mengisi direktori** (pola 12 dan 13). Drama episode = Arman sok tahu ("orang sekampung sudah tahu semua") dibalik dengan kenyataan yang belum tahu justru orang luar kecamatan, lalu episode menjadi undangan: usulkan usaha yang kamu tahu, klaim kalau itu usahamu, bantu tandai lokasi dan tambah foto.

## Brainstorming (bahan, tidak dibacakan)

**Kandidat episode 19 (riset 2026-12-22):**
- Fitur yang belum pernah jadi episode (prioritas mode mandiri) dipilih dari `mobile/lib/features` dan tabel episode `videos/README.md`. Kandidat: Bekesah, Tutur Adat, Usaha, Acara, Komunitas, Ensiklopedia, Pencapaian, Sorotan (hot topics), pencarian (search_hub).
- Cek data produksi lewat `curl https://api.sambasku.com/api/v1/...`: Usaha 90 item (terbanyak), Ensiklopedia 19 artikel (tile Ensiklopedia sudah disinggung di 07, hanya tradisi Ngamping), Acara 3 item (tipis dan rentan lewat), Tutur Adat 0 entri (kategori ada: Serapah, Pantan, Punji, Syair, Lainnya), Komunitas 0, Bekesah butuh login (isi tak bisa dicek, risiko privasi feed nyata).
- **Dipilih: Usaha** karena punya alur warga paling lengkap (usulkan, klaim, tandai lokasi, tambah foto, usulkan perubahan) dan menyentuh ekonomi warga. Masukan Tuan: datanya masih sedikit, jangan diflekskan; sudut = ajakan terlibat.
- **Kandidat episode berikutnya:** (a) Bekesah (feed cerita warga; butuh akun untuk screenshot dan aturan blur konten warga), (b) Tutur Adat (peribahasa dan idiom; menunggu entri terisi, sudut "masih kosong, ayo isi" sudah dua kali dipakai di 12 dan 13), (c) Ensiklopedia penuh (19 artikel sejarah dan budaya), (d) katalog produk dan harga di "Usaha saya", (e) fitur "Sorotan hari ini" (hot topics).

**Apa itu Usaha:**
- Ubin "Usaha" di tab Eksplorasi, subjudul ubin "UMKM dan jasa lokal" (ARB `usahaTitle`, `exploreCategoryUsahaSubtitle`). Judul halaman "Usaha", subjudul "UMKM dan jasa lokal di Sambas" (ARB `usahaListSubtitle`).
- Kolom pencarian "Cari usaha atau jasa" (`usahaSearchHint`), tombol "Filter" dengan sheet "Filter usaha" dan pilihan "Kecamatan" / "Semua kecamatan" / "Hapus filter" / "Terapkan" (ARB `usahaFilter*`). Chip hasil filter "Kecamatan: {name}".
- Usulan usaha: tombol "Usulkan usaha" (`usahaContributeAction`), form "Nama usaha" (wajib, `usahaFormName`), "Jenis", "Kategori", "No. HP", foto dan kontak lainnya opsional (`usaha_contribute_page.dart`: create boleh anonim, field selain nama nullable). Kosong daftar: "Punya usaha atau tahu usaha di sekitarmu? Boleh kamu usulkan." (`usahaListEmptyHint`).
- Klaim pengelolaan: tombol "Ini usaha saya" (`usahaFormClaim`), sheet "Klaim usaha ini": "Unggah bukti kepemilikan atau pengelolaan. Boleh foto toko, tangkapan layar WhatsApp, atau tangkapan layar media sosial (1 sampai 5 gambar)." (`usahaClaimSheetBody`), hint "Foto toko, SS WA, atau SS sosmed" (`usahaClaimEvidenceHint`). "Admin akan memeriksa buktimu. Hasilnya muncul di halaman klaim." (`usahaClaimSentBody`). "Setelah usaha terbit, kamu bisa klaim pengelolaan lewat detail usaha dengan bukti gambar." (`usahaFormClaimBody`).
- Halaman detail: status "Buka" / "Tutup sementara" / "Tutup permanen" (ARB `usahaOperational*`), kontak "Telepon" dan "WhatsApp" (ARB `usahaContactPhone`, `usahaContactWhatsapp`), bagian "Aksi" dengan "Lihat di peta" (`usahaActionViewOnMap`), "Tambah foto" (`usahaActionAddPhoto`), "Tandai lokasi di peta" (`usahaActionMarkOnMap`, teksnya "Usaha ini belum punya titik. Bantu tandai koordinatnya."), "Usulkan perubahan" (`usahaActionSuggestEdit`), dan "Klaim usaha ini" (`usahaClaimSheetTitle`).
- Foto pengunjung: "Lihat semua foto & unggah" (`usahaAllPhotos`), halaman "Foto usaha", kosong: "Belum ada foto dari pengunjung. Jadi yang pertama yuk." (`usahaPhotosEmpty`).
- "Usaha saya" (`usahaSayaTitle`): daftar usaha yang dikelola, bisa atur status operasional, katalog produk dengan harga opsional (`priceText`).

**Sudut cerita (satu sudut per episode):**
- A. **Ajakan warga terlibat mengisi (dipilih, masukan Tuan):** direktori masih sedikit itu justru undangan; semua cara ikut (usulkan, klaim, tandai, foto, koreksi) dirangkai jadi satu episode. Sudut lama "90 pesaing di satu aplikasi" dibuang karena data sedikit dan terasa lebay.
- B. Sudut pemetaan warga ("tandai lokasi usaha di peta"): jadi satu baris di naskah, kandidat episode sendiri kalau datanya membesar.
- C. Sudut pembeli kuliner ("lapar, cari bubur pedas?"): hanya dipakai di pertanyaan komentar.
- D. Sudut sponsor UMKM (hubungan dengan tier sponsor 14): menunggu slot sponsor terisi, jangan dijanjikan.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ARMAN:` = lawan bicara dominan (busurnya: sok tahu bahwa usaha kampung tak perlu didata, lalu paling semangat ikut mengusulkan, menutup dengan ajakan komentar). `SANTRI:` = selaan (warga desa sebelah). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

Warung paling enak di kampungmu belum ada di aplikasi, kan?
ARMAN: Yaelah, Ketua, orang sekampung sudah tahu semua!
Yang belum tahu justru orang seberang kecamatan.

Muridku sekalian, ini Usaha.
Buka Eksplorasi, ketuk ubin Usaha.
Daftar UMKM dan jasa lokal Sambas.
Jujur, isinya masih sedikit.
Makanya, episode ini butuh kamu.

ARMAN: Aku usulkan warung favoritku, boleh?
Boleh banget! Ketuk Usulkan usaha.
Isi nama, kategori, nomor HP, foto kalau ada.
Usulan kamu diperiksa admin, lalu terbit.
BETUL APA BETUL?
PENONTON: BETULLL!

Pemiliknya? Ketuk Ini usaha saya.
Unggah bukti: foto toko atau tangkapan layar WhatsApp.
Setelah masuk, usaha itu ada di Usaha saya.

ARMAN: Kalau belum ada foto, harus nunggu toko gede?
INAMA SYUDUDU!
PENONTON: Ooooh!
Usaha kecil juga boleh, tidak ada biaya.
Usaha belum bertitik? Ketuk Tandai lokasi di peta.
Sudah mampir? Tambah foto biar warga lain percaya.

Info sudah salah? Ketuk Usulkan perubahan.
SANTRI: Warga desa sebelah juga boleh bantu, Ketua?
Semua warga boleh ikut, tidak perlu jadi ahli.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ayo, isi daftar usaha Sambas bareng-bareng!
ARMAN: Warung atau jasa, mana yang belum tercatat di kampungmu? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16, 17, dan 18). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = suara sok tahu (jenaka, lalu semangat), **Santri** = polos dan sopan. Pakai suara Santri yang SAMA dengan episode 17 dan 18 serta suara Arman yang SAMA dengan 17, lalu catat keduanya di tabel "Suara karakter" `skill/karakter.md` (belum ada yang tercatat di sana). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA dan KEPROK cukup baris kosong. Ucapan: "Usaha" normal, "Yaelah" (ya-e-lah), "SambasKu" (sam-bas-ku).

```
Mamaguf: [curious] Warung paling ENAK di kampungmu belum ada di aplikasi, kan?
Arman: [smug] Yaelah, Ketua, orang sekampung sudah TAHU semua!
Mamaguf: [teasing] Yang belum tahu justru orang SEBERANG kecamatan.

Mamaguf: [warmly] Muridku sekalian, ini Usaha.
Mamaguf: [confident] Buka Eksplorasi, ketuk ubin USAHA.
Mamaguf: [cheerful] Daftar UMKM dan jasa lokal Sambas.
Mamaguf: [honest] Jujur, isinya masih SEDIKIT.
Mamaguf: [excited] Makanya, episode ini BUTUH KAMU.

Arman: [eager] Aku usulkan warung favoritku, boleh?
Mamaguf: [happy] Boleh banget! Ketuk USULKAN USAHA.
Mamaguf: [cheerful] Isi nama, kategori, nomor HP, foto KALAU ADA.
Mamaguf: [reassuring] Usulan kamu diperiksa admin, lalu TERBIT.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Mamaguf: [curious] Pemiliknya? Ketuk INI USAHA SAYA.
Mamaguf: [cheerful] Unggah bukti: foto toko atau tangkapan layar WhatsApp.
Mamaguf: [happy] Setelah masuk, usaha itu ada di USAHA SAYA.

Arman: [hesitant] Kalau belum ada foto, harus nunggu TOKO GEDE?
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [energetic] Usaha KECIL juga boleh, TIDAK ADA biaya.
Mamaguf: [playfully] Usaha belum bertitik? Ketuk TANDAI LOKASI DI PETA.
Mamaguf: [cheerful] Sudah mampir? Tambah foto biar warga lain PERCAYA.

Mamaguf: [curious] Info sudah salah? Ketuk USULKAN PERUBAHAN.
Santri: [curious] Warga desa sebelah juga boleh bantu, Ketua?
Mamaguf: [reassuring] Semua warga BOLEH IKUT, tidak perlu jadi ahli.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Ayo, isi daftar usaha Sambas BARENG-BARENG!
Arman: [playfully] Warung atau jasa, mana yang belum TERCATAT di kampungmu? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "orang sekampung sudah tahu semua!" (punchline hook, Gufron membalas).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `crowd_ooh` setelah INAMA SYUDUDU.
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (BETUL babak 3, INAMA babak 5, KEPROK babak 7).

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: `/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: **satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.

Target suara (profil VoiceStudio): **Mamaguf (Gufron, suara penjelas)** = `gufron`, **Arman** = `orang_4`, **Santri** = `orang_2`.

1. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Warung paling enak di kampungmu belum ada di aplikasi, kan?
```

2. **Arman** -> `orang_4`

```
Yaelah, Ketua, orang sekampung sudah tahu semua!
```

3. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Yang belum tahu justru orang seberang kecamatan.

Muridku sekalian, ini Usaha.
Buka Eksplorasi, ketuk ubin usaha.
Daftar UMKM dan jasa lokal Sambas.
Jujur, isinya masih sedikit.
Makanya, episode ini butuh kamu.
```

4. **Arman** -> `orang_4`

```
Aku usulkan warung favoritku, boleh?
```

5. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Boleh banget! Ketuk usulkan usaha.
Isi nama, kategori, nomor HP, foto kalau ada.
Usulan kamu diperiksa admin, lalu terbit.
Betul apa betul? ...


Pemiliknya? Ketuk ini usaha saya.
Unggah bukti: foto toko atau tangkapan layar WhatsApp.
Setelah masuk, usaha itu ada di usaha saya.
```

6. **Arman** -> `orang_4`

```
Kalau belum ada foto, harus nunggu toko gede?
```

7. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Inama syududu!

Usaha kecil juga boleh, tidak ada biaya.
Usaha belum bertitik? Ketuk tandai lokasi DI peta.
Sudah mampir? Tambah foto biar warga lain percaya.

Info sudah salah? Ketuk usulkan perubahan.
```

8. **Santri** -> `orang_2`

```
Warga desa sebelah juga boleh bantu, Ketua?
```

9. **Mamaguf (Gufron, suara penjelas)** -> `gufron`

```
Semua warga boleh ikut, tidak perlu jadi ahli.

Keprok atuh!

Ayo, isi daftar usaha Sambas bareng-bareng!
```

10. **Arman** -> `orang_4`

```
Warung atau jasa, mana yang belum tercatat di kampungmu? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 18, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Catatan untuk Tuan"); waktunya dipetakan `vidmap.py` setelah rekaman masuk. Screenshot usaha memuat nama usaha nyata (data publik katalog, bukan data pribadi): tetap dicek `privacy.py` untuk wajah orang di foto pengunjung.

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | Warung paling enak belum ada di aplikasi; ARMAN: sekampung sudah tahu! yang belum tahu orang seberang kecamatan | `L1` poster | `maroon` | Frame 0 bergerak: kartu warung kecil dengan tanda tanya besar bergoyang; `kwords` "WARUNG ENAK / BELUM TERCATAT?" (kata "BELUM" kuning); Duo Arman `point` + gelembung 6 kata | (awal) | `whoosh`, `boing`, `crowd_laugh` |
| 2 | Muridku sekalian, ini Usaha; Eksplorasi > ubin Usaha; daftar UMKM dan jasa lokal | `L6` UI zoom, `PIP` | `navy` | Rekaman: tab Eksplorasi, `tap_at` ubin "Usaha" (loupe subjudul "UMKM dan jasa lokal"), halaman daftar dengan kolom cari | `match` (kartu warung hook menyusut jadi ikon koper) | `tap` |
| 3 | Jujur, isinya masih sedikit. Makanya, episode ini butuh kamu | `L3` kinetik (tanpa judul) | `plum` | Daftar pendek (beberapa kartu) bergoyang pelan, lalu chip besar "BUTUH KAMU" memantul masuk; `--sparse` disengaja | `sweep` | `pop`, `swell` |
| 4 | ARMAN: aku usulkan warung favoritku, boleh? Boleh banget! Ketuk Usulkan usaha | `L4` split | `teal` | Kiri: Arman `open` semangat + gelembung; kanan: rekaman tombol "Usulkan usaha" dan form terbuka, `tap_at` tombolnya | `whip` | `boing`, `tap` |
| 5 | Isi nama, kategori, nomor HP, foto kalau ada; diperiksa admin, lalu terbit | `L6` UI zoom, `PIP` | `navy` | Rekaman form: jari telunjuk menyusuri field "Nama usaha", "Kategori", "No. HP", slot foto; stempel hijau "Terbit" di kartu usulan di akhir | `stack` | `pop` beruntun, `stamp` |
| 6 | BETUL APA BETUL? + BETULLL! | `L3` | `navy` | `betul()` + kerumunan; kartu usulan dari beat 5 terbang jadi latar chip BETUL | `match` (kartu usulan) | `sparkle`, `crowd_betul` |
| 7 | Pemiliknya? Ketuk Ini usaha saya; unggah bukti; usaha itu ada di Usaha saya | `L4` split | `plum` | Kiri: rekaman sheet "Klaim usaha ini" + hint "Foto toko, SS WA, atau SS sosmed"; kanan: halaman "Usaha saya" dengan satu usaha dikelola; kartu bukti (foto toko) terbang kiri ke kanan sebagai objek penyambung | `zoom` | `kaching` |
| 8 | ARMAN: harus nunggu toko gede? INAMA SYUDUDU! | `L5` close-up | `maroon` | Close-up Arman `confused` (maks 1,2 dtk), lalu `bigchip` INAMA; `match` chip "TOKO GEDE?" pecah jadi sobekan | `cut` | `riser`, `chime`, `crowd_ooh` |
| 9 | Usaha kecil juga boleh, tidak ada biaya | `L2` layar penuh (tanpa judul) | `teal` | Kartu warung kecil berdiri gagah di tengah, chip "GRATIS" raksasa memantul; `--sparse` disengaja | `zoom` | `thump`, `pop` |
| 10 | Usaha belum bertitik? Ketuk Tandai lokasi di peta | `L6` UI zoom, `PIP` | `navy` | Rekaman bagian "Aksi" detail: `tap_at` "Tandai lokasi di peta"; peta dengan pin jatuh ke titiknya (teks "Usaha ini belum punya titik. Bantu tandai koordinatnya.") | `whip` | `tap`, `pin` |
| 11 | Sudah mampir? Tambah foto biar warga lain percaya | `L6` UI zoom, `PIP` | `plum` | Rekaman "Foto usaha": `tap_at` "Tambah foto"; foto pengunjung masuk ke galeri; teks "Jadi yang pertama yuk." sebagai chip | `match` (pin dari beat 10 jadi kamera) | `shutter`, `pop` |
| 12 | Info sudah salah? Ketuk Usulkan perubahan. SANTRI: warga desa sebelah boleh? Semua warga boleh ikut | `L1` | `teal` | Rekaman `tap_at` "Usulkan perubahan" kecil di kiri, Duo Santri + gelembung kanan; chip "SEMUA WARGA" | `stack` | `tap`, `sparkle` |
| 13 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: isi daftar usaha Sambas bareng-bareng; ARMAN: warung atau jasa yang belum tercatat? | `L1` | `sun` | Ponsel dengan daftar Usaha (rekaman) + jalur "Eksplorasi > Usaha"; kartu komentar dua pilihan "Warung" (mangkuk) dan "Jasa" (kunci inggris) bergantian membesar; `loop` ke hook (kartu warung + tanda tanya) | `iris` | `swell` |

Transisi berurutan: (awal), match, sweep, whip, stack, match, zoom, cut, zoom, whip, match, stack, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (kartu warung hook jadi ikon koper, kartu usulan jadi chip BETUL, pin peta jadi kamera); `sweep` 1 dari 14. BETUL (beat 6), INAMA (beat 8), KEPROK (beat 13): BETUL dan KEPROK berjarak 7 babak, INAMA di antaranya (urutan sama seperti 17).

**Cek audit komposisi rencana:** adegan tanpa judul (3, 9) dan `L3` (3, 6, 13) memecah deret standar; `PIP` di 5 adegan rekaman (2, 5, 10, 11, dan bagian 12); presenter keluar penuh di beat 3 dan 9 (isi yang menang); latar 5 keluarga (navy 4, plum 3, teal 3, maroon 2, sun 2; terbanyak 29 persen).

**Momen lucu (minimal 3, tersebar):** Arman sok tahu "orang sekampung sudah tahu semua!" (hook), Arman paling semangat "aku usulkan warung favoritku!" (beat 4), Arman "harus nunggu toko gede?" dibalik INAMA + chip TOKO GEDE pecah (beat 8), penutup ajakan komentar (beat 14).

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Ubin "Usaha" di Eksplorasi, subjudul "UMKM dan jasa lokal"; halaman "Usaha: UMKM dan jasa lokal di Sambas" | `skill/app_facts.md` tabel Tab Eksplorasi; ARB `usahaTitle`, `usahaListSubtitle` |
| Isi daftar masih sedikit (jujur di naskah, tanpa angka) | Masukan Tuan 2026-12-22; `curl "https://api.sambasku.com/api/v1/usaha?page=N"` (2026-12-22) total 90 item untuk semua kabupaten - angka tidak dipakai di naskah |
| "Usulkan usaha": form "Nama usaha", "Jenis", "Kategori", "No. HP", foto opsional; usulan boleh anonim | ARB `usahaContributeAction`, `usahaFormName`, `usahaFormKindLabel`, `usahaFormCategory`, `usahaFormPhone`; `usaha_contribute_page.dart` komentar baris 36 "Create: boleh anonim" dan field selain `name` nullable (baris 544-556) |
| Usulan diperiksa admin, lalu terbit | ARB `usahaFormClaimBody` ("Setelah usaha terbit..."), `usahaProposalsTitle` ("Usulan usaha"); status `publish_status` di `usaha_dto.dart` |
| "Ini usaha saya": bukti foto toko / tangkapan layar WhatsApp / media sosial, 1 sampai 5 gambar, diperiksa admin, hasilnya di halaman klaim | ARB `usahaFormClaim`, `usahaClaimSheetBody`, `usahaClaimEvidenceHint`, `usahaClaimSentBody`, `usahaClaimsEmptyHint` |
| "Usaha saya" untuk usaha yang dikelola | ARB `usahaSayaTitle` |
| Usaha kecil juga boleh, tanpa biaya | grep `payment|bayar|price` di `mobile/lib/features/usaha`: satu-satunya `priceText` adalah harga produk opsional di katalog "Usaha saya" (`usaha_saya_page.dart`), bukan tagihan; tidak ada API pembayaran di `usaha_remote_datasource.dart` |
| "Tandai lokasi di peta" bila usaha belum punya titik | ARB `usahaActionMarkOnMap`, `usahaActionMarkOnMapBody` ("Usaha ini belum punya titik. Bantu tandai koordinatnya.") |
| "Tambah foto" foto pengunjung; "Jadi yang pertama yuk." | ARB `usahaActionAddPhoto`, `usahaPhotosEmpty` |
| "Usulkan perubahan" bila info salah | ARB `usahaActionSuggestEdit`, `usahaReportTitle` |
| Semua warga boleh ikut | `usahaListEmptyHint` ("Punya usaha atau tahu usaha di sekitarmu? Boleh kamu usulkan.") - usulan terbuka untuk semua pengunjung, bukan hanya pemilik |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Revisi v2 atas masukan Tuan (2026-12-22):** angka "90 usaha" dan "42 kuliner" dibuang (data sedikit, terasa lebay); sudut diganti ajakan warga terlibat mengisi (pola 12 dan 13). Napi keluar dari pemeran (cukup tiga suara), Arman tetap dominan.
- **Dibuat mandiri:** topik, sudut, pemeran dipilih sendiri sesuai izin mode mandiri (AGENTS.md); sudut v2 mengikuti masukan Tuan. Semua bisa diganti.
- **Suara:** tiga suara (Mamaguf, Arman, Santri). Pakai suara Santri yang sama dengan episode 17 dan 18 serta suara Arman yang sama dengan 17, lalu catat keduanya di tabel "Suara karakter" `skill/karakter.md` (Arman, Baim, Napi, Santri, Enggar, Rino masih belum tercatat).
- **Suara VoiceStudio (person target):** Gufron `gufron`, Arman `orang_4`, Santri `orang_2`. Generate: `/start-voicestudio episode 19` (per baris, profil sesuai karakter; peta di tabel "Suara karakter" `skill/karakter.md`).
- **Sudah rilis?** Usaha sudah tayang sejak lama di aplikasi (bukan fitur baru), jadi risiko rilis rendah; tetap cek versi terpasang menampilkan halaman yang sama sebelum unggah.
- **Layar yang harus direkam:** daftar lengkap dengan status ada di [`requirement.md`](requirement.md) (aturan Tuan, sejak 19).
- **Nama usaha nyata di layar:** data publik katalog, boleh tampil; wajah orang di foto pengunjung tetap diblur (`assets_meta.json` + `privacy.py burn`).
- **"Boleh banget!" dan "Yaelah"** gaya celetukan Arman; kalau hasil ElevenLabs terdengar kaku, ganti "Boleh banget!" jadi "Boleh!" dan "Yaelah" jadi "Aduh".
- **Backsound:** `sambas_teladan.mp3` (giliran; 18 memakai kapal_belon).
- **Lawan dominan Arman:** arketipe sok tahu cocok dengan pembalik drama episode; kalau Tuan mau tokoh lain, label `ARMAN:` tinggal diganti.

## Pola yang dipakai
- Hook = pertanyaan penasaran yang menyentil ("warung paling enak di kampungmu belum tercatat"), dibantah sok tahu Arman ("orang sekampung sudah tahu") lalu dibalik ("yang belum tahu orang seberang kecamatan"); jawaban hook (daftar bisa diisi penonton sendiri) dibuka di babak "butuh kamu".
- Kejujuran data sebagai kekuatan: "isinya masih sedikit" diakui di depan, lalu diputar jadi undangan (masukan Tuan 2026-12-22: data sedikit jangan dibangga-banggakan, sudutnya ajakan keterlibatan).
- Keberatan "harus nunggu toko gede" dari mulut murid, dibalik INAMA + visual chip TOKO GEDE pecah (penyangkalan); BETUL diletakkan di klaim "usulan diperiksa admin lalu terbit", dua babak sebelum INAMA.
- Penutup pertanyaan komentar juga ajakan terlibat: "warung atau jasa yang belum tercatat di kampungmu?" - jawabannya langsung jadi bahan usulan berikutnya (loop ke hook dan ke fitur).

## Retro produksi (2026-12-23, setelah QA PASS v4)
| Item | Tindakan | File |
|---|---|---|
| Render penuh crash `ValueError: height and width must be > 0` di 3 frame 76,53-76,60 dtk: loop-back CTA memanggil `hook_draw` dengan p≈0 hingga kartu keriset 0x0 | Guard `if p<0.02: return` di `hook_draw`; aturan baru pelajaran poin 31 (loop-back draw wajib guard p kecil) | `work/scripts/render_video.py`, `skill/pelajaran.md` |
| Helper lokal `picbox` ditulis ulang padahal engine sudah punya `hlpic` (15 hlpic + 20 picbox) | Pakai `hlpic(...,src=V2.src('detail2'))`, def lokal dihapus; perluasan poin 18 (grep engine dulu sebelum helper lokal) | `work/scripts/render_video.py`, `skill/pelajaran.md` |
| Sapuan marks: 4 rentang S4 (27,50-30,80) mark keluar layar ponsel saat kamera bergerak; field form lebar penuh 553 px tidak muat di zoom 1,35 | KS4 ditata ulang (top 236, zoom 1,05 untuk No. HP; V_F2 zoom 1,05); jendela mark dipotong di batas gerak kamera. Ditangkap alat (poin 30) | `work/scripts/render_video.py` |
| UNSAFE loupe 14,25-15,25: kotak x1 884 melewati BTN_RIGHT 880 di zona y>=840 | `maxw` 660 -> 640 (x1 860); ditangkap `frames --guides` | `work/scripts/render_video.py` |
| QA still run >1,5 dtk: S1 10-12 dtk (ponsel diam) dan S6 39-41 dtk (panel klaim diam) | Ring ubin Usaha mulai saat "Buka Eksplorasi"; kartu bukti meluncur 3,4 dtk; `hlpic` kedua 39,0-40,4; ditangkap `qa.py` | `work/scripts/render_video.py` |
| WARN near-still 11,7 % video tanpa caption (dengan caption 3,9 % PASS) | Dibiarkan: layar screenshot statis, versi unggah ber-caption | `work/scripts/render_video.py` (komentar S4) |
| Pola berhasil: layar tanpa rekaman digambar dari teks ARB (klaim, "Usaha saya", "Foto usaha", peta) + `comp_map`/`CAMK` flat 5-tuple/`kec_pin` untuk "Tandai lokasi" | Layak dipakai episode berikutnya; dicatat di requirement.md | `requirement.md`, `work/scripts/render_video.py` |

## Retro produksi v5 (2026-12-23, suara ElevenLabs, setelah QA PASS)
v5 = adegan v4 yang sama, suara diganti take ElevenLabs satu take dari Tuan (`input/asli/`). Audio VoiceStudio v4 dihapus Tuan.

| Item | Tindakan | File |
|---|---|---|
| `tighten.py` memangkas jeda sesudah "BETUL APA BETUL?" (1,36 dtk jadi 0,55) karena ambang jeda sengaja 1,5 dtk; kerumunan butuh min 1,2 dtk | Diulang dengan `--keep 35.7`; default `--keep-over` engine diturunkan ke 1,2 dtk | `engine/tighten.py`, `skill/retensi.md` |
| Semua waktu mutlak v4 (CUES, REACT, DUO, MUSIC_DIP, PUNCH, literal adegan, targets) ikut timeline VoiceStudio | Dipetakan linear per baris dari `speakers.json` lama ke baru; cara kerjanya jadi pelajaran poin 32 | `work/scripts/render_video.py`, `skill/pelajaran.md` |
| `wt(kata, after)` gagal di "tulis" (hasil pemetaan jatuh sesudah katanya): argumen kedua = "sesudah", bukan "terdekat" | `after` disetel 0,3 dtk sebelum kata; dicatat di poin 32 | `work/scripts/render_video.py`, `skill/pelajaran.md` |
| `MARK!` 18,0 dtk: kotak kolom cari S1 (sampai `ts+11`) masih tampil saat transisi ke S2 | Selesai di `BND[2]-0,25`; ditangkap `frames --marks` | `work/scripts/render_video.py` |
| `CAPTION` 49,5-49,7 dtk: kartu "usaha kecil" S8 naik 80 px dari bawah melewati pita caption | Kartu dinaikkan ke y 720 (bawah 1050); ditangkap `frames --guides` | `work/scripts/render_video.py` |
| `comp_audit` mp4: zona konten kosong 46,9-47,4 dtk (close-up Arman selesai sebelum stiker "toko gede?") | Stiker masuk di kata "harus"; render ulang S7; ditangkap `comp_audit.py` | `work/scripts/render_video.py` |
| WARN tersisa: isi < 20 persen di S4 (form gelap) dan S7 (close-up sengaja lapang), near-still 10,7 persen tanpa caption (versi caption 5,3 persen PASS) | Dibiarkan, sama seperti v4 | - |
| Pola berhasil: adegan lama dipakai utuh untuk take suara baru, cukup pemetaan waktu per baris + audit biasa | Pelajaran poin 32 | `skill/pelajaran.md` |
