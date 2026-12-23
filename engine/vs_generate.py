"""Generate an episode's narration with the local VoiceStudio app through its MCP server, one clip per script line.

    .venv-video/bin/python engine/vs_generate.py 19            # or 19_usaha, videos/19_usaha (run from content_video/)
        --dry          show the voice map and the lines, generate nothing (also checks the server and the profiles)
        --only 3,7     generate these line numbers again (1-based, as --dry lists them), keep the other clips
        --force        generate every line again
        --steps 16     diffusion steps (8 draft, 16 balanced, 32 quality)       --speed 1.0   speech speed (0.5-2.0)
        --voice arman=pakde,santri=b4c90611   try a profile for a character without touching the table (audition);
                       the voice that is kept goes into the table, so every episode uses the same one

Per line the script calls the MCP tool generate_speech of VoiceStudio (http://127.0.0.1:3900/mcp/, the same server
Claude Code has as "voicestudio"; override with VOICESTUDIO_MCP_URL) with the character's saved voice profile, then
puts the clips together on one timeline, like videos/15_open_source/work/compose_clips.py did for ElevenLabs clips.

Inputs, both from videos/NN_slug/narasi.md and skill/karakter.md:
  - who speaks each line: the code block under "## Naskah untuk ElevenLabs" (labels Mamaguf/Narrator = Gufron);
    blank lines and [long pause] there decide the gaps;
  - what is spoken: the same line from "## Naskah" (display spelling). KAPITAL stress words are lowered for the
    engine, because OmniVoice misreads them (2026-12-23: "BUTUH KAMU" came out "biar Tuhan kamu" plus invented
    words); short acronyms (HP, PDF, UMKM) stay. [tags] are never sent;
  - the voice: column "Profil VoiceStudio" of the table "Suara karakter" in skill/karakter.md (profile name or id
    from list_voices). A character without a profile stops the run before anything is generated: ask Tuan.

Outputs:
  input/voicestudio/NN_char.wav     one clip per line (24 kHz, as the engine made it), reused on the next run while
                                    text, profile, steps and speed are unchanged (input/voicestudio/clips.json)
  input/VoiceStudio_NN_jeda.wav     the narration (44.1 kHz mono, silences trimmed, gaps set)
  work/voice_main.wav, work/voice_lawan.wav, work/speakers.json, work/script.txt   same timeline, for the renderer
Then continue with transcribe.py and analyze_audio.py (skill/narasi.md "Generate voice (VoiceStudio)"); tighten.py
and speakers.py are not needed, the gaps are already set and speakers.json is written here."""
import base64
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.request

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_narasi as cn  # noqa: E402
import voicestudio as vs  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = os.environ.get('VOICESTUDIO_MCP_URL', 'http://127.0.0.1:3900/mcp/')
CLIENT = os.environ.get('VOICESTUDIO_CLIENT_ID', 'claude-code')
SR = 44100
ALIAS = {'MAMAGUF': 'GUFRON', 'NARRATOR': 'GUFRON'}       # ElevenLabs voice labels that are a character's voice
ACRONYMS = {'UMKM', 'SQLITE', 'GADM', 'URL', 'API'}       # caps words of 4+ letters that stay as they are
SERU = re.compile(r'INAMA SYUDUDU|ASKOLI|MAKOLI|MAQOLI|MUS ALAS KAKI|WA IYA KALI|DEMNNNN', re.I)
GAP = dict(line=0.22, beat=0.38, betul=1.9, seru=1.4, keprok=0.9, pause=1.5, tail=0.6, lead=0.15)


# ---------- MCP client (streamable HTTP, JSON-RPC) ----------
class MCP:
    def __init__(self, url=URL):
        self.url, self.sid, self.n = url, None, 0

    def _post(self, msg, timeout=900):
        h = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream',
             'X-OmniVoice-Client-Id': CLIENT}
        if self.sid:
            h['Mcp-Session-Id'] = self.sid
        req = urllib.request.Request(self.url, json.dumps(msg).encode(), h)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            self.sid = r.headers.get('Mcp-Session-Id') or self.sid
            body = r.read().decode()
        if 'id' not in msg:
            return None
        datas = [ln[5:].strip() for ln in body.split('\n') if ln.startswith('data:')] or [body]
        for d in datas:
            if d:
                j = json.loads(d)
                if j.get('id') == msg['id']:
                    if 'error' in j:
                        raise SystemExit('VoiceStudio MCP: %s' % j['error'])
                    return j['result']
        raise SystemExit('VoiceStudio MCP: no answer for %s' % msg.get('method'))

    def start(self):
        try:
            self._post(dict(jsonrpc='2.0', id=0, method='initialize', params=dict(
                protocolVersion='2025-03-26', capabilities={}, clientInfo=dict(name='sambasku-vs_generate', version='1'))),
                timeout=10)
        except OSError as e:
            raise SystemExit('VoiceStudio tidak terjangkau di %s (%s): buka aplikasi VoiceStudio dulu' % (self.url, e))
        self._post(dict(jsonrpc='2.0', method='notifications/initialized'))
        return self

    def call(self, name, **args):
        self.n += 1
        r = self._post(dict(jsonrpc='2.0', id=self.n, method='tools/call', params=dict(name=name, arguments=args)))
        text = ''.join(c.get('text', '') for c in r.get('content', []))
        if r.get('isError'):
            raise SystemExit('VoiceStudio %s gagal: %s' % (name, text[:400]))
        try:
            return json.loads(text)
        except ValueError:
            return text


# ---------- script parsing ----------
def episode_dir(arg):
    if os.path.isdir(arg):
        return os.path.abspath(arg).rstrip('/')
    base = arg.strip('/').split('/')[-1]
    pat = ('%02d_*' % int(base)) if base.isdigit() else base + '*'
    m = [p for p in glob.glob(os.path.join(ROOT, 'videos', pat)) if os.path.isdir(p)]
    if len(m) != 1:
        raise SystemExit('episode %r tidak ketemu (atau lebih dari satu): %s' % (arg, m))
    return m[0]


def section(md, head):
    s = cn.section(md, head)
    if s is None:
        raise SystemExit('tidak ada bagian "%s"' % head)
    return s


def el_lines(md):
    """[(char, line, blanks_after, long_pause)] from the ElevenLabs block"""
    out = []
    for raw in vs.el_block(md).split('\n'):
        if not raw.strip():
            if out:
                out[-1][2] += 1
            continue
        m = vs.LABEL.match(raw.strip())
        if not m:
            raise SystemExit('baris ElevenLabs tanpa label: %r' % raw)
        who = m.group(1).upper()
        out.append([ALIAS.get(who, who), m.group(2), 0, bool(re.search(r'\[\s*long pause\s*\]', raw, re.I))])
    return out


def naskah_lines(md, presenter):
    """[(char, display text)] from "## Naskah" (parsed like check_narasi.py), without the PENONTON effect lines"""
    return [(who or presenter, txt) for who, txt in cn.script_lines(section(md, '## Naskah')) if who != 'PENONTON']


def speakable(txt):
    """text for the engine: no [tags], KAPITAL lowered (a whole-caps line becomes sentence case)"""
    t = re.sub(r'\[[^\]]*\]', '', txt)
    letters = re.sub(r'[^A-Za-z]', '', t)
    if letters and letters.isupper():
        t = t.lower()
        return re.sub(r'^(\W*)(\w)', lambda m: m.group(1) + m.group(2).upper(), t)
    return re.sub(r'\b[A-Z]{4,}\b', lambda m: m.group(0) if m.group(0) in ACRONYMS else m.group(0).lower(), t)


def profiles(md_karakter):
    """{CHAR: profile} from the table "Suara karakter" (column "Profil VoiceStudio")"""
    sec = section(md_karakter, '## Suara karakter')
    rows = [[c.strip() for c in ln.strip().strip('|').split('|')] for ln in sec.split('\n') if ln.strip().startswith('|')]
    head = [h.lower() for h in rows[0]]
    if 'profil voicestudio' not in head:
        raise SystemExit('tabel "Suara karakter" skill/karakter.md belum punya kolom "Profil VoiceStudio"')
    k = head.index('profil voicestudio')
    out = {}
    for r in rows[2:]:
        name = re.sub(r'[*`]', '', r[0]).strip().upper()
        val = re.sub(r'[*`]', '', r[k]).strip() if len(r) > k else ''
        out[name] = '' if (not val or val.startswith('(')) else val.split()[0]
    return out


# ---------- audio ----------
def decode(raw):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'pipe:0', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                       input=raw, capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def rms_db(a, win):
    n = len(a) // win
    return 20 * np.log10(np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1)) + 1e-9)


def trim(a, thr_db=-42, pad=0.04, keep=0.30, min_run=0.40):
    """cut lead/tail silence, shorten inner silences over min_run to keep (as compose_clips.py / tighten.py)"""
    win = int(0.01 * SR)
    e = rms_db(a, win)
    on = np.where(e > thr_db)[0]
    if not len(on):
        raise SystemExit('klip tanpa suara')
    a = a[max(0, on[0] * win - int(pad * SR)): min(len(a), (on[-1] + 1) * win + int(pad * SR))].copy()
    f = int(0.01 * SR)
    a[:f] *= np.linspace(0, 1, f)
    a[-f:] *= np.linspace(1, 0, f)
    quiet = rms_db(a, win) < thr_db
    n, parts, i, last = len(quiet), [], 0, 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if (j - i) * win / SR > min_run and 0 < i and j < n:
                h = int(keep * SR / 2)
                parts.append(a[last:i * win + h])
                last = j * win - h
            i = j
        else:
            i += 1
    parts.append(a[last:])
    x = parts[0]
    for y in parts[1:]:
        f = min(int(0.01 * SR), len(x), len(y))
        r = np.linspace(0, 1, f)
        x = np.concatenate([x[:-f], x[-f:] * (1 - r) + y[:f] * r, y[f:]])
    return x.astype(np.float32)


def wav(path, a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                    '-c:a', 'pcm_s16le', path], input=a.astype(np.float32).tobytes(), check=True)


def gap_after(i, lines):
    who, line, blanks, longp = lines[i]
    if i == len(lines) - 1:
        return GAP['tail']
    up = line.upper()
    if 'BETUL APA BETUL' in up:
        return GAP['betul']
    if SERU.search(up):
        return GAP['seru']
    if 'KEPROK' in up:
        return GAP['keprok']
    if longp:
        return GAP['pause']
    return GAP['beat'] if blanks else GAP['line']


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
    if not args:
        raise SystemExit(__doc__)
    ep = episode_dir(args[0] if args[0] != 'episode' else args[1])
    md = open(os.path.join(ep, 'narasi.md'), encoding='utf-8').read()
    m = re.search(r'(?m)^episode:\s*(\w+)', md)
    num = (m.group(1) if m else os.path.basename(ep)).split('_')[0]
    m = re.search(r'(?m)^presenter:\s*(\w+)', md)
    pres = (m.group(1) if m else 'gufron').upper()
    els = el_lines(md)
    nas = naskah_lines(md, pres)
    if len(els) != len(nas):
        raise SystemExit('jumlah baris beda: ElevenLabs %d, Naskah %d (tanpa PENONTON). Samakan dulu.' % (len(els), len(nas)))
    for k, ((w1, _, _, _), (w2, t2)) in enumerate(zip(els, nas), 1):
        if w1 != w2:
            raise SystemExit('baris %d: pembicara ElevenLabs %s, Naskah %s (%r)' % (k, w1, w2, t2))

    prof = profiles(open(os.path.join(ROOT, 'skill', 'karakter.md'), encoding='utf-8').read())
    for kv in filter(None, opt('--voice', '').split(',')):
        c, _, p = kv.partition('=')
        prof[ALIAS.get(c.strip().upper(), c.strip().upper())] = p.strip()
    mcp = MCP().start()
    voices = mcp.call('list_voices')
    byname = {v['name'].casefold(): v for v in voices} | {v['id']: v for v in voices}
    chars = list(dict.fromkeys(w for w, _, _, _ in els))
    vmap, missing = {}, []
    for c in chars:
        p = prof.get(c, '')
        v = byname.get(p) or byname.get(p.casefold()) if p else None
        if v:
            vmap[c] = v
        else:
            missing.append('%s (tabel: %s)' % (c.title(), p or 'kosong'))
    print('VoiceStudio %s, profil tersedia: %s' % (mcp.call('check_health').get('device', '?'),
                                                     ', '.join(v['name'] for v in voices)))
    for c in chars:
        print('  %-8s -> %s' % (c.title(), ('%s (%s)' % (vmap[c]['name'], vmap[c]['id'])) if c in vmap else 'BELUM ADA'))
    steps, speed = int(opt('--steps', 16)), float(opt('--speed', 1.0))
    texts = [speakable(t) for _, t in nas]
    if '--dry' in sys.argv:
        for k, ((w, _, b, _), t) in enumerate(zip(els, texts), 1):
            print('%2d %-7s %s%s' % (k, w.title(), t, '  [jeda %.2f]' % gap_after(k - 1, els)))
    if missing:
        raise SystemExit('Belum ada profil VoiceStudio untuk: %s. Isi kolom "Profil VoiceStudio" di skill/karakter.md '
                         '"Suara karakter" (nama profil dari list_voices; buat dulu di VoiceStudio kalau belum ada), '
                         'tanya Tuan.' % ', '.join(missing))
    if '--dry' in sys.argv:
        return

    cdir = os.path.join(ep, 'input', 'voicestudio')
    os.makedirs(cdir, exist_ok=True)
    os.makedirs(os.path.join(ep, 'work'), exist_ok=True)
    meta_p = os.path.join(cdir, 'clips.json')
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    only = {int(x) for x in opt('--only', '').split(',') if x}
    mix, main_, law, spk = [np.zeros(int(GAP['lead'] * SR), np.float32)], [], [], []
    t = GAP['lead']
    for k, ((who, _, _, _), (_, disp), text) in enumerate(zip(els, nas, texts), 1):
        v = vmap[who]
        name = '%02d_%s.wav' % (k, who.lower())
        path = os.path.join(cdir, name)
        key = hashlib.sha1(json.dumps([text, v['id'], steps, speed]).encode()).hexdigest()[:12]
        if '--force' in sys.argv or k in only or meta.get(name) != key or not os.path.exists(path):
            r = mcp.call('generate_speech', text=text, profile_id=v['id'], language='id', steps=steps, speed=speed)
            if not isinstance(r, dict) or 'wav_base64' not in r:
                raise SystemExit('generate_speech tidak mengembalikan wav_base64 (output_mode %s); set mode "resources" '
                                 'atau "both" di VoiceStudio Settings > MCP' % (r.get('output_mode') if isinstance(r, dict) else r))
            open(path, 'wb').write(base64.b64decode(r['wav_base64']))
            meta[name] = key
            json.dump(meta, open(meta_p, 'w'), indent=1)
            print('%2d/%d %-7s %5.1f dtk audio, %4.1f dtk generate  %s' % (
                k, len(els), who.title(), r.get('audio_duration_s', 0), r.get('generation_time_s', 0), text))
        a = trim(decode(open(path, 'rb').read()))
        d = len(a) / SR
        lawan = who != pres
        spk.append(dict(text=disp, role='lawan' if lawan else 'main', char=who.lower() if lawan else '',
                        t0=round(t, 3), t1=round(t + d, 3)))
        g = np.zeros(int(gap_after(k - 1, els) * SR), np.float32)
        z = np.zeros_like(a)
        mix += [a, g]
        main_ += [z if lawan else a, g]
        law += [a if lawan else z, g]
        t += d + len(g) / SR
    lead = np.zeros(int(GAP['lead'] * SR), np.float32)
    out = os.path.join(ep, 'input', 'VoiceStudio_%s_jeda.wav' % num)
    wav(out, np.concatenate(mix))
    wav(os.path.join(ep, 'work', 'voice_main.wav'), np.concatenate([lead] + main_))
    wav(os.path.join(ep, 'work', 'voice_lawan.wav'), np.concatenate([lead] + law))
    json.dump(spk, open(os.path.join(ep, 'work', 'speakers.json'), 'w'), ensure_ascii=False, indent=1)
    open(os.path.join(ep, 'work', 'script.txt'), 'w', encoding='utf-8').write('\n'.join(s['text'] for s in spk) + '\n')
    print('\n%s: %.1f dtk, %d baris' % (os.path.relpath(out, ROOT), t, len(spk)))
    for s in spk:
        print('%6.2f %6.2f %-7s %s' % (s['t0'], s['t1'], s['char'] or pres.lower(), s['text'][:70]))
    others = [f for f in os.listdir(os.path.join(ep, 'input')) if f.lower().endswith(('.mp3', '.wav', '.m4a'))
              and f != os.path.basename(out)]
    if others:
        print('PERINGATAN: audio lain di input/ (%s); config.find_audio memakai yang pertama menurut nama. '
              'Pindahkan yang tidak dipakai ke input/asli/.' % ', '.join(others))


if __name__ == '__main__':
    main()
