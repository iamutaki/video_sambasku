"""App screens of episode 36 -> input/mock_*.png (1080 wide), labelled "Ilustrasi" in the video. Base = the blurred profile
screenshot of episode 20 (input/profile_public.jpg there); three things are redrawn because the app changed or that shot was
the owner's own view: the title of level 11 (Tetua became Ahli in v1.3.5), the gear icon, and the Laporkan / Ikuti row.
Texts come from the ARB file, letters are Inter like the app. Run from videos/36_follow_warga/ with SAMBASKU_INPUT set:  python work/scripts/mocks.py"""
import json, os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
_d = os.path.dirname(os.path.abspath(__file__)); HERE = _d
while not os.path.isdir(os.path.join(_d, 'engine')): _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from PIL import ImageFont
import mockui
from mockui import Mock, S, TYPE, DARK

ARB = json.load(open(os.path.join(_d, '..', 'mobile/lib/l10n/app_id.arb'), encoding='utf-8'))
SHOT = Image.open(os.path.join(_d, 'videos/20_level_gelar/input/profile_public.jpg')).convert('RGB')      # already blurred
K = 1080 / SHOT.width; BASE = SHOT.resize((1080, round(SHOT.height * K)), Image.LANCZOS); BG = BASE.getpixel((540, 40))
CUT = round(668 * K); ROW = 138               # px: the button row goes in under the bio, everything below moves down
OUT = os.path.join(HERE, '..', '..', 'input') + '/'
INTER = os.path.join(_d, '..', 'mobile/assets/fonts/Inter/Inter-%s.ttf')
def font(sz, wt='Bold'): return ImageFont.truetype(INTER % {'Medium': 'SemiBold'}.get(wt, wt), sz)
mockui.font = font


def patch(im, box, thr=150):
    """remove light text inside box (the glass band has a gradient behind it)"""
    a = np.asarray(im.crop(box)).copy(); m = (a.min(2) > thr).astype(np.uint8); m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    im.paste(Image.fromarray(cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA)), box[:2])


def profile(following):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    d.rectangle((940, 170, 1070, 280), fill=BG)                                                   # gear: only on your own profile
    b = tuple(round(v * K) for v in (90, 397, 140, 416)); patch(im, b); d = ImageDraw.Draw(im)
    d.text((b[0] + 4, round(407 * K)), ARB['levelingTitleTetua'], font=font(34, 'Medium'), fill=(255, 255, 255), anchor='lm')
    if following:                                                                                 # one follower more
        d.rectangle(tuple(round(v * K) for v in (160, 537, 176, 557)), fill=BG); d.text((round(162.5 * K), round(547 * K)), '2', font=font(39), fill=(250, 250, 250), anchor='lm')
    x0, x1 = round(292.5 * K), round(306 * K); y = 854 * K                                                # the blur bar cut the n of "usulan"
    d.rectangle((x0, round(841 * K), x1, round(866 * K)), fill=BG); d.text((x0 + 1, round(861.4 * K)), 'n', font=font(39, 'Regular'), fill=(245, 245, 245), anchor='ls')
    o = Image.new('RGB', (1080, im.height + ROW), BG); o.paste(im.crop((0, 0, 1080, CUT)), (0, 0)); o.paste(im.crop((0, CUT, 1080, im.height)), (0, CUT + ROW))
    m = Mock(); m.button(0, ARB['contentReportAction'], 'outline', 12, 165, 40, 'flag')
    m.button(0, ARB['profileFollowingAction' if following else 'profileFollowAction'], 'outline' if following else 'primary', 183, 165, 40,
             'usercheck' if following else 'userplus')
    o.paste(m.im.convert('RGB').crop((0, 0, 1080, 122)), (0, CUT + 8)); return o


def feed():
    """Bekesah with one post by the same (blurred) neighbour; the words say it is an example"""
    m = Mock(); m.status(); y = m.header(ARB['bekesahTitle'], actions=('pen',)); d = m.d
    m.runs(56 + 96, y + 18, '', TYPE['md']); m.runs(348, y + 18, 'baru saja', TYPE['xs'], DARK['muted_fg'], anchor='r')
    b = m.wrap(56, y + 31, 'Contoh tulisan. Di sini cerita warga yang kamu ikuti akan muncul.', 290, TYPE['sm']); x = 56
    for k in ('chat', 'heart', 'repeat'): m.icon(k, x + 7, b + 15, 14, DARK['muted_fg']); x += 18 + m.runs(x + 18, b + 15, '0', TYPE['xs'], DARK['muted_fg']) + 12
    for k, top in enumerate((236, 328)):                                                          # other posts, not readable on purpose
        d.ellipse((12 * S, top * S, 48 * S, (top + 36) * S), fill=DARK['muted'])
        for w, dy in ((96, 6), (270, 30), (190, 48)): d.rounded_rectangle((56 * S, (top + dy) * S, (56 + w) * S, (top + dy + 11) * S), 16, fill=DARK['muted'])
    im = m.im.convert('RGB'); av = BASE.crop(tuple(round(v * K) for v in (24, 470, 143, 602))).resize((118, 131), Image.LANCZOS); im.paste(av, (30, (y + 2) * S))
    nm = BASE.crop(tuple(round(v * K) for v in (160, 473, 324, 500))).resize((260, 42), Image.LANCZOS); im.paste(nm, (56 * S, (y + 11) * S)); return im


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k, im in (('warga', profile(False)), ('warga_diikuti', profile(True)), ('bekesah', feed())): im.save(OUT + 'mock_%s.png' % k); print(k, im.size)
