# MS 3D Printing · the name pegs source · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""
Name pegs: personalised cribbage pegs (MS 3D Printing).

Each peg is a raised name on a base of the same outline, with a tapered pin that fits a standard 1/8 in
(3.2 mm) cribbage hole. Printed flat with no supports, in two colours: everything below BASE_H is the peg
colour and the letters above it are the letter colour, so the colours change at one layer height.

Needs Python 3 with numpy, shapely, trimesh, mapbox-earcut and matplotlib
(pip install numpy shapely trimesh mapbox-earcut matplotlib).

Run:  python3 name-pegs.py NAME [NAME ...] [--copies 3] [--out DIR] [--font FILE] [--stl]
Writes <name>-pegs.3mf for each name: one plate with the copies, each peg in two parts, the base on filament 1
(the peg colour) and the letters on filament 2. --stl also writes each part as an STL.

(c) 2026 Malcolm Syme · mcsyme11@gmail.com · CC BY-NC 4.0
"""
import argparse
import math
import os
import zipfile

import numpy as np
import trimesh
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

# ---------------- parameters (mm) ----------------
FONT_NAME   = "Poppins-Bold.ttf"   # Poppins Bold (SIL Open Font Licence), free from Google Fonts
FONT_DIRS   = [os.path.dirname(os.path.abspath(__file__)),
               "/usr/share/fonts/truetype/google-fonts",
               os.path.expanduser("~/.fonts"), os.path.expanduser("~/AppData/Local/Microsoft/Windows/Fonts"),
               "C:/Windows/Fonts", "/Library/Fonts", os.path.expanduser("~/Library/Fonts")]
CAP_H       = 7.5     # height of a capital letter
LETTER_R    = 0.25    # corner rounding on the letters
RIM         = 1.2     # coloured border around the letters
BASE_H      = 3.2     # base thickness = pin height; colour change happens here
LETTER_H    = 1.2     # how far the letters stand above the base
# tapered octagonal pin, measured across the flats; x = 0 is the tip
PIN_LEN     = 16.0
PIN_PROFILE = [(0.0, 2.0), (1.0, 2.5), (PIN_LEN, BASE_H)]  # (x, across flats)
PIN_INTO    = 1.5     # how far the pin runs into the base
GAP         = 6.0     # space between pegs on the plate
PLATE       = 256.0   # Bambu Lab A1 build plate
# -------------------------------------------------
FONT_FILE = None      # set by --font, otherwise found in FONT_DIRS


def font_file():
    for d in FONT_DIRS:
        f = os.path.join(d, FONT_NAME)
        if os.path.isfile(f):
            return f
    raise SystemExit(f"{FONT_NAME} not found: put it next to this script (free from Google Fonts), or pass --font")


def text_shape(name):
    """Name as a shapely shape, cap height CAP_H, baseline at y = 0, starting at x = 0."""
    fp = FontProperties(fname=FONT_FILE or font_file())
    tp = TextPath((0, 0), name, size=100, prop=fp)
    cap = TextPath((0, 0), "H", size=100, prop=fp).get_extents().height
    shape = Polygon()
    for ring in tp.to_polygons(closed_only=True):
        if len(ring) >= 3:
            shape = shape.symmetric_difference(Polygon(ring).buffer(0))   # even-odd fill keeps the holes
    s = CAP_H / cap
    shape = shapely_scale(shape, s)
    shape = shape.buffer(-LETTER_R, join_style="round").buffer(LETTER_R, join_style="round")
    shape = shape.simplify(0.005, preserve_topology=True)   # drop micro-edges far below print resolution
    minx = shape.bounds[0]
    return shapely_translate(shape, -minx, 0)


def shapely_scale(g, s):
    from shapely import affinity
    return affinity.scale(g, s, s, origin=(0, 0))


def shapely_translate(g, dx, dy):
    from shapely import affinity
    return affinity.translate(g, dx, dy)


def extrude(shape, z0, h):
    parts = []
    geoms = getattr(shape, "geoms", [shape])
    for g in geoms:
        if g.area > 1e-6:
            m = trimesh.creation.extrude_polygon(g, h)
            m.apply_translation((0, 0, z0))
            parts.append(m)
    return trimesh.util.concatenate(parts)


def octagon(cx, d):
    """Octagon in the YZ plane at x = cx, across-flats d, bottom flat on z = 0, centred on y = 0."""
    r = d / 2 / math.cos(math.pi / 8)                     # corner radius
    pts = []
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4                 # flats at 0, 45, 90 ... degrees
        pts.append((cx, r * math.cos(a), d / 2 + r * math.sin(a)))
    return pts


def pin_mesh(x_join, y_mid):
    """Tapered pin pointing to -x: tip at x_join - PIN_LEN, thick end at the base edge (x_join),
    carried PIN_INTO further into the base so the two join solidly."""
    segs = []
    prof = PIN_PROFILE + [(PIN_LEN + PIN_INTO, BASE_H)]
    for (x0, d0), (x1, d1) in zip(prof[:-1], prof[1:]):
        pts = octagon(x0, d0) + octagon(x1, d1)
        segs.append(trimesh.convex.convex_hull(np.array(pts)))
    pin = trimesh.boolean.union(segs, engine="manifold")
    pin.apply_translation((x_join - PIN_LEN, y_mid, 0))
    return pin


def peg(name):
    """Returns (base_mesh, letters_mesh, info) for one peg, pin tip at x = 0."""
    letters = text_shape(name)
    lx0, ly0, lx1, ly1 = letters.bounds
    # backbone strip so every letter sits on one connected base, sized to carry the pin
    y_mid = CAP_H * 0.42
    spine = box(lx0 - RIM, y_mid - BASE_H / 2 - 0.4, lx1, y_mid + BASE_H / 2 + 0.4)
    outline = unary_union([letters.buffer(RIM, join_style="round"), spine])
    outline = outline.buffer(1.0, join_style="round").buffer(-1.0, join_style="round")   # close small notches
    assert outline.geom_type == "Polygon", "base is not one piece"
    outline = Polygon(outline.exterior).simplify(0.005, preserve_topology=True)   # solid base, no holes
    # move so the pin tip is at x = 0
    shift = PIN_LEN - outline.bounds[0]
    outline = shapely_translate(outline, shift, 0)
    letters = shapely_translate(letters, shift, 0)
    x_join = outline.bounds[0]
    base = extrude(outline, 0, BASE_H)
    base = trimesh.boolean.union([base, pin_mesh(x_join, y_mid)], engine="manifold")
    top = trimesh.boolean.union([extrude(letters, BASE_H, LETTER_H)], engine="manifold")
    info = dict(name=name, length=outline.bounds[2], height=outline.bounds[3] - outline.bounds[1],
                thinnest_stroke=min_stroke(letters))
    return base, top, info


def min_stroke(shape):
    """Smallest stroke width in the letters: the largest erosion that keeps every letter part."""
    n0 = len(getattr(shape, "geoms", [shape]))
    w = 0.0
    while w < 3:
        e = shape.buffer(-(w + 0.05) / 2)
        if e.is_empty or len(getattr(e, "geoms", [e])) < n0:
            break
        w += 0.05
    return round(w, 2)


def write_3mf(pegs, path, title, base_note="", letter_note=""):
    """pegs: list of (label, base, letters). One object per peg, two parts each:
    part 1 the base (filament 1, the peg colour), part 2 the letters (filament 2, white).
    Laid out in a column, centred on the A1 plate."""
    placed, y = [], 0.0
    for label, b, t in pegs:
        b, t = b.copy(), t.copy()
        dy = y - b.bounds[0][1]
        b.apply_translation((0, dy, 0)); t.apply_translation((0, dy, 0))
        placed.append((label, b, t))
        y = b.bounds[1][1] + GAP
    allv = np.vstack([np.vstack([b.vertices, t.vertices]) for _, b, t in placed])
    lo, hi = allv.min(axis=0), allv.max(axis=0)
    shift = np.array([PLATE / 2 - (lo[0] + hi[0]) / 2, PLATE / 2 - (lo[1] + hi[1]) / 2, 0])

    def mesh_xml(m):
        v = "\n".join(f'<vertex x="{a:.5f}" y="{b:.5f}" z="{c:.5f}"/>' for a, b, c in m.vertices + shift)
        f = "\n".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces)
        return f"<mesh>\n<vertices>\n{v}\n</vertices>\n<triangles>\n{f}\n</triangles>\n</mesh>"

    objs, items, cfg, oid = [], [], [], 1
    for label, b, t in placed:
        b_id, t_id, p_id = oid, oid + 1, oid + 2
        objs.append(f'<object id="{b_id}" type="model" name="{label} base{base_note}">{mesh_xml(b)}</object>')
        objs.append(f'<object id="{t_id}" type="model" name="{label} letters{letter_note}">{mesh_xml(t)}</object>')
        objs.append(f'<object id="{p_id}" type="model" name="{label}"><components>'
                    f'<component objectid="{b_id}"/><component objectid="{t_id}"/></components></object>')
        items.append(f'<item objectid="{p_id}"/>')
        cfg.append(f'<object id="{p_id}">\n<metadata key="name" value="{label}"/>\n'
                   f'<metadata key="extruder" value="1"/>\n'
                   f'<part id="{b_id}" subtype="normal_part">\n<metadata key="name" value="{label} base{base_note}"/>\n'
                   f'<metadata key="extruder" value="1"/>\n</part>\n'
                   f'<part id="{t_id}" subtype="normal_part">\n<metadata key="name" value="{label} letters{letter_note}"/>\n'
                   f'<metadata key="extruder" value="2"/>\n</part>\n</object>')
        oid += 3
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">\n'
             f'<metadata name="Title">{title}</metadata>\n'
             '<metadata name="Designer">Malcolm Syme</metadata>\n'
             '<metadata name="Copyright">(c) 2026 Malcolm Syme, CC BY-NC 4.0</metadata>\n'
             '<resources>\n' + "\n".join(objs) + '\n</resources>\n<build>' + "".join(items) + '</build>\n</model>')
    types = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
             '<Default Extension="config" ContentType="text/xml"/>'
             '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    config = '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n' + "\n".join(cfg) + '\n</config>\n'
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", types)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)
        z.writestr("Metadata/model_settings.config", config)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--copies", type=int, default=3)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "print"))
    ap.add_argument("--font", help="path to the .ttf to use instead of Poppins Bold")
    ap.add_argument("--stl", action="store_true", help="also write each part as an STL")
    a = ap.parse_args()
    if a.font:
        FONT_FILE = a.font
    os.makedirs(a.out, exist_ok=True)
    for name in a.names:
        b, t, info = peg(name)
        assert b.is_watertight and t.is_watertight, name
        slug = name.lower()
        if a.stl:
            b.export(os.path.join(a.out, f"{slug}-base.stl"))
            t.export(os.path.join(a.out, f"{slug}-letters.stl"))
        write_3mf([(f"{name} {i + 1}", b, t) for i in range(a.copies)],
                  os.path.join(a.out, f"{slug}-pegs.3mf"), f"Name pegs: {name}")
        print(f"{name:8s} {info['length']:.1f} x {info['height']:.1f} x {BASE_H + LETTER_H:.1f} mm, "
              f"thinnest letter stroke {info['thinnest_stroke']} mm, "
              f"volume {(b.volume + t.volume) / 1000:.2f} cm3 (base {b.volume / 1000:.2f}, letters {t.volume / 1000:.2f})")
