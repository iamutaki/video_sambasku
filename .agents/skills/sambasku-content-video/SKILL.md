---
name: sambasku-content-video
description: "Use when writing a narration script, producing, revising or checking a SambasKu episode video (content_video repo: narasi, engine, videos)."
version: 2.0.0
author: SambasKu
---

# Episode video SambasKu (penunjuk)

Skill ini sengaja hanya penunjuk. Semua aturan ada di repo `/Users/ibnulmutaki/Development/github/sambasku/content_video` dan berlaku sama untuk semua agent. Jangan menyalin aturan ke sini, dan jangan menambah pelajaran di sini.

## Urutan baca
1. `AGENTS.md` repo: aturan kerja, git (`main`, bukan staging), copywriting, keamanan, "satu sumber kebenaran".
2. `SKILL.md` (inti): struktur, alur kerja, checklist wajib, peta bagian.
3. Hanya file `skill/*.md` untuk tahap yang sedang dikerjakan (tabel "Cara membaca panduan ini" di `SKILL.md`):
   - naskah: `skill/narasi.md`, `skill/copywriting.md`, `skill/karakter.md` (pemeran), `skill/pelajaran.md` A, dua naskah terbaru (`videos/*/narasi.md`);
   - adegan dan render: `skill/pelajaran.md`, `skill/retensi.md`, `skill/visual.md`;
   - suara: `skill/audio.md`; fakta aplikasi: `skill/app_facts.md`.
4. Mode mandiri, memilih episode baru: metode riset kandidat (fitur yang belum jadi episode, lalu cek volume data nyata tiap fitur sebelum memilih) ada di bagian Brainstorming narasi episode terbaru; data yang sudah dicek ada di `skill/app_facts.md`.

## Gerbang (hasil alat, bukan tafsiran)
- Naskah: `python3 engine/check_narasi.py videos/NN_slug/narasi.md` harus tanpa FAIL sebelum serah dan sebelum generate voice.
- Video: `render_video.py frames ... --guides --marks` bersih, `comp_audit.py`, QA `assemble.py` dan `capt.py` PASS (urutan perintah lengkap di `engine/README.md`).

## Pelajaran baru
Masukan Tuan atau jebakan yang baru ditemukan ditulis ke file `skill/*.md` yang sesuai di repo (plus satu baris checklist di `SKILL.md` kalau wajib), lalu commit + push ke `main`. Kalau Hermes menyarankan membuat atau memperbarui skill setelah tugas panjang, arahkan pelajarannya ke repo, bukan ke skill ini atau skill lokal baru.
