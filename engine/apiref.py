"""Helper reference without reading the engine (SKILL.md "Cara membaca panduan ini"): signatures and the first docstring
line of every top-level function, plus the keys of UPPERCASE dicts (props KINDS, SFX tables, ...). Reads the source
with ast, imports nothing, so it is safe and fast.

    python engine/apiref.py                       # modules and their function names (overview)
    python engine/apiref.py scene_kit             # every signature in one module
    python engine/apiref.py say screen4 KINDS     # look up names (substring, case-insensitive) across the engine
    python engine/apiref.py work/scripts/render_video.py   # helpers defined in an episode script

Works from the repo root or an episode folder."""
import ast, glob, os, sys

ENGINE = os.path.dirname(os.path.abspath(__file__))


def _doc(node, lines):
    d = ast.get_docstring(node)
    if d: return d.strip().split('\n')[0]
    k = node.lineno - 2                          # no docstring: the comment line right above the def
    while k >= 0 and lines[k].lstrip().startswith('@'): k -= 1
    if k >= 0 and lines[k].lstrip().startswith('#'): return lines[k].strip('# \n')
    tail = lines[node.lineno - 1].split('#', 1)  # or a comment at the end of the def line
    return tail[1].strip() if len(tail) > 1 and node.body and node.body[0].lineno == node.lineno else ''


def entries(path):
    src = open(path, encoding='utf-8').read(); lines = src.split('\n')
    out = []
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith('__'):
            out.append((n.name, f'{n.name}({ast.unparse(n.args)})', _doc(n, lines)))
        elif isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            name = n.targets[0].id
            if not name.isupper() or len(name) < 3: continue
            v = n.value
            if isinstance(v, ast.Dict):
                keys = [ast.unparse(k).strip('\'"') for k in v.keys if k is not None]
            elif isinstance(v, ast.Call) and getattr(v.func, 'id', '') == 'dict':
                keys = [k.arg for k in v.keywords if k.arg]
            else: continue
            out.append((name, f'{name} keys', ', '.join(keys)))
    return out


def modules():
    return sorted(p for p in glob.glob(os.path.join(ENGINE, '*.py')) if not p.endswith('apiref.py'))


def show(path, rows):
    print(f'## {os.path.relpath(path)}')
    for _, sig, doc in rows: print(f'{sig}' + (f'  # {doc}' if doc else ''))


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        for p in modules():
            names = [n for n, _, _ in entries(p)]
            if names: print(f'{os.path.basename(p)[:-3]} ({len(names)}): ' + ' '.join(names))
        sys.exit(0)
    paths = [a for a in args if a.endswith('.py') and os.path.exists(a)]
    mods = [os.path.join(ENGINE, a + '.py') for a in args if os.path.exists(os.path.join(ENGINE, a + '.py'))]
    for p in paths + mods: show(p, entries(p))
    words = [a.lower() for a in args if a not in paths and os.path.join(ENGINE, a + '.py') not in mods]
    if words:
        hit = False
        for p in modules():
            rows = [r for r in entries(p) if any(w in r[0].lower() for w in words)]
            if rows: show(p, rows); hit = True
        if not hit: print('no match:', ' '.join(words)); sys.exit(1)
