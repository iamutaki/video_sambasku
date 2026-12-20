"""Palet presenter 3D, disampel dari character sheet acuan (presenter3d/ref/character_sheet.png).

Nilai disimpan sRGB 0..255; `lin()` mengubah ke linear untuk node Blender.
Pasangan (terang, bayangan) dipakai shading toon 2 nada.
"""

SKIN = (245, 176, 116)
SKIN_SH = (214, 140, 90)
HAIR = (66, 46, 36)
HAIR_SH = (36, 27, 26)
CARAMEL = (160, 105, 60)
CARAMEL_SH = (112, 72, 45)
TEE = (61, 52, 56)
TEE_SH = (38, 34, 39)
PANTS = (56, 50, 53)
PANTS_SH = (34, 30, 34)
SHOE = (43, 38, 43)
SHOE_SH = (28, 25, 28)
SOLE = (247, 234, 210)
SOLE_SH = (214, 200, 178)
LACE = (249, 241, 220)
OUTLINE = (24, 19, 18)
BROW = (36, 27, 26)
IRIS = (74, 45, 30)
EYE_HI = (255, 255, 255)
MOUTH = (110, 52, 40)
GOATEE = (36, 27, 26)
NAVY_BG = (15, 31, 79)  # latar video (#0f1f4f), hanya untuk lembar pratinjau


def _to_linear(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lin(rgb, a=1.0):
    """sRGB 0..255 -> RGBA linear untuk socket warna Blender."""
    return tuple(_to_linear(float(v)) for v in rgb) + (a,)

# rongga mulut (tahap 3)
MOUTH_IN = (70, 28, 26)
TONGUE = (196, 98, 92)  # sama dengan lidah di pipeline 2D (char4.py)
TEETH = (250, 244, 232)
