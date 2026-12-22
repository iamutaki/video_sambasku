"""Compose episode 15 narration from per-line ElevenLabs clips (one clip per line, mapped by tag + first letters).
Writes input/ElevenLabs_15_jeda.wav, work/voice_main.wav, work/voice_lawan.wav, work/speakers.json, work/script.txt.
Run from content_video/: .venv-video/bin/python videos/15_open_source/work/compose_clips.py videos/15_open_source"""
import glob, json, os, subprocess, sys
import numpy as np

EP = sys.argv[1]
CL = EP + '/input/asli/ElevenLabs_Creative_Agent_Generations/'
SR = 44100
# (clip key in file name, char ('' = Gufron/presenter), text, gap after in s)
L = [
 ('[worried] Ke', 'rino', 'Ketua, kode SambasKu dipajang di internet? Nanti dicolong orang!', .22),
 ('[laughs] Jus', '', 'Justru sengaja! Namanya open source.', .38),
 ('[confident]', '', 'Muridku sekalian, open source itu kayak resep warung yang ditempel di dinding.', .22),
 ('[warmly] Sia', '', 'Siapa aja boleh baca, boleh masak, boleh bantu memperbaiki.', .22),
 ('[curious] Re', 'baim', 'Resep sambal mamaku juga, Ketua?', .20),
 ('[firmly] Itu', '', 'Itu tetap rahasia!', .22),
 ('[proud] Kode', '', 'Kode aplikasi, web, sampai servernya terbuka di GitHub.', .38),
 ('[suspicious]', 'rino', 'Tapi data kamusnya pasti dikunci, kan?', .22),
 ('[dramatic] I', '', 'INAMA SYUDUDU!', 1.40),
 ('[excited] Ko', '', 'Kosakatanya juga kami bagikan, dalam bentuk database SQLite.', .22),
 ('[reassuring]', '', 'Isinya cuma kata, makna, dan contoh. Tanpa akun, tanpa email.', .22),
 ('[excited] Ak', 'rino', 'Aku bisa bikin aplikasi sendiri, dong!', .20),
 ('[cheerful] B', '', 'Boleh! Asal sebut sumbernya.', .38),
 ('[mysterious]', '', 'Nah, ini paling seru.', .22),
 ('[excited] Ka', '', 'Kamus Bahasa Sambas versi PDF juga sudah rilis, gratis.', .22),
 ('[politely] B', 'santri', 'Bisa dicetak buat nenek, Ketua?', .20),
 ('[warmly] Bis', '', 'Bisa! Teksnya bisa dicari.', .22),
 ('[proud] Dua', '', 'Dua ribu enam ratus lebih entri, hasil kontribusi nyata warga.', .28),
 ('SPLIT', '', 'BETUL APA BETUL?', 1.90),
 ('[curious] Te', 'rino', 'Terus, nama kita dapat tempat, Ketua?', .22),
 ('[warmly] Di', '', 'Di halaman kredit, satu nama bersama: Warga Sambas.', .22),
 ('[serious] Ya', '', 'Yang memakai wajib sebut sumber dan berbagi dengan lisensi sama.', .22),
 ('[excited] Ja', 'napi', 'Jadi nggak bisa diaku-aku, ya!', .20),
 ('[proud] Tepa', '', 'Tepat! Bahasa kita milik bersama.', .38),
 ('[shouting] K', '', 'KEPROK ATUH!', .90),
 ('[excited] Un', '', 'Unduh PDF-nya di GitHub, terus tambah kata di SambasKu.', .28),
 ('[playfully]', 'rino', 'Datanya bebas. Kamu bikin game tebak kata atau stiker WhatsApp? Tulis di komentar!', .60),
]

TEMPO = 1.12
def load(path, ss=None, to=None, tempo=TEMPO):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None: cmd += ['-ss', str(ss), '-to', str(to)]
    cmd += ['-i', path] + (['-af', 'atempo=%g' % tempo] if tempo != 1 else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()

def trim(a, thr_db=-42, pad=0.04):
    win = int(0.01 * SR); n = len(a) // win
    e = 20 * np.log10(np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1)) + 1e-9)
    on = np.where(e > thr_db)[0]
    i0 = max(0, on[0] * win - int(pad * SR)); i1 = min(len(a), (on[-1] + 1) * win + int(pad * SR))
    a = a[i0:i1].copy(); f = int(0.01 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    return squeeze(a, thr_db)

def squeeze(a, thr_db, keep=0.30, min_run=0.40):
    """internal silences longer than min_run become keep s (middle cut, 10 ms crossfade), like tighten.py"""
    win = int(0.01 * SR); n = len(a) // win
    e = 20 * np.log10(np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1)) + 1e-9) < thr_db
    out, i, last = [], 0, 0
    while i < n:
        if e[i]:
            j = i
            while j < n and e[j]: j += 1
            if (j - i) * win / SR > min_run and i > 0 and j < n:
                h = int(keep * SR / 2); s0 = i * win + h; s1 = j * win - h
                out.append(a[last:s0]); last = s1
            i = j
        else: i += 1
    out.append(a[last:])
    x = out[0]
    for y in out[1:]:
        f = min(int(0.01 * SR), len(x), len(y)); r = np.linspace(0, 1, f)
        x = np.concatenate([x[:-f], x[-f:] * (1 - r) + y[:f] * r, y[f:]]) if f else np.concatenate([x, y])
    return x.astype(np.float32)

files = glob.glob(CL + '*.mp3'); used = set()
mix, main, law, spk = [], [], [], []
t = 0.15; mix.append(np.zeros(int(t * SR), np.float32))
for key, ch, txt, gap in L:
    if key == 'SPLIT':
        a = tail_part
    else:
        m = [f for f in files if os.path.basename(f).split('eleven-v-4_')[1].startswith(key)]
        assert len(m) == 1, (key, m); used.add(m[0]); a = trim(load(m[0]))
        if key == '[proud] Dua':      # this clip also holds the next line (BETUL APA BETUL?): cut at its longest silence
            win = int(0.01 * SR); n = len(a) // win
            e = 20 * np.log10(np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1)) + 1e-9) < -40
            best, i = (0, 0, 0), 0
            while i < n:
                if e[i]:
                    j = i
                    while j < n and e[j]: j += 1
                    if j - i > best[0] and i > n * 0.5: best = (j - i, i, j)
                    i = j
                else: i += 1
            cut0 = best[1] * win + int(0.03 * SR); cut1 = best[2] * win - int(0.03 * SR)
            tail_part = a[cut1:].copy(); a = a[:cut0].copy()
            f = int(0.01 * SR); a[-f:] *= np.linspace(1, 0, f); tail_part[:f] *= np.linspace(0, 1, f)
            print('split Dua at %.2f-%.2f s' % (cut0 / SR, cut1 / SR))
    d = len(a) / SR
    spk.append(dict(text=txt, role='lawan' if ch else 'main', char=ch, t0=round(t, 3), t1=round(t + d, 3)))
    z = np.zeros_like(a)
    mix.append(a); main.append(z if ch else a); law.append(a if ch else z)
    g = np.zeros(int(gap * SR), np.float32); mix.append(g); main.append(g); law.append(g)
    t += d + gap
assert len(used) == len(files), set(files) - used
lead = np.zeros(int(0.15 * SR), np.float32)
mix = np.concatenate(mix); main = np.concatenate([lead] + main); law = np.concatenate([lead] + law)
def wav(path, a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', path],
                   input=a.astype(np.float32).tobytes(), check=True)
os.makedirs(EP + '/work', exist_ok=True)
wav(EP + '/input/ElevenLabs_15_jeda.wav', mix); wav(EP + '/work/voice_main.wav', main); wav(EP + '/work/voice_lawan.wav', law)
json.dump(spk, open(EP + '/work/speakers.json', 'w'), ensure_ascii=False, indent=1)
open(EP + '/work/script.txt', 'w').write('\n'.join(x[2] for x in L) + '\n')
print('total %.2f s, %d lines' % (len(mix) / SR, len(L)))
for s in spk: print('%6.2f %6.2f %-7s %s' % (s['t0'], s['t1'], s['char'] or 'gufron', s['text'][:60]))
