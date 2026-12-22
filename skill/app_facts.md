# Fakta aplikasi SambasKu (untuk naskah dan visual)

Rujukan dari `SKILL.md` (inti). Kapan dibaca: sebelum grep ke `mobile/` untuk teks, warna, atau judul layar. Setiap baris punya sumber; teks aplikasi bisa berubah, jadi untuk teks yang tampil besar di video cek ulang key ARB-nya (`grep -n '"KEY"' ../mobile/lib/l10n/app_id.arb`). Menemukan fakta baru yang dipakai di video = tambahkan barisnya di sini.

Diperiksa terakhir: 2026-12-22.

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
