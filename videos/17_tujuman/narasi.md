---
episode: 17_tujuman
judul: "Kalah sama kata empat huruf?"
fitur: Tujuman, permainan tebak kata Melayu Sambas harian di Eksplorasi > Permainan; petunjuk arti, petak sebanyak huruf jawaban, warna hijau/kuning/abu, 6 nyawa (kata di luar kamus tidak makan nyawa), kata harian tiap pemain bisa berbeda, Pelajari kata, streak harian, Bagikan (Linimasa, Jinye, aplikasi lain), mode Latihan tanpa batas
tanggal: 2026-12-22
durasi_detik: 80.6 (satu take ElevenLabs 78,6 dtk lima suara, plus jeda 0,8 dtk untuk tawa penonton, 0,7 dtk setelah INAMA, 0,5 dtk setelah KEPROK)
jumlah_kata: 161
tempo_kata_per_detik: 2.0 (161 kata / 80,6 dtk)
audio: videos/17_tujuman/input/ElevenLabs_17_jeda.wav (dari satu take di input/asli, jeda disisipkan; dipisah per suara oleh speakers.py)
video: videos/17_tujuman/work/SambasKu Tujuman v1 captions.mp4
backsound: betantang_mate.mp3 (bergantian: 13 sambas_teladan, 14 betantang_mate, 15 kapal_belon, 16 sambas_teladan)
presenter: gufron
lawan: santri
pemeran: gufron (presenter), santri (lawan bicara dominan: murid polos yang kalah oleh kata empat huruf; hook dan pertanyaan komentar), arman (sok tahu menebak BUKA, lalu menertawakan kepalanya sendiri), baim (mau nyontek jawaban Napi), napi (streak balik nol); lima suara
status: video v1
---

# Kalah sama kata empat huruf?

Episode fitur, dibuat mandiri (mode mandiri, AGENTS.md). Tujuman adalah permainan tebak kata harian: satu petunjuk arti, petak kosong sebanyak huruf jawaban, enam nyawa, dan warna yang memberi tahu huruf mana yang benar. Drama episode = rasa malu yang lucu "kalah sama kata empat huruf", dijawab dengan cara main yang dijelaskan lewat tebakan salah Arman (contoh resmi aplikasi: jawaban BATU, tebakan BUKA), lalu dibalik INAMA terhadap niat nyontek: kata harian tiap orang bisa berbeda.

## Brainstorming (bahan, tidak dibacakan)

**Apa itu Tujuman:**
- Permainan di Eksplorasi > Permainan (baris pertama, sebelum Merangkai). Subjudul "Tebak kata Melayu Sambas hari ini", tagline "Isi petak, tebak kata hari ini." (ARB `tujumanListSubtitle`, `tujumanTagline`).
- Nama dari kosakata Sambas *tujum* = tebak (data kosakata warga, `csv/009-warga-tiktok-...csv`), jadi Tujuman kira-kira "tebakan".

**Cara main (sheet "Cara bermain", muncul otomatis sekali):**
- "Baca petunjuk, lalu tebak kata Melayu Sambas yang dimaksud." Petunjuk berjenis Terjemahan atau Definisi.
- "Jumlah petak sama dengan jumlah huruf jawaban." (4 sampai 8 huruf, `docs/TUJUMAN.md`).
- "Ketik huruf di pad, lalu tekan Kirim tebakan." Pad huruf sendiri, bukan keyboard HP, jadi autocorrect tidak mengganggu.
- Warna: "Hijau: huruf benar dan posisinya tepat.", "Kuning: huruf ada di kata, tapi posisinya belum tepat.", "Abu: huruf tidak ada di kata." Warna yang sama muncul di tombol pad.
- Contoh resmi: "Jawaban BATU, tebakan BUKA." Hasilnya B hijau, U kuning, K abu, A kuning.

**Nyawa dan aturan adil:**
- "Kamu punya 6 nyawa. Tebakan salah yang valid memakan 1 nyawa. Kata di luar kamus, panjang tidak cocok, atau tebakan ulang tidak memakan nyawa."
- Toast: "Kata belum ada di kamus", "Panjang huruf tidak cocok", "Kamu sudah pernah menebak kata itu", "Kurang tepat, kamu bisa coba {lemma}?".

**Kata harian:**
- "Kata harian ganti tiap hari dan tiap pemain bisa dapat kata yang berbeda." Satu puzzle per hari WIB per pemain, dikunci server; tidak bisa main ulang.
- Menang: "Pas. Kata hari ini kebuka." + "Terbuka dalam {tries} tebakan". Kalah: "Nyawa habis", "Besok ada puzzle baru. Kamu masih bisa latihan."
- Footer hasil: Pelajari (membuka halaman kata itu di kamus, `context.push('/words/...')`), Bagikan, Latihan.

**Streak (`tujuman_streak_prefs.dart`):** "Streak: {count} hari". Naik satu tiap menang harian, kembali nol kalau kalah atau melewatkan sehari. Latihan tidak menyentuh streak.

**Bagikan ("Bagikan kemenanganmu"):** Linimasa (tampil di beranda dan profil, satu puzzle sekali), Jinye (status bergambar grid tebakan), "Bagikan ke aplikasi lain" (teks emoji kotak hijau, kuning, putih plus tautan). Tebakan tidak otomatis jadi aktivitas; hanya share menang yang eksplisit.

**Latihan:** kata acak, tanpa batas, tidak menyentuh streak, tidak pernah memakai jawaban harian hari itu.

**Sudut cerita:**
- A. **Kalah sama kata empat huruf (dipilih):** malu yang lucu dan akrab, cara main dijelaskan lewat kesalahan murid.
- B. Satu kata sehari, makin fasih bahasa Sambas (kebiasaan belajar). Dipakai sebagai alasan BETUL.
- C. Adu skor di grup keluarga atau kelas: "kebuka di tebakan ke berapa?" (dipakai sebagai pertanyaan komentar; cocok untuk konten tantangan mingguan berikutnya).
- D. Merangkai (rangkai huruf hex) belum disentuh: kandidat episode berikutnya, butuh rekaman layar Merangkai.

## Naskah
Bahasa Indonesia santai (aturan Tuan sejak 13 v2). Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter** (guru). Baris `SANTRI:` = lawan bicara dominan (murid polos; busurnya: malu kalah, ikut belajar, lalu menantang penonton di komentar). Murid lain menyela: `ARMAN:` (sok tahu menebak, dua baris pendek), `BAIM:` (mau nyontek), `NAPI:` (streak balik nol). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

SANTRI: Ketua, aku kalah sama kata empat huruf!
Empat huruf aja kalah? Itu pasti Tujuman.

Muridku sekalian, tujum itu artinya tebak.
Tujuman, tebak kata Melayu Sambas tiap hari.
Buka Eksplorasi, ketuk Permainan, lalu Tujuman.

Baca petunjuk, isi petak, kirim tebakan.
ARMAN: Gampang, Ketua! Pasti BUKA!
B hijau, hurufnya pas, posisinya pas.
U dan A kuning, hurufnya ada, posisinya belum.
K abu, nggak ada sama sekali.
Jawabannya ternyata BATU.
ARMAN: Batu? Kepalaku yang batu!
PENONTON: (tertawa)

Kamu punya enam nyawa.
Salah ketik jadi kata di luar kamus? Nyawa aman.

BAIM: Nyontek jawaban Napi aja, Ketua!
INAMA SYUDUDU!
PENONTON: Ooooh!
Kata harian tiap orang bisa beda.
Contekanmu belum tentu cocok!

Kebuka? Ketuk Pelajari, artinya langsung muncul.
Menang tiap hari, streak-mu naik.
Sehari satu kata, lama-lama makin fasih.
BETUL APA BETUL?
PENONTON: BETULLL!

Pamerkan kotak hijaumu ke Linimasa, Jinye, atau grup keluarga.
NAPI: Kalah sekali, streak-ku balik nol!
Tenang, besok ada kata baru.
Masih penasaran? Main Latihan sepuasnya.

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Ayo, tebak kata hari ini!
SANTRI: Kamu biasanya kebuka di tebakan ke berapa? Tulis di komentar!

## Naskah untuk ElevenLabs
Generate sebagai **satu take utuh** di Text to Dialogue (seperti 16: lebih rapat dan alami, sekitar 2 kata/dtk; jeda INAMA dan KEPROK bisa disisipkan saat produksi). **Mamaguf** = suara penjelas tetap, dibawakan Gufron di layar. **Santri** = suara paling sering di episode ini (polos, sopan, malu-malu lalu semangat), **Arman** = santai dan sok tahu, **Baim** = jenaka, **Napi** = semangat. Suara Santri, Arman, Baim, dan Napi wajib dipilih Tuan dulu dan dicatat di tabel "Suara karakter" `skill/karakter.md`. Label tidak memilih suara: cek dropdown setiap baris. Setelah `BETUL APA BETUL?` ada `[long pause]` + baris kosong (sekitar 1,5 detik); setelah INAMA, KEPROK, dan punchline Arman cukup baris kosong. Ucapan: "Tujuman" (tu-ju-man), "streak" (strik), "BUKA" dan "BATU" dieja jelas per suku kata.

```
Santri: [embarrassed] Ketua, aku kalah sama kata EMPAT huruf!
Mamaguf: [laughs] Empat huruf aja kalah? Itu pasti Tujuman.

Mamaguf: [warmly] Muridku sekalian, tujum itu artinya TEBAK.
Mamaguf: [proud] Tujuman, tebak kata Melayu Sambas tiap hari.
Mamaguf: [cheerful] Buka Eksplorasi, ketuk Permainan, lalu Tujuman.

Mamaguf: [confident] Baca petunjuk, isi petak, kirim tebakan.
Arman: [smug] Gampang, Ketua! Pasti BUKA!
Mamaguf: [playfully] B HIJAU, hurufnya pas, posisinya pas.
Mamaguf: [curious] U dan A KUNING, hurufnya ada, posisinya belum.
Mamaguf: [teasing] K abu, nggak ada sama sekali.
Mamaguf: [chuckles] Jawabannya ternyata BATU.
Arman: [laughs] Batu? Kepalaku yang batu!

Mamaguf: [reassuring] Kamu punya ENAM nyawa.
Mamaguf: [cheerful] Salah ketik jadi kata di luar kamus? Nyawa aman.

Baim: [mischievously] Nyontek jawaban Napi aja, Ketua!
Mamaguf: [dramatic] INAMA SYUDUDU!

Mamaguf: [confident] Kata harian tiap orang bisa BEDA.
Mamaguf: [teasing] Contekanmu belum tentu cocok!

Mamaguf: [excited] Kebuka? Ketuk Pelajari, artinya langsung muncul.
Mamaguf: [energetic] Menang tiap hari, streak-mu NAIK.
Mamaguf: [warmly] Sehari satu kata, lama-lama makin fasih.
Mamaguf: [shouting] BETUL APA BETUL? [long pause]


Mamaguf: [playfully] Pamerkan kotak hijaumu ke Linimasa, Jinye, atau grup keluarga.
Napi: [shocked] Kalah sekali, streak-ku balik NOL!
Mamaguf: [reassuring] Tenang, besok ada kata baru.
Mamaguf: [cheerful] Masih penasaran? Main Latihan sepuasnya.

Mamaguf: [shouting] KEPROK ATUH!

Mamaguf: [excited] Ayo, tebak kata hari ini!
Santri: [playfully] Kamu biasanya kebuka di tebakan ke berapa? [cheerful] Tulis di komentar!
```

### Suara penonton
- `crowd_laugh` setelah "Kepalaku yang batu!" (punchline Arman).
- `crowd_ooh` setelah INAMA SYUDUDU.
- `crowd_betul` setelah BETUL APA BETUL (wajib, jeda narasi minimal 1,2 dtk).
- `claps` + `crowd_cheer` di KEPROK ATUH (wajib).
Empat momen, di bawah batas 5; tidak ada dua dalam 4 detik (INAMA dan BETUL berjarak dua babak).

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Santri**, **Mamaguf (Gufron, suara penjelas)**, **Arman**, **Baim**, **Napi**.

1. **Santri**

```
Ketua, aku kalah sama kata EMPAT huruf!
```

2. **Mamaguf (Gufron, suara penjelas)**

```
Empat huruf aja kalah? Itu pasti Tujuman.

Muridku sekalian, tujum itu artinya TEBAK.
Tujuman, tebak kata Melayu Sambas tiap hari.
Buka Eksplorasi, ketuk Permainan, lalu Tujuman.

Baca petunjuk, isi petak, kirim tebakan.
```

3. **Arman**

```
Gampang, Ketua! Pasti BUKA!
```

4. **Mamaguf (Gufron, suara penjelas)**

```
B HIJAU, hurufnya pas, posisinya pas.
U dan A KUNING, hurufnya ada, posisinya belum.
K abu, nggak ada sama sekali.
Jawabannya ternyata BATU.
```

5. **Arman**

```
Batu? Kepalaku yang batu!
```

6. **Mamaguf (Gufron, suara penjelas)**

```
Kamu punya ENAM nyawa.
Salah ketik jadi kata di luar kamus? Nyawa aman.
```

7. **Baim**

```
Nyontek jawaban Napi aja, Ketua!
```

8. **Mamaguf (Gufron, suara penjelas)**

```
INAMA SYUDUDU!

Kata harian tiap orang bisa BEDA.
Contekanmu belum tentu cocok!

Kebuka? Ketuk Pelajari, artinya langsung muncul.
Menang tiap hari, streak-mu NAIK.
Sehari satu kata, lama-lama makin fasih.
BETUL APA BETUL? ...


Pamerkan kotak hijaumu ke Linimasa, Jinye, atau grup keluarga.
```

9. **Napi**

```
Kalah sekali, streak-ku balik NOL!
```

10. **Mamaguf (Gufron, suara penjelas)**

```
Tenang, besok ada kata baru.
Masih penasaran? Main Latihan sepuasnya.

KEPROK ATUH!

Ayo, tebak kata hari ini!
```

11. **Santri**

```
Kamu biasanya kebuka di tebakan ke berapa? Tulis di komentar!
```

## Struktur dan visual (rencana)
Aturan 09 sampai 16, "Pelajaran 14 dan 15", dan "Audit motion designer sosmed" (SKILL.md) berlaku: anti-diam, transisi bervariasi, jari telunjuk, penanda dari `ui()`/`tap_at()` lolos `frames --marks`, close-up `L5` maks 1,2 dtk, grid kanvas `BG_GRID='lines'`. Rekaman belum ada: kolom Visual menyebut layar yang harus direkam (lihat "Layar yang dibutuhkan" di Catatan untuk Tuan); waktunya dipetakan `vidmap.py` setelah rekaman masuk.

Kode tata letak dan warna: `L1` standar, `L2` layar penuh, `L3` kinetik, `L4` split, `L5` close-up, `L6` UI zoom; latar `navy`, `teal`, `plum`, `maroon`, `sun`.

| # | Beat / kalimat | Tata letak | Warna | Visual | Transisi masuk | Suara |
|---|---|---|---|---|---|---|
| 1 | SANTRI: kalah sama kata empat huruf! Empat huruf aja kalah? Itu pasti Tujuman | `L1` poster | `maroon` | Frame 0 bergerak: empat petak kosong raksasa (masing-masing sekitar 190 px) bergetar, tanda silang merah menumpuk di bawahnya satu per satu, enam hati di atas tinggal satu dan berkedip; `kwords` "KALAH SAMA / KATA EMPAT HURUF?" (kata kunci kuning); Duo Santri `confused` | (awal) | `scratch`, `boing` |
| 2 | Muridku sekalian, tujum itu artinya tebak; Tujuman, tebak kata Melayu Sambas tiap hari | `L3` kinetik (`--sparse`) | `plum` | Empat petak dari hook terbang ke tengah dan membalik satu per satu jadi T-U-J-U-M (petak kelima menyusul), lalu "= TEBAK" berwarna hijau; `hswap` ke "Tujuman" + chip "tebak kata harian" | `match` (petak hook) | `chime`, `tick` per petak |
| 3 | Buka Eksplorasi, ketuk Permainan, lalu Tujuman | `L6` UI zoom, `PIP` | `navy` | Rekaman: grid Eksplorasi, `tap_at` ubin "Permainan", hub Permainan (Tujuman, Merangkai), `tap_at` baris "Tujuman"; loupe ke subjudul "Tebak kata Melayu Sambas hari ini" | `sweep` | `tick`, `tap` |
| 4 | Baca petunjuk, isi petak, kirim tebakan | `L6` UI zoom, `PIP` | `navy` | Rekaman puzzle harian: kotak "Petunjuk" (loupe), petak kosong, jari mengetik di pad huruf, tombol "Kirim tebakan" (`ui()`); tiga ketukan dalam 2 dtk | `stack` | `tap` beruntun |
| 5 | ARMAN: Pasti BUKA! B hijau; U dan A kuning; K abu | `L2` layar penuh | `teal` | Empat petak besar digambar ulang (sekitar 200 px, huruf 120 px) mengetik B-U-K-A, lalu membalik satu per satu tepat di kata warnanya: B hijau, U dan A kuning, K abu; label pendek di bawah tiap warna ("pas", "ada", "nggak ada"); gelembung Arman `say` di kiri bawah; warna mengikuti sheet "Cara bermain" (cek di rekaman) | `whip` | `flip` per petak |
| 6 | Jawabannya ternyata BATU. ARMAN: Kepalaku yang batu! | `L5` close-up | `maroon` | Baris jawaban B-A-T-U hijau semua di atas; close-up Arman `laugh` (1,0 dtk) mengetuk kepalanya sendiri, batu kartun kecil memantul dari kepalanya (lelucon untuk diri sendiri, bukan orang lain) | `zoom` | `boing`, `crowd_laugh` |
| 7 | Enam nyawa; salah ketik jadi kata di luar kamus, nyawa aman | `L4` split | `navy` | Kiri: enam hati, satu pecah di "nyawa" (tebakan salah valid); kanan: toast asli "Kata belum ada di kamus" (rekaman, `ui()`), hati tetap utuh dengan perisai kecil | `cut` | `pop`, `blip` |
| 8 | BAIM: Nyontek jawaban Napi aja! INAMA SYUDUDU! | `L1` | `plum` | Duo Baim mengintip HP Napi dari samping (mata menyipit); pada INAMA `HOLD` singkat, `bigchip`, HP Napi berbalik menjauh | `sweep` | `chime`, `crowd_ooh` |
| 9 | Kata harian tiap orang bisa beda; contekanmu belum tentu cocok | `L4` split | `plum` | Dua HP berdampingan berlabel "Baim" dan "Napi": petak 5 vs 7; jawaban contekan Baim mengisi petak, baris bergoyang merah + toast "Panjang huruf tidak cocok" (teks ARB persis) | `match` (HP Napi dari beat 8) | `scratch` |
| 10 | Kebuka? Ketuk Pelajari, artinya langsung muncul | `L6` UI zoom, `PIP` | `navy` | Rekaman layar menang "Pas. Kata hari ini kebuka." + "Terbuka dalam N tebakan" (loupe), `tap_at` "Pelajari", halaman kata di kamus terbuka | `glitch` | `success`, `tap` |
| 11 | Menang tiap hari, streak naik; sehari satu kata, makin fasih | `L2` layar penuh | `teal` | Baris tujuh hari dengan api yang membesar dan angka "Streak: 1 hari" naik ke "7 hari" (teks ARB `tujumanStreakLabel`); kartu kata menumpuk jadi buku kecil | `whip` | `tick` beruntun |
| 12 | BETUL APA BETUL? + BETULLL! | `L3` | `navy` | `bigchip` + `crowd()` | `cut` | `crowd_betul` |
| 13 | Pamerkan kotak hijau ke Linimasa, Jinye, atau grup keluarga | `L6`, `PIP` | `plum` | Rekaman sheet "Bagikan kemenanganmu" (tiga pilihan, tanpa benar-benar memposting); grid emoji hijau-kuning-putih terbang ke tiga kartu generik (ikon linimasa, Jinye, gelembung chat berlabel "grup keluarga", tanpa logo merek) | `match` (grid dari layar menang) | `whoosh` |
| 14 | NAPI: Kalah sekali, streak balik nol! Tenang, besok ada kata baru; Latihan sepuasnya | `L5` lalu `L1` | `maroon` | Close-up Napi `shock` (1,0 dtk), api streak padam jadi asap "0"; lalu Duo Napi lega, kalender membalik ke "besok" dan chip "Latihan" dengan simbol tak hingga | `zoom` | `boing`, `pop` |
| 15 | KEPROK ATUH! | `L3` | `sun` | Chip besar, kerumunan bertepuk tangan | `cut` | `claps`, `crowd_cheer` |
| 16 | CTA: tebak kata hari ini; SANTRI: kebuka di tebakan ke berapa? | `L1` | `sun` | Ponsel dengan puzzle harian (rekaman) + jalur "Eksplorasi > Permainan > Tujuman"; kartu komentar dengan angka 1 sampai 6 memantul bergantian; `loop` ke hook (petak bergetar) | `iris` | `swell` |

Transisi berurutan: match, sweep, stack, whip, zoom, cut, sweep, match, glitch, whip, cut, match, zoom, cut, iris. Tidak ada jenis sama berturut-turut; tiga `match` dibawa objek (petak hook, HP Napi, grid emoji); `sweep` 2 dari 15. INAMA (beat 8) sebelum BETUL (beat 12), kebalikan urutan 16. BETUL dan KEPROK berjarak satu babak (beat 13 dan 14, empat kalimat).

**Cek audit komposisi rencana:** `L1` di 4 dari 16 beat (1, 8, 14 sebagian, 16), tidak ada kode lebih dari 2 kali berturut-turut (`L6` di 3 dan 4); latar 5 keluarga (navy 5, plum 4, maroon 3, teal 2, sun 2; terbanyak 31 persen); `PIP` di 4 beat rekaman.

**Momen lucu (minimal 3, tersebar):** kalah sama kata empat huruf (hook), Arman sok tahu menebak BUKA lalu "kepalaku yang batu" (beat 5 sampai 6), Baim mau nyontek dan kalah oleh aturan (beat 8 sampai 9), streak Napi balik nol (beat 14), penutup adu angka tebakan.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Tujuman ada di Eksplorasi > Permainan, baris "Tujuman", subjudul "Tebak kata Melayu Sambas hari ini" | `mobile/lib/features/entertainment/presentation/pages/permainan_list_page.dart` (id `tujuman`, path `/entertainment/tujuman`); ARB `tujumanTitle`, `tujumanListSubtitle` |
| *tujum* = tebak | `csv/009-warga-tiktok-ibnulmutaki_20261103_230636:tiktok.com.csv` (baris `tujum,tebak`); data kosakata warga, belum diverifikasi kamus lain |
| Baca petunjuk, petak = jumlah huruf, ketik di pad, Kirim tebakan | ARB `tujumanHowToStepClue`, `tujumanHowToStepTiles`, `tujumanHowToStepType`, `tujumanSubmitCta` |
| Hijau/kuning/abu | ARB `tujumanHowToColorCorrect`, `tujumanHowToColorPresent`, `tujumanHowToColorAbsent` |
| Contoh BATU dan BUKA: B hijau, U dan A kuning, K abu | ARB `tujumanHowToExampleCaption`; aturan dua pass `docs/TUJUMAN.md` "Tiles" |
| 6 nyawa; kata di luar kamus, panjang salah, tebakan ulang tidak makan nyawa | ARB `tujumanHowToStepLives`; toast `tujumanToastNotInDict`, `tujumanToastWrongLength` |
| Kata harian ganti tiap hari, tiap pemain bisa dapat kata berbeda | ARB `tujumanHowToStepDaily`; `docs/TUJUMAN.md` "Keputusan terkunci" (puzzle harian per pemain) |
| "Pas. Kata hari ini kebuka.", Pelajari membuka halaman kata | ARB `tujumanWinTitle`, `tujumanLearnShort`; `tujuman_page.dart` `onLearn` -> `context.push('/words/...')` |
| Streak naik tiap menang harian, kembali nol saat kalah atau bolos sehari, latihan tidak menyentuh | `mobile/lib/features/tujuman/data/tujuman_streak_prefs.dart` (`recordDailyWin`, `recordDailyLose`, `syncOpenDaily`); ARB `tujumanStreakLabel`, `tujumanHowToStepDaily` |
| Bagikan ke Linimasa, Jinye, aplikasi lain (teks emoji) | ARB `tujumanShareSheetTitle`, `tujumanShareTargetLinimasaSubtitle`, `tujumanShareTargetJinye`, `tujumanShareTargetSystemSubtitle`; `tujuman_share.dart` (emoji 🟩 🟨 ⬜) |
| "Besok ada puzzle baru", Latihan sepuasnya | ARB `tujumanLoseSubtitle`, `tujumanPractice`; `docs/TUJUMAN.md` (latihan kata acak, unlimited) |
| API Tujuman hidup di staging | `curl https://sambasku-staging.iamutaki.com/api/v1/tujuman/daily` -> 401 "Token tidak disertakan" (rute ada, perlu login), 2026-12-22 |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Dibuat mandiri:** topik, sudut, pemeran, dan naskah dipilih sendiri sesuai izin mode mandiri (AGENTS.md). Semua bisa diganti.
- **Suara belum dipilih:** Santri, Arman, Baim, dan Napi masih "(belum dipilih)" di tabel "Suara karakter" `skill/karakter.md`. Pilihkan dan catat sebelum generate (Enggar dan Rino dari 16 juga belum tercatat).
- **Sudah rilis?** Tujuman ada di kode dan API staging. Pastikan sudah ada di versi aplikasi yang terpasang di Play Store/App Store sebelum video diunggah; kalau belum, CTA bisa jadi "segera di update berikutnya".
- **Arti *tujum*:** dari data kosakata warga (TikTok), belum dicek silang. Kalau Tuan tahu arti yang lebih tepat, baris "tujum itu artinya tebak" tinggal diganti.
- **Layar yang dibutuhkan (rekam lebar 1080 px kalau bisa, pelajaran 16; tema bebas):**
  1. Eksplorasi > ubin Permainan > hub Permainan (Tujuman dan Merangkai) > Tujuman.
  2. Sheet "Cara bermain" (gulir sampai contoh BATU/BUKA dan arti warna), lalu "Mengerti".
  3. Puzzle harian: kotak Petunjuk (buka "Lihat petunjuk lengkap"), petak kosong, mengetik di pad, "Kirim tebakan"; satu tebakan salah yang valid (nyawa berkurang) dan satu kata di luar kamus (toast "Kata belum ada di kamus", nyawa tetap).
  4. Layar menang "Pas. Kata hari ini kebuka." dengan "Terbuka dalam N tebakan" dan streak, lalu ketuk Pelajari sampai halaman kata terbuka.
  5. Sheet "Bagikan kemenanganmu" (cukup dibuka, tidak perlu diposting).
  6. Mode Latihan (satu puzzle).
  7. Opsional: layar kalah "Nyawa habis" (dari Latihan), supaya beat 14 memakai layar asli.
  Akun di rekaman sebaiknya akun uji; nama akun lain di Linimasa diblur saat produksi.
- **Pengganti merek:** sengaja "grup keluarga", bukan nama aplikasi chat tertentu, supaya tidak menyebut merek pihak lain.
- **Backsound:** `betantang_mate.mp3` (giliran; 16 memakai sambas_teladan).
- **Lawan dominan Santri:** belum pernah dominan dan wataknya polos, cocok untuk pemain yang kalah tebakan. Kalau Tuan mau tokoh lain, dua baris `SANTRI:` tinggal diganti labelnya.

## Catatan produksi v1
- **Bahan dari Tuan:** satu take suara (lima suara) dan tiga screenshot: hub Permainan, puzzle sedang dimainkan, postingan hasil di Linimasa. Belum ada rekaman layar, jadi ketuk Eksplorasi, arti warna (BUKA lawan BATU), toast kamus, layar menang, halaman kata, streak, dan tujuan bagikan digambar ulang dengan teks ARB dan warna petak asli (`tujuman_tile_row.dart`: hijau `#6AAA64`, kuning `#C9B458`).
- **Halaman kata "nyaman":** arti kata ini tidak ditemukan di data kosakata repo, jadi kartu Pelajari hanya menampilkan lema dan garis placeholder, tanpa arti karangan. Kalau Tuan merekam halaman kata asli, adegan itu bisa diganti.
- **Privasi:** nama akun di screenshot postingan diblur saat render (`input/assets_meta.json`). Ilustrasi kartun di hub Permainan bukan wajah orang sungguhan.
- **Tujuan bagikan** digambar sebagai kartu polos tanpa logo: Linimasa, Jinye, grup keluarga.

## Pola yang dipakai
- Hook = pengakuan malu yang lucu ("kalah sama kata empat huruf"), dibalas presenter dengan godaan ringan, lalu arti kata Sambas *tujum* sebagai jembatan budaya (pola arti kata dari 16, isi berbeda).
- Cara main dijelaskan lewat kesalahan murid memakai contoh resmi aplikasi (BUKA untuk BATU), jadi tiap warna punya contoh konkret di layar dan sekaligus jadi lelucon; Arman menertawakan dirinya sendiri.
- Aturan adil ("kata di luar kamus nggak makan nyawa") dibingkai sebagai kabar baik untuk yang suka salah ketik.
- INAMA membalik niat nyontek (kata harian tiap orang bisa beda), ditaruh sebelum BETUL (16: sesudah); BETUL di klaim kebiasaan belajar ("sehari satu kata, lama-lama makin fasih"); KEPROK berjarak satu babak.
- Penutup memancing angka (1 sampai 6) yang gampang dijawab dan mengundang adu skor, menyambung ke hook (loop: siapa yang kalah).
