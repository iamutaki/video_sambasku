#!/usr/bin/env python3
"""Bersihkan file build, cache, dan video jadi dari episode yang sudah selesai dan diunggah.

    python3 clean_episodes.py                    lihat dulu: apa yang akan dihapus, belum menghapus apa pun
    python3 clean_episodes.py --hapus            hapus sungguhan
    python3 clean_episodes.py 11 16 --hapus      hanya episode ini (nomor atau nama folder)

./clean.sh sama dengan python3 clean_episodes.py dan menerima pilihan yang sama.

Penandanya videos/NN_slug/metadata.json: {"status": true} = selesai dan videonya sudah diunggah, boleh
dibersihkan. {"status": false}, tanpa file, atau isinya salah = episode dilewati.

Dihapus: isi daftar DIRS dan FILES di bawah, __pycache__, .DS_Store, dan video jadi (work/*.mp4, permintaan Tuan: sudah
diunggah; tidak ada salinannya di git). Episode yang belum punya cover: videonya ditahan dulu.
Disimpan: semua yang lain. Cover (acuan untuk konten berikutnya), input/, assets/, narasi, script adegan, suara, data
kerja kecil, dan work/vid_raw/ (screenshot asli sebelum diblur, tidak ada salinannya di git). File yang di-track git tidak pernah dihapus.
Merender lagi episode yang sudah bersih: engine/README.md "Bersihkan episode selesai"."""
import argparse
import fnmatch
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.join(ROOT, 'videos')
DIRS = ('build', 'build_*', 'frames', 'vid', 'vid[0-9]')                     # inside work/
TINY = 5e4        # bytes; less than this is only a .DS_Store that Finder made again: shown as clean
FILES = ('env.npy', 'words.json', 'locate_cache.json', '.locate_ocr*')       # inside work/
VIDEO, COVER = '*.mp4', '*cover*.jpg'                                       # inside work/


def status(ep):
    """(True/False, reason) from metadata.json; only a real JSON true counts as done"""
    p = os.path.join(ep, 'metadata.json')
    if not os.path.exists(p):
        return False, 'belum ada metadata.json'
    try:
        with open(p, encoding='utf-8') as f:
            s = json.load(f)['status']
    except (ValueError, KeyError, TypeError):
        return False, 'metadata.json tidak terbaca'
    if not isinstance(s, bool):
        return False, 'status harus true atau false, tanpa tanda kutip'
    return s, 'status false'


def has_cover(ep):
    return bool(fnmatch.filter(os.listdir(os.path.join(ep, 'work')), COVER))


def targets(ep):
    """paths to delete in one episode; its finished videos only when a cover is there to keep"""
    work, out = os.path.join(ep, 'work'), []
    for e in sorted(os.scandir(work), key=lambda e: e.name) if os.path.isdir(work) else ():
        pats = DIRS if e.is_dir() else FILES + ((VIDEO,) if has_cover(ep) else ())
        if any(fnmatch.fnmatchcase(e.name, p) for p in pats):
            out.append(e.path)
    for r, ds, fs in os.walk(ep):
        ds[:] = [d for d in ds if os.path.join(r, d) not in out]
        out += [os.path.join(r, d) for d in ds if d == '__pycache__'] + [os.path.join(r, f) for f in fs if f == '.DS_Store']
        ds[:] = [d for d in ds if d != '__pycache__']
    return out


def tracked(paths):
    """the paths that hold at least one file git tracks"""
    r = subprocess.run(['git', '-C', ROOT, 'ls-files', '-z'], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('git tidak bisa dibaca, tidak ada yang dihapus: ' + r.stderr.strip())
    files = [os.path.join(ROOT, f) for f in r.stdout.split('\0') if f]
    return {p for p in paths if any(f == p or f.startswith(p + os.sep) for f in files)}


def size(p):
    if os.path.islink(p) or not os.path.isdir(p):
        return os.lstat(p).st_size
    return sum(os.lstat(os.path.join(r, f)).st_size for r, _, fs in os.walk(p) for f in fs)


def remove(p):
    if os.path.isdir(p) and not os.path.islink(p):
        shutil.rmtree(p)
    else:
        os.remove(p)


def pick(names, wanted):
    """episodes named on the command line: a number (16) or a folder name (16_bejelujor)"""
    out = []
    for w in wanted:
        w = os.path.basename(w.rstrip('/'))
        hit = [n for n in names if n == w or n.split('_')[0] == w.zfill(2)]
        if not hit:
            raise SystemExit('episode tidak ditemukan: ' + w)
        out += hit
    return sorted(set(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('episode', nargs='*', help='nomor atau nama folder; kosong = semua')
    ap.add_argument('--hapus', action='store_true', help='hapus sungguhan (tanpa ini hanya melihat)')
    a = ap.parse_args()
    names = sorted(e.name for e in os.scandir(VIDEOS) if e.is_dir() and e.name[0].isdigit())
    if a.episode:
        names = pick(names, a.episode)

    plan, skipped = {}, []
    for n in names:
        done, why = status(os.path.join(VIDEOS, n))
        if done:
            plan[n] = targets(os.path.join(VIDEOS, n))
        else:
            skipped.append((n, why))
    keep = tracked([p for ps in plan.values() for p in ps])

    total, failed = 0, 0
    for n, ps in plan.items():
        ep, parts, mb, nv, vb = os.path.join(VIDEOS, n), [], 0, 0, 0
        for p in ps:
            rel = os.path.relpath(p, ep)
            if p in keep:
                print('  %s/%s dilewati: ada file yang di-track git' % (n, rel))
                continue
            s = size(p)
            if a.hapus:
                try:
                    remove(p)
                except OSError as e:
                    print('  GAGAL %s/%s: %s' % (n, rel, e))
                    failed += 1
                    continue
            mb += s
            if p.endswith('.mp4'):
                nv, vb = nv + 1, vb + s
            elif s >= 1e6:
                parts.append('%s %.0f' % (rel.replace('work/', '', 1), s / 1e6))
        if nv:
            parts.append('%d video jadi %.0f' % (nv, vb / 1e6))
        work = os.path.join(ep, 'work')
        if os.path.isdir(work) and not has_cover(ep) and fnmatch.filter(os.listdir(work), VIDEO):
            print('  %s: video jadi ditahan, belum ada cover di work/' % n)
        total += mb
        print('%-24s %7.1f MB  %s' % (n, mb / 1e6, ', '.join(parts)) if mb >= TINY else '%-24s   sudah bersih' % n)
    for n, why in skipped:
        print('%-24s   dilewati (%s)' % (n, why))
    print('\n%s: %.2f GB dari %d episode' % ('Dihapus' if a.hapus else 'Akan dihapus', total / 1e9, len(plan)))
    if not a.hapus and total >= TINY:
        print('Belum ada yang dihapus. Jalankan lagi dengan --hapus.')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
