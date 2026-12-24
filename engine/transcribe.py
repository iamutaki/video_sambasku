"""Word-level timing of the narration with Whisper (local, offline after the first model download).
usage: <python with openai-whisper> transcribe.py [model]      default model: $SAMBASKU_WHISPER_MODEL or 'turbo'
Writes WORK/asr.json: [{"w": word, "t0": s, "t1": s}, ...] and WORK/asr.txt (the transcript, to read what was said).
No initial prompt by default: passing the script made Whisper hallucinate script sentences at the start (zero-length
words). capt.py matches the script's words to these timings, so misheard Sambas words still get times from their
matched neighbours. Zero-length words (hallucination) are dropped. --prompt passes WORK/script.txt anyway.
Digits are spelled as the script's words by asrfix.py (since 20); WORK/asr_whisper.json keeps Whisper's own words."""
import sys, os, json
import config as C
import asrfix

args = [a for a in sys.argv[1:] if not a.startswith('--')]
model_name = args[0] if args else os.environ.get('SAMBASKU_WHISPER_MODEL', 'turbo')
try:
    import whisper
except ImportError:
    raise SystemExit('openai-whisper is not installed for this python; run transcribe.py with one that has it '
                     '(e.g. pyenv 3.12.9) or: pip install openai-whisper')
narr = C.find_audio()
script = C.WORK + 'script.txt'
prompt = open(script).read()[:800] if ('--prompt' in sys.argv and os.path.exists(script)) else None
model = whisper.load_model(model_name, device='cpu')
r = model.transcribe(narr, language='id', word_timestamps=True, initial_prompt=prompt, fp16=False,
                     condition_on_previous_text=False)
words = [dict(w=w['word'].strip(), t0=round(w['start'], 3), t1=round(w['end'], 3))
         for seg in r['segments'] for w in seg.get('words', []) if w['word'].strip() and w['end'] - w['start'] >= 0.02]
json.dump(words, open(C.WORK + 'asr_whisper.json', 'w'), ensure_ascii=False, indent=0)
words, notes = asrfix.fix(words, open(script).read() if os.path.exists(script) else None)
if notes: print('asrfix (numbers, fused words):\n' + '\n'.join(notes))
json.dump(words, open(C.WORK + 'asr.json', 'w'), ensure_ascii=False, indent=0)
open(C.WORK + 'asr.txt', 'w').write(r['text'].strip() + '\n')
print(C.WORK + 'asr.json', len(words), 'words, model', model_name)
