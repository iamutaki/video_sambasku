---
name: start-voicestudio
description: Generate the narration voice of a SambasKu episode with the local VoiceStudio app through its MCP server (one clip per script line, then one timeline with voice_main/voice_lawan/speakers.json). Use when Tuan types /start-voicestudio episode NN or asks to generate an episode's voice with VoiceStudio.
argument-hint: episode NN
---

# start-voicestudio

Argumen: `$ARGUMENTS` (mis. `episode 19`, `19`, atau `19_usaha`). Aturannya hanya di repo: `skill/narasi.md` bagian "Generate voice (VoiceStudio, lewat MCP)". Baca bagian itu saja, jangan menyalin aturannya ke sini.

Langkah (semua dari `content_video/`):
1. `python3 engine/check_narasi.py videos/NN_slug/narasi.md` harus tanpa FAIL.
2. `.venv-video/bin/python engine/vs_generate.py $ARGUMENTS --dry`. Kalau ada karakter tanpa profil VoiceStudio, berhenti: laporkan ke Tuan karakter mana dan profil yang tersedia (`list_voices`), lalu tanya suara mana yang dipakai. Jangan membuat profil (clone/design) atau mengisi tabel tanpa jawaban Tuan.
3. Jalankan tanpa `--dry` di background (sekitar 15 dtk per baris). Opsi lain (`--steps 32`, `--only N`) hanya kalau Tuan minta atau untuk mengulang baris yang salah.
4. Laporkan: durasi total, daftar waktu per baris dari keluaran skrip, peringatan audio lain di `input/`, dan minta Tuan mendengarkan `input/VoiceStudio_NN_jeda.wav` sebelum produksi. Jangan render video (render hanya kalau Tuan minta).
5. Klip dan wav tidak di-commit kecuali Tuan minta; perubahan naskah atau tabel suara di-commit + push seperti biasa (`AGENTS.md` "Git").
