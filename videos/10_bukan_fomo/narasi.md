---
episode: 10_bukan_fomo
judul: "SambasKu cuma FOMO ikut tren AI? Cek dulu jejaknya dari 2019"
fitur: sejarah SambasKu (Kamus Bahasa Sambas 2019, arsip kode v1, jejak digital terbuka)
tanggal: 2026-12-21
durasi_detik: 135.96 (satu file gabungan ElevenLabs, jeda untuk suara penonton)
jumlah_kata: 213
tempo_kata_per_detik: 1.6 (213 kata / 136 dtk termasuk jeda penonton)
audio: videos/10_bukan_fomo/input/ElevenLabs_audio_composition_2026-12-21T14_14_50.mp3 (per pembicara di work/voice_main.wav dan work/voice_lawan.wav, dipecah speakers.py)
video: videos/10_bukan_fomo/work/SambasKu Bukan FOMO v2.mp4 (+ captions, cover)
backsound: sambas_kote_budaye.mp3 (izin: belum)
presenter: gufron
lawan: arman, santri, napi, baim
status: video jadi v2
---

# SambasKu cuma FOMO ikut tren AI? Cek dulu jejaknya dari 2019

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (suara narator biasa). Baris berlabel nama (`ARMAN:`, `SANTRI:`, `NAPI:`, `BAIM:`) = lawan bicara, satu karakter per momen. `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata). "AI" dibaca **e-ay**.

ARMAN: SambasKu? Ah, paling aplikasi FOMO. Ikut-ikutan tren AI.
DEMNNNN BRO!!!!
Eksekusinya memang pakai teknologi baru, itu betul.
Tapi sebelum menilai, coba kita buka jejaknya.

Mundur ke tahun 2019.
Namanya belum SambasKu. Namanya Kamus Bahasa Sambas.
Tampilannya sederhana: ketik kata Indonesia, keluar kata Sambasnya. Bersin? Kasek.
SANTRI: Udah ade dari 2019 rupenye, Wak?
Betul. Tanggal 8 Maret 2019, aplikasinya dibagikan di halaman Facebook Bahase Sambas.
Isinya ajakan: warga diminta ikut menyumbang kosakata. Waktu itu baru sekitar 800 kata.
Akhir Maret, versi 1.4.2 terbit di Play Store, lengkap dengan menu kontribusi kosakata dan kritik saran.
Lebih dari 500 kali diunduh, nilainya 4,7.

NAPI: Jaman itok maseh sian AI, Wak!
Batol, ChatGPT ajak barok muncol akher 2022.
Kamus Bahase Sambas udah jalan labeh dari 3 taon sebalomnye.

Lalu aplikasinya sempat berhenti.
Tahun 2026, ia hidup lagi dengan nama baru: SambasKu.
Jadi, SambasKu ikut tren?
INAMA SYUDUDU!
PENONTON: Ooooh!
Niatnya sudah ada dari 2019. AI cuma alat baru untuk membangunnya lebih cepat.
Alatnya baru, niatnya lama.
BAIM: Berarti bukan FOMO, tapi senior!
PENONTON: (tertawa)

Semua jejaknya terbuka: screenshot, postingan, sampai arsip kode versi pertama di GitHub SambasKu.
Siapa pun bisa memeriksanya sendiri.
Dari 800 kata, kini jadi kamus yang dijaga warga bersama. BETUL APA BETUL?
PENONTON: BETULLL!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Cari SambasKu, lalu lihat sendiri jejaknya.
Dulu kamu pernah pakai Kamus Bahasa Sambas? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Generate per baris seperti 09 (lebih mudah dipilih take-nya). **Narrator** = suara narator yang sama dengan 03 sampai 09, dibawakan Gufron di layar. Empat lawan bicara masing-masing butuh **suara sendiri** (Tuan pilih di ElevenLabs): **Arman** (santai, sedikit sok tahu), **Santri** (polos, kaget), **Napi** (semangat, logat Sambas), **Baim** (jenaka). Kalau Tuan hanya ingin dua suara, keempat baris boleh memakai suara kedua yang dipakai Ibnul di 09; visualnya tetap empat karakter.

Presenter **menggebu-gebu** (lihat `SKILL.md` "Presenter bersemangat"). `DEMNNNN BRO!!!!` diucapkan **Gufron** (aturan Tuan, mulai 10), meledak kesal setelah tuduhan Arman; panjangkan "DEMNNNN". Kata **AI** ditulis `E-ay` supaya dibaca e-ay. Baris Santri dan Napi berbahasa Sambas dengan bunyi é (aturan Tuan). Baris `PENONTON:` tidak masuk dialog: setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik), setelah INAMA, lelucon Baim, dan KEPROK cukup baris kosong.

```
Arman: [casual] [smug] SambasKu? [scoffs] Ah, paling aplikasi FOMO. Ikut-ikutan tren E-ay.
Narrator: [frustrated] [shouting] DEMNNNN BRO!!!!
Narrator: [calm] Eksekusinya memang pakai teknologi baru, itu betul.
Narrator: [confident] Tapi sebelum menilai, coba kita buka jejaknya.

Narrator: [mysterious] Mundur ke tahun 2019.
Narrator: [storytelling] Namanya belum SambasKu. [proud] Namanya Kamus Bahasa Sambas.
Narrator: [playfully] Tampilannya sederhana: ketik kata Indonesia, keluar kata Sambasnya. Bersin? Kasék.
Santri: [Sambas Malay accent, pronounce e as é] [surprised] Udah adé dari 2019 rupényé, Wak?
Narrator: [excited] Betul. Tanggal 8 Maret 2019, aplikasinya dibagikan di halaman Facebook Bahasé Sambas.
Narrator: [warmly] Isinya ajakan: warga diminta ikut menyumbang kosakata. Waktu itu baru sekitar delapan ratus kata.
Narrator: [enthusiastic] Akhir Maret, versi satu titik empat titik dua terbit di Play Store, lengkap dengan menu kontribusi kosakata dan kritik saran.
Narrator: [proud] Lebih dari lima ratus kali diunduh, nilainya empat koma tujuh.

Napi: [Sambas Malay accent, pronounce e as é] [excited] Jaman itok maséh sian E-ay, Wak!
Narrator: [Sambas Malay accent, pronounce e as é] [laughs] Batol, ChatGPT ajak barok muncol akhér dua ribu dua puluh dua.
Narrator: [Sambas Malay accent, pronounce e as é] [confident] Kamus Bahasé Sambas udah jalan labéh dari tigé taon sebalomnyé.

Narrator: [sad] Lalu aplikasinya sempat berhenti.
Narrator: [hopeful] Tahun 2026, ia hidup lagi dengan nama baru: SambasKu.
Narrator: [curious] Jadi, SambasKu ikut tren?
Narrator: [dramatic] INAMA SYUDUDU!

Narrator: [sincere] Niatnya sudah ada dari 2019. E-ay cuma alat baru untuk membangunnya lebih cepat.
Narrator: [proud] Alatnya baru, niatnya lama.
Baim: [laughs] [playfully] Berarti bukan FOMO, tapi senior!

Narrator: [confident] Semua jejaknya terbuka: screenshot, postingan, sampai arsip kode versi pertama di GitHub SambasKu.
Narrator: [warmly] Siapa pun bisa memeriksanya sendiri.
Narrator: [passionate] Dari delapan ratus kata, kini jadi kamus yang dijaga warga bersama. [playfully] BETUL APA BETUL? [long pause]


Narrator: [shouting] KEPROK ATUH!

Narrator: [energetic] Cari SambasKu, lalu lihat sendiri jejaknya.
Narrator: [curious] Dulu kamu pernah pakai Kamus Bahasa Sambas? [cheerful] Tulis di komentar ya!
```

### Suara penonton
Rekaman di `asset_library/sfx/samples/`: `crowd_ooh` (INAMA), `crowd_laugh` (Baim "senior"), `crowd_betul`, `crowd_cheer` (KEPROK). Empat momen, di bawah batas 5.

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Arman**, **Narrator (Gufron, suara narator)**, **Santri**, **Napi**, **Baim**.

1. **Arman**

```
SambasKu? Ah, paling aplikasi FOMO. Ikut-ikutan tren E-ay.
```

2. **Narrator (Gufron, suara narator)**

```
DEMNNNN BRO!!!!
Eksekusinya memang pakai teknologi baru, itu betul.
Tapi sebelum menilai, coba kita buka jejaknya.

Mundur ke tahun 2019.
Namanya belum SambasKu. Namanya Kamus Bahasa Sambas.
Tampilannya sederhana: ketik kata Indonesia, keluar kata Sambasnya. Bersin? Kasék.
```

3. **Santri**

```
Udah adé dari 2019 rupényé, Wak?
```

4. **Narrator (Gufron, suara narator)**

```
Betul. Tanggal 8 Maret 2019, aplikasinya dibagikan di halaman Facebook Bahasé Sambas.
Isinya ajakan: warga diminta ikut menyumbang kosakata. Waktu itu baru sekitar delapan ratus kata.
Akhir Maret, versi satu titik empat titik dua terbit di Play Store, lengkap dengan menu kontribusi kosakata dan kritik saran.
Lebih dari lima ratus kali diunduh, nilainya empat koma tujuh.
```

5. **Napi**

```
Jaman itok maséh sian E-ay, Wak!
```

6. **Narrator (Gufron, suara narator)**

```
Batol, ChatGPT ajak barok muncol akhér dua ribu dua puluh dua.
Kamus Bahasé Sambas udah jalan labéh dari tigé taon sebalomnyé.

Lalu aplikasinya sempat berhenti.
Tahun 2026, ia hidup lagi dengan nama baru: SambasKu.
Jadi, SambasKu ikut tren?
INAMA SYUDUDU!

Niatnya sudah ada dari 2019. E-ay cuma alat baru untuk membangunnya lebih cepat.
Alatnya baru, niatnya lama.
```

7. **Baim**

```
Berarti bukan FOMO, tapi senior!
```

8. **Narrator (Gufron, suara narator)**

```
Semua jejaknya terbuka: screenshot, postingan, sampai arsip kode versi pertama di GitHub SambasKu.
Siapa pun bisa memeriksanya sendiri.
Dari delapan ratus kata, kini jadi kamus yang dijaga warga bersama. BETUL APA BETUL? ...


KEPROK ATUH!

Cari SambasKu, lalu lihat sendiri jejaknya.
Dulu kamu pernah pakai Kamus Bahasa Sambas? Tulis di komentar ya!
```

## Struktur dan visual (rencana)
Mengikuti aturan 09: **anti-diam**, **proporsi wajah** per karakter, transisi tanpa jenis berturut-turut, dan **penonton = karakter kita** (`crowd()`). Gufron tetap presenter sepanjang video; tiap lawan bicara masuk dari kiri bawah (`DUO`) hanya di momennya, lalu keluar. Di kerumunan BETULLL! semua karakter selain Gufron boleh ikut (Ibnul, Baim, Napi, Santri, Arman), karena di adegan itu hanya Gufron yang bicara.

| # | Kalimat | Visual | Transisi masuk | Suara |
|---|---|---|---|---|
| 1 | ARMAN: paling aplikasi FOMO, ikut tren AI | Frame 0 bergerak: Arman masuk dari kiri dengan pose `arman_arms` (sok tahu, satu mata mengedip), gelembung ucapan; di atas, chip berkedip "FOMO?" dan "ikut tren AI?" berputar seperti stiker | - | `pop`, `blip` |
| 2 | DEMNNNN BRO!!!! | Gufron reaksi `demn` (pose `gufron_point`), stiker FOMO terpental | `cut` | `impact` |
| 3-4 | Eksekusi pakai teknologi baru, tapi buka jejaknya | Chip "teknologi baru: betul" (centang), lalu kaca pembesar menyapu layar; latar berubah jadi garis waktu | `zoom` | `whoosh` |
| 5-7 | Mundur ke 2019, Kamus Bahasa Sambas, bersin = kasek | Angka tahun berputar mundur 2026 -> 2019 (`counter` terbalik); screenshot `kamus_sambas_v1_beta.jpeg` di bingkai ponsel, jari mengetik "bersin", sorotan pada "kasek; kase'" | `dip` | `riser`, `tap` |
| 8 | SANTRI: Udah ade dari 2019 rupenye, Wak? | Duo: Santri kaget (`shock`), gelembung ucapan | `cut` | `blip` |
| 9-10 | 8 Maret 2019, Facebook Bahase Sambas, ajakan menyumbang kosakata, 800 kata | Screenshot `facebook_history.jpg` (crop teks + angka 122 suka, 55 komentar, 31 bagikan), kamera turun pelan, sorot "800an" -> `counter` 0 -> 800 | `whip` | `pop` |
| 11-12 | Versi 1.4.2 di Play Store, kontribusi + kritik saran, 500+ unduhan, 4,7 | Screenshot `artefact_store.png`: ikon, "1.4.2 · 31 Mar 2019", lalu deretan screenshot store bergulir; chip "500+ unduhan" dan bintang 4,7 | `stack` | `kaching` kecil |
| 13 | NAPI: Jaman itok maseh sian AI, Wak! | Duo: Napi menunjuk (`napi_point`), gelembung ucapan | `cut` | `blip` |
| 14-15 | Batol, ChatGPT ajak barok muncol akher 2022; labeh dari 3 taon sebalomnye (Gufron berlogat Sambas) | Garis waktu horizontal: titik "Mar 2019 Kamus Bahasa Sambas" lalu titik "Nov 2022 ChatGPT" (teks saja, tanpa logo), jarak "3+ tahun" berdenyut | `sweep` | `chime` |
| 16-17 | Sempat berhenti, 2026 hidup lagi jadi SambasKu | Garis waktu meredup (gap), lalu logo SambasKu menyala di 2026; screenshot lama berganti layar SambasKu (morph) | `iris` | `swell` |
| 18-19 | Jadi ikut tren? INAMA SYUDUDU! | Musik turun (`MUSIC_DIP`), `HOLD` sebentar, `bigchip` INAMA, Gufron `shock` | `glitch` | `chime`, `crowd_ooh` |
| 20-21 | Niat dari 2019, AI alat baru; alatnya baru, niatnya lama | Dua kartu: "Niat: 2019" (buku tua) dan "Alat: AI" (ikon chip); kartu niat membesar | `stack` | `pop` |
| 22 | BAIM: Berarti bukan FOMO, tapi senior! | Duo: Baim jempol (`baim_point`) + `laugh`, stiker "FOMO" dicoret jadi "SENIOR" | `cut` | `crowd_laugh` |
| 23-24 | Semua jejak terbuka: screenshot, postingan, arsip kode di GitHub | Tiga kartu bukti berjajar: screenshot, postingan Facebook, kartu repo `sambasku/mobile-v1` (archived, 36 commit, Mar-Apr 2019) | `zoom` | `pop` berurutan |
| 25 | Dari 800 kata jadi kamus dijaga warga. BETUL APA BETUL? + BETULLL! | Angka 800 membesar jadi ikon kamus + avatar warga; chip BETUL APA BETUL, lalu `bigchip` BETULLL! + kerumunan semua karakter tertawa dan melompat | `cut` | `crowd_betul` |
| 26 | KEPROK ATUH! | Chip besar, kerumunan bersorak | `stack` | `claps`, `crowd_cheer` |
| 27-28 | CTA + komentar | Kartu CTA (iris): logo, "Cari SambasKu", kartu komentar "Dulu kamu pernah pakai Kamus Bahasa Sambas?" | iris di dalam adegan | `swell` |

Transisi: cut, zoom, dip, cut, whip, stack, cut, sweep, iris, glitch, stack, cut, zoom, cut, stack (tanpa jenis berturut-turut, sweep 1 kali).

**Layar yang dibutuhkan:** semua ada di `../github-pages/screenshoots/` (`kamus_sambas_v1_beta.jpeg`, `kamus_sambas_v1.jpeg`, `facebook_history.jpg`, `artefact_store.png`); salin ke `videos/10_bukan_fomo/input/` saat produksi. Layar SambasKu sekarang dari `asset_library/images`.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| SambasKu berawal tahun 2019 dari aplikasi bernama Kamus Bahasa Sambas, sempat terhenti, lalu dihidupkan lagi tahun 2026 dengan nama SambasKu | `github-pages/profile/README.md` bagian "Sejarah" |
| Tampilan awal: kolom IDN / SBS, "bersin" -> "kasek; kase'" | `github-pages/screenshoots/kamus_sambas_v1_beta.jpeg` |
| 8 Maret 2019: halaman Facebook Bahase Sambas membagikan aplikasi Kamus Bahase Sambas, mengajak masyarakat menyumbang kosakata; kosakata terdaftar "lebih kurang 800an" | `github-pages/screenshoots/facebook_history.jpg` |
| Versi 1.4.2, 31 Maret 2019, kategori Education, 500+ unduhan, rating 4,7; menu Kontribusi Kosakata dan Kritik & Saran | `github-pages/screenshoots/artefact_store.png` (APKCombo/APKPure, ID `id.bitstudio.app.kamusbahasasambas`) |
| Arsip kode versi pertama publik di GitHub: `sambasku/mobile-v1` (diarsipkan, 36 commit, 7 Maret sampai 13 April 2019) | `gh repo view sambasku/mobile-v1` dan daftar commit (dicek 2026-12-21) |
| ChatGPT dirilis akhir 2022 (30 November 2022), jadi Kamus Bahasa Sambas lebih dari tiga tahun lebih dulu (Maret 2019 sampai November 2022 = 3 tahun 8 bulan) | pengetahuan umum, rilis publik OpenAI |
| SambasKu sekarang dibangun dengan bantuan teknologi AI ("secara eksekusi benar") | arahan Tuan |
| Kamus sekarang diusulkan dan diperiksa warga | `videos/04_verifikasi/narasi.md`, `videos/05_tambah_kata/narasi.md` |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Ejaan Sambas:** baris Napi dan dua baris Gufron sesudahnya dikoreksi Tuan (2026-12-21): "Jaman itok maseh sian AI, Wak!", "Batol, ChatGPT ajak barok muncol akher 2022.", "Kamus Bahase Sambas udah jalan labeh dari 3 taon sebalomnye." Dua baris itu Gufron bicara berlogat Sambas (menimpali Napi), jadi diberi tag logat. Baris Santri ("Udah ade dari 2019 rupenye, Wak?") belum dicek Tuan.
- **Bunyi é yang perlu dicek:** *adé*, *rupényé*, *Bahasé*, *Kasék*, *maséh*, *akhér*, *labéh*, *tigé*, *sebalomnyé*. Di naskah ElevenLabs "2022" ditulis *dua ribu dua puluh dua* dan "3 taon" ditulis *tigé taon* supaya tidak dibaca berlogat Indonesia; caption tetap menulis angka.
- **"AI" dibaca e-ay:** di naskah ElevenLabs ditulis `E-ay`. Caption tetap menulis "AI".
- **Nama asli di screenshot:** `facebook_history.jpg` memuat baris "Sumber Fb Oleh : Ibnul Mutaki", dan `kamus_sambas_v1.jpeg` menampilkan kontributor "ibnul". Keduanya nama Tuan sendiri. Mau ditampilkan apa adanya (bukti asli), atau baris nama itu diblur?
- **Postingan Facebook** adalah halaman publik Bahase Sambas; angka 122 suka, 55 komentar, 31 bagikan dibaca dari screenshot, tidak disebut di narasi (hanya tampil di layar).
- **Empat lawan bicara di satu jalur:** semua baris lawan tetap masuk ke satu `voice_lawan.wav` (mereka tidak pernah bicara bersamaan). `speakers.json` sekarang hanya mencatat peran `main`/`lawan`. Saat produksi perlu tambahan kecil: nama karakter per baris lawan, supaya `LCUES` memasang pose Arman, Santri, Napi, atau Baim di waktunya.
- **Baim "senior":** kalau Tuan ingin versi Sambas, misalnya "Berarti bukan FOMO, tapi urang lamak!", ganti sebelum generate.
- **Ibnul** tidak bicara di episode ini supaya tidak tertukar dengan nama di screenshot; ia ikut di kerumunan BETULLL!.

## Pola yang dipakai
- Hook = tuduhan (format "balasan komentar"), dijawab `DEMNNNN BRO!!!!` oleh Gufron, lalu pengakuan jujur ("eksekusinya memang pakai teknologi baru") supaya tidak defensif.
- Bukti disusun sebagai garis waktu: 2019 (Kamus Bahasa Sambas) -> 2022 (ChatGPT) -> 2026 (SambasKu); tiap bukti punya screenshot asli.
- Empat karakter lawan bicara, masing-masing satu momen (Arman menuduh, Santri kaget, Napi menyimpulkan, Baim punchline), sesuai batas 2-4 momen dialog per video ditambah hook.
- `INAMA SYUDUDU!` sekali di titik balik "Jadi, SambasKu ikut tren?" (jauh dari DEMNNNN).
- Penutup ajakan komentar yang memancing pengguna lama Kamus Bahasa Sambas.

## Catatan produksi v1 (2026-12-21)
- **Audio:** satu file gabungan ElevenLabs (bukan klip per baris seperti 09). `work/scripts/speakers.py` menjajarkan kata Whisper ke baris naskah, mengunci batas tiap baris ke segmen bicara `analyze_audio.py`, lalu menulis `speakers.json` dan memecah audio jadi `voice_main.wav` (Gufron) dan `voice_lawan.wav` (empat lawan bicara, giliran tidak pernah tumpang tindih). Jeda setelah "BETUL APA BETUL?" 2,3 dtk, cukup untuk "BETULLL!".
- **Peran:** Gufron presenter sepanjang video dan yang berseru `DEMNNNN BRO!!!!` (aturan mulai 10). Lawan bicara bergiliran di jendela `DUO`: Arman (0-7,3), Santri (30,8-34), Napi (62,6-66), Baim (102,15-106,35). Ibnul tidak bicara, ikut di kerumunan BETULLL! dan KEPROK.
- **Bukti asli:** screenshot dari `github-pages/screenshoots` tampil di kartu bukti (kamera bergerak di dalam kartu, sorotan emas sinkron kata) dan cetakan foto. Baris "Sumber Fb Oleh : Ibnul Mutaki" di postingan Facebook TIDAK ditampilkan (kamera dibatasi sampai y 450) selama Tuan belum memutuskan. Kontributor "ibnul" di `kamus_sambas_v1.jpeg` tidak dipakai di video.
- **Anti-diam:** render pertama gagal (lima rentang diam 2-3 dtk, 20 persen detik nyaris diam). Ditambah gerak bermakna: orbit ikon di sekitar "teknologi baru", komet di garis waktu 2019 ke 2022, ikon aplikasi lama berjalan di garis waktu, kalender 2020-2025 berganti saat aplikasi berhenti, komet "alat" ke "niat", sticker FOMO dilempar sebelum SENIOR. Hasil akhir 0,7 persen (captions 0,0 persen).
- **QA:** semua PASS (1080x1920, 30 fps, 135,96 dtk, -14,0 LUFS, true peak -1,0). Caption: 189 dari 213 kata cocok Whisper (kata Sambas seperti *itok*, *sian*, *barok* dicocokkan lewat tetangganya).
- **Cover:** `COVER['t']` baru: memilih frame Gufron menunjuk tanpa reaksi (frame `gufron_point` pertama jatuh di reaksi DEMNNNN).

### Waktu per kalimat
| # | Pembicara | Waktu (dtk) | Kalimat |
|---|---|---|---|
| 1 | Arman | 0.00 - 5.50 | SambasKu? Ah, paling aplikasi FOMO. Ikut-ikutan tren AI. |
| 2 | Gufron | 6.13 - 7.36 | DEMNNNN BRO!!!! |
| 3 | Gufron | 8.13 - 11.59 | Eksekusinya memang pakai teknologi baru, itu betul. |
| 4 | Gufron | 12.12 - 15.06 | Tapi sebelum menilai, coba kita buka jejaknya. |
| 5 | Gufron | 16.28 - 18.98 | Mundur ke tahun 2019. |
| 6 | Gufron | 19.43 - 23.82 | Namanya belum SambasKu. Namanya Kamus Bahasa Sambas. |
| 7 | Gufron | 24.28 - 30.65 | Tampilannya sederhana: ketik kata Indonesia, keluar kata Sambasnya. Bersin? Kasek. |
| 8 | Santri | 31.26 - 33.92 | Udah ade dari 2019 rupenye, Wak? |
| 9 | Gufron | 34.54 - 41.10 | Betul. Tanggal 8 Maret 2019, aplikasinya dibagikan di halaman Facebook Bahase Sambas. |
| 10 | Gufron | 41.57 - 48.73 | Isinya ajakan: warga diminta ikut menyumbang kosakata. Waktu itu baru sekitar 800 kata. |
| 11 | Gufron | 49.14 - 56.76 | Akhir Maret, versi 1.4.2 terbit di Play Store, lengkap dengan menu kontribusi kosakata dan kritik saran. |
| 12 | Gufron | 57.22 - 61.94 | Lebih dari 500 kali diunduh, nilainya 4,7. |
| 13 | Napi | 63.18 - 65.80 | Jaman itok maseh sian AI, Wak! |
| 14 | Gufron | 66.19 - 72.18 | Batol, ChatGPT ajak barok muncol akher 2022. |
| 15 | Gufron | 72.79 - 76.94 | Kamus Bahase Sambas udah jalan labeh dari 3 taon sebalomnye. |
| 16 | Gufron | 78.28 - 80.73 | Lalu aplikasinya sempat berhenti. |
| 17 | Gufron | 81.32 - 86.16 | Tahun 2026, ia hidup lagi dengan nama baru: SambasKu. |
| 18 | Gufron | 86.66 - 88.83 | Jadi, SambasKu ikut tren? |
| 19 | Gufron | 89.57 - 90.90 | INAMA SYUDUDU! |
| 20 | Gufron | 92.21 - 98.37 | Niatnya sudah ada dari 2019. AI cuma alat baru untuk membangunnya lebih cepat. |
| 21 | Gufron | 98.90 - 101.84 | Alatnya baru, niatnya lama. |
| 22 | Baim | 102.41 - 106.16 | Berarti bukan FOMO, tapi senior! |
| 23 | Gufron | 107.33 - 113.98 | Semua jejaknya terbuka: screenshot, postingan, sampai arsip kode versi pertama di GitHub SambasKu. |
| 24 | Gufron | 114.47 - 117.03 | Siapa pun bisa memeriksanya sendiri. |
| 25 | Gufron | 117.59 - 123.82 | Dari 800 kata, kini jadi kamus yang dijaga warga bersama. BETUL APA BETUL? |
| 26 | Gufron | 126.14 - 127.19 | KEPROK ATUH! |
| 27 | Gufron | 128.40 - 131.21 | Cari SambasKu, lalu lihat sendiri jejaknya. |
| 28 | Gufron | 131.69 - 135.68 | Dulu kamu pernah pakai Kamus Bahasa Sambas? Tulis di komentar ya! |

## Catatan produksi v2 (2026-12-21)
- Bukti terbaca di HP: kaca pembesar (`loupe`) untuk tanggal postingan Facebook, "800an", versi 1.4.2 + 31 Mar 2019, dan 4,7 / 500+ di Play Store.
- Caption karaoke tidak tampil selama gelembung ucapan Arman, Santri, Napi, dan Baim (tidak ada teks dobel).
- Durasi tetap 136 dtk: memendekkan durasi berarti menulis ulang naskah (aturan baru 150 sampai 180 kata berlaku mulai 11).
