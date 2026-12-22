---
episode: 19_usaha
judul: "Pesaing usahamu sudah pindah ke HP?"
fitur: Usaha, direktori UMKM dan jasa lokal di Eksplorasi: daftar 90 usaha dengan foto, kategori (Kuliner, Transportasi dan Angkutan, Toko dan Kelontong, Jasa, Pertanian), cari, filter kecamatan, detail dengan kontak WhatsApp dan status buka, Lihat di peta, Usulkan usaha (nama, kategori, No. HP, foto), Ini usaha saya (klaim pengelolaan dengan bukti, diperiksa admin), Usaha saya, Usulkan perubahan, laporkan
tanggal: 2026-12-22
durasi_detik: (belum, perkiraan 82 sampai 85 dengan satu take utuh)
jumlah_kata: 164
tempo_kata_per_detik: 2.0 (perkiraan satu take utuh, acuan 17 dan 18)
audio: (belum)
video: (belum)
backsound: sambas_teladan.mp3 (bergantian: 15 kapal_belon, 16 sambas_teladan, 17 betantang_mate, 18 kapal_belon)
presenter: gufron
lawan: arman
pemeran: gufron (presenter), arman (lawan bicara dominan: pedagang sok tahu yang panik karena pesaing, mengira harus bayar iklan, menutup dengan adu pilihan jajan), napi (bertanya jajanan di Semparuk), santri (bertanya kalau info usaha salah); empat suara
status: draf
---

# Pesaing usahamu sudah pindah ke HP?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Episode 19 adalah episode non-permainan pertama sejak 13: fitur Usaha dipilih dari riset data (lihat Brainstorming "Kandidat episode 19") karena terkaya konten nyata dan belum pernah jadi episode. Drama episode = kepanikan sok tahu Arman ("pesaing jualanmu ada di satu aplikasi"), dijawab dengan fakta bahwa daftar itu justru promo gratis untuk pemilik usaha: bisa dicari warga, difilter per kecamatan, dikontak lewat WhatsApp, dan usahanya sendiri bisa diusulkan lalu diklaim.

## Brainstorming (bahan, tidak dibacakan)

**Kandidat episode 19 (riset 2026-12-22):**
- Fitur yang belum pernah jadi episode (prioritas mode mandiri) dipilih dari `mobile/lib/features` dan tabel episode `videos/README.md`. Kandidat: Bekesah, Tutur Adat, Usaha, Acara, Komunitas, Ensiklopedia, Pencapaian, Sorotan (hot topics), pencarian (search_hub).
- Cek data produksi lewat `curl https://api.sambasku.com/api/v1/...`: Usaha 90 item (paling kaya), Ensiklopedia 19 artikel (tile Ensiklopedia sudah disinggung di 07, tapi hanya satu tradisi Ngamping), Acara 3 item (tipis dan rentan lewat), Tutur Adat 0 entri (kategori ada: Serapah, Pantan, Punji, Syair, Lainnya), Komunitas 0, Bekesah butuh login (isi tak bisa dicek, risiko privasi feed nyata).
- **Dipilih: Usaha.** 90 usaha nyata, banyak berfoto, punya alur warga (usulkan, klaim, tandai lokasi, komentar, tambah foto), dan menyentuh ekonomi warga (UMKM).
- **Kandidat episode berikutnya:** (a) Bekesah (feed cerita warga; butuh akun untuk screenshot dan aturan blur konten warga), (b) Tutur Adat (peribahasa dan idiom; menunggu entri terisi, sudut "masih kosong, ayo isi" sudah dua kali dipakai di 12 dan 13), (c) Ensiklopedia penuh (19 artikel sejarah dan budaya), (d) fitur "Tandai lokasi di peta" dan "Tambah foto" dari episode ini yang tidak sempat masuk naskah, (e) katalog produk dan harga di "Usaha saya".

**Apa itu Usaha:**
- Ubin "Usaha" di tab Eksplorasi, subjudul ubin "UMKM dan jasa lokal" (ARB `usahaTitle`, `exploreCategoryUsahaSubtitle`). Judul halaman "Usaha", subjudul "UMKM dan jasa lokal di Sambas" (ARB `usahaListSubtitle`).
- Kolom pencarian "Cari usaha atau jasa" (`usahaSearchHint`), tombol "Filter" dengan sheet "Filter usaha" dan pilihan "Kecamatan" / "Semua kecamatan" / "Hapus filter" / "Terapkan" (ARB `usahaFilter*`). Chip hasil filter "Kecamatan: {name}".
- Halaman detail: status "Buka" / "Tutup sementara" / "Tutup permanen" (ARB `usahaOperational*`), kontak "Telepon" dan "WhatsApp" (ARB `usahaContactPhone`, `usahaContactWhatsapp`), bagian "Aksi" dengan "Lihat di peta" (`usahaActionViewOnMap`), "Tambah foto" (`usahaActionAddPhoto`), "Tandai lokasi di peta" (`usahaActionMarkOnMap`, teksnya "Usaha ini belum punya titik. Bantu tandai koordinatnya."), "Usulkan perubahan" (`usahaActionSuggestEdit`), dan "Klaim usaha ini" (`usahaClaimSheetTitle`).
- Foto pengunjung: "Lihat semua foto & unggah" (`usahaAllPhotos`), halaman "Foto usaha", kosong: "Belum ada foto dari pengunjung. Jadi yang pertama yuk." (`usahaPhotosEmpty`).
- Usulan usaha: tombol "Usulkan usaha" (`usahaContributeAction`), form "Nama usaha", "Jenis", "Kategori", "No. HP", foto (`usahaForm*`). Kosong daftar: "Punya usaha atau tahu usaha di sekitarmu? Boleh kamu usulkan." (`usahaListEmptyHint`).
- Klaim pengelolaan: tombol "Ini usaha saya" (`usahaFormClaim`), sheet "Klaim usaha ini": "Unggah bukti kepemilikan atau pengelolaan. Boleh foto toko, tangkapan layar WhatsApp, atau tangkapan layar media sosial (1 sampai 5 gambar)." (`usahaClaimSheetBody`), hint "Foto toko, SS WA, atau SS sosmed" (`usahaClaimEvidenceHint`). "Admin akan memeriksa buktimu. Hasilnya muncul di halaman klaim." (`usahaClaimSentBody`). "Setelah usaha terbit, kamu bisa klaim pengelolaan lewat detail usaha dengan bukti gambar." (`usahaFormClaimBody`).
- "Usaha saya" (`usahaSayaTitle`): daftar usaha yang dikelola, bisa atur status operasional, katalog produk dengan harga opsional (`priceText`).

**Sudut cerita (satu sudut per episode):**
- A. **Direktori yang justru promo gratis untuk pemilik (dipilih):** hook menakut-nakuti (90 pesaing di satu aplikasi), dibalik di tengah: daftar itu bisa diisi sendiri dan klaim gratis, tidak ada alur bayar di fitur ini.
- B. Sudut pembeli kuliner ("lapar, cari bubur pedas di mana?"): jadi bahan lelucon dan pertanyaan komentar, bukan sudut utama.
- C. Sudut pemetaan warga ("tandai lokasi usaha di peta"): disimpan sebagai kandidat episode lanjutan, cukup dalam untuk video sendiri.
- D. Sudut sponsor UMKM (hubungan dengan tier sponsor 14): menunggu slot sponsor terisi, jangan dijanjikan.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `ARMAN:` = lawan bicara dominan (busurnya: sok tahu, panik karena "pesaing", mengira semua promosi bayar, akhirnya jadi juru adu pilihan). Murid lain menyela: `NAPI:` (jajanan Semparuk), `SANTRI:` (info salah). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

Sembilan puluh usaha Sambas sudah ada di satu aplikasi. Termasuk pesaing jualanmu.
ARMAN: Pesaing?! Kita perang, Ketua?
Santai, paling perang foto makanan.

Muridku sekalian, ini Usaha.
Buka Eksplorasi, ketuk ubin Usaha.
Daftar UMKM dan jasa lokal se-Sambas.
Kulinernya paling rame: empat puluh dua.
Dari bubur pedas, kain tenun, sampai PO antar kampung.

NAPI: Ketua, jajanan di Semparuk ada?
Ada! Ketuk Filter, pilih Kecamatan Semparuk.

Buka satu usaha: foto, status buka, sampai kontaknya.
Nomor WhatsApp ada, ketuk langsung ngobrol sama pemiliknya.
BETUL APA BETUL?
PENONTON: BETULLL!

Sebaran usahanya? Ketuk Lihat di peta.

Usahamu belum ada? Ketuk Usulkan usaha.
Isi nama, kategori, nomor HP, foto.
ARMAN: Pasti bayar iklan lah, Ketua!
INAMA SYUDUDU!
PENONTON: Ooooh!
Tidak ada biaya sepeser pun.
Usulan warga, diperiksa admin sebelum terbit.

Beneran pemiliknya? Ketuk Ini usaha saya.
Unggah bukti: foto toko atau tangkapan layar WhatsApp.
Hasilnya nanti muncul di Usaha saya.

SANTRI: Kalau infonya salah, Ketua?
Usulkan perubahan, atau laporkan.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ayo, ramaikan daftar usaha SambasKu!
ARMAN: Bubur pedas atau jajanan pasar, mana duluan kamu cari? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16, 17, dan 18). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Arman** = suara sok tahu (jenaka, panik, lalu semangat menutup), **Napi** = semangat, **Santri** = polos dan sopan. Pakai suara Napi dan Santri yang SAMA dengan episode 17 dan 18, serta suara Arman yang SAMA dengan 17, lalu catat semuanya di tabel "Suara karakter" `skill/karakter.md` (belum ada yang tercatat di sana). Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA dan KEPROK cukup baris kosong. Ucapan: "Usaha" normal, "bubur pedas" (bu-bur pe-das), "SambasKu" (sam-bas-ku).

```
Mamaguf: [dramatic] SEMBILAN PULUH usaha Sambas sudah ada di SATU aplikasi. Termasuk pesaing jualanmu.
Arman: [shocked] Pesaing?! Kita perang, Ketua?
Mamaguf: [laughs] Santai, paling perang FOTO MAKANAN.

Mamaguf: [warmly] Muridku sekalian, ini Usaha.
Mamaguf: [confident] Buka Eksplorasi, ketuk ubin USAHA.
Mamaguf: [cheerful] Daftar UMKM dan jasa lokal se-Sambas.
Mamaguf: [excited] Kulinernya paling rame: EMPAT PULUH DUA.
Mamaguf: [storytelling] Dari bubur pedas, kain tenun, sampai PO antar kampung.

Napi: [curious] Ketua, jajanan di Semparuk ada?
Mamaguf: [happy] Ada! Ketuk Filter, pilih Kecamatan SEMPARUK.

Mamaguf: [confident] Buka satu usaha: foto, status buka, sampai kontaknya.
Mamaguf: [energetic] Nomor WhatsApp ada, ketuk langsung ngobrol sama PEMILIKNYA.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Mamaguf: [curious] Sebaran usahanya? Ketuk LIHAT DI PETA.

Mamaguf: [playfully] Usahamu belum ada? Ketuk USULKAN USAHA.
Mamaguf: [cheerful] Isi nama, kategori, nomor HP, foto.
Arman: [smug] Pasti bayar iklan lah, Ketua!
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [serious] TIDAK ADA biaya sepeser pun.
Mamaguf: [reassuring] Usulan warga, diperiksa admin sebelum terbit.

Mamaguf: [curious] Beneran pemiliknya? Ketuk INI USAHA SAYA.
Mamaguf: [cheerful] Unggah bukti: foto toko atau tangkapan layar WhatsApp.
Mamaguf: [happy] Hasilnya nanti muncul di USAHA SAYA.

Santri: [curious] Kalau infonya salah, Ketua?
Mamaguf: [reassuring] Usulkan perubahan, atau laporkan.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Ayo, ramaikan daftar usaha SambasKu!
Arman: [playfully] Bubur pedas atau jajanan pasar, mana duluan kamu cari? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "paling perang foto makanan!" (punchline hook).
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `crowd_ooh` setelah INAMA SYUDUDU.
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (BETUL babak 4, INAMA babak 6, KEPROK babak 9).

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Mamaguf (Gufron, suara penjelas)**, **Arman**, **Napi**, **Santri**.

1. **Mamaguf (Gufron, suara penjelas)**

```
SEMBILAN PULUH usaha Sambas sudah ada di SATU aplikasi. Termasuk pesaing jualanmu.
```

2. **Arman**

```
Pesaing?! Kita perang, Ketua?
```

3. **Mamaguf (Gufron, suara penjelas)**

```
Santai, paling perang FOTO MAKANAN.

Muridku sekalian, ini Usaha.
Buka Eksplorasi, ketuk ubin USAHA.
Daftar UMKM dan jasa lokal se-Sambas.
Kulinernya paling rame: EMPAT PULUH DUA.
Dari bubur pedas, kain tenun, sampai PO antar kampung.
```

4. **Napi**

```
Ketua, jajanan di Semparuk ada?
```

5. **Mamaguf (Gufron, suara penjelas)**

```
Ada! Ketuk Filter, pilih Kecamatan SEMPARUK.

Buka satu usaha: foto, status buka, sampai kontaknya.
Nomor WhatsApp ada, ketuk langsung ngobrol sama PEMILIKNYA.
BETUL APA BETUL? ...


Sebaran usahanya? Ketuk LIHAT DI PETA.

Usahamu belum ada? Ketuk USULKAN USAHA.
Isi nama, kategori, nomor HP, foto.
```

6. **Arman**

```
Pasti bayar iklan lah, Ketua!
```

7. **Mamaguf (Gufron, suara penjelas)**

```
INAMA SYUDUDU!

TIDAK ADA biaya sepeser pun.
Usulan warga, diperiksa admin sebelum terbit.

Beneran pemiliknya? Ketuk INI USAHA SAYA.
Unggah bukti: foto toko atau tangkapan layar WhatsApp.
Hasilnya nanti muncul di USAHA SAYA.
```

8. **Santri**

```
Kalau infonya salah, Ketua?
```

9. **Mamaguf (Gufron, suara penjelas)**

```
Usulkan perubahan, atau laporkan.

KEPROK ATUH!

Ayo, ramaikan daftar usaha SambasKu!
```

10. **Arman**

```
Bubur pedas atau jajanan pasar, mana duluan kamu cari? Tulis di komentar!
```
## Struktur dan visual (rencana)
Aturan 09 sampai 18, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`locate.py` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, `comp_audit` maks 3 adegan standar berturut-turut. Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Catatan untuk Tuan"); waktunya dipetakan `vidmap.py` setelah rekaman masuk. Screenshot usaha memuat nama usaha nyata (data publik katalog, bukan data pribadi): tetap dicek `privacy.py` untuk wajah orang di foto pengunjung.

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | Sembilan puluh usaha di satu aplikasi, termasuk pesaingmu; ARMAN: kita perang? perang foto makanan | `L1` poster | `maroon` | Frame 0 bergerak: angka "90" raksasa berdenyut, kartu usaha kecil menyembur keluar darinya; `kwords` "90 USAHA / DI SATU APLIKASI?" (angka kuning); Duo Arman `point` + gelembung 5 kata | (awal) | `whoosh`, `pop`, `crowd_laugh` |
| 2 | Muridku sekalian, ini Usaha; Eksplorasi > ubin Usaha | `L6` UI zoom, `PIP` | `navy` | Rekaman: tab Eksplorasi, `tap_at` ubin "Usaha" (loupe subjudul "UMKM dan jasa lokal"), halaman daftar dengan kolom cari | `match` (kartu hook menyusut jadi ikon koper) | `tap` |
| 3 | Daftar UMKM se-Sambas; kuliner 42; bubur pedas, kain tenun, PO antar kampung | `L4` split (tanpa judul) | `plum` | Kiri: chip kategori dengan hitungan (Kuliner 42, Transportasi 12, Toko 12, Jasa 12, Pertanian 6), chip Kuliner membesar; kanan: daftar bergulir menampakkan nama nyata, loupe "Bubur Pedas Sambas" | `stack` | `pop` beruntun |
| 4 | NAPI: jajanan di Semparuk ada? Ketuk Filter, pilih Kecamatan Semparuk | `L6` UI zoom, `PIP` | `teal` | Rekaman: `tap_at` "Filter", sheet "Filter usaha", ketuk "Kecamatan", pilih Semparuk, "Terapkan"; chip "Kecamatan: Semparuk" muncul; Duo Napi + gelembung | `match` (chip Kuliner dari beat 3 meluncur jadi tombol filter) | `boing`, `tap` |
| 5 | Buka satu usaha: foto, status buka, kontak; nomor WhatsApp ketuk ngobrol | `L6` UI zoom, `PIP` | `navy` | Rekaman detail usaha: foto, chip status "Buka", bagian kontak; `tap_at` baris "WhatsApp"; loupe "Dikelola oleh" | `cut` | `tap` |
| 6 | BETUL APA BETUL? + BETULLL! | `L3` | `navy` | `betul()` + kerumunan; chip "WhatsApp" dari beat 5 terbang jadi latar chip BETUL | `match` (kartu kontak) | `sparkle`, `crowd_betul` |
| 7 | Sebaran usahanya? Ketuk Lihat di peta | `L2` layar penuh (tanpa judul) | `teal` | Rekaman peta usaha dari "Lihat di peta": pin muncul berurutan per kecamatan, hitungan kecil "5 kecamatan" | `sweep` | `whoosh`, `pin` |
| 8 | Usahamu belum ada? Ketuk Usulkan usaha; isi nama, kategori, nomor HP, foto | `L6` UI zoom, `PIP` | `maroon` | Rekaman form usulan: field "Nama usaha", "Kategori", "No. HP", unggah foto; jari telunjuk menyusuri field satu per satu | `stack` | `pop` |
| 9 | ARMAN: pasti bayar iklan! INAMA SYUDUDU! Tidak ada biaya sepeser pun | `L5` close-up lalu `L3` | `maroon` | Close-up Arman `confused` (maks 1,2 dtk) lalu `bigchip` INAMA; chip "GRATIS" raksasa memantul menimpa kartu iklan palsu yang sobek | `glitch` | `riser`, `chime`, `crowd_ooh` |
| 10 | Usulan warga, diperiksa admin sebelum terbit | `L1` | `teal` | Ilustrasi antrean kartu usulan masuk ke meja admin, stempel hijau "Terbit" di kartu paling depan | `cut` | `stamp` |
| 11 | Beneran pemiliknya? Ketuk Ini usaha saya; unggah bukti; hasilnya di Usaha saya | `L4` split | `navy` | Kiri: rekaman sheet "Klaim usaha ini" + hint "Foto toko, SS WA, atau SS sosmed"; kanan: halaman "Usaha saya" dengan satu usaha dikelola; kartu bukti (foto toko) terbang kiri ke kanan sebagai objek penyambung | `zoom` | `kaching` |
| 12 | SANTRI: kalau infonya salah? Usulkan perubahan, atau laporkan | `L6` UI zoom, `PIP` | `plum` | Rekaman bagian "Aksi": `tap_at` "Usulkan perubahan"; Duo Santri + gelembung | `whip` | `tap` |
| 13 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 14 | CTA: ramaikan daftar usaha SambasKu; ARMAN: bubur pedas atau jajanan pasar? | `L1` | `sun` | Ponsel dengan daftar Usaha (rekaman) + jalur "Eksplorasi > Usaha"; kartu komentar dua pilihan "Bubur pedas" (mangkuk berasap) dan "Jajanan pasar" (keranjang) bergantian membesar; `loop` ke hook (angka 90 berdenyut) | `iris` | `swell` |

Transisi berurutan: (awal), match, stack, match, cut, match, sweep, stack, glitch, cut, zoom, whip, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (kartu hook jadi ikon koper, chip Kuliner jadi tombol filter, kartu kontak jadi chip BETUL); `sweep` 1 dari 14. BETUL (beat 6), INAMA (beat 9), KEPROK (beat 13): BETUL dan KEPROK berjarak 7 babak, INAMA di antaranya (urutan sama seperti 17).

**Cek audit komposisi rencana:** adegan tanpa judul (3, 7) dan `L3` (6, 9, 13) memecah deret standar; `PIP` di 5 adegan rekaman (2, 4, 5, 8, 12); presenter keluar penuh di beat 7 dan 9 (isi yang menang); latar 5 keluarga (navy 4, plum 3, teal 3, maroon 2, sun 2; terbanyak 29 persen).

**Momen lucu (minimal 3, tersebar):** Arman panik "kita perang?" lalu "perang foto makanan" (hook), Napi nyari jajanan Semparuk (beat 4), Arman "pasti bayar iklan lah" dibalik INAMA + chip GRATIS menimpa iklan sobek (beat 9), penutup adu jajan (beat 14).

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Ubin "Usaha" di Eksplorasi, subjudul "UMKM dan jasa lokal"; halaman "Usaha: UMKM dan jasa lokal di Sambas" | `skill/app_facts.md` tabel Tab Eksplorasi; ARB `usahaTitle`, `usahaListSubtitle` |
| Kolom cari "Cari usaha atau jasa"; sheet "Filter usaha" dengan "Kecamatan" dan "Terapkan"; chip "Kecamatan: {name}" | ARB `usahaSearchHint`, `usahaFilterTitle`, `usahaFilterKecamatan`, `usahaFilterApply`, `usahaFilterRegionChip`; `mobile/lib/features/usaha/presentation/widgets/usaha_filter_sheet.dart` |
| 90 usaha terdaftar; Kuliner 42, Transportasi dan Angkutan 12, Toko dan Kelontong 12, Jasa 12, Pertanian 6 | `curl -s "https://api.sambasku.com/api/v1/usaha?page=N"` (N 1-6, 2026-12-22), total 90 item, dihitung per `category.name`; 6 item tanpa kategori tidak disebut di naskah |
| Semparuk punya usaha (6); contoh nyata: Bubur Pedas Sambas, Toko Kain Tenun Sambas, PO Jawai Aruk | API yang sama, hitung per `region.name` (Jawai 42, Sambas 30, Semparuk 6, Tebas 6, Jawai Selatan 6); nama dari `items[].name` |
| Detail usaha: foto, status "Buka", kontak "Telepon" / "WhatsApp" | ARB `usahaOperationalOpen`, `usahaContactPhone`, `usahaContactWhatsapp`; `usaha_detail_page.dart` |
| Tombol "Lihat di peta" membuka peta usaha | ARB `usahaActionViewOnMap`; `usaha_map_page.dart` |
| "Usulkan usaha": form "Nama usaha", "Kategori", "No. HP", foto | ARB `usahaContributeAction`, `usahaFormName`, `usahaFormCategory`, `usahaFormPhone`; `usaha_contribute_page.dart` |
| Tidak ada biaya sepeser pun (fitur tanpa alur pembayaran) | grep `payment|bayar|price` di `mobile/lib/features/usaha`: satu-satunya `priceText` adalah harga produk opsional di katalog "Usaha saya" (`usaha_saya_page.dart`), bukan tagihan; tidak ada API pembayaran di `usaha_remote_datasource.dart` |
| Usulan diperiksa admin sebelum terbit | ARB `usahaFormClaimBody` ("Setelah usaha terbit..."), `usahaProposalsTitle` ("Usulan usaha"); status `publish_status` di `usaha_dto.dart` |
| "Ini usaha saya": bukti foto toko / tangkapan layar WhatsApp / media sosial, 1 sampai 5 gambar, diperiksa admin, hasilnya di halaman klaim | ARB `usahaFormClaim`, `usahaClaimSheetBody`, `usahaClaimEvidenceHint`, `usahaClaimSentBody`, `usahaClaimsEmptyHint` |
| Halaman "Usaha saya" untuk usaha yang dikelola; "Usulkan perubahan" | ARB `usahaSayaTitle`, `usahaActionSuggestEdit` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Dibuat mandiri:** topik, sudut, pemeran, dan naskah dipilih sendiri sesuai izin mode mandiri (AGENTS.md). Semua bisa diganti.
- **Riset kandidat:** Usaha dipilih karena data terkaya (90 usaha) dan belum pernah jadi episode; kandidat lain dan alasannya ada di "Brainstorming". Kandidat Bekesah butuh keputusan Tuan soal screenshot akun dan blur konten warga.
- **Suara:** empat suara (Mamaguf, Arman, Napi, Santri). Pakai suara Napi, Santri, dan Arman yang sama dengan episode 17 (kalau memakai klip per baris, format tetap dua template di atas), lalu catat keempatnya di tabel "Suara karakter" `skill/karakter.md` (Arman, Baim, Napi, Santri, Enggar, Rino masih belum tercatat).
- **Sudah rilis?** Usaha sudah tayang sejak lama di aplikasi (bukan fitur baru), jadi risiko rilis rendah; tetap cek versi terpasang menampilkan halaman yang sama sebelum unggah.
- **Angka 90 dan 42 dicek hari ini (2026-12-22)** lewat API produksi (tabel Fakta). Kalau produksi tergelar jauh, cek ulang dulu, angka bisa berubah karena warga mengusulkan usaha baru.
- **Layar yang dibutuhkan (rekam lebar 1080 px kalau bisa, pelajaran 16; tema bebas):**
  1. Tab Eksplorasi > ubin "Usaha" > halaman daftar (judul, kolom cari, chips kategori), digulir sedikit.
  2. Sheet "Filter usaha": pilih "Kecamatan" Semparuk, "Terapkan", sampai chip "Kecamatan: Semparuk" tampil.
  3. Detail satu usaha (pilih yang berfoto dan berkontak WhatsApp): foto, status, bagian kontak, bagian "Aksi".
  4. "Lihat di peta": peta dengan pin usaha, geser sedikit.
  5. Form "Usulkan usaha": isi beberapa field dan unggah satu foto (tidak perlu kirim).
  6. Sheet "Klaim usaha ini" dari tombol "Ini usaha saya" (cukup dibuka).
  7. (Opsional) "Usulkan perubahan" atau "Laporkan masalah" terbuka sekilas.
  Kalau rekaman tidak ada, daftar, filter, form, dan peta digambar ulang dengan teks ARB (seperti 17), dan itu dicatat di produksi.
- **Nama usaha nyata di layar** (Bubur Pedas Sambas, Toko Kain Tenun Sambas, PO Jawai Aruk, YAYA ANEKA BUAH): data publik katalog, boleh tampil; wajah orang di foto pengunjung tetap diblur (`assets_meta.json` + `privacy.py burn`).
- **Backsound:** `sambas_teladan.mp3` (giliran; 18 memakai kapal_belon).
- **Lawan dominan Arman:** arketipe sok tahu cocok dengan pedagang yang panik; kalau Tuan mau tokoh lain, label `ARMAN:` tinggal diganti.

## Pola yang dipakai
- Hook = ancaman lucu yang salah arah ("sembilan puluh pesaing di satu aplikasi"), diambil alih Arman; jawaban hook (daftar itu malah promo gratis untuk pemilik usaha) ditunda sampai babak usulkan (open loop), pola kebalikan dari 17 dan 18 yang menahan hasil tantangan.
- Keberatan "harus bayar iklan" dari mulut murid, dibalik INAMA + bukti visual chip GRATIS (before/after: takut bayar jadi gratis); BETUL diletakkan di klaim kontak langsung ( WhatsApp), dua babak sebelum INAMA.
- Fakta angka (90 usaha, 42 kuliner, kecamatan Semparuk) datang dari API produksi dan dicatat di tabel Fakta, bukan dikarang; contoh usaha memakai nama nyata biar penonton bisa langsung cek.
- Penutup adu pilihan jajan (bubur pedas vs jajanan pasar) gampang dijawab satu kata dan menyambung ke hook "perang foto makanan" (loop).
