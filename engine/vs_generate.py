"""Generate an episode's narration with the local VoiceStudio app through its MCP server, one turn at a time.

    .venv-video/bin/python engine/vs_generate.py 19            # or 19_usaha, videos/19_usaha (run from content_video/)
        --dry          show the voice map and the lines, generate nothing (also checks the server and the profiles)
        --only 3,7     generate the turns holding these line numbers again (1-based, as --dry lists them)
        --force        generate everything again
        --per-line     one generate per line (no turns; the old behaviour)
        --steps 16     diffusion steps (8 draft, 16 balanced, 32 quality)       --speed 1.0   speech speed (0.5-2.0)
        --voice arman=pakde,santri=b4c90611   try a profile for a character without touching the table (audition);
                       the voice that is kept goes into the table, so every episode uses the same one

The script calls the MCP tool generate_speech of VoiceStudio (http://127.0.0.1:3900/mcp/, the same server Claude
Code has as "voicestudio"; override with VOICESTUDIO_MCP_URL) with the character's saved voice profile, then puts
the clips together on one timeline, like videos/15_open_source/work/compose_clips.py did for ElevenLabs clips.

Natural delivery (Tuan 2026-12-23: per-line clips without expression sounded unnatural):
  - turns: consecutive lines of one speaker inside one beat (no blank line between them, at most MAX_TURN lines) are
    generated in ONE call, so the intonation runs on instead of restarting every line. BETUL APA BETUL, the
    turning-point exclamations, KEPROK and [long pause] lines stay a turn of their own. The turn is cut back into
    lines with Whisper word times when this Python has openai-whisper (run it with pyenv 3.12.9), else at the
    silences nearest to where the lines should end. Inside a turn the engine's own pauses stay (clamped to
    TURN_GAP); between turns the GAP table applies. With Whisper every line is also checked at its edges: heard
    words before its first or after its last script word (babble at the end of a generation, a word leaking from
    the clone reference) are cut off (clean_edges);
  - expression: when the active engine takes a style instruction (list_engines expression_caps emotion is not
    "none", e.g. VoxCPM2 "direction"), the ElevenLabs tags of the turn go along as instruct ("[warmly] ...
    [confident] ..." -> "warmly, confident"). OmniVoice gets none: its instruct is a voice-design field.

Inputs from the episode folder and skill/karakter.md:
  - who speaks each line: elevenlabs.txt (labels Mamaguf/Narrator = Gufron);
    blank lines and [long pause] there decide the gaps;
  - what is spoken: the same line from "## Naskah" (display spelling). KAPITAL stress words are lowered for the
    engine, because OmniVoice misreads them (voicestudio.speakable); short acronyms (HP, PDF, UMKM) stay. [tags]
    are never sent;
  - the voice ("person target": gufron, orang_1 ... orang_5): column "Profil VoiceStudio" of the table "Suara
    karakter" in skill/karakter.md, overridden per episode by the frontmatter line `voicestudio: santri=orang_4`
    (voicestudio.profile_map, the same map the line table in narasi.md shows). A character without a
    profile, or two characters on one profile, stops the run before anything is generated.

Outputs:
  input/voicestudio/                everything VoiceStudio made for the episode:
    turn_NN-MM_char.wav             one generated turn (24 kHz, as the engine made it), reused on the next run
                                    while texts, profile, instruct, engine, steps and speed are unchanged (clips.json)
    NN_char.wav                     each line cut from its turn, trimmed
    VoiceStudio_NN_jeda.wav         the narration (44.1 kHz mono, silences trimmed, gaps set); config.find_audio
                                    takes it when INPUT itself has no audio file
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
SERU = re.compile(r'INAMA SYUDUDU|ASKOLI|MAKOLI|MAQOLI|MUS ALAS KAKI|WA IYA KALI|DEMNNNN', re.I)
GAP = dict(line=0.22, beat=0.38, betul=1.9, seru=1.4, keprok=0.9, pause=1.5, tail=0.6, lead=0.15)
TURN_GAP = (0.12, 0.45)          # engine pause kept between two lines of one turn, clamped to this range (s)
MAX_TURN = 4                     # lines per turn at most (long generations drift)
TAG = re.compile(r'\[([^\]]+)\]')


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


def voice_script(ep, md):
    """Validate the exported scripts before contacting the voice server."""
    path = os.path.join(ep, 'narasi.md')
    with open(cn.KARAKTER, encoding='utf-8') as f:
        fails, block = cn.check_voice(path, md, f.read())
    if fails:
        raise SystemExit('\n'.join(fails))
    return block


def el_lines(block):
    """[(char, line, blanks_after, long_pause)] from elevenlabs.txt (line keeps its [tags])"""
    out = []
    for raw in block.splitlines():
        if not raw.strip():
            if out:
                out[-1][2] += 1
            continue
        m = vs.LABEL.match(raw.strip())
        if not m:
            raise SystemExit('baris ElevenLabs tanpa label: %r' % raw)
        who = m.group(1).upper()
        out.append([vs.char_of(who), m.group(2), 0, bool(re.search(r'\[\s*long pause\s*\]', raw, re.I))])
    return out


def naskah_lines(md, presenter):
    """[(char, display text)] from "## Naskah" (parsed like check_narasi.py), without the PENONTON effect lines"""
    return [(who or presenter, txt) for who, txt in cn.script_lines(section(md, '## Naskah')) if who != 'PENONTON']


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


def special(line):
    up = line.upper()
    return 'BETUL APA BETUL' in up or SERU.search(up) or 'KEPROK' in up


def turns(els, per_line=False):
    """[[line indexes]]: one speaker, one beat, at most MAX_TURN lines; exclamations and long pauses alone"""
    out = []
    for i, (who, line, blanks, longp) in enumerate(els):
        prev = els[i - 1] if i else None
        join = (not per_line and out and prev[0] == who and not prev[2] and not prev[3] and not special(prev[1])
                and not special(line) and len(out[-1]) < MAX_TURN)
        if join:
            out[-1].append(i)
        else:
            out.append([i])
    return out


def instruct_of(lines):
    tags = []
    for ln in lines:
        for t in TAG.findall(ln):
            t = t.strip().lower()
            if t and t != 'long pause' and t not in tags:
                tags.append(t)
    return ', '.join(tags[:3]) or None


def speech_bounds(a, thr_db=-42):
    win = int(0.01 * SR)
    on = np.where(rms_db(a, win) > thr_db)[0]
    return (on[0] * win, (on[-1] + 1) * win) if len(on) else (0, len(a))


_WHISPER = []


def whisper_words(a):
    """[(word, t0, t1)] of the audio, or None when this Python has no openai-whisper"""
    if not _WHISPER:
        try:
            import whisper
            _WHISPER.append(whisper.load_model(os.environ.get('SAMBASKU_WHISPER_MODEL', 'turbo'), device='cpu'))
        except ImportError:
            _WHISPER.append(None)
    if _WHISPER[0] is None:
        return None
    import whisper
    x = whisper.audio.resample(a, SR, 16000) if hasattr(whisper.audio, 'resample') else \
        np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
    r = _WHISPER[0].transcribe(x, language='id', word_timestamps=True, fp16=False, condition_on_previous_text=False)
    return [(w['word'].strip(), w['start'], w['end']) for sg in r['segments'] for w in sg.get('words', [])]


def norm_words(t):
    return re.findall(r'[a-z0-9]+', t.lower().replace('-', ' '))


def cut_points(a, texts):
    """sample index between every two lines of a turn: Whisper word times when available (the cut goes in the
    middle of the pause between the last word of a line and the first of the next), else the silence nearest to
    where the line should end by its share of letters"""
    n = len(texts)
    if n == 1:
        return [], 'satu baris'
    import difflib
    ww = whisper_words(a)
    if ww:
        script = [(w, k) for k, t in enumerate(texts) for w in norm_words(t)]
        heard = [norm_words(w)[0] if norm_words(w) else '' for w, _, _ in ww]
        sm = difflib.SequenceMatcher(None, [w for w, _ in script], heard, autojunk=False)
        line_of = {}
        for blk in sm.get_matching_blocks():
            for j in range(blk.size):
                line_of[blk.b + j] = script[blk.a + j][1]
        cuts = []
        for k in range(n - 1):
            ends = [ww[j][2] for j, ln in line_of.items() if ln == k]
            starts = [ww[j][1] for j, ln in line_of.items() if ln == k + 1]
            if not ends or not starts or max(ends) > min(starts):
                cuts = None
                break
            cuts.append(int((max(ends) + min(starts)) / 2 * SR))
        if cuts and all(b > a_ for a_, b in zip([0] + cuts, cuts + [len(a)])):
            return cuts, 'whisper'
    win = int(0.01 * SR)
    quiet = rms_db(a, win) < -40
    runs, i = [], 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            if j - i >= 8:
                runs.append(((i + j) // 2 * win, j - i))
            i = j
        else:
            i += 1
    s0, s1 = speech_bounds(a)
    share = np.cumsum([len(t) for t in texts]) / sum(len(t) for t in texts)
    cuts, last = [], s0
    for k in range(n - 1):
        want = s0 + share[k] * (s1 - s0)
        cand = [c for c, ln in runs if last < c < s1]
        if not cand:
            return None, 'tidak ada jeda'
        c = min(cand, key=lambda c: abs(c - want))
        cuts.append(c)
        last = c
    return cuts, 'jeda'


def clean_edges(a, text):
    """(audio, note): words Whisper hears before the line's first word or after its last word (babble at the end
    of a generation, a word leaking from the clone reference at the start) are cut off. Only when the line's first
    or last script word itself is heard, so a Sambas word Whisper does not know is never cut."""
    import difflib
    ww = whisper_words(a)
    if not ww:
        return a, ''
    script = norm_words(text)
    heard = [(norm_words(w) or [''])[0] for w, _, _ in ww]
    sm = difflib.SequenceMatcher(None, script, heard, autojunk=False)
    pairs = [(blk.a + j, blk.b + j) for blk in sm.get_matching_blocks() for j in range(blk.size)]
    if not pairs:
        return a, ''
    note, x0, x1 = [], 0, len(a)
    first = next((hb for sa, hb in pairs if sa == 0), None)
    last = next((hb for sa, hb in reversed(pairs) if sa == len(script) - 1), None)
    if first is not None and first > 0:
        x0 = max(0, int((ww[first][1] - 0.08) * SR))
        note.append('awal "%s" dibuang' % ' '.join(w for w, _, _ in ww[:first]))
    if last is not None and last < len(ww) - 1:
        x1 = min(len(a), int((ww[last][2] + 0.15) * SR))
        note.append('akhir "%s" dibuang' % ' '.join(w for w, _, _ in ww[last + 1:])[:60])
    return a[x0:x1], ', '.join(note)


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
    els = el_lines(voice_script(ep, md))
    nas = naskah_lines(md, pres)
    if len(els) != len(nas):
        raise SystemExit('jumlah baris beda: ElevenLabs %d, Naskah %d (tanpa PENONTON). Samakan dulu.' % (len(els), len(nas)))
    for k, ((w1, _, _, _), (w2, t2)) in enumerate(zip(els, nas), 1):
        if w1 != w2:
            raise SystemExit('baris %d: pembicara ElevenLabs %s, Naskah %s (%r)' % (k, w1, w2, t2))

    prof = vs.profile_map(md)                     # table "Suara karakter", then frontmatter voicestudio:
    for kv in filter(None, opt('--voice', '').split(',')):
        c, _, p = kv.partition('=')
        prof[vs.char_of(c.strip())] = p.strip()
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
    used = [vmap[c]['id'] for c in chars if c in vmap]
    clash = [c.title() for c in chars if c in vmap and used.count(vmap[c]['id']) > 1]
    if clash:
        missing.append('profil sama untuk %s (ganti satu lewat frontmatter voicestudio:)' % ', '.join(clash))
    print('VoiceStudio %s, profil tersedia: %s' % (mcp.call('check_health').get('device', '?'),
                                                     ', '.join(v['name'] for v in voices)))
    for c in chars:
        print('  %-8s -> %s' % (c.title(), ('%s (%s)' % (vmap[c]['name'], vmap[c]['id'])) if c in vmap else 'BELUM ADA'))
    steps, speed = int(opt('--steps', 16)), float(opt('--speed', 1.0))
    texts = [vs.speakable(t) for _, t in nas]
    if '--dry' in sys.argv:
        for n_, turn in enumerate(turns(els, '--per-line' in sys.argv), 1):
            print('giliran %d, instruct: %s' % (n_, instruct_of([els[i][1] for i in turn]) or '-'))
            for k in turn:
                print('  %2d %-7s %s%s' % (k + 1, els[k][0].title(), texts[k], '  [jeda %.2f]' % gap_after(k, els)))
    if missing:
        raise SystemExit('Suara VoiceStudio belum siap: %s. Isi kolom "Profil VoiceStudio" di skill/karakter.md '
                         '"Suara karakter" atau frontmatter episode `voicestudio: char=profil` (nama dari list_voices: '
                         'gufron, orang_1 sampai orang_5).' % ', '.join(missing))
    if '--dry' in sys.argv:
        return

    cdir = os.path.join(ep, 'input', 'voicestudio')
    os.makedirs(cdir, exist_ok=True)
    os.makedirs(os.path.join(ep, 'work'), exist_ok=True)
    meta_p = os.path.join(cdir, 'clips.json')
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    only = {int(x) for x in opt('--only', '').split(',') if x}
    eng = mcp.call('list_engines')['tts']
    be = next((x for x in eng['backends'] if x['id'] == eng['active']), {})
    styled = (be.get('expression_caps') or {}).get('emotion', 'none') != 'none'
    print('engine %s, instruksi ekspresi %s' % (eng['active'], 'dikirim' if styled else 'tidak (engine tanpa kontrol emosi)'))
    mix, main_, law, spk = [np.zeros(int(GAP['lead'] * SR), np.float32)], [], [], []
    t = GAP['lead']
    for turn in turns(els, '--per-line' in sys.argv):
        who = els[turn[0]][0]
        v = vmap[who]
        tt = [texts[i] for i in turn]
        ins = instruct_of([els[i][1] for i in turn]) if styled else None
        name = 'turn_%02d-%02d_%s.wav' % (turn[0] + 1, turn[-1] + 1, who.lower())
        path = os.path.join(cdir, name)
        key = hashlib.sha1(json.dumps([tt, v['id'], steps, speed, ins, eng['active']]).encode()).hexdigest()[:12]
        if '--force' in sys.argv or only & {i + 1 for i in turn} or meta.get(name) != key or not os.path.exists(path):
            kw = dict(text='\n'.join(tt), profile_id=v['id'], language='id', steps=steps, speed=speed)
            if ins:
                kw['instruct'] = ins
            r = mcp.call('generate_speech', **kw)
            if not isinstance(r, dict) or 'wav_base64' not in r:
                raise SystemExit('generate_speech tidak mengembalikan wav_base64 (output_mode %s); set mode "resources" '
                                 'atau "both" di VoiceStudio Settings > MCP' % (r.get('output_mode') if isinstance(r, dict) else r))
            open(path, 'wb').write(base64.b64decode(r['wav_base64']))
            meta[name] = key
            json.dump(meta, open(meta_p, 'w'), indent=1)
            print('%s %-7s %5.1f dtk audio, %5.1f dtk generate, instruct: %s' % (
                name[5:10], who.title(), r.get('audio_duration_s', 0), r.get('generation_time_s', 0), ins or '-'))
        a = decode(open(path, 'rb').read())
        cuts, how = cut_points(a, tt)
        if cuts is None:
            raise SystemExit('%s: giliran tidak bisa dipotong per baris (%s); ulang dengan --per-line atau --only %d'
                             % (name, how, turn[0] + 1))
        pieces = []
        for j, (x, y) in enumerate(zip([0] + cuts, cuts + [len(a)])):
            raw, note = clean_edges(a[x:y], tt[j])
            if note:
                print('   baris %d: %s' % (turn[j] + 1, note))
            pieces.append(raw)
        bounds = [speech_bounds(p) for p in pieces]
        for j, i in enumerate(turn):
            piece = trim(pieces[j])
            wav(os.path.join(cdir, '%02d_%s.wav' % (i + 1, who.lower())), piece)
            d = len(piece) / SR
            lawan = who != pres
            spk.append(dict(text=nas[i][1], role='lawan' if lawan else 'main', char=who.lower() if lawan else '',
                            t0=round(t, 3), t1=round(t + d, 3)))
            if j < len(turn) - 1:                      # the engine's own pause inside the turn
                own = (len(pieces[j]) - bounds[j][1] + bounds[j + 1][0]) / SR
                gap = min(max(own, TURN_GAP[0]), TURN_GAP[1])
            else:
                gap = gap_after(i, els)
            g_ = np.zeros(int(gap * SR), np.float32)
            z = np.zeros_like(piece)
            mix += [piece, g_]
            main_ += [z if lawan else piece, g_]
            law += [piece if lawan else z, g_]
            t += d + len(g_) / SR
        if len(turn) > 1:
            print('   %s dipotong lewat %s' % (name, how))
    lead = np.zeros(int(GAP['lead'] * SR), np.float32)
    out = os.path.join(cdir, 'VoiceStudio_%s_jeda.wav' % num)
    wav(out, np.concatenate(mix))
    wav(os.path.join(ep, 'work', 'voice_main.wav'), np.concatenate([lead] + main_))
    wav(os.path.join(ep, 'work', 'voice_lawan.wav'), np.concatenate([lead] + law))
    json.dump(spk, open(os.path.join(ep, 'work', 'speakers.json'), 'w'), ensure_ascii=False, indent=1)
    open(os.path.join(ep, 'work', 'script.txt'), 'w', encoding='utf-8').write('\n'.join(s['text'] for s in spk) + '\n')
    print('\n%s: %.1f dtk, %d baris' % (os.path.relpath(out, ROOT), t, len(spk)))
    for s in spk:
        print('%6.2f %6.2f %-7s %s' % (s['t0'], s['t1'], s['char'] or pres.lower(), s['text'][:70]))
    others = [f for f in os.listdir(os.path.join(ep, 'input')) if f.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg', '.flac'))]
    if others:
        print('PERINGATAN: audio di input/ (%s) dipakai engine sebagai narasi, bukan hasil VoiceStudio. Pindahkan ke '
              'input/asli/ kalau narasi VoiceStudio yang dipakai.' % ', '.join(others))


if __name__ == '__main__':
    main()
