#!/usr/bin/env python3
"""Make the art for the Caged Soul, the named silver topaz ring (v1.3,
Nov 19).

A plain (Regular) silver band holding a small cage on its top: a round
silver base, six bars rising round a glowing soul (a topaz-gold orb,
pale at its heart) and bending in over it to a cap. The orb is two
octagonal prisms crossed, so it reads round from any side.

It writes:

- Rings/Ring_Caged_Soul.png: its texture, the plain silver ring
  texture (make_ring_art.item_texture) with the orb's regions in its
  free top half (a plain ring has no gem there);
- Rings/Ring_Caged_Soul.blockymodel: the held and dropped model;
- Icons/Items/MagicTreasures/MT_Ring_Caged_Soul.png: its icon.

Worn, it is a plain silver ring (JewelryWear's worn band with the
silver texture).

Usage (from the repo root):
    python tools/make_caged_soul_art.py --assets <Assets.zip> [--preview P]
"""
import argparse
import json
import math
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blocky_render  # noqa: E402
import make_brilliant_gem as brilliant  # noqa: E402
import make_ring_art as ring  # noqa: E402

ICON_ID = "MT_Ring_Caged_Soul"
MODEL = ring.RINGS_OUT / "Ring_Caged_Soul.blockymodel"
TEXTURE = ring.RINGS_OUT / "Ring_Caged_Soul.png"

# the soul, dark amber to its white heart
SOUL = [(120, 60, 8), (200, 120, 20), (245, 185, 50), (255, 228, 130),
        (255, 250, 225)]
ORB_FACE = (0, 0, 16, 16)
ORB_SIDE = (16, 0, 16, 8)

# in units: the base (across, tall), the orb (across), the cage's bars
# (count, radius, thickness, height above the base) and its cap
BASE = (4.8, 1.0)
ORB = 3.4
BARS, BAR_R, BAR_T, BAR_H = 6, 2.35, 0.5, 4.0
CAP = (2.2, 0.6)
LIFT = 0.06


def ramp(pal, t):
    t = max(0.0, min(1.0, t)) * (len(pal) - 1)
    i = min(int(t), len(pal) - 2)
    f = t - i
    return tuple(int(pal[i][c] + (pal[i + 1][c] - pal[i][c]) * f)
                 for c in range(3))


def put(im, x, y, c):
    im.putpixel((x, y), tuple(c) + (255,))


def texture(assets):
    im = ring.item_texture(assets, "Silver", None).convert("RGBA")
    for (x0, y0, w, h) in (ORB_FACE, ORB_SIDE):
        for v in range(h):
            for u in range(w):
                dx, dy = (u + 0.5) / w - 0.5, (v + 0.5) / h - 0.5
                r = math.hypot(dx, dy) / 0.5
                # bright at the heart, falling to amber at the edge, with
                # a faint swirl
                swirl = 0.08 * math.sin(6 * math.atan2(dy, dx) + 4 * r)
                put(im, x0 + u, y0 + v, ramp(SOUL, 1.15 - 0.6 * r + swirl))
    return im


def all_faces(region):
    lay = ring.layout(region)
    return {f: lay for f in ("front", "back", "left", "right", "top",
                             "bottom")}


def model():
    st = ring.STYLES["Regular"]
    m = ring.item_model("Regular", None)
    nodes = m["nodes"][0]["children"]
    top = st["r"] + st["t"]
    collar = {f: ring.layout(ring.METAL["collar_side"])
              for f in ("front", "back", "left", "right")}
    collar["top"] = collar["bottom"] = ring.layout(ring.METAL["collar_top"])
    bw, bh = BASE
    # the base: an octagon (two squares turned 45 degrees, the second a
    # LIFT taller so their tops don't share a plane)
    base_y = top + bh / 2 - 0.2
    for i, a in enumerate((0, math.pi / 4)):
        nodes.append(ring.box(2000 + i, f"Base_{i}",
                              (0, base_y + i * LIFT / 2, 0),
                              brilliant.quat_axis((0, 1, 0), a), (6, 3, 6),
                              (bw * 0.92, bh + i * LIFT, bw * 0.92), collar))
    floor = base_y + bh / 2
    # the soul: two octagonal prisms crossed, centred in the cage
    orb_y = floor + BAR_H / 2
    side = all_faces(ORB_SIDE)
    face = ring.layout(ORB_FACE)
    for i, (axis, a) in enumerate((((0, 1, 0), math.pi / 8),
                                   ((1, 0, 0), math.pi / 2))):
        faces = dict(side)
        faces["top"] = faces["bottom"] = face
        nodes.append(ring.box(2010 + i, f"Soul_{i}", (0, orb_y, 0),
                              brilliant.quat_axis(axis, a), (16, 8, 16),
                              (ORB * 0.82, ORB * (0.82 + 0.02 * i), ORB * 0.82),
                              faces))
    # the bars: upright, then leaning in at the top to the cap
    bar = all_faces(ring.METAL["prong"])
    for k in range(BARS):
        a = 2 * math.pi * (k + 0.5) / BARS
        cx, cz = math.cos(a), math.sin(a)
        upright = BAR_H * 0.7
        nodes.append(ring.box(2100 + 2 * k, f"Bar_{k}",
                              (cx * BAR_R, floor + upright / 2, cz * BAR_R),
                              (0, 0, 0, 1), (2, 4, 2),
                              (BAR_T, upright, BAR_T), bar))
        # the bend: from the bar's top in toward the cap, tilted
        lean = math.atan2(BAR_R - CAP[0] / 2, BAR_H * 0.3)
        mid_r = (BAR_R + CAP[0] / 2) / 2
        length = math.hypot(BAR_R - CAP[0] / 2, BAR_H * 0.3) + BAR_T
        # tilt about the horizontal axis at right angles to the bar's
        # direction, top toward the centre
        rot = brilliant.quat_axis((-cz, 0, cx), lean)
        nodes.append(ring.box(2101 + 2 * k, f"Bend_{k}",
                              (cx * mid_r, floor + BAR_H * 0.85, cz * mid_r),
                              rot, (2, 4, 2), (BAR_T, length, BAR_T), bar))
    cw, ch = CAP
    nodes.append(ring.box(2200, "Cap", (0, floor + BAR_H + ch / 2 - 0.1, 0),
                          brilliant.quat_axis((0, 1, 0), math.pi / 4),
                          (6, 3, 6), (cw, ch, cw), collar))
    nodes.append(ring.box(2201, "Cap_Knob", (0, floor + BAR_H + ch + 0.15, 0),
                          (0, 0, 0, 1), (2, 2, 2), (0.6, 0.5, 0.6), bar))
    return m


def icon_span():
    """make_ring_art's ring icon scale (the largest standard ring)."""
    return max(blocky_render.fit_span(
        str(ring.RINGS_OUT / (f"Ring_{s}" + ("_Set" if g else "")
                              + ".blockymodel")),
        str(ring.RINGS_OUT / "Ring_Gold_Ruby.png"), yaw=35, pitch=24)
        for s in ring.STYLES for g in (None, "x"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", required=True)
    ap.add_argument("--preview")
    a = ap.parse_args()
    texture(a.assets).save(TEXTURE)
    MODEL.write_text(json.dumps(model(), indent=2) + "\n",
                     encoding="utf-8", newline="\n")
    span = max(icon_span(), blocky_render.fit_span(str(MODEL), str(TEXTURE),
                                                   yaw=35, pitch=24))
    icon = blocky_render.render(str(MODEL), str(TEXTURE),
                                str(ring.ICON_OUT / f"{ICON_ID}.png"),
                                margin=4, pitch=24, yaw=35, span=span)
    print(f"Wrote {TEXTURE.name}, {MODEL.name} and {ICON_ID}.png")
    if a.preview:
        tiles = [Image.open(ring.ICON_OUT / "MT_Ring_Silver_Topaz.png"), icon]
        sheet = Image.new("RGBA", (2 * 260, 260), (55, 57, 66, 255))
        for i, t in enumerate(tiles):
            sheet.alpha_composite(t.convert("RGBA").resize((256, 256), Image.NEAREST),
                                  (i * 260 + 2, 2))
        sheet.save(a.preview)


if __name__ == "__main__":
    main()
