"""Build '25 Days of Elf Magic', a printable digital-download PDF (US Letter).

    python3 build.py   ->  output/25-days-of-elf-magic.pdf
"""
import os

from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.pdfgen import canvas
from reportlab.platypus import Frame, Paragraph

import art
from art import RED, RED_D, GREEN, GREEN_D, MINT, CREAM, GOLD, INK, SKY

TITLE = "25 Days of Elf Magic"
SUB = "Easy Christmas Elf Ideas + Printable Notes"
BRAND = "Serene Lines Studio"     # <- your shop name
W, H = 8.5 * inch, 11 * inch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)
for n in ["MountainsofChristmas-Bold", "Fredoka-SemiBold", "Fredoka-Medium", "Nunito-Medium", "Nunito-ExtraBold"]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(HERE, "fonts", n + ".ttf")))
for b in (0, 1):
    for i in (0, 1):
        addMapping("Nunito-Medium", b, i, "Nunito-ExtraBold" if b else "Nunito-Medium")

DISPLAY, ROUND, ROUND_M, BODY, BODY_B = ("MountainsofChristmas-Bold", "Fredoka-SemiBold", "Fredoka-Medium",
                                         "Nunito-Medium", "Nunito-ExtraBold")
SOFT = HexColor("#6E5A55")

# ---------------------------------------------------------------- content --
# (title, icon, pose, time, mess, supplies, setup, note, extra)
DAYS = [
    ("The Arrival Breakfast", "mug", "wave", "10 min", "Low",
     ["Hot cocoa mix + mugs", "Mini marshmallows", "Printable Arrival Letter (p. 31)"],
     "Set the table with mugs of cocoa mix and a small bowl of marshmallows. Sit your elf in the middle "
     "holding the Arrival Letter, as if they flew in overnight just to share breakfast.",
     "I made it! Santa sent me all the way from the North Pole to watch over you this Christmas. "
     "Let's make it the most magical one yet!",
     "Sprinkle a little powdered-sugar \"snow\" on the table for a frosty landing."),
    ("Marshmallow Bubble Bath", "marshmallow", "sit", "5 min", "Low",
     ["A bowl or mug", "Mini marshmallows", "A washcloth \"towel\""],
     "Fill a bowl with mini marshmallows and tuck your elf in so only their head and arms peek out. "
     "Drape a tiny washcloth over the side like a towel.",
     "Ahhh! Flying from the North Pole is hard work. A marshmallow bath is the only way to relax!",
     "Add a toothbrush or cotton bud \"back scrubber\" leaning on the bowl."),
    ("Candy Cane Zipline", "candycane", "up", "10 min", "Low",
     ["String or yarn", "Tape", "One candy cane"],
     "Tape a length of string from a high shelf down to a lower one. Hook a candy cane over the string "
     "and hang your elf from it mid-ride.",
     "Wheeee! I'm testing the North Pole's newest ride. Ten out of ten, would zip again!",
     "Line the landing zone with cotton-ball snow or stuffed animals as cheering fans."),
    ("Snow Angel Surprise", "snowflake", "up", "5 min", "Medium",
     ["Baking sheet or dark tray", "Flour, sugar or salt"],
     "Spread a thin layer of flour on a baking sheet. Lay your elf down, wiggle their arms and legs, "
     "then lift them out and stand them beside their snow angel.",
     "I missed the snow back home, so I made my own! Can you make an angel too?",
     "Use the tray afterwards to practise writing letters or drawing with a fingertip."),
    ("Toilet Paper Snowman", "tproll", "point", "10 min", "Low",
     ["3 toilet paper rolls", "Paper or sticky notes", "A sock or ribbon scarf"],
     "Stack three rolls into a snowman. Add a paper face and buttons with tape, wrap a sock scarf on top, "
     "and pose your elf proudly beside it.",
     "Meet Frosty Jr.! He doesn't melt, but please don't use him in the bathroom.",
     "Build a whole snow family from the paper-towel cupboard."),
    ("Gone Fishing", "star", "sit", "5 min", "Low",
     ["A bowl of water or the sink", "Goldfish crackers", "String + a pencil"],
     "Float goldfish crackers in a bowl. Tie string to a pencil to make a fishing rod and prop your elf "
     "at the edge, \"fishing\" for breakfast.",
     "I caught a fishy breakfast for you! Want to see if you can catch one too?",
     "Leave a tiny note with a fish count: \"Elf 7, Fish 0.\""),
    ("The Mustache Bandit", "heart", "point", "5 min", "Low",
     ["Family photos in glass frames", "Dry-erase marker"],
     "Draw silly mustaches, glasses and party hats on the glass of framed family photos with a dry-erase "
     "marker. Leave your elf holding the marker. It wipes clean.",
     "Everyone looked so serious, so I gave you all a makeover. You're welcome!",
     "Ask the kids to vote for the funniest one before you wipe them clean."),
    ("Holiday Movie Night", "popcorn", "hold", "10 min", "Low",
     ["Popcorn or popcorn kernels", "A holiday movie", "Blanket"],
     "Set a holiday movie case by the TV, a bowl of popcorn and a cosy blanket. Your elf sits in the "
     "popcorn bowl, ready for family movie night.",
     "Tonight is movie night! I picked my favorite, so save me the best seat (and some popcorn).",
     "Make paper \"cinema tickets\" for every family member."),
    ("Little Baker", "cookie", "hold", "10 min", "Medium",
     ["Cookie cutters", "Flour + rolling pin", "Sprinkles"],
     "Leave a sprinkle of flour on the counter with cookie cutters and a rolling pin. Your elf has "
     "floury hands and a sign saying \"Bake with me!\"",
     "I tried to bake Santa's favorite cookies, but I need a bigger helper. Will you bake with me today?",
     "Use a ready-made dough so the baking part is quick and fun."),
    ("Snowball Fight!", "sock", "up", "5 min", "Low",
     ["Rolled-up white socks", "Stuffed animals"],
     "Roll white socks into balls and scatter them around. Pose stuffed animals on one side and your elf "
     "behind a cushion \"fort\" on the other, mid-throw.",
     "The teddies started it, I promise! Can you help me win the snowball fight?",
     "Let the kids finish the battle with a real sock-snowball fight."),
    ("Kindness Mission", "heart", "wave", "5 min", "Low",
     ["Printable Elf Note (p. 33)", "A pen"],
     "Leave your elf with a note listing a kindness mission: hold a door, draw a picture for someone, "
     "or help with a chore without being asked.",
     "Santa's favorite thing isn't toys, it's kindness! Your secret mission today: do one kind thing for someone.",
     "Let your elf return tomorrow with a gold star for completing the mission."),
    ("Toy Block Jail", "blocks", "hold", "10 min", "Low",
     ["Building blocks", "Toy figures as \"guards\""],
     "Build a little block jail around your elf and stand toy figures guarding it. Add a paper sign: "
     "\"Caught being TOO silly.\"",
     "The toys caught me having too much fun last night. Can you break me out? (Use your hands, not magic!)",
     "Leave a tiny \"key\" made of foil for the kids to find."),
    ("North Pole Airlines", "plane", "wave", "10 min", "Low",
     ["Paper for a paper plane", "A pen for a boarding pass"],
     "Fold a paper airplane and sit your elf on top. Write a mini boarding pass: \"Flight NP-25, "
     "North Pole to [your town].\"",
     "Captain Elf here! I flew a quick report up to Santa last night, and he says you're doing great!",
     "Have a paper-airplane distance contest after breakfast."),
    ("Spa Day", "mug", "sit", "10 min", "Low",
     ["Two cucumber slices (or green paper circles)", "Washcloth", "Cotton balls"],
     "Lie your elf on a folded washcloth with cucumber slices over their eyes and cotton balls around "
     "them like a fluffy cloud.",
     "Shhh... elf spa day. Christmas is busy and even elves need a rest. Have you rested today?",
     "Pair it with a calm family evening: face masks, music or bath bombs."),
    ("Candy Cane Treasure Hunt", "candycane", "point", "15 min", "Low",
     ["5–10 mini candy canes", "Paper for a treasure map"],
     "Hide candy canes around the house and draw a simple treasure map. Your elf holds the map and points "
     "the way to the first one.",
     "I hid sweet treasure all over your house! Follow my map, but watch out for sneaky reindeer!",
     "Add clue rhymes for older kids instead of a map."),
    ("Stair Sledding", "snowflake", "up", "5 min", "Low",
     ["A baking sheet, book or tray", "Cotton balls"],
     "Set your elf on a baking tray at the top of the stairs as if they're about to sled down. "
     "Scatter cotton-ball snow on the steps.",
     "There's no snow inside, so I made my own sled run! Three... two... one... WHEEE!",
     "Add stuffed animals lined up as a sledding queue."),
    ("Toy Car Wash", "car", "hold", "10 min", "Medium",
     ["Toy cars", "A dish with a little soapy water", "Sponge or cotton balls"],
     "Line toy cars up in a row with a soapy dish and sponge at the front. Your elf stands holding a "
     "sponge with a sign: \"Elf Car Wash, 1 hug.\"",
     "Your cars were muddy from all that racing, so I opened a car wash! Payment is one hug.",
     "Let the kids run the car wash for the rest of the morning."),
    ("A Letter to Santa", "envelope", "hold", "10 min", "Low",
     ["Paper + envelopes", "Crayons or pens"],
     "Leave your elf writing a letter to Santa with a pen in hand, plus blank paper and an envelope "
     "for each child to write their own.",
     "I'm writing my report to Santa today. Would you like to send him a letter too? I'll deliver it tonight!",
     "Seal the letters and have them \"disappear\" overnight."),
    ("Tic-Tac-Toe Challenge", "star", "point", "5 min", "Low",
     ["Tape or string for a grid", "Two kinds of candy or cereal"],
     "Make a tic-tac-toe grid on the table with tape and play half a game with two kinds of candy. "
     "Leave your elf waiting for the next move.",
     "I challenge you to a game! It's your move. Winner gets to eat the pieces!",
     "Keep a running score sheet for the rest of the week."),
    ("Ornament Hammock", "ornament", "sit", "5 min", "Low",
     ["A napkin or small cloth", "Tree branches or two chair backs"],
     "Tie the corners of a napkin between two tree branches to make a hammock and let your elf nap "
     "in it among the ornaments.",
     "I'm resting up for the big Christmas Eve delivery. Shhh... only four more sleeps... or is it five?",
     "Add a mini \"Do not disturb\" sign."),
    ("Snowflake Factory", "snowflake", "hold", "10 min", "Low",
     ["White paper", "Kid-safe scissors", "Tape"],
     "Tape a few paper snowflakes to a window and leave folded paper and scissors beside your elf so the "
     "kids can keep the factory running.",
     "The North Pole snowflake factory needs new workers. Can you help me make enough for a blizzard?",
     "Hang the finished snowflakes on string as a garland."),
    ("Magic Reindeer Food", "gift", "hold", "10 min", "Low",
     ["Rolled oats", "Colored sugar or sprinkles", "Small bags or jars"],
     "Leave oats, sprinkles and small bags out with your elf holding a scoop, ready to mix reindeer food "
     "for Christmas Eve.",
     "Rudolph told me a secret: reindeer LOVE sparkly oats. Mix a bag to sprinkle outside on Christmas Eve!",
     "Use sugar sprinkles, not glitter, so it's safe for birds and wildlife."),
    ("The Wrapping Prank", "gift", "point", "15 min", "Low",
     ["Wrapping paper + tape", "Everyday items (the TV remote, a toothbrush, a shoe)"],
     "Wrap a few everyday household items and stack them up with your elf on top holding a tape roll, "
     "very proud of their work.",
     "I wanted to help wrap presents... I might have gotten carried away! Can you guess what's inside?",
     "Let the kids unwrap each one and guess first."),
    ("Christmas Eve Goodbye", "tree", "wave", "10 min", "Low",
     ["Printable Goodbye Letter (p. 32)", "A small \"suitcase\" (matchbox or tiny box)", "Christmas pajamas (optional)"],
     "Pack a tiny suitcase for your elf and set them by the tree with the Goodbye Letter, plus new "
     "Christmas pajamas if that's your tradition.",
     "Tonight I fly home with Santa. I'll tell him every kind thing you did. I'll miss you. See you next year!",
     "Take a family photo with your elf before bedtime."),
    ("A Sparkle Left Behind", "star", "wave", "5 min", "Low",
     ["Printable Nice List Certificate (p. 35)", "A small treat or ornament"],
     "Your elf has gone home! Leave the Nice List Certificate and a small treat by the tree where the elf "
     "used to sit, as one last bit of magic.",
     "Merry Christmas! I made it home safe. You're officially on the Nice List. I'll be back next year!",
     "Store the elf with a note from them for next year's first morning."),
]
assert len(DAYS) == 25


# ---------------------------------------------------------------- helpers --
def para(c, items, x, y, w, h, style):
    Frame(x, y, w, h, 0, 0, 0, 0, showBoundary=0).addFromList([Paragraph(p, style) for p in items], c)


def ctext(c, t, x, y, font, size, color=INK):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawCentredString(x, y, t)


def fit(t, font, size, maxw):
    while pdfmetrics.stringWidth(t, font, size) > maxw:
        size -= 0.5
    return size


def scatter_flakes(c, x0, y0, x1, y1, n, color, seed, rmin=4, rmax=9):
    import random
    r = random.Random(seed)
    for _ in range(n):
        art.snowflake(c, r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(rmin, rmax), color, 1.0)


def footer(c, page):
    art.holly(c, W / 2 - 0.42 * inch, 0.42 * inch, 15)
    art.holly(c, W / 2 + 0.42 * inch, 0.42 * inch, 15)
    ctext(c, str(page), W / 2, 0.37 * inch, ROUND, 10, SOFT)


def page_border(c):
    c.setStrokeColor(GREEN)
    c.setLineWidth(1.4)
    c.roundRect(0.35 * inch, 0.3 * inch + 0.4 * inch, W - 0.7 * inch, H - 0.65 * inch - 0.4 * inch, 0.2 * inch)


def tag(c, x, y, label, value, fill):
    t = f"{label}: {value}"
    w = pdfmetrics.stringWidth(t, ROUND_M, 10) + 0.28 * inch
    c.setFillColor(fill)
    c.roundRect(x, y, w, 0.3 * inch, 0.15 * inch, stroke=0, fill=1)
    c.setFillColor(INK)
    c.setFont(ROUND_M, 10)
    c.drawString(x + 0.14 * inch, y + 0.095 * inch, t)
    return x + w + 0.1 * inch


S_BODY = ParagraphStyle("b", fontName=BODY, fontSize=13.5, leading=19, textColor=INK)
S_LIST = ParagraphStyle("l", fontName=BODY, fontSize=12.5, leading=17, textColor=INK, leftIndent=16,
                        bulletIndent=0, spaceAfter=3)
S_NOTE = ParagraphStyle("n", fontName=ROUND_M, fontSize=16.5, leading=23, textColor=GREEN_D, alignment=TA_CENTER)
S_SMALL = ParagraphStyle("s", fontName=BODY, fontSize=10.5, leading=14.5, textColor=SOFT)


# ------------------------------------------------------------------ pages --
def day_page(c, n, d):
    title, ic, pose, time, mess, supplies, setup, note, extra = d
    # header band
    hb = 1.55 * inch
    c.setFillColor(GREEN if n % 2 else RED)
    c.rect(0, H - hb, W, hb, stroke=0, fill=1)
    art.candy_stripe(c, 0, H - hb - 0.14 * inch, W, 0.14 * inch, 7)
    scatter_flakes(c, 1.6 * inch, H - hb + 0.15 * inch, W - 0.3 * inch, H - 0.1 * inch, 9,
                   HexColor("#4FA877") if n % 2 else HexColor("#E86A6A"), n, 4, 8)
    # day badge
    bx, by = 0.95 * inch, H - hb / 2 - 0.02 * inch
    c.setFillColor(white)
    c.setStrokeColor(GOLD)
    c.setLineWidth(3)
    c.circle(bx, by, 0.55 * inch, stroke=1, fill=1)
    ctext(c, "DAY", bx, by + 0.16 * inch, ROUND, 11, SOFT)
    ctext(c, str(n), bx, by - 0.26 * inch, ROUND, 30, RED if n % 2 else GREEN)
    s = fit(title, ROUND, 34, W - 2.2 * inch)
    c.setFont(ROUND, s)
    c.setFillColor(white)
    c.drawString(1.75 * inch, H - hb / 2 - 0.13 * inch, title)

    top = H - hb - 0.4 * inch
    # illustration card
    cx0, cw, ch = 0.6 * inch, 3.25 * inch, 3.5 * inch
    cy0 = top - ch
    c.setFillColor(MINT)
    c.roundRect(cx0, cy0, cw, ch, 0.22 * inch, stroke=0, fill=1)
    scatter_flakes(c, cx0 + 0.15 * inch, cy0 + 1.0 * inch, cx0 + cw - 0.15 * inch, cy0 + ch - 0.15 * inch, 7,
                   HexColor("#C9E4D3"), n + 50, 4, 8)
    c.setFillColor(white)
    c.ellipse(cx0 + 0.3 * inch, cy0 + 0.2 * inch, cx0 + cw - 0.3 * inch, cy0 + 0.6 * inch, stroke=0, fill=1)
    art.elf(c, cx0 + 1.2 * inch, cy0 + 0.33 * inch, 2.95 * inch, pose, flip=(n % 3 == 0))
    c.setFillColor(white)
    c.circle(cx0 + 2.5 * inch, cy0 + 0.95 * inch, 0.5 * inch, stroke=0, fill=1)
    art.icon(c, ic, cx0 + 2.5 * inch, cy0 + 0.95 * inch, 0.72 * inch)

    # right column: tags + supplies
    rx = cx0 + cw + 0.35 * inch
    rw = W - 0.6 * inch - rx
    x = tag(c, rx, top - 0.3 * inch, "Setup", time, HexColor("#FDE6C2"))
    tag(c, x, top - 0.3 * inch, "Mess", mess, HexColor("#DCEFF7"))
    c.setFont(ROUND, 18)
    c.setFillColor(RED)
    c.drawString(rx, top - 0.8 * inch, "You'll need")
    y = top - 1.2 * inch
    for item in supplies:
        c.setStrokeColor(GREEN)
        c.setLineWidth(1.4)
        c.roundRect(rx, y - 0.02 * inch, 0.17 * inch, 0.17 * inch, 0.04 * inch, stroke=1, fill=0)
        st = ParagraphStyle("x", parent=S_LIST, leftIndent=0)
        Frame(rx + 0.3 * inch, y - 0.45 * inch, rw - 0.3 * inch, 0.62 * inch, 0, 0, 0, 0).addFromList(
            [Paragraph(item, st)], c)
        lines = max(1, int(pdfmetrics.stringWidth(item, BODY, 12.5) // (rw - 0.35 * inch)) + 1)
        y -= 0.24 * inch * lines + 0.12 * inch

    # setup
    sy = cy0 - 0.4 * inch
    c.setFont(ROUND, 18)
    c.setFillColor(GREEN_D)
    c.drawString(0.6 * inch, sy, "How to set it up")
    para(c, [setup], 0.6 * inch, sy - 1.15 * inch, W - 1.2 * inch, 1.05 * inch, S_BODY)

    # cut-out elf note
    ny0, nh = 1.45 * inch, 2.25 * inch
    c.setFillColor(CREAM)
    c.setStrokeColor(RED)
    c.setLineWidth(1.3)
    c.setDash(5, 4)
    c.roundRect(0.6 * inch, ny0, W - 1.2 * inch, nh, 0.18 * inch, stroke=1, fill=1)
    c.setDash()
    c.setFont(ROUND_M, 9.5)
    c.setFillColor(SOFT)
    c.drawString(0.8 * inch, ny0 + nh + 0.08 * inch, "cut out and leave beside your elf")
    ctext(c, "A note from your elf", W / 2, ny0 + nh - 0.45 * inch, DISPLAY, 24, RED)
    para(c, [f"“{note}”"], 1.0 * inch, ny0 + 0.15 * inch, W - 2.0 * inch, nh - 0.65 * inch, S_NOTE)
    art.holly(c, 0.95 * inch, ny0 + nh - 0.3 * inch, 22)
    art.holly(c, W - 0.95 * inch, ny0 + nh - 0.3 * inch, 22)

    # extra tip
    c.setFillColor(GOLD)
    c.circle(0.75 * inch, 1.13 * inch, 0.13 * inch, stroke=0, fill=1)
    ctext(c, "+", 0.75 * inch, 1.085 * inch, ROUND, 12, white)
    para(c, [f"<b>Make it extra:</b> {extra}"], 1.0 * inch, 0.78 * inch, W - 1.6 * inch, 0.5 * inch, S_SMALL)


def cover(c):
    c.setFillColor(RED)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    scatter_flakes(c, 0.2 * inch, 0.2 * inch, W - 0.2 * inch, H - 0.2 * inch, 46, HexColor("#E86A6A"), 3, 6, 16)
    art.candy_stripe(c, 0, H - 0.35 * inch, W, 0.35 * inch, 12)
    art.candy_stripe(c, 0, 0, W, 0.35 * inch, 12)
    # big white panel
    c.setFillColor(white)
    c.roundRect(0.75 * inch, 0.95 * inch, W - 1.5 * inch, H - 2.0 * inch, 0.4 * inch, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(2.5)
    c.roundRect(0.9 * inch, 1.1 * inch, W - 1.8 * inch, H - 2.3 * inch, 0.3 * inch, stroke=1, fill=0)
    ctext(c, "25 DAYS OF", W / 2, 8.55 * inch, ROUND, 34, GREEN)
    ctext(c, "Elf Magic", W / 2, 7.45 * inch, DISPLAY, 92, RED)
    ctext(c, "Easy Christmas elf ideas for every day of December", W / 2, 6.72 * inch, ROUND_M, 15, SOFT)
    # scene
    c.setFillColor(MINT)
    c.ellipse(1.6 * inch, 1.7 * inch, W - 1.6 * inch, 2.5 * inch, stroke=0, fill=1)
    scatter_flakes(c, 1.3 * inch, 2.6 * inch, W - 1.3 * inch, 6.5 * inch, 12, SKY, 9, 5, 10)
    art.elf(c, W / 2, 2.0 * inch, 4.4 * inch, "up")
    for (ic, x, y, s) in [("gift", 1.9, 2.35, 0.95), ("tree", 6.55, 2.6, 1.3), ("candycane", 2.15, 4.3, 0.75),
                          ("star", 6.3, 4.9, 0.7), ("mug", 6.65, 3.7, 0.7), ("cookie", 1.95, 3.35, 0.7)]:
        art.icon(c, ic, x * inch, y * inch, s * inch)
    # bottom ribbon
    c.setFillColor(GREEN)
    c.roundRect(1.5 * inch, 1.25 * inch, W - 3.0 * inch, 0.55 * inch, 0.27 * inch, stroke=0, fill=1)
    ctext(c, "+ printable letters, notes & certificate", W / 2, 1.44 * inch, ROUND, 15, white)


def welcome(c):
    page_border(c)
    ctext(c, "Welcome, Elf Helper!", W / 2, 9.55 * inch, DISPLAY, 40, RED)
    art.elf(c, 6.85 * inch, 6.6 * inch, 2.3 * inch, "wave", flip=True)
    st = ParagraphStyle("w", parent=S_BODY, fontSize=13, leading=19, spaceAfter=10)
    para(c, [
        "Every December, a little elf visits to keep an eye on things for Santa, and every night that elf "
        "gets up to something new. Coming up with 25 fresh ideas when you're already exhausted? That's "
        "where this guide comes in.",
        "Inside you'll find <b>one simple idea for each day</b>, with a supply list, quick setup steps and "
        "a <b>ready-to-cut note from your elf</b>. Most setups take 10 minutes or less and use things you "
        "already have at home.",
    ], 1.0 * inch, 6.1 * inch, 4.9 * inch, 3.1 * inch, st)
    c.setFont(ROUND, 18)
    c.setFillColor(GREEN_D)
    c.drawString(1.0 * inch, 5.6 * inch, "How to use this guide")
    tips = [
        "<b>Print the whole guide</b> at the start of the season, or just the page you need each night.",
        "<b>Check the shopping list</b> (p. 30) so you can grab everything in one trip.",
        "<b>Cut out the elf note</b> at the bottom of each page and leave it beside your elf.",
        "<b>Swap days around freely.</b> Busy night? Pick any page marked <i>Setup: 5 min</i>.",
        "<b>Use the calendar</b> (p. 29) to tick off each day, and look back on the memories.",
    ]
    st2 = ParagraphStyle("t", parent=S_BODY, fontSize=12.5, leading=18, leftIndent=18, bulletIndent=2, spaceAfter=7, bulletFontName=ROUND, bulletColor=RED)
    Frame(1.0 * inch, 1.3 * inch, W - 2.0 * inch, 4.1 * inch, 0, 0, 0, 0).addFromList(
        [Paragraph(t, st2, bulletText="\u2022") for t in tips], c)
    footer(c, 2)


def contents(c):
    page_border(c)
    ctext(c, "The 25 Days", W / 2, 9.6 * inch, DISPLAY, 42, GREEN)
    y = 8.95 * inch
    for i, d in enumerate(DAYS):
        col = 0 if i < 13 else 1
        row = i if i < 13 else i - 13
        x = 0.95 * inch + col * 3.55 * inch
        yy = y - row * 0.47 * inch
        c.setFillColor(RED if i % 2 == 0 else GREEN)
        c.circle(x + 0.17 * inch, yy + 0.06 * inch, 0.19 * inch, stroke=0, fill=1)
        ctext(c, str(i + 1), x + 0.17 * inch, yy + 0.005 * inch, ROUND, 11, white)
        c.setFont(ROUND_M, 13)
        c.setFillColor(INK)
        c.drawString(x + 0.5 * inch, yy, d[0])
        c.setFont(BODY, 9.5)
        c.setFillColor(SOFT)
        c.drawString(x + 0.5 * inch, yy - 0.18 * inch, f"p. {i + 4}  ·  {d[3]}")
    sections = [("Calendar tracker", 29), ("Shopping list", 30), ("Arrival letter", 31), ("Goodbye letter", 32),
                ("Elf notes to cut out", 33), ("Nice List certificate", 35)]
    c.setFillColor(CREAM)
    c.roundRect(0.85 * inch, 1.0 * inch, W - 1.7 * inch, 1.6 * inch, 0.15 * inch, stroke=0, fill=1)
    ctext(c, "Bonus printables", W / 2, 2.25 * inch, ROUND, 15, RED)
    for k, (t, p) in enumerate(sections):
        col, row = divmod(k, 3)
        x = 1.2 * inch + col * 3.55 * inch
        yy = 1.9 * inch - row * 0.3 * inch
        c.setFont(ROUND_M, 12)
        c.setFillColor(INK)
        c.drawString(x, yy, f"\u2022  {t}")
        c.setFillColor(SOFT)
        c.drawRightString(x + 2.9 * inch, yy, f"p. {p}")
    footer(c, 3)


def calendar(c):
    page_border(c)
    ctext(c, "My Elf Magic Calendar", W / 2, 9.6 * inch, DISPLAY, 38, RED)
    ctext(c, "Color in a box each morning after you find your elf!", W / 2, 9.2 * inch, ROUND_M, 13, SOFT)
    cols, bw, bh, g = 5, 1.36 * inch, 1.42 * inch, 0.08 * inch
    x0 = (W - cols * bw - (cols - 1) * g) / 2
    for i in range(25):
        r, k = divmod(i, cols)
        x = x0 + k * (bw + g)
        y = 8.85 * inch - (r + 1) * bh - r * g
        c.setStrokeColor(GREEN if (r + k) % 2 else RED)
        c.setLineWidth(1.6)
        c.roundRect(x, y, bw, bh, 0.12 * inch, stroke=1, fill=0)
        ctext(c, str(i + 1), x + 0.25 * inch, y + bh - 0.33 * inch, ROUND, 16, GREEN if (r + k) % 2 else RED)
        art.icon(c, DAYS[i][1], x + bw - 0.38 * inch, y + bh - 0.38 * inch, 0.42 * inch)
        c.setFont(BODY, 8.2)
        c.setFillColor(SOFT)
        words = DAYS[i][0]
        c.drawCentredString(x + bw / 2, y + 0.18 * inch, words if len(words) < 24 else words[:22] + "…")
    footer(c, 29)


def shopping(c):
    page_border(c)
    ctext(c, "Elf Supplies Shopping List", W / 2, 9.6 * inch, DISPLAY, 36, GREEN)
    ctext(c, "Most of this is already in your home. Tick what you have, then grab the rest in one trip.",
          W / 2, 9.2 * inch, ROUND_M, 11.5, SOFT)
    groups = [
        ("Pantry & treats", ["Hot cocoa mix", "Mini marshmallows", "Mini candy canes (10+)", "Goldfish crackers",
                             "Popcorn", "Flour", "Ready-made cookie dough", "Sprinkles / colored sugar",
                             "Rolled oats", "Two kinds of small candy", "Cucumber"]),
        ("Craft drawer", ["String or yarn", "Tape", "White & colored paper", "Kid-safe scissors",
                          "Dry-erase marker", "Pens & crayons", "Envelopes", "Wrapping paper", "Sticky notes"]),
        ("Around the house", ["Bowls & mugs", "Baking sheet / tray", "Washcloths & napkins", "White socks",
                              "Toilet paper rolls (3)", "Cotton balls", "Building blocks", "Toy cars",
                              "Stuffed animals", "Cookie cutters + rolling pin", "Small box (elf suitcase)"]),
    ]
    xs = [0.8 * inch, 3.3 * inch, 5.8 * inch]
    for (g, items), x in zip(groups, xs):
        c.setFillColor(RED)
        c.roundRect(x, 8.45 * inch, 2.3 * inch, 0.42 * inch, 0.21 * inch, stroke=0, fill=1)
        ctext(c, g, x + 1.15 * inch, 8.58 * inch, ROUND, 13, white)
        for k, it in enumerate(items):
            y = 8.0 * inch - k * 0.47 * inch
            c.setStrokeColor(GREEN)
            c.setLineWidth(1.3)
            c.roundRect(x + 0.05 * inch, y - 0.02 * inch, 0.18 * inch, 0.18 * inch, 0.04 * inch, stroke=1, fill=0)
            c.setFont(BODY, 10.5)
            c.setFillColor(INK)
            c.drawString(x + 0.35 * inch, y, it)
    art.elf(c, 7.0 * inch, 1.05 * inch, 1.6 * inch, "point", flip=True)
    footer(c, 30)


def letter(c, page, heading, body, sign):
    art.candy_stripe(c, 0, H - 0.3 * inch, W, 0.3 * inch, 10)
    art.candy_stripe(c, 0, 0, W, 0.3 * inch, 10)
    c.setFillColor(CREAM)
    c.roundRect(0.7 * inch, 0.8 * inch, W - 1.4 * inch, H - 1.55 * inch, 0.3 * inch, stroke=0, fill=1)
    c.setStrokeColor(GREEN)
    c.setLineWidth(2)
    c.roundRect(0.85 * inch, 0.95 * inch, W - 1.7 * inch, H - 1.85 * inch, 0.22 * inch, stroke=1, fill=0)
    for (x, y) in [(1.25, 9.7), (W / inch - 1.25, 9.7)]:
        art.holly(c, x * inch, y * inch, 34)
    ctext(c, "From the desk of the North Pole", W / 2, 9.65 * inch, ROUND_M, 12, SOFT)
    ctext(c, heading, W / 2, 8.85 * inch, DISPLAY, 46, RED)
    c.setFont(ROUND_M, 17)
    c.setFillColor(GREEN_D)
    c.drawString(1.4 * inch, 8.05 * inch, "Dear")
    c.setStrokeColor(SOFT)
    c.setLineWidth(0.8)
    c.line(2.0 * inch, 8.02 * inch, 5.0 * inch, 8.02 * inch)
    st = ParagraphStyle("lt", fontName=ROUND_M, fontSize=15, leading=24, textColor=INK, spaceAfter=10)
    para(c, body, 1.4 * inch, 3.3 * inch, W - 2.8 * inch, 4.5 * inch, st)
    ctext(c, sign, 2.7 * inch, 2.7 * inch, DISPLAY, 30, RED)
    c.setFont(ROUND_M, 12)
    c.setFillColor(SOFT)
    c.drawCentredString(2.7 * inch, 2.25 * inch, "elf name: ____________________")
    art.elf(c, 6.3 * inch, 1.15 * inch, 2.6 * inch, "wave", flip=True)
    c.setFont(ROUND_M, 9)
    c.setFillColor(SOFT)
    c.drawCentredString(W / 2, 0.45 * inch, str(page))


def notes_page(c, page, notes):
    ctext(c, "Elf Notes", W / 2, 10.3 * inch, DISPLAY, 34, GREEN)
    ctext(c, "Cut along the dashed lines. Blank cards are for your own messages!", W / 2, 9.95 * inch,
          ROUND_M, 11.5, SOFT)
    cw, chh = 3.55 * inch, 2.75 * inch
    xs = [(W - 2 * cw - 0.25 * inch) / 2, (W - 2 * cw - 0.25 * inch) / 2 + cw + 0.25 * inch]
    st = ParagraphStyle("nt", parent=S_NOTE, fontSize=14, leading=19)
    for i, t in enumerate(notes):
        r, k = divmod(i, 2)
        x = xs[k]
        y = 9.6 * inch - (r + 1) * chh - r * 0.2 * inch
        c.setFillColor(CREAM if (r + k) % 2 == 0 else MINT)
        c.setStrokeColor(RED)
        c.setLineWidth(1.2)
        c.setDash(5, 4)
        c.roundRect(x, y, cw, chh, 0.16 * inch, stroke=1, fill=1)
        c.setDash()
        art.holly(c, x + 0.35 * inch, y + chh - 0.3 * inch, 20)
        ctext(c, "From your elf", x + cw / 2, y + chh - 0.42 * inch, DISPLAY, 18, RED)
        if t:
            para(c, [t], x + 0.3 * inch, y + 0.25 * inch, cw - 0.6 * inch, chh - 0.9 * inch, st)
        else:
            c.setStrokeColor(HexColor("#C9B8A8"))
            c.setLineWidth(0.7)
            for L in range(4):
                c.line(x + 0.35 * inch, y + 1.55 * inch - L * 0.38 * inch, x + cw - 0.35 * inch,
                       y + 1.55 * inch - L * 0.38 * inch)
    c.setFont(ROUND_M, 9)
    c.setFillColor(SOFT)
    c.drawCentredString(W / 2, 0.35 * inch, str(page))


def certificate(c):
    c.setFillColor(GREEN)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    scatter_flakes(c, 0.2 * inch, 0.2 * inch, W - 0.2 * inch, H - 0.2 * inch, 30, HexColor("#4FA877"), 21, 6, 14)
    c.setFillColor(white)
    c.roundRect(0.7 * inch, 0.7 * inch, W - 1.4 * inch, H - 1.4 * inch, 0.35 * inch, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(3)
    c.roundRect(0.88 * inch, 0.88 * inch, W - 1.76 * inch, H - 1.76 * inch, 0.25 * inch, stroke=1, fill=0)
    c.setLineWidth(1)
    c.roundRect(0.98 * inch, 0.98 * inch, W - 1.96 * inch, H - 1.96 * inch, 0.2 * inch, stroke=1, fill=0)
    art.icon(c, "star", W / 2, 9.25 * inch, 0.9 * inch)
    ctext(c, "OFFICIAL", W / 2, 8.35 * inch, ROUND, 22, GREEN)
    ctext(c, "Nice List", W / 2, 7.25 * inch, DISPLAY, 90, RED)
    ctext(c, "CERTIFICATE", W / 2, 6.7 * inch, ROUND, 22, GREEN)
    ctext(c, "This certifies that", W / 2, 5.9 * inch, ROUND_M, 16, SOFT)
    c.setStrokeColor(INK)
    c.setLineWidth(1)
    c.line(2.0 * inch, 5.15 * inch, W - 2.0 * inch, 5.15 * inch)
    st = ParagraphStyle("ce", parent=S_NOTE, fontSize=16, leading=23, textColor=INK)
    para(c, ["has been kind, helpful and full of Christmas cheer, and is officially on Santa's "
             "<font color='#D94141'>Nice List</font> this year!"], 1.6 * inch, 3.6 * inch, W - 3.2 * inch,
         1.2 * inch, st)
    for x, lab in [(2.5 * inch, "Santa Claus"), (W - 2.5 * inch, "Elf on duty")]:
        c.line(x - 1.2 * inch, 2.55 * inch, x + 1.2 * inch, 2.55 * inch)
        ctext(c, lab, x, 2.25 * inch, ROUND_M, 12, SOFT)
    ctext(c, "Date: ______________", W / 2, 1.6 * inch, ROUND_M, 12, SOFT)
    art.holly(c, 1.45 * inch, 9.6 * inch, 36)
    art.holly(c, W - 1.45 * inch, 9.6 * inch, 36)


def thanks(c):
    page_border(c)
    art.elf(c, W / 2, 5.6 * inch, 3.0 * inch, "up")
    ctext(c, "Thank you!", W / 2, 4.75 * inch, DISPLAY, 52, RED)
    st = ParagraphStyle("ty", parent=S_BODY, fontSize=13, leading=19, alignment=TA_CENTER, textColor=SOFT,
                        spaceAfter=10)
    para(c, ["Thank you for bringing a little elf magic home with this guide. We hope it saves your evenings "
             "and makes some very happy mornings.",
             "If your family enjoyed it, a quick review helps our small shop more than you know.",
             f"<b>Your license:</b> this printable is for your own family to enjoy and print as often as you like. "
             f"Please don't share, upload or resell the file. Thank you for supporting a small shop! © 2026 {BRAND}."],
         1.5 * inch, 1.4 * inch, W - 3.0 * inch, 2.8 * inch, st)
    footer(c, 36)


# ------------------------------------------------------------------ build --
class FitCanvas(canvas.Canvas):
    """Draws the US Letter layout centred on another paper size (e.g. A4).
    Pages listed in `bgs` get their background colour extended to the paper edge."""

    def __init__(self, path, paper, bgs, **kw):
        super().__init__(path, pagesize=paper, **kw)
        self._paper, self._bgs, self._pg = paper, bgs, 1
        self._k = min(paper[0] / W, paper[1] / H)
        self._begin()

    def _begin(self):
        pw, ph = self._paper
        if self._pg in self._bgs:
            self.setFillColor(self._bgs[self._pg])
            self.rect(0, 0, pw, ph, stroke=0, fill=1)
        self.translate((pw - W * self._k) / 2, (ph - H * self._k) / 2)
        self.scale(self._k, self._k)

    def showPage(self):
        super().showPage()
        self._pg += 1
        self._begin()

    def save(self):
        self._code = []  # drop the transform queued for a page that will never be drawn
        super().save()


def build(paper="letter"):
    suffix = "US-Letter" if paper == "letter" else "A4"
    path = os.path.join(OUT, f"25-days-of-elf-magic-{suffix}.pdf")
    if paper == "letter":
        c = canvas.Canvas(path, pagesize=(W, H), pageCompression=1, initialFontName=BODY)
    else:
        from reportlab.lib.pagesizes import A4
        c = FitCanvas(path, A4, {1: RED, 35: GREEN}, pageCompression=1, initialFontName=BODY)
    c.setTitle(f"{TITLE}: {SUB}")
    c.setAuthor(BRAND)
    cover(c); c.showPage()                       # 1
    welcome(c); c.showPage()                     # 2
    contents(c); c.showPage()                    # 3
    for i, d in enumerate(DAYS):                 # 4-28
        day_page(c, i + 1, d)
        footer(c, i + 4)
        c.showPage()
    calendar(c); c.showPage()                    # 29
    shopping(c); c.showPage()                    # 30
    letter(c, 31, "I'm Here!", [
        "Hello from the North Pole! Santa has chosen me to be your very own Christmas elf this year. "
        "Every night I'll fly back to tell him about your day, and every morning I'll be somewhere new.",
        "There's just one rule: <b>please don't touch me</b>, or my magic might wear off! "
        "You can talk to me any time, though. I'm a very good listener.",
        "I can't wait for all the fun we're going to have!"], "Your elf,")
    c.showPage()
    letter(c, 32, "Goodbye for Now", [
        "Tonight I'm flying home with Santa on his sleigh. Being your elf has been the BEST job at the "
        "North Pole, and I'll tell Santa about every kind and helpful thing you did.",
        "Keep being kind, keep being you, and look for me again next December. "
        "I'll be counting the sleeps!",
        "Merry Christmas, and hugs from the North Pole!"], "Love, your elf")
    c.showPage()
    notes_page(c, 33, ["Good morning! I had the most magical night. Can you find where I'm hiding tomorrow?",
                       "Santa says you've been extra kind this week. Keep it up!",
                       "I told the reindeer all about you. Rudolph says hi!",
                       "Today's mission: give someone in your family a big hug.",
                       "", ""])
    c.showPage()
    notes_page(c, 34, ["Only a few sleeps until Christmas! Can you feel the magic?",
                       "Thank you for being so helpful today. That's Nice List behavior!",
                       "I'm a little bit sleepy from flying. Shhh... let me rest today!",
                       "Don't forget: no touching! My magic needs to stay strong.",
                       "", ""])
    c.showPage()
    certificate(c); c.showPage()                 # 35
    thanks(c); c.showPage()                      # 36
    c.save()
    return path


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        BRAND = sys.argv[1]
    for paper in ("letter", "a4"):
        print(build(paper))
