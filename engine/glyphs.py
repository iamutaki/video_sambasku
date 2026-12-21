"""Fonts that refuse to draw a character they do not have.

A character missing from Poppins (a symbol or emoji: ♪ ✓ → ★ ❤ 🔥 ...) is drawn as the font's .notdef glyph, a box
with a cross, and nothing complains: episode 11 shipped with ♪ boxes floating around its hook. Every engine font is
loaded through load(), so drawing such text stops the render and names the character. Icons are drawn as vectors
(glyph() / icon() / icon10() in scene_kit.py, props.py), never typed as Unicode symbols.
"""
import unicodedata
from PIL import ImageFont

_HAS = {}      # (font path, char) -> bool
_PROBE = 64


def _covers(path, ch):
    k = (path, ch)
    if k not in _HAS:
        if ord(ch) < 0x7f: _HAS[k] = True
        elif unicodedata.category(ch) in ('Cc', 'Cf', 'Zs', 'Zl', 'Zp'): _HAS[k] = True   # controls, joiners, spaces
        else:
            f = ImageFont.truetype(path, _PROBE)
            nd = f.getmask('\U0010fffd')                                  # private-use: always the .notdef box
            m = f.getmask(ch)
            _HAS[k] = not (m.size == nd.size and bytes(m) == bytes(nd))
    return _HAS[k]


def missing(path, text):
    """characters of text that the font file at path cannot draw"""
    return sorted({ch for ch in str(text) if not _covers(path, ch)})


class GuardedFont(ImageFont.FreeTypeFont):
    def getmask2(self, text, *a, **k):
        bad = missing(self.path, text)
        if bad:
            raise SystemExit('glyphs: %s has no glyph for %s in %r: it would draw a box with a cross. Draw the icon '
                             'as a vector (glyph()/icon() kinds in engine/scene_kit.py, props.py) or remove the '
                             'character.' % (self.path.rsplit('/', 1)[-1],
                                             ', '.join('%r U+%04X %s' % (c, ord(c), unicodedata.name(c, '?')) for c in bad),
                                             str(text)))
        return super().getmask2(text, *a, **k)


def load(path, size):
    return GuardedFont(path, size)


def scan(paths, font_path):
    """[(file, line, char, text)] for characters the font cannot draw in the string literals of .py files and in
    plain text files (script.txt = captions). Run before a render so the whole episode fails at once, not one frame."""
    import ast, io, tokenize
    out = []
    for p in paths:
        try: src = open(p, encoding='utf-8').read()
        except OSError: continue
        if p.endswith('.py'):
            for tok in tokenize.generate_tokens(io.StringIO(src).readline):
                if tok.type != tokenize.STRING: continue
                try: val = ast.literal_eval(tok.string)
                except (ValueError, SyntaxError): continue
                if isinstance(val, str):
                    out += [(p, tok.start[0], c, val) for c in missing(font_path, val)]
        else:
            for i, line in enumerate(src.split('\n'), 1):
                out += [(p, i, c, line) for c in missing(font_path, line)]
    return out
