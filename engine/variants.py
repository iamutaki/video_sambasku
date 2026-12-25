"""Build silent editorial previews from an existing episode. Never import source audio."""
import argparse
import base64
import html
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import check_narasi as scripts

ENGINE = Path(__file__).resolve().parent
WINDOWS = {'singkat': (20, 30), 'kuis': (10, 15)}


def probe(path):
    data = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams',
                                              '-show_format', '-of', 'json', path]))
    stream = data['streams'][0]
    if (len(data['streams']) != 1 or stream['codec_type'] != 'video'
            or (stream['width'], stream['height'], stream['r_frame_rate']) != (1080, 1920, '30/1')):
        raise ValueError('Expected a silent 1080x1920 preview at 30 fps')
    return float(data['format']['duration'])


def cut(source, out, ranges, duration):
    low, high = WINDOWS[out.stem]
    expected = sum(b - a for a, b in ranges)
    if not all(0 <= a < b <= duration for a, b in ranges) or not low <= expected <= high:
        raise ValueError('Invalid preview ranges')
    filters = [f'[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS[v{i}]'
               for i, (a, b) in enumerate(ranges)]
    # Replace the source timeline, which jumps backwards when the shots are reordered.
    filters.append(''.join(f'[v{i}]' for i in range(len(ranges))) + f'concat=n={len(ranges)}:v=1:a=0,'
                   'drawbox=y=0:h=8:w=iw:color=0x0a1234:t=fill[base]')
    filters.append('color=c=0xffce28:size=1080x8:rate=30[bar]')
    filters.append(f'[base][bar]overlay=x=-w+w*t/{expected}:y=0:shortest=1[out]')
    temp = out.with_suffix('.tmp.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(source), '-filter_complex', ';'.join(filters),
                    '-map', '[out]', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(temp)], check=True)
    actual = probe(temp)
    if not low <= actual <= high or abs(actual - expected) > len(ranges) / 30:
        raise ValueError(f'Unexpected duration: {actual}')
    temp.replace(out)
    print(f'PASS {out.name} {actual:.2f}s, silent preview')


def uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode('ascii')


def cards(data, out, browser):
    template = (ENGINE / 'templates/card.html').read_text()
    for weight in ('Medium', 'Bold'):
        template = template.replace('@' + weight, uri(ENGINE / f'fonts/Poppins-{weight}.ttf', 'font/ttf'))
    pages = [('story', data['story']), ('poster', data['poster'])]
    pages += [(f'carousel-{n:02}', slide) for n, slide in enumerate(data['carousel'], 1)]
    pages.append(('story-poll', data['story']))
    for i, (name, item) in enumerate(pages):
        kind = name.split('-')[0]
        width, height = 1080, 1920 if kind == 'story' else 1350
        character, pose = item['character'], item['pose']
        if not character.isalnum() or pose not in ('open', 'point', 'think', 'arms'):
            raise ValueError('Unknown character or pose')
        image = uri(ENGINE / f'assets/hd/{character}/bust_{pose}.png', 'image/png')
        values = {k: html.escape(item.get(k, '')) for k in ('label', 'headline', 'text', 'note')}
        choices = item.get('choices', [])
        if kind == 'story' and (len(choices) != 2 or item['answer'] not in choices):
            raise ValueError('Expected two options and one answer')
        options = '' if name == 'story-poll' else ''.join(
            f'<button data-right="{int(x == item["answer"])}">{html.escape(x)}</button>' for x in choices)
        values.update(image=image, kind=kind, options=options, height=str(height),
                      theme=['pink', 'mint', 'sun', 'mint', 'pink'][i % 5] if kind != 'story' else 'pink',
                      page=f"{i-1:02} / {len(data['carousel']):02}" if kind == 'carousel' else '')
        page = template
        for key, value in values.items():
            page = page.replace('@' + key, value)
        file = out / (name + '.html')
        file.write_text(page)
        if browser:
            with tempfile.TemporaryDirectory() as profile:
                subprocess.run([browser, '--headless', '--no-first-run', '--disable-background-networking',
                                '--disable-gpu', '--disable-extensions', '--hide-scrollbars',
                                '--user-data-dir=' + profile, '--force-device-scale-factor=1',
                                f'--window-size={width},{height}', '--virtual-time-budget=1800',
                                '--screenshot=' + str(out / (name + '.png')), file.as_uri()], check=True)
        print('Built', name)


def build(ep, mode, browser):
    data = json.loads((ep / 'variants.json').read_text())
    research = scripts.section((ep / 'narasi.md').read_text(), '## Riset media sosial') or ''
    out = ep / 'work/build_variants'
    out.mkdir(exist_ok=True, parents=True)
    if set(data['captions']) != set(WINDOWS) | {'carousel', 'story', 'poster'}:
        raise ValueError('Missing or unexpected caption')
    for kind, text in data['captions'].items():
        file = out / (kind + '-caption.txt')
        file.write_text(text.strip() + '\n')
        errors = scripts.check_post(file, research)
        if errors:
            raise ValueError(f'{kind}: {errors}')
    if mode != 'cards':
        source = ep / 'work' / data['source']
        if source.resolve().parent != (ep / 'work').resolve() or set(data['cuts']) != set(WINDOWS):
            raise ValueError('Expected the two preview cuts and a local source')
        duration = probe(source)
        for key, ranges in data['cuts'].items():
            cut(source, out / (key + '.mp4'), ranges, duration)
    if mode != 'video':
        cards(data, out, browser)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('episode', type=Path)
    parser.add_argument('--only', choices=('cards', 'video'))
    parser.add_argument('--png', action='store_true', help='Export PNGs with a local headless Chrome')
    args = parser.parse_args()
    browser = None
    if args.png:
        # by name on Linux, else where macOS and Windows install it
        places = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'] + [
            os.path.join(os.environ[k], 'Google/Chrome/Application/chrome.exe')
            for k in ('ProgramFiles', 'ProgramFiles(x86)', 'LOCALAPPDATA') if k in os.environ]
        browser = shutil.which('google-chrome') or shutil.which('chromium') or next(filter(os.path.isfile, places), None)
        if not browser:
            parser.error('Install Chrome or omit --png to keep the HTML cards only')
    build(args.episode.resolve(), args.only, browser)
