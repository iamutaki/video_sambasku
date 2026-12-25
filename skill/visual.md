# Gaya visual, tata letak, dan transisi

Rujukan dari `SKILL.md` (inti). Kapan dibaca: Tahap rencana adegan dan kode.

## Karakter visual
Dark navy bergaya "data story" (peta, wilayah emas yang menyala, kamera zoom, panel kaca, chip kuning) dengan presenter pixel-art di paling bawah sebagai pemanis. Gerak rapi dan terukur, tidak ada elemen yang goyang tanpa alasan.

## Warna
| Nama | RGB | Dipakai untuk |
|---|---|---|
| Navy | (8,15,44) ke (15,27,72), gradasi vertikal + tekstur latar (lihat di bawah tabel) | adegan malam |
| Sunset | (20,30,88), (92,52,122), (214,110,92), (252,176,76) | adegan produk, manfaat, penutup |
| Teal / Plum / Maroon | gradasi gelap (5,26,38)-(9,52,66) / (22,12,46)-(48,24,86) / (38,8,22)-(78,18,40) + tekstur latar | mood per babak: solusi / cerita dan fakta / masalah (sejak 16, `bg4`, lihat "Audit motion designer sosmed" D) |
| Kuning | (255,206,40) | chip, nomor header, progress bar, kata kunci |
| Ink | (16,26,62) | teks di atas kuning |
| Putih | (255,255,255) | judul |
| Soft | (196,208,240) | sub-judul |
| Emas | (214,168,46) | wilayah peta, cincin, aksen |

**Tekstur latar: grid kanvas versi B (aturan Tuan, sejak 16, wajib untuk episode baru, kecuali yang memakai tata letak kartu).** Knob `BG_GRID='lines'` (sudah ada di template `new_episode.py`) mengganti titik 3 px dengan grid kanvas di keempat mood gelap: garis 2 px tiap 54 px, garis tegas 3 px tiap 216 px, berpusat di titik fokus (540,845), warna garis mengikuti mood, tepi layar sedikit lebih gelap supaya mata ke tengah. Sunset (penutup, CTA) tetap tanpa grid. Alasannya diukur: setelah encode ulang platform (sekitar 3 Mbps) titik 3 px nyaris hilang dan latar terbaca polos, garis 2 px tetap terbaca. Batasnya: jangan menaikkan `GRID_AMP` (13) atau menipiskan garis ke 1 px; garis lebih terang memakan bitrate (uji 3 dtk latar saja: kira-kira 1,7x titik) dan bersaing dengan teks/screenshot, garis 1 px berkedip saat drift. Grid tidak menggantikan aturan isi besar ("Audit motion designer sosmed" B3). Episode 03 sampai 15 tetap `BG_GRID='dots'` (default engine, still 12 tidak berubah).
| Kaca | isi (14,26,72,226), garis (96,130,225,230) | panel dan pill |

Cahaya di belakang presenter: hangat (255,214,120) pada adegan sunset, biru dingin (110,150,255) pada adegan navy.

## Tipografi
**Poppins** (lisensi OFL, sudah ada di paket). Bold untuk judul, chip, label, caption. Medium untuk sub-judul dan catatan kaki.
- Judul: 54 sampai 64 px (hero 78 sampai 84), putih, tengah, y 380. Maksimal dua baris, 4 sampai 5 kata per baris.
- Chip kuning di bawah judul: 56 sampai 66 px, y 466, teks Ink, muncul dengan overshoot 0,5 detik.
- Chip header kiri atas: x 64, y 290, tinggi 64, bingkai kuning, titik kuning bernomor "01", judul 28 px.
- Logo kecil putih kanan atas: tinggi 46 px, tepi kanan x 1016, sejajar chip header.
- **Ikon digambar, bukan diketik (wajib, pelajaran 11):** Poppins tidak punya glyph simbol dan emoji (♪ ✓ ✔ → ★ ❤ 🔥 👉 dan sejenisnya). Karakter seperti itu tergambar sebagai kotak bersilang (`.notdef`) tanpa error; di hook 11 not musik `'\u266a'` muncul sebagai kotak-kotak melayang. Ikon selalu vektor: `glyph()`/`icon()`/`icon10()` di `engine/scene_kit.py` (mis. `note`, `notes`, `check`, `heart`, `chat`, `mic`, `plus`) atau `props.py`. Ikon yang belum ada dibuat di sana (shared), bukan diganti karakter Unicode. Tanda baca biasa (titik tengah, kutip lengkung, huruf beraksen) aman.
- Engine menjaganya otomatis (`engine/glyphs.py`): `frames`/`all`/`cover` memeriksa semua string di `render_video.py` dan `work/script.txt` lebih dulu (baris `GLYPH` lalu berhenti), dan setiap teks yang digambar dengan font engine berhenti dengan nama karakternya kalau glyph-nya tidak ada. Jangan memuat font sendiri dengan `ImageFont.truetype` di episode (melewati penjaga); pakai `font(sz, wt)`.

## Tata letak (portrait sosmed, area aman)
TikTok, Reels, dan Shorts menimpa video dengan UI: tab dan pencarian di atas, nama akun, caption, dan musik di bawah, tombol suka, komentar, dan bagikan di kanan. Tata letak memakai margin paling ketat dari ketiganya.
- **Area aman** (teks, chip, label, CTA, visual utama): x 64 sampai 1016, y 270 sampai 1250; mulai y 840 ke bawah x maksimal 880 (kolom tombol). Di luar itu hanya latar, peta, confetti, properti dekoratif, dan presenter. Baris selebar layar (chip panjang, tiga kartu) harus selesai di atas y 840.
- 0 sampai 6 px: progress bar kuning di atas (dekoratif, tertutup status bar di ponsel).
- y 290: baris atas, chip header di kiri dan logo kecil di kanan.
- y 380: judul. y 466: chip kuning.
- y 560 sampai 1130: konten (peta, ponsel, kartu) berpusat di titik fokus (540,845), tempat mata pertama kali jatuh.
- Ponsel besar dan terpotong: skala dasar 0,95 (sekitar 480 px lebar, naik dari 0,80 karena layar 400 px terasa kecil di tengah, aturan Tuan sejak 10), tepi atas di y 545, bagian bawah memudar di y 1050 sampai 1140 (di atas pita caption), jadi hanya bagian atas yang tampil. Layarnya di-zoom dan dipotong ke bagian yang penting (zoom 1,0 sampai 1,15 supaya teks di tepi tidak terpotong). Digambar sebelum teks supaya chip tetap di atas. Layar ponsel 476x1034, bezel 14. Kanvas perspektif `phone_crop` ikut membesar sesuai skala, jadi bingkai ponsel tidak terpotong pada skala di atas 1.
- y 1145 sampai 1245: pita caption karaoke. Teks adegan tidak boleh masuk ke sini.
- Presenter hanya pemanis, bukan informasi: diletakkan paling bawah dengan ukuran v5 (skala 2,4, titik tengah mata di (540,1500)). Rambutnya mulai sekitar y 1256, tepat di bawah area aman, dan boleh tertutup UI platform. Jangan taruh informasi di presenter dan jangan kecilkan konten demi presenter.
- **Adegan screenshot (satu ponsel), daftar `PIP` di `render_video.py`:** presenter turun dan memudar, lalu muncul lingkaran berisi wajahnya (radius 60, cincin kuning 6 px) **di dalam area aman**, kiri bawah zona konten (pusat 128,1060), tepat di atas pita caption dan di kiri ponsel lebar (aturan Tuan, sejak 10: posisi lama 160,1330 di bawah pita caption tertimpa teks caption TikTok dan avatar love yang beterbangan naik); jangan taruh konten lain (mis. `teaser`, kartu) di x < 200 dan y 990 sampai 1135 saat adegan PIP; gerak mulut dan kedip tetap jalan, transisi 0,7 detik di potongan adegan. Ponsel jadi **lebar: skala 1,35 (sekitar 680 px, x 200 sampai 880)**, tepat sampai batas kolom tombol, memudar di y 1170 sampai 1290. Karena tidak ada ruang di samping ponsel, label penjelas (mis. Penyanyi, Aransemen) ditaruh di dalam layar, rata kanan di ujung baris yang disorot (26 px). Adegan dua ponsel atau tanpa screenshot tetap memakai presenter besar di bawah.
- Pill sumber peta: dua baris, kiri bawah area konten di (64,1066).
- Cek dengan `render_video.py frames ... --guides`: area merah = tidak aman, biru = pita caption, tanda hijau = titik fokus. Audit harus bersih dari baris `UNSAFE` dan `CAPTION`.
- Angka margin platform adalah perkiraan (Shorts 288/192/672/48 dari Google, Reels sekitar 269/65/672, TikTok sekitar 220/150/440/40) dan bisa berubah saat aplikasi didesain ulang.

### Tata letak kartu (pilihan, sejak 35)
Pilihan Tuan setelah melihat empat contoh gambar (25 Desember 2026): judul besar rata kiri, latar polos, tokoh di depan lingkaran warna. Tata letak lama di atas tetap berlaku untuk episode yang tidak memuatnya; jangan mencampur keduanya dalam satu video. Contoh lengkap: `videos/35_mode_offline/work/scripts/render_video.py`.
- **Cara pakai:** `kit(globals(), 'card_look')` tepat setelah baris `scene_kit`, lalu `TONES=[...]` berisi satu mood per adegan. Tiap adegan mulai dari `im=card_scene(g,i,'Di warung')`, teksnya `card_text(im,g,[(t,judul,sub),...])`. Signature: `python engine/apiref.py card_look`.
- **Gambar kecil siap pakai (sejak 36):** `kit(globals(), 'card_draw')` setelah `card_look` memberi avatar, kartu polos, tangan penunjuk, centang dan silang, serta ponsel lebar. Pakai ini sebelum menggambar ulang di episode. Contoh: `videos/36_follow_warga/work/scripts/render_video.py`.
- **Warna latar tetap berganti per babak** (navy, teal, plum, maroon) dan penutup tetap sunset. Jangan semua adegan navy. Satu warna aksen per adegan untuk lingkaran, kata kunci, dan penanda: `accent(i)` untuk lingkaran, `hi(i)` untuk teks (di sunset lingkarannya krem, teksnya kuning).
- **Latar selalu polos, tanpa grid** (keputusan Tuan, 25 Desember 2026). Aturan grid kanvas tidak berlaku di sini, dan `BG_GRID='lines'` dari template tidak berpengaruh. Supaya layar tidak terasa kosong, isi ruangnya dengan judul dan gambar utama, bukan tekstur.
- **Baris atas** (y 272 sampai 356): logo kiri, nama babak kanan, satu garis tipis. Baris ini diam sepanjang video, tidak ikut kamera dan transisi. Tidak ada chip bernomor dan chip kuning.
- **Judul** Poppins Bold 108 px rata kiri di x 64, baris pertama y 471, maksimal dua baris, satu baris berwarna aksen. Baris yang terlalu lebar mengecil sendiri. Sub-judul Medium 47 px, usahakan satu baris; dua baris menabrak isi.
- **Judul membawa dialog**, berganti mengikuti suara. Kalimat yang sudah tampil sebagai judul tidak perlu gelembung bicara. Judul hanya meringkas, jadi kalimat lawan bicara tetap diberi caption: `CAP_KEEP=[lt(i,.5) for i in range(N) if line(i)['role']=='lawan']` (sejak 36, tanpa ini `capt.py` mengosongkan captionnya dan versi tanpa suara kehilangan isi).
- **Satu gambar utama** di y 690 sampai 1130 (`CARD_ART`), lebar sampai x 880.
- **Lingkaran** radius 400 di (540,1712), cincin transparan rata, tanpa bayangan dan emboss. Dua tokoh berdiri di satu lingkaran. Pada adegan `PIP` lingkaran yang sama mengecil menjadi lingkaran wajah.
- **Baju tokoh harus sampai tepi bawah layar.** Tepi bawah yang memudar terlihat seperti hantu di depan warna solid; `presenter()` di `card_look.py` sudah memanjangkannya.
- `comp_audit.py` memberi dua WARN bawaan di sini: "tata letak standar" (judul di atas dan tokoh di bawah memang bentuk dasarnya) dan "presenter lebih berat" (lingkaran warna ikut terhitung sebagai presenter). Variasinya datang dari gambar utama, warna, dan adegan `PIP`: selingi paling lama tiap tiga adegan. WARN lain tetap harus dibereskan.
- `COVER` memakai judul berupa daftar baris, `label`, `bg` (nama mood), dan `art=lambda im: ...` untuk gambar utamanya.

## Gerak
- Easing: expo-out untuk masuk, cubic in-out untuk kamera dan transisi, overshoot untuk pop. Tidak ada gerak linear.
- **Transisi antar-adegan:** pilih dari kosakata di bagian "Transisi bervariasi" sesuai beat narasi. Garis cahaya diagonal (0,36 detik, kemiringan 260 px) hanya salah satunya, bukan default untuk semua potongan. Presenter tetap di atas dan tidak ikut bertransisi.
- Setiap elemen masuk pada momen narasi (awal jeda atau frasa), jeda antar-elemen 0,4 sampai 0,9 detik.
- Kamera peta: keyframe (waktu, lon, lat, skala, y). Urutan khas: provinsi, masuk ke kabupaten, pin pantai, kota, lalu keluar lagi.
- Selalu ada "hidup" kecil: ponsel melayang pelan, glow wilayah berdenyut, garis putus-putus mengalir.
- Penutup: tagline di atas sunset + confetti, lalu CTA muncul dengan efek cincin (iris) sambil presenter memudar.

## Transisi bervariasi (wajib, mulai episode 08)
Masukan Tuan setelah 07: transisi dan suaranya terlalu monoton (semua potongan memakai garis cahaya + whoosh yang sama). Aturannya:
- **Transisi dipilih dari beat narasi, bukan dipukul rata.** Isi `TRANS={indeks_potongan:'jenis'}` di `render_video.py`; potongan yang tidak diisi memakai `sweep`.
- **Tidak boleh jenis yang sama dua kali berturut-turut**, dan `sweep` paling banyak sekitar sepertiga dari seluruh potongan.
- **Tidak semua potongan berbunyi.** Sekitar sepertiga potongan sengaja sunyi atau hanya memakai bunyi elemen yang masuk (pop, tap). Whoosh yang sama di tiap potongan justru membuat telinga cepat bosan.
- **Arah bunyi ikut arah gerak:** whip ke kiri = pan kanan ke kiri, zoom masuk = nada naik, keluar = nada turun. Tiap cue whoosh diberi variasi pitch dan panjang acak kecil (sekitar 10 persen) supaya tidak terdengar seperti salinan.

| Jenis | Gerak | Kapan dipakai | Bunyi |
|---|---|---|---|
| `sweep` | garis cahaya diagonal (yang sekarang) | ganti topik ringan | whoosh |
| `whip` | geser cepat horizontal + motion blur, 0,25 dtk | daftar/tur cepat (ubin ke ubin, langkah ke langkah) | `whip` pendek, arah ikut gerak |
| `zoom` | masuk menembus elemen yang diketuk, adegan baru tumbuh dari titik itu | membuka fitur, masuk ke detail | tap lalu `zoomin` (nada naik) |
| `match` | bentuk yang sama menyambung dua adegan (ubin bulat jadi ikon bulat, ponsel jadi kartu) | sambungan visual yang sama maknanya | tanpa whoosh, cukup pop/blip |
| `morph` | objek di adegan A benar-benar berubah bentuk jadi objek di adegan B, 0,56 dtk (sejak 2026-12-24) | sebab jadi akibat: foto jadi kartu, kertas jadi ponsel | `sparkle` -3 dB |
| `cut` | potong keras tepat di kata, tanpa efek | punchline, seruan, kejutan | sunyi sebentar, atau bunyi lelucon |
| `dip` | layar menggelap/blur 0,4 dtk + musik turun | sebelum titik balik (`INAMA SYUDUDU!`), sebelum jawaban hook | `riser` lalu `impact` di reveal |
| `glitch` | RGB split + geser patahan 0,2 dtk | penyangkalan, "ternyata salah", mitos vs fakta | `glitch` |
| `stack` | kartu baru menumpuk/menyingkap kartu lama (seperti membalik halaman) | langkah 1-2-3, urutan proses | `paper` (desis kertas) |
| `iris` | cincin membuka | hanya CTA penutup | swell |

- **Musik ikut bercerita:** di `dip` dan sebelum punchline, backsound dipotong/ditekan 0,5 sampai 1 detik (efek "rekaman berhenti"), lalu masuk lagi tepat di reveal. Sunyi singkat terasa lebih keras daripada SFX apa pun.
- **Status (ada sejak 08):** `render_video.py` punya `TRANS`, `TWK` (durasi per jenis: sweep 0,36, whip 0,30, zoom 0,40, dip 0,50, glitch 0,26, stack 0,42, iris 0,60, cut/match 0) dan `TSND` (bunyi per jenis: sweep `whoosh`, whip `whip`, zoom `zoomin`, dip `riser`, glitch `glitch`, stack `paper`, iris `swell` -4 dB; cut senyap). Fungsi `trans(kind,A,B,p,fi)` menggambar semuanya; `sfx.py` punya bunyi `whip`, `zoomin`, `riser`, `impact`, `glitch`, `paper`. QA tambahan (manual): tidak ada jenis berturut-turut, `sweep` paling banyak sepertiga potongan.

- **`morph` (sejak 2026-12-24):** isi `TRANS[i]='morph'` dan `MORPH={i:(kotak di A, kotak di B)}` dalam piksel kanvas. Kotaknya cukup mengelilingi objek; engine merapatkannya sendiri ke benda terbesar di dalamnya.
  - Pilih objek yang berdiri sendiri di atas latar polos, dengan jarak minimal sekitar 20 px dari judul. Objek yang menempel ke elemen lain ikut terpotong sebagai satu benda.
  - Objek B sudah berada di ukuran akhirnya saat potongan. Kalau ia sendiri masih animasi masuk, mulai animasinya lebih awal.
  - Jangan untuk ponsel gelap di latar gelap (34): siluetnya terpotong bergerigi. Pakai `match`: mulai objek adegan B di posisi dan ukuran akhirnya di adegan A, lalu gerakkan ke tempatnya.
  - Cek enam still dari `BND[i]-0.25` sampai `BND[i]+0.25`. Paling banyak dua kali per video supaya tetap istimewa; `match` untuk sambungan lainnya. `morph` dihitung sebagai transisi yang dibawa objek.

## Motion tambahan (saran, dipakai bertahap)

### Kamera dan panel di template setelah episode 26

- Template baru memakai `SMOOTH_MOTION=True`. Geseran pelan mempertahankan pecahan piksel, termasuk di layar ponsel. Kalau dua zoom jatuh di saat yang sama, yang paling kuat dipakai sekali. Isi `READ` saat orang perlu membaca dan `CALM` untuk momen tenang. Reaksi wajah tetap jalan tanpa zoom otomatis yang memotong rentang itu. Periksa juga `PUNCH` manual karena waktunya tetap mengikuti naskah.
- Saat memakai `stack`, tepi kartu baru mencapai tengah layar tepat di batas adegan. Cek isi kartu pada `BND[i] - 0.1` dan `BND[i] + 0.1`.
- Untuk `vnav` jenis `sheet` dan `unsheet`, pilih potongan yang dimulai di tepi atas panel agar sisa baris halaman lama tidak ikut meluncur. Kalau bagian atas halaman perlu terlihat, samakan posisi halaman di kedua layar dan isi `sheet_y` dengan baris tepi panel di gambar sumber. Cek batasnya dengan `locate.py grid` dan still di tengah gerakan. Pasang `mark()` setelah panel berhenti.

### Variasi gerak

- **Tipografi kinetik (wajib di hook sejak 16, lihat "Audit motion designer sosmed" A2):** judul tidak selalu muncul utuh; kata kunci boleh muncul per kata sinkron ASR, dan kata yang ditekan narator diberi skala sedikit lebih besar atau warna kuning.
- **Punch-in dan getar:** zoom cepat 5 sampai 8 persen ke layar di kata penting, dan getar kamera kecil (2 sampai 4 px, 0,2 dtk) di `impact` seperti INAMA. Hemat: paling banyak 3 kali per video.
- **Squash and stretch + follow-through:** chip dan kartu memipih sedikit saat mendarat lalu bergoyang sekali; elemen kecil (ikon, label) menyusul 0,05 sampai 0,1 dtk sesudah induknya, tidak muncul serentak.
- **Antisipasi:** elemen besar mundur atau mengecil sedikit sebelum melesat keluar.
- **Parallax:** saat kamera bergerak, latar, kartu, dan partikel depan bergerak dengan kecepatan berbeda supaya ada kedalaman.
- **Interupsi pola tiap 8 sampai 10 detik:** ganti sesuatu yang besar, mis. warna latar/mood, presenter pindah sisi atau close-up wajah, kartu layar penuh, atau satu frame tahan (hold) tanpa gerak sesaat sebelum reveal. Kontras diam dan gerak lebih terasa daripada gerak terus.
- **Potong di ketukan musik:** `engine/beats.py` menggeser potongan ke ketukan terdekat di dalam jeda yang sama (sejak 2026-12-24, lihat `skill/audio.md`); pop besar memakai `bt(t)`.
- **Presenter melihat ke elemen:** arah pandang dan tunjuk ke elemen yang sedang dibahas, bukan selalu ke kamera.
- **Akhir yang menyambung ke awal (loop):** frame terakhir mirip frame pertama supaya video terasa berulang mulus saat diputar ulang (07 sudah melakukan ini lewat kartu lesung).

### Membaca detail pada layar kecil

Sebelum memperbesar potongan screenshot, periksa lebar sumber dan lihat hasil pada lebar tayang 360 piksel. Jika label pecah, utamakan sumber beresolusi lebih tinggi atau tampilkan label persis di luar layar dengan penanda pada posisi aslinya. Simpan gambar asli di koleksi tanpa memperbesar file hanya untuk menaikkan angka resolusi.

### Menyorot dua kontrol yang berjauhan (26)

Jika ada judul bagian di antara dua kontrol, tampilkan bingkai satu per satu mengikuti kata narator. Di editor Bagikan kartu, sorot Font lalu Rasio dengan dua target OCR. Satu kotak yang menghubungkan keduanya memotong tulisan Editor. Latar cerah di luar ponsel membantu memperjelas tepi layar bertema gelap setelah kompresi.

## Privasi (blur wajah dan nama)
- Yang diblur: orang biasa, yaitu avatar profil, foto unggahan pengguna, thumbnail artikel yang memuat orang, dan **nama akun atau username** mereka (mis. nama pemosting di Linimasa). Yang **tidak** diblur: karya kreator yang sedang dikreditkan (cover, video musik di Karya), karena justru itu pesannya, dan wajah kartun (maskot, ilustrasi).
- Wilayah blur ditulis per file di `assets_meta.json` (`"blur": [{"box": [x0,y0,x1,y1], "shape": "circle"|"rect", "t": [t0,t1]}]`, koordinat piksel file itu; `t` khusus video). `privacy.py` menerapkannya saat screenshot atau frame rekaman dimuat (pixelate + blur).
- **Repo ini publik (Tuan, 17): screenshot yang di-commit harus sudah diblur.** Setelah wilayah blur ditulis dan dicek, jalankan `python ../../engine/privacy.py burn` dari folder episode **sebelum** `collect_assets.py` dan sebelum commit. Blur dibakar ke file di `input/`, dan file asli disimpan sekali di `work/vid_raw/` (tidak di-track). Burn berikutnya selalu mulai dari file asli itu, jadi tidak pernah blur dua kali. Salinan di asset library ikut terblur karena disalin sesudahnya. Rekaman `*.mp4` tidak di-track, jadi tetap diblur saat render lewat `t`. Kalau screenshot sudah terlanjur masuk library, blur juga salinannya lalu perbarui `sha256` dan `id` entrinya di `catalog.json` (id = 12 karakter awal sha256).
- `python3 privacy.py` mencetak wilayah yang diblur dan **saran** wajah yang belum tertutup dari detektor YuNet (`engine/assets/models/face_detection_yunet_2023mar.onnx`, lisensi MIT). Saran tidak diterapkan otomatis karena detektor juga menangkap wajah kartun; periksa lalu tambahkan yang memang orang sungguhan.

## Cover
Setiap video selesai, `assemble.py` otomatis membuat `"<nama> cover.jpg"` (1080x1920) lewat `render_video.py cover`. Isinya diatur di `COVER` pada `render_video.py`: judul, chip, layar yang ditampilkan, latar, dan pose presenter. Grid profil memotong cover ke 3:4 di tengah (y 240 sampai 1680), jadi logo, judul, chip, ponsel, dan wajah presenter harus ada di situ; teks tetap di area aman. Contoh 03_karya: logo, "Karya dari Sambas" 88 px, chip "musik, film, buku", ponsel lebar halaman Karya, presenter menunjuk.
