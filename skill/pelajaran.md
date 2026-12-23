# Pelajaran 14 dan 15 + audit motion designer sosmed + retro per episode

Rujukan dari `SKILL.md` (inti). Kapan dibaca: Wajib sejak 16: baca sebelum menulis naskah dan sebelum menulis kode adegan.

## Pelajaran 14 dan 15 (wajib, mulai episode 16)
Semua poin di bawah berasal dari masalah nyata saat produksi 14 dan 15. QA otomatis lulus pun, beberapa cacat baru ketahuan dari lembar kontak, jadi daftar ini dicek di setiap episode.

**A. Naskah dan audio**
1. **Anggaran kata ikut format voice.** Satu take utuh sekitar 2,0 kata/dtk (14: 170 kata = 83,4 dtk). Klip per baris lebih lambat, sekitar 1,75 kata/dtk setelah tepi dipangkas (15: 180 kata = 103,5 dtk, terpaksa `atempo` 1,12x). Untuk target 85 dtk: satu take maksimal 175 kata, klip per baris maksimal 150 kata. Percepatan saat merakit maksimal 1,08x; lebih dari itu naskah yang dipendekkan, bukan suaranya dipercepat.
2. **Klip per baris ditranskripsi dulu, baru dirakit.** Jalankan Whisper di setiap klip, cocokkan teksnya ke baris naskah, dan pastikan jumlah klip = jumlah baris. Satu baris bisa ikut di ujung klip lain (15: "BETUL APA BETUL?" ada di ujung klip "Dua ribu..."): potong di jeda terpanjangnya, jangan meminjam audio episode lain. Klip diurutkan menurut teks, bukan nama file. Contoh perakit: `videos/15_open_source/work/compose_clips.py` (tabel baris = kunci tag di nama file, karakter, teks, jeda sesudahnya; keluarannya narasi, `voice_main/lawan.wav`, `speakers.json`, `script.txt`).
3. **Banyak suara: klip per baris lebih andal.** Satu mp3 enam suara (14) harus dipisah per pembicara dulu; klip per baris (15) memberi `speakers.json` yang persis. Pilih klip per baris kalau lebih dari dua suara, dengan anggaran kata poin 1.
4. **Klaim publik dibuktikan dengan alat sebelum naskah final.** Rilis, URL, domain, angka, lisensi: cek dengan `gh release view`, `gh run list`, `curl -sI`, `dig`, atau file LICENSE, lalu tulis perintah dan hasilnya di tabel Fakta. CTA hanya menyebut alamat yang terbukti hidup (15: kamus.sambasku.com belum live, jadi CTA diarahkan ke rilis GitHub).
5. **Ilustrasi atau mockup yang teksnya beda dengan aplikasi sekarang** (14: tagline lama di splash): timpa teksnya dengan teks terbaru dari ARB, atau beri label "ilustrasi". Logo toko aplikasi dan merek lain digambar generik, kecuali memakai file resmi dari panduan mereknya.
6. **Suara karakter baru dicatat di tabel "Suara karakter" `skill/karakter.md` sebelum generate** (14: empat murid, 15: Rino belum tercatat).

**B. Tata letak, direncanakan sebelum menulis kode**
7. **Di bawah y 840 batasnya x 64 sampai 880, jadi titik tengahnya 472, bukan 540.** Elemen yang berpusat di x 540 di bawah y 840 maksimal 680 px lebarnya. Tiga elemen sejajar di bawah y 840: pusat sekitar 200, 472, dan 745. Baris paling bawah selesai di y 1130 (pita caption 1145 sampai 1245). Audit pertama 15 gagal di sekitar 24 kotak karena dua hal ini saja.
8. **Pita judul (y < 540) hanya untuk judul dan chip**, termasuk saat elemen sedang masuk: hitung offset geser dan pantulan pop. 15: kartu aplikasi menutup "Boleh!", halaman printer menutup judul. Cek still di tengah animasi masuk (`t0 + 0,15`).
9. **Teks screenshot harus terbaca di ponsel:** tinggi huruf di kanvas minimal sekitar 22 px. README, ERD, dan daftar repo yang ditampilkan utuh di jendela 700 px jadi tidak terbaca (15: ERD, README kredit, kartu rilis skala 0,7). Zoom `picwin` ke baris yang dibahas, atau gambar ulang label kuncinya sebagai chip; layar penuh hanya sekilas sebagai konteks (maksimal 1 dtk).
10. **Sorotan di atas `picwin` punya `t1`** saat kamera bergeser menjauh, atau dipotong ke kotak jendela. 15: kotak sorotan baris `mobile` melayang di atas jendela setelah kamera turun ke `web`. Sejak 20 pakai `hlpic(im,rect,ks,box,g,t0,t1,src=KUNCI)` dari engine: selalu dipotong ke jendela, dan `--marks` membaca teks di bawahnya. Sama untuk `mark()` di ponsel yang layarnya digulir (`vk`): `t1` penanda jatuh sebelum kunci gulir berikutnya mulai, dan still diambil di setiap kunci gulir plus-minus 0,1 dtk selama penanda aktif (20: kotak "Dimiliki" melayang di 46 dtk, baru ketahuan di mp4).
11. **Audit belum mengecek tumpang tindih antarelemen** (hanya area aman). Setelah audit bersih, buat lembar kontak dari still lalu periksa dengan mata: elemen menutup judul atau teks lain, angka penghitung berdempetan dengan judul, penanda yang lepas dari targetnya.

**C. OCR (`ui()`)**
12. **Salin teks persis satu baris dari lembar `locate`**, lalu jalankan `python ../../engine/locate.py input/GAMBAR '<teks>'` untuk setiap target sebelum menulis adegan. Kata pendek (`mobile`, `api`) cocok ke baris yang salah: tambahkan tetangganya (`'mobile Public'`). Awalan dari baris panjang gagal (15: `'Halaman kredit'` harus ditulis satu baris penuh). `nth=` hanya setelah memastikan jumlah kemunculannya.

**D. Render**
13. **Bentuk beranimasi diberi batas ukuran minimum.** `arc`/`ellipse` PIL dengan radius lebih kecil dari tebal garis memicu error "x1 must be greater than or equal to x0" (15: render penuh berhenti setelah 5 menit, tepat di frame transisi). Pakai `if r > tebal*2`.
14. **Still sebelum render penuh mencakup batas adegan:** `BND[i] - 0,1` dan `BND[i] + 0,1` untuk setiap potongan (di sana dua adegan digambar bersamaan) dan `t0 + 0,05` setiap pop. Daftar waktunya diambil dari `targets.json`, bukan dipilih acak.
15. **Render ulang satu adegan:** `find work/build -name 'sNN*' -delete`, lalu `render_video.py all` (dilanjutkan otomatis). Jangan `rm work/build/sNN_*` di zsh: glob yang tidak cocok menggagalkan seluruh rantai `&&`, sehingga adegan tidak dirender ulang tanpa terasa (15). Cek stempel waktu `ls -l work/build/sNN.mp4` sesudahnya. Daftar waktu still di zsh ditulis sebagai array (`T=(19.6 25.0)`, lalu `frames $T`): `T="19.6 25.0"` tidak dipecah dan menjadi satu argumen (20).
16. **Adegan lebih dari 4 dtk punya daftar ketukan** di komentarnya: satu elemen baru atau perubahan paling lambat tiap 1,5 dtk, waktunya dari kata di `asr.json` (`wt`). 15 gagal QA di 12 sampai 14 dtk: resep selesai ditulis, lalu tidak ada apa-apa sampai "baca".
17. **SFX sintetis tanpa gelombang kotak atau tepi keras.** Alarm berbentuk kotak (15) membuat true peak -0,7 dBTP setelah encode AAC; ganti dengan sinus + harmonik kecil. SFX baru dicek lewat QA `assemble.py`.

**E. Engine dan penutup**
18. **Helper generik yang lahir di episode dipindah ke engine paling lambat saat dipakai lagi.** 20 melanggar ini: `hlpic` sudah antre sejak 15, lalu ditulis ulang di episode sebagai `picbox`; sejak 20 sudah di engine. Langkah retro ("Retro per episode" di bawah) mengecek antrean ini di setiap episode. Antrean dari 15 (masih di `videos/15_open_source/work/scripts/render_video.py`): `crossed` (ikon dicoret), `word_tiles` (kartu kata menyembur), `pipeline` (stasiun GitHub Actions jadi hijau), `page_card` (halaman tercetak), `mini_app` (aplikasi mini generik), dan perakit klip (`compose_clips.py` dengan tabel baris di episode). Episode 16 mengecek antrean ini sebelum menulis helper baru.
19. **Sebelum menyerahkan:** QA semua PASS, lembar kontak `qa_*_captions.jpg` diperiksa dengan poin 11, dan ambil 2 sampai 3 frame dari mp4 akhir di momen yang baru diperbaiki (`ffmpeg -ss T -frames:v 1`), karena build lama bisa ikut terpakai.

**F. Jebakan produksi lain (pindahan dari skill Hermes, 11 sampai 13)**
20. **Audio pindah ke `input/` dulu:** `config.find_audio` hanya mencari di sana (unduhan ElevenLabs biasanya mendarat di akar folder episode). `tighten.py --dry` dulu; kalau hematnya 0,0 dtk, lewati versi nyata.
21. **`work/script.txt`** = satu baris per baris naskah, ejaan tampilan, tanpa label pembicara dan tanpa baris `PENONTON:` (dipakai `speakers.py` dan `capt.py`).
22. **Seruan hilang seluruhnya dari Whisper** (bukan cuma terlalu awal, kasus itu di `skill/audio.md`): `speakers.py` berhenti dengan "line N has no matched word". Perbaiki `asr.json`, bukan audionya: cari segmen bicara yang kosong di antara kata sebelum dan sesudahnya (batasnya jeda di `pauses.json`), salin `asr.json` ke `asr_whisper.json` sekali, sisipkan entri kata seruan di rentang itu dengan ejaan persis `script.txt`, lalu jalankan ulang `speakers.py`.
23. **Rekaman layar dari Tuan:** ambil sampel rapat (0,5 dtk) di zona transisi dan akhir, karena layar singkat bisa terlewat (11: halaman "Usulan karya saya" hanya 1,5 dtk). Frame awal dan akhir sering berisi splash editor ("Made With ...") atau kontrol perekam: cek sebelum dipakai. Frame diambil dengan `ffmpeg -ss T -i VIDEO -frames:v 1` (`-ss` sebelum `-i`).
24. **Lembar kontak QA (`qa_*.jpg`) panelnya kecil,** jadi teks selalu tampak salah eja di sana: label dicek di still penuh `work/frames/f_*.png`. Laporan vision bisa berhalusinasi (11: "crosshair hijau" yang ternyata pola titik latar): cek potongan yang sama sebelum percaya.
25. **Delegasi ke agent lain (subagent):** brief memuat urutan langkah, timeline `work/speakers.json`, lembar kontak bahan, aturan dari `SKILL.md` dan `skill/*.md` yang relevan, larangan commit, dan "Indikator akurat" (koordinat dari `ui()`/`locate.py`, bukti `frames --marks` tanpa `MARK?`/`MARK!`). Pantau dari artefak (`git diff --stat -- work/scripts/render_video.py`, `ls work/build | wc -l`, `work/*.mp4`), bukan perasaan; lebih dari 20 menit tanpa artefak baru = arahkan ulang. Video diserahkan oleh agent utama setelah QA PASS.
26. **Angka diucapkan, Whisper menulis digit** (20: "enam poin" jadi `6`, "lima belas" jadi `15`): `speakers.py` berhenti dengan "line N has no matched word" dan caption kehilangan waktu kata. Sama seperti poin 22: salin `asr.json` ke `asr_whisper.json` sekali, lalu pecah entri digit menjadi kata naskah (`15` -> `lima` + `belas`, waktu dibagi rata). Seruan yang ditulis Whisper sebagai satu kata (`Makoliina`) dipecah ke ejaan `script.txt` (`MAQOLI` + `INA!`) supaya `wt('maqoli')` dan caption cocok.
27. **Dua baris tanpa jeda di antaranya** (satu take, 20: "Tulis makna, enam poin." langsung disambung "Usulkan usaha, ..."): sejak 20 `speakers.py` membelah segmen bicara di celah antarkata kedua baris (baris dihitung kalau punya minimal 0,3 dtk kata di segmen itu); dulu seluruh segmen jatuh ke satu baris. Cek `speakers.json` setelah dijalankan: tidak ada baris yang rentangnya menelan baris tetangga.
28. **Loupe menutupi targetnya sendiri** (20: loupe level di 19,3 dtk duduk tepat di atas baris "Level 11 - Tetua" yang diperbesarnya): sejak 20 `frames --marks` melaporkan `MARK! ... the loupe sits on top of its own target` kalau titik target di ponsel jatuh di dalam kotak loupe. Taruh loupe di sisi ponsel yang kosong, garis emasnya menyambung ke target.
29. **Barisan `tick` (roller, penghitung) = satu momen SFX.** Sampai 20, 24 tick roller gelar dihitung 24 cue, jadi `SFX_MAX_PM` membuang pop dan blip lain. Sejak 20 `cap_cues` dan laporan `assemble.py` (`sfx: N cues, M moments`) menghitung barisan tick (jarak di bawah 0,4 dtk) sebagai satu momen; patokan 25 sampai 40 per menit memakai angka momen.

## Audit motion designer sosmed (wajib, mulai episode 16)
Audit 14 dan 15 v1 dari sudut pandang animator motion graphic untuk TikTok, Reels, dan Shorts (2026-12-22, permintaan Tuan sebelum produksi 16). Gerak, suara, area aman, dan QA sudah rapi. Kelemahannya ada di komposisi: layar terasa **kecil, sama, dan dimenangkan presenter**. Di feed, penonton memutuskan dari bentuk besar dan kontras dalam setengah detik, bukan dari detail. Angka di bawah diukur dengan `engine/comp_audit.py` (frame 60 persen tiap adegan dari mp4 akhir).

| Ukuran | 14 v1 | 15 v1 | Target |
|---|---|---|---|
| Isi zona konten (y 470 sampai 1140), median | 22 % | 27 % | min 30 %, tiap adegan min 20 % |
| Adegan dengan isi di bawah 20 % | 8 dari 18 | 6 dari 16 | 0 (kecuali `--sparse` yang disengaja) |
| Presenter lebih berat dari isi (piksel, lebih dari 1,5x) | 11 dari 18 | 6 dari 16 | maks separuh adegan |
| Tata letak standar (judul + isi + presenter bawah) | 16 dari 18, 8 berturut-turut | 13 dari 16, 5 berturut-turut | maks separuh, maks 3 berturut-turut |
| Latar | navy di 17 dari 18 | navy di 15 dari 16 | min 3 keluarga warna, tidak ada yang lebih dari 60 % |
| Frame zona konten kosong (kebanyakan di potongan) | 7,7 %, 5 rentang 0,3 sampai 2,1 dtk | 1,9 % | maks 3 %, tanpa rentang 0,3 dtk |
| Transisi `match` / dibawa objek | 2 | 1 | min 3 |
| `POPOUT`, close-up presenter | 0 | 0 | min 1 close-up di lelucon |

Aturan "Variasi tata letak" (Anti-diam 7) dan "Naskah warna per babak" (Disiplin 7) sudah ada sejak 09 dan 13, tapi tidak pernah dijalankan karena tidak ada alat dan tidak ada kolomnya di naskah. Sekarang keduanya punya kolom wajib di tabel visual dan diukur.

**A. Hook = poster (detik 0 sampai 2)**
1. **Frame 0 dibaca sebagai thumbnail autoplay:** satu subjek besar (min 50 persen lebar aman, sekitar 480 px) yang sedang bergerak, ekspresi kuat (`shock`/`laugh`, bukan `think` atau `arms` yang tenang), dan teks hook 3 sampai 6 kata ukuran hero 78 sampai 90 px. 14 dan 15 dibuka dengan duo yang tenang + gelembung 16 kata 38 px: terlalu kecil dan terlalu banyak dibaca.
2. **Teks hook kinetik:** kata muncul satu per satu sinkron `asr.json` (pop 0,12 dtk per kata), kata kunci kuning dan 10 persen lebih besar. Ini wajib di hook, bukan lagi saran di "Motion tambahan". Gelembung lawan bicara di 2 detik pertama maksimal 6 kata (atau tanpa gelembung); kalimat lengkapnya tampil di caption lewat `CAP_KEEP=[t]` (waktu di dalam baris itu; tanpa knob, baris lawan tidak ber-caption).

**B. Skala: isi yang menang, bukan presenter**
3. **Satu hero per adegan** dengan lebar min 60 persen lebar aman (sekitar 560 px, di bawah y 840 tetap maks 680 px) atau isi zona min 30 persen. Elemen pendukung min 120 px. Ikon 110 px yang melayang sendirian di ruang navy (14: ikon toko, kartu akun developer) terbaca kosong di HP.
4. **Bobot presenter dikendalikan:** di adegan yang isinya padat (rekaman, kartu bukti) pakai `PIP`, atau presenter keluar layar 1 sampai 2 adegan per video. Presenter tetap penuh di dialog, lelucon, dan seruan. Ukuran presenter v5 tidak diubah tanpa izin Tuan.
5. **Teks yang digambar sendiri min 28 px** (label kartu, sub-chip, catatan), teks kunci min 40 px. Helper engine yang masih di bawah itu: `card()`, `header()`, `teaser()`, `repo_card2()` (22 sampai 26 px). Naikkan di pass engine berikutnya bersama cek still 12 (antrean, sama seperti "Pelajaran 14 dan 15" poin 18).

**C. Tata letak bergilir (kolom "Tata letak" di tabel visual, wajib)**
6. Setiap beat diberi satu kode. Tidak ada kode yang dipakai lebih dari 3 kali berturut-turut, dan `L1` maksimal separuh adegan:
   - `L1` standar: judul + chip + isi + presenter bawah.
   - `L2` layar penuh: satu hero mengisi y 300 sampai 1130, tanpa judul, presenter `PIP` atau keluar.
   - `L3` kinetik: 1 sampai 3 kata 110 sampai 160 px di tengah (seruan, angka, istilah). Boleh `--sparse`.
   - `L4` split: dua panel kiri-kanan atau atas-bawah (sebelum/sesudah, A lawan B).
   - `L5` close-up: wajah karakter besar (bust skala lebih besar, tanpa isi), maks 1,2 dtk, untuk punchline atau reaksi.
   - `L6` UI zoom: potongan rekaman/screenshot diperbesar 2 sampai 3 kali sampai elemen yang disebut jadi hero (teks UI min 36 px). Kalau sumbernya kecil (384 px), elemen kuncinya digambar ulang tajam (Disiplin 6).

**D. Warna per babak (kolom "Warna" di tabel visual, wajib)**
7. Latar dipilih dari emosi beat lewat `bg4(g,mode)`: `navy` (menjelaskan, default), `teal` (solusi, berhasil, harapan), `plum` (cerita, fakta, istilah), `maroon` (masalah, tegang, takut), `sun` (penutup, CTA). Keempat mood gelap memakai tekstur latar yang sama (grid kanvas `BG_GRID='lines'` sejak 16, lihat `skill/visual.md` "Tekstur latar") dan kecerahan yang mirip, jadi teks putih, chip kuning, dan caption tetap kontras. Minimal 3 keluarga per video, tidak ada yang lebih dari 60 persen adegan. Pergantian warna sekaligus menjadi interupsi pola tiap 8 sampai 10 detik.

**E. Potongan tanpa lubang**
8. **Masuk menumpuk keluar:** hero adegan baru mulai masuk paling lambat 0,1 dtk sebelum transisi selesai, jadi zona konten tidak pernah kosong lebih dari 0,2 dtk di luar `HOLD`. 14 punya lubang 2,1 dtk (54,9 sampai 57,0) dan empat lubang 0,4 sampai 1,6 dtk; 15 sekali 0,3 dtk saat `stack`.
9. **Judul berganti, bukan berkedip:** kalau topiknya bersambung, judul lama menggeser keluar ke atas sementara judul baru masuk dari bawah (0,25 dtk) atau hanya kata yang berbeda yang berganti. Hilang lalu muncul di setiap potongan = 15 sampai 17 kedipan per video.
10. **Min 3 transisi yang dibawa objek** (`match`, objek berkelana, ponsel jadi kartu) per video, direncanakan di kolom Transisi dengan nama objeknya.

**F. Uji tanpa suara**
11. Sebagian besar penonton Reels dan Facebook menonton tanpa suara. Lembar kontak harus bisa diikuti dari judul + caption + visual saja: setiap adegan punya kata kunci di layar, seruan punya chip, dan jawaban hook tampil sebagai teks.

**Status kode (2026-12-22):** sudah ada: `bg4` mood `teal`/`plum`/`maroon`, `comp_audit.py`, `PIP`, `DUO`, `bigchip`, `htxt`, `kinetic()` (huruf jatuh satu per satu, 1 baris), `CAP_KEEP`. Dibuat saat produksi 16: `kwords(im,rows,cx,y,sz,g,keys)` (teks hook per kata, waktu dari `wt()`, kata kunci kuning 10 persen lebih besar, A2), `closeup(im,c,kind,g,t0,t1)` (`L5`, kepala karakter besar, maks 1,2 dtk; keluarkan karakter itu dari `DUO` selama close-up supaya tidak tampil dobel), `hswap(im,[(t,teks,sz),...],cx,y,g)` (judul berganti geser, E9). Dipindah ke engine saat produksi 18 (pemakaian ketiga): `finger_at(im,px,py,g,t)` (jari telunjuk mengetuk titik KANVAS di UI yang digambar ulang, plus cue `tap`), `panel(im,cx,y0,w,h,g,t0,fill=,line=)` (kartu kaca pop dari bawah; isi sedikit lebih terang dari aplikasi, mis. `(36,58,128,236)`, supaya `comp_audit` menghitungnya sebagai isi di latar plum/navy), `ctag(im,txt,cx,cy,g,t0)` (pil teks berpusat). Belum ada: knob `NOPRES` (16 memakai `PIP` untuk adegan tanpa presenter) dan font helper min 28 px (B5).

**Catatan 16 (dari produksi):** `comp_audit` mengukur isi sebagai beda piksel dari latar (DIFF 60), jadi rekaman aplikasi bertema gelap dan UI gelap yang digambar ulang terbaca "isi kecil" walau heronya besar. Kartu yang digambar ulang dibuat sedikit lebih terang dari aplikasi + garis tepi tipis supaya terbaca di grid; sisa WARN di adegan rekaman gelap dijelaskan di komentar `render_video.py` (G). Properti `phone` adalah ikon gagang telepon, bukan HP: untuk HP pakai `smartphone` (lebar w, tinggi 2w).

**G. Cara cek (wajib, sebelum render penuh dan sebelum serah)**
- Sebelum render penuh: `$P work/scripts/render_video.py frames $($P ../../engine/comp_audit.py times)` (tanpa `--guides`), lalu `$P ../../engine/comp_audit.py stills [--sparse i,j]`.
- Setelah `assemble.py`: `$P ../../engine/comp_audit.py "work/Nama.mp4"` (file tanpa caption), termasuk pindai frame kosong 10 fps.
- Semua `WARN` diperbaiki, atau alasannya ditulis di komentar adegan (mis. `L3` kinetik = `--sparse`). Alat ini tidak menggantikan mata: lembar kontak tetap diperiksa ("Pelajaran 14 dan 15" poin 11).

## Retro per episode (wajib, sejak 20)
Permintaan Tuan (2026-12-23): setiap video selesai, skill ikut naik kelas. Sampai 20 alur kerja berhenti di "serahkan video", jadi perbaikan yang dikerjakan tangan selama produksi (audit gagal, cacat yang ketahuan di lembar kontak) hilang bersama sesinya dan terulang di episode berikutnya. Retro adalah langkah 8 alur kerja `SKILL.md`: dikerjakan di sesi produksi yang sama, setelah QA PASS, sebelum sesi ditutup.

1. **Kumpulkan** setiap perbaikan selama produksi: baris `UNSAFE`/`CAPTION`/`MARK?`/`MARK!`, `WARN` `comp_audit.py` dan QA, cacat yang terlihat di still atau mp4, perintah yang gagal, dan langkah yang diulang lebih dari sekali.
2. **Beri setiap item satu tindakan**, tidak ada item tanpa tindakan:
   - **Alat** (pilihan utama kalau bisa diukur): cek baru di `--marks`, `comp_audit.py`, `qa.py`, atau `check_narasi.py`, atau helper engine yang membuat kesalahan itu mustahil. Uji ceknya pada kasus aslinya (harus menyala) dan pada episode yang bersih (tidak menyala), lalu cek still 12.
   - **Aturan**: poin baru atau perluasan poin lama di `skill/*.md` yang sesuai, plus satu baris checklist `SKILL.md` kalau wajib. Poin lama yang terulang diperluas, bukan ditulis ulang.
   - **Sudah ditangkap alat**: cukup dicatat. Alatnya bekerja; tidak perlu aturan baru.
3. **Cek antrean helper** ("Pelajaran 14 dan 15" poin 18 dan helper lokal episode lain): helper yang dipakai lagi di episode ini dipindah ke engine sekarang.
4. **Catat satu pola yang berhasil** (adegan, transisi, lelucon visual, cara membuktikan klaim) yang layak dipakai lagi, di file rujukan yang sesuai. Retro bukan hanya daftar bug.
5. **Tulis hasilnya** sebagai tabel "Retro produksi" di `videos/NN_slug/narasi.md` (item, tindakan, file), lalu commit terpisah `Skill: retro NN ...` sebelum sesi ditutup. Video tidak dirender ulang karena retro; perubahan engine yang mengubah data episode (mis. `sfx.json`) dikembalikan ke versi yang dipakai video.
6. **Setelah posting** (data dari Tuan: tayangan, retensi 3 detik, rata-rata durasi tonton, komentar teratas): isi "Catatan untuk episode berikutnya" di `narasi.md` episode itu. Pola yang muncul di 2 episode atau lebih naik menjadi aturan di `skill/retensi.md` atau `skill/narasi.md`.
