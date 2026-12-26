"""Compose episode 25 narration from per-line ElevenLabs clips (one clip per line, mapped by tag + timestamp).
Writes input/ElevenLabs_25_jeda.wav, work/voice_main.wav, work/voice_lawan.wav, work/speakers.json, work/script.txt.
Run from videos/25_tutur_adat/: ../../.venv-video/bin/python work/compose_clips.py
"""
import glob, json, os, subprocess
import numpy as np

EP = '.'
CL = EP + '/input/asli/'
SR = 44100
TEMPO = 1.08
# (tag, HH:MM:SS stamp in file name, char ('' = Gufron/presenter), text, gap after in s)
L = [
 ('[proud] Ketu', '13:32:04', 'enggar', 'Ketua, nenekku hafal puluhan petuah adat Sambas!', .25),
 ('[curious] Wa', '13:31:37', '', 'Wah, ditulis di mana, Enggar?', .30),
 ('[sheepish] D', '13:32:06', 'enggar', 'Di kepala nenek, Ketua.', 1.20),
 ('[warmly] Mur', '13:32:16', '', 'Muridku sekalian, petuah begitu jangan cuma tinggal di ingatan.', .25),
 ('[teaching] D', '13:31:52', '', 'Di beranda Kamus, ketuk Tutur Adat.', .28),
 ('[cheerful] I', '13:31:38', '', 'Isinya catatan adat, peribahasa, dan idiom Melayu Sambas.', .25),
 ('[teaching] K', '13:31:38', '', 'Kategorinya ada Serapah, Pantan, Punji, sampai Syair.', .25),
 ('[curious] Pu', '13:31:45', 'napi', 'Punji itu apa, Ketua?', .30),
 ('[playfully] ', '13:31:45', '', 'Tanya nenekmu, lalu tulis di sini!', .45),
 ('[honest] Juj', '13:31:45', '', 'Jujur saja, catatan adatnya masih kosong.', .35),
 ('[calm] Perib', '13:31:57', '', 'Peribahasa terverifikasi juga baru segelintir.', .30),
 ('[worried] Ta', '13:31:59', 'enggar', 'Tapi aku nggak pandai menulis, Ketua.', .75),
 ('[shouting] Y', '13:31:59', '', 'YAK BAYAK!', .85),
 ('[energetic] ', '13:32:02', '', 'Ketuk Tambah Tuturan, isi judul, kategori, dan isinya.', .25),
 ('[warmly] Tul', '13:31:55', '', 'Tulis saja seperti nenek mengucapkannya.', .28),
 ('[cheerful] P', '13:31:51', '', 'Peribahasa dan idiom juga bisa diusulkan, lengkap maknanya.', .40),
 ('[reassuring]', '13:31:54', '', 'Setiap usulan ditinjau dulu sebelum tayang.', .30),
 ('[teaching] P', '13:32:40', '', 'Pantau statusnya di Usulan Tutur Adat Saya.', .30),
 ('[energetic] ', '13:31:49', '', 'Petuah yang kamu tulis hari ini bisa dibaca cucu kita nanti.', .50),
 ('[shouting] B', '13:32:14', '', 'BETUL APA BETUL?', 1.80),
 ('[cheeky] Pan', '13:32:29', 'arman', 'Pantang Larang belum dibuka, berarti bebas larangan dong, Ketua?', .45),
 ('[laughing] L', '13:32:13', '', 'Larangannya tetap ada, halamannya yang belum!', .30),
 ('[cheerful] S', '13:31:48', '', 'Sambil menunggu, isi yang sudah terbuka dulu.', .50),
 ('[shouting] K', '13:31:48', '', 'KEPROK ATUH!', 0.95),
 ('[excited] Tu', '13:32:13', '', 'Tulis petuah nenekmu di Tutur Adat bersama SambasKu.', .30),
 ('[playfully] ', '13:32:10', 'enggar', 'Nenek atau kakek, siapa yang paling rajin kasih petuah? Tulis di komentar!', 0.0),
]

def load(path, tempo=TEMPO):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', 'atempo=%g' % tempo] if tempo != 1 else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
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
for key, ts, ch, txt, gap in L:
    m = [f for f in files if key in os.path.basename(f) and ts in os.path.basename(f)]
    assert len(m) == 1, (key, ts, m); used.add(m[0]); a = trim(load(m[0]))
    d = len(a) / SR
    spk.append(dict(text=txt, role='lawan' if ch else 'main', char=ch or 'gufron', t0=round(t, 3), t1=round(t + d, 3)))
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
wav(EP + '/input/ElevenLabs_25_jeda.wav', mix); wav(EP + '/work/voice_main.wav', main); wav(EP + '/work/voice_lawan.wav', law)
json.dump(spk, open(EP + '/work/speakers.json', 'w'), ensure_ascii=False, indent=1)
open(EP + '/work/script.txt', 'w').write('\n'.join(x[3] for x in L) + '\n')
print('total %.2f s, %d lines' % (len(mix) / SR, len(L)))
for s in spk: print('%6.2f %6.2f %-7s %s' % (s['t0'], s['t1'], s['char'], s['text'][:60]))
