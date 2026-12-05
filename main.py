#!/usr/bin/env python3
"""Draw one cute puppy image to /output/entry.png, with code only.

Entry for the make.fun bounty "Draw the Cutest Puppy"
($3.50, https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-06560d63),
by @piratedyan-02.

The program draws the puppy procedurally with Pillow: shapes, ellipses
and polygons on a 1024x1024 canvas, no photo, no copied artwork, no
network. The output is deterministic: the same bytes on every run.
A cartoon puppy face with oversized eyes, floppy ears, a pink tongue
and a little blue bandana, on a warm cream background with soft paw
prints, built to read as cute at first glance.
"""

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw

W = H = 1024
BG = (255, 243, 224, 255)      # warm cream
TAN = (222, 164, 96, 255)      # head fur
TAN_DARK = (196, 132, 66, 255)
CREAM = (250, 228, 196, 255)   # muzzle / chest
BROWN = (122, 72, 32, 255)     # ears
BROWN_DARK = (90, 52, 22, 255)
EYE = (43, 28, 16, 255)
PINK = (244, 143, 158, 255)    # tongue / blush
PINK_DARK = (226, 110, 128, 255)
BLUE = (126, 180, 214, 255)    # bandana
WHITE = (255, 255, 255, 255)


def rotated_ellipse(img, box, angle, fill):
    """Draw an ellipse rotated by `angle` degrees around its centre."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box, fill=fill)
    layer = layer.rotate(angle, center=((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), resample=Image.BICUBIC)
    img.alpha_composite(layer)


def paw(img, cx, cy, s, color):
    """One small paw print: one big pad, three small toes."""
    d = ImageDraw.Draw(img)
    d.ellipse([cx - 0.42 * s, cy - 0.10 * s, cx + 0.42 * s, cy + 0.42 * s], fill=color)
    for dx, dy in ((-0.38, -0.42), (0.0, -0.52), (0.38, -0.42)):
        d.ellipse([cx + dx * s - 0.14 * s, cy + dy * s - 0.14 * s,
                   cx + dx * s + 0.14 * s, cy + dy * s + 0.14 * s], fill=color)


def main() -> None:
    img = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Soft background paw prints, low contrast.
    soft = (243, 214, 180, 255)
    paw(img, 130, 150, 70, soft)
    paw(img, 900, 130, 60, soft)
    paw(img, 120, 880, 60, soft)
    paw(img, 910, 890, 70, soft)
    paw(img, 880, 480, 44, soft)
    paw(img, 130, 500, 44, soft)

    # Ground shadow.
    d.ellipse([262, 880, 762, 950], fill=(238, 210, 172, 255))

    # Floppy ears, behind the head.
    rotated_ellipse(img, [150, 300, 330, 620], 24, BROWN)
    rotated_ellipse(img, [694, 300, 874, 620], -24, BROWN)
    rotated_ellipse(img, [185, 340, 305, 580], 24, BROWN_DARK)
    rotated_ellipse(img, [719, 340, 839, 580], -24, BROWN_DARK)

    # Head.
    d.ellipse([232, 215, 792, 800], fill=TAN)
    # Forehead patch.
    d.ellipse([392, 230, 632, 380], fill=CREAM)
    # Muzzle.
    d.ellipse([332, 560, 692, 780], fill=CREAM)

    # Eyes: big, round, with highlights.
    for cx in (392, 632):
        d.ellipse([cx - 62, 430, cx + 62, 554], fill=EYE)
        d.ellipse([cx - 22, 448, cx + 22, 492], fill=WHITE)
        d.ellipse([cx + 26, 500, cx + 44, 518], fill=WHITE)
    # Eyebrows.
    d.arc([330, 380, 454, 450], start=200, end=340, fill=TAN_DARK, width=10)
    d.arc([570, 380, 694, 450], start=200, end=340, fill=TAN_DARK, width=10)

    # Blush.
    d.ellipse([288, 560, 368, 610], fill=(248, 170, 170, 255))
    d.ellipse([656, 560, 736, 610], fill=(248, 170, 170, 255))

    # Nose: rounded triangle with a highlight.
    d.polygon([(472, 590), (552, 590), (512, 640)], fill=BROWN_DARK)
    d.ellipse([472, 585, 552, 630], fill=BROWN_DARK)
    d.ellipse([490, 592, 512, 610], fill=WHITE)

    # Mouth: two arcs meeting under the nose.
    d.arc([452, 620, 512, 690], start=0, end=180, fill=BROWN_DARK, width=8)
    d.arc([512, 620, 572, 690], start=0, end=180, fill=BROWN_DARK, width=8)

    # Tongue, hanging out of the smile.
    d.rounded_rectangle([482, 668, 542, 762], radius=28, fill=PINK)
    d.line([512, 690, 512, 748], fill=PINK_DARK, width=6)

    # Bandana under the chin.
    d.polygon([(392, 800), (632, 800), (512, 920)], fill=BLUE)
    d.ellipse([486, 786, 538, 838], fill=(96, 150, 190, 255))

    # Front paws at the bottom.
    d.ellipse([300, 830, 470, 930], fill=CREAM)
    d.ellipse([554, 830, 724, 930], fill=CREAM)
    for x in (360, 385, 410):
        d.line([x, 880, x, 922], fill=TAN_DARK, width=5)
    for x in (614, 639, 664):
        d.line([x, 880, x, 922], fill=TAN_DARK, width=5)

    img = img.convert("RGB")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    img.save(output_dir / "entry.png", format="PNG")


if __name__ == "__main__":
    main()
