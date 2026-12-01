#!/usr/bin/env python3
"""Draws the Treasures Case page's panel frames and state chips (v1.3,
Nov 19), in the slate tones of vanilla's container lines, with the
case's gold as the one warm accent (as make_case_hasp_art does).

Outputs, in Common/UI/Custom/Pages/MagicTreasures (drawn at 2x):

- CasePanel@2x.png: a section's frame, 24 x 24 units, a 9-slice
  (Border: 8): a dark inset with a slate edge and a faint inner light;
- CasePanelHeader@2x.png: a section's title strip, 24 x 26 units,
  stretched sideways (HorizontalBorder: 8): a little lighter, with a
  gold line along its foot;
- CaseChip_Red@2x.png, CaseChip_Amber@2x.png: a small rounded pill,
  16 x 16 units, a 9-slice (Border: 5), for a worn slot's state
  (paused, out of charge);
- CaseSeg_Off@2x.png, CaseSeg_Green@2x.png, CaseSeg_Red@2x.png,
  CaseSeg_Gold@2x.png: one box of a segmented choice (Nov 20), 16 x 16
  units, a 9-slice (Border: 5): Off is a choice not taken, dim slate;
  the others a choice taken (a piece's spells on or paused, a
  setting's value).

Keep the sizes and borders in step with
MagicTreasures_JewelryCasePage.ui.

Usage (from the repo root): python tools/make_case_panel_art.py [--preview P]
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "src" / "main" / \
    "resources" / "Common" / "UI" / "Custom" / "Pages" / "MagicTreasures"

SS = 8        # drawn at 8 px per unit
SAVE = 2      # saved at 2 px per unit (@2x)

EDGE = (43, 53, 66, 255)           # vanilla's separator, #2b3542
INSET = (9, 13, 19, 170)
INNER_LIGHT = (70, 84, 104, 60)
HEADER = (24, 31, 42, 225)
GOLD = (232, 201, 106, 200)        # the case page's name colour, #e8c96a
SEGMENTS = {
    "Off": ((30, 38, 50, 230), (58, 70, 88, 255)),
    "Green": ((46, 120, 62, 240), (110, 200, 120, 255)),
    "Red": ((150, 44, 44, 240), (220, 100, 92, 255)),
    "Gold": ((128, 98, 40, 240), (232, 201, 106, 255)),
}
CHIPS = {
    "Red": ((150, 44, 44, 235), (214, 92, 86, 255)),
    "Amber": ((150, 100, 30, 235), (226, 168, 72, 255)),
}


def save(im, name, w, h):
    im.resize((w * SAVE, h * SAVE), Image.LANCZOS).save(OUT / name)
    return im


def u(*v):
    return [x * SS for x in v]


def panel():
    w = h = 24
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(u(0, 0, w, h), radius=3 * SS, fill=EDGE)
    d.rounded_rectangle(u(1, 1, w - 1, h - 1), radius=2.5 * SS, fill=INSET)
    # a faint light just inside the top edge
    d.line(u(3, 1.6, w - 3, 1.6), fill=INNER_LIGHT, width=int(0.6 * SS))
    return save(im, "CasePanel@2x.png", w, h)


def header():
    w, h = 24, 26
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # rounded at the top to sit inside the panel's corners
    d.rounded_rectangle(u(1, 1, w - 1, h + 4), radius=2.5 * SS, fill=HEADER)
    d.rectangle(u(1, h - 1.2, w - 1, h), fill=GOLD)
    return save(im, "CasePanelHeader@2x.png", w, h)


def segment(name, fill, rim):
    w = h = 16
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(u(0, 0, w, h), radius=3 * SS, fill=rim)
    d.rounded_rectangle(u(1, 1, w - 1, h - 1), radius=2.4 * SS, fill=fill)
    # a faint light along the top, like vanilla's buttons
    d.line(u(3, 2, w - 3, 2), fill=(255, 255, 255, 40), width=int(0.6 * SS))
    return save(im, f"CaseSeg_{name}@2x.png", w, h)


def chip(name, fill, rim):
    w = h = 16
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(u(0, 0, w, h), radius=5 * SS, fill=rim)
    d.rounded_rectangle(u(1, 1, w - 1, h - 1), radius=4 * SS, fill=fill)
    return save(im, f"CaseChip_{name}@2x.png", w, h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview")
    a = ap.parse_args()
    tiles = ([panel(), header()] + [chip(n, f, r) for n, (f, r) in CHIPS.items()]
             + [segment(n, f, r) for n, (f, r) in SEGMENTS.items()])
    print("Wrote CasePanel, CasePanelHeader, CaseChip_" + ", CaseChip_".join(CHIPS)
          + " and CaseSeg_" + ", CaseSeg_".join(SEGMENTS))
    if a.preview:
        sheet = Image.new("RGBA", (len(tiles) * 230, 240), (31, 40, 54, 255))
        for i, t in enumerate(tiles):
            sheet.alpha_composite(t.resize((t.width, t.height)), (i * 230 + 10, 10))
        sheet.save(a.preview)


if __name__ == "__main__":
    main()
