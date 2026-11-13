"""Build a print-ready Amazon KDP paperback: interior PDF + wraparound cover PDF.

    python3 build_book.py

Spec (KDP paperback, black & white interior, white paper, no bleed):
  trim 8.5 x 11 in, 108 pages, designs printed single-sided (recto only),
  cover = bleed + back + spine + front + bleed, spine = pages x 0.002252 in.
"""
import math
import os
import random

from reportlab.lib.colors import HexColor, white, Color
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.pdfgen import canvas
from reportlab.platypus import Frame, Paragraph

import mandala

# ---------------------------------------------------------------- config --
TITLE = "Mandala Serenity"
SUBTITLE = "A Coloring Book for Adults"
TAGLINE = "50 Calming Mandala Designs for Stress Relief & Relaxation"
AUTHOR = "Serene Lines Studio"          # <- change to your pen name / brand
YEAR = 2026
N_DESIGNS = 50
TRIM_W, TRIM_H = 8.5 * inch, 11 * inch
BLEED = 0.125 * inch
PAPER_PPI = 0.002252                      # KDP white paper, inches per page

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)
for name, f in [("Cinzel", "Cinzel-Regular.ttf"), ("Cinzel-Bold", "Cinzel-Bold.ttf"),
                ("Cormorant", "Cormorant-Medium.ttf"), ("Cormorant-SB", "Cormorant-SemiBold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(HERE, "fonts", f)))
for bold in (0, 1):
    for it in (0, 1):
        addMapping("Cormorant", bold, it, "Cormorant-SB" if bold else "Cormorant")

GREY = HexColor("#6b6b6b")
LIGHT = HexColor("#9a9a9a")
INK = HexColor("#111111")

AFFIRMATIONS = [
    "Breathe in calm. Breathe out tension.", "One line at a time, one breath at a time.",
    "There are no mistakes here, only new colors.", "I give myself permission to slow down.",
    "This moment is enough.", "Peace begins where hurry ends.",
    "My mind softens as my hands create.", "Every color I choose is the right one.",
    "I let today's worries rest on the page.", "Quiet hands, quiet mind.",
    "I am patient with myself.", "Small steps make beautiful patterns.",
    "I welcome stillness.", "Creativity flows easily through me.",
    "I return to the center, again and again.", "Gentleness is a strength.",
    "I don't need to rush to finish.", "Calm is always available to me.",
    "I notice the beauty in small details.", "Today I choose ease.",
    "My breath is an anchor.", "I make room for joy.",
    "Imperfect is still beautiful.", "I am exactly where I need to be.",
    "Let the colors carry the stress away.", "Rest is productive too.",
    "I trust the pattern to unfold.", "Each petal is a pause.",
    "I release what I cannot control.", "I am grounded and steady.",
    "Softly, slowly, simply.", "My worth is not measured by speed.",
    "I bring kindness to whatever I'm feeling.", "Balance grows from the center outward.",
    "Here, nothing is required of me.", "I am allowed to take up space.",
    "Every circle comes back home.", "I let go, layer by layer.",
    "Peace is a practice, and I am practising.", "I enjoy the process, not just the result.",
    "My mind is clear like still water.", "I am creating calm right now.",
    "Color is my quiet conversation.", "I honor this time for myself.",
    "Light finds its way into every space.", "I grow a little calmer with every shape.",
    "Harmony lives in repetition.", "I choose curiosity over criticism.",
    "Slow is smooth, smooth is calm.", "I finish this page lighter than I began.",
]


# ---------------------------------------------------------- page helpers --
def center_text(c, text, y, font, size, color=INK, x=None, w=TRIM_W):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawCentredString(x if x is not None else w / 2, y, text)


def fit_size(text, font, size, max_w):
    while pdfmetrics.stringWidth(text, font, size) > max_w and size > 6:
        size -= 0.5
    return size


def para(c, html, x, y, w, h, style):
    Frame(x, y, w, h, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
          showBoundary=0).addFromList([Paragraph(p, style) for p in html], c)


# live area for recto pages (gutter on the left)
LX0, LX1 = 0.65 * inch, TRIM_W - 0.5 * inch
LY0, LY1 = 0.7 * inch, TRIM_H - 0.5 * inch
LCX, LCY = (LX0 + LX1) / 2, (LY0 + LY1) / 2


def design_page(c, idx, seed):
    rng = random.Random(seed * 7)
    layout = ["plain", "corners", "frame", "plain", "corners"][idx % 5]
    c.setStrokeColor(INK)
    if layout == "plain":
        mandala.draw_mandala(c, LCX, LCY, 3.62 * inch, seed)
    elif layout == "corners":
        c.saveState()
        p = c.beginPath()
        p.rect(LX0, LY0, LX1 - LX0, LY1 - LY0)
        c.clipPath(p, stroke=0, fill=0)
        cs = rng.randint(1000, 9999)
        for (x, y) in [(LX0, LY0), (LX1, LY0), (LX0, LY1), (LX1, LY1)]:
            mandala.draw_mandala(c, x, y, 2.15 * inch, cs, lw=0.9)
        ms = rng.randint(1000, 9999)
        for (x, y) in [(LCX, LY0), (LCX, LY1)]:
            mandala.draw_mandala(c, x, y, 1.25 * inch, ms, lw=0.85)
        c.restoreState()
        c.setLineWidth(1.6)
        c.setStrokeColor(INK)
        c.rect(LX0, LY0, LX1 - LX0, LY1 - LY0, stroke=1, fill=0)
        mandala.draw_mandala(c, LCX, LCY, 3.42 * inch, seed)
    else:  # frame
        c.setLineWidth(1.6)
        c.roundRect(LX0, LY0, LX1 - LX0, LY1 - LY0, 0.18 * inch, stroke=1, fill=0)
        c.setLineWidth(0.8)
        g = 0.09 * inch
        c.roundRect(LX0 + g, LY0 + g, LX1 - LX0 - 2 * g, LY1 - LY0 - 2 * g, 0.12 * inch, stroke=1, fill=0)
        ms = rng.randint(1000, 9999)
        o = 0.78 * inch
        for (x, y) in [(LX0 + o, LY0 + o), (LX1 - o, LY0 + o), (LX0 + o, LY1 - o), (LX1 - o, LY1 - o)]:
            mandala.draw_mandala(c, x, y, 0.6 * inch, ms, lw=0.8)
        mandala.draw_mandala(c, LCX, LCY, 3.45 * inch, seed)
    center_text(c, f"{idx + 1:02d}", 0.38 * inch, "Cinzel", 8, LIGHT, x=LCX)


def verso_page(c, text):
    # light text only; keeps bleed-through risk minimal behind the design
    center_text(c, text, TRIM_H / 2, "Cormorant", 15, LIGHT)
    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.5)
    c.line(TRIM_W / 2 - 0.4 * inch, TRIM_H / 2 - 0.25 * inch, TRIM_W / 2 + 0.4 * inch, TRIM_H / 2 - 0.25 * inch)


# ---------------------------------------------------------------- interior --
def build_interior():
    path = os.path.join(OUT, "interior.pdf")
    c = canvas.Canvas(path, pagesize=(TRIM_W, TRIM_H), pageCompression=1, initialFontName="Cormorant")
    c.setTitle(f"{TITLE}: {SUBTITLE}")
    c.setAuthor(AUTHOR)
    pages = 0

    def nxt():
        nonlocal pages
        c.showPage()
        pages += 1

    # 1 title page
    mandala.draw_mandala(c, TRIM_W / 2, 6.6 * inch, 2.3 * inch, 777, lw=0.9)
    center_text(c, TITLE.upper(), 3.2 * inch, "Cinzel-Bold", 40)
    center_text(c, SUBTITLE, 2.6 * inch, "Cormorant", 22, GREY)
    center_text(c, AUTHOR, 1.2 * inch, "Cinzel", 12, GREY)
    nxt()

    # 2 copyright
    st = ParagraphStyle("cp", fontName="Cormorant", fontSize=11, leading=15, textColor=GREY, alignment=TA_CENTER)
    para(c, [f"<b>{TITLE}</b> — {SUBTITLE}",
             f"Copyright © {YEAR} {AUTHOR}. All rights reserved.",
             "No part of this book may be reproduced, distributed or transmitted in any form "
             "without the prior written permission of the publisher, except that the purchaser "
             "may photocopy pages for their own personal, non-commercial coloring.",
             f"First edition {YEAR}. Independently published."],
         1.5 * inch, 1.2 * inch, TRIM_W - 3 * inch, 2.2 * inch, st)
    nxt()

    # 3 this book belongs to
    c.setLineWidth(1.4)
    c.roundRect(1.2 * inch, 3.4 * inch, TRIM_W - 2.4 * inch, 4.2 * inch, 0.2 * inch)
    for (x, y) in [(1.2 * inch, 3.4 * inch), (TRIM_W - 1.2 * inch, 3.4 * inch),
                   (1.2 * inch, 7.6 * inch), (TRIM_W - 1.2 * inch, 7.6 * inch)]:
        mandala.draw_mandala(c, x, y, 0.55 * inch, 4242, lw=0.8)
    center_text(c, "THIS BOOK BELONGS TO", 6.4 * inch, "Cinzel-Bold", 22)
    c.setLineWidth(0.8)
    c.line(2.2 * inch, 4.8 * inch, TRIM_W - 2.2 * inch, 4.8 * inch)
    nxt()

    # 4 tips (verso)
    center_text(c, "Tips for a Relaxing Session", 8.6 * inch, "Cinzel-Bold", 20)
    st = ParagraphStyle("tips", fontName="Cormorant", fontSize=14.5, leading=20, textColor=INK,
                        alignment=TA_LEFT, spaceAfter=10)
    tips = [
        "<b>Protect the next page.</b> Every design is printed on its own sheet with the back left "
        "nearly blank. Slip a piece of card behind the page when using markers or gel pens.",
        "<b>Test first.</b> Use the color test page to see how your pencils, pens and markers look on this paper.",
        "<b>Start in the center.</b> Working outward ring by ring keeps colors balanced and the mind focused.",
        "<b>Pick a small palette.</b> Three or four harmonious colors often look calmer than a full rainbow.",
        "<b>Try gradients.</b> Shade each petal from light at the tip to dark at the base for instant depth.",
        "<b>Let go of perfect.</b> There are no wrong colors. The goal is the calm, not the finished page.",
    ]
    para(c, tips, 1.3 * inch, 1.6 * inch, TRIM_W - 2.6 * inch, 6.6 * inch, st)
    nxt()

    # 5 color test page
    center_text(c, "COLOR TEST PAGE", 9.6 * inch, "Cinzel-Bold", 22)
    center_text(c, "Try your colors here before you begin", 9.15 * inch, "Cormorant", 14, GREY)
    c.setLineWidth(1.0)
    cols, rows = 6, 7
    sw, sh = 0.95 * inch, 0.72 * inch
    x0 = (TRIM_W - cols * sw - (cols - 1) * 0.15 * inch) / 2
    for r in range(rows):
        for k in range(cols):
            x = x0 + k * (sw + 0.15 * inch)
            y = 8.2 * inch - r * (sh + 0.3 * inch)
            if (r + k) % 2:
                c.circle(x + sw / 2, y + sh / 2, sh / 2, stroke=1, fill=0)
            else:
                c.roundRect(x, y, sw, sh, 0.08 * inch, stroke=1, fill=0)
            c.setLineWidth(0.5)
            c.setStrokeColor(LIGHT)
            c.line(x + 0.1 * inch, y - 0.12 * inch, x + sw - 0.1 * inch, y - 0.12 * inch)
            c.setStrokeColor(INK)
            c.setLineWidth(1.0)
    nxt()

    # 6 verso
    verso_page(c, "Find a quiet spot, take a slow breath, and begin.")
    nxt()

    # designs: recto design + verso affirmation
    for i in range(N_DESIGNS):
        design_page(c, i, 1000 + i * 37)
        nxt()
        if i < N_DESIGNS - 1:
            verso_page(c, AFFIRMATIONS[i])
        nxt() if i < N_DESIGNS - 1 else None
    # back of last design
    verso_page(c, AFFIRMATIONS[N_DESIGNS - 1])
    nxt()

    # thank you (recto)
    mandala.draw_mandala(c, TRIM_W / 2, 6.9 * inch, 1.7 * inch, 9090, lw=0.9)
    center_text(c, "THANK YOU", 4.4 * inch, "Cinzel-Bold", 30)
    st = ParagraphStyle("ty", fontName="Cormorant", fontSize=15, leading=21, textColor=GREY, alignment=TA_CENTER)
    para(c, ["We hope these pages brought you a little more calm.",
             "If you enjoyed this book, a short review on Amazon means the world to a small "
             "studio, and helps other colorists find it."],
         1.6 * inch, 2.0 * inch, TRIM_W - 3.2 * inch, 2.0 * inch, st)
    nxt()

    # final page: bonus mini design
    center_text(c, "BONUS DESIGN", 9.4 * inch, "Cinzel", 12, GREY)
    mandala.draw_mandala(c, TRIM_W / 2, 5.4 * inch, 3.0 * inch, 31337)
    nxt()

    c.save()
    return path, pages


# -------------------------------------------------------------------- cover --
NAVY = HexColor("#14213D")
GOLD = HexColor("#E9C46A")
CREAM = HexColor("#F7EEDC")
PALETTE = [HexColor(h) for h in ["#2A9D8F", "#E9C46A", "#E76F51", "#F4A261", "#8E5572",
                                 "#A8DADC", "#F2B5C4", "#264653", "#FFF3D6", "#6A994E"]]


def build_cover(pages):
    spine = pages * PAPER_PPI * inch
    W = 2 * BLEED + 2 * TRIM_W + spine
    H = 2 * BLEED + TRIM_H
    path = os.path.join(OUT, "cover.pdf")
    c = canvas.Canvas(path, pagesize=(W, H), pageCompression=1, initialFontName="Cormorant")
    c.setTitle(f"{TITLE} cover")
    back_x0 = BLEED
    spine_x0 = BLEED + TRIM_W
    front_x0 = spine_x0 + spine
    fcx = front_x0 + TRIM_W / 2

    # background
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, stroke=0, fill=1)

    # faint gold line mandalas as texture (front, top-right & bottom-left)
    c.saveState()
    mandala.INK = HexColor("#2f3a4c")  # gold blended ~14% into navy
    mandala.draw_mandala(c, front_x0 + TRIM_W + BLEED * 0, BLEED + TRIM_H, 3.2 * inch, 55, palette="none", lw=0.7)
    mandala.draw_mandala(c, front_x0, BLEED, 2.6 * inch, 56, palette="none", lw=0.7)
    mandala.draw_mandala(c, back_x0 + 0.4 * inch, BLEED + TRIM_H - 0.4 * inch, 2.4 * inch, 57, palette="none", lw=0.7)
    c.restoreState()

    # front: color mandala on a soft halo
    mandala.INK = HexColor("#1b1b28")
    mcy = BLEED + 4.85 * inch
    R = 3.25 * inch
    c.setFillColor(HexColor("#1f3157"))
    c.circle(fcx, mcy, R + 0.22 * inch, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.2)
    c.circle(fcx, mcy, R + 0.22 * inch, stroke=1, fill=0)
    c.setLineWidth(0.6)
    c.circle(fcx, mcy, R + 0.3 * inch, stroke=1, fill=0)
    mandala.draw_mandala(c, fcx, mcy, R, 1000, palette=PALETTE, lw=1.0)
    mandala.INK = INK

    # front: title
    ty = BLEED + TRIM_H - 1.25 * inch
    s = fit_size(TITLE.upper(), "Cinzel-Bold", 60, TRIM_W - 1.0 * inch)
    center_text(c, TITLE.upper(), ty, "Cinzel-Bold", s, GOLD, x=fcx)
    center_text(c, SUBTITLE.upper(), ty - 0.55 * inch, "Cinzel", 17, CREAM, x=fcx)
    # bottom band
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.8)
    c.line(fcx - 2.6 * inch, BLEED + 1.18 * inch, fcx + 2.6 * inch, BLEED + 1.18 * inch)
    center_text(c, TAGLINE, BLEED + 0.82 * inch, "Cormorant-SB",
                fit_size(TAGLINE, "Cormorant-SB", 19, TRIM_W - 1.2 * inch), CREAM, x=fcx)
    center_text(c, AUTHOR.upper(), BLEED + 0.42 * inch, "Cinzel", 11, GOLD, x=fcx)

    # spine (KDP: text only allowed above 79 pages; keep 0.0625in clearance)
    if pages >= 80:
        c.saveState()
        c.translate(spine_x0 + spine / 2, BLEED + TRIM_H / 2)
        c.rotate(-90)
        size = min(9.5, (spine - 0.15 * inch) / 0.72)
        txt = f"{TITLE.upper()}   ·   {AUTHOR.upper()}"
        c.setFont("Cinzel-Bold", size)
        c.setFillColor(GOLD)
        c.drawCentredString(0, -size * 0.35, txt)
        c.restoreState()

    # back cover
    bcx = back_x0 + TRIM_W / 2
    center_text(c, "FIND YOUR CALM, ONE PETAL AT A TIME", BLEED + TRIM_H - 1.1 * inch, "Cinzel-Bold", 17, GOLD, x=bcx)
    st = ParagraphStyle("b", fontName="Cormorant", fontSize=14.5, leading=20, textColor=CREAM, alignment=TA_CENTER,
                        spaceAfter=9)
    para(c, [f"Slow down and unwind with <b>{N_DESIGNS} original mandala designs</b>, drawn to help you "
             "relax, focus and let the day's stress drift away.",
             "From soft lotus blooms to intricate geometric rings, every page offers a gentle, "
             "meditative escape, ready for your favorite pencils, pens or markers."],
         back_x0 + 1.0 * inch, BLEED + 7.0 * inch, TRIM_W - 2.0 * inch, 2.6 * inch, st)
    st2 = ParagraphStyle("f", parent=st, fontName="Cormorant-SB", fontSize=14, leading=19, spaceAfter=2)
    feats = [f"•  {N_DESIGNS} unique hand-composed mandalas",
             "•  Single-sided pages to prevent bleed-through",
             "•  Large 8.5 × 11 inch format",
             "•  A calming affirmation opposite every design",
             "•  Bonus color test page and tips"]
    para(c, feats, back_x0 + 1.4 * inch, BLEED + 5.15 * inch, TRIM_W - 2.8 * inch, 1.9 * inch, st2)

    # thumbnails of interior pages
    tw, th = 1.9 * inch, 2.46 * inch
    gap = 0.3 * inch
    tx0 = bcx - (3 * tw + 2 * gap) / 2
    for j, seed in enumerate([1000 + 3 * 37, 1000 + 8 * 37, 1000 + 14 * 37]):
        x = tx0 + j * (tw + gap)
        y = BLEED + 2.45 * inch
        c.setFillColor(white)
        c.setStrokeColor(GOLD)
        c.setLineWidth(1)
        c.rect(x, y, tw, th, stroke=1, fill=1)
        mandala.draw_mandala(c, x + tw / 2, y + th / 2, tw * 0.44, seed, lw=0.4)

    # barcode safe area (KDP places the barcode here: 2 x 1.2 in, lower right of back)
    c.setFillColor(white)
    bx = spine_x0 - 0.25 * inch - 2.0 * inch
    by = BLEED + 0.25 * inch
    c.roundRect(bx, by, 2.0 * inch, 1.2 * inch, 0.06 * inch, stroke=0, fill=1)

    c.save()
    return path, spine / inch, W / inch, H / inch


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        AUTHOR = sys.argv[1]
    ip, pages = build_interior()
    cp, spine, w, h = build_cover(pages)
    print(f"interior: {ip}  pages={pages}")
    print(f"cover:    {cp}  {w:.4f} x {h:.4f} in, spine {spine:.4f} in")
