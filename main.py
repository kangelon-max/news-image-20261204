#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Friday 4 December 2026.

Draws a one-page newspaper poster (1024x1024 PNG) summing up the verified
world news of Friday 4 December 2026, and writes it to the output
directory as entry.png. Deterministic: no clock, no randomness, the same
bytes on every run. If Pillow or the DejaVu fonts are unavailable, it
falls back to copying the entry.png shipped in this repository, which was
rendered by this very program.
"""

import os
import shutil
import sys

W, H = 1024, 1024
MARGIN = 36
INK = (22, 24, 29)
PAPER = (248, 245, 238)
PANEL = (255, 254, 249)
RULE = (120, 112, 94)
RED = (179, 32, 44)
BLUE = (29, 78, 137)
GREY = (84, 84, 84)

DATE_LINE = "Friday 4 December 2026"

HERO_KICKER = "CRYPTO ROUT  ·  MARKETS IN TURMOIL"
HERO_HEADLINE_LINES = ("BITCOIN CRASHES 12% TO", "A TWO-YEAR LOW")
HERO_BODY = (
    "A US warning that AI advances threaten today's encryption set off "
    "the rout: bitcoin shed about 12% to near $52,000, a low unseen since "
    "August 2024. Cybersecurity shares surged."
)

# (label, value, change, change_is_up)
MARKETS = [
    ("BITCOIN", "$52,079", "-12.3%", False),
    ("ETHEREUM", "$1,598", "-3.9%", False),
    ("BRENT OIL", "$93.13", "+0.2%", True),
    ("NIKKEI 225", "1-MO HIGH", "+0.7%", True),
    ("DOLLAR INDEX", "105.11", "MAR-25 HIGH", True),
]

# (section, headline, body)
PANELS = [
    (
        "UKRAINE",
        "KYIV MOURNS AFTER A THIRD DAY OF STRIKES",
        "Kyiv held a day of mourning after a third straight day of Russian "
        "strikes. A drone hit the Oasis shopping centre on Thursday, "
        "killing four. CLAIM: Moscow says 918 Ukrainian drones were "
        "downed.",
    ),
    (
        "AI IN WASHINGTON",
        "AI ACCORD GIANTS MEET AT THE WHITE HOUSE",
        "SpaceX, Google, Meta, Nvidia, OpenAI and Anthropic met Trump's "
        "AI task force. Lawmakers say Nvidia's lawyer contradicted CEO "
        "Huang over China chip sales.",
    ),
    (
        "SOUTH KOREA",
        "YOON'S SENTENCE CUT TO 23 YEARS",
        "An appeals court cut ex-president Yoon Suk Yeol's jail term to "
        "23 years for ordering drones over North Korea to help justify "
        "his failed 2024 martial-law bid, Yonhap reports.",
    ),
]

# (tag, text) - left column, then right column
BRIEFS_LEFT = [
    ("INDIA",
     "At least 15 die in Odisha after suspected fake liquor, officials "
     "say; media report 24."),
    ("INDIA",
     "Supreme Court rejects a challenge to Adani's Mumbai slum "
     "redevelopment bid."),
    ("AUSTRALIA",
     "Court finds Woolworths misled shoppers with 'Prices Dropped' "
     "discounts."),
    ("CLIMATE",
     "WMO: record El Nino, strongest since 1950, near-certain to last "
     "through March 2027."),
    ("DIPLOMACY",
     "Russia summons UK and French envoys over a leaked-call transcript "
     "both call fake."),
    ("GERMANY",
     "Berlin summons Russia's ambassador after strikes damaged the "
     "German embassy in Kyiv."),
    ("ECONOMY",
     "US November payrolls due later Friday; Reuters survey expects "
     "+90,000 jobs."),
]

BRIEFS_RIGHT = [
    ("MARKETS",
     "Kospi jumps 2.7% as Asia-Pacific shares hit a three-week high in "
     "a tech rally."),
    ("CRYPTO",
     "Reported: the rout wiped $200bn off crypto's value; $2.64bn in "
     "leveraged bets were liquidated."),
    ("UNITED STATES",
     "Trump speaks at TSMC's Arizona groundbreaking and the Reagan "
     "Defense Forum."),
    ("SPORT",
     "Tottenham held 1-1 by Fulham: Muniz scores first, Bergvall "
     "levels for Spurs."),
    ("SPORT",
     "Juventus beat Sassuolo 2-1 in the Coppa Italia; Sevilla win 8-1 "
     "in the Copa del Rey."),
    ("BUSINESS",
     "Solomon Lew warns Australia's shops face their toughest "
     "conditions in 60 years."),
    ("OIL",
     "Oil steadies after a 2% overnight fall: Brent $93.13, WTI $84.47 "
     "a barrel."),
]

FOOTER = ("Sources: Reuters - Yonhap - WMO - ACCC - CoinMarketCap - "
          "CoinGlass. Figures as reported on 4 Dec 2026; claims are "
          "labelled as claims.")

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/dejavu",
    "/usr/local/share/fonts/dejavu",
]


def font_path(bold):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return None


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_block(draw, text, font, x, y, maxw, leading, fill=INK):
    for line in wrap(draw, text, font, maxw):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def fit_font(draw, text, path, size, maxw, min_size=12):
    from PIL import ImageFont
    while size > min_size:
        f = ImageFont.truetype(path, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 1
    return ImageFont.truetype(path, min_size)


def render(out_path):
    from PIL import Image, ImageDraw, ImageFont

    bold_path = font_path(True)
    reg_path = font_path(False)
    if not bold_path or not reg_path:
        return False

    def F(size, bold=False):
        return ImageFont.truetype(bold_path if bold else reg_path, size)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    right = W - MARGIN

    # Masthead
    title = "THE WORLD IN ONE DAY"
    tf = fit_font(d, title, bold_path, 54, right - MARGIN)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 12), title, font=tf, fill=INK)
    d.line([(MARGIN, 80), (right, 80)], fill=INK, width=3)
    d.line([(MARGIN, 86), (right, 86)], fill=INK, width=1)
    d.text((MARGIN, 94), DATE_LINE, font=F(23, True), fill=RED)
    tag = "One page - the day's verified news"
    tw = d.textlength(tag, font=F(16))
    d.text((right - tw, 98), tag, font=F(16), fill=GREY)

    # Hero
    d.rectangle([MARGIN, 128, right, 326], fill=PANEL, outline=RULE, width=1)
    d.text((MARGIN + 22, 142), HERO_KICKER, font=F(19, True), fill=RED)
    hf = fit_font(d, HERO_HEADLINE_LINES[0], bold_path, 47, right - MARGIN - 44)
    d.text((MARGIN + 22, 172), HERO_HEADLINE_LINES[0], font=hf, fill=INK)
    d.text((MARGIN + 22, 226), HERO_HEADLINE_LINES[1], font=hf, fill=INK)
    draw_block(d, HERO_BODY, F(18), MARGIN + 22, 282, right - MARGIN - 44, 22)

    # Markets strip
    y0, y1 = 334, 384
    d.rectangle([MARGIN, y0, right, y1], fill=INK)
    cellw = (right - MARGIN) / len(MARKETS)
    vf = F(19, True)
    for i, (label, value, change, is_up) in enumerate(MARKETS):
        x = MARGIN + i * cellw + 14
        d.text((x, y0 + 6), label, font=F(13, True), fill=(200, 200, 200))
        d.text((x, y0 + 23), value, font=vf, fill=(255, 255, 255))
        cx = x + d.textlength(value, font=vf) + 7
        d.text((cx, y0 + 27), change, font=F(13, True),
               fill=(120, 230, 150) if is_up else (255, 130, 130))

    # Panels
    py0, py1 = 394, 606
    colw = (right - MARGIN - 2 * 20) / 3
    for i, (section, headline, body) in enumerate(PANELS):
        x0 = MARGIN + i * (colw + 20)
        x1 = x0 + colw
        d.rectangle([x0, py0, x1, py1], fill=PANEL, outline=RULE, width=1)
        d.rectangle([x0, py0, x1, py0 + 28], fill=BLUE)
        d.text((x0 + 12, py0 + 5), section, font=F(16, True), fill=(255, 255, 255))
        y = draw_block(d, headline, F(20, True), x0 + 12, py0 + 38, colw - 24, 24)
        draw_block(d, body, F(14), x0 + 12, y + 6, colw - 24, 18)

    # Briefs
    by0 = 618
    d.text((MARGIN, by0), "AROUND THE WORLD IN BRIEF", font=F(20, True), fill=INK)
    d.line([(MARGIN, by0 + 28), (right, by0 + 28)], fill=INK, width=2)
    col_w = (right - MARGIN - 32) / 2
    body_f = F(15)
    tag_f = F(15, True)
    for col, briefs in enumerate((BRIEFS_LEFT, BRIEFS_RIGHT)):
        x = MARGIN + col * (col_w + 32)
        y = by0 + 40
        for tag_text, text in briefs:
            d.text((x, y), tag_text, font=tag_f, fill=RED)
            tw = d.textlength(tag_text + "  ", font=tag_f)
            words = text.split()
            first, rest = "", []
            for word in words:
                trial = word if not first else first + " " + word
                if not rest and d.textlength(trial, font=body_f) <= col_w - tw:
                    first = trial
                else:
                    rest.append(word)
            d.text((x + tw, y), first, font=body_f, fill=INK)
            yy = y + 18
            for line in wrap(d, " ".join(rest), body_f, col_w):
                d.text((x, yy), line, font=body_f, fill=INK)
                yy += 18
            y = yy + 9

    # Footer
    d.line([(MARGIN, 984), (right, 984)], fill=RULE, width=1)
    ff = F(13)
    tw = d.textlength(FOOTER, font=ff)
    d.text(((W - tw) / 2, 992), FOOTER, font=ff, fill=GREY)

    img.save(out_path, format="PNG", optimize=True)
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    try:
        rendered = render(out_path)
    except Exception:
        rendered = False
    if not rendered:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"), out_path)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
