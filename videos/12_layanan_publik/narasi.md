---
episode: 12_layanan_publik
judul: "Nomor ambulans di Sambas? Masih kosong, kamu bisa bantu isi"
fitur: Layanan Publik (nomor ambulans dan pemadam per kecamatan) + Usulkan nomor layanan
tanggal: 2026-12-22
durasi_detik: 75.08 (satu file gabungan ElevenLabs, jeda penonton disisipkan: 0,7 dtk setelah INAMA, 1,4 dtk setelah BETUL, 0,9 dtk setelah KEPROK)
jumlah_kata: 153
tempo_kata_per_detik: 2.0 (153 kata / 75 dtk termasuk jeda penonton)
audio: videos/12_layanan_publik/input/narasi_12_jeda_penonton.wav (asli: input/asli/, per pembicara di work/voice_main.wav dan work/voice_lawan.wav, dipecah speakers.py)
video: videos/12_layanan_publik/work/SambasKu Layanan Publik.mp4 (+ captions, cover)
backsound: kapal_belon.mp3 (izin: lagu daerah publik, ditetapkan Tuan)
presenter: gufron
lawan: napi
status: video jadi
---

# Nomor ambulans di Sambas? Masih kosong, kamu bisa bantu isi

Fitur Layanan Publik di tab Eksplorasi: nomor darurat ambulans dan pemadam kebakaran per kecamatan. Rekaman Tuan (`videos/12_layanan_publik/*.mp4`) menunjukkan daftar pemadam kebakaran sudah terisi belasan pos, tapi filter **Ambulan** masih "Belum ada nomor yang cocok". Kekosongan itu jadi drama episode ini, dan ujungnya ajakan: kamu bisa bantu isi.

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter**. Baris `NAPI:` = lawan bicara (logat Sambas). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

NAPI: Wak! Ade urang pengsan di depan rumah! Nomor ambulans berape?!
Tenang, ada di SambasKu: Layanan Publik.
Pilih Ambulan, lalu...
Sian data ambulan, Wak.
DEMNNNN BRO!!!!

Kalau darurat, telepon 119 dulu: gratis, dari HP mana saja.
Tapi nomor ambulans terdekat di kecamatan kite? Masih kosong.

NAPI: Jadi aplikasi itok kosong melompong, Wak?
INAMA SYUDUDU!
PENONTON: Ooooh!
Pemadam kebakaran sudah terisi belasan pos, dari Paloh sampai Semparuk.
Ketuk nomornya, langsung menelepon. Ada WhatsApp-nya juga.
Semuanya diusulkan warga, dan nama pengusulnya tercatat di sana.

Ambulans tinggal menunggu kamu.
Di Layanan Publik, ketuk Usulkan.
Pilih kategori Ambulan, pilih kecamatan, tulis nama instansinya.
Masukkan nomornya. Boleh sampai lima nomor, lengkap dengan keterangan, misalnya shift malam.
Pencet Kirim usulan.
Tim SambasKu memeriksa, lalu nomormu tayang untuk semua warga.
Satu nomor dari kamu, bisa jadi penolong orang lain.
BETUL APA BETUL?
PENONTON: BETULLL!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Yuk, lengkapi Layanan Publik bersama SambasKu.
Kamu tahu nomor ambulans di kecamatanmu? Usulkan, lalu tulis nama kecamatannya di komentar ya!

## Naskah untuk ElevenLabs
Generate per baris seperti 09 sampai 11. **Narrator** = suara narator yang sama dengan 03 sampai 11, dibawakan Gufron di layar. **Napi** = suara tetap Napi (belum dipilih Tuan, lihat tabel "Suara karakter" di `skill/karakter.md`; dipakai juga di 10). Presenter menggebu-gebu, tapi baris 119 dibaca **tenang dan jelas** (informasi keselamatan). `DEMNNNN BRO!!!!` diucapkan Gufron, kesal campur kaget setelah membaca layar kosong; panjangkan "DEMNNNN". Baris Napi berbahasa Sambas dengan bunyi é. Baris `PENONTON:` tidak masuk dialog: setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik), setelah INAMA dan KEPROK cukup baris kosong.

```
Napi: [Sambas Malay accent, pronounce e as é] [panicked] [shouting] Wak! Adé urang pengsan di depan rumah! Nomor ambulans berapé?!
Narrator: [reassuring] Tenang, ada di SambasKu: Layanan Publik.
Narrator: [confident] Pilih Ambulan, lalu...
Narrator: [Sambas Malay accent, pronounce e as é] [slowly] [disappointed] Sian data ambulan, Wak.
Narrator: [frustrated] [shouting] DEMNNNN BRO!!!!

Narrator: [calm] [serious] Kalau darurat, telepon seratus sembilan belas dulu: gratis, dari HP mana saja.
Narrator: [Sambas Malay accent, pronounce e as é] [sighs] Tapi nomor ambulans terdekat di kecamatan kité? Masih kosong.

Napi: [Sambas Malay accent, pronounce e as é] [skeptical] Jadi aplikasi itok kosong melompong, Wak?
Narrator: [dramatic] INAMA SYUDUDU!

Narrator: [proud] Pemadam kebakaran sudah terisi belasan pos, dari Paloh sampai Semparuk.
Narrator: [excited] Ketuk nomornya, langsung menelepon. Ada WhatsApp-nya juga.
Narrator: [warmly] Semuanya diusulkan warga, dan nama pengusulnya tercatat di sana.

Narrator: [encouraging] Ambulans tinggal menunggu kamu.
Narrator: [energetic] Di Layanan Publik, ketuk Usulkan.
Narrator: Pilih kategori Ambulan, pilih kecamatan, tulis nama instansinya.
Narrator: Masukkan nomornya. Boleh sampai lima nomor, lengkap dengan keterangan, misalnya shift malam.
Narrator: Pencet Kirim usulan.
Narrator: [reassuring] Tim SambasKu memeriksa, lalu nomormu tayang untuk semua warga.
Narrator: [sincere] Satu nomor dari kamu, bisa jadi penolong orang lain.
Narrator: [playfully] BETUL APA BETUL? [long pause]


Narrator: [shouting] KEPROK ATUH!

Narrator: [energetic] Yuk, lengkapi Layanan Publik bersama SambasKu.
Narrator: [curious] Kamu tahu nomor ambulans di kecamatanmu? [cheerful] Usulkan, lalu tulis nama kecamatannya di komentar ya!
```

### Suara penonton
- `crowd_ooh` setelah INAMA SYUDUDU.
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib; kerumunan ikut bertepuk, `crowd(...,claps=...)`).
Tiga momen, di bawah batas 5.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Napi**, **Narrator (Gufron, suara narator)**.

1. **Napi**

```
Wak! Adé urang pengsan di depan rumah! Nomor ambulans berapé?!
```

2. **Narrator (Gufron, suara narator)**

```
Tenang, ada di SambasKu: Layanan Publik.
Pilih Ambulan, lalu...
Sian data ambulan, Wak.
DEMNNNN BRO!!!!

Kalau darurat, telepon seratus sembilan belas dulu: gratis, dari HP mana saja.
Tapi nomor ambulans terdekat di kecamatan kité? Masih kosong.
```

3. **Napi**

```
Jadi aplikasi itok kosong melompong, Wak?
```

4. **Narrator (Gufron, suara narator)**

```
INAMA SYUDUDU!

Pemadam kebakaran sudah terisi belasan pos, dari Paloh sampai Semparuk.
Ketuk nomornya, langsung menelepon. Ada WhatsApp-nya juga.
Semuanya diusulkan warga, dan nama pengusulnya tercatat di sana.

Ambulans tinggal menunggu kamu.
Di Layanan Publik, ketuk Usulkan.
Pilih kategori Ambulan, pilih kecamatan, tulis nama instansinya.
Masukkan nomornya. Boleh sampai lima nomor, lengkap dengan keterangan, misalnya shift malam.
Pencet Kirim usulan.
Tim SambasKu memeriksa, lalu nomormu tayang untuk semua warga.
Satu nomor dari kamu, bisa jadi penolong orang lain.
BETUL APA BETUL? ...


KEPROK ATUH!

Yuk, lengkapi Layanan Publik bersama SambasKu.
Kamu tahu nomor ambulans di kecamatanmu? Usulkan, lalu tulis nama kecamatannya di komentar ya!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 11 berlaku: anti-diam (frame 0 bergerak), transisi bervariasi, jari bukan lingkaran, penonton = karakter kita, layar utama minimal sekitar 400 px (`SKILL.md` "Kualitas video"). Gufron presenter sepanjang video; Napi masuk lewat `DUO` di hook dan keberatan (2 momen). Rekaman Tuan dipotong per adegan (384x848, 60 fps; detik 49 = control center iPhone, jangan dipakai).

| # | Beat / kalimat | Visual | Transisi masuk | Suara |
|---|---|---|---|---|
| 1 | NAPI: ade urang pengsan, nomor ambulans berape?! | Frame 0 bergerak: Napi panik (`shock`), lampu sirene merah-biru berkedip di latar, gelembung ucapan bergetar | - | sirene pendek (pelan), `pop` |
| 2-3 | Ada di SambasKu: Layanan Publik; pilih Ambulan | Rekaman 0-2 dtk (Eksplorasi -> tile Layanan Publik, jari mengetuk) lalu 43-44 dtk (chip Ambulan diketuk) | `zoom` | `tap`, `whoosh` |
| 4-5 | Sian data ambulan, Wak. DEMNNNN BRO!!!! | Rekaman 44-45 dtk: ikon telepon + "Belum ada nomor yang cocok" di layar diperbesar (`loupe`) saat Gufron berkata "Sian data ambulan, Wak", musik turun (`MUSIC_DIP`), lalu reaksi `demn` Gufron + `punch` | `dip` | `crickets` sebentar, `impact` |
| 6 | Kalau darurat, telepon 119 | Kartu tenang (tanpa lelucon): ikon telepon + angka **119** besar, chip "gratis, dari HP mana saja" | `cut` | `blip` |
| 7 | Nomor ambulans terdekat? Masih kosong | Peta kecamatan Sambas (`mapl`) dengan pin ambulans abu-abu bertanda "?" di tiap kecamatan | `sweep` | `pop` beruntun |
| 8 | NAPI: aplikasi itok kosong melompong? | Duo: Napi `think`, gelembung "?" | `cut` | `blip` |
| 9 | INAMA SYUDUDU! | `HOLD` singkat, `bigchip` INAMA, reaksi `shock` | `glitch` | `riser`, `impact`, `crowd_ooh` |
| 10 | Pemadam sudah belasan pos, Paloh sampai Semparuk | Rekaman 2-12 dtk: daftar BPKS di-scroll (`vk`), penghitung naik ke angka pos yang terlihat; label kecamatan disorot | `stack` | `pop` beruntun |
| 11 | Ketuk nomornya, langsung menelepon; WhatsApp | Rekaman 13-17 dtk: detail BPKS Karya Bhakti Bersama Semparuk, jari mengetuk baris nomor, ikon telepon bergetar; lalu baris WhatsApp | `whip` | `tap`, dering pendek |
| 12 | Diusulkan warga, nama pengusul tercatat | Detail yang sama, `loupe` ke "Diusulkan oleh" + chip nama pengusul (lihat catatan privasi) | `zoom` | `chime` |
| 13 | Ambulans tinggal menunggu kamu | Kembali ke layar Ambulan kosong; tombol "Usulkan" berdenyut, jari mengarah | `match` | `swell` kecil |
| 14-17 | Ketuk Usulkan; kategori, kecamatan, nama; nomor sampai lima; Kirim usulan | Rekaman 28-40 dtk dan 46-48 dtk: form Usulkan; sheet Kategori (Ambulan / Pemadam kebakaran) jari memilih Ambulan; penghitung "1/5" naik ke "5/5" digambar; contoh keterangan "Misal shift malam atau pos A"; tombol Kirim usulan | `stack` | `tap`, `paper`, `success` |
| 18 | Tim memeriksa, lalu tayang | Chip status "Menunggu tinjauan" -> "Sudah tayang" (label resmi, digambar), lalu peta: pin ambulans berubah hijau satu per satu | `sweep` | `chime`, `kaching` |
| 19 | Satu nomor, penolong orang lain | Kartu hangat: satu pin hijau menyambung ke rumah-rumah di sekitarnya | `dip` | - |
| 20 | BETUL APA BETUL? + BETULLL! | `bigchip` + `crowd()` | `cut` | `crowd_betul` |
| 21 | KEPROK ATUH! | Chip besar, kerumunan bertepuk tangan | `stack` | `claps`, `crowd_cheer` |
| 22-23 | CTA + pertanyaan komentar | Kartu CTA: logo, "Lengkapi Layanan Publik"; chip komentar "Nomor ambulans di kecamatanmu?"; frame terakhir = sirene merah-biru seperti frame 0 (loop) | `iris` | `swell` |

Transisi: zoom, dip, cut, sweep, cut, glitch, stack, whip, zoom, match, stack, sweep, dip, cut, stack, iris (tanpa jenis berturut-turut).

**Bahan dari Tuan** (`videos/12_layanan_publik/6289672165341_1524276949_g_us-3A2285E470276A97AAF8.mp4`, 384x848, 60 fps, 49,9 dtk; pindah ke `input/` saat produksi):

| Detik | Isi |
|---|---|
| 0-1 | Tab Eksplorasi: peta Jelajahi Sambas, tile Wilayah, Wisata, Kuliner, Usaha, Acara, Pantun, Permainan, Ensiklopedia, **Layanan Publik**, Karya, Komunitas, Bejelujor, Data & Statistik |
| 2-12 | Daftar Layanan Publik: hero ilustrasi petugas ambulans dan pemadam, "Nomor darurat dan layanan publik di Sambas", pencarian "Cari nama layanan atau kecamatan", chip Semua / Ambulan / Damkar; daftar pemadam (BPKS Karya Bhakti Bersama Semparuk, Bomba Swasta Bhakti Bersama Kartiasa, BPKS Paloh, BPKS Galing, BPKS Simpang Empat Tangaran, BPKS Bhakti Suri Jawai Selatan, BPKS Gerakan Bersama Semparuk, BPKS Aura Sri Kandi Tebas, BPKS Bhakti Bersama Sekura, BPKS Bhakti Mulya Tebas, BPKS Kota Pemangkat, BPKS Darma Suci Sebawi, BPKS Selakau, BPK Sentebang Jawai, BPKS Kota Sambas, Pasukan Penjinak Api Semparuk, Damkar Pemangkat); detik 8 ada notifikasi baterai iPhone (potong) |
| 13-17 | Detail BPKS Karya Bhakti Bersama Semparuk: banner "LAYANAN PUBLIK", Kec. Semparuk, chip Pemadam kebakaran + Semparuk, nomor telepon + WhatsApp, "Diusulkan oleh", Usulkan perbaikan, Riwayat perubahan |
| 20-22, 25-26 | Detail BPKS Gerakan Bersama Semparuk dan BPKS Bhakti Mulya Tebas (pola sama) |
| 28-40 | Form "Usulkan": Pilih kategori, Pilih kecamatan, Nama instansi, Logo (opsional, Tambah, maks 5 MB), Nomor telepon (1/5, +), Keterangan nomor (Misal shift malam atau pos A), Alamat, Catatan, Deskripsi lengkap, Terkait, Kirim usulan; sheet "Kategori": Ambulan, Pemadam kebakaran |
| 41-42 | Kembali ke daftar |
| 43-45 | **Filter Ambulan: ikon telepon + "Belum ada nomor yang cocok", "Coba ubah filter atau usulkan nomor baru ya.", tombol Usulkan** |
| 46-48 | Form Usulkan lagi |
| 49 | Control center iPhone (jangan dipakai) |

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Layanan Publik ada di Eksplorasi: "Nomor ambulans dan pemadam per kecamatan" | `exploreCategoryLayananSubtitle` (`mobile/lib/l10n/app_id.arb`), rekaman 0-1 dtk |
| Kategori: Ambulan dan Pemadam kebakaran | sheet "Kategori" di rekaman 36-39 dtk ("2 pilihan") |
| Filter Ambulan masih kosong: "Belum ada nomor yang cocok" | `layananEmptyFilter`, `layananEmptyFilterHint`, rekaman 43-45 dtk |
| Pemadam kebakaran sudah belasan pos (17 entri terlihat), dari Paloh sampai Semparuk | rekaman 2-12 dtk |
| Ketuk nomor = membuka panggilan telepon; ada WhatsApp | `layanan_phone_actions.dart` (`tel:`), `layananWhatsapp`, rekaman 13-17 dtk |
| Nama pengusul tercatat di detail ("Diusulkan oleh") | rekaman 13-17 dtk |
| Mengusulkan perlu masuk akun | `layanan_page.dart` (belum login -> `/login`) |
| Wajib: kategori, nama, minimal satu nomor, kecamatan | `layananFormInvalid` |
| Sampai lima nomor, tiap nomor bisa diberi keterangan (misal shift malam atau pos A) | `_maxPhones = 5` (`layanan_contribute_page.dart`), `layananPhoneNoteHint` |
| Status usulan: Menunggu tinjauan -> Sudah tayang | `layananStatusPending`, `layananStatusApproved`, `layanan_proposals_page.dart` |
| 119 = layanan gawat darurat medis nasional, bebas biaya, bisa dari seluler dan telepon rumah, diteruskan ke PSC kabupaten/kota | [Kemenkes: kejadian gawat darurat medik laporkan ke 119](https://www.kemkes.go.id/id/kejadian-gawat-darurat-medik-laporkan-ke-119), [Kemenkes: layanan 119](https://www.kemkes.go.id/eng/layanan-119-terobosan-baru-layanan-kegawatdaruratan-medik-di-indonesia) |

## Istilah Sambas
| Istilah | Arti | Catatan |
|---|---|---|
| ade / adé | ada | ejaan draf, perlu dicek Tuan |
| urang | orang | ejaan draf, perlu dicek Tuan |
| pengsan | pingsan | ejaan draf, perlu dicek Tuan |
| berape / berapé | berapa | ejaan draf, perlu dicek Tuan |
| itok | itu | dari koreksi Tuan di 10 dan 11 |
| sian | tidak ada / belum ada | koreksi Tuan (2026-12-22), juga di 10 ("maseh sian AI") |
| kite / kité | kita | koreksi Tuan (2026-12-22), bunyi é |
| Wak | panggilan lawan bicara muda ke presenter | sesuai aturan dua suara |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Ejaan dan bunyi Sambas baris Napi:** "Wak! Ade urang pengsan di depan rumah! Nomor ambulans berape?!" dan "Jadi aplikasi itok kosong melompong, Wak?" masih draf. Mohon koreksi ejaan dan bunyi é, lalu naskah ElevenLabs dan VoiceStudio kusesuaikan.
- **Drama hook:** dibuat genting (orang pingsan) supaya kosongnya data terasa. Kalau terasa terlalu berat, alternatif yang lebih ringan: "Wak, mun ade urang sakit tengah malam, nomor ambulans berape?"
- **Baris 119 sengaja ada:** video yang mendramatisasi nomor ambulans kosong harus tetap memberi jalan keluar untuk penonton yang benar-benar darurat. Angka 119 sudah dicek ke situs Kemenkes. Kalau Tuan punya nomor PSC 119 Kabupaten Sambas yang resmi, nomor itu justru bisa jadi usulan pertama.
- **Nama pengusul di detail ("Diusulkan oleh"):** rekaman menampilkan nama akun pengusul. Saat produksi, tampilkan apa adanya kalau itu akun Tuan sendiri, atau blur kalau akun warga lain (aturan privasi).
- **"belasan pos":** 17 entri pemadam terlihat di rekaman. Kalau datanya bertambah sebelum tayang, kalimatnya tetap benar.
- **Suara Napi:** belum dipilih di tabel "Suara karakter". Pilih dulu sebelum generate (dipakai juga di 10).
- **Backsound:** jangan `sambas_kote_budaye`; pilih yang cocok dan berizin dari `asset_library/backsound/catalog.json`.
- **Bahan tambahan (opsional):** screenshot halaman "Usulan saya" Layanan Publik dengan status "Menunggu tinjauan" akan membuat adegan 18 nyata, bukan digambar.

## Produksi (2026-12-22)
17 adegan, cut (dtk): 3,93 / 9,17 / 12,9 / 18,16 / 23,05 / 25,8 / 28,0 / 32,39 / 35,9 / 40,02 / 42,06 / 48,3 / 55,1 / 58,79 / 61,89 / 64,3; iris CTA 66,3.

| Dtk | Adegan | Isi |
|---|---|---|
| 0-3,9 | hook | Napi panik (DUO), lampu sirene merah-biru dari frame 0, ambulans, suara sirene pelan |
| 3,9-9,2 | Layanan Publik | rekaman: Eksplorasi -> ketuk Layanan Publik -> daftar -> ketuk chip Ambulan |
| 9,2-12,9 | Sian data | layar Ambulan kosong + loupe "Belum ada nomor yang cocok", Gufron `sad`, lalu DEMNNNN BRO |
| 12,9-18,2 | 119 (tenang) | `emergency_card` 119, latar meredup, tanpa lelucon/bokeh (`CALM`) |
| 18,2-23,1 | kecamatan kite? | peta 19 kecamatan, pin abu-abu, chip "nomor ambulans: 0" |
| 23,1-25,8 | Napi | "kosong melompong?" (DUO) di atas peta |
| 25,8-28,0 | INAMA SYUDUDU | `HOLD`, bigchip, penonton "oooh", truk pemadam masuk |
| 28,0-32,4 | Pemadam | rekaman daftar BPKS di-scroll, chip "belasan pos", "Paloh sampai Semparuk" |
| 32,4-35,9 | Ketuk nomor | detail BPKS Karya Bhakti Bersama Semparuk, jari mengetuk nomor (dering) lalu WhatsApp |
| 35,9-40,0 | Diusulkan warga | sorot + loupe "Diusulkan oleh" (nama akun di-blur) |
| 40,0-42,1 | Menunggu kamu | Ambulan kosong, tombol Usulkan berdenyut, stiker "giliran kamu!" |
| 42,1-48,3 | Usulkan | ketuk Usulkan, sheet Kategori (ketuk Ambulan), form: kecamatan, nama instansi |
| 48,3-55,1 | Isi nomor | nomor, penghitung 1/5 -> 5/5, loupe "Misal shift malam atau pos A", Kirim usulan |
| 55,1-58,8 | Tayang | peta: chip "Menunggu tinjauan" -> "Sudah tayang", pin berubah hijau |
| 58,8-61,9 | Penolong | zoom ke Kec. Sambas, pin hijau menyambung ke rumah-rumah |
| 61,9-64,3 | BETUL | penonton BETULLL! |
| 64,3-akhir | KEPROK + CTA | penonton bertepuk, iris ke kartu CTA, kartu komentar; frame akhir lampu sirene (loop ke hook) |

QA `assemble.py` dan `capt.py`: semua PASS (75,07 dtk, -14,1 LUFS, near-still 0-2,7%). Privasi: nama akun pengusul di detail dan notifikasi baterai di-blur (`input/assets_meta.json`).

## Pola yang dipakai
- Hook = situasi genting yang belum selesai (nomor ambulans?), jawaban ditahan lalu dibalik: aplikasinya ada, datanya kosong. Kosongnya data adalah drama, bukan kegagalan.
- `DEMNNNN BRO!!!!` dipakai lagi (terakhir di 10, tidak di 11), kali ini sebagai reaksi membaca layar kosong, bukan di frame pembuka.
- Keberatan Napi tepat sebelum INAMA SYUDUDU ("kosong melompong?"), jawabannya before/after: ambulans kosong vs pemadam yang sudah diisi warga.
- Ajakan input data diulang tiga lapis: "Ambulans tinggal menunggu kamu", langkah Usulkan, dan pertanyaan komentar.
- Akhir menyambung ke awal (loop): pertanyaan "nomor ambulans di kecamatanmu?" mengalir ke hook Napi "nomor ambulans berape?!".
