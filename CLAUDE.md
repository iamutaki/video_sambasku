# CLAUDE.md (content_video)

Repo video promo SambasKu: portrait 1080x1920, renderer Python di `engine/`, satu folder per episode di `videos/`, naskah di `narasi/`. Pengguna disebut **Tuan**.

`AGENTS.md` monorepo (`../AGENTS.md`) sengaja tidak dimuat di sini (`claudeMdExcludes` di `.claude/settings.local.json`): isinya kebanyakan aturan mobile, API, dan web. Aturan yang berlaku untuk repo ini ada di bawah. Pekerjaan di `api/`, `mobile/`, `web/`, atau `docs/` dikerjakan dari folder itu, supaya `AGENTS.md` termuat lagi.

## Mulai kerja
- Pekerjaan video: baca `SKILL.md` (inti), lalu hanya file `skill/*.md` untuk tahap yang sedang dikerjakan (tabel "Cara membaca panduan ini").
- Hemat token: satu sesi per tahap (naskah, produksi sampai QA PASS, revisi); setelah commit + push, `/clear`. Signature helper lewat `python engine/apiref.py`, still lewat `engine/sheet.py`, fakta aplikasi lewat `skill/app_facts.md`.
- Teks dan warna aplikasi diambil dari `../mobile/lib/l10n/app_id.arb` dan kode `../mobile/lib`, bukan ditebak.
- Render ulang video hanya kalau Tuan minta. Perbaikan skill, aset, atau engine tidak otomatis berarti render ulang.

## Prinsip kerja
- Pahami yang sudah ada dulu: pakai helper dan pola engine sebelum membuat yang baru. Perubahan generik masuk `engine/` lebih dulu (SKILL.md "Struktur folder").
- Perubahan sekecil mungkin yang benar; jangan menyentuh file yang tidak terkait.
- Bekerja mandiri kalau maksudnya jelas. Tanya Tuan hanya untuk hal yang benar-benar ambigu, butuh izin, atau sulit dibalik.
- Terputus di tengah jalan (provider, jaringan, timeout): cek `git status` dan isi repo, lanjutkan dari langkah pertama yang belum selesai, jangan mulai ulang.
- Jangan menyatakan selesai tanpa verifikasi: audit still, QA `assemble.py` dan `capt.py`, lalu periksa hasilnya. Kegagalan dilaporkan apa adanya.

## Git
- Commit langsung di `main` (permintaan Tuan), lalu push ke `origin/main`. Satu pekerjaan selesai = commit + push sebelum mulai pekerjaan baru.
- Pathspec eksplisit: hanya file pekerjaan itu. Sesi lain bisa sedang bekerja di tree yang sama: jangan commit, timpa, atau buang perubahan mereka. Kalau satu file berisi campuran, commit hunk sendiri saja.
- `git pull --rebase --autostash` sebelum push. Tanpa force push, tanpa menulis ulang riwayat, tanpa amend commit yang bukan buatan pekerjaan ini.
- Video (`*.mp4`), `work/build*`, `work/frames`, peta GADM (`**/geo/*.geojson`), dan mp3 backsound tidak di-track: jangan `git add -f`.
- Pesan commit diakhiri baris `Co-Authored-By` sesuai petunjuk sistem.

## Copywriting (teks yang dibaca orang: naskah, teks di video, docs)
- Bahasa Indonesia santai yang memanusiakan. Sapaan **kamu**, bukan "Anda". Maksimal satu partikel santai (`ya` / `aja`) per kalimat.
- Jangan pernah memakai em dash atau en dash. Cukup hyphen ASCII `-`.

## Keamanan dan data
- Jangan membuka, mencetak, atau commit rahasia (API key ElevenLabs, token).
- Data pribadi Tuan dan orang lain tidak dikirim ke layanan luar. Wajah orang biasa di screenshot diblur (SKILL.md "Privasi").
- Sebelum menghapus: periksa targetnya, pilih yang bisa dibalik. Jangan hapus file yang tidak terkait.
- URL deployment tidak ditebak. Staging: API `https://sambasku-staging.iamutaki.com`, web `https://sambasku-web-staging.ibnuul.workers.dev`.
