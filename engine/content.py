"""Check the editorial queue, build the local dashboard and record manual reviews."""
import argparse
import csv
from datetime import date
import json
from pathlib import Path
import re
import sys

import check_narasi as scripts
import performance as perf

ROOT = Path(__file__).absolute().parents[1]     # not resolve(): a Studio workspace reaches engine/ through a link
TEMPLATES = ROOT / 'engine/templates'
GUIDE = Path(scripts.KARAKTER).read_text()
FIELDS = re.findall(r'^([^:\n]+):', (TEMPLATES / 'strategy.md').read_text(), re.M)
AUDIO = {'.mp3', '.m4a', '.wav', '.aac', '.ogg', '.flac'}
VISUAL = {'.png', '.jpg', '.jpeg', '.webp', '.mov', '.mp4', '.m4v', '.webm'}
REVIEW = ['mute', 'privacy', 'facts', 'credits', 'composition', 'cover']
STAGES = dict(idea='Ide', research='Riset', script='Naskah', audio='Menunggu suara',
              assets='Menunggu layar', preview='Pratinjau', render='Produksi',
              qa='Lulus QA', ready='Siap tayang', published='Tayang', evaluated='Dievaluasi')


def field(text, key):
    m = re.search(r'(?m)^' + re.escape(key) + r':[ \t]*(.*)$', text)
    return m[1].strip().strip('"') if m else ''


def read(path):
    return path.read_text(encoding='utf-8') if path.is_file() else ''


def version(path):
    stat = path.stat()
    return [path.name, stat.st_size, stat.st_mtime_ns]


def quality(ep):
    """Bind both QA checks and the visual review to this particular export."""
    work = ep / 'work'
    finals = [p for p in work.glob('*.mp4') if re.search(r' v\d+( captions)?\.mp4$', p.name)]
    if not finals:
        return None, False, False
    latest = max(finals, key=lambda p: int(re.search(r' v(\d+)', p.name)[1]))
    base = latest.name.replace(' captions.mp4', '').removesuffix('.mp4')
    paths = [work / (base + suffix) for suffix in ('.mp4', ' captions.mp4')]
    if not all(p.is_file() for p in paths):
        return latest, False, False
    for p in paths:
        receipt = json.loads(read(p.with_suffix('.qa.json')) or '{}')
        if receipt.get('pass') is not True or receipt.get('file') != version(p):
            return paths[1], False, False
    cover = work / (base + ' cover.jpg')
    if not cover.is_file():
        return paths[1], True, False
    refs = paths + [cover] + [ep / n for n in ('narasi.md', 'caption.txt', 'strategy.md')]
    review = json.loads(read(work / 'review.json') or '{}')
    done = (all(p.is_file() for p in refs) and review.get('files') == list(map(version, refs))
            and all(review.get(k) is True for k in REVIEW))
    return paths[1], True, done


def inventory(ep, req):
    files = [p for p in (ep / 'input').rglob('*') if p.is_file() and p.stat().st_size
             and not p.name.startswith('.') and p.parent in (ep / 'input', ep / 'input/asli')]
    audio, visual = [sum(p.suffix.lower() in suffixes for p in files) for suffixes in (AUDIO, VISUAL)]
    required = re.findall(r'(?im)^- \[([ x])\] (.*?\(wajib\b.*)$', req)
    missing = [re.sub(r'\*+', '', s).split('(wajib')[0].strip() for check, s in required if check == ' ']
    if required and not visual and not missing:
        missing.append('Cek sumber layar yang sudah dicentang')
    return audio, visual, missing


def repeats(md, path):
    last = scripts.previous(path)
    lines = scripts.spoken_lines(md)
    result = []
    for label, key in [('Pembuka', scripts.first_word), ('Lawan', lambda m: field(m, 'lawan'))]:
        value = key(md)
        num = sum(key(m) == value for _, m in last)
        if value and num >= 2:
            result.append(f'{label} "{value}" juga muncul di {num} dari {len(last)} episode sebelumnya.')
    # Surface repeated phrases to a human editor. Do not judge whether a joke works.
    phrases = set()
    for _, m in last:
        phrases.update(scripts.norm(s) for _, s in scripts.spoken_lines(m))
    for _, s in lines:
        if len(s.split()) >= 5 and scripts.norm(s) in phrases:
            result.append('Dialog berulang, cek lelucon atau sapaan. ' + s)
            break
    return result


def strategy_checks(ep, md, strategy, warnings):
    errors = []
    if any(not strategy[k] for k in FIELDS):
        errors.append('Lengkapi strategy.md. ' + ', '.join(k for k in FIELDS if not strategy[k]))
    if strategy['Ukuran'] not in perf.METRICS or strategy['Jendela'] not in perf.WINDOWS:
        errors.append('Periksa ukuran dan jendela evaluasi.')
    body = read(ep / 'caption.txt').split('\nLagu ')[0].split('#')[0]
    if strategy['Frasa utama'].casefold() not in body.casefold():
        warnings.append('Cek frasa utama di isi caption.')
    if scripts.spoken_lines(md) and strategy['Pembuka'] != scripts.spoken_lines(md)[0][1]:
        warnings.append('Pembuka strategi berbeda dari dialog pertama.')
    stamp = field(scripts.section(md, '## Riset media sosial') or '', 'Tanggal riset')
    try:
        age = (date.today() - date.fromisoformat(stamp)).days
        if age < 0:
            errors.append('Tanggal riset di masa depan.')
        if age > 30:
            warnings.append(f'Riset berumur {age} hari. Tinjau relevansinya lagi.')
    except ValueError:
        errors.append('Tanggal riset belum valid.')
    music = field(md, 'backsound').split(' ')[0]
    catalog = json.loads((ROOT / 'asset_library/backsound/catalog.json').read_text())
    credit = next((s for s in read(ep / 'caption.txt').splitlines() if s.startswith('Lagu ')), '')
    if music.endswith('.mp3'):
        if (music not in catalog or catalog[music]['uploader'].lower() not in credit.lower()
                or music[:-4].replace('_', ' ') not in credit.lower()):
            errors.append('Cocokkan judul dan sumber musik di caption dengan katalog.')
    elif credit:
        errors.append('Periksa kredit lagu yang tidak ada di rencana audio.')
    return errors


def audit(ep):
    md = read(ep / 'narasi.md')
    req = read(ep / 'requirement.md')
    work = ep / 'work'
    strategy = {k: field(read(ep / 'strategy.md'), k) for k in FIELDS}
    modern = int(ep.name.split('_')[0]) >= 23
    lines = scripts.spoken_lines(md)
    errors, warnings = [], []
    if modern and lines:
        errors, warnings, _ = scripts.check(str(ep / 'narasi.md'), GUIDE, post=True)
        errors.extend(strategy_checks(ep, md, strategy, warnings))
        warnings.extend(repeats(md, ep / 'narasi.md'))
        if not req:
            errors.append('Lengkapi requirement.md.')
    audio, visual, missing = inventory(ep, req)
    if (audio or visual) and 'masih kosong' in req:
        warnings.append('Perbarui catatan bahan di requirement.md.')
    preview = next((p for p in work.glob('*.mp4') if 'pratinjau' in p.name.lower()), None)
    final, qa, reviewed = quality(ep)
    meta = json.loads(read(ep / 'metadata.json') or '{}')
    posts = [perf.summary(post) for post in perf.read(ep / 'performance.json')['posts']]
    mains = [p for p in posts if p['format'] == 'utama']
    if meta.get('status') is True or mains:
        stage = 'evaluated' if mains and all('review' in p for p in mains) else 'published'
    elif not md:
        stage = 'idea'
    elif not lines:
        stage = 'research'
    elif errors:
        stage = 'script'
    elif qa:
        stage = 'ready' if reviewed and modern else 'qa'
    elif final:
        stage = 'render'
    elif preview:
        stage = 'preview'
    elif not audio:
        stage = 'audio'
    elif missing:
        stage = 'assets'
    else:
        stage = 'render'
    action = dict(idea='Tentukan sudut cerita', research='Lengkapi riset dan dialog',
                  script='Periksa naskah dan strategi', audio='Siapkan rekaman dialog',
                  assets=f'Periksa {len(missing)} layar wajib', preview='Cocokkan dengan rekaman akhir',
                  render='Periksa hasil produksi dan QA', qa='Tinjau hasil tanpa suara dan periksa kredit',
                  ready='Tunggu keputusan Tuan', published='Catat data per platform',
                  evaluated='Bawa satu pelajaran ke naskah berikutnya')[stage]
    if stage == 'preview' and not audio:
        action = 'Menunggu rekaman ' + (field(md, 'audio').split(',')[0] or 'dialog')
    files = {k: ep / v for k, v in [('Strategi', 'strategy.md'), ('Naskah', 'narasi.md'),
                                   ('Bahan', 'requirement.md'), ('Caption', 'caption.txt'),
                                   ('ElevenLabs', 'elevenlabs.txt'), ('VoiceStudio', 'voicestudio.txt')]}
    if preview:
        files['Pratinjau'] = preview
    if final:
        files['Video'] = final
    for name in ('singkat.mp4', 'kuis.mp4', 'story.html', 'poster.png', 'carousel-01.png'):
        files[name.split('.')[0].capitalize()] = work / 'build_variants' / name
    return dict(id=ep.name, title=field(md, 'judul') or ep.name, stage=stage, action=action,
                strategy=strategy, missing=missing, errors=errors, warnings=warnings, audio=audio,
                visual=visual, qa=qa, posts=posts, links={k: p.relative_to(ep.parent.parent).as_posix()
                    for k, p in files.items() if p.is_file()}, hook=lines[0][1] if lines else '',
                research=field(md, 'Tanggal riset'), caption=read(ep / 'caption.txt'))


def dashboard(rows):
    with (ROOT / 'videos/calendar.csv').open() as file:
        calendar = list(csv.DictReader(file))
    for entry in calendar:
        date.fromisoformat(entry['date'])
        if entry['episode'] not in {r['id'] for r in rows} or entry['format'] not in perf.FORMATS:
            raise ValueError('Unknown calendar entry: ' + entry['episode'])
    data = dict(episodes=rows, calendar=calendar, today=date.today().isoformat(), labels=STAGES)
    template = (TEMPLATES / 'dashboard.html').read_text()
    return template.replace('__CONTENT__', json.dumps(data, ensure_ascii=False).replace('<', r'\u003c'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['init', 'dashboard', 'audit', 'review', 'record'])
    parser.add_argument('episode', nargs='?', help='Number or exact folder name')
    parser.add_argument('--data', type=Path, help='One private post JSON object, with all snapshots so far')
    parser.add_argument('--confirm', nargs='+', choices=REVIEW, help='Manual checks completed on both exports')
    args = parser.parse_args()
    eps = sorted((d for d in (ROOT / 'videos').glob('[0-9]*_*') if d.is_dir()), reverse=True)
    if args.episode:
        eps = [d for d in eps if args.episode in (d.name, d.name.split('_')[0])]
        if len(eps) != 1 or args.command == 'dashboard':
            parser.error('Use a unique episode folder, or omit the episode for dashboard')
    if args.command in ('record', 'review') and len(eps) != 1:
        parser.error('Specify one episode')
    if args.command == 'init':
        for ep in eps:
            path = ep / 'performance.json'
            if not path.exists():
                perf.save(path, perf.empty())
        print('Local performance files checked:', len(eps))
        return
    if args.command == 'record':
        if not args.data:
            parser.error('Supply --data with one measured post')
        path = eps[0] / 'performance.json'
        data = perf.read(path)
        item = json.loads(args.data.read_text())
        identity = ('platform', 'format', 'variant')
        for old in data['posts']:
            if all(old[k] == item[k] for k in identity):
                if any(k != 'snapshots' and item.get(k) != v for k, v in old.items()):
                    parser.error('Cannot overwrite an existing post or review')
                if any(item['snapshots'].get(k) != v for k, v in old['snapshots'].items()):
                    parser.error('Retain all previously recorded snapshots unchanged')
                data['posts'].remove(old)
                break
        data['posts'].append(item)
        perf.save(path, data)
        print('Saved locally:', path)
        return
    if args.command == 'review':
        ep = eps[0]
        final, qa, _ = quality(ep)
        if not qa or audit(ep)['errors'] or set(args.confirm or []) != set(REVIEW) or int(ep.name[:2]) < 23:
            parser.error('Require both current QA passes, complete copy, and all manual checks')
        base = final.name.removesuffix(' captions.mp4')
        paths = [ep / 'work' / (base + suffix) for suffix in ('.mp4', ' captions.mp4', ' cover.jpg')]
        paths += [ep / k for k in ('narasi.md', 'caption.txt', 'strategy.md')]
        data = dict.fromkeys(REVIEW, True)
        data['files'] = list(map(version, paths))
        (ep / 'work/review.json').write_text(json.dumps(data, indent=2))
        print('Local checks saved. Publishing stays manual.')
        return
    rows = [audit(d) for d in eps]
    if args.command == 'dashboard':
        out = ROOT / 'dashboard.html'
        out.write_text(dashboard(rows))
        print('Built', out, len(rows), 'episodes')
        return
    for row in rows:
        print(row['id'], row['stage'], f"audio={row['audio']} visuals={row['visual']} missing={len(row['missing'])}")
        for key, kind in [('errors', 'FAIL'), ('warnings', 'WARN')]:
            for msg in row[key]:
                print(' ', kind, msg)
    return int(any(r['errors'] for r in rows))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, AttributeError, TypeError) as exc:
        raise SystemExit('Content check failed: ' + str(exc))
