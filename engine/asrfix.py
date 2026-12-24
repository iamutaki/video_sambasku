"""Spell the numbers Whisper writes as digits ('15', '6 .000', '2 .800an.', '2019.', '25%') as the words the script
says ('lima belas', 'enam ribu', 'dua ribu delapan ratusan'), with the digit token's time split over the words, so
speakers.py finds every line and capt.py gets a time for every caption word (Pelajaran F26, since 20).
A number is spelled only when all its words occur in WORK/script.txt; a script that writes the digits keeps them, and a
number the script says some other way is left as it is and reported (fix asr.json by hand, Pelajaran F22).
Since 22 it also splits a fused exclamation ('Makoliina!' for the script's 'MAQOLI INA!') into the script's words: a
token that matches no single script word but is close (>= 0.85) to two or three adjacent script words, time split by
letters. transcribe.py runs this on every new transcript. On an existing transcript, from the episode folder:
  python ../../engine/asrfix.py [--dry]     fixes WORK/asr.json in place, keeps a WORK/asr_whisper.json copy once"""
import re, os, sys, json, shutil
from difflib import SequenceMatcher

SAT = ['nol', 'satu', 'dua', 'tiga', 'empat', 'lima', 'enam', 'tujuh', 'delapan', 'sembilan']
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())


def terbilang(n):
    """Indonesian number words: 15 -> ['lima', 'belas'], 2019 -> ['dua', 'ribu', 'sembilan', 'belas']"""
    if n < 10: return [SAT[n]]
    if n == 10: return ['sepuluh']
    if n == 11: return ['sebelas']
    if n < 20: return [SAT[n - 10], 'belas']
    if n < 100: return [SAT[n // 10], 'puluh'] + (terbilang(n % 10) if n % 10 else [])
    if n < 200: return ['seratus'] + (terbilang(n - 100) if n > 100 else [])
    if n < 1000: return [SAT[n // 100], 'ratus'] + (terbilang(n % 100) if n % 100 else [])
    if n < 2000: return ['seribu'] + (terbilang(n - 1000) if n > 1000 else [])
    for base, name in ((10 ** 9, 'miliar'), (10 ** 6, 'juta'), (1000, 'ribu')):
        if n >= base:
            hi, lo = divmod(n, base)
            return terbilang(hi) + [name] + (terbilang(lo) if lo else [])


NUM = re.compile(r'^(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?([a-zA-Z]*)([^\w]*)$')


def spell(text):
    """'2.800an.' -> ['dua', 'ribu', 'delapan', 'ratusan.']; None when the token is not a plain number"""
    m = NUM.match(text)
    if not m: return None
    whole, dec, suffix, trail = m.groups()
    ws = terbilang(int(whole.replace('.', '')))
    if dec: ws += ['koma'] + [SAT[int(c)] for c in dec]
    if '%' in trail: ws.append('persen'); trail = trail.replace('%', '')
    ws[-1] += suffix + trail
    return ws


def spell_numbers(words, script_text=None):
    """words = asr.json entries [{w, t0, t1}]; returns (new words, notes). Whisper splits '6.000' into '6' + '.000':
    those pieces are joined first."""
    vocab = {norm(w) for w in re.findall(r'\S+', script_text)} if script_text else None
    out, notes, i = [], [], 0
    while i < len(words):
        w = dict(words[i]); j = i + 1
        if re.match(r'^\d', w['w']):
            while j < len(words) and re.match(r'^(\.\d{3}|,\d)', words[j]['w']) and not re.search(r'[^\w.,]$', w['w']):
                w['w'] += words[j]['w']; w['t1'] = words[j]['t1']; j += 1
            ws = spell(w['w'])
            if ws and vocab is not None and norm(w['w']) in vocab: ws = None            # the script writes the digits
            elif ws and vocab is not None and not all(norm(x) in vocab for x in ws):
                notes.append(f"{w['t0']:7.2f} {w['w']!r} -> {' '.join(ws)!r}: not the script's words, left as is")
                ws = None
            if ws:
                L = [max(1, len(norm(x))) for x in ws]; t, span = w['t0'], w['t1'] - w['t0']
                for x, l in zip(ws, L):
                    d = span * l / sum(L); out.append(dict(w=x, t0=round(t, 3), t1=round(t + d, 3))); t += d
                notes.append(f"{w['t0']:7.2f} {w['w']!r} -> {' '.join(ws)!r}")
                i = j; continue
            out.extend(words[i:j]); i = j; continue
        out.append(w); i = j
    return out, notes


def split_fused(words, script_text):
    """'Makoliina!' -> 'MAQOLI' + 'INA!' (the script's spelling), time split by letters; returns (new words, notes)"""
    if not script_text: return words, []
    toks = re.findall(r'\S+', script_text); keys = [norm(t) for t in toks]; vocab = set(keys)
    sim = lambda a, b: SequenceMatcher(None, a, b).ratio()
    out, notes = [], []
    for w in words:
        k = norm(w['w'])
        if len(k) < 6 or k in vocab or re.match(r'^\d', k) or max(sim(k, v) for v in vocab) >= 0.75:
            out.append(w); continue
        best = max(((sim(k, ''.join(keys[i:i + n])), i, n) for n in (2, 3) for i in range(len(toks) - n + 1)),
                   default=(0, 0, 0))
        if best[0] < 0.85: out.append(w); continue
        ws = toks[best[1]:best[1] + best[2]]; L = [max(1, len(norm(x))) for x in ws]
        t, span = w['t0'], w['t1'] - w['t0']
        for x, l in zip(ws, L):
            d = span * l / sum(L); out.append(dict(w=x, t0=round(t, 3), t1=round(t + d, 3))); t += d
        notes.append(f"{w['t0']:7.2f} {w['w']!r} -> {' '.join(ws)!r} (fused)")
    return out, notes


def fix(words, script_text=None):
    """spell_numbers then split_fused: what transcribe.py and the CLI run"""
    a, n1 = spell_numbers(words, script_text)
    b, n2 = split_fused(a, script_text)
    return b, n1 + n2


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import config as C
    asr, raw, sc = C.WORK + 'asr.json', C.WORK + 'asr_whisper.json', C.WORK + 'script.txt'
    words = json.load(open(asr))
    new, notes = fix(words, open(sc).read() if os.path.exists(sc) else None)
    print('\n'.join(notes) or 'nothing to fix')
    if '--dry' not in sys.argv and new != words:
        if not os.path.exists(raw): shutil.copy(asr, raw)
        json.dump(new, open(asr, 'w'), ensure_ascii=False, indent=0); print(asr, len(new), 'words')
