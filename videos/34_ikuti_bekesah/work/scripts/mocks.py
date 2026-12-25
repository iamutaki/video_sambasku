"""Redraws the app screens of episode 34 into input/mock_*.png (no recording exists). Text comes from the app's ARB file,
the layout from the widget code listed in narasi.md "Fakta dan sumbernya". The stories and counts are invented examples,
the scenes label them "Ilustrasi". Run from videos/34_ikuti_bekesah/ with SAMBASKU_INPUT pointing at any narration:
  python work/scripts/mocks.py"""
import json, os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')): _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
import config as C
from PIL import Image, ImageDraw
from mockui import Mock, S, TYPE, DARK

ARB = json.load(open(os.path.join(_d, '..', 'mobile/lib/l10n/app_id.arb'), encoding='utf-8'))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'input') + '/'
MUTED = DARK['muted_fg']; LINK = (229, 229, 229)
head = lambda c: Image.open(C.ASSETS + ('hd/head_smile.png' if c == 'ibnul' else 'hd/%s/head_smile.png' % c)).convert('RGBA')


def feed_page(posts):
    """bekesah_feed_page.dart: header with the pen, then one BekesahCardTile per post (or the muted empty text)"""
    m = Mock(); m.status(); y = m.header(ARB['bekesahTitle'], actions=('pen',))
    if not posts: m.wrap(180, y + 32, ARB['bekesahEmptyFollowing'], 300, TYPE['sm'], MUTED, anchor='c')
    for who, name, when, text, counts in posts:
        m.avatar(12 + 18, y + 8 + 18, 18, head(who)); m.runs(56, y + 18, name, TYPE['md'], None, 'Bold')
        m.runs(348, y + 18, when, TYPE['xs'], MUTED, anchor='r')
        b = m.wrap(56, y + 31, text, 290, TYPE['sm']); x = 56
        for k, n in zip(('chat', 'heart', 'repeat'), counts):
            m.icon(k, x + 7, b + 15, 14, MUTED); x += 18 + m.runs(x + 18, b + 15, str(n), TYPE['xs'], MUTED) + 12
        y = b + 34
    return m


def profile_page(following):
    """public_profile_page.dart of someone else: the bell appears once you follow, Laporkan and Ikuti under the bio"""
    m = Mock(); m.status(); cy = 72; m.icon('back', 26, cy, 22)
    if following: m.icon('bell', 332, cy, 22)
    y = 100; m.d.rounded_rectangle((12 * S, y * S, 348 * S, (y + 96) * S), radius=16 * S, fill=(38, 98, 122))
    for i, c in enumerate(((52, 124, 148), (30, 80, 104), (70, 148, 160))): m.d.ellipse(((40 + 110 * i) * S, (y + 14) * S, (120 + 110 * i) * S, (y + 94) * S), fill=c)
    y += 96 + 10; m.avatar(12 + 34, y + 34, 34, head('ibnul')); m.runs(92, y + 16, 'Ibnul', TYPE['xl'], None, 'Bold')
    x = 92 + m.runs(92, y + 44, '13' if following else '12', TYPE['sm'], None, 'Bold') + 4
    x += m.runs(x, y + 44, ARB['profileFollowersLabel'], TYPE['sm'], MUTED) + 6; m.runs(x, y + 44, '·', TYPE['sm'], MUTED); x += 8
    x += m.runs(x, y + 44, '4', TYPE['sm'], None, 'Bold') + 4; m.runs(x, y + 44, ARB['profileFollowingLabel'], TYPE['sm'], MUTED)
    y += 80; m.button(y, ARB['contentReportAction'], 'outline', 12, 165, 40, 'flag')
    m.button(y, ARB['profileFollowingAction' if following else 'profileFollowAction'], 'outline' if following else 'primary', 183, 165, 40,
             'usercheck' if following else 'userplus')
    y += 56; m.runs(12, y + 12, 'Aktivitas terbaru', TYPE['md'], None, 'Bold'); y += 34
    m.avatar(12 + 18, y + 22, 18, head('ibnul')); m.runs(56, y + 14, 'Ibnul', TYPE['md'], None, 'Bold'); m.runs(56, y + 36, 'Bekesah', TYPE['xs'], MUTED)
    return m


def drawer(on):
    """profile_follow_notify_drawer.dart: a side drawer from the right with one tile and its switch"""
    m = profile_page(True); m.dim(); x = 48; d = m.d; d.rectangle((x * S, 0, m.w, m.h), fill=DARK['bg'])
    m.runs((x + 360) / 2, 80, ARB['profileFollowNotifyTitle'], TYPE['lg'], None, 'Bold', 'c'); m.icon('x', 336, 80, 20)
    d.rounded_rectangle(((x + 12) * S, 116 * S, 348 * S, 184 * S), radius=8 * S, fill=DARK['bg'], outline=(64, 64, 64), width=S)
    m.runs(x + 26, 138, ARB['profileFollowNotifyTitle'], TYPE['sm'], None, 'Medium'); m.runs(x + 26, 162, ARB['profileFollowNotifySubtitle'], TYPE['xs'], MUTED)
    m.switch(290, 150, on); return m


def compose(text):
    """bekesah_compose_page.dart: the full-screen editor, its hint or the typed text, the Kirim button at the bottom"""
    m = Mock(); m.status(); y = m.header(ARB['bekesahComposeTitle'], actions=('eye',))
    m.wrap(16, y + 8, text or ARB['bekesahComposeHint'], 328, TYPE['sm'], None if text else MUTED)
    m.icon('pin', 336, 250, 18); m.d.line((0, 232 * S, m.w, 232 * S), fill=(48, 48, 48), width=S)
    m.button(272, ARB['bekesahComposeCta'], 'primary', 12, 336, 44); return m


# The profile's own story: the joke of the episode. Everything here is made up.
IBNUL = [('ibnul', 'Ibnul', '2 jam', 'Tadi ke pasar. Kok ada yang ngikutin dari rumah, ya? #pasar', (3, 8, 1)),
         ('ibnul', 'Ibnul', '1 hari', 'Hujan dari subuh. Kopi jadi dua gelas.', (1, 5, 0)),
         ('ibnul', 'Ibnul', '2 hari', 'Sore ini main bola lagi di lapangan belakang.', (2, 6, 0))]
ARMAN = [('arman', 'Arman', 'baru saja', 'Betisku pegal, tapi dapat teman baru. #pasar', (0, 0, 0))]

if __name__ == '__main__':
    pages = {'kosong': feed_page([]), 'isi': feed_page(IBNUL), 'teman': feed_page(ARMAN), 'profil': profile_page(False), 'mengikuti': profile_page(True),
             'notif_mati': drawer(False), 'notif_nyala': drawer(True), 'tulis': compose(''), 'tulis_isi': compose(ARMAN[0][3])}
    for k, m in pages.items(): print(m.save(OUT + 'mock_%s.png' % k))
