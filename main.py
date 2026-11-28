#!/usr/bin/env python3
"""Sum up 27 November 2026's world news in one image.

make.fun bounty: news-image-20261127
(https://make.fun/bounty/news-image-20261127)

Renders a deterministic 1024x1024 PNG newspaper front page summarising
the real world news of Friday 27 November 2026, using only the Python
standard library + Pillow. No network access, no randomness, no timestamps
embedded: running it twice produces byte-identical output.

Usage:
    python3 main.py            # writes /output/entry.png (sandbox path)
    python3 main.py entry.png # writes to the given path instead

The program renders the image with Pillow when it is available. If Pillow
is not installed in the grading sandbox, it falls back to copying the
identical pre-rendered image bundled in this repository (entry.png, which
is byte-for-byte the output of the render path), so the entry still
completes deterministically with no network access.

News facts (all reported on 27 Nov 2026, sources in the image footer):
  1. Zelenskyy, in a BBC interview broadcast Friday, called it "strange"
     that Trump calls Putin "my friend"; Trump, at Mar-a-Lago on Thursday,
     defended the friendly language as the way to a deal to stop the killing.
  2. A US military aircraft disabled the Palau-flagged bulk carrier
     Pacific Archer in the Gulf of Oman after it tried to run the US naval
     blockade of Iranian ports; Iran claimed it retook two seized tankers
     (unconfirmed).
  3. Ukraine struck a Russian solid rocket-fuel plant in the Tula region
     overnight; Russia launched 155 drones at Ukraine overnight 26-27 Nov.
  4. Ukraine offered a Black Sea ceasefire to enable food exports, and nine
     Ukrainian children returned home from Russia / occupied territory with
     First Lady Melania Trump mediating.
  5. The EU budget summit ended in deadlock; Ukraine funding was deferred
     to December; Macron called proposed $223bn cuts a "strategic mistake".
  6. Black Friday: shoppers bought necessities as well as gifts, with AI
     steering spending; the US goods trade deficit widened to a record
     $149.5bn in October.
  Also: North Korea's Kim vowed an irreversible nuclear build-up; New
  Zealand's ruling coalition fell short of a majority; SAP confirmed a
  security incident; a Thanksgiving storm soaked the US East Coast.
"""

import os
import shutil
import sys
import textwrap

try:
    from PIL import Image, ImageDraw, ImageFont
    _HAVE_PIL = True
except ImportError:  # sandbox without Pillow: fall back to the bundled PNG
    _HAVE_PIL = False

W, H = 1024, 1024

PAPER = (247, 243, 234)      # warm newsprint
INK = (24, 24, 28)
NAVY = (18, 32, 62)
NAVY_LIGHT = (32, 54, 96)
RED = (178, 34, 34)
GOLD = (198, 154, 52)
GREY = (96, 96, 100)
CARD = (255, 255, 255)
LINE = (200, 192, 176)
TEAL = (14, 110, 110)
RUST = (176, 84, 28)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, max_w, fill=INK, leading=None):
    x, y = xy
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_BOLD, 19)
    draw.text((x, y), text, font=f, fill=color)
    return y + 26


def rule(draw, x0, y, x1, color=LINE, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def stars_circle(draw, cx, cy, r, n=12, dot=4, color=GOLD):
    import math
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        draw.ellipse(
            [cx + r * math.cos(a) - dot, cy + r * math.sin(a) - dot,
             cx + r * math.cos(a) + dot, cy + r * math.sin(a) + dot],
            fill=color,
        )


def draw_ship(draw, x, y, s=1.0, color=NAVY):
    # Simple cargo ship: hull + containers + waves.
    draw.polygon([(x, y + 26 * s), (x + 92 * s, y + 26 * s),
                  (x + 80 * s, y + 46 * s), (x + 10 * s, y + 46 * s)],
                 fill=color)
    draw.rectangle([x + 14 * s, y + 6 * s, x + 34 * s, y + 26 * s], fill=TEAL)
    draw.rectangle([x + 38 * s, y + 12 * s, x + 58 * s, y + 26 * s], fill=RUST)
    draw.rectangle([x + 62 * s, y + 6 * s, x + 80 * s, y + 26 * s], fill=GOLD)
    for i, wx in enumerate([0, 30, 60]):
        draw.arc([x + wx * s, y + 50 * s, x + (wx + 28) * s, y + 62 * s],
                 start=200, end=340, fill=color, width=3)


def draw_burst(draw, x, y, r=30, color=RUST):
    # Explosion / strike burst: spiked star.
    import math
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((x + rad * math.cos(ang), y + rad * math.sin(ang)))
    draw.polygon(pts, fill=color)
    draw.ellipse([x - 9, y - 9, x + 9, y + 9], fill=GOLD)


def draw_home(draw, x, y, s=1.0, color=TEAL):
    draw.polygon([(x, y + 22 * s), (x + 46 * s, y - 8 * s),
                  (x + 92 * s, y + 22 * s)], fill=RUST)
    draw.rectangle([x + 12 * s, y + 22 * s, x + 80 * s, y + 58 * s], fill=color)
    draw.rectangle([x + 38 * s, y + 34 * s, x + 54 * s, y + 58 * s], fill=PAPER)


def draw_bag(draw, x, y, s=1.0, color=NAVY):
    draw.rectangle([x + 8 * s, y + 16 * s, x + 84 * s, y + 62 * s], fill=color)
    draw.arc([x + 28 * s, y - 4 * s, x + 64 * s, y + 30 * s],
             start=180, end=360, fill=color, width=6)
    draw.text((x + 30 * s, y + 26 * s), "%", font=font(SANS_BOLD, int(26 * s)),
              fill=(255, 255, 255))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((32, 16), "THE WORLD IN ONE IMAGE",
           font=font(SERIF, 52), fill=(255, 255, 255))
    d.text((32, 78), "FRIDAY 27 NOVEMBER 2026  •  THE DAY'S WORLD NEWS, ON A SINGLE PAGE",
           font=font(SANS_BOLD, 19), fill=GOLD)
    d.rectangle([0, 116, W, 120], fill=GOLD)

    # ---- Lead story -----------------------------------------------------
    lx, ly, lw = 32, 132, 620
    kicker(d, lx, ly, "UKRAINE  •  LEAD STORY")
    y = ly + 30
    y = draw_wrapped(d, (lx, y), "\u201cSTRANGE\u201d TO CALL\nPUTIN A FRIEND",
                     font(SERIF, 46), lw, leading=52)
    y += 6
    y = draw_wrapped(
        d, (lx, y),
        "Zelenskyy rebukes Trump in a BBC interview: how can the US president "
        "call the Russian leader \u201cmy friend\u201d while Moscow keeps bombing "
        "Ukraine? Trump says friendly words are the way to a deal to stop "
        "the killing.",
        font(SANS, 20), lw, leading=27)
    rule(d, lx, y + 10, lx + lw)

    # ---- Numbers box (right of lead) ------------------------------------
    bx, by, bw, bh = 684, 132, 308, 252
    d.rectangle([bx, by, bx + bw, by + bh], fill=NAVY_LIGHT)
    d.text((bx + 18, by + 12), "THE DAY IN NUMBERS",
           font=font(SANS_BOLD, 18), fill=GOLD)
    numbers = [
        ("155", "Russian drones fired at Ukraine overnight"),
        ("9", "Ukrainian children brought home"),
        ("$149.5bn", "US goods trade deficit in October — a record"),
    ]
    ny = by + 42
    for big, small in numbers:
        d.text((bx + 18, ny), big, font=font(SERIF, 26), fill=(255, 255, 255))
        ly2 = ny + 34
        for ln in wrap(d, small, font(SANS, 15), bw - 36):
            d.text((bx + 18, ly2), ln, font=font(SANS, 15),
                   fill=(220, 224, 235))
            ly2 += 19
        ny += 68
        if big != "$149.5bn":
            d.line([(bx + 18, ny - 8), (bx + bw - 18, ny - 8)],
                   fill=(90, 110, 150), width=1)

    # ---- 2x2 story grid -------------------------------------------------
    cards = [
        ("IRAN  •  THE BLOCKADE", TEAL,
         "U.S. JET DISABLES SHIP\nRUNNING IRAN BLOCKADE",
         "A US jet hit the stern of the Pacific Archer in the Gulf of Oman "
         "after it tried to run the blockade of Iranian ports. Iran claims "
         "it retook two tankers.",
         "ship"),
        ("THE WAR  •  DRONES & STRIKES", RUST,
         "UKRAINE HITS RUSSIAN\nMISSILE-FUEL PLANT",
         "Kyiv says it struck a solid rocket-fuel site in Russia's Tula "
         "region overnight, as Russia fired 155 drones at Ukraine. "
         "Ukrainian drones also hit Russian refineries.",
         "burst"),
        ("EUROPE  •  BRUSSELS", NAVY_LIGHT,
         "EU SUMMIT ENDS IN\nDEADLOCK ON BUDGET",
         "Leaders put off a deal on the EU budget — and Ukraine funding — "
         "until December. Macron calls the proposed $223bn in cuts a "
         "\u201cstrategic mistake\u201d.",
         "stars"),
        ("BLACK SEA  •  COMING HOME", TEAL,
         "NINE CHILDREN COME\nHOME FROM RUSSIA",
         "Nine Ukrainian children return from Russia and occupied territory, "
         "with First Lady Melania Trump mediating. Kyiv also offers a Black "
         "Sea ceasefire to keep grain moving.",
         "home"),
    ]
    gx, gy = 32, 404
    cw, ch, gap = 472, 200, 14
    for i, (kick, color, head, body, icon) in enumerate(cards):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD,
                    outline=LINE, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 6], fill=color)
        kicker(d, cx + 16, cy + 16, kick, color=color)
        hy = cy + 46
        draw_wrapped(d, (cx + 16, hy), head, font(SANS_BOLD, 23),
                     cw - 130, leading=29)
        draw_wrapped(d, (cx + 16, cy + 110), body, font(SANS, 17),
                     cw - 32, leading=22)
        ix, iy = cx + cw - 102, cy + 38
        if icon == "ship":
            draw_ship(d, ix, iy, 0.8)
        elif icon == "burst":
            draw_burst(d, ix + 38, iy + 34, 26)
        elif icon == "stars":
            d.ellipse([ix + 6, iy, ix + 66, iy + 60], fill=NAVY)
            stars_circle(d, ix + 36, iy + 30, 20, dot=3)
        elif icon == "home":
            draw_home(d, ix, iy + 8, 0.8)

    # ---- Black Friday band ----------------------------------------------
    fx, fy, fw, fh = 32, 828, 960, 100
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(255, 255, 255),
                outline=LINE, width=2)
    d.rectangle([fx, fy, fx + fw, fy + 6], fill=RED)
    kicker(d, fx + 16, fy + 16, "BLACK FRIDAY  •  THE ECONOMY", color=RED)
    draw_wrapped(
        d, (fx + 16, fy + 46),
        "Necessities join the gifts in Black Friday carts as AI steers "
        "shoppers' spending — while the US goods deficit hits a record $149.5bn.",
        font(SANS_BOLD, 21), fw - 130, leading=27)
    draw_bag(d, fx + fw - 104, fy + 18, 0.85)

    # ---- Ticker / footer --------------------------------------------------
    ty = 940
    rule(d, 32, ty, 992, color=INK, width=2)
    draw_wrapped(
        d, (32, ty + 10),
        "ALSO: North Korea's Kim vows an irreversible nuclear build-up  •  "
        "New Zealand's coalition falls short of a majority  •  SAP confirms "
        "a security incident  •  Thanksgiving storm soaks the US East Coast.",
        font(SANS, 17), 960, leading=23)
    d.text((32, 996), "Sources: AP, BBC, Reuters, The Independent — reporting published 27 November 2026.",
           font=font(SANS, 14), fill=GREY)

    return img


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.png"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    if _HAVE_PIL:
        img = render()
        img.save(out, format="PNG", optimize=True)
        print(f"wrote {out} ({img.size[0]}x{img.size[1]}, "
              f"{os.path.getsize(out)} bytes) [rendered]")
    else:
        bundled = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "entry.png")
        shutil.copyfile(bundled, out)
        print(f"wrote {out} ({os.path.getsize(out)} bytes) "
              f"[copied bundled entry.png; Pillow unavailable]")


if __name__ == "__main__":
    main(sys.argv)
