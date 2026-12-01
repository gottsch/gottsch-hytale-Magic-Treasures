#!/usr/bin/env python3
"""Make the art for the Evil Eye Amulet, the named iron necklace (v1.3,
Nov 19).

It is the Great set necklace of make_necklace_art (its bunched cord,
bail and a collar holding a ruby, with prongs), the ruby made an eye: a
black slit pupil painted on its table, and a round frame of blackened
iron round the collar, with four short points at the top, bottom and
sides. The frame faces +z like the pendant, so the icon camera sees it.

It writes:

- Rings/Ring_Evil_Eye.png: its texture, the iron ruby ring texture
  (make_ring_art.item_texture) with two more regions in its free right
  half (the frame's blackened iron), and the slit pupil painted on the
  gem's table. The worn
  necklace uses it too (JewelryWear.NAMED_WORN_TEXTURE);
- Necklaces/Necklace_Evil_Eye.blockymodel: the held and dropped model;
- Icons/Items/MagicTreasures/MT_Necklace_Evil_Eye.png: its icon, at
  the necklace icons' scale unless the frame needs more room;
- Cosmetics/MagicTreasures/Necklace_Worn_Evil_Eye.blockymodel: the worn
  model (JewelryWear.NAMED_WORN), the worn Great set necklace with the
  frame and pupil, scaled to the worn collar.

Usage (from the repo root):
    python tools/make_evil_eye_art.py --assets <Assets.zip> [--preview P]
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
import make_necklace_art as necklace  # noqa: E402
import make_ring_art as ring  # noqa: E402

ICON_ID = "MT_Necklace_Evil_Eye"
MODEL = necklace.NECK_OUT / "Necklace_Evil_Eye.blockymodel"
WORN_MODEL = necklace.WORN_OUT / "Necklace_Worn_Evil_Eye.blockymodel"
TEXTURE = ring.RINGS_OUT / "Ring_Evil_Eye.png"

# the new regions, in the 64 square texture's free right half
FRAME_FACE = (48, 16, 8, 8)
FRAME_SIDE = (48, 24, 8, 4)

# the frame, in units at the held gem's scale: segments round a circle,
# its radius (to the segments' middle), radial width and depth
FRAME_SEGMENTS = 12
FRAME_R = 4.5
FRAME_W = 1.4
FRAME_D = 1.2
# the four points: (width at the base, length)
POINT = (1.0, 1.3)


def put(im, x, y, c):
    im.putpixel((x, y), tuple(c) + (255,))


def texture(assets):
    im = ring.item_texture(assets, "Iron", "Ruby").convert("RGBA")
    iron = ring.metal_palette(assets, "Iron")
    # blackened iron: the iron's shades darkened, a little blue
    dark = [(int(r * 0.32), int(g * 0.32), int(b * 0.38)) for r, g, b in iron]
    for (x0, y0, w, h), lift in ((FRAME_FACE, 0.15), (FRAME_SIDE, -0.1)):
        for v in range(h):
            for u in range(w):
                # brighter toward the top, a highlight every other texel
                t = 1 - v / max(1, h - 1)
                i = max(0, min(len(dark) - 1,
                               int((0.35 + 0.5 * t + lift) * (len(dark) - 1))
                               + ((u + v) % 3 == 0)))
                put(im, x0 + u, y0 + v, dark[i])
    # the slit pupil, painted on the ruby's table (make_brilliant_gem's
    # "table" region): a box standing on the table floated in front of
    # it or sank into the crown (Nov 19)
    tx, ty = brilliant.REGIONS["table"]
    q = brilliant.Q
    for v in range(2, q - 2):
        # narrower at the ends, like a cat's
        half = 1 if 4 <= v < q - 4 else 0
        for u in range(q // 2 - 1 - half, q // 2 + 1 + half):
            put(im, tx + u, ty + v, (10, 4, 6))
    return im


def frame_nodes(collar, gem_scale, nid, scale=1.0):
    """The frame, in the pendant's frame (facing +z), for
    a collar of this size holding a gem of gem_scale. scale shrinks the
    frame for the smaller worn collar."""
    face = ring.layout(FRAME_FACE)
    side = ring.layout(FRAME_SIDE)
    faces = {"front": face, "back": face, "left": side, "right": side,
             "top": side, "bottom": side}
    r, w, d = FRAME_R * scale, FRAME_W * scale, FRAME_D * scale
    # the segments' length round the circle, overlapping a little
    length = 2 * (r + w / 2) * math.tan(math.pi / FRAME_SEGMENTS) * 1.05
    # its back flush with the collar's back
    z = -collar * 0.15 + d / 2
    nodes = []
    for k in range(FRAME_SEGMENTS):
        a = 2 * math.pi * k / FRAME_SEGMENTS
        # a box's length along x, turned to run round the circle
        rot = brilliant.quat_axis((0, 0, 1), a + math.pi / 2)
        # alternate segments stand a hair proud so their faces don't
        # z-fight where they overlap
        dz = (k % 2) * ring.PROUD
        nodes.append(ring.box(nid + k, f"Frame_{k}",
                              (r * math.cos(a), r * math.sin(a), z + dz / 2),
                              rot, (8, 4, 4), (length, w, d + dz), faces))
    pw, pl = POINT[0] * scale, POINT[1] * scale
    for k in range(4):
        a = math.pi / 2 * k
        mid = r + w / 2 + pl / 2 - 0.1 * scale
        nodes.append(ring.box(nid + 20 + k, f"Point_{k}",
                              (mid * math.cos(a), mid * math.sin(a), z),
                              brilliant.quat_axis((0, 0, 1), a - math.pi / 2),
                              (4, 4, 4), (pw, pl, d * 0.8), faces))
    return nodes


def find_pendant(nodes):
    for n in nodes:
        if n["name"] == "Pendant":
            return n
        found = find_pendant(n.get("children") or [])
        if found:
            return found
    return None


def model():
    m = necklace.icon_model("Great", "x")
    st = necklace.STYLES["Great"]
    find_pendant(m["nodes"])["children"] += frame_nodes(
        necklace.collar_for(st["gem"]), st["gem"], 4000)
    return m


def worn_model(assets):
    """The worn Great set necklace with the frame and pupil, scaled as
    the worn gem is to the held one. Ids from 4200: the worn necklace's
    bail is 4000 and its chain decals 4100 and 4101."""
    vmodel, _ = necklace.vanilla_necklace(assets)
    m = necklace.worn_model(vmodel, "Great", "x")
    st = necklace.STYLES["Great"]
    find_pendant(m["nodes"])["children"] += frame_nodes(
        necklace.collar_for(st["worn_gem"]), st["worn_gem"], 4200,
        scale=st["worn_gem"] / st["gem"])
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", required=True)
    ap.add_argument("--preview")
    a = ap.parse_args()
    texture(a.assets).save(TEXTURE)
    MODEL.write_text(json.dumps(model(), indent=2) + "\n",
                     encoding="utf-8", newline="\n")
    WORN_MODEL.write_text(json.dumps(worn_model(a.assets), indent=2) + "\n",
                          encoding="utf-8", newline="\n")
    # the necklace icons' scale (make_necklace_art.main)
    span = max(blocky_render.fit_span(
                   str(necklace.NECK_OUT / (f"Necklace_{s}" + ("_Set" if g else "")
                                            + ".blockymodel")),
                   str(ring.RINGS_OUT / "Ring_Gold_Ruby.png"), yaw=30, pitch=15)
               for s in necklace.STYLES for g in (None, "x"))
    span = max(span, blocky_render.fit_span(str(MODEL), str(TEXTURE), yaw=30, pitch=15))
    icon = blocky_render.render(str(MODEL), str(TEXTURE),
                                str(necklace.ICON_OUT / f"{ICON_ID}.png"),
                                margin=3, pitch=15, yaw=30, span=span)
    print(f"Wrote {TEXTURE.name}, {MODEL.name}, {WORN_MODEL.name} and {ICON_ID}.png")
    if a.preview:
        plain = Image.open(necklace.ICON_OUT / "MT_Necklace_Gold_Ruby_Great.png")
        sheet = Image.new("RGBA", (2 * 256 + 12, 260), (55, 57, 66, 255))
        sheet.alpha_composite(plain.convert("RGBA").resize((256, 256), Image.NEAREST), (2, 2))
        sheet.alpha_composite(icon.convert("RGBA").resize((256, 256), Image.NEAREST), (266, 2))
        sheet.save(a.preview)


if __name__ == "__main__":
    main()
