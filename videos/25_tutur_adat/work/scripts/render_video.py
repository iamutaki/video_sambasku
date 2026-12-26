"""Episode 25_tutur_adat: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/25_tutur_adat/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py hook                                 the first 3 s: who, which face, words, motion
  python work/scripts/render_video.py all                                  full render (parallel)
Override any engine helper by defining it again below the kit line. Reference episode: videos/23_jadi_verifikator."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
import props as PR

# ------------------------------------------------------------------ narration and screens
# Narration = 26 per-line ElevenLabs clips composed by work/compose_clips.py (89.61 s, tempo 1.08).
# asr.json: Whisper turbo; "Engger", "petua", "sambas", "Betul lah Pak Petul" fixed to the script
# (work/scripts/fix_asr.py; asr_whisper.json = Whisper as it was).
# Screens: six stills from Tuan (beranda, tutur, form, peribahasa, usulan, idiom); avatars + names on beranda burned.
# 'Usulkan Peribahasa' (with the Makna field) is REDRAWN (engine/mockui.py) with ARB text:
# the recorded Peribahasa still shows the list, not the contribute form (make_mocks.py).
LIFT = (36, 58, 128, 236)
PAPER = (250, 240, 205)
SCRATCH = (168, 148, 96)


def scroll(im, cx, cy, w, g, t0, t1=None, full=False, glow=False, note=True, ink=None):
    """episode hero: a rolled scroll (petuah) - empty (coretan only) or filled with lines.
    ink = 0..1: how much of the writing is there (lines appear or fade away row by row)."""
    if g < t0 or (t1 is not None and g > t1 + 0.3): return
    p = eb((g - t0) / 0.5); q = 1.0 if t1 is None or g < t1 else 1 - eoe((g - t1) / 0.3)
    w = int(w * cl(p, 0.05, 1.08) * q); h = int(w * 0.62)
    if w < 24: return
    L = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    roll = max(6, w // 14)
    d.rounded_rectangle((roll, roll, w - roll - 1, h - roll - 1), radius=roll, fill=PAPER + (255,),
                        outline=SCRATCH + (255,), width=max(2, w // 90))
    for yy in (roll, h - roll - 1):    # the two rolled ends
        d.rounded_rectangle((roll // 2, yy - roll // 2, w - roll // 2, yy + roll // 2), radius=roll // 2,
                            fill=(214, 198, 150, 255), outline=SCRATCH + (255,), width=2)
    rows = max(2, (h - 3 * roll) // (roll + 6))
    for i in range(rows):              # coretan (never real Sambas sentences, narasi.md)
        x0 = roll + w // 9; x1 = w - roll - w // 9 - (w // 3 if i == rows - 1 and not full else 0)
        yy = roll + (i + 0.7) * (h - 2 * roll) / (rows + 0.4)
        xe = x1 if full else x0 + (x1 - x0) * (0.28 + 0.18 * i)
        if ink is not None: xe = x0 + (x1 - x0) * cl(ink * rows - i)
        if xe > x0 + 1: d.line((x0, yy, xe, yy), fill=SCRATCH, width=max(2, w // 60))
    if glow:
        d.rounded_rectangle((-3, -3, w + 2, h + 2), radius=roll + 3, outline=YEL + (255,), width=4)
    by = 10 * math.sin((g - t0) * 2.4)
    pa_sh(im, L, int(cx - w / 2), int(cy - h / 2 + by), cl(p * 2) * q)
    if note: LY.note('prop', 'gulungan', (int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)), g)


def hook_draw(im, g, t0):
    scroll(im, 472, 760, 300, g, t0, full=True, glow=True)
    sticker(im, 'TERTULIS', 700, 620, g, t0 + 0.12, rot=-12, sz=44)

# ------------------------------------------------------------------ UI targets (source px, from locate.py)
TUTUR_CHIP = span(ui('beranda', 'Tutur'), ui('beranda', 'Adat'), pad=10)
TUTUR_TAP = tap_at('beranda', 'Adat')
V_BER = view_on('beranda', TUTUR_CHIP, zoom=1.2, frac=0.42, wide=True)
SUBJ = ui('tutur', 'Catatan adat', mode='text', pad=8)
K_SER = ui('tutur', 'Serapah', pad=10); K_PAN = ui('tutur', 'Pantan', pad=10)
K_PUN = ui('tutur', 'Punji', pad=10); K_SYA = ui('tutur', 'Syair', pad=10)
V_TUT1 = view_on('tutur', SUBJ, zoom=1.25, frac=0.34, wide=True)
V_TUT2 = view_on('tutur', span(K_SER, K_SYA, pad=14), zoom=1.2, frac=0.55, wide=True)
TAM = span(ui('tutur', 'Tambah'), ui('tutur', 'Tuturan'), pad=8); TAM_TAP = tap_at('tutur', 'Tuturan')
V_TAM = view_on('tutur', TAM, zoom=1.2, frac=0.5, wide=True)
PANT = ui('tutur', 'Pantang', pad=10); PANT_TAP = tap_at('tutur', 'Pantang')
TOAST = ui('tutur', 'Segera', pad=10)
V_PANT = view_on('tutur', PANT, zoom=1.2, frac=0.45, wide=True)
V_TOAST = view_on('tutur', TOAST, zoom=1.1, frac=0.22, wide=True)
BELUM = ui('tutur', 'Belum', mode='text', pad=10)
BELUM_L = (BELUM[0], BELUM[1], 588 - BELUM[0], BELUM[3])      # the whole centred line 'Belum ada entri'
USULB = ui('tutur', 'mengusulkan', mode='text', pad=10)
V_EMPTY = view_on('tutur', span(BELUM, USULB, pad=18), zoom=1.1, frac=0.5, wide=True)
PERI1 = ui('peribahasa', 'Bagai', mode='text', pad=10); PERI2 = ui('peribahasa', 'Begarak', mode='text', pad=10)
V_PERI = view_on('peribahasa', span(PERI1, PERI2, pad=14), zoom=1.15, frac=0.42, wide=True)
F_JUD = span(ui('form', 'Judul', mode='text', pad=10), (16, 199, 572, 267), pad=0)
F_KAT = span(ui('form', 'Kategori', mode='text', pad=10, nth=0), (16, 325, 572, 377), pad=0)
F_ISI = span(ui('form', 'Isi', mode='text', pad=10, nth=0), (16, 545, 572, 598), pad=0)
V_F1 = view_on('form', F_JUD, zoom=1.15, frac=0.30, wide=True)
V_F2 = view_on('form', F_ISI, zoom=1.15, frac=0.55, wide=True)
MAKNA = ui('mockper', 'Makna', mode='text', pad=12)
V_MAK = view_on('mockper', span(MAKNA, (51, 699, 1029, 849), pad=0), zoom=1.0, frac=0.45, wide=True)
USU = span(ui('usulan', 'Kamu', mode='text', pad=14), ui('usulan', 'Saya', mode='text', pad=14), pad=18)
V_USU = view_on('usulan', USU, zoom=1.0, frac=0.45, wide=True)

# camera helpers: view_on() = phone view (centre x, top, zoom); evcard() wants (left x, top y, WIDTH shown), so never mix them
def ev_view(rect, w, h, sw=588, frac=0.45):
    sh = sw * (h - 24) / (w - 24)
    return ((rect[0] + rect[2]) / 2 - sw / 2, (rect[1] + rect[3]) / 2 - frac * sh, sw)
T_PER = (98, 470, 172, 585); T_IDI = (180, 470, 254, 585)      # the Peri-Bahasa and Idiom tiles on 'tutur'

# ------------------------------------------------------------------ knobs
BG_GRID = 'lines'
SMOOTH_MOTION = True
ACTING = True
CROWD = 'stadium'
CTA_T = 81.35
SUN = {0, 10, 12}
PIP = {1, 2, 6}
HOLD = []
MUSIC_DIP = [(9.35, 10.05), (36.75, 37.45), (63.25, 64.15), (78.35, 79.05)]
CALM = [(30.35, 36.94)]
DUO = [(0.0, 9.60), (25.38, 27.01), (37.09, 39.53), (66.45, 70.67), (84.83, 89.61)]
POPOUT = [(0.30, 3.60), (6.30, 8.30)]
READ = [(16.70, 20.70), (49.10, 52.70), (71.20, 75.30)]
PUNCH = [(1.2, 0.035), (9.9, 0.04), (16.9, 0.03), (21.3, 0.035), (30.7, 0.03), (37.6, 0.04),
         (40.5, 0.05), (50.4, 0.035), (59.7, 0.03), (63.9, 0.04), (67.0, 0.03), (71.8, 0.04), (79.3, 0.05)]
CAP_KEEP = [lt(0, 0.35), lt(12, 0.45), lt(23, 0.4)]
SFX_MAX_PM = 38
CROWD_FRONT = [('baim', 0), ('ibnul', 1), ('santri', 0), ('rino', 1)]
CROWD_BACK = [('ibnul', 0), ('santri', 1), ('rino', 0)]
GAZE = [(4.05, 5.85, 0.30, 0.05), (27.31, 29.90, -0.15, 0.0)]
LGAZE = [(0.15, 3.80, 0.35, 0.05), (6.15, 8.49, 0.20, 0.0), (66.45, 70.67, 0.30, 0.05)]
CUES = mk_cues([(t, 'gufron_' + p, 0) for t, p in [
    (4.05, 'open'), (9.69, 'arms'), (13.93, 'point'), (16.66, 'open'), (21.01, 'point'),
    (25.38, 'think'), (27.31, 'point'), (30.35, 'open'), (33.79, 'think'), (37.09, 'open'),
    (40.28, 'arms'), (42.36, 'point'), (46.25, 'open'), (49.06, 'point'), (53.15, 'think'),
    (56.31, 'point'), (59.26, 'open'), (63.46, 'arms'), (66.45, 'think'), (71.12, 'point'),
    (75.68, 'open'), (78.86, 'arms'), (81.02, 'point'), (84.83, 'open')]])
LCUES = mk_cues([(0.15, 'enggar_open', 1), (6.15, 'enggar_think', 1), (25.38, 'napi_think', 1),
                 (37.09, 'enggar_think', 1), (66.45, 'arman_open', 1), (84.83, 'enggar_open', 1)])
REACT = [(9.9, 'sparkle'), (16.9, 'sparkle'), (27.0, 'jump'), (36.2, 'confused'), (41.2, 'sparkle'),
         (48.5, 'sparkle'), (56.5, 'sparkle'), (63.7, 'jump'), (70.8, 'confused'), (79.3, 'sparkle'),
         (85.5, 'sparkle')]
LREACT = [(0.4, 'proud'), (3.0, 'proud'), (7.5, 'confused'), (26.0, 'confused'), (38.5, 'worried'),
          (69.5, 'proud'), (86.0, 'proud')]

# ------------------------------------------------------------------ S0  hook poster L1 sun
# beats: 0.15 Enggar proud + thought bubble of scrolls, 4.05 DITULIS DI MANA?, 6.15 sheepish,
# 6.9 'kepala nenek' scrolls pile up, 8.55 laugh
def S0(g):
    im = bg4(g, 'sun')
    kwords(im, [[('PETUAH', 0.0), ('NENEK', lw(0, 'nenekku'))],
                [('DITULIS', lt(1, 0.05)), ('DI', lw(1, 'ditulis')), ('MANA?', lw(1, 'mana'))]],
           540, 400, 68, g, keys={'NENEK', 'DI', 'MANA?'})
    # giant thought bubble: scrolls fly in while Enggar brags, then pile up on 'kepala nenek'
    sc = eio3(cl(g / 0.5))
    bh = int(200 + 100 * sc + 40 * eoe((g - lw(2, 'kepala')) / 0.4))
    bubble(im, 610, 760, g, 0.10, w=500, h=bh)
    n = 0
    if g >= 0.30: n = min(4, 1 + int((g - 0.30) / 0.45))
    if g >= lw(2, 'kepala'): n = min(7, n + 1 + int((g - lw(2, 'kepala')) / 0.28))
    for i in range(n):
        t0 = 0.30 + 0.45 * i if i < 4 else lw(2, 'kepala') + 0.28 * (i - 3)
        ang = i * 2 * math.pi / max(4, n) + g * 0.9
        scroll(im, 610 + 165 * math.sin(ang), 760 + (bh / 2 - 65) * math.cos(ang), 124, g, t0)
    qbubble(im, 300, 610, g, lw(1, 'Wah') + 0.1, 56)
    say(im, 'Nenekku hafal puluhan petuah!', g, 0.15, 3.85, w=440)
    say(im, 'Di kepala nenek, Ketua.', g, 6.15, 8.45, w=420)
    return im

# ------------------------------------------------------------------ S1  L6 UI zoom navy: beranda Kamus -> chip Tutur Adat
T_PH = lw(4, 'beranda') - 0.65; TAP1 = lw(4, 'Tutur') + 0.15
def S1(g):
    ts = BND[1]; im = bg4(g, 'navy')
    hswap(im, [(ts + 0.1, 'Jangan cuma di ingatan', 58), (T_PH, 'Beranda Kamus', 58)], 540, HY, g)
    if g < T_PH + 0.3:      # the writing fades from the scroll: memory alone does not keep it
        scroll(im, 472, 800, 600, g, ts + 0.05, t1=T_PH - 0.05, ink=1 - cl((g - ts - 0.9) / 2.4))
    if g >= T_PH:
        v = vk(g, [(T_PH + 0.7, (294, 0, 1.0)), (TAP1 - 0.35, V_BER)])
        wide(im, g, T_PH, sshot('beranda', v, [(TAP1 - 0.40, BND[2] - 0.4, [TUTUR_CHIP])], [(TAP1, TUTUR_TAP)], g), taps=[TAP1])
    return im

# ------------------------------------------------------------------ S2  L2 full phone teal: subtitle then kategori chips
def S2(g):
    ts = BND[2]; im = bg4(g, 'teal')
    t_kat = lw(6, 'Kategorinya'); t_per = lw(5, 'peribahasa'); t_idi = lw(5, 'idiom')
    hswap(im, [(ts + 0.08, 'Isi Tutur Adat', 58), (t_kat, 'Pilih kategorinya', 58)], 540, HY, g)
    x, y, z = V_TUT2
    v = vk(g, [(ts + 0.1, (294, 150, 1.0)), (lw(5, 'catatan') + 0.3, V_TUT1), (t_per - 0.45, V_TUT1), (t_per + 0.15, (294, 330, 1.08)),
               (t_kat - 0.1, (294, 345, 1.10)), (t_kat + 0.6, V_TUT2), (BND[3], (x + 14, y + 40, z + 0.06))])
    keys = [(lw(5, 'catatan'), t_per - 0.45, [SUBJ]), (t_per, t_idi - 0.15, [T_PER]), (t_idi, t_kat - 0.25, [T_IDI]),
            (lw(6, 'Serapah'), lw(6, 'Pantan') - 0.15, [K_SER]), (lw(6, 'Pantan'), lw(6, 'punji') - 0.15, [K_PAN]),
            (lw(6, 'punji'), lw(6, 'sampai') - 0.15, [K_PUN]), (lw(6, 'Syair') - 0.1, BND[3] - 0.3, [K_SYA])]
    wide(im, g, ts - 0.2, sshot('tutur', v, keys, (), g))
    return im

# ------------------------------------------------------------------ S3  L4 split plum: Napi asks, answer = nenek -> pencil
def S3(g):
    ts = BND[3]; im = bg4(g, 'plum')
    htxt(im, 'Tanya nenekmu', 540, HY, 58, g, ts + 0.08)
    pp = panel(im, 250, 700, 300, 360, g, ts + 0.10, fill=LIFT)
    if pp:
        L, x, y, a = pp; d = ImageDraw.Draw(L)
        d.text((150, 60), 'Napi', font=font(40, 'Bold'), fill=WHITE, anchor='mm')
        d.text((150, 310), 'Punji itu apa?', font=font(36, 'Bold'), fill=YEL, anchor='mm')
        LY.note('card', 'napi', (x, y, x + 300, y + 360), g); pa_sh(im, L, x, y, a)
    avatar(im, 250, 880, 84, g, ts + 0.25, 'hd/napi/head_smile')
    if g >= ts + 0.35: qbubble(im, 250, 590, g, ts + 0.35, 56)
    pp = panel(im, 720, 700, 320, 360, g, ts + 0.18, fill=LIFT)
    if pp:
        L, x, y, a = pp; d = ImageDraw.Draw(L)
        if g >= ts + 0.25:
            d.rounded_rectangle((70, 44, 250, 104), radius=14, fill=YEL); d.text((160, 74), 'Punji', font=font(44, 'Bold'), fill=INK, anchor='mm')
        if g >= lw(8, 'nenekmu'):
            icon(d, 'person', 80, 225, 60, YEL, (22, 12, 46))
            if g >= lw(8, 'tulis'):
                d.line((140, 225, 185, 225), fill=YEL, width=10); d.polygon([(182, 205), (182, 245), (208, 225)], fill=YEL)
                icon(d, 'pencil', 255, 225, 56, YEL, (22, 12, 46))
        LY.note('card', 'punji', (x, y, x + 320, y + 360), g); pa_sh(im, L, x, y, a)
    say(im, 'Punji itu apa, Ketua?', g, 25.38, 27.01, w=420)
    if g >= lw(8, 'tulis'): ctag(im, 'lalu tulis di sini!', 720, 1040, g, lw(8, 'tulis'), sz=32)
    return im

# ------------------------------------------------------------------ S4  L1 navy: honest beat, empty list + short peribahasa list
def S4(g):
    ts = BND[4]; im = bg4(g, 'navy'); W_, H_ = 740, 540; tp = lw(10, 'Peribahasa')
    hswap(im, [(ts + 0.08, 'Jujur: masih kosong', 60), (tp - 0.08, 'Peribahasa baru segelintir', 54)], 540, HY, g)
    box = dict(x=102, y=550, w=W_, h=H_)
    if g < tp + 0.35:
        v = vk(g, [(ts + 0.5, ev_view(span(K_SER, K_SYA), W_, H_)), (lw(9, 'kosong') - 0.2, ev_view(span(BELUM, USULB), W_, H_)),
                   (tp + 0.4, ev_view(span(BELUM, USULB), W_, H_, sw=520))])
        evcard(im, 'tutur', v, g, ts + 0.10, hls=[(lw(9, 'kosong'), tp - 0.1, [BELUM_L])], tag='Tutur Adat', **box)
    if g >= tp:
        v = vk(g, [(tp, (0, 100, 588)), (lw(10, 'terverifikasi') + 0.2, (0, 150, 588)), (BND[5], (0, 330, 588))])
        evcard(im, 'peribahasa', v, g, tp, tag='Peribahasa', **box)
    return im

# ------------------------------------------------------------------ S5  L5 close-up maroon -> YAK BAYAK bigchip
T_CU1 = BND[5] + 1.15
def S5(g):
    ts = BND[5]; im = bg4(g, 'maroon'); ty = lw(12, 'YAK')
    if g < T_CU1:
        closeup(im, 'enggar', 'worried', g, ts, T_CU1)
    elif g < ty - 0.05:     # an empty scroll and a pencil that trembles over it
        ctag(im, 'nggak pandai menulis?', 540, 520, g, T_CU1, sz=44)
        scroll(im, 500, 760, 580, g, T_CU1, t1=ty - 0.3, ink=0.0)
        q = eb((g - T_CU1 - 0.15) / 0.4)
        if q > 0:
            icon(ImageDraw.Draw(im, 'RGBA'), 'pencil', 520 + 60 * math.sin(g * 2.6) + 7 * math.sin(g * 41), 745 + 6 * math.sin(g * 37),
                 int(100 * cl(q, 0.1, 1.1)), INK, PAPER)
    else:
        bigchip(im, 'YAK BAYAK!', 640, g, ty, 112)
        burst(im, 540, 640, g, ty, 20, 380)
    say(im, 'Aku nggak pandai menulis, Ketua...', g, 37.09, 39.53, w=460)
    return im

# ------------------------------------------------------------------ S6  L6 UI zoom plum: chip Tambah Tuturan -> form fields
TAP6 = lw(13, 'Tuturan') + 0.10
def S6(g):
    ts = BND[6]; im = bg4(g, 'plum'); tw = lw(14, 'Tulis')
    hswap(im, [(ts + 0.1, 'Tambah Tuturan', 58), (tw - 0.1, 'Tulis persis kata nenek', 56)], 540, HY, g)
    t_jud = lw(13, 'judul'); t_kat = lw(13, 'kategori'); t_isi = lw(13, 'isinya')
    def scr_a():
        v = vk(g, [(ts + 0.2, (294, 200, 1.0)), (TAP6 - 0.2, (250, 330, 1.17))])
        return sshot('tutur', v, [(TAP6 - 0.5, TAP6 + 0.1, [TAM])], [(TAP6, TAM_TAP)], g)
    def scr_b():            # the fields run edge to edge: stay at full width and travel down instead of zooming
        v = vk(g, [(TAP6 + 0.3, (294, 70, 1.0)), (t_kat - 0.1, (294, 90, 1.0)), (t_isi + 0.1, (294, 200, 1.0)), (BND[7], (294, 215, 1.0))])
        return sshot('form', v, [(t_jud, t_kat - 0.15, [F_JUD]), (t_kat, t_isi - 0.15, [F_KAT]), (t_isi, tw - 0.1, [F_ISI])], (), g)
    wide(im, g, ts - 0.2, vnav(g, TAP6 + 0.12, scr_a, scr_b, 'push', 0.30), taps=[TAP6])
    if g >= tw:             # grandma's words become lines on the scroll, the pencil follows
        u = cl((g - tw - 0.35) / 2.0)
        scroll(im, 540, 840, 560, g, tw, ink=u, glow=True)
        r = min(5, int(u * 6)); f = u * 6 - r
        if g >= tw + 0.3:
            icon(ImageDraw.Draw(im, 'RGBA'), 'pencil', 350 + 380 * f, 720 + 42 * r, 52, INK, PAPER)
    return im

# ------------------------------------------------------------------ S7  L4 split teal: chips + Usulkan Peribahasa (Makna)
def S7(g):
    ts = BND[7]; im = bg4(g, 'teal'); b = dict(x=340, y=540, w=540, h=560)
    tp, ti, tm = lw(15, 'Peribahasa'), lw(15, 'idiom'), lw(15, 'lengkap') - 0.1
    hswap(im, [(ts + 0.08, 'Usul juga', 58), (tm, 'Lengkap maknanya', 56)], 540, HY, g)
    ctag(im, 'Peribahasa', 192, 640, g, tp - 0.05, sz=34)
    ctag(im, 'Idiom', 192, 760, g, ti - 0.05, sz=34)
    if g < ti + 0.35: evcard(im, 'peribahasa', vk(g, [(ts, (0, 90, 588)), (ti + 0.3, (0, 200, 588))]), g, ts + 0.10, **b)
    if ti <= g < tm + 0.35: evcard(im, 'idiom', vk(g, [(ti, (0, 90, 588)), (tm + 0.3, (0, 420, 588))]), g, ti, **b)
    if g >= tm:
        m = span(MAKNA, (51, 699, 1029, 849))
        evcard(im, 'mockper', vk(g, [(tm, (0, 90, 1080)), (tm + 0.8, ev_view(m, 540, 560, sw=1080))]), g, tm,
               hls=[(lw(15, 'maknanya'), BND[8] - 0.3, [m])], **b)
        ctag(im, 'Makna', 192, 880, g, lw(15, 'maknanya'), sz=34)
    return im

# ------------------------------------------------------------------ S8  L1 navy: usulan queue, status caps, Usulan Saya page
USU_T = ui('usulan', 'Saya', mode='text', pad=12); USU_K = ui('usulan', 'Kamu', mode='text', pad=12)
USU_K = (USU_K[0], USU_K[1], 588 - USU_K[0], USU_K[3])        # the whole centred line
def S8(g):
    ts = BND[8]; im = bg4(g, 'navy'); tp = lw(17, 'Pantau')
    hswap(im, [(ts + 0.08, 'Ditinjau dulu', 60), (tp - 0.05, 'Pantau statusnya', 56)], 540, HY, g)
    if g < tp + 0.3:
        u = eio3(cl((g - ts - 0.1) / 0.7))      # the proposal slides into the queue
        scroll(im, 1300 - 828 * u, 800, 560, g, ts, t1=tp - 0.05, full=True, glow=g >= lw(16, 'tayang'))
        if g < tp:
            sticker(im, 'Menunggu', 600, 640, g, lw(16, 'ditinjau') + 0.15, rot=-8, sz=60, t_out=lw(16, 'tayang') - 0.1)
            sticker(im, 'Disetujui', 480, 820, g, lw(16, 'tayang') + 0.05, rot=6, sz=72)
    if g >= tp:
        v = vk(g, [(tp + 0.5, (0, 60, 588)), (lw(17, 'Adat') + 0.1, ev_view(USU_K, 740, 540)), (BND[9], ev_view(USU_K, 740, 540, sw=560))])
        evcard(im, 'usulan', v, g, tp, x=102, y=550, w=740, h=540, tag='Usulan Tutur Adat Saya',
               hls=[(tp + 0.35, tp + 1.0, [USU_T]), (lw(17, 'Adat'), BND[9] - 0.3, [USU_K])])
    return im

# ------------------------------------------------------------------ S9  L1 plum: Disetujui scroll travels to the heads
def S9(g):
    ts = BND[9]; im = bg4(g, 'plum'); t0 = lw(18, 'bisa')
    htxt(im, 'Dibaca cucu nanti', 540, HY, 60, g, ts + 0.08)
    for i, (cx, c, nm) in enumerate(((180, 'hd/baim/head_smile', 'Baim'), (472, 'hd/santri/head_smile', 'Santri'),
                                     (764, 'hd/rino/head_smile', 'Rino'))):
        avatar(im, cx, 960, 104, g, ts + 0.25 + i * 0.3, c, nm)
    u = eio3(cl((g - t0) / 1.6)); q = eio3(cl((g - t0 + 0.4) / 0.4))
    scroll(im, 472 - 292 * q + 584 * u, 690 - 40 * abs(math.sin(u * 2 * math.pi)), int(460 - 180 * q), g, ts + 0.05,
           glow=True, ink=cl((g - ts - 0.3) / 1.2))
    return im

# ------------------------------------------------------------------ S10  L3 sun BETUL
BETUL_T = lt(19, 1) + 0.12
def S10(g):
    im = bg4(g, 'sun')
    betul(im, g, lw(19, 'BETUL'), BETUL_T)
    return im

# ------------------------------------------------------------------ S11  L4 split maroon: Arman + Pantang Larang chip + toast
TAP11 = lw(20, 'belum') + 0.25
def S11(g):
    ts = BND[11]; im = bg4(g, 'maroon'); tl = lw(21, 'Larangannya') - 0.15; tm = lw(22, 'Sambil')
    hswap(im, [(ts + 0.08, 'Pantang Larang', 58), (tl, 'Larangannya tetap ada!', 58), (tm, 'Isi yang sudah terbuka', 58)], 540, HY, g)
    if g < tl:              # the toast is part of this screenshot, above the first view: tap, then the camera goes up to it
        v = vk(g, [(ts + 0.2, (294, 300, 1.0)), (TAP11 - 0.3, (330, 400, 1.2)), (TAP11 + 0.1, (330, 400, 1.2)),
                   (TAP11 + 0.75, (294, 60, 1.1)), (tl, (294, 85, 1.45))])
        wide(im, g, ts - 0.2, sshot('tutur', v, [(TAP11 - 0.6, TAP11 + 0.05, [PANT]), (TAP11 + 0.7, tl - 0.3, [TOAST])], [(TAP11, PANT_TAP)], g), taps=[TAP11])
        say(im, 'Pantang Larang belum dibuka...', g, lw(20, 'Pantang'), lw(20, 'berarti') - 0.15, w=430)
        say(im, 'Bebas larangan dong, Ketua?', g, lw(20, 'berarti'), tl - 0.2, w=430)
    elif g < tm:
        sw = 5 * math.sin((g - tl) * 5)
        prop(im, 'sign', 472 + sw, 800, 430, g, tl, tm - 0.3)
        if tl + 0.3 <= g < tm - 0.3: 
            d = ImageDraw.Draw(im, 'RGBA'); X = 472 + sw; r = 66          # the 'not allowed' sign
            d.ellipse((X - r, 700 - r, X + r, 700 + r), outline=RED2, width=17); d.line((X - 42, 658, X + 42, 742), fill=RED2, width=17)
        ctag(im, 'halamannya yang belum', 472, 1080, g, lw(21, 'halamannya'), sz=40)
    else:
        ks = [(lw(22, 'menunggu'), lw(22, 'isi') - 0.05, [TAM]), (lw(22, 'isi') + 0.05, lw(22, 'sudah') - 0.1, [T_PER]), (lw(22, 'sudah'), BND[12] - 0.3, [T_IDI])]
        v = vk(g, [(tm + 0.2, (0, 200, 588)), (lw(22, 'menunggu') + 0.1, (0, 390, 440)), (BND[12], (20, 400, 400))])
        evcard(im, 'tutur', v, g, tm, x=102, y=550, w=740, h=540, hls=ks, tag='Sudah terbuka')
    return im

# ------------------------------------------------------------------ S12  KEPROK + CTA, loop back to the hook scroll
def hook_loop(im, g, t0):
    hook_draw(im, g, t0)
CTA = dict(screen=lambda: sshot('form', V_F2), confetti_t=lw(23, 'KEPROK'), title='Tulis petuah nenekmu',
           title_t=lw(24, 'Tulis') - 0.08, chip='Tutur Adat', chip_t=lw(24, 'Tutur') - 0.05,
           comment=(lw(25, 'Nenek'), lw(25, 'komentar'), 'Nenek atau kakek?', 'siapa paling rajin petuah?'),
           loop=dict(draw=hook_loop))
def S12(g):
    return keprok(g, BND[12], lw(23, 'KEPROK'))
SC4 = [S0, S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

TRANS = {1: 'match', 2: 'whip', 3: 'stack', 4: 'iris', 5: 'cut', 6: 'match', 7: 'whip', 8: 'stack',
         9: 'match', 10: 'sweep', 11: 'glitch', 12: 'cut'}
SFX = [
    [0.05, 'whoosh', -8], [0.30, 'pop', -6], [0.75, 'pop', -8], [1.20, 'pop', -8], [1.65, 'pop', -8],
    [lw(2, 'kepala'), 'boing', -4], [8.55, 'crowd_laugh', -4],
    [BND[1] + 0.05, 'whip', -6], [TAP1, 'tap', -4], [lw(4, 'adat'), 'pop', -6],
    [BND[2] + 0.05, 'whip', -6],
    [lw(5, 'catatan'), 'tick', -6], [lw(6, 'Serapah'), 'tick', -6], [lw(6, 'Pantan'), 'tick', -6],
    [lw(6, 'punji'), 'tick', -6], [lw(6, 'Syair'), 'tick', -6],
    [lw(7, 'Punji'), 'blip', -6], [lw(8, 'nenekmu'), 'pop', -6], [lw(8, 'tulis'), 'pop', -4],
    [BND[4] + 0.05, 'whoosh', -10],
    [lw(11, 'Tapi'), 'chime', -6], [lw(12, 'YAK'), 'chime', 0], [lw(12, 'YAK') + 0.15, 'crowd_ooh', 0],
    [TAP6, 'tap', -4], [lw(13, 'judul'), 'flutter', -8],
    [lw(13, 'kategori'), 'flutter', -8], [lw(13, 'isinya'), 'flutter', -8],
    [lw(15, 'Peribahasa'), 'pop', -6], [lw(15, 'idiom'), 'pop', -6], [lw(15, 'maknanya'), 'pop', -4],
    [lw(16, 'ditinjau') + 0.15, 'stamp', -2], [lw(16, 'tayang') + 0.05, 'stamp', -2],
    [lw(18, 'cucu'), 'sparkle', -4], [lw(18, 'cucu') + 0.3, 'pop', -6], [lw(18, 'cucu') + 0.75, 'pop', -6],
    [BETUL_T, 'crowd_betul', 0],
    [TAP11, 'tap', -4],
    [lw(21, 'tetap'), 'boing', -4],
    [lw(23, 'KEPROK'), 'claps', 0], [lw(23, 'KEPROK') + 0.2, 'crowd_cheer', 0],
    [CTA_T + 0.35, 'swell', 0], [DUR - 0.55, 'stamp', -4],
]
COVER = dict(title=['Petuah nenek cuma', 'tinggal di ingatan?'], chip='Tutur Adat', bg='sun',
             screen=lambda: sshot('tutur', V_TUT1), pose='gufron_point', t=0.55)

kit(globals(), 'scene_main')
