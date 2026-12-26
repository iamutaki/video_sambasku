"""Redraws the app screens of episode 27 into input/mock_*.png (no recording exists yet). Text comes from the
app's ARB file, the layout from the widget code listed in narasi.md "Fakta dan sumbernya". The event names and
posters are invented examples, the scenes label them "Ilustrasi". Run from videos/27_acara/:
  python work/scripts/mocks.py"""
import json, os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
import config as C
from PIL import Image, ImageDraw
from mockui import Mock, S, TYPE, DARK, _f, font

ARB = json.load(open(os.path.join(_d, '..', 'mobile/lib/l10n/app_id.arb'), encoding='utf-8'))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'input') + '/'
MUTED = DARK['muted_fg']; FG = DARK['fg']; CARD = DARK['card']
DATE = '25 - 26 Des 2026'


def fit1(m, x, y, txt, dp, col, wt='Regular', maxw=None):
    """one line, clipped to maxw dp like the app's maxLines: 1"""
    maxw = maxw or (m.w / S - x - 12)
    f = _f(dp, wt)
    while txt and f.getlength(txt) > maxw * S:
        txt = txt[:-1]
    m.runs(x, y, txt, dp, col, wt)


def chip(m, x, y, label, active=False, h=28):
    """category/status pill; returns the dp x after it"""
    f = _f(TYPE['xs'], 'Medium'); w = f.getlength(label) / S + 22
    m.d.rounded_rectangle((x * S, y * S, (x + w) * S, (y + h) * S), radius=h / 2 * S,
                          fill=DARK['primary'] if active else DARK['secondary'],
                          outline=None if active else (64, 64, 64), width=S)
    m.runs(x + w / 2, y + h / 2, label, TYPE['xs'], DARK['primary_fg'] if active else FG, 'Medium', 'c')
    return x + w + 8


def plus(m, cx, cy, sz=20, col=FG):
    u = sz * S / 2; X, Y = cx * S, cy * S; lw = max(3, int(sz * S / 11))
    m.d.line((X - u * .55, Y, X + u * .55, Y), fill=col, width=lw)
    m.d.line((X, Y - u * .55, X, Y + u * .55), fill=col, width=lw)


def cal_icon(m, cx, cy, sz=20, col=FG):
    d = m.d; u = sz * S / 2; X, Y = cx * S, cy * S; lw = max(3, int(sz * S / 12))
    d.rounded_rectangle((X - u, Y - u * .75, X + u, Y + u * .85), radius=int(u * .25), outline=col, width=lw)
    for a in (-.45, .45): d.line((X + a * u, Y - u * .95, X + a * u, Y - u * .55), fill=col, width=lw)
    d.line((X - u * .7, Y - u * .15, X + u * .7, Y - u * .15), fill=col, width=lw)


def cam_icon(m, cx, cy, sz=20, col=FG):
    d = m.d; u = sz * S / 2; X, Y = cx * S, cy * S; lw = max(3, int(sz * S / 12))
    d.rounded_rectangle((X - u, Y - u * .55, X + u, Y + u * .65), radius=int(u * .3), outline=col, width=lw)
    d.ellipse((X - u * .38, Y - u * .38, X + u * .38, Y + u * .38), outline=col, width=lw)
    d.ellipse((X + u * .6, Y - u * .55, X + u * .85, Y - u * .3), fill=col)


def search_field(m, y, x=16, w=None, h=44):
    w = w or m.w / S - 2 * x
    m.d.rounded_rectangle((x * S, y * S, (x + w) * S, (y + h) * S), radius=8 * S,
                          fill=DARK['bg'], outline=(60, 60, 60), width=S)
    m.icon('search', x + 18, y + h / 2, 16, MUTED)
    m.runs(x + 36, y + h / 2, ARB['eventListSearchHint'], TYPE['sm'], MUTED)
    return y + h


def month_calendar(m, y, sel=25, dots=(10, 25, 26, 31)):
    """FGridCalendar, Desember 2026 (1 Des = Selasa); dots mark event days, sel is circled"""
    m.runs(12, y + 14, 'Desember 2026', TYPE['md'], FG, 'Medium'); m.icon('chev', 330, y + 14, 16, MUTED)
    y += 32
    for i, wd in enumerate(('Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab', 'Min')):
        m.runs(12 + i * 48 + 24, y + 12, wd, TYPE['xs'], MUTED, anchor='c')
    y += 28
    first = 1  # 1 Des 2026 falls on Selasa: index 1 (Sen-based week)
    for r in range(5):
        for c in range(7):
            k = r * 7 + c - first + 1
            if k < 1 or k > 31: continue
            cx, cy = 12 + c * 48 + 24, y + r * 44 + 22
            if k == sel:
                m.d.ellipse(((cx - 16) * S, (cy - 16) * S, (cx + 16) * S, (cy + 16) * S), fill=DARK['primary'])
                m.runs(cx, cy, str(k), TYPE['xs'], DARK['primary_fg'], 'Medium', 'c')
            else:
                m.runs(cx, cy, str(k), TYPE['xs'], FG, anchor='c')
                if k in dots: m.d.ellipse(((cx - 2.5) * S, (cy + 11) * S, (cx + 2.5) * S, (cy + 16) * S), fill=DARK['primary'])
    return y + 5 * 44


def grid_card(m, x, y, w, img, pill, title):
    """_EventGridTile: square poster, schedule pill bottom-left, 2-line title"""
    side = int(w * S)
    k = img.resize((side, side), Image.LANCZOS)
    msk = Image.new('L', k.size, 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, side - 1, side - 1), radius=10 * S, fill=255)
    m.im.paste(k, (int(x * S), int(y * S)), msk)
    f = _f(TYPE['xs'])
    pw = f.getlength(pill) / S + 12
    m.d.rounded_rectangle((x * S + 4 * S, (y + w - 24) * S, (x + pw) * S, (y + w - 6) * S), radius=9 * S,
                          fill=(10, 10, 10, 224))
    m.runs(x + 10, y + w - 15, pill, TYPE['xs'], FG)
    m.wrap(x, y + w + 8, title, w, TYPE['sm'], FG, 'Medium', lh=1.25)
    return y + w + 40


def explore_page():
    """explore_category_page.dart: the category tiles, Acara among them"""
    m = Mock(); m.status(); m.header(ARB['exploreCategoryFallbackTitle'], back=False)
    tiles = [('Wilayah', 'pin'), ('Wisata', 'eye'), ('Kuliner', 'heart'), ('Acara', 'flag'),
             ('Pantun', 'chat'), ('Permainan', 'book'), ('Komunitas', 'userplus'), ('Ensiklopedia', 'book')]
    y = 112
    for i, (name, ic) in enumerate(tiles):
        x = 12 + (i % 2) * 173; ty = y + (i // 2) * 160
        m.d.rounded_rectangle((x * S, ty * S, (x + 163) * S, (ty + 150) * S), radius=12 * S, fill=DARK['secondary'])
        m.d.ellipse(((x + 12) * S, (ty + 12) * S, (x + 44) * S, (ty + 44) * S), fill=CARD)
        m.icon(ic, x + 28, ty + 28, 16, FG)
        m.runs(x + 12, ty + 62, ARB['exploreCategory' + name], TYPE['sm'], FG, 'Medium')
        fit1(m, x + 12, ty + 84, ARB['exploreCategory' + name + 'Subtitle'], TYPE['xs'], MUTED, maxw=140)
    return m


def list_head(m, calendar=False):
    """event_list_page.dart: header with its two actions, subtitle, search, category chips"""
    m.status(); y = m.header(ARB['eventListTitle'])
    m.icon('list', 334, 72, 20); plus(m, 310, 72)
    m.runs(12, y + 12, ARB['eventListSubtitle'], TYPE['sm'], MUTED)
    y = search_field(m, y + 26)
    x = 12
    for cat, act in ((ARB['eventListAll'], True), ('Budaya', False), ('Keagamaan', False), ('Sosial', False)):
        x = chip(m, x, y + 10, cat, act)
    y += 44
    m.row(y, ARB['eventCalendarHide' if calendar else 'eventCalendarShow'], h=48)
    return y + 48


def list_page(pcards):
    m = Mock(); y = list_head(m, calendar=True)
    y = month_calendar(m, y)
    for i, (img, pill, title) in enumerate(pcards[:2]):
        grid_card(m, 12 + i * 173, y + 8, 163, img, pill, title)
    return m


def acara_page():
    m = Mock(); y = list_head(m)
    for i, (img, pill, title) in enumerate(CARDS):
        grid_card(m, 12 + i % 2 * 173, y + 8 + (i // 2) * 215, 163, img, pill, title)
    return m


def day_page():
    """event_day_sheet.dart over the calendar: tap a dated day"""
    m = list_page(CARDS)
    m.dim()
    m.d.rounded_rectangle((0, 470 * S, m.w, m.h + 40 * S), radius=16 * S, fill=DARK['bg'])
    m.d.rounded_rectangle((160 * S, 482 * S, 200 * S, 488 * S), radius=3 * S, fill=(80, 80, 80))
    m.runs(180, 516, ARB['eventDaySheetTitle'].replace('{date}', '25 Des 2026'), TYPE['md'], FG, 'Bold', 'c')
    k = POSTERS['festival'].resize((56 * S, 56 * S), Image.LANCZOS)
    msk = Image.new('L', k.size, 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, k.width - 1, k.height - 1), radius=8 * S, fill=255)
    m.im.paste(k, (int(16 * S), int(544 * S)), msk)
    m.runs(84, 566, CARDS[0][2], TYPE['sm'], FG, 'Medium')
    m.runs(84, 588, DATE, TYPE['xs'], MUTED)
    chip(m, 84, 600, ARB['eventChipUpcoming'])
    return m


def detail_page(after_going=False):
    """event_detail_page.dart: poster hero, facts, the going tile and its count"""
    m = Mock(); m.status()
    src = POSTERS['festival'].convert('RGB').resize((m.w, 588), Image.LANCZOS).crop((0, 100, m.w, 688))
    m.im.paste(src, (0, int(44 * S)))
    m.icon('back', 26, 74, 22)
    f = _f(TYPE['xs'], 'Medium')
    pw = f.getlength('1/2') / S + 14
    m.d.rounded_rectangle(((m.w / S - pw - 12) * S, 226 * S, (m.w / S - 12) * S, 252 * S), radius=13 * S, fill=(10, 10, 10, 224))
    m.runs(m.w / S - 12 - pw / 2, 239, '1/2', TYPE['xs'], FG, 'Medium', 'c')
    m.runs(16, 268, CARDS[0][2], TYPE['xl'], FG, 'Bold')
    chip(m, 16, 298, ARB['eventChipUpcoming'])
    cal_icon(m, 300, 312, 18, MUTED)
    m.runs(16, 312, DATE, TYPE['sm'], FG)
    y = 338
    for label, value in ((ARB['eventDetailAddressLabel'], 'Lapangan Kampung Satria'),
                         (ARB['eventDetailOrganizerLabel'], 'Sanggar Budaya Tanjung'),
                         (ARB['eventDetailOfficialSource'], 'Link resmi panitia')):
        y = m.row(y, label, value, h=56)
    m.button(y + 8, ARB['eventGoingCancelPlan' if after_going else 'eventGoingActionPlan'],
             'primary' if after_going else 'outline', 12, 336, 48)
    if not after_going: cal_icon(m, 48, y + 32, 18, FG)
    else: m.icon('usercheck', 48, y + 32, 18, DARK['primary_fg'])
    m.runs(16, y + 72, ARB['eventGoingCountPlan'].replace('{count}', '3' if after_going else '2'), TYPE['sm'], MUTED)
    m.row(y + 102, ARB['eventDetailRelatedPlaces'], 'Pantai Tanjung Batu', h=56)
    return m


def komentar_page():
    """the scrolled detail: Foto section (event_photos_page.dart look) then Komentar"""
    m = Mock(); m.status(); y = m.header(ARB['eventDetailTitle'])
    m.runs(12, y + 12, ARB['eventPhotoSection'], TYPE['md'], FG, 'Bold')
    m.button(y + 36, ARB['eventPhotosAddTitle'], 'outline', 12, 190, 36)
    cam_icon(m, 34, y + 54, 15, FG)
    y += 84
    for i, key in enumerate(('festival', 'kerja')):
        k = POSTERS[key].resize((163 * S, 163 * S), Image.LANCZOS)
        msk = Image.new('L', k.size, 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, k.width - 1, k.height - 1), radius=10 * S, fill=255)
        m.im.paste(k, (int((12 + i * 173) * S), int(y * S)), msk)
    y += 175
    m.runs(12, y, ARB['eventAllPhotos'], TYPE['sm'], DARK['primary'])
    m.runs(12, y + 30, ARB['eventCommentsTitle'], TYPE['md'], FG, 'Bold')
    m.runs(12, y + 58, ARB['eventCommentsEmpty'], TYPE['sm'], MUTED)
    m.d.rounded_rectangle((12 * S, (y + 78) * S, (m.w - 12 * S) * S, (y + 122) * S), radius=8 * S,
                          fill=DARK['bg'], outline=(60, 60, 60), width=S)
    m.runs(24, y + 100, ARB['eventCommentHint'], TYPE['sm'], MUTED)
    return m


def form_page():
    """event_contribute_page.dart: intro, the three required fields, the rest optional"""
    m = Mock(); m.status(); y = m.header(ARB['eventContributeTitle'])
    y = m.wrap(16, y + 8, ARB['eventFormIntro'], 328, TYPE['sm'], MUTED)
    y = m.field(y + 8, value=CARDS[0][2], label=ARB['eventFormNameLabel'], focus=True)
    y = m.field(y + 8, value='Budaya', label=ARB['eventCategoryLabel'])
    y = m.field(y + 8, value='25 Des 2026', label=ARB['eventFormStartDateLabel'])
    y = m.field(y + 8, label=ARB['eventFormDescLabel'], hint=ARB['eventFormDescHint'])
    y = m.field(y + 8, label=ARB['eventFormPosterLabel'], h=56)
    k = POSTERS['festival'].resize((48 * S, 48 * S), Image.LANCZOS)
    msk = Image.new('L', k.size, 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, k.width - 1, k.height - 1), radius=6 * S, fill=255)
    m.im.paste(k, (int(28 * S), int((y - 48) * S)), msk)
    fit1(m, 88, y - 24, ARB['eventFormPosterHint'], TYPE['xs'], MUTED, maxw=250)
    y = m.field(y + 8, label=ARB['eventFormSourceLinkLabel'], hint=ARB['eventFormSourceLinkHint'])
    m.button(y + 16, ARB['eventSubmitCta'], 'primary', 12, 336, 44)
    return m


def sent_page():
    """dialog after eventProposalSent"""
    m = form_page(); m.dim()
    m.d.rounded_rectangle((0, 430 * S, m.w, m.h + 40 * S), radius=16 * S, fill=DARK['bg'])
    m.d.ellipse(((180 - 30) * S, 460 * S, (180 + 30) * S, 520 * S), outline=DARK['primary'], width=3 * S)
    m.icon('usercheck', 180, 490, 26, DARK['primary'])
    m.runs(180, 548, ARB['eventProposalSent'], TYPE['lg'], FG, 'Bold', 'c')
    m.wrap(30, 578, ARB['eventProposalSentBody'], 300, TYPE['sm'], MUTED, anchor='c')
    m.button(650, ARB['eventProposalBack'], 'primary', 100, 160, 44)
    return m


def proposals_page(approved=False):
    """event_proposals_page.dart: one card per usulan with its status"""
    m = Mock(); m.status(); y = m.header(ARB['eventProposalsTitle'])
    rows = ((('festival', CARDS[0][2], DATE, ARB['eventProposalStatusApproved' if approved else 'eventProposalStatusPending'])),
            ('taklim', CARDS[2][2], '20 Des 2026', ARB['eventProposalStatusApproved']))
    for i, (key, title, date, status) in enumerate(rows):
        cy = y + 12 + i * 104
        m.d.rounded_rectangle((12 * S, cy * S, 348 * S, (cy + 92) * S), radius=12 * S, fill=CARD)
        k = POSTERS[key].resize((68 * S, 68 * S), Image.LANCZOS)
        msk = Image.new('L', k.size, 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, k.width - 1, k.height - 1), radius=8 * S, fill=255)
        m.im.paste(k, (int(26 * S), int((cy + 12) * S)), msk)
        m.runs(110, cy + 24, title, TYPE['md'], FG, 'Medium')
        m.runs(110, cy + 46, date, TYPE['xs'], MUTED)
        chip(m, 110, cy + 60, status)
    return m


def _poster(mode, top, bot, accent, lines, date):
    im = Image.new('RGB', (480, 480), top)
    d = ImageDraw.Draw(im)
    for y in range(480):
        u = y / 479
        d.line((0, y, 480, y), fill=tuple(int(top[k] * (1 - u) + bot[k] * u) for k in range(3)))
    if mode == 'festival':
        for a in (-1, 1):
            d.polygon([(240 + a * 60, 66), (240 + a * 150, 86), (240 + a * 60, 106)], fill=accent)
        d.ellipse((192, 58, 288, 154), outline=accent, width=6)
        d.ellipse((150, 60, 330, 152), outline=accent, width=2)
    elif mode == 'kerja':
        d.polygon([(240, 88), (150, 152), (330, 152)], fill=accent)
        d.rectangle((164, 152, 316, 240), outline=accent, width=8)
        d.rectangle((224, 190, 256, 240), fill=accent)
        d.ellipse((60, 320, 130, 390), outline=accent, width=8)
        d.ellipse((350, 320, 420, 390), outline=accent, width=8)
    else:
        d.arc((160, 70, 320, 230), 180, 360, fill=accent, width=10)
        d.line((160, 150, 320, 150), fill=accent, width=10)
        d.ellipse((240, 96, 268, 124), fill=accent)
    y = 230 if mode != 'kerja' else 280
    yy = y
    for txt, sz in lines:
        d.text((240, yy), txt, font=font(sz, 'Bold'), fill=(255, 255, 255), anchor='ma')
        yy += sz + 14
    d.text((240, 430), date, font=font(34, 'Bold'), fill=accent, anchor='ma')
    return im


POSTERS = {
    'festival': _poster('festival', (86, 36, 92), (22, 14, 60), (255, 206, 40),
                        [('FESTIVAL', 92), ('BUDAYA SAMBAS', 40)], DATE),
    'kerja': _poster('kerja', (16, 64, 48), (8, 28, 24), (255, 206, 40),
                     [('KERJA BAKTI', 58), ('KAMPUNG', 40)], '10 Jan 2027'),
    'taklim': _poster('taklim', (16, 60, 72), (8, 24, 32), (255, 206, 40),
                      [('MAJLIS TAKLIM', 52)], '20 Des 2026'),
}
CARDS = [(POSTERS['festival'], '25 - 26 Des', 'Festival Budaya Sambas'),
         (POSTERS['taklim'], '20 Des', 'Majlis Taklim'),
         (POSTERS['kerja'], '10 Jan', 'Kerja Bakti Kampung')]

if __name__ == '__main__':
    pages = {'eksplorasi': explore_page(), 'acara': acara_page(), 'kalender': list_page(CARDS), 'hari': day_page(),
             'detail': detail_page(False), 'detail_hadir': detail_page(True), 'komentar': komentar_page(),
             'form': form_page(), 'terkirim': sent_page(), 'usulan': proposals_page(False), 'usulan_ok': proposals_page(True)}
    for k, p in pages.items(): print(p.save(OUT + 'mock_%s.png' % k))
    for k, p in POSTERS.items(): print(p.save(OUT + 'poster_%s.png' % k))
