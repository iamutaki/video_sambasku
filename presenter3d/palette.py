"""Palet presenter 3D, diambil dari palet sprite pixel art (04_verifikasi/work/assets/px/grid.json).

Nilai disimpan sRGB 0..255 (sama dengan grid.json); `lin()` mengubah ke linear untuk node Blender.
Pasangan (terang, bayangan) dipakai shading toon 2 nada.
"""

SKIN = (242, 175, 115)
SKIN_SH = (194, 121, 74)
HAIR = (90, 61, 45)
HAIR_SH = (62, 42, 34)
CARAMEL = (169, 106, 66)
CARAMEL_SH = (123, 82, 58)
TEE = (54, 47, 51)
TEE_SH = (31, 27, 29)
PANTS = (73, 66, 66)
PANTS_SH = (48, 40, 40)
SHOE = (240, 225, 206)
SHOE_SH = (203, 194, 182)
SOLE = (18, 13, 12)
OUTLINE = (18, 13, 12)
EYE = (32, 19, 15)
GOATEE = (48, 29, 20)
NAVY_BG = (15, 31, 79)  # latar video (#0f1f4f), hanya untuk lembar pratinjau


def _to_linear(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lin(rgb, a=1.0):
    """sRGB 0..255 -> RGBA linear untuk socket warna Blender."""
    return tuple(_to_linear(float(v)) for v in rgb) + (a,)
