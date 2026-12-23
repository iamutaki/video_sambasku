---
name: start-voicestudio
description: Generate the narration voice of a SambasKu episode with the local VoiceStudio app through its MCP server (one clip per script line, then one timeline with voice_main/voice_lawan/speakers.json). Use when Tuan types /start-voicestudio episode NN or asks to generate an episode's voice with VoiceStudio.
argument-hint: episode NN
---

# start-voicestudio

Argumen: `$ARGUMENTS` (mis. `episode 19`, `19`, atau `19_usaha`). Aturannya hanya di repo: `skill/narasi.md` bagian "Generate voice (VoiceStudio, lewat MCP)". Baca bagian itu saja, jangan menyalin aturannya ke sini.

Langkah (semua dari `content_video/`):
0. Cek `videos/NN_slug/input/` dan `input/asli/`: kalau sudah ada take ElevenLabs, berhenti dan jangan generate (aturan "Cek dulu suara yang sudah ada" di bagian yang sama). Kalau dipanggil oleh agent, bukan oleh Tuan, dan suaranya belum ada: tanya Tuan dulu, VoiceStudio atau Tuan kirim ElevenLabs.
1. `python3 engine/check_narasi.py videos/NN_slug/narasi.md` harus tanpa FAIL.
2. Episode 19 ke atas: pastikan `## Naskah untuk VoiceStudio` sudah memuat target suara per blok (kalau `check_narasi.py` bilang tidak sinkron, jalankan `python3 engine/voicestudio.py videos/NN_slug/narasi.md`).
3. `~/.pyenv/versions/3.12.9/bin/python engine/vs_generate.py $ARGUMENTS --dry` (Python dengan openai-whisper, untuk memotong giliran per baris): cek peta suara (person target). Gufron = `gufron`, karakter lain = `orang_1` sampai `orang_5` dari tabel "Suara karakter" `skill/karakter.md`. Karakter baru tanpa profil: pilih `orang_N` sesuai aturan di bawah tabel itu, isi tabelnya, jalankan ulang `voicestudio.py`. Dua karakter bentrok di satu profil: ganti satu lewat frontmatter `voicestudio: char=orang_N`. Jangan membuat atau mengubah profil di VoiceStudio sendiri.
4. Jalankan tanpa `--dry` (dengan Python yang sama, biasanya `--speed 1.1`) di background. Lama per giliran tergantung engine (VoxCPM2 bisa 30 dtk sampai beberapa menit). Cek di keluaran bahwa instruksi ekspresi "dikirim" kalau engine aktif mendukungnya. Opsi lain (`--steps 32`, `--only N`) hanya kalau Tuan minta atau untuk mengulang baris yang salah.
5. Laporkan: durasi total (target 60 sampai 90 dtk; kalau lewat, ulang dengan `--speed 1.1`), daftar waktu per baris dari keluaran skrip, peringatan audio lain di `input/`, dan minta Tuan mendengarkan `videos/NN_slug/input/voicestudio/VoiceStudio_NN_jeda.wav` (semua hasil VoiceStudio ada di folder itu) sebelum produksi. Jangan render video (render hanya kalau Tuan minta).
6. Klip dan wav tidak di-commit kecuali Tuan minta; perubahan naskah atau tabel suara di-commit + push seperti biasa (`AGENTS.md` "Git").
