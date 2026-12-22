---
episode: 11_usulkan_karya
judul: "Karya Sambas sering kita dengar, jarang tercatat"
fitur: Karya (katalog musik, film, buku Sambas) + Usulkan Karya (usulan karya oleh warga)
tanggal: 2026-12-21
durasi_detik: 86.48
jumlah_kata: 179
tempo_kata_per_detik: 2.07
audio: videos/11_usulkan_karya/input/ElevenLabs_audio_composition_2026-12-21T16_45_43.mp3
video: "videos/11_usulkan_karya/work/SambasKu Usulkan Karya v3.mp4" (+ captions, cover; v1 dan v2 disimpan)
backsound: betantang_mate.mp3 (izin: lagu daerah publik, ditetapkan Tuan)
presenter: gufron
lawan: ibnul
status: video jadi v3 (dibangun ulang di engine/: ponsel zoom 1 tanpa teks terpotong, semua sorotan dan ketukan dari OCR atau locate.py check pada frame yang tampil, frame rekaman ditahan selama sorotan, ikon nada vektor), menunggu review Tuan
---

# Karya Sambas sering kita dengar, jarang tercatat

Episode 03 sudah memperkenalkan fitur Karya (kenapa ada, isi musik-film-buku). Episode ini lanjut ke aksi: cara warga mengisi katalog lewat Usulkan Karya, pola tutorial ala 05_tambah_kata.

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Baris tanpa label = narator, dibawakan **Gufron sebagai presenter**. Baris `IBNUL:` = lawan bicara (suara kedua, logat Sambas). `PENONTON:` = suara kerumunan (efek, tidak dibaca, tidak dihitung kata).

IBNUL: Wak, lagu itok mantap inyan! Sapa yang nyanyi?
Pertanyaan bagus. Karya Sambas sering kita dengar, tapi mun nak nyarek kumpolan karya lokal sambas, perlu usaha sikit wak.
Nah, SambasKu sudah punya tempatnya: katalog Karya.
Di sana ada lagu, film, dan buku dari Sambas, tinggal cari.

IBNUL: Dari mane lengkapnye, Wak? Mana mungkin semua karya bisa terkumpul?
INAMA SYUDUDU!
PENONTON: Ooooh!
Memang tidak bisa, kalau dikerjakan sendirian.
Makanya katalog ini diisi warga: lewat Usulkan Karya.

Caranya cepat.
Buka Eksplorasi, ketuk Karya, lalu ketuk Usulkan karya.
Pilih jenisnya: usul lagu, usul film, atau usul buku.
Tambah cover kalau ada, tulis judulnya, lalu pilih nama kreatornya.
Kreatornya belum terdaftar? Buat nama baru, langsung jadi.
Punya tautan dengar, tonton, atau baca? Tempel. Kalau tidak, tidak apa-apa.
Pencet Kirim usulan.

Data kamu tidak harus lengkap.
Tim SambasKu meninjau dan melengkapi sisanya sebelum karya itu tayang.
Kamu tinggal pantau di Usulan karya saya: dari Menunggu tinjauan, sampai...
Sudah tayang, dan semua pengguna SambasKu bisa lihat!
BETUL APA BETUL?
PENONTON: BETULLL!

KEPROK ATUH!
PENONTON: (sorak + tepuk tangan)
Yuk, himpun karya Sambas bersama SambasKu.
Karya Sambas apa yang pertama mau kamu usulkan? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Generate per baris seperti 09 dan 10 (mudah pilih take). **Narrator** = suara narator yang sama dengan 03 sampai 10, dibawakan Gufron di layar. **Ibnul** = suara karakter Ibnul yang tetap (dipakai juga di 09); kalau suaranya belum ada daftar tetapnya, Tuan pilih dulu. Presenter menggebu-gebu (`SKILL.md` "Presenter bersemangat"). Baris `PENONTON:` tidak masuk dialog: setelah `BETUL APA BETUL?` beri `[long pause]` + baris kosong (sekitar 1,5 detik), seruan lain cukup baris kosong.

```
Ibnul: [Sambas Malay accent, pronounce e as é] [curious] Wak, lagu itok mantap inyan! Sapa yang nyanyi?

Narrator: [Sambas Malay accent, pronounce e as é] [warmly] Pertanyaan bagus. [serious] Karya Sambas sering kita dengar, tapi mun nak nyarék kumpolan karya lokal sambas, perlu usaha sikit wak.
Narrator: [cheerful] Nah, SambasKu sudah punya tempatnya: katalog Karya.
Narrator: Di sana ada lagu, film, dan buku dari Sambas, tinggal cari.

Ibnul: [Sambas Malay accent, pronounce e as é] [skeptical] Dari mané lengkapnyé, Wak? Mana mungkin semua karya bisa terkumpul?

Narrator: [dramatic] INAMA SYUDUDU!

Narrator: [confident] Memang tidak bisa, kalau dikerjakan sendirian.
Narrator: [proud] Makanya katalog ini diisi warga: lewat Usulkan Karya.

Narrator: [energetic] Caranya cepat.
Narrator: Buka Eksplorasi, ketuk Karya, lalu ketuk Usulkan karya.
Narrator: Pilih jenisnya: usul lagu, usul film, atau usul buku.
Narrator: Tambah cover kalau ada, tulis judulnya, lalu pilih nama kreatornya.
Narrator: [reassuring] Kreatornya belum terdaftar? Buat nama baru, langsung jadi.
Narrator: Punya tautan dengar, tonton, atau baca? Tempel. [casual] Kalau tidak, tidak apa-apa.
Narrator: Pencet Kirim usulan.

Narrator: [reassuring] Data kamu tidak harus lengkap.
Narrator: Tim SambasKu meninjau dan melengkapi sisanya sebelum karya itu tayang.
Narrator: [excited] Kamu tinggal pantau di Usulan karya saya: dari Menunggu tinjauan, sampai...

Narrator: [shouting] Sudah tayang, dan semua pengguna SambasKu bisa lihat!

Narrator: [playfully] BETUL APA BETUL? [long pause]


Narrator: [shouting] KEPROK ATUH!

Narrator: [energetic] Yuk, himpun karya Sambas bersama SambasKu.
Narrator: [curious] Karya Sambas apa yang pertama mau kamu usulkan? [cheerful] Tulis di komentar ya!
```

### Suara penonton
- `crowd_ooh` setelah INAMA SYUDUDU (pilihan).
- `crowd_betul` setelah BETUL APA BETUL (wajib, cek jeda narasi minimal 1,2 dtk).
- `crowd_cheer` di KEPROK ATUH (wajib).
Tiga momen, di bawah batas 5. Prompt Sound Effects ada di `SKILL.md` bagian "Suara penonton".

## Naskah untuk VoiceStudio
Dibuat otomatis oleh `narasi/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.

Suara yang dipakai: **Ibnul**, **Narrator (Gufron, suara narator)**.

1. **Ibnul**

```
Wak, lagu itok mantap inyan! Sapa yang nyanyi?
```

2. **Narrator (Gufron, suara narator)**

```
Pertanyaan bagus. Karya Sambas sering kita dengar, tapi mun nak nyarék kumpolan karya lokal sambas, perlu usaha sikit wak.
Nah, SambasKu sudah punya tempatnya: katalog Karya.
Di sana ada lagu, film, dan buku dari Sambas, tinggal cari.
```

3. **Ibnul**

```
Dari mané lengkapnyé, Wak? Mana mungkin semua karya bisa terkumpul?
```

4. **Narrator (Gufron, suara narator)**

```
INAMA SYUDUDU!

Memang tidak bisa, kalau dikerjakan sendirian.
Makanya katalog ini diisi warga: lewat Usulkan Karya.

Caranya cepat.
Buka Eksplorasi, ketuk Karya, lalu ketuk Usulkan karya.
Pilih jenisnya: usul lagu, usul film, atau usul buku.
Tambah cover kalau ada, tulis judulnya, lalu pilih nama kreatornya.
Kreatornya belum terdaftar? Buat nama baru, langsung jadi.
Punya tautan dengar, tonton, atau baca? Tempel. Kalau tidak, tidak apa-apa.
Pencet Kirim usulan.

Data kamu tidak harus lengkap.
Tim SambasKu meninjau dan melengkapi sisanya sebelum karya itu tayang.
Kamu tinggal pantau di Usulan karya saya: dari Menunggu tinjauan, sampai...

Sudah tayang, dan semua pengguna SambasKu bisa lihat!

BETUL APA BETUL? ...


KEPROK ATUH!

Yuk, himpun karya Sambas bersama SambasKu.
Karya Sambas apa yang pertama mau kamu usulkan? Tulis di komentar ya!
```

## Struktur dan visual (rencana)
Mengikuti aturan 09/10: anti-diam (frame 0 bergerak, layar ponsel selalu hidup via `vk` + `taps`), transisi bervariasi tanpa jenis berturut-turut, jari bukan lingkaran, penonton = karakter kita di `crowd()`. Gufron presenter sepanjang video; Ibnul masuk lewat `DUO` hanya di hook dan keberatan (2 momen, sesuai batas 2-4).

| # | Beat / kalimat | Visual | Transisi masuk | Suara |
|---|---|---|---|---|
| 1 | IBNUL: lagu itok mantap inyan, sapa nyanyinya? | Frame 0 bergerak: Ibnul pakai headphone, equalizer naik-turun + not musik berputar di atasnya; gelembung ucapan; potongan lagu dari Tuan (sample_song, mulai detik 30) teredam di bawah narasi | - | `pop`, `blip`, potongan lagu |
| 2-4 | Karya sering didengar; nyarek kumpolannya perlu usaha; ada katalog Karya | Ketikan "pillo ati" di pencarian YouTube (potongan video_insert 6-12 dtk), lalu daftar Karya asli dari `home_karya.jpg`: tile BANTELLAN, PUNJI KATE, RANG BUJANG, NGAPE ME, Mawar Hitam (Film), Belinang, Tandak Sambas | `sweep` | `whoosh`, `pop` |
| 5 | IBNUL: dari mane lengkapnye? | Duo: Ibnul bingung (`think`, gelembung "?") | `cut` | `blip` |
| 6-8 | INAMA SYUDUDU! + jawaban: katalog diisi warga | Musik turun (`MUSIC_DIP`), `HOLD` singkat, `bigchip` INAMA; lalu kartu "tim sendirian" (kecil) berubah jadi kerumunan warga menunjuk tombol Usulkan | `dip` | `riser`, `impact`, `crowd_ooh` |
| 9-10 | Buka Eksplorasi, ketuk Karya, ketuk Usulkan karya | Ponsel lebar (PIP): layar Eksplorasi dari `03_karya_peta_eksplorasi.jpg`, sorot tile Karya, lalu `home_karya.jpg` dan jari menekan tombol Usulkan karya | `zoom` | `tap`, `zoomin` |
| 11 | Usul lagu / film / buku | Sheet "Usulkan karya apa?": tiga kartu jenis, jari memilih satu | `stack` | `paper`, `pop` |
| 12-13 | Cover, judul, nama kreator; belum terdaftar = buat baru | Potongan video_insert 15-24 dtk: form Usul lagu (Judul "Pillo' Ati", Nama penyanyi); sheet kreator `karya_kreator.jpg`: ketik "indra", saran "Indra Syahnilam", tombol "Pakai \"indra\" sebagai kreator baru" | `whip` | `tap`, `blip`, `kaching` kecil |
| 14-15 | Tautan opsional, pencet Kirim usulan | Potongan video_insert 24-33 dtk: tautan YouTube ditempel ke kolom Tautan dengar, tombol Kirim usulan ditekan, "Mengirim...", lalu pindah ke "Usulan karya saya" | `cut` | `tap`, `success` |
| 16-17 | Nggak harus lengkap; tim melengkapi sebelum tayang | Split: kartu usulan setengah terisi vs kartu lengkap berstempel "diperiksa tim" | `match` | `pop` |
| 18-19 | Usulan karya saya: Menunggu tinjauan -> Sudah tayang | Potongan video_insert 33,5-35 dtk: halaman "Usulan karya saya", Pillo' Ati -- Usulan karya baru -- Sudah tayang; chip teks "Menunggu tinjauan" digambar dulu (label ARB, tidak tampil di rekaman) sebelum status "Sudah tayang" menyala; lalu kerumunan karakter tertawa/melompat | `stack` | `chime`, `crowd_betul` (setelah BETUL) |
| 20 | BETUL APA BETUL? + BETULLL! | `bigchip` BETULLL! + `crowd()` | `cut` | `crowd_betul` |
| 21 | KEPROK ATUH! | Chip besar, kerumunan bersorak | `stack` | `claps`, `crowd_cheer` |
| 22-23 | CTA + pertanyaan komentar | Kartu CTA (iris): logo, "Yuk, himpun karya Sambas"; chip komentar "Karya apa yang pertama mau kamu usulkan?" | `iris` | `swell` |

Transisi: sweep, cut, dip, zoom, stack, whip, cut, match, stack, cut, stack (tanpa jenis berturut-turut, sweep 1 kali). DEMNNNN BRO!!!! sengaja tidak dipakai: episode 10 baru memakainya di hook, jangan dua episode berturut-turut dengan pola seruan yang sama di posisi sama.

**Bahan episode (lembar kontak)** -- bahan dari Tuan ada di `videos/11_usulkan_karya/` (masih di akar folder; pindah ke `input/` saat produksi):

| Bahan | Isi |
|---|---|
| `home_karya.jpg` | Daftar Karya: judul "Karya", subjudul "Musik, film, dan buku dari Sambas", pencarian "Cari judul karya...", chip Semua / Musik / Film / Buku; baris contoh: BANTELLAN, PUNJI KATE, Kosong (Berayelah Kerumahku), RANG BUJANG, NGAPE ME, Mawar Hitam (Film), Belinang, Tandak Sambas, Kuale Surut |
| `asset_library/images/03_karya_peta_eksplorasi.jpg` (dipinjam dari 03) | Layar Eksplorasi dengan tile "Karya" (+ Bejelujor), peta "Jelajahi Sambas" -- jalur masuk beranda -> Eksplorasi -> Karya |
| `start_usulan.jpg` | Sheet "Usulkan karya apa?": "Pilih musik, film, atau buku. Tahun dan kaitan Sambas dilengkapi saat tinjauan." + tombol Usul lagu / Usul film / Usul buku |
| `karya_kreator.jpg` | Sheet "Usul lagu" ke "Pilih kreator": "Pilih dari daftar, atau ketik nama baru.", ketikan "indra", saran "Indra Syahnilam" (1 kreator), tombol "Pakai \"indra\" sebagai kreator baru" |
| `video_insert_karya.mp4` (384x848, 37,8 dtk) | Alur nyata: 0-3 dtk app drawer iPhone (YouTube, Music, Books, SAPA UMKM); 3-5 dtk buka YouTube; 5-15 dtk feed YouTube (terlihat video "Danau Sebedang" cipt. Majinur Darlisanto), cari "indra syahnilam sambas" lalu "pillo ati", buka "Karaoke Lagu Sambas \"Pillo' Ati\"" (DC Karaoke, 1,1 rb ditonton, 3 tahun lalu, 3:17), salin tautan `https://youtu.be/cCZzaE9-ppU`; 15-33 dtk form Usul lagu terisi nyata: Tambah cover (opsional, kotak 1:1), Judul "Pillo' Ati", Nama penyanyi "Indra Syahnilam", Pilih album (opsional), Tautan dengar (tautan YouTube ditempel), Deskripsi (opsional), Terkait (opsional, maks 12), Kirim usulan -> "Mengirim..." (30,5-32,5); 33,5-35 dtk halaman "Usulan karya saya": Pillo' Ati -- Usulan karya baru -- Sudah tayang, plus riwayat: Mawar Hitam, Menanti Pergi Menunggu Pulang, Belinang, Tandak Sambas, Danau Sebedang, Sambas kote budaye (jenis usulan: karya baru, Perbaikan data karya, Usulan cuplikan; semua status "Sudah tayang"); 35,5-36,5 dtk kembali ke daftar Karya; detik akhir = kontrol perekam layar (jangan dipakai) |
| `sample_song_start_from_detik_ke_30.mp4` (640x480, 3:17) | Lagu untuk hook; dipakai mulai detik 30, teredam di bawah narasi |

Contoh nyata yang diusung video: lagu "Pillo' Ati" karya Indra Syahnilam -- dicari di YouTube, lalu diusulkan dengan tautannya, persis alur `video_insert_karya.mp4`. Label di naskah sudah dicek ke bahan: tombol "Usulkan karya", sheet "Usul lagu", label form "Nama penyanyi"/"Tautan dengar", tombol "Kirim usulan", halaman "Usulan karya saya".

**Catatan dari bahan (tidak ada yang kurang lagi):**
- Status "Menunggu tinjauan" tidak tampil di rekaman (semua entri di "Usulan karya saya" sudah "Sudah tayang"); di adegan 18-19 digambar sebagai chip teks dulu (label resmi `karyaStatusPending`), hasil akhirnya tetap dari bahan.
- Snackbar "Usulan karya kamu sudah dikirim" tidak terekam, dan tidak perlu: setelah "Mengirim..." rekaman langsung pindah ke "Usulan karya saya" dengan hasil "Pillo' Ati -- Sudah tayang", payoff yang lebih bagus.
- Layar Eksplorasi dipinjam dari bahan episode 03 (`03_karya_peta_eksplorasi.jpg`); kalau tampilan Eksplorasi sudah berubah, rekam ulang sebentar.

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Katalog Karya berisi musik, film, buku dari Sambas, bisa dicari | `karyaListSubtitle`, `karyaSearchPlaceholder`, `karya_list_page.dart` |
| Usulan karya: pilih musik/film/buku dulu, tahun dan kaitan Sambas dilengkapi saat tinjauan | `karyaContributePickTitle`, `karyaContributePickSubtitle` |
| Form cepat: unggah cover kalau ada, judul, pilih kreator, tautan; "Tim melengkapi sisanya sebelum tayang" | `karyaFormQuickHint`, `karya_contribute_page.dart` |
| Kreator bisa dipilih dari daftar atau dibuat baru dari ketikan | `karyaKreatorSheetUseNew`, `kreator_search_picker_sheet.dart` |
| Tautan akses opsional (dengar/tonton/baca/beli) | `karyaFormAccessSectionHint`, `karyaAccessKindListen/Watch/Read/Buy` |
| Status usulan: Menunggu tinjauan -> Sudah tayang, dipantau di "Usulan karya saya" | `karyaStatusPending`, `karyaStatusApproved`, `karyaProposalsTitle`, `karya_proposals_page.dart` |
| Semua pengguna bisa lihat karya yang tayang | `karya_detail_page.dart` (detail publik + akses) |
| Contoh nyata di video: lagu "Pillo' Ati" karya Indra Syahnilam, ditemukan lewat karaoke YouTube "DC Karaoke" (1,1 rb ditonton, 3 tahun lalu); diusulkan dengan tautan `https://youtu.be/cCZzaE9-ppU` | `videos/11_usulkan_karya/video_insert_karya.mp4` |
| Label form Usul lagu: Tambah cover (opsional, kotak 1:1), Judul, Nama penyanyi, Pilih album (opsional), Tautan dengar, Deskripsi (opsional), Terkait (maks 12), Kirim usulan | `videos/11_usulkan_karya/video_insert_karya.mp4` |
| Halaman "Usulan karya saya" berisi riwayat usulan lengkap: jenis (Usulan karya baru, Perbaikan data karya, Usulan cuplikan) dan status (Sudah tayang); akun contoh sudah punya Pillo' Ati, Mawar Hitam, Belinang, Tandak Sambas, Danau Sebedang, Sambas kote budaye, Menanti Pergi Menunggu Pulang | `videos/11_usulkan_karya/video_insert_karya.mp4` (33,5-35 dtk) |

## Istilah Sambas
| Istilah | Arti | Catatan |
|---|---|---|
| itok | itu | koreksi Tuan (hook) |
| inyan | nyanyian / lagu (arti konfirmasi) | koreksi Tuan (hook) |
| Sapa | siapa | koreksi Tuan (hook) |
| mun | kalau | koreksi Tuan (baris Gufron) |
| nak | mau | koreksi Tuan (baris Gufron) |
| nyarek | mencari | koreksi Tuan (baris Gufron); é: nyarék |
| kumpolan | kumpulan | koreksi Tuan (baris Gufron) |
| sikit | sedikit | koreksi Tuan (baris Gufron) |
| mane | di mana | ejaan draf, perlu dicek Tuan |
| lengkapnye | lengkapnya | ejaan draf, perlu dicek Tuan |
| Wak | panggilan lawan bicara muda ke presenter | sesuai aturan dua suara |

## Catatan untuk Tuan (cek sebelum generate voice)
- **Ejaan Sambas:** baris hook Ibnul dan baris kedua Gufron sudah dikoreksi Tuan (2026-12-21): "lagu itok mantap inyan", "Sapa yang nyanyi?", "mun nak nyarek kumpolan karya lokal sambas, perlu usaha sikit wak". Baris keberatan Ibnul masih draf: "Dari mane lengkapnye, Wak?"
- **Bunyi é yang perlu dicek:** *nyarék* (baris Gufron, sudah ditulis é di naskah ElevenLabs), *mané*, *lengkapnyé* (baris keberatan Ibnul, masih draf; caption tetap ejaan tampil tanpa tanda).
- **Potongan lagu di hook:** sudah ada `videos/11_usulkan_karya/sample_song_start_from_detik_ke_30.mp4` (640x480, 3:17); pakai mulai detik 30, teredam di bawah narasi detik 0 sampai 3. Konfirmasi judul lagunya (apakah "Pillo' Ati" Indra Syahnilam) supaya label visual pas.
- **"wak" di ujung baris Gufron:** per aturan dua suara, presenter tidak memanggil lawannya "Wak". Kutulis persis ejaan Tuan; kalau memang sengaja (Gufron meniru gaya bicara Ibnul), abaikan catatan ini.
- **Suara Ibnul:** pakai suara yang sama dengan Ibnul di 09. Catatan: `narasi/README.md` belum punya bagian "Suara karakter" yang disebut SKILL.md (pelajaran 09/10); daftar suara per karakter sebaiknya ditambahkan ke README supaya tidak hilang.
- **Backsound:** jangan lagi `sambas_kote_budaye` (aturan bergilir sejak pelajaran 09/10). Pilih dari `asset_library/backsound/catalog.json` yang temanya cocok dan sudah izin kalau ada; catat di `used_in`.
- **Sudut alternatif untuk episode berikutnya** (hasil eksplorasi fitur Karya):
  1. "Muncul di karya": buka kata di kamus -> bagian "Muncul di karya" menampilkan lagu/film/buku yang memakai kata itu + cuplikan (`karya_used_in_word_section.dart`, `word_detail_page.dart:1131`). Butuh data `appears_in_karya` yang terisi + screenshot kata contoh dari Tuan. Angle paling unik: kamus dan karya tersambung.
  2. Profil kreator: bio, asal daerah, album, semua karyanya (`kreator_profile_page.dart`). Cocok jadi seri "kenalan dengan kreator Sambas", satu kreator per episode.
  3. Akses karya: tombol Dengarkan/Tonton/Baca/Beli/Streaming/Situs resmi di detail karya.
  4. Filter karya: jenis, tahun, bahasa (sbs/id), jenis kaitan Sambas.

## Pola yang dipakai
- Hook = pertanyaan lawan bicara yang ada di kepala penonton (lagu enak tapi tidak tahu siapa penciptanya), dijawab presenter, open loop "siapa nyanyinya" tersirat terjawab lewat katalog.
- Keberatan lawan bicara tepat sebelum INAMA SYUDUDU ("mana mungkin semua karya terkumpul"), jawabannya before/after: tim sendirian vs katalog yang diisi warga.
- Tutorial langkah konkret dengan istilah tombol persis di layar (Usulkan Karya, Usul lagu, Kirim Usulan, Usulan karya saya), pola 05_tambah_kata.
- One-liner penghibur: "Kalau tidak, tidak apa-apa" dan "langsung jadi" menetralkan keraguan pengguna baru.
- INAMA sekali di titik balik, BETUL + BETULLL! sekali sebelum penutup, KEPROK di CTA.
- Penutup: pertanyaan komentar yang mengalir balik ke hook (karya favorit -> usulkan -> jawab di komentar), frame akhir mirip frame awal (kartu komentar + tile karya).

## Catatan untuk episode berikutnya
(isi setelah melihat performa postingan: retensi, komentar, bagian yang paling banyak ditonton ulang)
