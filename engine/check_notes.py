"""Check the links from notes.md to live checklist rules and episode retrospectives.

Run from the project root with python3 engine/check_notes.py. A reviewer still
needs to verify the evidence and that each rule covers the change it names.
"""
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).absolute().parents[1]     # not resolve(): a Studio workspace reaches engine/ through a link
TASK = re.compile(r'^- \[([ x])\] (\S.*)$')
LINK = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')


def anchor(title):
    return re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-')


def check(root):
    rules = {}
    section = None
    checklist = False
    for line in (root / 'SKILL.md').read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            checklist = line.startswith('## Aturan wajib ringkas')
            section = None
        if checklist and line.startswith('### '):
            section = anchor(line[4:])
        rule = re.match(r'^- \*\*(.+?)\.\*\* \S', line)
        if section and rule:
            rules[rule[1]] = 'SKILL.md#' + section

    retros = set()
    for path in (root / 'videos').glob('*/narasi.md'):
        for title in re.findall(r'(?m)^#{2,3} (Retro produksi.*)$', path.read_text(encoding='utf-8')):
            retros.add(path.relative_to(root).as_posix() + '#' + anchor(title))

    errors = []
    completed = pending = 0
    covered = set()
    current_retro = None
    notes = (root / 'notes.md').read_text(encoding='utf-8')
    for n, line in enumerate(notes.splitlines(), 1):
        if line.startswith('#'):
            current_retro = None
        task = TASK.match(line)
        if line.startswith('- ') and not task:
            errors.append(f'notes.md:{n}: use "- [x] " or "- [ ] " with a description')
        if task:
            if current_retro:
                covered.add(current_retro)
            if task[1] == 'x':
                completed += 1
                if not any(rules.get(label) == url for label, url in LINK.findall(line)):
                    errors.append(f'notes.md:{n}: link the exact rule name to its active SKILL.md section')
                if not re.search(r'\w', LINK.sub('', task[2])):
                    errors.append(f'notes.md:{n}: describe the change and its evidence')
            else:
                pending += 1
        for label, url in LINK.findall(line):
            path, _, fragment = unquote(url).partition('#')
            if '://' in path:
                continue
            if not (root / path).is_file():
                errors.append(f'notes.md:{n}: missing file {path}')
            elif path == 'SKILL.md' and fragment and rules.get(label) != url:
                errors.append(f'notes.md:{n}: unknown or moved rule "{label}"')
            elif fragment.startswith('retro-produksi'):
                if url not in retros:
                    errors.append(f'notes.md:{n}: unknown retrospective {url}')
                elif line.startswith('#'):
                    current_retro = url
    for url in sorted(retros - covered):
        errors.append(f'notes.md: missing retrospective {url}')
    if not completed:
        errors.append('notes.md: no verified changes')
    return errors, completed, pending, len(retros)


if __name__ == '__main__':
    errors, completed, pending, retros = check(ROOT)
    for error in errors:
        print('FAIL', error)
    print('FAIL' if errors else 'PASS', f'{completed} applied, {pending} pending, {retros} retrospectives')
    sys.exit(int(bool(errors)))
