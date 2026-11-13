"""Procedural vector mandala engine (ReportLab).

Every mandala is a stack of concentric rings. Each ring repeats one motif
n times around the centre. Rings are drawn outer -> inner, each on a
filled disk, so every shape is a closed, colourable region.

draw_mandala(canvas, cx, cy, R, seed, palette=None, lw=1.0)
  palette=None -> white fills (colouring-page line art)
  palette=[...] -> filled colour version (used on the cover)
"""
import math
import random

from reportlab.lib.colors import HexColor, white

TAU = 2 * math.pi
INK = HexColor("#111111")


# --------------------------------------------------------------------------
# geometry helpers
# --------------------------------------------------------------------------
class Frame:
    """Local frame for one motif: u = tangential, v = radial distance."""

    def __init__(self, cx, cy, theta):
        self.cx, self.cy = cx, cy
        self.dx, self.dy = math.cos(theta), math.sin(theta)  # radial dir
        self.px, self.py = math.sin(theta), -math.cos(theta)  # tangential

    def __call__(self, u, v):
        return (self.cx + v * self.dx + u * self.px,
                self.cy + v * self.dy + u * self.py)


def polar(cx, cy, r, t):
    return cx + r * math.cos(t), cy + r * math.sin(t)


class Ctx:
    def __init__(self, c, cx, cy, palette, lw, rng):
        self.c, self.cx, self.cy = c, cx, cy
        self.nofill = palette == "none"
        self.palette = None if self.nofill else palette
        self.lw, self.rng = lw, rng

    # fill colour for a role within ring i
    def fill(self, ring, role):
        if not self.palette:
            return white
        p = self.palette
        k = {"band": 0, "shape": 1, "inner": 2, "dot": 3, "back": 4}[role]
        return p[(ring * 3 + k * 2) % len(p)]

    def style(self, ring, role, w=1.0):
        c = self.c
        c.setFillColor(self.fill(ring, role))
        c.setStrokeColor(INK)
        c.setLineWidth(self.lw * w)
        c.setLineJoin(1)
        c.setLineCap(1)

    def poly(self, pts, close=True, fill=True):
        p = self.c.beginPath()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        if close:
            p.close()
        self.c.drawPath(p, stroke=1, fill=1 if (fill and close and not self.nofill) else 0)

    def line(self, a, b):
        self.c.line(a[0], a[1], b[0], b[1])

    def circle(self, x, y, r, fill=True):
        self.c.circle(x, y, r, stroke=1, fill=1 if (fill and not self.nofill) else 0)


def arc_pts(cx, cy, r, t0, t1, steps=24):
    return [polar(cx, cy, r, t0 + (t1 - t0) * i / steps) for i in range(steps + 1)]


def bez(p0, p1, p2, p3, steps=18):
    out = []
    for i in range(steps + 1):
        t = i / steps
        m = 1 - t
        out.append((m**3 * p0[0] + 3 * m * m * t * p1[0] + 3 * m * t * t * p2[0] + t**3 * p3[0],
                    m**3 * p0[1] + 3 * m * m * t * p1[1] + 3 * m * t * t * p2[1] + t**3 * p3[1]))
    return out


# --------------------------------------------------------------------------
# motif shapes in local (u, v) coordinates -> list of points
# --------------------------------------------------------------------------
def petal_shape(r0, r1, w, tip="pointed"):
    h = r1 - r0
    a = (0, r0)
    if tip == "pointed":
        c1, c2 = (w * 1.3, r0 + 0.28 * h), (w * 0.9, r0 + 0.78 * h)
    else:
        c1, c2 = (w * 1.25, r0 + 0.2 * h), (w * 1.15, r1)
    b = (0, r1)
    right = bez(a, c1, c2, b)
    left = [(-u, v) for (u, v) in reversed(right)]
    return right + left[1:]


def leaf_shape(r0, r1, w, steps=26):
    h = r1 - r0
    right = [(w * max(0.0, math.sin(math.pi * i / steps)) ** 0.85, r0 + h * i / steps) for i in range(steps + 1)]
    left = [(-u, v) for (u, v) in reversed(right)]
    return right + left[1:]


def leaf_w(t, w):
    return w * math.sin(math.pi * max(0.0, min(1.0, t))) ** 0.85


# --------------------------------------------------------------------------
# ring motifs
# --------------------------------------------------------------------------
def tf(ctx, theta, pts):
    f = Frame(ctx.cx, ctx.cy, theta)
    return [f(u, v) for (u, v) in pts]


def ring_petals(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    rm = r0 + 0.45 * h
    w = rm * math.sin(a) * opts.get("wfrac", 0.95)
    tip = opts.get("tip", "pointed")
    detail = opts.get("detail", "inner")
    for k in range(n):
        th = ph + k * TAU / n
        ctx.style(i, "shape")
        ctx.poly(tf(ctx, th, petal_shape(r0, r1, w, tip)))
        ctx.style(i, "inner", 0.8)
        if detail in ("inner", "both"):
            ctx.poly(tf(ctx, th, petal_shape(r0 + 0.2 * h, r1 - 0.2 * h, w * 0.5, tip)))
        if detail in ("line", "both"):
            f = Frame(ctx.cx, ctx.cy, th)
            ctx.line(f(0, r0 + 0.08 * h), f(0, r1 - (0.24 if detail == "both" else 0.12) * h))
        if detail == "dot":
            f = Frame(ctx.cx, ctx.cy, th)
            x, y = f(0, r0 + 0.42 * h)
            ctx.style(i, "dot", 0.8)
            ctx.circle(x, y, min(w * 0.45, h * 0.14))


def ring_lotus(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    rm = r0 + 0.5 * h
    w = rm * math.sin(a)
    for k in range(n):  # back layer
        th = ph + (k + 0.5) * TAU / n
        ctx.style(i, "back")
        ctx.poly(tf(ctx, th, petal_shape(r0, r1, w * 1.05, opts.get("tip", "pointed"))))
        ctx.style(i, "inner", 0.8)
        f = Frame(ctx.cx, ctx.cy, th)
        ctx.line(f(0, r0 + 0.82 * h), f(0, r1 - 0.06 * h))
    for k in range(n):  # front layer
        th = ph + k * TAU / n
        ctx.style(i, "shape")
        ctx.poly(tf(ctx, th, petal_shape(r0, r0 + 0.78 * h, w * 1.0, "pointed")))
        ctx.style(i, "inner", 0.8)
        ctx.poly(tf(ctx, th, petal_shape(r0 + 0.14 * h, r0 + 0.6 * h, w * 0.5, "pointed")))


def ring_leaves(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    w = (r0 + 0.5 * h) * math.sin(a) * 0.9
    for k in range(n):
        th = ph + k * TAU / n
        f = Frame(ctx.cx, ctx.cy, th)
        ctx.style(i, "shape")
        ctx.poly(tf(ctx, th, leaf_shape(r0, r1, w)))
        ctx.style(i, "inner", 0.75)
        ctx.line(f(0, r0 + 0.04 * h), f(0, r1 - 0.06 * h))
        for t in (0.25, 0.45, 0.65):
            t2 = t + 0.13
            ww = leaf_w(t2, w) * 0.78
            ctx.line(f(0, r0 + t * h), f(ww, r0 + t2 * h))
            ctx.line(f(0, r0 + t * h), f(-ww, r0 + t2 * h))


def ring_arches(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    for k in range(n):
        th = ph + k * TAU / n
        f = Frame(ctx.cx, ctx.cy, th)
        hw = r0 * math.sin(a)
        b = r0 * math.cos(a)
        right = bez((hw, b), (hw, b + 0.6 * h), (hw * 0.15, r1 - 0.3 * h), (0, r1))
        left = [(-u, v) for (u, v) in reversed(right)]
        ctx.style(i, "shape")
        ctx.poly([f(u, v) for u, v in left + right[1:]] + arc_pts(ctx.cx, ctx.cy, r0, th - a, th + a, 6)[::-1][1:-1])
        ctx.style(i, "inner", 0.8)
        hw2 = hw * 0.58
        b2 = r0 + 0.12 * h
        right2 = bez((hw2, b2), (hw2, b2 + 0.45 * h), (hw2 * 0.15, r1 - 0.35 * h), (0, r1 - 0.2 * h))
        left2 = [(-u, v) for (u, v) in reversed(right2)]
        ctx.poly([f(u, v) for u, v in left2 + right2[1:]])
        if opts.get("drop", True):
            ctx.style(i, "dot", 0.8)
            ctx.poly(tf(ctx, th, petal_shape(b2 + 0.06 * h, r1 - 0.34 * h, hw2 * 0.45, "round")))


def scallop_pts(cx, cy, th, a, r0, h, frac=1.0, steps=30):
    pts = []
    for s in range(steps + 1):
        x = -1 + 2 * s / steps
        rr = r0 + h * math.sqrt(max(0.0, 1 - x * x))
        pts.append(polar(cx, cy, rr, th + x * a * frac))
    return pts


def ring_scallops(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    for k in range(n):
        th = ph + k * TAU / n
        ctx.style(i, "shape")
        ctx.poly(scallop_pts(ctx.cx, ctx.cy, th, a, r0, h))
        ctx.style(i, "inner", 0.8)
        for fr in (0.66, 0.34):
            ctx.poly(scallop_pts(ctx.cx, ctx.cy, th, a * fr, r0, h * fr), close=False, fill=False)


def ring_fans(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    ribs = opts.get("ribs", 5)
    for k in range(n):
        th = ph + k * TAU / n
        ctx.style(i, "shape")
        ctx.poly(scallop_pts(ctx.cx, ctx.cy, th, a, r0, h, steps=40))
        ctx.style(i, "inner", 0.75)
        ctx.poly(scallop_pts(ctx.cx, ctx.cy, th, a * 0.32, r0, h * 0.32, steps=20))
        bx, by = polar(ctx.cx, ctx.cy, r0, th)
        for j in range(1, ribs + 1):
            x = -1 + 2 * j / (ribs + 1)
            px, py = polar(ctx.cx, ctx.cy, r0 + h * math.sqrt(1 - x * x), th + x * a)
            f0, f1 = 0.33, 0.93
            ctx.line((bx + f0 * (px - bx), by + f0 * (py - by)), (bx + f1 * (px - bx), by + f1 * (py - by)))


def ring_zigzag(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    ctx.style(i, "band")
    ctx.circle(ctx.cx, ctx.cy, r1)
    for k in range(n):
        th = ph + k * TAU / n
        tri = arc_pts(ctx.cx, ctx.cy, r0, th - a, th + a, 6) + [polar(ctx.cx, ctx.cy, r1, th)]
        ctx.style(i, "shape")
        ctx.poly(tri)
        ctx.style(i, "dot", 0.75)
        rr = min(h * 0.13, (r0 + 0.3 * h) * math.sin(a) * 0.35)
        x, y = polar(ctx.cx, ctx.cy, r0 + 0.3 * h, th)
        ctx.circle(x, y, rr)
        x, y = polar(ctx.cx, ctx.cy, r1 - 0.3 * h, th + a)
        ctx.circle(x, y, rr)


def ring_spikes(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    for k in range(n):
        th = ph + k * TAU / n
        f = Frame(ctx.cx, ctx.cy, th)
        hw = r0 * math.sin(a)
        b = r0 * math.cos(a)
        right = bez((hw, b), (hw * 0.35, b + 0.35 * h), (hw * 0.12, r1 - 0.35 * h), (0, r1))
        left = [(-u, v) for (u, v) in reversed(right)]
        ctx.style(i, "shape")
        ctx.poly([f(u, v) for u, v in left + right[1:]] + arc_pts(ctx.cx, ctx.cy, r0, th - a, th + a, 6)[::-1][1:-1])
        ctx.style(i, "inner", 0.75)
        ctx.line(f(0, r0 + 0.05 * h), f(0, r1 - 0.12 * h))


def ring_dots(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    rm = (r0 + r1) / 2
    rr = min(h * 0.4, rm * math.sin(a) * 0.82)
    ctx.style(i, "band")
    ctx.circle(ctx.cx, ctx.cy, r1)
    ctx.style(i, "band", 0.8)
    ctx.circle(ctx.cx, ctx.cy, r0 + 0.02)
    for k in range(n):
        th = ph + k * TAU / n
        x, y = polar(ctx.cx, ctx.cy, rm, th)
        ctx.style(i, "shape")
        ctx.circle(x, y, rr)
        if opts.get("inner", True):
            ctx.style(i, "dot", 0.75)
            ctx.circle(x, y, rr * 0.42)


def ring_cells(ctx, i, r0, r1, n, ph, opts):
    a = math.pi / n
    h = r1 - r0
    ctx.style(i, "band")
    ctx.circle(ctx.cx, ctx.cy, r1)
    ctx.style(i, "inner", 0.8)
    for k in range(n):
        th = ph + k * TAU / n
        ctx.line(polar(ctx.cx, ctx.cy, r0, th + a), polar(ctx.cx, ctx.cy, r1, th + a))
        rm = (r0 + r1) / 2
        dia = [polar(ctx.cx, ctx.cy, r0 + 0.16 * h, th), polar(ctx.cx, ctx.cy, rm, th + a * 0.6),
               polar(ctx.cx, ctx.cy, r1 - 0.16 * h, th), polar(ctx.cx, ctx.cy, rm, th - a * 0.6)]
        ctx.style(i, "shape", 0.85)
        ctx.poly(dia)


def ring_ticks(ctx, i, r0, r1, n, ph, opts):
    ctx.style(i, "band")
    ctx.circle(ctx.cx, ctx.cy, r1)
    ctx.style(i, "inner", 0.7)
    for k in range(n):
        th = ph + k * TAU / n
        ctx.line(polar(ctx.cx, ctx.cy, r0, th), polar(ctx.cx, ctx.cy, r1, th))


def ring_waves(ctx, i, r0, r1, n, ph, opts):
    """Two interlacing sine bands -> lens-shaped cells."""
    h = r1 - r0
    ctx.style(i, "band")
    ctx.circle(ctx.cx, ctx.cy, r1)
    steps = n * 16
    rm = (r0 + r1) / 2
    for sgn in (1, -1):
        pts = []
        for s in range(steps + 1):
            t = TAU * s / steps
            pts.append(polar(ctx.cx, ctx.cy, rm + sgn * 0.38 * h * math.sin(n * (t - ph)), t))
        ctx.style(i, "inner", 0.85)
        ctx.poly(pts, close=False, fill=False)
    ctx.style(i, "dot", 0.75)
    rr = min(h * 0.1, rm * math.sin(math.pi / n) * 0.22)
    for k in range(2 * n):
        x, y = polar(ctx.cx, ctx.cy, rm, ph + (k + 0.5) * math.pi / n)
        ctx.circle(x, y, rr)


RINGS = {
    "petals": (ring_petals, 0.85),
    "lotus": (ring_lotus, 0.95),
    "leaves": (ring_leaves, 0.7),
    "arches": (ring_arches, 0.9),
    "scallops": (ring_scallops, 1.3),
    "fans": (ring_fans, 1.5),
    "zigzag": (ring_zigzag, 0.9),
    "spikes": (ring_spikes, 0.7),
    "dots": (ring_dots, 1.0),
    "cells": (ring_cells, 1.2),
    "ticks": (ring_ticks, 0.3),
    "waves": (ring_waves, 2.2),
}
OUTER = ["petals", "lotus", "arches", "spikes", "scallops", "fans", "leaves"]
MIDDLE = ["petals", "lotus", "leaves", "arches", "scallops", "fans", "zigzag", "dots", "cells", "spikes", "waves"]
THIN = ["ticks", "dots", "cells", "zigzag"]


# --------------------------------------------------------------------------
# composition
# --------------------------------------------------------------------------
def plan_mandala(seed, R):
    rng = random.Random(seed)
    base = rng.choice([8, 8, 10, 12, 12, 16])
    rc = R * rng.uniform(0.09, 0.13)
    # small mandalas get fewer, chunkier rings so they stay colourable
    k = max(1.0, min(2.2, 110.0 / R))
    rings = []
    r = rc
    last = None
    while True:
        remaining = R - r
        outer = remaining < R * 0.24
        if outer:
            kind = rng.choice([k for k in OUTER if k != last])
            thick = remaining
        elif k < 1.3 and rng.random() < 0.28 and last not in THIN:
            kind = rng.choice(THIN)
            thick = R * rng.uniform(0.035, 0.055)
        else:
            kind = rng.choice([k for k in MIDDLE if k != last])
            thick = R * min(0.3, rng.uniform(0.085, 0.15) * k)
        if not outer and R - (r + thick) < R * 0.12 * k:
            thick = R - r - R * 0.14
        rm = r + thick / 2
        target_w = thick * RINGS[kind][1]
        mult = max(1, round(TAU * rm / (base * max(target_w, 1e-3))))
        if kind == "ticks":
            mult = max(mult, 3)
        n = base * mult
        ph = math.pi / 2 + (math.pi / n if rng.random() < 0.5 else 0)
        opts = {
            "tip": rng.choice(["pointed", "round"]),
            "detail": rng.choice(["inner", "line", "both", "dot"]),
            "wfrac": rng.uniform(0.85, 1.05),
            "ribs": rng.choice([3, 5, 7]),
            "drop": rng.random() < 0.7,
            "inner": rng.random() < 0.7,
        }
        rings.append((kind, r, r + thick, n, ph, opts))
        last = kind
        r += thick
        if outer:
            break
    centre = {"n": base, "tip": rng.choice(["pointed", "round"])}
    return rc, rings, centre


def draw_mandala(c, cx, cy, R, seed, palette=None, lw=1.0):
    rc, rings, centre = plan_mandala(seed, R)
    ctx = Ctx(c, cx, cy, palette, lw, random.Random(seed + 1))
    nr = len(rings)
    for idx in range(nr - 1, -1, -1):
        kind, r0, r1, n, ph, opts = rings[idx]
        if idx != nr - 1:
            ctx.style(idx, "band", 1.25)
            ctx.circle(cx, cy, r1)
        RINGS[kind][0](ctx, idx, r0, r1, n, ph, opts)
    # centre rosette
    ctx.style(nr, "band", 1.25)
    ctx.circle(cx, cy, rc)
    n = centre["n"]
    for k in range(n):
        th = math.pi / 2 + k * TAU / n
        ctx.style(nr, "shape", 0.9)
        ctx.poly(tf(ctx, th, petal_shape(rc * 0.22, rc * 0.94, rc * 0.6 * math.sin(math.pi / n) * 1.5, centre["tip"])))
    ctx.style(nr + 1, "dot", 0.9)
    ctx.circle(cx, cy, rc * 0.3)
    ctx.style(nr + 2, "inner", 0.8)
    ctx.circle(cx, cy, rc * 0.12)
