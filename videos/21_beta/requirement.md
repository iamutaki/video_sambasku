# Requirement episode 21: Kenapa logo SambasKu ada tulisan BETA?

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya, mis. `header_beta.mp4`), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: 2026-12-23 malam. `input/` berisi take ElevenLabs dari Tuan (79,3 dtk); rekaman layar belum ada. Atas arahan Tuan ("gunakan asset yang sudah ada"), video v1 dibuat dari screenshot di `asset_library` + badge vektor. Rekaman di bawah tetap berguna kalau nanti ada v2.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [ ] **1. Header dengan badge BETA** (wajib, beat 5): header halaman mana saja yang menampakkan wordmark + badge BETA (build staging), misalnya Kamus atau Eksplorasi. *v1: belum ada; wordmark resmi dari SVG aplikasi + badge digambar persis `BetaBadge`. Sampul memakai screenshot Eksplorasi asli dengan badge vektor di posisi header staging.*
- [x] **2. Tombol "Laporkan"** (wajib, beat 8): tombol atau menu laporan di detail karya atau usaha, sekilas saja. *v1: diganti screenshot yang sudah ada: "Usulkan perubahan" di detail usaha (19) dan kartu "Punya kritik atau saran?" di Eksplorasi (19).*
- [x] **3. Fitur baru sekilas** (opsional, beat 6): halaman Bejelujor, Tujuman, atau Merangkai. *v1: ubin Bejelujor di Eksplorasi (19) dan halaman Permainan dengan Tujuman + Merangkai (17).*
- [x] **4. Header tanpa badge** (opsional, beat 10): header dari build produksi, untuk perbandingan "versi final bersih". *v1: header Eksplorasi asli tanpa badge (screenshot 19), diberi tag "tanpa label".*

## Kalau layar tidak ada
Badge dan wordmark digambar ulang vektor (chip merah kecil, teks putih tebal + wordmark), dan itu dicatat saat produksi. Chip BETA yang dianimasikan memang dibuat ulang vektor, bukan screenshot, supaya geraknya leluasa.

## Privasi
Kalau rekaman memuat nama akun atau wajah warga (mis. di detail karya), wilayahnya diblur (`assets_meta.json` + `privacy.py burn`) sebelum commit.
