# Fakta aplikasi SambasKu (untuk naskah dan visual)

Rujukan dari `SKILL.md` (inti). Kapan dibaca: sebelum grep ke `mobile/` untuk teks, warna, atau judul layar. Setiap baris punya sumber; teks aplikasi bisa berubah, jadi untuk teks yang tampil besar di video cek ulang key ARB-nya (`grep -n '"KEY"' ../mobile/lib/l10n/app_id.arb`). Menemukan fakta baru yang dipakai di video = tambahkan barisnya di sini.

Diperiksa terakhir: 2026-12-22.

## Kalau Tuan bilang "pelajari mobile"

Yang dimaksud adalah **folder proyek mobile yang dipilih Tuan di SambasKu Studio** (Settings, isian "Mobile app"), bukan clone baru, GitHub, atau tebakan dari ingatan.

1. **Cari foldernya**, pakai yang pertama ada:
   - lokasi yang disebut Studio di awal sesi ("The code of the mobile app is in ...");
   - di luar Studio: isi `"mobile"` di `settings.json` milik Studio (macOS: `~/Library/Application Support/SambasKu Studio/`, atau `SambasKu Studio Dev/` untuk versi dev);
   - kalau kosong: `../mobile`, di sebelah folder konten.
   - Tidak ada satu pun: minta Tuan memilih foldernya di Settings. Jangan clone sendiri.
2. **Hanya dibaca.** Jangan mengubah file, pindah branch, pull, atau commit di sana.
3. **Sebutkan branch yang terbaca** (`git -C FOLDER branch --show-current`). Fitur yang baru ada di `staging` belum tentu sudah dirilis, jadi jangan ditulis seolah sudah bisa dipakai semua orang.
4. **Pelajari yang relevan saja:** baca file ini dulu, lalu fitur yang dibahas di `lib/features/`, teksnya di `lib/l10n/app_id.arb`, dan warnanya di `lib/core/theme/`. Tanpa topik yang jelas: daftar isi `lib/features/`, lalu cari fitur yang belum pernah jadi episode (`videos/README.md`).
5. **Catat hasilnya:** fakta baru yang akan dipakai ditambahkan ke tabel di file ini, lengkap dengan sumbernya.

`mobile/` dan `../mobile` di semua panduan berarti folder yang sama.

## Merek dan layar umum

| Fakta | Nilai | Sumber |
|---|---|---|
| Tagline splash | Rumah Digital Bahasa & Budaya Sambas | ARB `splashTagline` |
| Label sponsor di splash | Didukung oleh (barisnya tersembunyi kalau belum ada logo) | ARB `splashSupportedBy` |
| Judul Baleho | Baleho SambasKu | ARB `balehoHeaderTitle` |
| Warna merek, font, ukuran | lihat `style_tokens.json` | repo ini |

## Tab Eksplorasi (urutan ubin)

Urutan dari `mobile/lib/features/explore/domain/explore_category.dart`. Bekesah bukan ubin Eksplorasi: masuknya lewat chip beranda dan Profil.

| Ubin | Subjudul | Key ARB |
|---|---|---|
| Wilayah | Kecamatan dan desa di Sambas | `exploreCategoryWilayah` |
| Wisata | Destinasi di Sambas | `exploreCategoryWisata` |
| Kuliner | Makanan khas Sambas | `exploreCategoryKuliner` |
| Usaha | UMKM dan jasa lokal | `usahaTitle`, `exploreCategoryUsahaSubtitle` |
| Layanan Publik | Nomor ambulans dan pemadam per kecamatan | `exploreCategoryLayanan` |
| Karya | Musik dan film berbau Sambas | `exploreCategoryKarya` |
| Acara | Festival, pameran, dan kegiatan | `exploreCategoryAcara` |
| Pantun | Berbalas pantun bersama warga Sambas | `exploreCategoryPantun` |
| Permainan | Teka-teki dan permainan Sambas | `exploreCategoryPermainan` |
| Ensiklopedia | Sejarah, kisah, karya, dan tradisi | `exploreCategoryEnsiklopedia` |
| Komunitas | Grup warga dan kegiatan bersama | `exploreCategoryKomunitas` |
| Bejelujor | Catat silsilah keluarga di perangkatmu | `exploreCategoryBejelujor` |
| Data & Statistik | Angka dan data kabupaten, kecamatan, dan desa | `exploreCategoryDataStatistik` |
| (Bekesah, bukan ubin) | Berbagi cerita sesama warga | `exploreCategoryBekesah` |

Subjudul = nilai key yang sama + `Subtitle`.

## Fitur Usaha (episode 19)

| Fakta | Nilai | Sumber |
|---|---|---|
| Halaman daftar | judul "Usaha", subjudul "UMKM dan jasa lokal di Sambas", cari "Cari usaha atau jasa", sheet "Filter usaha" pilihan "Kecamatan" + "Terapkan", chip "Kecamatan: {name}" | ARB `usahaTitle`, `usahaListSubtitle`, `usahaSearchHint`, `usahaFilter*` |
| Detail | status "Buka" / "Tutup sementara" / "Tutup permanen", kontak "Telepon" / "WhatsApp", bagian "Aksi" | ARB `usahaOperational*`, `usahaContact*`, `usahaActionSection` |
| Aksi di detail | "Lihat di peta", "Tambah foto", "Tandai lokasi di peta", "Usulkan perubahan", "Klaim usaha ini" | ARB `usahaAction*`, `usahaClaimSheetTitle` |
| Klaim pengelolaan | tombol "Ini usaha saya"; bukti "Foto toko, SS WA, atau SS sosmed" 1 sampai 5 gambar; "Admin akan memeriksa buktimu. Hasilnya muncul di halaman klaim."; halaman "Usaha saya" | ARB `usahaFormClaim`, `usahaClaimSheetBody`, `usahaClaimEvidenceHint`, `usahaClaimSentBody`, `usahaSayaTitle` |
| Usulan | tombol "Usulkan usaha", form "Nama usaha" / "Jenis" / "Kategori" / "No. HP" + foto | ARB `usahaContributeAction`, `usahaForm*` |
| Data usaha (2026-12-22) | 90 usaha total (Jawai 42, Sambas 30, Semparuk 6, Tebas 6, Jawai Selatan 6). Masukan Tuan: data masih sedikit, JANGAN dibangga-banggakan sebagai angka di naskah (terasa lebay); sudut yang dipakai ajakan warga terlibat mengisi | `curl "https://api.sambasku.com/api/v1/usaha?page=N"` |
| Foto pengunjung | "Lihat semua foto & unggah", halaman "Foto usaha" | ARB `usahaAllPhotos`, `usahaPhotosTitle` |

## Merangkai (episode 18)

| Fakta | Nilai | Sumber |
|---|---|---|
| Letak dan subjudul | Eksplorasi > Permainan > Merangkai, "Rangkai huruf hex, temukan kata Sambas" | ARB `merangkaiListSubtitle`, `permainan_list_page.dart` |
| Papan | 6 x 6 hex pointy-top, baris ganjil bergeser setengah sel ke kanan; tetangga = 6 sisi | `mobile/lib/features/merangkai/domain/hex_grid.dart` (`hexCenter`, `hexNeighbors`) |
| Warna sorotan | tarik = garis kuning `#F59E0B`, rantai = primary tema, flash hijau = valid, flash merah = destructive (bukan kata, sudah ketemu, jalur tidak valid); papan ikut tema | `merangkai_hex_board.dart`, ARB `merangkaiHowToHighlight*` |
| Timer Tantangan | tampil sebagai `{detik}s` (mis. "90s"), bukan "1:30"; progres "{found} / {target} kata" | `merangkai_play_page.dart`, ARB `merangkaiProgressChallenge` |
| Teks hasil | "Tantangan berhasil!", "Waktu habis", tombol "Main lagi" dan "Pilih mode"; toast combo "+{n} detik bonus combo" | ARB `merangkaiWinTitle`, `merangkaiLoseTitle`, `merangkaiPlayAgainCta`, `merangkaiBackToModesCta`, `merangkaiToastCombo` |
| Kamus | hanya lema dataset Sambas (kata Indonesia umum seperti "ara", "batu" tidak ada); contoh lema `published` yang aman untuk papan: aku, kote, bace, kitak, makan | `kamus-sambas-pdf/dataset/database.sqlite` tabel `words` |

## Label BETA (episode 21)

| Fakta | Nilai | Sumber |
|---|---|---|
| Badge | chip merah kecil (warna destructive, teks putih 9 px tebal) di samping wordmark "SambasKu" di header (Kamus, Eksplorasi, Profil, Aktivitas, Baleho; sidebar menyembunyikan lewat `showBetaBadge: false`) | `mobile/lib/core/widgets/beta_badge.dart`, `brand_logo.dart` |
| Kapan muncul | hanya flavor staging: `F.isBeta => isStaging` (`flavors.dart:21`); versi produksi tidak berlabel (komentar kode: "App Store 2.2 menolak build produksi berlabel beta", commit mobile `5f7e988b`) | `mobile/lib/flavors.dart`; `docs/APPLE_REVIEW_GAP.md` baris 7 |
| Status rilis | Android masih closed testing, akses beta tester lewat mail@sambasku.com | `docs/STORE_LISTING.md` |
| Aset video | wordmark header resmi (putih + k emas, transparan) = `videos/21_beta/input/sambasku_wordmark.png`, dirasterkan dari `mobile/assets/svg/sambasku_header_dark.svg` dengan `qlmanage -t -s 2400` (fill putih diganti hitam dulu, lalu alpha dari terang piksel; tajam sampai 1200 px). Geometri `BrandWordmark` untuk badge yang digambar ulang: wordmark tinggi 28, badge 13 tinggi (teks 9 px, padding 4/2, radius 4) rata atas, jarak 4; warna destructive tema gelap `#FF6467` (`forui_palettes.dart`). Helper `beta_img`/`lockup` ada di `videos/21_beta/work/scripts/render_video.py` | 21 |

## Dicari warga (episode 22)

| Fakta | Nilai | Sumber |
|---|---|---|
| Cari kosong | "Tidak ada kata untuk \"{query}\"", "Belum ada di kamus. Usulkan supaya bisa dicari orang lain.", tombol "Usul kata ini" dan "Koreksi ejaan" (form `/contribute` terisi kata yang dicari) | `word_list_page.dart`, ARB `dictNoMatchFor`, `dictNotInDictionary`, `dictProposeThisWord`, `dictCorrectSpellingCta` |
| Daftar | judul "Dicari warga", baris "{arah} · {n}× dicari", arah "Indonesia → Sambas" / "Sambas → Indonesia"; hanya kata tayang, belum terpenuhi, dan belum punya usulan menunggu, urut paling sering dicari | `search_miss_list_page.dart`, `GET /api/v1/search-misses`, `search-miss.repository.impl.ts` |
| Saringan | angka polos, tanpa huruf, satu huruf diulang tidak dicatat; kata terlarang tidak tayang; admin mengatur tayang | `quality-gate.ts`, `resolve-auto-visible.ts`, migrasi `0015_search-miss-visibility.sql` |
| Aset video | layar cari kosong, daftar, sheet aksi, form usul, form koreksi digambar ulang dengan `engine/mockui.py` (`make_mocks()` di `videos/22_dicari_warga/work/scripts/render_video.py`); chip beranda Cari Kata dan Dicari warga dari potongan `asset_library/images/05_tambah_kata_home_beranda.jpg` (0,0,589,530) | 22 |

## Ikuti, Bekesah, dan gelar Level (episode 34 dan 36)

Pemeriksaan 25 Desember 2026. Jalur kode relatif ke `../mobile/lib/`. Teks ARB lengkap ada di [tabel Fakta 34](../videos/34_ikuti_bekesah/narasi.md#fakta-dan-sumbernya).

| Fakta | Sumber |
|---|---|
| Halaman Bekesah hanya berisi tulisan orang yang kamu ikuti. Tulisan sendiri tidak ikut. Saat kosong isinya hanya teks, tanpa ikon. | `features/bekesah/presentation/pages/bekesah_feed_page.dart`, `../api` `listFollowing` |
| Profil orang lain: tombol Laporkan dan Ikuti di bawah nama. Profil sendiri: ikon gerigi, tanpa tombol Ikuti. Gelar Level dan Aktivitas terbaru tampil di keduanya. | `features/user_profile/presentation/pages/public_profile_page.dart` |
| `profile_public.jpg` (episode 20 dan `asset_library`) adalah profil sendiri, jadi tidak bisa dipakai apa adanya untuk adegan Ikuti. Versi yang disesuaikan dibuat `videos/36_follow_warga/work/scripts/mocks.py`. | ikon gerigi di gambar itu |
| Ikon lonceng hanya tampil setelah masuk akun dan mengikuti orangnya. Saklar Notifikasi Bekesah di dalamnya mati sampai dinyalakan. | `profile_follow_notify_drawer.dart` |
| Berhenti mengikuti: ketuk Mengikuti, lalu pilih Berhenti mengikuti di lembar konfirmasi. | `shared/follow/user_follow_sheet.dart` |
| Gelar Level sejak v1.3.5 hanya lima nama: Pemula (1-3), Penyumbang (4-6), Andalan (7-9), Ahli (10-12), Legenda (13-15). Screenshot episode 20 masih memakai lima belas nama lama, misalnya "Tetua" untuk level 11. | ARB `levelingTitle*`, commit mobile `972d9513` |

## Kamus offline (episode 35)

Pemeriksaan 25 Desember 2026. Jalur kode relatif ke `../mobile/lib/`.

| Fakta | Sumber |
|---|---|
| Saat perangkat offline, Cari Kata dan detail entri memakai data kamus lokal yang sudah terpasang. Isi perangkat dapat berbeda dari versi daring. | `features/dictionary/data/dataset/lemma_hybrid.dart` dan `lemma_database_opener.dart`, `features/dictionary/data/repositories/dictionary_repository_impl.dart` |
| Halaman detail yang membaca data lokal menampilkan Mode offline dan keterangan “Komentar tidak tersedia di mode offline”. | `features/dictionary/presentation/pages/word_detail_page.dart` dan ARB `lemmaLocalModeChip`, `lemmaSocialNeedsInternet` |
| Setelah terhubung, buka Profil, Pengaturan, Kamus lokal, lalu Perbarui kamus. Tidak perlu mengaktifkan sakelar mode offline. | `profile_page.dart`, `settings_page.dart`, `lemma_dataset_settings_section.dart` dan ARB `lemmaDatasetNeedInternet` |
| Entri talok berarti telur. Kata dan makna berstatus terverifikasi pada data bawaan rilis 7. | [Pemeriksaan data SQLite](../videos/35_mode_offline/narasi.md#fakta-dan-sumbernya) |

## Sponsor

| Fakta | Nilai | Sumber |
|---|---|---|
| Tingkat sponsor di aplikasi | Perak, Emas, Intan, Mustika | `sponsorTierColor` di `mobile/lib/core/theme/f_colors_x.dart` |
| Warna tier, tema gelap | Perak `94A3B8`, Emas `FBBF24`, Intan `22D3EE`, Mustika `A78BFA` | idem |
| Warna tier, tema terang | Perak `64748B`, Emas `D97706`, Intan `0E7490`, Mustika `7C3AED` | idem |
| Gambar `usaha-badge-demo.png` dari dokumen sponsor | jangan dipakai: lima tingkat (ada Perunggu) dan label "Pendukung", beda dengan aplikasi | `videos/14_siapa_yang_bayar/narasi.md` |

## Klaim luar yang pernah dipakai

Klaim publik dicek ulang dengan alat sebelum dipakai lagi ("Pelajaran 14 dan 15" poin 4); tabel Fakta di naskah episodenya mencatat perintah dan hasilnya.

| Klaim | Episode | Catatan |
|---|---|---|
| Biaya akun developer Google Play US$25 (sekali), Apple US$99 per tahun | 14 | tabel Fakta `videos/14_siapa_yang_bayar/narasi.md` |
| Kamus PDF dirilis di GitHub release; `kamus.sambasku.com` belum hidup | 15 | cek `curl -sI` dulu sebelum menyebut domain |
