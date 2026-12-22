---
episode: 06_pantun
judul: "Berbalas pantun, warisan Melayu Sambas, di SambasKu"
fitur: Pantun (tulis 4 baris + cek rima, rekam suara, berbalas, reaksi)
tanggal: 2026-12-20
durasi_detik: 102.4
jumlah_kata: 217
tempo_kata_per_detik: 2.12 (lebih lambat dari 05 karena pantun dibaca berirama)
audio: videos/06_pantun/input/pantun.mp3
video: "videos/06_pantun/work/SambasKu Pantun v1.mp4" (+ captions, cover)
backsound: sambas_kote_budaye.mp3 (lisensi: belum)
status: video jadi (v1), belum diposting
---

# Berbalas pantun, warisan Melayu Sambas, di SambasKu

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Hook (baris 1-2) wajib bikin penasaran di detik 1-3.

Pisang amas dibawa belayar, masak sigek di dalam patti...
Hayo, lanjutannya apa? Jawabannya ada di akhir video.

Warga Sambas sekalian, pantun itu napas budaya Melayu, termasuk Melayu Sambas.
Di Sambas, pantun hidup di acara pernikahan, salah satunya tradisi mulang-mulangkan, saat pengantin diserahkan dengan untaian pantun.
Isinya macam-macam: nasihat agama, cinta, sampai sindiran halus.
Tapi sekarang, berbalas pantun makin jarang terdengar.
INAMA SYUDUDU!

Karena itu, SambasKu punya fitur Pantun. Buka Eksplorasi, lalu pilih Pantun.
Cara buat pantunnya ada dua.
Pertama, tulis. Ketuk Buat pantun, lalu isi empat baris: dua baris pembayang, dua baris isi.
Misalnya: Paggi ke Sambas malli ikan, singgah bantar mali keropok. Panton Sambas usah dilupakan, biar budaya daan lapok.
Kalau rimanya meleset, SambasKu langsung menegur: baris satu dan tiga belum berima.
Kalau sudah pas, muncul tulisan pola rima cocok. Tinggal ketuk Kirim.
Kedua, rekam. Malas mengetik? Pilih Rekam suara, lalu bacakan pantunmu, tujuh sampai enam puluh detik.

Nah, serunya: pantunmu bisa dibalas warga lain, pakai pantun juga, ditulis atau direkam.
Dibalas, dibalas lagi, sampai ada yang kehabisan kata.
Suka pantunnya? Tahan tombol hati untuk kasih reaksi.

Oh iya, lanjutan pantun tadi: utang emas boleh dibayar, utang budi dibawak mati.
Tebakanmu benar? BETUL APA BETUL?

KEPROK ATUH!
Yuk, hidupkan lagi pantun Sambas bersama SambasKu.
Kamu masih ingat pantun dari nenek atau ibumu? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Model dengan audio tag, stability Natural, suara narator sama dengan 03 sampai 05. Panduan: `README.md` bagian "Generate voice (ElevenLabs)". Pantun dibaca berirama (jeda di koma, tekanan di kata akhir yang berima); pantun pembuka berhenti menggantung.

**Wajib logat Sambas untuk semua baris pantun** (pembuka, contoh, jawaban; aturan Tuan). Tag `[Sambas Malay accent]` di v3 hanya membantu, jadi dengarkan hasilnya dan generate ulang sampai bunyinya Sambas:
- Konsonan ganda dibaca tegas dan tertahan: *pat-ti*, *pag-gi*, *mal-li*.
- *a* di akhir kata dibaca *a* jelas (bukan *e* seperti Melayu Pontianak): *dibawa*, *budaya*.
- *o* pada *panton*, *keropok*, *lapok* dibaca *o*, bukan *u*.
- Kalau logat tetap meleset, rekam baris pantun dengan suara penutur Sambas (mis. Tuan) dan sisipkan di audio narasi.

```
[Sambas Malay accent, rhythmic] Pisang amas dibawa belayar... masak sigek di dalam patti...
[curious] Hayo, lanjutannya apa? [playfully] Jawabannya ada di akhir video.

[warmly] Warga Sambas sekalian, pantun itu napas budaya Melayu, termasuk Melayu Sambas.
[storytelling] Di Sambas, pantun hidup di acara pernikahan, salah satunya tradisi mulang-mulangkan, saat pengantin diserahkan dengan untaian pantun.
Isinya macam-macam: nasihat agama, cinta, sampai sindiran halus.
[serious] Tapi sekarang, berbalas pantun makin jarang terdengar.

[dramatic] INAMA SYUDUDU!

[cheerful] Karena itu, SambasKu punya fitur Pantun. Buka Eksplorasi, lalu pilih Pantun.
[friendly] Cara buat pantunnya ada DUA.
Pertama, TULIS. Ketuk Buat pantun, lalu isi empat baris: dua baris pembayang, dua baris isi.
Misalnya: [Sambas Malay accent, rhythmic] Paggi ke Sambas malli ikan... singgah bantar mali keropok... Panton Sambas usah dilupakan... biar budaya daan lapok.
[playfully] Kalau rimanya meleset, SambasKu langsung menegur: baris satu dan tiga belum berima.
[cheerful] Kalau sudah pas, muncul tulisan: pola rima cocok. Tinggal ketuk Kirim.
[teasing] Kedua, REKAM. Malas mengetik? Pilih Rekam suara, lalu bacakan pantunmu, tujuh sampai enam puluh detik.

[excited] Nah, serunya: pantunmu bisa dibalas warga lain, pakai pantun juga, ditulis atau direkam.
[laughs] Dibalas, dibalas lagi, sampai ada yang kehabisan kata.
[friendly] Suka pantunnya? Tahan tombol hati untuk kasih reaksi.

[playfully] Oh iya, lanjutan pantun tadi: [Sambas Malay accent, rhythmic] utang emas boleh dibayar... utang budi dibawak mati.
[teasing] Tebakanmu benar? BETUL APA BETUL?

[excited] KEPROK ATUH!

[warmly] Yuk, hidupkan lagi pantun Sambas bersama SambasKu.
[curious] Kamu masih ingat pantun dari nenek atau ibumu? [cheerful] Tulis di komentar ya!
```

## Struktur dan visual (rencana)
Ikuti `SKILL.md` bagian "Retensi": hook visual di frame pertama, kamera bergerak di layar (`vk`), jari saat ketuk, SFX + reaksi di punchline, `POPOUT`, `teaser`.

| # | Kalimat | Beat | Visual yang direncanakan |
|---|---|---|---|
| 1 | Pisang amas dibawa belayar, masak sigek di dalam patti... | Hook (detik 0) | Frame pertama: kartu pantun 4 baris, dua baris atas terketik, dua baris bawah kosong berisi "? ? ?"; presenter `confused` |
| 2 | Hayo, lanjutannya apa? Jawabannya ada di akhir video. | Open loop | `teaser` "jawabannya di akhir video", jam pasir kecil di kartu |
| 3 | Warga Sambas sekalian, pantun itu napas budaya Melayu ... | Konteks | Peta Kalimantan Barat, zoom ke Sambas, chip "Melayu Sambas" |
| 4 | Di Sambas, pantun hidup di acara pernikahan ... mulang-mulangkan ... | Tradisi | Ilustrasi pelaminan sederhana + gulungan pantun; chip "mulang-mulangkan" |
| 5 | Isinya macam-macam: nasihat agama, cinta, sampai sindiran halus. | Isi | Tiga kartu: Nasihat / Cinta / Sindiran halus |
| 6-7 | Tapi sekarang ... makin jarang terdengar. INAMA SYUDUDU! | Titik balik | Gulungan memudar berdebu + SFX `crickets`, lalu chip besar "INAMA SYUDUDU!" + reaksi `shock` |
| 8 | Karena itu, SambasKu punya fitur Pantun ... | Fitur | Ponsel: Eksplorasi, jari ketuk kategori Pantun |
| 9 | Cara buat pantunnya ada dua. | Peta langkah | Dua chip berdampingan: "1 Tulis" dan "2 Rekam" (tetap di pojok sepanjang bagian cara) |
| 10 | Pertama, tulis. Ketuk Buat pantun, lalu isi empat baris ... | Cara 1 | Chip "1 Tulis" menyala; jari ketuk Buat pantun; form 4 kolom, label pembayang/isi disorot bergantian (`vk` zoom) |
| 11 | Misalnya: Paggi ke Sambas malli ikan ... | Contoh | Baris terketik; kata akhir "ikan/dilupakan" kuning, "keropok/lapok" biru (ABAB) |
| 12 | Kalau rimanya meleset ... belum berima. | Lelucon | "ikan" diganti "roti", status merah "Baris 1 & 3 belum berima" + SFX `boing`, presenter `POPOUT` + `laugh` |
| 13 | Kalau sudah pas ... Tinggal ketuk Kirim. | Sukses | Status hijau "Pola rima ABAB cocok" + chime; jari ketuk Kirim |
| 14 | Kedua, rekam. Malas mengetik? Pilih Rekam suara ... | Cara 2 | Chip "2 Rekam" menyala; jari ketuk tab Rekam suara, gelombang suara bergerak, chip "7,5 - 60 detik" (teks asli aplikasi; narasi menyebut "tujuh") |
| 15-16 | pantunmu bisa dibalas ... sampai ada yang kehabisan kata. | Berbalas | Thread balasan menumpuk cepat (ikon teks dan ikon mic); terakhir chibi berkeringat + SFX `crickets` + reaksi `confused` |
| 17 | Suka pantunnya? Tahan tombol hati ... | Reaksi | Jari menahan ikon hati, emoji bermunculan |
| 18 | Oh iya, lanjutan pantun tadi: utang emas ... | Tutup loop | Kartu pantun pembuka kembali, dua baris bawah terisi; chime |
| 19 | Tebakanmu benar? BETUL APA BETUL? | Seruan | Chip putih + gelembung "?" + reaksi `laugh` |
| 20 | KEPROK ATUH! | Seruan | Chip besar + tepuk tangan + confetti, reaksi `jump` |
| 21-22 | Yuk ... Tulis di komentar ya! | CTA | Kartu CTA + kartu ajakan komentar sampai frame terakhir |

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Fitur Pantun ada di kategori Eksplorasi, subjudul "Berbalas pantun bersama warga Sambas" | `mobile/lib/features/explore/domain/explore_category.dart`; ARB `exploreCategoryPantun`, `exploreCategoryPantunSubtitle` |
| Tombol "Buat pantun"; dua mode "Tulis pantun" dan "Rekam suara"; tombol "Kirim" | ARB `pantunWrite`, `pantunComposeModeText`, `pantunComposeModeVoice` |
| Tepat 4 baris: Baris 1-2 pembayang, Baris 3-4 isi | ARB `pantunComposeLine1Hint` sampai `Line4Hint`; `docs/api/50-api-pantun.md` |
| Cek rima otomatis (pola ABAB atau AAAA); pesan "Baris {a} & {b} belum berima", "Pola rima {scheme} cocok" | `pantun_compose_page.dart` (`detectRhyme`, `pickRhymeScheme`); ARB `pantunComposeRhymeMismatchPair`, `pantunComposeRhymeOkScheme`; API 50 (rima tak cocok ditolak) |
| Rekam bacaan 7,5 sampai 60 detik, tanpa menulis baris (narasi dibulatkan jadi "tujuh" atas permintaan Tuan; rekaman di bawah 7,5 detik tetap ditolak aplikasi) | ARB `pantunComposeVoiceHint`, `pantunRecordAudioSubtitle` |
| Pantun bisa dibalas (berbalas), balasan juga ditulis 4 baris atau direkam | ARB `pantunReply`, `pantunReplies`; API 50 `/pantuns/:id/replies` |
| Tahan hati untuk memilih emoji reaksi | ARB `pantunReactionRowHint` |
| Contoh pantun Sambas ABAB (ikan/dilupakan, keropok/lapok) lolos cek rima tanpa peringatan; versi "roti" memunculkan "Baris 1 & 3 belum berima" | diuji dengan port `rhyme_check.dart` (`detectRhyme`, `pickRhymeScheme`); "naik sampan" sengaja tidak dipakai karena memicu peringatan akhiran pendek |
| Pantun Melayu Sambas dipakai dalam pernikahan; tradisi mulang-mulangkan (penyerahan pengantin) memakai pantun bermakna simbolik | [Litera UNY, Makna simbolik pantun dalam tradisi mulang-mulangkan pada masyarakat Melayu Sambas](https://jurnal.uny.ac.id/index.php/litera/article/view/4413) |
| Pantun pernikahan Melayu Sambas bertema Islam, cinta, dan budaya | [Litera UNY, The symbolic meaning of Malay Sambas marriage pantuns](https://jurnal.uny.ac.id/index.php/litera/article/view/84840) |
| Pantun pembuka adalah pantun Melayu klasik "Pisang emas dibawa berlayar ... hutang budi dibawa mati" (nasihat balas budi), disesuaikan Tuan ke bahasa Sambas, dipakai sebagai hook tebak-lanjutan | pantun tradisional, tanpa pengarang; versi Sambas dari Tuan |
| (tidak dipakai di naskah) UNESCO menetapkan pantun sebagai warisan budaya takbenda, 17 Desember 2020, usulan bersama Indonesia-Malaysia | [Setkab](https://setkab.go.id/unesco-tetapkan-pantun-sebagai-warisan-budaya-dunia-takbenda/); [Kompas](https://www.kompas.com/edu/read/2021/02/10/214740471/pantun-ditetapkan-jadi-warisan-budaya-takbenda-unesco) |

## Kaitan Sambas, Melayu, dan pantun (catatan riset)
- **Sambas adalah wilayah Melayu.** Kabupaten Sambas di pesisir barat laut Kalimantan Barat adalah bekas wilayah Kesultanan Sambas, kerajaan Melayu Islam; bahasa sehari-harinya Melayu Sambas (bahasa yang didokumentasikan SambasKu). Pantun adalah bentuk puisi lisan khas dunia Melayu, jadi pantun Sambas adalah bagian dari tradisi pantun Melayu yang lebih luas.
- **Pantun hidup di adat pernikahan.** Penelitian di jurnal Litera (UNY) mendokumentasikan pantun dalam tradisi *mulang-mulangkan* (penyerahan pengantin) masyarakat Melayu Sambas, dengan makna simbolik yang memadukan nilai Islam, cinta, dan budaya. Peneliti menyebut pantun sebagai warisan komunikasi lisan leluhur Melayu Sambas.
- **Istilah "pembayang".** Aplikasi memakai istilah Melayu *pembayang* untuk dua baris pertama (di sekolah Indonesia biasa disebut *sampiran*). Bisa jadi fakta menarik tambahan kalau durasi masih cukup.
- **Pengakuan dunia (dihapus dari naskah).** UNESCO menetapkan pantun sebagai Warisan Budaya Takbenda (17 Desember 2020), usulan bersama Indonesia dan Malaysia. Dikeluarkan dari naskah atas masukan Tuan: tidak menambah cerita Sambas dan makan sekitar 5 detik.
- **Yang sengaja tidak dipakai:** *tundang* (kesenian pantun, syair, dan musik) disebut sumber sebagai kesenian Melayu Kalimantan Barat secara umum, berkembang di Pontianak, bukan khas Sambas; status WBTb nasional untuk pantun Sambas tidak terkonfirmasi. Perluasan daftar UNESCO ke Brunei (2025) hanya dari satu sumber, jadi tidak disebut.

## Pola yang dipakai
- **Hook (detik 1-3):** pantun klasik yang menggantung (dua baris pembayang saja) + tantangan "lanjutannya apa?". Jawabannya ditahan sampai menjelang akhir (open loop), lalu ditutup dengan BETUL APA BETUL. Versi pertama ("lebih jago menggombal") ditolak Tuan: tidak nyambung ke isi dan langsung terjawab di detik 3.
- **Seruan:** `INAMA SYUDUDU!` satu kali di titik balik (dulu hidup, sekarang jarang terdengar, sesudah "Tapi"), `BETUL APA BETUL?` sesudah jawaban pantun pembuka, `KEPROK ATUH!` sebelum CTA. Tanpa ASKOLI/MAKOLI.
- **Nuansa lucu:** aplikasi "menegur" rima meleset, "malas mengetik?", berbalas sampai kehabisan kata, tebakan pantun pembuka.
- **Cara buat dibagi dua jelas:** "Pertama, tulis" dan "Kedua, rekam", ditandai chip 1/2 di layar.
- **Busur cerita:** hook tebak pantun -> akar budaya (Melayu Sambas, pernikahan) -> masalah (makin jarang) -> fitur: cara 1 tulis (cek rima), cara 2 rekam -> serunya berbalas -> jawaban hook -> CTA.

## Aset yang dibutuhkan untuk video
- Rekaman layar: Eksplorasi -> Pantun -> Buat pantun, ketik contoh pantun (sengaja salah rima dulu, lalu benar), ketuk Kirim; lalu Buat pantun lagi, tab Rekam suara, rekam sekitar 10 detik; buka satu thread berbalas, tahan hati.
- Screenshot: feed Pantun, detail pantun dengan beberapa balasan.

## Catatan untuk episode berikutnya
- Potongan adegan v1 (dtk): 8.65 / 14.3 / 22.2 / 27.0 / 32.4 / 37.7 / 45.95 / 65.3 / 71.95 / 77.8 / 81.9 / 85.05 / 94.05; CTA 95.4. Seruan dikoreksi dari segmen suara: INAMA 30.95, BETUL 92.98, KEPROK 94.23.
- Narasi jadi 102,4 dtk (perkiraan 90): pantun dibaca pelan berirama, tempo turun ke 2,12 kata/dtk. Untuk naskah berpantun, hitung durasi dengan tempo sekitar 2,1.
- Rekaman `buat_pantun.mp4` tidak berisi adegan mengetik; contoh pantun, teguran rima, "Pola rima ABAB cocok", dan tombol Kirim aktif digambar di atas frame form kosong (`form_img` di `render_video.py`), mengikuti teks asli aplikasi.
- Avatar pengguna di feed (dua rekaman) diblur per jendela waktu, kolom kiri x 10-64 (`assets_meta.json`). Audio rekaman `listing_dan_baca_pantun.mp4` (bacaan pantun pengguna) tidak dipakai.
- Ilustrasi pernikahan diambil dari header feed Pantun (ilustrasi aplikasi sendiri, warga berbalas pantun), karena belum ada ilustrasi pernikahan.
- Saat rekam layar: ketik pantun Sambas, dengan baris 1 "Paggi ke Sambas malli roti" (muncul teguran rima), lalu ganti "roti" jadi "ikan" (muncul "Pola rima ABAB cocok").
