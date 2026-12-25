"""Start an episode on the shared engine: no scripts, sprites or fonts are copied.

  python engine/new_episode.py 13_nama_fitur "Judul Video"        (from content_video/)

Creates videos/13_nama_fitur/ with narasi.md (the episode's script: every narration lives in its own episode
folder, Tuan since 16), requirement.md (the screens Tuan has to record, a checklist with status, Tuan since 19), metadata.json (status: true = done
and uploaded, clean.sh may delete its build files and videos; the cover stays), caption.txt (social post draft),
elevenlabs.txt (tagged dialogue), voicestudio.txt (generated plain dialogue),
input/ (narration audio, screenshots, recordings go here) and work/scripts/render_video.py
(knobs + scene skeleton). On a folder that already exists, only what is missing is added: nothing is overwritten. Screenshot roles for this episode go in work/roles.json
({"role": ["keyword in file name", ...]}), not in engine/config.py."""
import json, os, sys
from collections import defaultdict
from pathlib import Path

import performance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'): raise SystemExit(__doc__)
ep = sys.argv[1].strip('/'); title = sys.argv[2] if len(sys.argv) > 2 else ep.split('_', 1)[-1].replace('_', ' ').title()
d = os.path.join(ROOT, 'videos', ep)
os.makedirs(os.path.join(d, 'input'), exist_ok=True); os.makedirs(os.path.join(d, 'work', 'scripts'), exist_ok=True)
made = []
NARASI = '''---
episode: {ep}
judul: "{title}"
fitur:
tanggal:
durasi_detik:
jumlah_kata:
tempo_kata_per_detik:
audio: (belum)
video: (belum)
backsound:
presenter: gufron
lawan:
pemeran:
status: draf
---

# {title}

## Brainstorming (bahan, tidak dibacakan)

## Riset media sosial
Tanggal riset: YYYY-MM-DD

| Sumber publik | Temuan dan kaitannya dengan penonton | Tagar pilihan |
|---|---|---|

Arah caption:

## Naskah

## File suara

[ElevenLabs](elevenlabs.txt) untuk dialog bertag. [VoiceStudio](voicestudio.txt) untuk teks bersih per giliran.

## Catatan rekaman

### Suara penonton

## Struktur dan visual (rencana)

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|

## Teks unggahan (skill/copywriting.md bagian 7, tidak dibacakan)
Cover:
Caption dan tagar ada di [caption.txt](caption.txt).
Komentar pertama:

## Catatan untuk Tuan (cek sebelum generate voice)

## Pola yang dipakai
'''
REQUIREMENT = '''# Requirement episode {num}: {title}

Bahan yang harus disiapkan Tuan sebelum produksi (aturan Tuan, sejak 19). Naskah dan rencana adegan ada di [`narasi.md`](narasi.md); nomor beat di bawah merujuk tabel "Struktur dan visual" di sana. Simpan rekaman dan screenshot di `input/` (nama file bebas, sebut layarnya), lalu centang barisnya. Agent mengecek ulang isi `input/` sebelum produksi dan memperbarui status di file ini.

Diperiksa terakhir: (tanggal). Cek rekaman dan layar lewat `engine/content.py audit`.

## Layar yang harus direkam
Rekam lebar 1080 px kalau bisa (pelajaran 16), tema bebas. Satu rekaman panjang yang memuat beberapa layar boleh; jeda sebentar di setiap layar supaya teksnya terbaca.

- [ ] **1. (nama layar persis seperti di aplikasi)** (wajib, beat N): cara merekamnya.

## Kalau layar tidak ada

## Privasi
'''
for rel, body in (('narasi.md', lambda: NARASI.format(ep=ep, title=title)),
                  ('elevenlabs.txt', lambda: ''),
                  ('voicestudio.txt', lambda: ''),
                  ('strategy.md', lambda: (Path(ROOT) / 'engine/templates/strategy.md').read_text().format_map(
                      defaultdict(str, ep=ep, title=title))),
                  ('performance.json', lambda: json.dumps(performance.empty(), indent=2) + '\n'),
                  ('caption.txt', lambda: '#sambasku\n'),
                  ('requirement.md', lambda: REQUIREMENT.format(num=ep.split('_', 1)[0], title=title)),
                  ('metadata.json', lambda: '{"status": false}\n'),
                  (os.path.join('work', 'scripts', 'render_video.py'),
                   lambda: open(os.path.join(ROOT, 'engine', 'templates', 'render_video.py')).read()
                   .replace('{{EP}}', ep).replace('{{TITLE}}', title))):
    p = os.path.join(d, rel)
    if not os.path.exists(p):
        with open(p, 'x', encoding='utf-8') as f:
            f.write(body())
        made.append(rel)
if not made: raise SystemExit('already there: ' + d)
print('videos/%s/  (made: %s)\nnext: research social posts, write narasi.md, caption.txt and elevenlabs.txt, '
      'generate voicestudio.txt with engine/voicestudio.py, put the audio and screens in '
      'input/, then from that folder: python ../../engine/tighten.py --dry  (full order: engine/README.md)'
      % (ep, ', '.join(made)))
