#!/usr/bin/env python3
"""Make the art for four named rings from the catalog's ring ideas
(v1.3, Nov 20): Heartwood, Dragon's Claw, Rimeshard (the frost
crystal ring) and Runekeeper's Signet.

Each reuses make_ring_art's band (item_model / band_nodes) and metal,
and adds its own boxes on top:

- Heartwood (copper, emerald): a plain band mottled green (first drawn
  as a serpent, which didn't read; Mark kept the green and made it an
  earth ring), an emerald in a crown of six leaves, and a pair of
  leaves on each shoulder of the band;
- Dragon's Claw (iron, ruby, Great): the Great band and rims, a larger
  ruby, and four curved iron claws in place of the prongs, gripping
  the stone from the sides with their tips bent in over it;
- Rimeshard (rime, no gem): a plain band of rime, its own material
  (ice that never melts; first drawn in iron, but fragile is the
  opposite of iron, Mark), with shards of paler ice standing out of
  its upper half, of uneven length. It is worn in the same
  texture;
- Runekeeper's Signet (copper, diamond, Great): the Great band and
  rims under a flat octagonal seal engraved with a ring of rune marks,
  a small diamond set in its middle.

It writes, for each <Name> (Heartwood, Dragon_Claw, Frost_Crystal,
Signet):

- Rings/Ring_<Name>.png: its texture (64 square for a plain band, 128
  for a Great one, as the generated rings), with its own regions in
  space the band and gem leave free;
- Rings/Ring_<Name>.blockymodel: the held and dropped model;
- Icons/Items/MagicTreasures/MT_Ring_<Name>.png: its icon.

Worn, each is its metal's worn ring; Heartwood's texture holds its
green at the worn ring's band region, so it is worn green
(JewelryWear.NAMED_WORN_TEXTURE).

Usage (from the repo root):
    python tools/make_named_rings_art.py --assets <Assets.zip> [--preview P]
"""
import argparse
import json
import math
import random
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blocky_render  # noqa: E402
import make_brilliant_gem as brilliant  # noqa: E402
import make_ring_art as ring  # noqa: E402

FACES = ("front", "back", "left", "right", "top", "bottom")

# free texture space: in a gem ring's 64 texture, x 32-63 of rows
# 16-31; in a plain ring's, the whole top half; in a Great ring's 128
# texture, x 64-127 of rows 0-63
LEAF = (32, 16, 8, 8)
LEAF_EDGE = (40, 16, 8, 8)
ICE = (0, 0, 16, 16)
ICE_TIP = (16, 0, 8, 8)
SEAL = (64, 0, 32, 32)
SEAL_SIDE = (96, 0, 16, 4)
CLAW = (64, 0, 8, 16)
CLAW_TIP = (72, 0, 8, 8)

VERDIGRIS = [(22, 58, 44), (36, 92, 66), (60, 128, 90), (104, 170, 124),
             (170, 214, 178)]
LEAF_PAL = [(30, 70, 24), (52, 112, 36), (84, 154, 52), (126, 196, 78),
            (180, 228, 120)]
ICE_PAL = [(80, 130, 180), (130, 186, 226), (178, 222, 246),
           (220, 242, 255), (255, 255, 255)]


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


def octagon(nid, name, pos, across, tall, tex, faces):
    """Two square boxes turned 45 degrees apart, the second a little
    taller so their tops don't share a plane."""
    return [ring.box(nid + i, f"{name}_{i}",
                     (pos[0], pos[1] + i * ring.PROUD / 2, pos[2]),
                     brilliant.quat_axis((0, 1, 0), a), tex,
                     (across * 0.92, tall + i * ring.PROUD, across * 0.92),
                     faces)
            for i, a in enumerate((0, math.pi / 4))]


def tilt(axis, angle, then=None):
    q = brilliant.quat_axis(axis, angle)
    if then is None:
        return q
    # then * q: q first, then the second turn
    x1, y1, z1, w1 = then
    x2, y2, z2, w2 = q
    return (w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
            w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2)


def great_texture(assets, material, gem, seed):
    """make_ring_art.great_texture for any metal (iron isn't in its
    MATERIALS, which it seeds the grain from)."""
    im = Image.new("RGBA", (ring.FINE_TEX, ring.FINE_TEX), (0, 0, 0, 0))
    if gem:
        gem_tex = brilliant.texture(ring.palette(assets, gem))
        im.paste(gem_tex.crop((0, 0, ring.TEX, ring.METAL_Y)), (0, 0))
    ring.paint_metal_fine(im, ring.metal_palette(assets, material), seed)
    return im


# --- Heartwood --------------------------------------------------------

def heartwood_texture(assets):
    im = ring.item_texture(assets, "Copper", "Emerald").convert("RGBA")
    copper = ring.metal_palette(assets, "Copper")

    def moss(u, v, w, h):
        # a mottled green over copper, lit at the top of each cell
        su, sv = 2, 2
        row = v // sv
        cu = (u + (su // 2 if row % 2 else 0)) % su
        d = math.hypot(cu - su / 2 + 0.5, v % sv - 0.2) / su
        green = ramp(VERDIGRIS, 0.75 - 0.6 * d)
        base = ramp(copper, 0.6)
        return tuple(int(green[c] * 0.75 + base[c] * 0.25) for c in range(3))

    for name in ("outer", "edge"):
        fill(im, ring.METAL[name], moss)
    # a leaf: bright green, darker at its edges, with a pale midrib
    # along its length
    fill(im, LEAF, lambda u, v, w, h: (196, 230, 140) if v in (h // 2 - 1, h // 2)
         and 0 < u < w - 1 else ramp(LEAF_PAL, 0.85 - 0.7 * abs(v - h / 2 + 0.5) / (h / 2)
                                     - 0.15 * (u / w)))
    fill(im, LEAF_EDGE, lambda u, v, w, h: ramp(LEAF_PAL, 0.3))
    return im


def leaf(nid, name, root, yaw, up, length, width):
    """A leaf from root, pointing out at yaw round the ring's top and
    up at up: a long narrow blade with a shorter, wider middle, so it
    tapers to both ends."""
    rot = tilt((0, 0, 1), up, brilliant.quat_axis((0, 1, 0), -yaw))
    out = (math.cos(yaw) * math.cos(up), math.sin(up), math.sin(yaw) * math.cos(up))
    blade = {f: ring.layout(LEAF_EDGE) for f in FACES}
    blade["top"] = blade["bottom"] = ring.layout(LEAF)
    nodes = []
    for i, (lf, wf, t) in enumerate(((1.0, 0.45, 0.22), (0.62, 1.0, 0.22 + ring.PROUD))):
        mid = length / 2
        pos = tuple(root[c] + out[c] * mid for c in range(3))
        nodes.append(ring.box(nid + i, f"{name}_{i}", pos, rot, (8, 1, 8),
                              (length * lf, t, width * wf), blade))
    return nodes


def heartwood_model():
    st = ring.STYLES["Regular"]
    m = ring.item_model("Regular", "Emerald")
    nodes = m["nodes"][0]["children"]
    top = st["r"] + st["t"]
    cw, ch, _ = st["collar"]
    # a crown of six leaves round the emerald, rising out of the collar
    for k in range(6):
        yaw = math.pi / 6 + k * math.pi / 3
        nodes += leaf(3000 + 2 * k, f"Leaf_{k}",
                      (math.cos(yaw) * cw * 0.3, top + ch * 0.3, math.sin(yaw) * cw * 0.3),
                      yaw, 0.3, 4.6, 2.6)
    # and a pair lower on each shoulder of the band, lying along it
    for k, (phi, side) in enumerate(((math.pi / 2 + 0.75, 1), (math.pi / 2 - 0.75, -1))):
        r = top - 0.1
        root = (math.cos(phi) * r, math.sin(phi) * r, 0.0)
        for j, z in enumerate((1, -1)):
            nodes += leaf(3100 + 4 * k + 2 * j, f"Shoulder_{k}_{j}",
                          (root[0], root[1], z * 0.4),
                          math.pi / 2 * z, 0.3, 3.2, 1.9)
    return m


# --- Dragon's Claw -----------------------------------------------------

def claw_texture(assets):
    im = great_texture(assets, "Iron", "Ruby", seed=77)
    iron = ring.metal_palette(assets, "Iron")
    # the claws: dark iron with a lit ridge; their tips bone-pale
    fill(im, CLAW, lambda u, v, w, h: ramp(iron, 0.35 + 0.35 * (1 - abs(u - w / 2) / (w / 2))
                                          - 0.1 * (v / h)))
    fill(im, CLAW_TIP, lambda u, v, w, h: ramp([(90, 84, 70), (160, 150, 120),
                                                (222, 214, 186)], 0.3 + 0.6 * (1 - v / h)))
    return im


def claw_model():
    st = ring.STYLES["Great"]
    m = ring.item_model("Great", "Ruby")
    nodes = m["nodes"][0]["children"]
    # drop the prongs and the stone; set a larger stone, then the claws
    nodes[:] = [n for n in nodes if not n["name"].startswith("Prong")
                and not 1300 <= int(n["id"]) < 2000]
    top = st["r"] + st["t"]
    cw, ch, cd = st["collar"]
    g = st["gem"] * 1.05
    gem_y = top + ch - 0.2 + brilliant.PAVILION_H * g * 0.55
    nodes += brilliant.brilliant_nodes(g, (0, gem_y, 0), 1300)
    claw, tip = faces_all(CLAW), faces_all(CLAW_TIP)
    girdle = brilliant.R_GIRDLE * g
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        cx, cz = math.cos(a), math.sin(a)
        # each piece leans in about the horizontal axis across its line
        axis = (-cz, 0, cx)
        # (out from the middle, height, thickness, length, lean in)
        segs = ((girdle - 0.2, top + 1.0, 1.2, 2.0, -0.35),   # the knuckle
                (girdle + 0.45, gem_y - 0.2, 0.95, 2.2, 0.15),  # the finger
                (girdle - 0.15, gem_y + 1.4, 0.75, 1.7, 1.05))  # the talon
        for i, (r, y, t, length, lean) in enumerate(segs):
            nodes.append(ring.box(3100 + 10 * k + i, f"Claw_{k}_{i}",
                                  (cx * r, y, cz * r), tilt(axis, lean),
                                  (4, 8, 4), (t, length, t),
                                  tip if i == 2 else claw))
    return m


# --- Rimeshard ---------------------------------------------------------

# Rime (v1.3, Mark): Rimeshard's own material, ice that never melts,
# so the band is ice too; a shade deeper than the shards so they stand
# out of it
RIME_BAND = [(46, 86, 132), (84, 136, 186), (128, 182, 224), (184, 224, 248),
             (240, 252, 255)]


def frost_texture(assets):
    im = Image.new("RGBA", (ring.TEX, ring.TEX), (0, 0, 0, 0))
    ring.paint_metal(im, RIME_BAND)
    rnd = random.Random(5)
    # clear ice: pale at the edges, deeper blue in the body, flecked
    fill(im, ICE, lambda u, v, w, h: ramp(ICE_PAL, 0.3 + 0.55 * abs(u - w / 2 + 0.5) / (w / 2)
                                          + rnd.uniform(-0.08, 0.08)))
    fill(im, ICE_TIP, lambda u, v, w, h: ramp(ICE_PAL, 0.7 + 0.3 * (1 - v / h)))
    return im


def frost_model():
    st = ring.STYLES["Regular"]
    m = ring.item_model("Regular", None)
    nodes = m["nodes"][0]["children"]
    outer = st["r"] + st["t"]
    ice, tip = faces_all(ICE), faces_all(ICE_TIP)
    # (angle round the band from the top, length, thickness, sideways
    # lean along the hole): uneven, so it reads as grown, not cast
    shards = ((0.0, 5.2, 1.3, 0.0), (0.42, 4.0, 1.15, 0.25),
              (-0.40, 4.4, 1.15, -0.2), (0.85, 3.0, 1.0, -0.3),
              (-0.88, 3.3, 1.0, 0.3), (1.25, 2.0, 0.85, 0.15),
              (-1.22, 2.3, 0.85, -0.15), (0.2, 2.6, 0.8, 0.6),
              (-0.2, 2.3, 0.8, -0.6))
    for k, (a, length, t, side) in enumerate(shards):
        phi = math.pi / 2 + a
        out = (math.cos(phi), math.sin(phi))
        # outward (as the band's segments), then leaning along the hole
        rot = tilt((1, 0, 0), side, ring.quat_z(phi - math.pi / 2))
        body = length * 0.75
        nodes.append(ring.box(3200 + 2 * k, f"Shard_{k}",
                              (out[0] * (outer + body / 2 - 0.35),
                               out[1] * (outer + body / 2 - 0.35),
                               side * 0.9),
                              rot, (4, 8, 4), (t, body, t * 0.85), ice))
        # the point: a smaller box turned 45 degrees about the shard
        rr = outer + body - 0.35 + length * 0.12
        nodes.append(ring.box(3201 + 2 * k, f"Shard_{k}_Tip",
                              (out[0] * rr, out[1] * rr, side * 0.9 + side * 0.15),
                              tilt((0, 1, 0), math.pi / 4, rot), (4, 4, 4),
                              (t * 0.6, length * 0.3, t * 0.6), tip))
    return m


# --- Runekeeper's Signet -----------------------------------------------

def signet_texture(assets):
    im = great_texture(assets, "Copper", "Diamond", seed=91)
    copper = ring.metal_palette(assets, "Copper")
    cx = cy = SEAL[2] / 2 - 0.5

    def seal(u, v, w, h):
        dx, dy = u - cx, v - cy
        r = math.hypot(dx, dy)
        ang = math.atan2(dy, dx)
        shade = 0.62 + 0.12 * (dy / h)
        # a raised outer lip, then a ring of rune marks cut in, then a
        # plain field round the stone
        if r > 14:
            shade = 0.85
        elif 13 <= r <= 14:
            shade = 0.3
        elif 9 <= r < 12.5:
            mark = int((ang + math.pi) / (2 * math.pi) * 12) % 12
            local = ((ang + math.pi) / (2 * math.pi) * 12) % 1
            # each mark a different cut: a bar, a fork, a cross
            cut = [abs(local - 0.5) < 0.12,
                   abs(local - 0.5) < 0.12 and r > 10.5 or abs(local - 0.3) < 0.08,
                   abs(local - 0.5) < 0.1 or abs(r - 10.7) < 0.5 and abs(local - 0.5) < 0.3][mark % 3]
            shade = 0.25 if cut else 0.6
        elif 8 <= r < 9:
            shade = 0.3
        return ramp(copper, shade)

    fill(im, SEAL, seal)
    fill(im, SEAL_SIDE, lambda u, v, w, h: ramp(copper, 0.75 if v == 0 else 0.5))
    return im


def signet_model():
    st = ring.STYLES["Great"]
    m = ring.item_model("Great", None)
    nodes = m["nodes"][0]["children"]
    top = st["r"] + st["t"]
    plate = faces_all(SEAL_SIDE)
    plate["top"] = plate["bottom"] = ring.layout(SEAL)
    # the seal raised on a short neck, so it stands clear of the band
    across, tall, neck = 8.4, 1.2, 1.0
    nodes += octagon(3310, "Neck", (0, top + neck / 2 - 0.2, 0), 4.6, neck,
                     (16, 4, 16), faces_all(SEAL_SIDE))
    y = top + neck + tall / 2 - 0.3
    nodes += octagon(3300, "Seal", (0, y, 0), across, tall, (32, 4, 32), plate)
    # the diamond, small and low in the seal's middle
    g = st["gem"] * 0.55
    face = y + tall / 2
    nodes += brilliant.brilliant_nodes(g, (0, face + brilliant.PAVILION_H * g * 0.2, 0), 1300)
    return m


# the icon camera's pitch, where a ring needs more than the usual 24 to
# show its top (Mark, Nov 20: the Signet's seal was nearly edge-on)
PITCH = {"Signet": 44}

RINGS = {
    "Heartwood": (heartwood_texture, heartwood_model),
    "Dragon_Claw": (claw_texture, claw_model),
    "Frost_Crystal": (frost_texture, frost_model),
    "Signet": (signet_texture, signet_model),
}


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
    base = icon_span()
    icons = []
    for name, (texture, model) in RINGS.items():
        tex_path = ring.RINGS_OUT / f"Ring_{name}.png"
        model_path = ring.RINGS_OUT / f"Ring_{name}.blockymodel"
        texture(a.assets).save(tex_path)
        model_path.write_text(json.dumps(model(), indent=2) + "\n",
                              encoding="utf-8", newline="\n")
        pitch = PITCH.get(name, 24)
        span = max(base, blocky_render.fit_span(str(model_path), str(tex_path),
                                                yaw=35, pitch=pitch))
        icons.append(blocky_render.render(
            str(model_path), str(tex_path),
            str(ring.ICON_OUT / f"MT_Ring_{name}.png"),
            margin=4, pitch=pitch, yaw=35, span=span))
        print(f"Wrote Ring_{name}.png, Ring_{name}.blockymodel and MT_Ring_{name}.png")
    if a.preview:
        sheet = Image.new("RGBA", (len(icons) * 260, 260), (55, 57, 66, 255))
        for i, t in enumerate(icons):
            sheet.alpha_composite(t.convert("RGBA").resize((256, 256), Image.NEAREST),
                                  (i * 260 + 2, 2))
        sheet.save(a.preview)


if __name__ == "__main__":
    main()
