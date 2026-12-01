#!/usr/bin/env python3
"""Make the art for the Broken Shackle, the named copper bracer (v1.3,
Nov 19).

It is the plain Great copper cuff of make_bracer_art (rims and a ridge,
no gem) worn as a manacle: a ring-bolt on its front and a short chain
hanging from it, three links turned alternately, the last one snapped
open, as if torn from a wall. The links are in the dark metal region,
the bolt in the rim's.

It writes:

- Bracers/Bracer_Broken_Shackle.blockymodel: the held and dropped
  model;
- Icons/Items/MagicTreasures/MT_Bracer_Broken_Shackle.png: its icon, at
  the bracer icons' scale unless the chain needs more room;
- Cosmetics/MagicTreasures/Bracer_Worn_Broken_Shackle.blockymodel: the
  worn model (JewelryWear.NAMED_WORN), the worn Great cuff with a
  smaller bolt and two links hanging on the outer side of the wrist.

It uses the copper ring texture (Ring_Copper.png), as copper bracers do.

Usage (from the repo root):
    python tools/make_shackle_art.py --assets <Assets.zip> [--preview P]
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
import make_brilliant_gem as brilliant  # noqa: E402
import make_bracer_art as bracer  # noqa: E402
import make_ring_art as ring  # noqa: E402

ICON_ID = "MT_Bracer_Broken_Shackle"
MODEL = bracer.BRACER_OUT / "Bracer_Broken_Shackle.blockymodel"
WORN_MODEL = bracer.WORN_OUT / "Bracer_Worn_Broken_Shackle.blockymodel"
TEXTURE = ring.RINGS_OUT / "Ring_Copper.png"

# a link: outside height and width, and its bar's thickness, in units
LINK_H, LINK_W, BAR = 4.4, 3.2, 0.8
# how far apart the links' centres hang (less than LINK_H, so they
# interlock)
LINK_STEP = 3.3
# the bolt and chain turn this far round the cuff from its front, so
# the icon camera sees them face on
FACING = math.radians(-50)
# the snapped link is turned open by this much
SNAP = math.radians(28)


def faces_of(region):
    lay = ring.layout(region)
    return {f: lay for f in ("front", "back", "left", "right", "top",
                             "bottom")}


def link_nodes(nid, centre, turn, scale=1.0, broken=False):
    """One oval link of four bars round its centre, hanging along y, its
    width along x turned turn radians round y (0 face on to the icon
    camera, a quarter turn edge on). A broken
    link misses its bottom bar and its sides splay open. Returns one
    group node."""
    bright = faces_of(ring.METAL["prong"])
    h, w, b = LINK_H * scale, LINK_W * scale, BAR * scale
    bars = []
    for k, sign in enumerate((-1, 1)):
        rot = (brilliant.quat_axis((0, 0, 1), sign * SNAP) if broken
               else (0, 0, 0, 1))
        bars.append(ring.box(nid + k, f"Link_{nid}_Side{k}",
                             (sign * (w - b) / 2, 0, 0), rot, (2, 4, 2),
                             (b, h, b), bright))
    bars.append(ring.box(nid + 2, f"Link_{nid}_Top", (0, (h - b) / 2, 0),
                         (0, 0, 0, 1), (2, 4, 2), (w, b, b), bright))
    if not broken:
        bars.append(ring.box(nid + 3, f"Link_{nid}_Bottom",
                             (0, -(h - b) / 2, 0), (0, 0, 0, 1), (2, 4, 2),
                             (w, b, b), bright))
    return {"id": str(nid + 9), "name": f"Link_{nid}", "children": bars,
            "position": dict(zip("xyz", centre)),
            "orientation": dict(zip("xyzw", brilliant.quat_axis((0, 1, 0), turn))),
            "shape": dict(brilliant.ROOT_SHAPE)}


def chain_nodes(top, z, nid, links, scale=1.0):
    """links interlocked links hanging down from y = top at depth z,
    turned alternately; the last one snapped open."""
    nodes = []
    y = top - LINK_H * scale / 2
    for k in range(links):
        # face on, then edge on, as a chain hangs
        turn = 0 if k % 2 == 0 else math.pi / 2
        nodes.append(link_nodes(nid + 10 * k, (0, y, z), turn, scale,
                                broken=k == links - 1))
        y -= LINK_STEP * scale
    return nodes


def model():
    st = bracer.STYLES["Great"]
    m = copy.deepcopy(bracer.item_model("Great", None))
    # the ridge's outer face, on the front (+z; the cuff stands along y)
    surface = st["r"] + st["t"] + 0.35
    rim = faces_of(ring.METAL["collar_side"])
    # the ring-bolt: a plate on the ridge and a loop standing out of it
    parts = [ring.box(4000, "Bolt_Plate", (0, 0, surface + 0.2),
                      (0, 0, 0, 1), (6, 3, 2), (3.0, 3.0, 0.7), rim),
             ring.box(4001, "Bolt_Loop", (0, -1.4, surface + 1.1),
                      (0, 0, 0, 1), (6, 3, 2), (1.4, 1.6, 1.4), rim)]
    parts += chain_nodes(-1.6, surface + 1.1, 4100, 3)
    group = {"id": "3900", "name": "Shackle_Chain", "children": parts,
             "position": {"x": 0, "y": 0, "z": 0},
             "orientation": dict(zip("xyzw", brilliant.quat_axis((0, 1, 0), FACING))),
             "shape": dict(brilliant.ROOT_SHAPE)}
    m["nodes"][0]["children"].append(group)
    return m


def worn_chain(st, y, hx, hz, t):
    """The worn cuff's extra (make_bracer_art.worn_model): a bolt on the
    outer side (+x on the left arm) at the ridge and two smaller links
    hanging from it toward the hand."""
    rim = faces_of(ring.METAL["collar_side"])
    surface = hx + t + 0.35
    nodes = [ring.box(6000, "Bolt_Plate", (surface + 0.15, y - 0.4, 0),
                      (0, 0, 0, 1), (2, 3, 6), (0.5, 1.8, 1.8), rim),
             ring.box(6001, "Bolt_Loop", (surface + 0.6, y - 1.2, 0),
                      (0, 0, 0, 1), (6, 3, 2), (0.8, 1.0, 0.8), rim)]
    links = chain_nodes(y - 1.3, 0, 6100, 2, scale=0.5)
    for n in links:
        n["position"]["x"] += surface + 0.6
    return nodes + links


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", required=True)
    ap.add_argument("--preview")
    a = ap.parse_args()
    MODEL.write_text(json.dumps(model(), indent=2) + "\n",
                     encoding="utf-8", newline="\n")
    WORN_MODEL.write_text(json.dumps(bracer.worn_model(a.assets, "Great", None,
                                                       extra=worn_chain),
                                     indent=2) + "\n",
                          encoding="utf-8", newline="\n")
    # the bracer icons' scale (make_bracer_art.main), unless the chain
    # needs more room
    span = bracer.ICON_SHRINK * max(
        blocky_render.fit_span(str(bracer.BRACER_OUT / (f"Bracer_{s}" + ("_Set" if g else "")
                                                        + ".blockymodel")),
                               str(ring.RINGS_OUT / "Ring_Gold_Ruby.png"),
                               yaw=35, pitch=24)
        for s in bracer.STYLES for g in (None, "x"))
    span = max(span, blocky_render.fit_span(str(MODEL), str(TEXTURE), yaw=35, pitch=24))
    icon = blocky_render.render(str(MODEL), str(TEXTURE),
                                str(bracer.ICON_OUT / f"{ICON_ID}.png"),
                                margin=4, pitch=24, yaw=35, span=span)
    print(f"Wrote {MODEL.name}, {WORN_MODEL.name} and {ICON_ID}.png")
    if a.preview:
        plain = Image.open(bracer.ICON_OUT / "MT_Bracer_Copper_Great.png")
        sheet = Image.new("RGBA", (2 * 256 + 12, 260), (55, 57, 66, 255))
        sheet.alpha_composite(plain.convert("RGBA").resize((256, 256), Image.NEAREST), (2, 2))
        sheet.alpha_composite(icon.convert("RGBA").resize((256, 256), Image.NEAREST), (266, 2))
        sheet.save(a.preview)


if __name__ == "__main__":
    main()
