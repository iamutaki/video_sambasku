# Pengelolaan konten: strategi, tayang, dan evaluasi

Rujukan untuk enam skill di `.agents/skills/` (content-strategist, social-seo, retention-reviewer, motion-director, publishing, content-analyst). Kapan dibaca: saat memilih sudut episode, menyiapkan turunan, memeriksa kesiapan tayang, dan membaca hasil setelah tayang. Baca bagian yang sedang dikerjakan saja. Aturan produksi tetap di `SKILL.md` dan file rujukannya; kalau bertentangan, aturan itu yang menang.

Semua perintah di bawah dijalankan dari akar repo.

| Perintah | Hasil |
|---|---|
| `python3 engine/content.py audit [NN]` | tahap tiap episode, bahan yang kurang, FAIL dan WARN |
| `python3 engine/content.py dashboard` | `dashboard.html` lokal: antrean, kalender, performa |
| `python3 engine/content.py init` | `performance.json` kosong untuk episode yang belum punya |
| `python3 engine/content.py record NN --data FILE.json` | simpan angka satu unggahan |
| `python3 engine/content.py review NN --confirm ...` | catat pemeriksaan manual atas video akhir |
| `python3 engine/variants.py videos/NN_slug [--only cards\|video] [--png]` | pratinjau turunan di `work/build_variants/` |

`NN` boleh diganti nama folder lengkap. Nomor 06 dipakai dua episode, jadi tulis nama foldernya. `dashboard.html`, `performance.json`, dan catatan QA tidak di-track karena repo ini publik.

## Strategi dan kalender

Isi `videos/NN_slug/strategy.md` sebelum menulis naskah. `new_episode.py` membuat kerangkanya. Satu label satu baris, karena alat membacanya per baris.

1. **Mulai dari orangnya.** `Penonton`, `Masalah`, dan `Emosi` menyebut satu orang di satu kejadian. "Pengusul yang pernah ditolak" bisa ditulis naskahnya, "semua warga Sambas" tidak.
2. **Satu tujuan, satu tindakan, satu ukuran.** `Ukuran` memakai salah satu dari `views`, `shares`, `saves`, `comments`, `profile_visits`, `followers`, `clicks`, `installs`, `retention_3s_pct`, `completion_pct`, `search_pct`, `avg_watch_s`. Pilih yang paling dekat dengan tujuannya: tutorial ke `saves`, pertanyaan ke `comments`, nostalgia ke `shares`.
3. **`Interaksi`** sama maksudnya dengan penutup naskah dan bisa dijawab orang yang belum memasang aplikasi (`copywriting.md` bagian 6).
4. **`Pembuka`** disalin persis dari dialog pertama. Kalau naskah berubah, ubah juga di sini.
5. **`Hipotesis`** memuat satu perubahan dan satu akibat yang bisa diukur. `Pembanding` hanya berbeda di hal itu. `Jendela` diisi `24h`, `72h`, atau `7d`.

Mulai episode 23, label yang kosong menghasilkan FAIL begitu naskahnya berisi dialog.

**Komposisi seri.** Porsi awal ini rancangan yang belum diuji. Sesuaikan setelah ada data tayang.

| Format | Porsi |
|---|---:|
| Edukasi fitur | 25% |
| Tebak kosakata | 20% |
| Komedi | 20% |
| Budaya dan nostalgia | 15% |
| Interaksi | 10% |
| Cerita pengembangan | 10% |

Sebelum memilih episode baru, cocokkan `videos/README.md` dengan `app_facts.md`, lalu lihat format yang paling jarang muncul di episode terakhir.

**Kalender.** `videos/calendar.csv` berisi usulan. Tanggal dan keputusan posting tetap dari Tuan. Kolomnya `date` (YYYY-MM-DD), `episode` (nama folder lengkap), `format` (`utama`, `singkat`, `kuis`, `story`, `poster`, `carousel`), `channel`, dan `goal`. Dashboard menolak episode atau format yang tidak dikenal. Jangan menaruh video utama di tanggal dekat kalau suara atau layarnya belum ada.

## Riset pencarian

Langkah riset, tabel sumber, dan aturan caption ada di `copywriting.md` bagian 7. Hasilnya diringkas di bagian "Pencarian" pada `strategy.md`.

- **`Frasa utama`** adalah kata yang orang ketik. Pilih satu frasa. Ikuti aturan trailer di panduan copywriting bagian 7. Kalau frasa membocorkan fitur atau terasa dipaksakan, simpan di strategi dan jelaskan alasan saat audit mengingatkan.
- **`Pertanyaan pencarian`** ditulis seperti orang bertanya: "Di mana melihat jadwal festival di Sambas?"
- **`Judul pencarian`** menjawab pertanyaan itu dan hanya menjanjikan yang tampil di video.
- **Bedakan kandidat dari bukti.** Frasa yang belum dicek volumenya ditulis sebagai usulan. TikTok Creator Search Insights dan laporan penelusuran YouTube Studio butuh akun Tuan, jadi minta datanya kalau diperlukan.
- Riset yang lebih tua dari 30 hari memunculkan WARN. Buka lagi sumbernya sebelum tayang, terutama untuk acara bertanggal.

Serahkan empat hal dalam satu tabel pendek: sumber, frasa yang diambil, kalimat caption atau alasan frasa disimpan di strategi, dan hasil `check_narasi.py --copy --post`.

## Retensi

Aturan hook, anti-diam, dan loop ada di `retensi.md`; cara menahan jawaban ada di `copywriting.md` bagian 3. Bagian ini untuk membedah satu episode.

1. **Catat detik kejadiannya:** masalah terdengar, petunjuk pertama, jawaban utama, lelucon, dan pertanyaan penutup. Ambil dari `asr.json` atau `timing.json`, bukan perkiraan.
2. **Cari tempat orang bisa pergi:** jawaban yang terlalu lama, dua babak dengan isi sama, atau lelucon yang menunda langkah berikutnya. Di pratinjau episode 35, arti talok baru muncul di detik 34,6.
3. **Cek pengulangan antarepisode.** `content.py audit` memberi WARN kalau kata pembuka atau lawan bicara yang sama muncul di dua dari lima episode sebelumnya, atau ada dialog yang berulang. Alat hanya menunjukkan, kamu yang menilai apakah itu ciri khas atau kebiasaan.
4. **Usulkan satu perbaikan beserta detiknya.** Contoh: "Majukan jawaban dari 34,6 ke 7 sampai 15." Naskah yang sudah direkam tidak diubah tanpa izin Tuan.

Sebut sebagai **dugaan** selama belum ada data tayang. Kurva retensi dari Tuan dibaca menurut `copywriting.md` bagian 9.

## Gerak

Baca `karakter.md` (ekspresi, `ACTING`) dan `visual.md` (gerak, transisi) dulu. Rencana gerak ditulis per beat: apa yang dilihat, siapa yang bereaksi, dan apa yang berubah.

**Arah tatapan.** `GAZE` untuk presenter dan `LGAZE` untuk lawan bicara membuat wajah mengarah ke objek yang sedang dibahas.

```python
GAZE=[(12.4,14.0,-0.6,-0.8)]      # mulai, selesai, x, y
LGAZE=[(12.7,14.0,0.4,-0.8)]
```

- `x` dan `y` antara -1 dan 1 menurut layar: positif berarti kanan dan bawah. Karakter yang dicerminkan disesuaikan otomatis.
- Wajah mulai menoleh dalam 0,16 detik dan kembali dalam 0,24 detik. Beri rentang minimal sekitar 0,6 detik supaya arahnya sempat terbaca.
- Satu objek satu rentang, jangan bertumpuk. Kalau dua rentang beririsan, hanya yang pertama dipakai.
- Di `DUO`, tatapan mengambil alih gerak mendengarkan selama rentangnya, lalu kembali halus. Beri jeda sekitar 0,3 detik antara dua karakter supaya tidak menoleh serentak.
- Yang bergeser fitur wajah, bukan bola mata. Cek still tepat di tengah rentang, juga saat bertepatan dengan `REACT`.

**Baca tanpa suara.** Lihat lembar kontak tanpa membaca naskah. Masalah, bukti, dan jawabannya harus tetap bisa diikuti. Ekspresi memakai wajah dan badan; simbol di sekitar kepala bisa dimatikan dengan `REACTION_MARKS=False`.

Setelah mengubah `char4.py` atau `scene_kit.py`, jalankan `check_acting.py` dan bandingkan still episode 12 (`engine/README.md`).

## Persiapan tayang

**Turunan.** Satu episode bisa menjadi video singkat, kuis, story, poster, dan carousel. Isinya diatur di `videos/NN_slug/variants.json`; contoh lengkap ada di episode 35.

- `source` adalah pratinjau tanpa suara 1080x1920 30 fps di `work/`. `cuts` berisi rentang detik dari sumber itu: `singkat` 20 sampai 30 detik, `kuis` 10 sampai 15 detik.
- Tiap turunan punya caption sendiri di `captions`. Aturannya sama dengan `caption.txt`, dan tagarnya harus ada di riset episode.
- `story-poll` adalah story tanpa tombol. Pasang polling asli dari platform di ruang kosongnya.
- Hasilnya masih pratinjau. Potongan bersuara dibuat dari video akhir, bukan dari berkas ini.
- `work/build_variants/` tidak di-track dan ikut terhapus `clean.sh --delete` saat episode ditandai selesai.

**Pemeriksaan akhir.** `assemble.py` dan `capt.py` menjalankan `qa.py`, yang menulis `*.qa.json` di samping tiap video. Setelah keduanya PASS, tonton kedua video, lalu catat:

```bash
python3 engine/content.py review NN --confirm mute privacy facts credits composition cover
```

| Tanda | Yang sudah kamu cek sendiri |
|---|---|
| `mute` | cerita bisa diikuti tanpa suara |
| `privacy` | wajah dan nama akun orang biasa sudah diblur |
| `facts` | angka, label, dan klaim cocok dengan tabel Fakta |
| `credits` | kredit lagu cocok dengan lagu yang dipakai dan izinnya `izin` |
| `composition` | teks terbaca di HP, tidak ada yang tertutup tombol platform |
| `cover` | cover terbaca di potongan 3:4 |

Jangan mencentang yang belum dilihat. Catatan ini terikat pada berkasnya: kalau video, cover, naskah, caption, atau strategi berubah, statusnya kembali dan harus diperiksa lagi.

**Serah ke Tuan.** Beri daftar singkat: video dan cover, caption, usulan tanggal, serta hal yang belum terverifikasi. Tahap "Siap tayang" berarti bahan lengkap. Mengunggah tetap keputusan Tuan, dan `metadata.json` baru diubah ke `true` setelah Tuan mengunggah.

## Evaluasi

Angka hanya dari Tuan atau dasbor platform. Yang tidak diketahui dikosongkan, jangan diisi nol atau diperkirakan.

1. Ambil angka setelah 24 jam, 72 jam, dan 7 hari. Alat menolak pengukuran yang lebih cepat dari jendelanya.
2. Tulis satu unggahan per berkas JSON di luar folder yang di-track, lalu jalankan `record`. Waktu wajib memakai zona (`+07:00`).

```json
{
  "platform": "tiktok",
  "format": "utama",
  "variant": "v1",
  "published_at": "2026-12-10T10:00:00+07:00",
  "duration_s": 80,
  "snapshots": {
    "24h": {"measured_at": "2026-12-11T11:00:00+07:00", "views": 1000, "saves": 12}
  }
}
```

3. Untuk jendela berikutnya, kirim lagi unggahan yang sama dengan semua `snapshots` sebelumnya. Angka yang sudah tersimpan tidak bisa ditimpa. `platform`: `tiktok`, `instagram`, `youtube`, `facebook`.
4. Setelah ada data `7d`, tambahkan `review` berisi `observation`, `next_change`, dan `decision` (`keep`, `test`, atau `stop`).

**Membaca hasil.** Bandingkan unggahan dengan platform, format, dan jendela yang sama. Pakai angka per 1.000 tayangan dan durasi tonton relatif, karena jumlah tayangan sendiri tidak menunjukkan isi mana yang lebih baik. Kuis 14 detik tidak dibandingkan dengan video utama 80 detik.

**Laporan ke Tuan** memuat empat hal: yang terlihat, keterbatasannya (jumlah unggahan, beda waktu atau jangkauan), keputusan, dan satu percobaan berikutnya. Satu video belum cukup untuk menyatakan pola.

Pelajarannya ditulis di "Catatan untuk episode berikutnya" pada `narasi.md` tanpa angka mentah, kecuali Tuan mengizinkan angkanya masuk repo publik. Pola yang muncul di dua episode atau lebih mengikuti `pelajaran.md` "Retro per episode" poin 6.
