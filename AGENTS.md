# AGENTS.md (content_video)

Aturan untuk **semua agent** yang bekerja di repo ini: Claude Code (lewat `CLAUDE.md` = `@AGENTS.md`), Hermes, Cursor, OpenCode. Repo video promo SambasKu: portrait 1080x1920, renderer Python di `engine/`, satu folder per episode di `videos/`, naskah episode di `videos/NN_slug/narasi.md` (panduan dan alat naskah bersama di `narasi/`). Pengguna disebut **Tuan**.

`AGENTS.md` monorepo (`../AGENTS.md`) tidak berlaku di sini; isinya kebanyakan aturan mobile, API, dan web. Claude Code mengecualikannya lewat `claudeMdExcludes` di `.claude/settings.local.json`. Repo ini punya git sendiri, jadi Hermes berhenti mencari `AGENTS.md` di root repo ini. Pekerjaan di `api/`, `mobile/`, `web/`, atau `docs/` dikerjakan dari folder itu.

## Satu sumber kebenaran
- Aturan video hanya ada di repo: file ini, `SKILL.md` (inti) + `skill/*.md`. Kalau memori agent, skill pribadi, atau kebiasaan lama bertentangan dengan repo, **repo yang menang**.
- **Pelajaran baru dan masukan Tuan ditulis ke repo**: file `skill/*.md` yang sesuai, plus satu baris di checklist `SKILL.md` kalau wajib. Jangan hanya menyimpannya di memori agent (memori Claude, memori Hermes) atau di skill pribadi.
- Skill Hermes `sambasku-content-video` ada di repo (`.agents/skills/sambasku-content-video/SKILL.md`) dan hanya berisi penunjuk ke sini. Jangan menyalin aturan ke dalamnya.
- Aturan yang bisa diukur dicek alat, bukan ditafsir: `python3 engine/check_narasi.py` (naskah), `render_video.py frames --guides --marks`, `comp_audit.py`, QA `assemble.py` dan `capt.py` (video). Hasil PASS/FAIL alat berlaku sama untuk semua agent.

## Mulai kerja
- Pekerjaan video: baca `SKILL.md` (inti), lalu hanya file `skill/*.md` untuk tahap yang sedang dikerjakan (tabel "Cara membaca panduan ini").
- Hemat token: satu sesi per tahap (naskah, produksi sampai QA PASS, revisi). Setelah commit + push, mulai sesi baru (`/clear` di Claude Code, `/new` di Hermes). Signature helper lewat `python engine/apiref.py`, still lewat `engine/sheet.py`, fakta aplikasi lewat `skill/app_facts.md`.
- Teks dan warna aplikasi diambil dari `../mobile/lib/l10n/app_id.arb` dan kode `../mobile/lib`, bukan ditebak. `../mobile` = folder proyek mobile yang dipilih Tuan di Settings Studio; arti "pelajari mobile" ada di `skill/app_facts.md`.
- Render ulang video hanya kalau Tuan minta. Perbaikan skill, aset, atau engine tidak otomatis berarti render ulang.

## Prinsip kerja
- Script dan kode ditulis dalam **bahasa Inggris** (permintaan Tuan): nama pilihan perintah (`--delete`, bukan `--hapus`), komentar, teks bantuan, dan pesan di terminal. Naskah, teks di video, dan panduan tetap bahasa Indonesia.
- Pahami yang sudah ada dulu: pakai helper dan pola engine sebelum membuat yang baru. Perubahan generik masuk `engine/` lebih dulu (SKILL.md "Struktur folder").
- Perubahan sekecil mungkin yang benar; jangan menyentuh file yang tidak terkait.
- Bekerja mandiri kalau maksudnya jelas. Tanya Tuan hanya untuk hal yang benar-benar ambigu, butuh izin, atau sulit dibalik.
- Terputus di tengah jalan (provider, jaringan, timeout): cek `git status` dan isi repo, lanjutkan dari langkah pertama yang belum selesai, jangan mulai ulang.
- Jangan menyatakan selesai tanpa verifikasi: `engine/check_narasi.py` untuk naskah; audit still, QA `assemble.py` dan `capt.py` untuk video, lalu periksa hasilnya. Kegagalan dilaporkan apa adanya.

## Mode mandiri (izin Tuan, 2026-12-22)
Tuan memberi kebebasan membuat konten sendiri berdasarkan episode yang sudah ada.
- **Boleh tanpa bertanya:** memilih fitur dan sudut episode berikutnya (prioritas: fitur yang belum pernah jadi episode, lihat `videos/README.md` dan `skill/app_facts.md`), menulis `narasi.md` sampai `check_narasi.py` PASS, dan memproduksi video sampai QA PASS begitu audio dan rekaman tersedia. Commit + push seperti biasa.
- **Tetap dari Tuan:** generate suara ElevenLabs (repo tidak punya jalur API), rekaman layar dan screenshot aplikasi, serta keputusan posting. Setiap naskah menutup dengan "Catatan untuk Tuan" berisi daftar persis yang harus disiapkan (suara per karakter); layar yang harus direkam ditulis di `videos/NN_slug/requirement.md` (permintaan Tuan, sejak 19).
- **Tetap tanya dulu:** klaim fakta yang tidak bisa dicek di kode atau data (dana, angka pengguna, kerja sama), menyebut orang atau lembaga sungguhan, dan perubahan aturan inti di `SKILL.md`.

## Git
- **Repo ini memakai `main`, bukan `staging`** (permintaan Tuan). Commit langsung di `main`, lalu push ke `origin/main`. Satu pekerjaan selesai = commit + push sebelum mulai pekerjaan baru. Aturan "push staging hanya saat diminta" milik submodule monorepo, bukan repo ini.
- Pathspec eksplisit: hanya file pekerjaan itu. Agent lain bisa sedang bekerja di tree yang sama: jangan commit, timpa, atau buang perubahan mereka. Kalau satu file berisi campuran, commit hunk sendiri saja.
- `git pull --rebase --autostash` sebelum push. Tanpa force push, tanpa menulis ulang riwayat, tanpa amend commit yang bukan buatan pekerjaan ini.
- Video (`*.mp4`), `work/build*`, `work/frames`, peta GADM (`**/geo/*.geojson`), dan mp3 backsound tidak di-track: jangan `git add -f`.
- Pesan commit bahasa Inggris, ringkas, mengikuti gaya `git log`, plus baris atribusi kalau agent yang dipakai mewajibkannya.

## Copywriting (teks yang dibaca orang: naskah, teks di video, docs)
- Bahasa Indonesia santai yang memanusiakan. Sapaan **kamu**, bukan "Anda". Maksimal satu partikel santai (`ya` / `aja`) per kalimat.
- Jangan pernah memakai em dash atau en dash. Cukup hyphen ASCII `-`.

## Keamanan dan data
- Jangan membuka, mencetak, atau commit rahasia (API key ElevenLabs, token).
- Data pribadi Tuan dan orang lain tidak dikirim ke layanan luar. Wajah orang biasa di screenshot diblur (SKILL.md "Privasi").
- Sebelum menghapus: periksa targetnya, pilih yang bisa dibalik. Jangan hapus file yang tidak terkait.
- URL deployment tidak ditebak. Staging: API `https://sambasku-staging.iamutaki.com`, web `https://sambasku-web-staging.ibnuul.workers.dev`.
