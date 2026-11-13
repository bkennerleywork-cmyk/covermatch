"""Vector illustrations: original elf mascot "Pip", prop icons and festive decor."""
import math
from reportlab.lib.colors import HexColor, white

RED = HexColor("#D94141")
RED_D = HexColor("#B32E35")
GREEN = HexColor("#2F8F5B")
GREEN_D = HexColor("#1F6B44")
MINT = HexColor("#E6F3EA")
CREAM = HexColor("#FFF6E6")
GOLD = HexColor("#F2B84B")
SKIN = HexColor("#F7CDAE")
CHEEK = HexColor("#F59A9A")
BROWN = HexColor("#7A4B2A")
INK = HexColor("#3B2A2A")
SNOW = HexColor("#FFFFFF")
SKY = HexColor("#BFE3F2")


def _path(c, pts, close=True):
    p = c.beginPath()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        if len(q) == 6:
            p.curveTo(*q)
        else:
            p.lineTo(*q)
    if close:
        p.close()
    return p


def _style(c, fill, s, lw=1.4):
    c.setFillColor(fill)
    c.setStrokeColor(INK)
    c.setLineWidth(lw * s)
    c.setLineJoin(1)
    c.setLineCap(1)


# ------------------------------------------------------------------ elf --
def elf(c, x, y, h, pose="wave", flip=False):
    """Draw Pip the elf. (x, y) = centre bottom of feet, h = total height (pt)."""
    s = h / 112.0
    c.saveState()
    c.translate(x, y)
    if flip:
        c.scale(-1, 1)
    c.scale(s, s)
    lw = 1.6

    def st(fill, w=lw):
        c.setFillColor(fill)
        c.setStrokeColor(INK)
        c.setLineWidth(w)
        c.setLineJoin(1)
        c.setLineCap(1)

    # legs (striped)
    for sx in (-1, 1):
        lx = sx * 6 - 3
        st(white)
        c.roundRect(lx, 6, 6, 18, 2.5, stroke=1, fill=1)
        c.setFillColor(RED)
        for k in range(3):
            c.rect(lx + 0.6, 8 + k * 5.6, 4.8, 2.6, stroke=0, fill=1)
        c.roundRect(lx, 6, 6, 18, 2.5, stroke=1, fill=0)
    # curly shoes
    for sx in (-1, 1):
        st(GREEN_D)
        p = _path(c, [(sx * 2, 2), (sx * 2, 9), (sx * 10, 9, sx * 15, 8, sx * 17, 12),
                      (sx * 19, 14, sx * 21, 11, sx * 19, 9), (sx * 17, 3, sx * 10, 1, sx * 2, 2)])
        c.drawPath(p, stroke=1, fill=1)
        st(GOLD, 1.2)
        c.circle(sx * 19.5, 12.5, 1.8, stroke=1, fill=1)

    # arms (behind body)
    hands = {"wave": [(-21, 33), (25, 67)], "up": [(-25, 67), (25, 67)],
             "hold": [(-9, 37), (9, 37)], "point": [(-21, 33), (28, 50)],
             "sit": [(-20, 34), (20, 34)]}[pose]
    for sx, (ex, ey) in zip((-1, 1), hands):
        sx0 = sx * 11
        c.setStrokeColor(INK)
        c.setLineWidth(9.5)
        c.line(sx0, 46, ex, ey)
        c.setStrokeColor(GREEN)
        c.setLineWidth(6.8)
        c.line(sx0, 46, ex, ey)
        st(SKIN, 1.4)
        c.circle(ex, ey, 4.2, stroke=1, fill=1)

    # tunic with zigzag hem
    st(GREEN)
    hem = [(-17, 22)]
    for k in range(7):
        xx = -17 + (k + 0.5) * 34 / 7
        hem += [(xx, 18), (-17 + (k + 1) * 34 / 7, 22)]
    pts = hem + [(12, 52), (-12, 52)]
    c.drawPath(_path(c, pts), stroke=1, fill=1)
    # belt
    st(BROWN, 1.3)
    c.rect(-15, 30, 30, 5.5, stroke=1, fill=1)
    st(GOLD, 1.3)
    c.rect(-4, 29.2, 8, 7, stroke=1, fill=1)
    c.setFillColor(BROWN)
    c.rect(-1.6, 31.4, 3.2, 2.6, stroke=0, fill=1)
    # buttons
    st(GOLD, 1.0)
    c.circle(0, 42, 1.4, stroke=1, fill=1)
    c.circle(0, 47.5, 1.4, stroke=1, fill=1)
    # scalloped collar
    for k in range(5):
        st(RED, 1.3)
        c.circle(-10 + k * 5, 52, 3.6, stroke=1, fill=1)

    # ears
    for sx in (-1, 1):
        st(SKIN)
        p = _path(c, [(sx * 14, 72), (sx * 24, 80, sx * 27, 84, sx * 28, 86), (sx * 22, 74, sx * 18, 66, sx * 14, 64)])
        c.drawPath(p, stroke=1, fill=1)
    # head
    st(SKIN)
    c.circle(0, 68, 16, stroke=1, fill=1)
    # hair fringe
    st(BROWN, 1.2)
    p = _path(c, [(-15, 74), (-10, 70, -6, 72, -4, 75), (-1, 71, 4, 71, 6, 75), (9, 71, 13, 71, 15, 74), (14, 79), (-14, 79)])
    c.drawPath(p, stroke=1, fill=1)
    # cheeks
    c.setFillColor(CHEEK)
    c.circle(-9, 62, 3.2, stroke=0, fill=1)
    c.circle(9, 62, 3.2, stroke=0, fill=1)
    # eyes
    c.setFillColor(INK)
    c.ellipse(-8.2, 64, -3.8, 70, stroke=0, fill=1)
    c.ellipse(3.8, 64, 8.2, 70, stroke=0, fill=1)
    c.setFillColor(white)
    c.circle(-5.2, 68.3, 1.0, stroke=0, fill=1)
    c.circle(6.8, 68.3, 1.0, stroke=0, fill=1)
    # smile
    c.setStrokeColor(INK)
    c.setLineWidth(1.5)
    p = c.beginPath()
    p.moveTo(-4.5, 60.5)
    p.curveTo(-2, 56.5, 2, 56.5, 4.5, 60.5)
    c.drawPath(p, stroke=1, fill=0)
    # nose
    c.setFillColor(HexColor("#EFA98A"))
    c.circle(0, 63, 1.8, stroke=0, fill=1)

    # floppy hat
    st(RED)
    p = _path(c, [(-16, 78), (-14, 96, -2, 104, 10, 106), (20, 108, 26, 104, 30, 98), (24, 100, 16, 98, 15, 90), (16, 84), (16, 78)])
    c.drawPath(p, stroke=1, fill=1)
    # stripes on hat
    c.saveState()
    c.clipPath(_path(c, [(-16, 78), (-14, 96, -2, 104, 10, 106), (20, 108, 26, 104, 30, 98), (24, 100, 16, 98, 15, 90), (16, 84), (16, 78)]), stroke=0, fill=0)
    c.setStrokeColor(white)
    c.setLineWidth(3.2)
    for k in range(-2, 6):
        c.line(-20 + k * 9, 80, -4 + k * 9, 112)
    c.restoreState()
    c.setStrokeColor(INK)
    c.setLineWidth(lw)
    c.drawPath(_path(c, [(-16, 78), (-14, 96, -2, 104, 10, 106), (20, 108, 26, 104, 30, 98), (24, 100, 16, 98, 15, 90), (16, 84), (16, 78)]), stroke=1, fill=0)
    # fluffy band
    st(white)
    c.roundRect(-18.5, 75, 37, 8, 4, stroke=1, fill=1)
    # pom
    st(white)
    c.circle(30, 97, 5, stroke=1, fill=1)
    c.restoreState()


# ------------------------------------------------------------------ icons --
def icon(c, name, x, y, size):
    """Draw an icon centred at (x, y) fitting a square of `size`."""
    s = size / 40.0
    c.saveState()
    c.translate(x, y)
    c.scale(s, s)
    lw = 1.5

    def st(fill, w=lw):
        c.setFillColor(fill)
        c.setStrokeColor(INK)
        c.setLineWidth(w)
        c.setLineJoin(1)
        c.setLineCap(1)

    if name == "mug":
        st(RED)
        c.roundRect(-13, -15, 22, 26, 4, stroke=1, fill=1)
        st(None or RED)
        c.setFillColor(RED)
        p = c.beginPath(); p.moveTo(9, 6); p.curveTo(18, 6, 18, -8, 9, -8)
        c.setLineWidth(3.2); c.drawPath(p, stroke=1, fill=0)
        st(BROWN, 1.2); c.ellipse(-12, 7, 8, 13, stroke=1, fill=1)
        st(white, 1.2)
        for (mx, my) in [(-7, 11), (-1, 12), (4, 10)]:
            c.roundRect(mx - 2.5, my - 2, 5, 4.5, 1.2, stroke=1, fill=1)
        c.setStrokeColor(HexColor("#B9B9B9")); c.setLineWidth(1.4)
        for sx in (-6, 2):
            p = c.beginPath(); p.moveTo(sx, 16); p.curveTo(sx - 3, 19, sx + 3, 21, sx, 24); c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(white); c.circle(-2, -3, 3.2, stroke=0, fill=1)
    elif name == "marshmallow":
        for (mx, my, f) in [(-9, -8, white), (8, -8, HexColor("#FFE3EC")), (0, 6, white)]:
            st(f)
            c.roundRect(mx - 8, my - 7, 16, 14, 4, stroke=1, fill=1)
            c.ellipse(mx - 8, my + 3, mx + 8, my + 8, stroke=1, fill=1)
    elif name == "snowflake":
        c.setStrokeColor(HexColor("#4A9CC9")); c.setLineWidth(2.6)
        for k in range(6):
            a = k * math.pi / 3
            ex, ey = 17 * math.cos(a), 17 * math.sin(a)
            c.line(0, 0, ex, ey)
            for d in (0.55,):
                bx, by = d * ex, d * ey
                for sgn in (1, -1):
                    b = a + sgn * 0.7
                    c.line(bx, by, bx + 6 * math.cos(b), by + 6 * math.sin(b))
        c.setFillColor(white); c.circle(0, 0, 2.5, stroke=0, fill=1)
    elif name == "star":
        st(GOLD)
        pts = []
        for k in range(10):
            r = 18 if k % 2 == 0 else 8
            a = math.pi / 2 + k * math.pi / 5
            pts.append((r * math.cos(a), r * math.sin(a)))
        c.drawPath(_path(c, pts), stroke=1, fill=1)
    elif name == "gift":
        st(GREEN)
        c.rect(-15, -16, 30, 22, stroke=1, fill=1)
        st(GREEN_D)
        c.rect(-17, 4, 34, 7, stroke=1, fill=1)
        st(RED, 1.2)
        c.rect(-3, -16, 6, 27, stroke=1, fill=1)
        for sx in (-1, 1):
            st(RED, 1.2)
            p = _path(c, [(0, 11), (sx * 4, 22, sx * 14, 20, sx * 10, 13), (sx * 6, 10, 0, 11, 0, 11)])
            c.drawPath(p, stroke=1, fill=1)
    elif name == "candycane":
        p = c.beginPath(); p.moveTo(4, -18); p.lineTo(4, 8); p.curveTo(4, 20, -12, 20, -12, 8)
        c.setStrokeColor(INK); c.setLineWidth(9.5); c.drawPath(p, stroke=1, fill=0)
        c.setStrokeColor(white); c.setLineWidth(7); c.drawPath(p, stroke=1, fill=0)
        c.setStrokeColor(RED); c.setLineWidth(7); c.setDash(3, 3.2); c.drawPath(p, stroke=1, fill=0); c.setDash()
    elif name == "cookie":
        st(HexColor("#C98446"))
        c.circle(0, 10, 7, stroke=1, fill=1)
        p = _path(c, [(-5, 4), (-16, 2), (-15, -3), (-6, -2), (-9, -16), (-4, -18), (0, -8), (4, -18), (9, -16), (6, -2), (15, -3), (16, 2), (5, 4)])
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(-2.5, 11, 1.1, stroke=0, fill=1); c.circle(2.5, 11, 1.1, stroke=0, fill=1)
        c.setFillColor(RED); c.circle(0, -1, 1.5, stroke=0, fill=1); c.circle(0, -6, 1.5, stroke=0, fill=1)
        c.setStrokeColor(white); c.setLineWidth(1.2)
        p = c.beginPath(); p.moveTo(-3, 7.5); p.curveTo(-1, 5.8, 1, 5.8, 3, 7.5); c.drawPath(p, stroke=1, fill=0)
    elif name == "tproll":
        st(white)
        c.rect(-13, -15, 22, 28, stroke=1, fill=1)
        c.ellipse(-13, 9, 9, 17, stroke=1, fill=1)
        st(HexColor("#D8C3A5"), 1.2); c.ellipse(-6, 11, 2, 15, stroke=1, fill=1)
        st(white); c.rect(-13, -15, 4, -4, stroke=0, fill=0)
        p = _path(c, [(9, -2), (16, -4), (16, -19), (9, -15)])
        c.drawPath(p, stroke=1, fill=1)
    elif name == "sock":
        st(RED)
        p = _path(c, [(-6, 18), (-6, -4), (-6, -16, 14, -20, 14, -9), (14, -4, 10, -2, 6, -2), (6, 18)])
        c.drawPath(p, stroke=1, fill=1)
        st(white); c.rect(-8, 12, 16, 8, stroke=1, fill=1)
        st(GREEN, 1.2); c.rect(-6, 2, 12, 4, stroke=1, fill=1)
    elif name == "ornament":
        st(GOLD, 1.3); c.rect(-4, 13, 8, 6, stroke=1, fill=1)
        c.setStrokeColor(INK); c.circle(0, 21, 2.5, stroke=1, fill=0)
        st(RED); c.circle(0, -2, 15, stroke=1, fill=1)
        c.setStrokeColor(GOLD); c.setLineWidth(2.5)
        p = c.beginPath(); p.moveTo(-14, -4); p.curveTo(-6, 1, 6, 1, 14, -4); c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(white); c.circle(-6, 4, 2.5, stroke=0, fill=1)
    elif name == "tree":
        st(BROWN, 1.3); c.rect(-3, -19, 6, 6, stroke=1, fill=1)
        for (w, yb, yt) in [(18, -13, 2), (14, -3, 10), (10, 5, 18)]:
            st(GREEN)
            c.drawPath(_path(c, [(-w, yb), (w, yb), (0, yt + 2)]), stroke=1, fill=1)
        st(GOLD, 1.1); c.circle(0, 19, 3, stroke=1, fill=1)
        for (bx, by, f) in [(-7, -9, RED), (6, -5, GOLD), (-3, 3, SKY), (4, 9, RED)]:
            c.setFillColor(f); c.circle(bx, by, 1.8, stroke=0, fill=1)
    elif name == "envelope":
        st(CREAM); c.rect(-17, -12, 34, 24, stroke=1, fill=1)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.line(-17, 12, 0, -2); c.line(17, 12, 0, -2)
        st(RED, 1.1); c.circle(0, -2, 4, stroke=1, fill=1)
    elif name == "popcorn":
        st(white)
        for (px, py) in [(-8, 10), (0, 13), (8, 10), (-4, 16), (4, 17)]:
            c.circle(px, py, 6, stroke=1, fill=1)
        st(white); c.drawPath(_path(c, [(-13, 8), (13, 8), (9, -18), (-9, -18)]), stroke=1, fill=1)
        c.setFillColor(RED)
        for k in range(3):
            xx = -9 + k * 7
            c.drawPath(_path(c, [(xx - 1.2, 8), (xx + 2.5, 8), (xx + 1.8, -18), (xx - 0.8, -18)]), stroke=0, fill=1)
        c.setStrokeColor(INK); c.drawPath(_path(c, [(-13, 8), (13, 8), (9, -18), (-9, -18)]), stroke=1, fill=0)
    elif name == "heart":
        st(RED)
        p = _path(c, [(0, -16), (-22, 0, -12, 20, 0, 8), (12, 20, 22, 0, 0, -16)])
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(white); c.circle(-7, 6, 2.5, stroke=0, fill=1)
    elif name == "plane":
        st(white)
        c.drawPath(_path(c, [(-18, -2), (18, 10), (-6, -14), (-4, -4)]), stroke=1, fill=1)
        st(HexColor("#DDE9F2")); c.drawPath(_path(c, [(-4, -4), (18, 10), (-8, 2)]), stroke=1, fill=1)
    elif name == "car":
        st(SKY); c.roundRect(-18, -8, 36, 12, 3, stroke=1, fill=1)
        c.drawPath(_path(c, [(-10, 4), (-6, 13), (7, 13), (11, 4)]), stroke=1, fill=1)
        st(INK); c.circle(-10, -9, 4.5, stroke=1, fill=1); c.circle(10, -9, 4.5, stroke=1, fill=1)
        c.setFillColor(white)
        for (bx, by, r) in [(-14, 14, 3), (-18, 9, 2.3), (16, 14, 2.6)]:
            c.setStrokeColor(INK); c.setLineWidth(1); c.circle(bx, by, r, stroke=1, fill=1)
    elif name == "blocks":
        for (bx, by, f) in [(-16, -18, RED), (0, -18, SKY), (-8, -2, GOLD)]:
            st(f); c.rect(bx, by, 16, 16, stroke=1, fill=1)
    c.restoreState()


# ------------------------------------------------------------------ decor --
def snowflake(c, x, y, r, color=white, w=1.0):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(w)
    c.setLineCap(1)
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        ex, ey = x + r * math.cos(a), y + r * math.sin(a)
        c.line(x, y, ex, ey)
        bx, by = x + 0.55 * r * math.cos(a), y + 0.55 * r * math.sin(a)
        for sgn in (1, -1):
            b = a + sgn * 0.75
            c.line(bx, by, bx + 0.35 * r * math.cos(b), by + 0.35 * r * math.sin(b))
    c.restoreState()


def holly(c, x, y, s):
    c.saveState()
    c.translate(x, y)
    c.scale(s / 30.0, s / 30.0)
    for ang in (-35, 35):
        c.saveState()
        c.rotate(ang)
        c.setFillColor(GREEN)
        c.setStrokeColor(GREEN_D)
        c.setLineWidth(1)
        p = c.beginPath()
        p.moveTo(0, 0)
        p.curveTo(4, 6, 3, 10, 6, 13)
        p.curveTo(2, 14, 4, 18, 0, 22)
        p.curveTo(-4, 18, -2, 14, -6, 13)
        p.curveTo(-3, 10, -4, 6, 0, 0)
        c.drawPath(p, stroke=1, fill=1)
        c.line(0, 1, 0, 20)
        c.restoreState()
    c.setStrokeColor(INK)
    c.setLineWidth(0.9)
    for (bx, by) in [(-3.5, 1), (3.5, 1), (0, 5)]:
        c.setFillColor(RED)
        c.circle(bx, by, 3.4, stroke=1, fill=1)
    c.restoreState()


def candy_stripe(c, x, y, w, h, stripe=10):
    c.saveState()
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke=0, fill=0)
    c.setFillColor(white)
    c.rect(x, y, w, h, stroke=0, fill=1)
    c.setFillColor(RED)
    k = -h
    while k < w + h:
        q = c.beginPath()
        q.moveTo(x + k, y)
        q.lineTo(x + k + stripe, y)
        q.lineTo(x + k + stripe + h, y + h)
        q.lineTo(x + k + h, y + h)
        q.close()
        c.drawPath(q, stroke=0, fill=1)
        k += stripe * 2
    c.restoreState()
