import pathlib
# -*- coding: utf-8 -*-
"""Bespoke geometric artwork per page: one motif, one style, site palette.
Primitives are data, rendered twice: inline SVG (theme-aware via CSS vars)
and a 1200x630 PNG for og:image."""
import math

W, H = 1200, 400

# ---------- primitive constructors ----------
def R(x, y, w, h, role, r=0, fill=True, op=None):
    return dict(t='r', x=x, y=y, w=w, h=h, role=role, r=r, fill=fill, op=op)
def C(cx, cy, rr, role, fill=False, sw=3, op=None):
    return dict(t='c', cx=cx, cy=cy, r=rr, role=role, fill=fill, sw=sw, op=op)
def L(x1, y1, x2, y2, role, sw=3, op=None, dash=None):
    return dict(t='l', x1=x1, y1=y1, x2=x2, y2=y2, role=role, sw=sw, op=op, dash=dash)
def P(pts, role, fill=False, sw=3, op=None, close=True):
    return dict(t='p', pts=pts, role=role, fill=fill, sw=sw, op=op, close=close)

ROLE = {'a': ('var(--a)', '#2f5bd8'), 'i': ('var(--ink)', '#17233b'),
        'm': ('var(--muted)', '#566377'), 'l': ('var(--line)', '#dbe3f1'),
        'c': ('var(--card2)', '#eaf0fb')}

def _paint(role, fill, op):
    v, hexv = ROLE[role]
    if fill:
        return v, hexv, (0.14 if op is None else op)
    return None, None, None

# ---------- shared furniture ----------
def frame():
    out = [R(40, 30, W - 80, H - 60, 'l', r=18, fill=False)]
    # faint dot grid
    for gx in range(90, 1140, 60):
        for gy in range(80, 340, 60):
            out.append(dict(t='dot', cx=gx, cy=gy, r=1.6, role='l', op=0.55))
    return out

def cap(x, y, w, role='a', h=8, r=4, op=0.85):
    """small accent bar used as a 'caption' rule under things"""
    return R(x, y, w, h, role, r=r, op=op)

# ---------- motifs ----------
def m_home():
    o = [R(430, 110, 340, 180, 'c', r=16), R(430, 110, 340, 12, 'a', r=6, op=0.9)]
    o += [R(460, 150, 150, 10, 'm', r=5), R(460, 176, 230, 10, 'l', r=5),
          R(460, 202, 200, 10, 'l', r=5), R(460, 246, 96, 28, 'a', r=14, op=0.9)]
    o += [R(800, 150, 90, 90, 'c', r=12), R(910, 150, 90, 90, 'c', r=12), R(800, 258, 200, 32, 'c', r=10)]
    o += [L(120, 300, 220, 300, 'l'), L(120, 300, 120, 190, 'l'),
          P([(120, 190), (300, 190), (300, 140)], 'a', fill=False, sw=4),
          P([(120, 240), (380, 240), (380, 120)], 'a', fill=False, sw=4),
          P([(120, 290), (450, 290), (450, 100)], 'a', fill=False, sw=4),
          C(450, 100, 9, 'a', fill=True, op=1.0)]
    return o

def m_about():
    o = [C(250, 200, 96, 'c', fill=True, op=1.0), C(250, 200, 96, 'a', fill=False, sw=3),
         C(250, 178, 34, 'a', fill=True, op=0.85),
         P([(196, 262), (304, 262), (280, 300), (220, 300)], 'a', fill=True, op=0.35)]
    for i, y in enumerate((150, 190, 230, 270)):
        o.append(R(420, y, 420 if i % 2 == 0 else 330, 12, 'm' if i % 2 == 0 else 'l', r=6))
    o += [R(420, 320, 240, 10, 'a', r=5), cap(900, 150, 12, 'a', h=170, r=6, op=0.5),
          L(940, 150, 1080, 150, 'l'), L(940, 235, 1080, 235, 'l'), L(940, 320, 1080, 320, 'l')]
    return o

def m_services():
    o = []
    for i in range(6):
        x = 140 + (i % 3) * 310
        y = 90 + (i // 3) * 130
        o.append(R(x, y, 270, 110, 'c' if i else 'a', r=14, op=1.0 if i else 0.18))
        o.append(R(x + 24, y + 26, 56, 56, 'a' if not i else 'm', r=10, op=0.9 if not i else 0.4))
        o.append(R(x + 24, y + 92, 170, 8, 'l', r=4))
    return o

def m_content():
    o = [R(150, 90, 420, 230, 'c', r=14), R(150, 90, 420, 10, 'a', r=5, op=0.9)]
    for i, y in enumerate((130, 164, 198, 232, 266)):
        o.append(R(180, y, 340 if i % 2 == 0 else 250, 12, 'l' if i else 'm', r=6))
    o += [P([(660, 110), (700, 110), (712, 122), (712, 300), (660, 300)], 'i', fill=False, sw=4),
          L(672, 160, 700, 160, 'l'), L(672, 196, 700, 196, 'l'), L(672, 232, 700, 232, 'l'),
          P([(820, 300), (860, 120), (900, 300)], 'a', fill=True, op=0.25),
          P([(820, 300), (860, 120), (900, 300)], 'a', fill=False, sw=4),
          C(860, 300, 8, 'a', fill=True, op=1.0), L(860, 120, 860, 90, 'a', sw=4)]
    o += [L(960, 210, 1110, 210, 'a', sw=5), L(960, 250, 1060, 250, 'l', sw=4)]
    return o

def m_technical():
    o = [P([(150, 140), (196, 140), (196, 260), (150, 260)], 'a', fill=False, sw=5),
         P([(260, 140), (214, 140), (214, 260), (260, 260)], 'a', fill=False, sw=5),
         L(300, 200, 400, 200, 'm', sw=4),
         C(440, 200, 46, 'c', fill=True, op=1.0), C(440, 200, 46, 'a', fill=False, sw=3),
         L(486, 200, 580, 130, 'm', sw=3, dash='6 8'), L(486, 200, 580, 200, 'm', sw=3, dash='6 8'),
         L(486, 200, 580, 270, 'm', sw=3, dash='6 8')]
    for cy in (130, 200, 270):
        o.append(R(580, cy - 22, 120, 44, 'c', r=10))
        o.append(C(596, cy, 7, 'a', fill=True, op=0.9))
        o.append(L(700, cy, 760, cy, 'l', sw=3, dash='4 6'))
    o += [R(760, 92, 330, 216, 'c', r=14), R(786, 120, 120, 10, 'm', r=5),
          R(786, 148, 270, 8, 'l', r=4), R(786, 172, 240, 8, 'l', r=4),
          R(786, 214, 90, 62, 'a', r=8, op=0.3), R(892, 214, 90, 62, 'a', r=8, op=0.18),
          R(998, 214, 60, 62, 'a', r=8, op=0.12)]
    return o

def m_ecommerce():
    o = []
    for row in range(2):
        y = 100 + row * 130
        o.append(R(140, y, 520, 108, 'c', r=12))
        for i in range(4):
            o.append(R(164 + i * 122, y + 18, 96, 52, 'a' if (i + row) % 3 == 0 else 'm',
                       r=8, op=0.75 if (i + row) % 3 == 0 else 0.35))
            o.append(R(164 + i * 122, y + 80, 70, 8, 'l', r=4))
    o += [P([(760, 130), (960, 130), (940, 250), (780, 250)], 'a', fill=False, sw=5),
          L(800, 250, 800, 290, 'a', sw=5), L(930, 250, 930, 290, 'a', sw=5),
          C(800, 306, 12, 'a', fill=False, sw=4), C(930, 306, 12, 'a', fill=False, sw=4),
          L(1000, 300, 1110, 190, 'm', sw=4), P([(1110, 190), (1064, 196), (1096, 232)], 'a', fill=True, op=0.9)]
    return o

def m_local():
    o = [R(140, 90, 420, 240, 'c', r=14)]
    for i in range(5):
        o.append(L(140 + i * 84, 90, 140 + i * 84, 330, 'l', sw=2))
    for i in range(4):
        o.append(L(140, 90 + i * 60, 560, 90 + i * 60, 'l', sw=2))
    o += [L(140, 270, 560, 130, 'l', sw=6), L(300, 330, 430, 90, 'l', sw=5)]
    o += [C(420, 200, 34, 'a', fill=True, op=0.22), C(420, 200, 20, 'a', fill=True, op=0.9),
          C(420, 200, 60, 'a', fill=False, sw=2)]
    for r_, op in ((110, 0.5), (150, 0.25)):
        o.append(C(420, 200, r_, 'a', fill=False, sw=2))
    o += [P([(660, 260), (660, 170), (700, 120), (740, 170), (740, 260)], 'a', fill=False, sw=4),
          C(700, 168, 14, 'a', fill=True, op=0.9),
          R(800, 110, 300, 12, 'm', r=6), R(800, 150, 240, 10, 'l', r=5),
          R(800, 190, 280, 10, 'l', r=5), R(800, 230, 200, 10, 'l', r=5),
          R(800, 282, 150, 26, 'a', r=13, op=0.85)]
    return o

def m_audit():
    o = [R(140, 90, 460, 250, 'c', r=14)]
    for i, y in enumerate((130, 178, 226, 274)):
        o.append(R(172, y, 24, 24, 'a' if i < 3 else 'l', r=6, op=0.85 if i < 3 else 0.5))
        o.append(P([(176, y + 12), (182, y + 19), (194, y + 5)], 'c' if i < 3 else 'l',
                   fill=False, sw=3))
        o.append(R(214, y + 7, 300 if i % 2 == 0 else 240, 10, 'l', r=5))
    o += [C(760, 190, 96, 'c', fill=True, op=1.0), C(760, 190, 96, 'a', fill=False, sw=5),
          L(830, 262, 906, 320, 'a', sw=10),
          R(716, 168, 88, 8, 'm', r=4), R(716, 190, 60, 8, 'l', r=4), R(716, 212, 74, 8, 'l', r=4)]
    for i, hh in enumerate((40, 70, 100, 130)):
        o.append(R(980 + i * 34, 320 - hh, 22, hh, 'a', r=6, op=0.3 + i * 0.15))
    return o

def m_salla():
    o = [P([(150, 320), (150, 190), (250, 120), (350, 190), (350, 320)], 'c', fill=True, op=1.0),
         P([(150, 320), (150, 190), (250, 120), (350, 190), (350, 320)], 'a', fill=False, sw=4),
         R(216, 250, 68, 70, 'a', r=6, op=0.3),
         R(150, 178, 200, 16, 'a', r=8, op=0.8)]
    for i in range(3):
        for j in range(2):
            o.append(R(430 + i * 150, 110 + j * 110, 130, 92, 'c', r=10))
            o.append(R(452 + i * 150, 130 + j * 110, 40, 40, 'a' if (i + j) % 2 else 'm', r=8,
                       op=0.7 if (i + j) % 2 else 0.35))
            o.append(R(452 + i * 150, 180 + j * 110, 84, 8, 'l', r=4))
    o += [R(920, 120, 180, 200, 'c', r=14), R(946, 146, 128, 10, 'm', r=5),
          R(946, 176, 128, 8, 'l', r=4), R(946, 202, 96, 8, 'l', r=4),
          R(946, 250, 128, 44, 'a', r=10, op=0.85)]
    return o

def m_cases():
    o = []
    for i in range(5):
        x = 120 + i * 196
        hh = 90 + i * 44
        o.append(R(x, 340 - hh, 150, hh, 'c', r=12))
        o.append(R(x, 340 - hh, 150, 10, 'a' if i % 2 == 0 else 'm', r=5, op=0.85))
        o.append(R(x + 22, 340 - hh + 34, 88, 8, 'l', r=4))
        o.append(R(x + 22, 340 - hh + 58, 60, 8, 'l', r=4))
        o.append(C(x + 34, 340 - hh + 90 if hh > 110 else 340 - 20, 8, 'a', fill=True, op=0.7))
    o += [L(120, 340, 1080, 340, 'l', sw=3)]
    return o

def m_pharmacy():
    o = [R(140, 100, 340, 220, 'c', r=16),
         R(284, 132, 52, 156, 'a', r=8, op=0.85), R(232, 184, 156, 52, 'a', r=8, op=0.85)]
    # medicine bottle with a labelled body
    o += [R(614, 148, 76, 34, 'a', r=8, op=0.85),
          R(590, 182, 124, 128, 'c', r=14), R(590, 182, 124, 128, 'm', fill=False, r=14),
          R(610, 214, 84, 56, 'a', r=8, op=0.25),
          L(624, 232, 680, 232, 'a', sw=4), L(624, 252, 660, 252, 'a', sw=4)]
    o += [R(830, 140, 250, 24, 'a', r=12, op=0.28), R(830, 184, 200, 24, 'a', r=12, op=0.48),
          R(830, 228, 150, 24, 'a', r=12, op=0.7), R(830, 272, 100, 24, 'a', r=12, op=0.95)]
    return o

def m_wasl():
    o = [L(140, 310, 1080, 310, 'l', sw=3),
         dict(t='dash', x1=180, y1=140, x2=1000, y2=140, role='a', sw=4),
         C(180, 140, 9, 'a', fill=True, op=0.95),
         P([(1000, 140), (1044, 140), (1010, 124)], 'a', fill=True, op=0.95),
         R(190, 200, 120, 66, 'c', r=10), R(200, 216, 72, 12, 'm', r=6),
         R(316, 220, 62, 46, 'c', r=8), L(316, 236, 378, 236, 'l', sw=3),
         C(224, 280, 14, 'i', fill=False, sw=4), C(346, 280, 14, 'i', fill=False, sw=4),
         R(470, 250, 62, 60, 'c', r=8), R(486, 264, 30, 8, 'a', r=4, op=0.7),
         R(548, 268, 46, 42, 'c', r=8),
         R(610, 236, 58, 74, 'c', r=8), L(610, 268, 668, 268, 'm', sw=3),
         C(760, 310, 10, 'a', fill=True, op=0.85), C(900, 310, 10, 'a', fill=True, op=0.5),
         R(820, 200, 130, 96, 'c', r=10), R(840, 222, 90, 10, 'm', r=5), R(840, 246, 60, 8, 'l', r=4)]
    return o

def m_taj():
    o = [P([(200, 330), (250, 150), (300, 330)], 'a', fill=True, op=0.18),
         P([(200, 330), (250, 150), (300, 330)], 'a', fill=False, sw=4),
         C(250, 140, 16, 'a', fill=True, op=0.9)]
    o += [C(420, 220, 90, 'c', fill=True, op=1.0), C(420, 220, 90, 'm', fill=False, sw=3),
          C(420, 220, 56, 'm', fill=False, sw=2), C(420, 220, 22, 'a', fill=True, op=0.8)]
    for i in range(6):
        a = math.pi * 2 * i / 6
        o.append(C(420 + 118 * math.cos(a), 220 + 118 * math.sin(a), 7, 'a', fill=True, op=0.6))
    o += [R(600, 130, 180, 200, 'c', r=90), R(600, 130, 180, 200, 'm', fill=False, r=90),
          R(660, 190, 60, 140, 'a', r=8, op=0.3)]
    for i, y in enumerate((150, 200, 250, 300)):
        o.append(R(830, y, 200 - i * 20, 10, 'l', r=5))
    o += [R(830, 330, 130, 10, 'a', r=5, op=0.85)]
    return o

def m_moawad():
    o = [P([(140, 300), (140, 160), (420, 160), (420, 300)], 'm', fill=False, sw=4),
         L(140, 160, 280, 100, 'm', sw=4), L(420, 160, 280, 100, 'm', sw=4),
         L(280, 100, 280, 300, 'm', sw=3, dash='8 8'),
         L(140, 230, 420, 230, 'm', sw=3), L(280, 160, 280, 230, 'm', sw=3)]
    for x in (200, 280, 360):
        o.append(L(x, 160, x, 230, 'l', sw=2))
    o += [R(560, 110, 40, 190, 'a', r=6, op=0.7), R(620, 110, 40, 190, 'a', r=6, op=0.5),
          R(680, 110, 40, 190, 'a', r=6, op=0.3),
          L(540, 320, 760, 320, 'i', sw=5),
          P([(820, 300), (900, 120), (980, 300)], 'a', fill=False, sw=4),
          L(860, 300, 940, 300, 'l', sw=3), L(900, 120, 900, 100, 'a', sw=4),
          R(1010, 160, 130, 140, 'c', r=10), R(1030, 182, 90, 10, 'm', r=5),
          R(1030, 210, 60, 8, 'l', r=4)]
    return o

def m_libra():
    o = [L(600, 120, 600, 300, 'i', sw=5), L(600, 120, 600, 100, 'i', sw=5),
         C(600, 96, 12, 'a', fill=True, op=0.9),
         L(430, 150, 770, 150, 'a', sw=5),
         L(430, 150, 430, 200, 'm', sw=3), L(770, 150, 770, 200, 'm', sw=3),
         P([(380, 200), (480, 200), (430, 260)], 'a', fill=True, op=0.3),
         P([(380, 200), (480, 200), (430, 260)], 'a', fill=False, sw=3),
         P([(720, 200), (820, 200), (770, 260)], 'c', fill=True, op=1.0),
         P([(720, 200), (820, 200), (770, 260)], 'm', fill=False, sw=3),
         R(540, 300, 120, 20, 'i', r=6)]
    o += [R(900, 90, 200, 230, 'c', r=12)]
    for i, hh in enumerate((40, 66, 92, 118)):
        o.append(R(920 + i * 44, 300 - hh, 26, hh, 'a', r=5, op=0.35 + i * 0.18))
    o += [L(910, 300, 1090, 300, 'l', sw=3)]
    return o

def m_blog():
    o = []
    for i in range(3):
        x = 140 + i * 240
        y = 110 + (i % 2) * 30
        o.append(R(x, y, 210, 200, 'c', r=12))
        o.append(R(x, y, 210, 46, 'a' if i == 0 else 'm', r=12, op=0.85 if i == 0 else 0.3))
        for j in range(3):
            o.append(R(x + 22, y + 70 + j * 26, 160 - j * 30, 8, 'l', r=4))
        o.append(R(x + 22, y + 158, 90, 22, 'a', r=11, op=0.6))
    o += [R(880, 120, 180, 190, 'c', r=12), R(902, 146, 100, 10, 'm', r=5),
          R(902, 176, 136, 8, 'l', r=4), R(902, 200, 110, 8, 'l', r=4),
          R(902, 224, 130, 8, 'l', r=4), R(902, 262, 70, 24, 'a', r=12, op=0.8)]
    return o

def m_funnel():
    o = [P([(200, 110), (520, 110), (470, 180), (250, 180)], 'a', fill=True, op=0.22),
         P([(250, 200), (470, 200), (420, 270), (300, 270)], 'a', fill=True, op=0.45),
         P([(300, 290), (420, 290), (395, 330), (325, 330)], 'a', fill=True, op=0.85),
         P([(200, 110), (520, 110), (470, 180), (250, 180)], 'a', fill=False, sw=3)]
    o += [C(700, 200, 90, 'c', fill=True, op=1.0), C(700, 200, 90, 'a', fill=False, sw=4),
          L(766, 266, 850, 320, 'a', sw=9), R(660, 180, 80, 8, 'm', r=4),
          R(660, 202, 54, 8, 'l', r=4)]
    for i in range(4):
        o.append(R(930, 110 + i * 56, 150 - i * 24, 12, 'm' if i else 'a', r=6, op=0.8 - i * 0.15))
    return o

def m_techseo():
    o = [R(520, 90, 170, 46, 'a', r=10, op=0.85)]
    o += [L(605, 136, 605, 176, 'l', sw=3), L(360, 176, 850, 176, 'l', sw=3)]
    for i, x in enumerate((250, 520, 790)):
        o.append(L(x + 55, 176, x + 55, 206, 'l', sw=3))
        o.append(R(x, 206, 110, 44, 'c', r=10))
        o.append(L(x + 55, 250, x + 55, 280, 'l', sw=3, dash='4 6'))
        for j in range(2):
            o.append(R(x - 20 + j * 76, 280, 62, 34, 'c', r=8))
    o += [R(160, 330, 880, 8, 'l', r=4),
          C(250, 132, 7, 'a', fill=True, op=0.6), C(850, 132, 7, 'a', fill=True, op=0.6)]
    for x in (600, 700):
        o.append(dict(t='dot', cx=x, cy=330, r=9, role='a', op=0.8))
    return o

def m_audit_howto():
    o = [R(140, 90, 330, 250, 'c', r=14)]
    for i, y in enumerate((126, 174, 222, 270)):
        o.append(R(168, y, 22, 22, 'a', r=6, op=0.85 if i < 2 else 0.35))
        o.append(R(206, y + 6, 220 if i % 2 == 0 else 160, 10, 'l', r=5))
    o += [P([(560, 120), (560, 330)], 'l', fill=False, sw=3)]
    for i in range(4):
        y = 140 + i * 56
        o.append(C(560, y, 12, 'a', fill=True, op=0.35 + i * 0.2))
        o.append(R(596, y - 6, 180 - i * 20, 10, 'm', r=5))
    o += [R(850, 120, 230, 200, 'c', r=12), L(870, 300, 1060, 300, 'l', sw=3)]
    for i, hh in enumerate((50, 90, 70, 130)):
        o.append(R(884 + i * 46, 300 - hh, 28, hh, 'a', r=6, op=0.4 + i * 0.15))
    return o

def m_smallbiz():
    o = [P([(180, 320), (180, 210), (250, 150), (320, 210), (320, 320)], 'c', fill=True, op=1.0),
         P([(180, 320), (180, 210), (250, 150), (320, 210), (320, 320)], 'm', fill=False, sw=3),
         R(180, 200, 140, 14, 'a', r=7, op=0.8), R(228, 260, 44, 60, 'a', r=6, op=0.3)]
    o += [L(400, 300, 720, 140, 'a', sw=5), P([(720, 140), (664, 142), (700, 186)], 'a', fill=True, op=0.95)]
    for i, (x, y, rr) in enumerate(((470, 268, 16), (560, 224, 22), (660, 176, 28))):
        o.append(C(x, y, rr, 'a', fill=False, sw=3))
    o += [R(800, 130, 280, 190, 'c', r=12), R(826, 158, 120, 10, 'm', r=5),
          R(826, 186, 200, 8, 'l', r=4), R(826, 210, 170, 8, 'l', r=4),
          R(826, 250, 100, 26, 'a', r=13, op=0.85)]
    return o

def m_steps():
    o = []
    for i in range(4):
        x = 160 + i * 200
        y = 300 - i * 55
        o.append(R(x, y, 140, 40, 'a' if i % 2 == 0 else 'm', r=8, op=0.85 if i % 2 == 0 else 0.4))
        o.append(C(x + 70, y - 26, 18, 'c', fill=True, op=1.0))
        o.append(C(x + 70, y - 26, 18, 'a', fill=False, sw=3))
        o.append(C(x + 70, y - 26, 5, 'a', fill=True, op=0.9))
        if i < 3:
            o.append(L(x + 140, y + 20, x + 200, y + 20 - 55, 'l', sw=3, dash='6 6'))
    o += [R(880, 110, 200, 220, 'c', r=12), R(906, 138, 148, 10, 'm', r=5),
          R(906, 166, 148, 8, 'l', r=4), R(906, 192, 100, 8, 'l', r=4),
          R(906, 240, 148, 60, 'a', r=10, op=0.25)]
    return o

def m_design():
    o = [R(140, 90, 480, 260, 'c', r=12), R(140, 90, 480, 34, 'a', r=12, op=0.2),
         R(160, 140, 130, 190, 'm', r=8, op=0.35), R(306, 140, 294, 80, 'm', r=8, op=0.2),
         R(306, 234, 138, 96, 'm', r=8, op=0.25), R(462, 234, 138, 96, 'a', r=8, op=0.35)]
    o += [L(660, 110, 660, 330, 'l', sw=3), R(700, 110, 190, 100, 'a', r=8, op=0.18),
          R(910, 110, 190, 100, 'c', r=8), R(700, 230, 400, 100, 'c', r=8),
          R(724, 256, 140, 10, 'm', r=5), R(724, 282, 240, 8, 'l', r=4)]
    return o

def m_contact():
    o = [R(140, 110, 320, 130, 'c', r=22), P([(190, 240), (190, 288), (250, 240)], 'c', fill=True, op=1.0),
         R(172, 148, 200, 10, 'm', r=5), R(172, 176, 140, 10, 'l', r=5)]
    o += [R(300, 190, 300, 130, 'a', r=22, op=0.2), P([(540, 320), (540, 364), (480, 320)], 'a', fill=True, op=0.2),
          R(336, 226, 200, 10, 'a', r=5, op=0.6), R(336, 254, 140, 10, 'a', r=5, op=0.35)]
    o += [R(660, 130, 300, 190, 'c', r=14), P([(660, 150), (810, 250), (960, 150)], 'm', fill=False, sw=4),
          L(680, 300, 940, 140, 'm', sw=2), L(680, 140, 940, 300, 'm', sw=2)]
    o += [C(1040, 160, 14, 'a', fill=True, op=0.8), C(1080, 220, 10, 'a', fill=True, op=0.5),
          C(1030, 280, 7, 'a', fill=True, op=0.35)]
    return o

def m_review():
    o = [R(150, 90, 340, 250, 'c', r=14), R(180, 130, 200, 12, 'm', r=6)]
    for i in range(4):
        o.append(R(180, 170 + i * 34, 26, 26, 'a', r=6, op=0.85 if i < 2 else 0.3))
        o.append(R(220, 178 + i * 34, 220 - i * 30, 10, 'l', r=5))
    o += [C(760, 210, 100, 'c', fill=True, op=1.0), C(760, 210, 100, 'a', fill=False, sw=4),
          L(760, 210, 760, 152, 'a', sw=6), L(760, 210, 812, 226, 'a', sw=6),
          R(940, 130, 150, 12, 'm', r=6), R(940, 166, 120, 10, 'l', r=5),
          R(940, 202, 140, 10, 'l', r=5), R(940, 260, 110, 26, 'a', r=13, op=0.85)]
    return o

def m_driver():
    o = [L(140, 320, 1080, 320, 'l', sw=3)]
    body = [(180, 252), (212, 190), (330, 190), (372, 240), (402, 240), (402, 292), (180, 292)]
    o += [P(body, 'a', fill=True, op=0.26), P(body, 'm', fill=False, sw=4),
          P([(236, 198), (262, 198), (302, 234), (236, 234)], 'c', fill=False, sw=3),
          P([(318, 198), (332, 198), (360, 234), (318, 234)], 'c', fill=False, sw=3),
          C(230, 292, 16, 'i', fill=False, sw=4), C(356, 292, 16, 'i', fill=False, sw=4),
          R(252, 166, 84, 20, 'a', r=6, op=0.85)]
    o += [dict(t='dash', x1=470, y1=150, x2=900, y2=150, role='a', sw=4),
          C(470, 150, 9, 'a', fill=True, op=0.95),
          C(470, 104, 20, 'a', fill=False, sw=4), C(470, 120, 5, 'a', fill=True, op=0.9),
          P([(900, 150), (944, 150), (910, 134)], 'a', fill=True, op=0.95)]
    o += [R(680, 200, 400, 112, 'c', r=12),
          C(706, 226, 12, 'm', fill=True, op=0.35),
          R(730, 220, 210, 12, 'a', r=6, op=0.85),
          R(706, 250, 330, 10, 'l', r=5),
          R(706, 272, 260, 10, 'l', r=5),
          R(706, 294, 150, 10, 'a', r=5, op=0.35)]
    return o

MOTIFS = {
 'home': m_home, 'about': m_about, 'services': m_services, 'content': m_content,
 'technical': m_technical, 'ecommerce': m_ecommerce, 'local': m_local, 'audit': m_audit,
 'salla': m_salla, 'cases': m_cases, 'pharmacy': m_pharmacy, 'wasl': m_wasl,
 'taj': m_taj, 'moawad': m_moawad, 'libra': m_libra, 'driver': m_driver, 'blog': m_blog,
 'funnel': m_funnel, 'techseo': m_techseo, 'audit_howto': m_audit_howto,
 'smallbiz': m_smallbiz, 'steps': m_steps, 'design': m_design,
 'contact': m_contact, 'review': m_review,
}

# ---------- SVG ----------
def _svg_shape(s, f):
    role = s['role']
    var, hexv = ROLE[role]
    op = s.get('op')
    if s['t'] == 'dot':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="%.2f"/>' % (s['cx'], s['cy'], s['r'], var, op or 0.5)
    if s['t'] == 'r':
        if s['fill']:
            return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" opacity="%.2f"/>' % (
                s['x'], s['y'], s['w'], s['h'], s['r'], var, op if op is not None else 0.3)
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="none" stroke="%s" stroke-width="3"/>' % (
            s['x'], s['y'], s['w'], s['h'], s['r'], var)
    if s['t'] == 'c':
        if s['fill']:
            return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="%.2f"/>' % (
                s['cx'], s['cy'], s['r'], var, op if op is not None else 0.9)
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="%s"/>' % (
            s['cx'], s['cy'], s['r'], var, s['sw'])
    if s['t'] == 'l':
        d = ' stroke-dasharray="%s"' % s['dash'] if s.get('dash') else ''
        return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (
            s['x1'], s['y1'], s['x2'], s['y2'], var, s['sw'], d)
    if s['t'] == 'dash':
        return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-dasharray="14 12"/>' % (
            s['x1'], s['y1'], s['x2'], s['y2'], var, s['sw'])
    if s['t'] == 'p':
        pts = ' '.join('%.1f,%.1f' % p for p in s['pts'])
        tag = 'polygon' if s['close'] else 'polyline'
        if s['fill']:
            return '<%s points="%s" fill="%s" opacity="%.2f"/>' % (tag, pts, var, op if op is not None else 0.3)
        return '<%s points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (
            tag, pts, var, s['sw'])
    return ''

def svg(key, label, caption=None):
    shapes = frame() + MOTIFS[key]()
    inner = ''.join(_svg_shape(s, None) for s in shapes)
    cap_ = ''  # aria-label carries the name; a <title> would duplicate it and add page text
    return ('<svg class="fig" viewBox="0 0 %d %d" role="img" aria-label="%s" focusable="false" '
            'preserveAspectRatio="xMidYMid meet">%s%s</svg>'
            % (W, H, label.replace('"', '&quot;'), cap_, inner))

# ---------- PNG (PIL) ----------
def png(key, path, scale=1.0):
    """1200x630 share card. The motif is scaled to sit inside a 60px safe margin
    (plus the card frame), so nothing is clipped and nothing touches an edge."""
    from PIL import Image, ImageDraw, ImageFont
    CW, CH = 1200, 630
    bg, card, line = (246, 248, 252), (255, 255, 255), (219, 227, 241)
    img = Image.new('RGB', (CW, CH), bg)
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle([40, 40, CW - 40, CH - 40], radius=28, fill=card, outline=line, width=2)
    # scale so the motif frame (x 40..1160, y 30..370) lands inside 85..1115 / 157..473
    k = 0.92
    ox = 48.0
    oy = 129.0
    for sh in MOTIFS[key]():
        _pil(d, _scaled(sh, k), ox, oy)
    # wordmark, Latin only so the same card works for the Arabic pages
    try:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
    except Exception:
        f = ImageFont.load_default()
    d.rounded_rectangle([84, 520, 96, 532], radius=3, fill=(47, 91, 216))
    d.text((112, 512), 'Ammar Adel', font=f, fill=(23, 35, 59, 205))
    img.save(path, 'PNG', optimize=True)
    return path

def _scaled(s, k):
    out = dict(s)
    if s['t'] == 'r':
        out.update(x=s['x'] * k, y=s['y'] * k, w=s['w'] * k, h=s['h'] * k, r=max(1, int(s['r'] * k)))
    elif s['t'] in ('c', 'dot'):
        out.update(cx=s['cx'] * k, cy=s['cy'] * k, r=s['r'] * k)
    elif s['t'] in ('l', 'dash'):
        out.update(x1=s['x1'] * k, y1=s['y1'] * k, x2=s['x2'] * k, y2=s['y2'] * k, sw=max(1, s['sw'] * k))
    elif s['t'] == 'p':
        out.update(pts=[(x * k, y * k) for x, y in s['pts']], sw=max(1, s['sw'] * k))
    return out

def _pil(d, s, ox, oy):
    A, I, M, Li, Ca = (47, 91, 216), (23, 35, 59), (86, 99, 119), (219, 227, 241), (216, 227, 250)
    col = {'a': A, 'i': I, 'm': M, 'l': Li, 'c': Ca}[s['role']]
    op = s.get('op')
    def a(c, k):
        return (c[0], c[1], c[2], int(255 * k))
    if s['t'] == 'dot':
        d.ellipse([s['cx'] - s['r'] + ox, s['cy'] - s['r'] + oy, s['cx'] + s['r'] + ox, s['cy'] + s['r'] + oy],
                  fill=a(Li, op or 0.5))
    elif s['t'] == 'r':
        box = [s['x'] + ox, s['y'] + oy, s['x'] + s['w'] + ox, s['y'] + s['h'] + oy]
        if s['fill']:
            d.rounded_rectangle(box, radius=s['r'], fill=a(col, op if op is not None else 0.3))
        else:
            d.rounded_rectangle(box, radius=s['r'], outline=a(col, 1), width=3)
    elif s['t'] == 'c':
        box = [s['cx'] - s['r'] + ox, s['cy'] - s['r'] + oy, s['cx'] + s['r'] + ox, s['cy'] + s['r'] + oy]
        if s['fill']:
            d.ellipse(box, fill=a(col, op if op is not None else 0.9))
        else:
            d.ellipse(box, outline=a(col, 1), width=max(1, int(s['sw'])))
    elif s['t'] in ('l', 'dash'):
        seg = [s['x1'] + ox, s['y1'] + oy, s['x2'] + ox, s['y2'] + oy]
        if s['t'] == 'dash' or s.get('dash'):
            import math as _m
            dx, dy = s['x2'] - s['x1'], s['y2'] - s['y1']
            dist = _m.hypot(dx, dy) or 1
            step = 26.0
            n = int(dist // step)
            for i in range(n + 1):
                t0 = i * step / dist
                t1 = min(1.0, (i * step + 13) / dist)
                d.line([s['x1'] + dx * t0 + ox, s['y1'] + dy * t0 + oy,
                        s['x1'] + dx * t1 + ox, s['y1'] + dy * t1 + oy], fill=a(col, 1), width=int(s['sw']))
        else:
            d.line(seg, fill=a(col, 1), width=int(s['sw']))
    elif s['t'] == 'p':
        pts = [(x + ox, y + oy) for x, y in s['pts']]
        if s['fill']:
            d.polygon(pts, fill=a(col, op if op is not None else 0.3))
        else:
            d.line(pts + [pts[0]], fill=a(col, 1), width=int(s['sw']), joint='curve')


# ---------- share card with the page's own title ----------
AR_FONT = str(pathlib.Path(__file__).with_name('fonts') / 'IBMPlexSansArabic-Bold.ttf')
if not pathlib.Path(AR_FONT).exists():   # fallback: the one installed font that covers both scripts
    AR_FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
EN_FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CARD_W, CARD_H = 1200, 630

def _wrap(d, text, font, maxw, direction):
    words = text.split()
    lines, cur = [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if not cur or d.textlength(t, font=font, direction=direction) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def _fit(d, text, font_path, maxw, direction, sizes=(46, 42, 38, 34, 30)):
    """Largest size where the whole title fits on two lines; otherwise the two-line
    version of the longest word run that fits, closed with an ellipsis. Never cuts a word."""
    from PIL import ImageFont
    for size in sizes:
        font = ImageFont.truetype(font_path, size, layout_engine=ImageFont.Layout.RAQM)
        lines = _wrap(d, text, font, maxw, direction)
        if len(lines) <= 2:
            return font, lines
    font = ImageFont.truetype(font_path, sizes[-1], layout_engine=ImageFont.Layout.RAQM)
    words = text.split()
    for n in range(len(words) - 1, 0, -1):
        cand = ' '.join(words[:n])
        lines = _wrap(d, cand, font, maxw, direction)
        if len(lines) <= 2:
            last = lines[-1] + '\u2026'
            while d.textlength(last, font=font, direction=direction) > maxw and ' ' in lines[-1]:
                lines[-1] = lines[-1].rsplit(' ', 1)[0]
                last = lines[-1] + '\u2026'
            lines[-1] = last
            return font, lines
    return font, [words[0]]

def png_card(key, path, title, lang):
    """1200x630 share card: the page's motif and its own title, centred on their real ink.
    Both parts are drawn on white strips (same blending as the site figures), measured,
    then pasted so the gap above and below the block matches."""
    from PIL import Image, ImageDraw, ImageChops
    bg, card, line = (246, 248, 252), (255, 255, 255), (219, 227, 241)
    ink = (23, 35, 59)
    rtl = lang == 'ar'
    direction = 'rtl' if rtl else 'ltr'
    white = (255, 255, 255)
    base = Image.new('RGB', (CARD_W, CARD_H), bg)
    d = ImageDraw.Draw(base, 'RGBA')
    d.rounded_rectangle([40, 40, CARD_W - 40, CARD_H - 40], radius=28, fill=card, outline=line, width=2)
    blank = Image.new('RGB', (CARD_W, CARD_H), white)
    margin, gap, k = 84, 46, 0.78
    ml = blank.copy(); md = ImageDraw.Draw(ml, 'RGBA')
    ox = 600 - 560 * k
    for sh in MOTIFS[key]():
        _pil(md, _scaled(sh, k), ox, 0)
    mb = ImageChops.difference(ml, blank).getbbox()
    font, lines = _fit(d, title, AR_FONT if rtl else EN_FONT, CARD_W - 2 * margin, direction)
    tl = blank.copy(); td = ImageDraw.Draw(tl, 'RGBA')
    lh = int(font.size * 1.24)
    yy = 200
    for ln in lines:
        if rtl:
            td.text((CARD_W - margin, yy), ln, font=font, fill=ink, direction=direction, anchor='ra')
        else:
            td.text((margin, yy), ln, font=font, fill=ink, direction=direction, anchor='la')
        yy += lh
    tb = ImageChops.difference(tl, blank).getbbox()
    mh, th = mb[3] - mb[1], tb[3] - tb[1]
    y0 = (40 + CARD_H - 40) / 2 - (mh + gap + th) / 2
    my, ty = int(round(y0)), int(round(y0 + mh + gap))
    assert my - 2 > 44 and ty + th + 2 < 586, 'content would touch the card edge'
    base.paste(ml.crop((0, mb[1] - 2, CARD_W, mb[3] + 2)), (0, my - 2))
    base.paste(tl.crop((0, tb[1] - 2, CARD_W, tb[3] + 2)), (0, ty - 2))
    base.save(path, 'PNG', optimize=True)
    return path
