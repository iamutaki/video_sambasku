"""Social portrait layout: safe zones and focal points for TikTok, Instagram Reels and YouTube Shorts at once.

Canvas 1080x1920. Margins = the strictest of the three platforms (platform UI covers everything outside):
  top 270     (status bar, tabs, search; Reels ~269, Shorts 288 at its most conservative, TikTok ~220)
  bottom 1250 (username, caption, music, progress; Reels and Shorts 672 px, TikTok ~440)
  left 64     (Reels 65, Shorts 48, TikTok ~40)
  right 1016 above y 840; right 880 from y 840 down (like / comment / share button column)
Text, chips, labels, CTAs and key visuals stay inside. Backgrounds, maps, decorative motion and the presenter
(a garnish, not information) may sit in the covered areas.
Numbers are third-party estimates of each app's UI (they move); check the stills with `frames --guides`.
"""
W, H = 1080, 1920
SAFE_TOP, SAFE_BOTTOM, SAFE_LEFT, SAFE_RIGHT = 270, 1250, 64, 1016
BTN_TOP, BTN_RIGHT = 840, 880          # right-side button column: from y 840 down, keep x <= 880
CX = 540                               # centre line for centred text (fits 952 px above y 840, 680 px below)

# vertical rhythm inside the safe zone
TOP_ROW = 290                          # header chip (left) + small logo (right)
HEADER_H = 64
HEAD_Y = 380                           # headline top
CHIP_Y = 466                           # yellow chip under the headline
CONTENT_TOP, CONTENT_BOTTOM = 560, 1130 # main visual (phone, map focus, cards)
FOCUS = (540, 845)                     # ideal focal point: the eye lands here first; centre the key visual on it
CAPTION_Y = 1195                       # karaoke caption pill centre (captions pass): keep text out of 1145..1245
CAPTION_BAND = (1145, 1245)

# presenter: a garnish, parked at the very bottom (v5 size). Hair starts ~y 1256, just under the safe zone, so it
# never competes with content; platform UI may cover its face and that is fine.
PRES_K = 2.4
PRES_EYE = (540, 1500)
FOOT_XY = (SAFE_LEFT, 1066)            # map source footnote: bottom-left of the content zone

# cropped phone mockup: large phone whose lower part fades out behind the presenter; the screen is zoomed + cropped
PHONE_S = 0.95                         # phone scale (body 479 x 1010 px, about half the canvas width: smaller reads as a
                                       # small screen lost in the middle, Tuan after 10); only the top part shows
PHONE_TOP = 545                        # top edge of the phone body (tucks under the chip block)
PHONE_FADE = (1050, 1140)              # canvas rows where the phone fades out (above the caption band)

# screenshot scenes: the presenter shrinks into a circle (picture-in-picture) so the phone can be wider
PIP_C, PIP_R = (128, 1060), 60         # circle centre and radius: INSIDE the safe zone, bottom-left of the content zone just
                                       # above the caption band and left of the wide phone (x 200). Was (160, 1330) r 90 under
                                       # the caption band, where TikTok's caption text and floating like avatars covered it.
PHONE_S_WIDE = 1.35                    # phone scale while the presenter is a circle (body 680 px wide, x 200..880)
PHONE_FADE_WIDE = (1170, 1290)         # its lower part fades out here (captions may sit on top)

def right_limit(y):
    return BTN_RIGHT if y >= BTN_TOP else SAFE_RIGHT

def inside(box, band_ok=True):
    """box = (x0,y0,x1,y1). True if the whole box is in the safe zone (and out of the caption band unless band_ok)."""
    x0, y0, x1, y1 = box
    if x0 < SAFE_LEFT or y0 < SAFE_TOP or y1 > SAFE_BOTTOM: return False
    if x1 > right_limit(y1) or x1 > right_limit(y0): return False
    if not band_ok and y1 > CAPTION_BAND[0] and y0 < CAPTION_BAND[1]: return False
    return True

# ---- audit: text helpers call note(); render_video reports boxes that leave the safe zone
LOG = []
def note(kind, txt, box, g):
    if box[2] - box[0] > 2 and box[3] - box[1] > 2:
        LOG.append((kind, txt, tuple(int(v) for v in box), g))

def audit(clear=True):
    bad = [(k, t, b, g) for (k, t, b, g) in LOG if not inside(b)]
    band = [(k, t, b, g) for (k, t, b, g) in LOG if inside(b) and not inside(b, band_ok=False)]
    if clear: LOG.clear()
    return bad, band

def guides(im):
    """draw the safe zone, button column, caption band and focal point on a still (for checking only)"""
    from PIL import ImageDraw
    d = ImageDraw.Draw(im, 'RGBA')
    red = (255, 60, 60, 70)
    d.rectangle((0, 0, W, SAFE_TOP), fill=red); d.rectangle((0, SAFE_BOTTOM, W, H), fill=red)
    d.rectangle((0, SAFE_TOP, SAFE_LEFT, SAFE_BOTTOM), fill=red)
    d.rectangle((SAFE_RIGHT, SAFE_TOP, W, BTN_TOP), fill=red); d.rectangle((BTN_RIGHT, BTN_TOP, W, SAFE_BOTTOM), fill=red)
    d.rectangle((SAFE_LEFT, CAPTION_BAND[0], BTN_RIGHT, CAPTION_BAND[1]), outline=(80, 200, 255, 200), width=3)
    fx, fy = FOCUS
    d.ellipse((fx - 16, fy - 16, fx + 16, fy + 16), outline=(80, 255, 120, 230), width=4)
    d.line((fx - 34, fy, fx + 34, fy), fill=(80, 255, 120, 230), width=3); d.line((fx, fy - 34, fx, fy + 34), fill=(80, 255, 120, 230), width=3)
    return im
