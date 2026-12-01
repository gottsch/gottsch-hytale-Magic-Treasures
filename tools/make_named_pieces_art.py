#!/usr/bin/env python3
"""Make the art for three named pieces (v1.3, Nov 20): the Sunstone
ring, the Dragonscale Bracer and the Feather Charm.

Each reuses a generated piece's model (make_ring_art, make_bracer_art,
make_necklace_art) and texture, and adds its own boxes:

- Sunstone (gold, topaz, ring): a plain gold band with a larger topaz,
  ringed by a sunburst of twelve gold rays of two lengths, lying out
  from the collar and tilted up a little;
- Dragonscale Bracer (gold, ruby, Great): the Great set cuff, its band
  painted with small red scales, and two rows of large overlapping
  scale plates round it, each tilted out at its lower edge, leaving
  room round the ruby;
- Feather Charm (silver, necklace): the plain silver necklace with its
  medallion swapped for a feather: a shaft, slanted barbs tapering to
  its tip, and silver wire bound round its quill;

It writes, for each (the texture in Rings/, as every piece's):

- Rings/Ring_<Name>.png: its texture, the generated piece's with its
  own regions in the space the gem leaves free (x 32-63 of rows 16-31);
- Rings/Necklaces/Bracers/<Type>_<Name>.blockymodel: its model;
- Icons/Items/MagicTreasures/MT_<Type>_<Name>.png: its icon, at the
  scale of its type's other icons.

Worn: the Dragonscale's texture holds its scales at the band's regions,
so it is worn scaled (JewelryWear.NAMED_WORN_TEXTURE); the others are
worn as their base piece.

Usage (from the repo root):
    python tools/make_named_pieces_art.py --assets <Assets.zip> [--preview P]
"""
import argparse
import copy
import json
import math
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blocky_render  # noqa: E402
import make_bracer_art as bracer  # noqa: E402
import make_brilliant_gem as brilliant  # noqa: E402
import make_necklace_art as necklace  # noqa: E402
import make_ring_art as ring  # noqa: E402

FACES = ("front", "back", "left", "right", "top", "bottom")

# the free texture space (x 32-63, rows 16-31)
RAY = (32, 16, 4, 8)
SCALE = (36, 16, 8, 8)
SCALE_EDGE = (44, 16, 4, 4)
FEATHER = (32, 16, 8, 8)
SHAFT = (40, 16, 4, 8)

DRAGON = [(70, 10, 12), (120, 20, 20), (170, 38, 30), (210, 74, 46),
          (240, 140, 90)]
WHITE = [(120, 120, 128), (170, 170, 178), (210, 210, 216), (236, 236, 240),
         (255, 255, 255)]


def ramp(pal, t):
    t = max(0.0, min(1.0, t)) * (len(pal) - 1)
    i = min(int(t), len(pal) - 2)
    f = t - i
    return tuple(int(pal[i][c] + (pal[i + 1][c] - pal[i][c]) * f)
                 for c in range(3))


def put(im, x, y, c):
    im.putpixel((x, y), tuple(c[:3]) + (255,))


def fill(im, region, shade):
    x0, y0, w, h = region
    for v in range(h):
        for u in range(w):
            put(im, x0 + u, y0 + v, shade(u, v, w, h))


def faces_all(region):
    lay = ring.layout(region)
    return {f: lay for f in FACES}


def tilt(axis, angle, then):
    """then * turn(axis, angle): the turn first, then `then`."""
    x1, y1, z1, w1 = then
    x2, y2, z2, w2 = brilliant.quat_axis(axis, angle)
    return (w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
            w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2)


# --- Sunstone ------------------------------------------------------------

def sunstone_texture(assets):
    im = ring.item_texture(assets, "Gold", "Topaz").convert("RGBA")
    gold = ring.metal_palette(assets, "Gold")
    fill(im, RAY, lambda u, v, w, h: ramp(gold, 0.95 - 0.5 * v / h + (0.05 if u == 1 else 0)))
    return im


def sunstone_model():
    st = ring.STYLES["Regular"]
    m = ring.item_model("Regular", "Topaz")
    nodes = m["nodes"][0]["children"]
    # a larger stone than a plain ring's
    nodes[:] = [n for n in nodes if not 1300 <= int(n["id"]) < 2000]
    top = st["r"] + st["t"]
    cw, ch, _ = st["collar"]
    g = st["gem"] * 1.25
    gem_y = top + ch - 0.2 + brilliant.PAVILION_H * g * 0.55
    nodes += brilliant.brilliant_nodes(g, (0, gem_y, 0), 1300)
    ray = faces_all(RAY)
    base_r = cw / 2 + 0.1
    y = top + ch * 0.55
    for k in range(12):
        yaw = 2 * math.pi * k / 12
        length = 3.4 if k % 2 == 0 else 2.2
        # out along local x, then up a little, then round
        rot = tilt((0, 0, 1), 0.25, brilliant.quat_axis((0, 1, 0), -yaw))
        for j, (wf, lf) in enumerate(((0.7, 0.6), (0.35, 0.4))):
            start = base_r + (0 if j == 0 else length * 0.6)
            mid = start + length * lf / 2
            pos = (math.cos(yaw) * mid * math.cos(0.25),
                   y + mid * math.sin(0.25) - base_r * math.sin(0.25),
                   math.sin(yaw) * mid * math.cos(0.25))
            nodes.append(ring.box(3000 + 2 * k + j, f"Ray_{k}_{j}", pos, rot,
                                  (4, 2, 4), (length * lf, 0.5, wf * 1.4), ray))
    return m


# --- Dragonscale ----------------------------------------------------------

def dragonscale_texture(assets):
    im = ring.item_texture(assets, "Gold", "Ruby").convert("RGBA")
    gold = ring.metal_palette(assets, "Gold")

    def scales(u, v, w, h):
        # small scales on the band, rows offset by half a scale
        row = v // 2
        cu = (u + (1 if row % 2 else 0)) % 2
        d = math.hypot(cu - 0.5, v % 2 - 0.2)
        return ramp(DRAGON, 0.8 - 0.5 * d)

    for name in ("outer", "edge"):
        fill(im, ring.METAL[name], scales)
    # a plate: red, lit at its root, a gold rim at its tip
    fill(im, SCALE, lambda u, v, w, h: ramp(gold, 0.7) if v == h - 1 or u in (0, w - 1)
         else ramp(DRAGON, 0.85 - 0.6 * v / h - 0.1 * abs(u - w / 2 + 0.5) / (w / 2)))
    fill(im, SCALE_EDGE, lambda u, v, w, h: ramp(DRAGON, 0.25))
    return im


def dragonscale_model():
    st = bracer.STYLES["Great"]
    m = copy.deepcopy(bracer.item_model("Great", "x"))
    cuff = next(n for n in m["nodes"][0]["children"] if n["name"] == "Cuff")
    plate = {f: ring.layout(SCALE_EDGE) for f in FACES}
    plate["top"] = plate["bottom"] = ring.layout(SCALE)
    surface = st["r"] + st["t"] + 0.2
    n = 12
    for row, (z, offset) in enumerate(((1.9, 0.0), (-1.9, 0.5))):
        for k in range(n):
            phi = 2 * math.pi * (k + offset) / n
            # leave room round the ruby, on the front (phi 90 degrees)
            if abs(math.remainder(phi - math.pi / 2, 2 * math.pi)) < math.radians(28):
                continue
            # out (local +y), then the lower edge (toward -z) lifted
            rot = tilt((1, 0, 0), -0.3, ring.quat_z(phi - math.pi / 2))
            cuff["children"].append(ring.box(
                5000 + 50 * row + k, f"Scale_{row}_{k}",
                (math.cos(phi) * surface, math.sin(phi) * surface, z),
                rot, (8, 1, 8), (2.4, 0.35, 2.6), plate))
    return m


# --- Feather Charm ------------------------------------------------------

def feather_texture(assets):
    im = ring.item_texture(assets, "Silver", None).convert("RGBA")
    # white barbs going grey toward their ends, a dark bar near the tip
    fill(im, FEATHER, lambda u, v, w, h: ramp(WHITE, 0.95 - 0.55 * u / w)
         if u != w - 3 else ramp(WHITE, 0.25))
    fill(im, SHAFT, lambda u, v, w, h: ramp(WHITE, 0.75 + 0.2 * (u == 1)))
    return im


def feather_model():
    m = necklace.icon_model("Regular", None)
    root = m["nodes"][0]
    pendant = next(n for n in root["children"] if n["name"] == "Pendant")
    coin = necklace.STYLES["Regular"]["coin"]
    pendant["children"] = []
    kids = pendant["children"]
    top = coin / 2
    length = 8.0
    shaft = faces_all(SHAFT)
    barb = faces_all(FEATHER)
    wire = faces_all(ring.METAL["prong"])
    # the shaft, hanging from the bail, facing +z
    kids.append(ring.box(3000, "Shaft", (0, top - length / 2, 0), (0, 0, 0, 1),
                         (2, 8, 2), (0.35, length, 0.35), shaft))
    # barbs on each side, slanting down and out, longest at the middle
    count = 9
    for i in range(count):
        t = (i + 1.5) / (count + 1)
        y = top - 1.6 - t * (length - 2.0)
        reach = 0.9 + 2.2 * math.sin(math.pi * min(1.0, t * 1.1))
        for side in (1, -1):
            ang = 0.6
            cx = side * reach / 2 * math.cos(ang)
            cy = y - reach / 2 * math.sin(ang)
            nodes_rot = brilliant.quat_axis((0, 0, 1), -side * ang)
            kids.append(ring.box(3100 + 2 * i + (side < 0), f"Barb_{i}_{side}",
                                 (cx, cy, 0.05 * side), nodes_rot, (8, 2, 2),
                                 (reach, 0.75, 0.18), barb))
    # silver wire bound round the quill, under the bail
    for j in range(3):
        kids.append(ring.box(3200 + j, f"Wire_{j}", (0, top - 0.35 - 0.45 * j, 0),
                             (0, 0, 0, 1), (2, 2, 2), (0.75, 0.25, 0.75), wire))
    return m


def ring_span():
    return max(blocky_render.fit_span(
        str(ring.RINGS_OUT / (f"Ring_{s}" + ("_Set" if g else "") + ".blockymodel")),
        str(ring.RINGS_OUT / "Ring_Gold_Ruby.png"), yaw=35, pitch=24)
        for s in ring.STYLES for g in (None, "x"))


def bracer_span():
    return bracer.ICON_SHRINK * max(blocky_render.fit_span(
        str(bracer.BRACER_OUT / (f"Bracer_{s}" + ("_Set" if g else "") + ".blockymodel")),
        str(ring.RINGS_OUT / "Ring_Gold_Ruby.png"), yaw=35, pitch=24)
        for s in bracer.STYLES for g in (None, "x"))


def necklace_span():
    return max(blocky_render.fit_span(
        str(necklace.NECK_OUT / (f"Necklace_{s}" + ("_Set" if g else "") + ".blockymodel")),
        str(ring.RINGS_OUT / "Ring_Gold_Ruby.png"), yaw=30, pitch=15)
        for s in necklace.STYLES for g in (None, "x"))


# name: (texture, model, model folder, icon id, span, yaw, pitch, margin)
PIECES = {
    "Sunstone": (sunstone_texture, sunstone_model, ring.RINGS_OUT, "Ring",
                 ring_span, 35, 24, 4),
    "Dragonscale": (dragonscale_texture, dragonscale_model, bracer.BRACER_OUT,
                    "Bracer", bracer_span, 35, 24, 4),
    "Feather_Charm": (feather_texture, feather_model, necklace.NECK_OUT,
                      "Necklace", necklace_span, 30, 15, 3),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", required=True)
    ap.add_argument("--preview")
    a = ap.parse_args()
    icons = []
    for name, (texture, model, folder, kind, span_of, yaw, pitch, margin) in PIECES.items():
        tex_path = ring.RINGS_OUT / f"Ring_{name}.png"
        model_path = folder / f"{kind}_{name}.blockymodel"
        texture(a.assets).save(tex_path)
        model_path.write_text(json.dumps(model(), indent=2) + "\n",
                              encoding="utf-8", newline="\n")
        span = max(span_of(), blocky_render.fit_span(str(model_path), str(tex_path),
                                                     yaw=yaw, pitch=pitch))
        icons.append(blocky_render.render(
            str(model_path), str(tex_path),
            str(ring.ICON_OUT / f"MT_{kind}_{name}.png"),
            margin=margin, pitch=pitch, yaw=yaw, span=span))
        print(f"Wrote Ring_{name}.png, {model_path.name} and MT_{kind}_{name}.png")
    if a.preview:
        sheet = Image.new("RGBA", (len(icons) * 260, 260), (55, 57, 66, 255))
        for i, t in enumerate(icons):
            sheet.alpha_composite(t.convert("RGBA").resize((256, 256), Image.NEAREST),
                                  (i * 260 + 2, 2))
        sheet.save(a.preview)


if __name__ == "__main__":
    main()
