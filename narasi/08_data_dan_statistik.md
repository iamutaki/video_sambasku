---
episode: 08_data_dan_statistik
judul: "Data & Statistik: kecamatan terpadat di Sambas"
fitur: Data & Statistik (Eksplorasi + tab kecamatan), sumber Open Data Sambas
tanggal: 2026-12-21
durasi_detik: 122.85 (narasi gabungan 25 klip ElevenLabs + jeda untuk suara penonton)
jumlah_kata: 230
tempo_kata_per_detik: (isi setelah voice jadi)
audio: videos/08_data_dan_statistik/input/narasi_08.wav (gabungan klip di input/ElevenLabs_Creative_Agent_Generations; per pembicara di work/voice_main.wav dan work/voice_lawan.wav)
video: videos/08_data_dan_statistik/work/SambasKu Data dan Statistik v1.mp4 (+ captions, cover)
backsound: (belum)
status: video jadi v1
---

# Data & Statistik: kecamatan terpadat di Sambas

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator (presenter). `PENONTON:` = suara kerumunan (efek, tidak dibaca narator, tidak dihitung kata). `TOKOH2:` = tetua berpeci (nama menunggu Tuan; sementara dipanggil "Wak"). Hook (baris 1-4) wajib bikin penasaran di detik 1-3.

Lima ratus lima puluh sembilan orang, dalam satu kilometer persegi!
Ada kecamatan di Sambas sepadat itu. Ada juga yang cuma empat puluh tujuh.
TOKOH2: Ape ye? Yang padat pasti kecamatan Sambas!
Eits, balom tantu, Wak! Jawabannye di akhir video.

Warga Sambas sekalian, angka seperti ini sekarang ada di SambasKu, di fitur Data dan Statistik!
Caranya gampang. Buka Eksplorasi, lalu ketuk Data dan Statistik.
Ada data kabupaten dan kecamatan. Data desa menyusul kalau datanya sudah siap.
Mau lihat satu kecamatan saja? Buka Wilayah, pilih kecamatannya, lalu tab Data dan statistik.

Datanya dari mana? Dari Open Data Sambas, portal Satu Data milik Pemkab Sambas.
Di sana ada empat ratus set data, dari kesehatan, ekonomi, sampai kependudukan!
TOKOH2: Tapi data pemerintah ye banyak inyan, paning kamek bacenye.
INAMA SYUDUDU!
PENONTON: Ooooh!
Di SambasKu, angkanya langsung jadi grafik.
Pilih tampilannya: garis, batang, atau tabel. Ketuk grafiknya untuk ganti tahun.
Mau cek perbedaan? Bandingkan sampai tiga kecamatan dalam satu grafik!
TOKOH2: Jadi usah bedabat di warong kopi agek, mane yang paling ramai!
Setiap data mencantumkan sumbernya. Ketuk, langsung buka situs aslinya.
Data lain sedang kami gali, supaya sumbernya valid.

Nah, jawaban tadi: kecamatan terpadat itu Pemangkat!
PENONTON: Wooow!
Yang paling lowong, Paloh. Bedanya hampir dua belas kali lipat!
Kecamatan Sambas sendiri? Dua ratus tujuh puluh empat.
Data ternyata seru, BETUL APA BETUL?
PENONTON: BETULLL!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cek data kecamatanmu di SambasKu, Eksplorasi, lalu Data dan Statistik.
Kecamatanmu padat atau lowong? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Pakai **Text to Dialogue** (Eleven v3) dengan dua suara: narator = suara yang sama dengan 03 sampai 07; TOKOH2 = suara tetap baru (Voice Design: *older Malay man from Sambas, West Kalimantan, warm and slightly raspy, playful village elder, speaks Sambas Malay with a strong Sambas accent, dry studio recording*). Kalau Text to Dialogue tidak tersedia, generate per pembicara lalu gabungkan, dan simpan juga file per pembicara di `input/`.

Presenter **menggebu-gebu** (lihat `SKILL.md` "Presenter bersemangat"): stability "Creative" kalau masih datar, tempo cepat di bagian fitur, turun sedikit di jawaban hook supaya puncaknya terasa. Baris TOKOH2, dan balasan narator "Eits, balom tantu, Wak!", wajib logat Sambas: baca persis sesuai ejaan Tuan (*bacenye*, *Jawabannye*, *agek*, *mane*), konsonan tegas. **Baris `PENONTON:` tidak ikut di blok dialog**: setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik) untuk jawaban penonton "BETULLL!", setelah INAMA, PEMANGKAT, dan KEPROK cukup baris kosong. Suara penontonnya dibuat terpisah (blok di bawah).

```
Narrator: [excited] LIMA RATUS LIMA PULUH SEMBILAN orang, dalam satu kilometer persegi!
Narrator: [energetic] Ada kecamatan di Sambas sepadat itu. [teasing] Ada juga yang cuma EMPAT PULUH TUJUH.
Tokoh2: [Sambas Malay accent] [confident] Ape ye? Yang padat pasti kecamatan Sambas!
Narrator: [Sambas Malay accent] [playfully] Eits, balom tantu, Wak! [curious] Jawabannye di akhir video.

Narrator: [warmly] Warga Sambas sekalian, [excited] angka seperti ini sekarang ada di SambasKu, di fitur DATA DAN STATISTIK!
Narrator: [energetic] Caranya gampang. Buka Eksplorasi, lalu ketuk Data dan Statistik.
Narrator: [cheerful] Ada data kabupaten dan kecamatan. [friendly] Data desa menyusul kalau datanya sudah siap.
Narrator: [energetic] Mau lihat satu kecamatan saja? Buka Wilayah, pilih kecamatannya, lalu tab Data dan statistik.

Narrator: [curious] Datanya dari mana? [proud] Dari Open Data Sambas, portal Satu Data milik Pemkab Sambas.
Narrator: [excited] Di sana ada EMPAT RATUS set data, dari kesehatan, ekonomi, sampai kependudukan!
Tokoh2: [Sambas Malay accent] [complaining] Tapi data pemerintah ye banyak inyan, paning kamek bacenye.

Narrator: [dramatic] INAMA SYUDUDU!


Narrator: [excited] Di SambasKu, angkanya langsung jadi GRAFIK.
Narrator: [energetic] Pilih tampilannya: garis, batang, atau tabel. Ketuk grafiknya untuk ganti tahun.
Narrator: [enthusiastic] Mau cek perbedaan? Bandingkan sampai TIGA kecamatan dalam satu grafik!
Tokoh2: [Sambas Malay accent] [laughs] Jadi usah bedabat di warong kopi agek, [teasing] mane yang paling ramai!
Narrator: [reassuring] Setiap data mencantumkan sumbernya. Ketuk, langsung buka situs aslinya.
Narrator: [sincere] Data lain sedang kami gali, supaya sumbernya valid.

Narrator: [excited] Nah, jawaban tadi: kecamatan terpadat itu... PEMANGKAT!

Narrator: [storytelling] Yang paling lowong, Paloh. [excited] Bedanya hampir DUA BELAS kali lipat!
Narrator: [teasing] Kecamatan Sambas sendiri? Dua ratus tujuh puluh empat.
Narrator: [playfully] Data ternyata seru, BETUL APA BETUL? [long pause]


Narrator: [shouting] KEPROK ATUH!


Narrator: [energetic] Cek data kecamatanmu di SambasKu, Eksplorasi, lalu Data dan Statistik.
Narrator: [curious] Kecamatanmu padat atau lowong? [cheerful] Tulis di komentar ya!
```

### Suara penonton (ElevenLabs Sound Effects)
Generate terpisah (bukan di dialog), unduh, simpan dengan nama persis ini di `asset_library/sfx/samples/`. `sfx.py` otomatis memakainya menggantikan suara sintetis. Paling bagus: rekam 5 sampai 10 teman berteriak bersama untuk "BETULLL!" supaya berlogat Sambas.

| File | Momen | Prompt |
|---|---|---|
| `crowd_betul.mp3` | setelah "BETUL APA BETUL?" | *Large excited crowd of Indonesian people shouting "Betul!" together in unison, the last syllable stretched long "betuuul!", very energetic like a rally audience answering a host, about 2 seconds, dry, no music* |
| `crowd_ooh.mp3` | setelah "INAMA SYUDUDU!" | *Audience gasping "ooooh" together at a surprising twist, 1.5 seconds, dry, no music* |
| `crowd_wow.mp3` | setelah "PEMANGKAT!" | *Big audience going "woooow" in amazement together, impressed, 2 seconds, dry, no music* |
| `crowd_cheer.mp3` | setelah "KEPROK ATUH!" | *Crowd cheering and applauding wildly, hyped, 3 seconds, dry, no music* |
| `crowd_laugh.mp3` (opsional) | setelah celetukan warung kopi | *Studio audience laughing heartily at a joke, 2 seconds, dry, no music* |

## Struktur dan visual (rencana)
Aset yang tersedia (folder `videos/08_data_dan_statistik/`, semua 589x1280 kecuali web): `mobile_home_eksplorasi`, `mobile_listing_data_dan_statistik`, `mobile_select_kecamatan_if_type_kecamatan`, `mobile_sample_data_dan_statistik` (infografis penduduk 2025), `mobile_sample_line_chart`, `mobile_sample_vertical_chart`, `mobile_sample_compare_kecamatan`, `mobile_line_chart_compare_kecamatan`, `mobile_line_chart_line_chart_kecamatan`, `mobile_sample_cluster_kecamatan` (peta kecamatan), `mobile_sample_kecamatan_selected`, `mobile_kecamatan_profile`, `mobile_kecamatan_data_statistik`, `web_about_open_data`, `web_listing_open_data`. Presenter + tokoh kedua (`t2_*`), peta GADM.

Kolom **Transisi** dan **Penonton** mengikuti `SKILL.md` ("Transisi bervariasi", "Suara penonton"): tidak ada jenis transisi yang sama berturut-turut, sekitar sepertiga potongan tanpa whoosh.

| # | Kalimat | Visual | Transisi masuk | Suara/penonton |
|---|---|---|---|---|
| 1-2 | Lima ratus lima puluh sembilan orang ... cuma empat puluh tujuh. | Frame 0: peta kecamatan GADM, satu kecamatan menyala ungu dengan angka "559" menghitung naik cepat; lalu satu kecamatan hijau "47". Nama kecamatan DISEMBUNYIKAN ("?") supaya loop terbuka | (awal) | tick hitung + `pop` |
| 3 | TOKOH2: Ape ye? Yang padat pasti kecamatan Sambas! | Tokoh kedua masuk dari kiri bawah (`t2_point`, pegang mikrofon), gelembung ucapan berlabel "Wak"; pin di kecamatan Sambas | `cut` | reaksi presenter `confused` |
| 4 | Eits, balom tantu, Wak! Jawabannye di akhir video. | Presenter `point`, `teaser` "jawabannya di akhir video" | - | `boing` kecil |
| 5 | Warga Sambas sekalian ... Data dan Statistik! | Ponsel lebar `mobile_home_eksplorasi`, ubin Data & Statistik disorot | `whip` | `chime` |
| 6 | Buka Eksplorasi, lalu ketuk Data dan Statistik. | Jari ketuk ubin, lalu `zoom` menembus ke `mobile_listing_data_dan_statistik` | `zoom` | tap + `zoomin` |
| 7 | Ada data kabupaten dan kecamatan. Data desa menyusul ... | Filter Semua/Kabupaten/Kecamatan disorot bergantian; chip Desa diberi label "segera" | - | blip |
| 8 | Buka Wilayah, pilih kecamatannya, lalu tab Data dan statistik. | `mobile_sample_cluster_kecamatan` (peta) -> `mobile_sample_kecamatan_selected` (Jawai) -> `mobile_kecamatan_data_statistik`, jari mengetuk tiap langkah | `stack` (tiga layar menumpuk) | tap x3 |
| 9-10 | Datanya dari mana? ... empat ratus set data ... | `web_about_open_data` lalu `web_listing_open_data` dalam bingkai browser; chip "400 set data" + chip kategori (Kesehatan 228, Pemerintahan 58, Ekonomi 27) | `sweep` | `chime` di "400" |
| 11 | TOKOH2: Tapi data pemerintah ye banyak inyan, paning kamek bacenye. | Tokoh kedua `t2_think`, tumpukan tabel abu-abu jatuh di sekelilingnya (ilustrasi), gelembung ucapan | `dip` (layar meredup) | `riser` |
| 12 | INAMA SYUDUDU! | `bigchip` + reaksi `shock`; tabel abu-abu pecah jadi garis grafik berwarna | `glitch` | `impact` + `crowd_ooh` |
| 13-14 | Di SambasKu, angkanya langsung jadi grafik ... ganti tahun. | `mobile_sample_line_chart` -> `mobile_sample_vertical_chart` (tab Garis/Vertikal Bar disorot, jari ketuk), lalu ketuk grafik: panel "Tahun 2025" | `match` (garis grafik dari adegan 12 jadi grafik di ponsel) | tap |
| 15 | Mau cek perbedaan? Bandingkan sampai tiga kecamatan dalam satu grafik! | `mobile_sample_compare_kecamatan` (Jawai vs Pemangkat), chip "maks. 3 kecamatan" | `whip` | `pop` |
| 16 | TOKOH2: Jadi usah bedabat di warong kopi agek, mane yang paling ramai! | Tokoh kedua `t2_open` + POPOUT presenter tertawa | `cut` | `crowd_laugh` (kalau ada sampel) atau `scratch` |
| 17-18 | Setiap data mencantumkan sumbernya ... sedang kami gali | `mobile_line_chart_line_chart_kecamatan`: kartu Sumber "Open Data Sambas" disorot, jari ketuk; chip "data lain menyusul" | `sweep` | tap |
| 19 | Nah, jawaban tadi: kecamatan terpadat itu... Pemangkat! | Kembali ke peta hook: "?" di kecamatan ungu terbuka jadi "PEMANGKAT 559" | `dip` | `riser` lalu `crowd_wow` |
| 20 | Yang paling lowong, Paloh. Bedanya hampir dua belas kali lipat! | "PALOH 47" terbuka; dua batang dibandingkan, label "x12" | - | `chime` |
| 21 | Kecamatan Sambas sendiri? Dua ratus tujuh puluh empat. | Pin Sambas "274", tokoh kedua `confused` (tebakannya meleset) | `cut` | `crickets` pendek |
| 22 | Data ternyata seru, BETUL APA BETUL? + PENONTON: BETULLL! | Chip putih BETUL APA BETUL + gelembung "?", lalu jeda 1 dtk: chip "BETULLL!" bergetar dengan siluet kerumunan | - | `crowd_betul` |
| 23 | KEPROK ATUH! | Chip besar, presenter + tokoh kedua lompat (`jump` / chibi cheer keduanya) | `stack` | `crowd_cheer` |
| 24-25 | Cek data kecamatanmu ... Tulis di komentar ya! | Kartu CTA dengan ponsel `mobile_listing_data_dan_statistik` + kartu komentar sampai frame terakhir | `iris` | swell |

Interupsi pola: adegan 3, 11, 16, 21 (tokoh kedua masuk) memecah ritme layar ponsel kira-kira tiap 15 sampai 25 detik.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Kepadatan penduduk 2025: Pemangkat 559 jiwa/km² (tertinggi), Paloh 47 jiwa/km² (terendah), Kecamatan Sambas 274 jiwa/km²; 559/47 = 11,9 (hampir 12 kali) | Infografis "Data Penduduk Kabupaten Sambas Tahun 2025" (sumber BPS Kab. Sambas, desain Bidang Statistik dan Persandian Diskominfo), [opendata.sambas.go.id/Informasi/InfografisDetail/29](https://opendata.sambas.go.id/Informasi/InfografisDetail/29); tampil juga di aplikasi (`mobile_sample_data_dan_statistik.jpg`) |
| Fitur dibuka dari Eksplorasi -> Data & Statistik, dan dari Wilayah -> kecamatan -> tab "Data & statistik" | screenshot `mobile_home_eksplorasi`, `mobile_kecamatan_data_statistik`; kode `mobile/lib/features/explore/presentation/pages/data_statistik_hub_page.dart`, `region_detail_page.dart` |
| Filter Semua / Kabupaten / Kecamatan / Desa; subjudul "Angka dan data kabupaten, kecamatan, dan desa" | `mobile_listing_data_dan_statistik`; ARB `exploreCategoryDataStatistikSubtitle` |
| Data desa menyusul | arahan Tuan (2026-12-21): desa ditambah kalau ada data yang bisa diolah |
| Tampilan grafik: Garis, Horizontal Bar, Vertikal Bar, Tabel (dan Lingkaran untuk sebagian data); "Tap chart untuk ganti Tahun" | screenshot `mobile_sample_line_chart`, `mobile_sample_vertical_chart`; ARB `regionStatisticChartType*`, `regionStatisticTapHint` |
| Bandingkan sampai 3 kecamatan dalam satu grafik | `region_statistic_detail_page.dart` (`_maxCompareRegions = 3`); ARB `regionStatisticCompareSheetHint`; `mobile_sample_compare_kecamatan` |
| Setiap statistik punya kartu Sumber yang bisa dibuka di browser dalam aplikasi | screenshot kartu "Sumber: Open Data Sambas"; ARB `regionStatisticSourceSheetBody` |
| Open Data Sambas: portal Satu Data Kabupaten Sambas, dikelola Bidang Statistik dan Persandian Diskominfo; data bisa diunduh XLSX/CSV dan lewat API; terhubung ke Satu Data Indonesia (data.go.id) | [opendata.sambas.go.id/Informasi/Tentang](https://opendata.sambas.go.id/Informasi/Tentang), beranda portal |
| 400 set data (beranda: "400 Daftar Data Set", 49.646 detail data terpublikasi); kategori antara lain Kesehatan 228, Pemerintahan 58, Ekonomi 27, Kependudukan 12 | [opendata.sambas.go.id](https://opendata.sambas.go.id/) (dicek 2026-12-21), `web_listing_open_data.png` |
| Data lain sedang digali supaya sumbernya valid | arahan Tuan |

## Catatan riset
- **Galing di infografis:** infografis BPS/Diskominfo menulis "Galing" dua kali di kolom terendah (54 dan 62). Karena itu naskah hanya memakai Pemangkat (559), Paloh (47), dan Sambas (274), yang tidak ambigu.
- **Angka 400 set data** berubah seiring waktu; cek ulang di beranda portal sebelum posting.
- **Logo dan nama Open Data Sambas** tampil sebagai kredit sumber (seperti di aplikasi), bukan seolah-olah video ini dari Pemkab. Video tetap bermerek SambasKu.
- **Baris berbahasa Sambas sudah dikoreksi Tuan** (2026-12-21): TOKOH2 "Ape ye? Yang padat pasti kecamatan Sambas!", "Tapi data pemerintah ye banyak inyan, paning kamek bacenye.", "Jadi usah bedabat di warong kopi agek, mane yang paling ramai!", dan balasan narator ikut berlogat Sambas: "Eits, balom tantu, Wak! Jawabannye di akhir video." Ejaan ini dipakai persis (akhiran *-nye*, *-e*), jangan dibakukan.
- **Data di aplikasi saat ini** (dari screenshot): Data Penduduk Kabupaten 2025, Kondisi Jalan 2025, Perhotelan, Fakir Miskin, Akta Perceraian per kecamatan, Penduduk menurut jenis kelamin per kecamatan. Naskah sengaja tidak menyebut jumlah pasti karena terus bertambah.

## Pola yang dipakai
- **Hook (detik 0-3):** angka mengejutkan ("559 orang dalam satu kilometer persegi") + tebakan salah tokoh kedua, jawabannya ditahan sampai akhir (open loop), lalu ditutup lewat peta yang sama.
- **Dua suara (episode pertama):** 3 giliran TOKOH2: tebakan di hook ("pasti kecamatan Sambas", lalu dijawab Kecamatan Sambas 274 di akhir), keberatan sebelum `INAMA SYUDUDU!`, celetukan punchline. Masing-masing 1 baris; narator membalas hook dengan logat Sambas.
- **Seruan:** `INAMA SYUDUDU!` satu kali (tabel membingungkan -> grafik), `BETUL APA BETUL?` dijawab penonton, `KEPROK ATUH!` sebelum CTA.
- **Penonton:** 4 suara (`crowd_ooh`, `crowd_wow`, `crowd_betul`, `crowd_cheer`) + tawa opsional.
- **Kejujuran sumber:** menyebut asal data dan bahwa data lain masih digali.

## Catatan untuk episode berikutnya
- (isi setelah voice dan video jadi)

## Catatan produksi v1 (2026-12-21)

- **Peran ditukar (permintaan Tuan):** presenter = tetua berpeci (tokoh2, pose `t2_*`), membawakan semua baris narator; lawan bicara = presenter SambasKu biasa, membawakan 3 baris TOKOH2. Catatan naskah: presenter tua kini memanggil lawan yang lebih muda "Wak"; kalau terasa janggal, ganti sapaan itu di episode berikutnya.
- **Audio:** 25 klip per baris dari ElevenLabs, digabung dengan jeda (1,0 dtk setelah PEMANGKAT, 1,6 dtk setelah BETUL APA BETUL, 1,1 dtk setelah KEPROK). Waktu kata: Whisper per kata dipetakan ke baris dan dijepit ke rentang klip (`work/speakers.json`).
- **Transisi:** cut, whip, zoom, sweep, dip, cut, glitch, whip, stack, zoom, iris, cut, stack (13 potongan, tidak ada jenis berturut-turut, sweep 1 kali).
- **Suara penonton (rekaman Tuan di `asset_library/sfx/samples/`):** ooh 61,6 (INAMA), laugh 82,4 (warung kopi), wow 96,45 (PEMANGKAT), betul 109,3, cheer 110,95 (KEPROK). `crowd_ooh` dan `crowd_woow` file yang sama; `crowd_betul` (6 dtk) dipotong 1,9 dtk setelah puncak.
- **QA:** 1080x1920, 30 fps, 122,85 dtk, -14,0 LUFS, true peak -1,1, tanpa sunyi dan frame hitam. Caption: 191 dari 230 kata cocok langsung dengan Whisper.
