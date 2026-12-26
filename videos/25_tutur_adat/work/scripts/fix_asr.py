"""Fix work/asr.json word tokens to the script wording (Ep 23 pattern; asr_whisper.json keeps Whisper raw).
Replacements only, times untouched. Run from videos/25_tutur_adat/.
"""
import json

MAP = {
    'Engger?': 'Enggar?',
    'petua': 'petuah', 'petua?': 'petuah?', 'Petua': 'Petuah',
    'sambas.': 'Sambas.', 'sambas,': 'Sambas,', 'sambas!': 'Sambas!', 'sambasku.': 'SambasKu.',
    'Yak': 'YAK', 'bayak!': 'BAYAK!',
    'Betul': 'BETUL', 'lah': 'APA',
    'Keprok': 'KEPROK', 'atuh!': 'ATUH!',
    'ditutur': 'di Tutur',
}
DROP = {'Petul!', 'Pak'}   # fused 'Betul lah Pak Petul!' -> BETUL APA BETUL? (3 tokens, time of the first two)
p = 'work/asr.json'
w = json.load(open(p))
n = 0
out = []
for x in w:
    if x['w'] in DROP:
        if x['w'] == 'Pak':
            x['w'] = 'BETUL?'; out.append(x)   # Pak's time carries the last BETUL?
        n += 1
        continue
    if x['w'] in MAP:
        x['w'] = MAP[x['w']]; n += 1
    out.append(x)
w = out
json.dump(w, open(p, 'w'), ensure_ascii=False)
print('replaced %d tokens, %d left' % (n, len(w)))
print(' '.join(x['w'] for x in w))
