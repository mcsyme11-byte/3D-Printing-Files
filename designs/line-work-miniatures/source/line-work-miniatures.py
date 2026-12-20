# MS 3D Printing · the line-work miniatures source · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""
Line-work training miniatures (MS 3D Printing): a lattice transmission tower, hook ladders and insulated platforms,
all at one scale, for showing helicopter line-work ideas. Not official equipment; general shapes only.

Scale 1:100 (1 m real = 10 mm model). Thin members are thickened to stay printable on a 0.4 mm nozzle.
Needs numpy, trimesh and manifold3d (pip install numpy trimesh manifold3d).

Run:  python3 line-work-miniatures.py
Writes to ../print/: tower.3mf, hook-ladder.3mf (ladder A), platform.3mf (platform B), line-work-set.3mf (all three
on one plate, one run) and line-work-scene.stl (everything assembled, which the gallery draws). Ladder B and C and
platform A and C stay in this file as alternatives.

(c) 2026 Malcolm Syme · mcsyme11@gmail.com · CC BY-NC 4.0
"""
import math
import os
import zipfile

import numpy as np
import trimesh

S = 10.0            # mm per real metre (1:100)
MIN_BAR = 1.0       # thinnest member, mm


# ---------------------------------------------------------------- helpers
def bar(p, q, w=MIN_BAR, h=None):
    """Square bar from p to q (w wide, h deep)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    h = w if h is None else h
    v = q - p
    L = np.linalg.norm(v)
    b = trimesh.creation.box((w, h, L))
    z = np.array([0, 0, 1.0])
    d = v / L
    ax = np.cross(z, d)
    if np.linalg.norm(ax) < 1e-9:
        R = np.eye(4) if d[2] > 0 else trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0])
    else:
        R = trimesh.transformations.rotation_matrix(math.acos(np.clip(d @ z, -1, 1)), ax)
    b.apply_transform(R)
    b.apply_translation((p + q) / 2)
    return b


def rod(p, q, r):
    p, q = np.asarray(p, float), np.asarray(q, float)
    c = trimesh.creation.cylinder(radius=r, segment=[p, q], sections=20)
    return c


def arc(center, radius, a0, a1, plane="xz", w=MIN_BAR, n=14):
    """Bent bar along an arc (degrees), in the given plane through center."""
    cx, cy, cz = center
    pts = []
    for a in np.linspace(math.radians(a0), math.radians(a1), n):
        u, v = radius * math.cos(a), radius * math.sin(a)
        pts.append((cx + u, cy, cz + v) if plane == "xz" else (cx, cy + u, cz + v))
    parts = [bar(pts[i], pts[i + 1], w) for i in range(n - 1)]
    parts += [trimesh.creation.icosphere(1, radius=w * 0.62).apply_translation(p) for p in pts[1:-1]]
    return parts


def union(parts):
    return trimesh.boolean.union(parts, engine="manifold")


# ---------------------------------------------------------------- hook ladders
# Model axes for ladders: Y along the ladder (top at Y = length), X across, Z out of the face.
# Printed face-down: rails and rungs flat on the bed, hooks curling up in Z.
LAD_LEN, LAD_W = 4.0 * S, 0.45 * S          # 4 m long, 0.45 m wide -> 40 x 4.5 mm
RAIL, RUNG = 1.2, 1.0
RUNG_PITCH = 0.30 * S                        # 300 mm rung spacing


def _ladder_body(width=LAD_W, length=LAD_LEN, taper=0.0):
    parts = []
    xl0, xr0 = -width / 2, width / 2
    xl1, xr1 = xl0 + taper, xr0 - taper       # top is narrower when tapered
    parts.append(bar((xl0, 0, RAIL / 2), (xl1, length, RAIL / 2), RAIL))
    parts.append(bar((xr0, 0, RAIL / 2), (xr1, length, RAIL / 2), RAIL))
    y = RUNG_PITCH * 0.5
    while y < length - RUNG_PITCH * 0.4:
        t = y / length
        parts.append(bar((xl0 + taper * t, y, RUNG / 2), (xr0 - taper * t, y, RUNG / 2), RUNG))
        y += RUNG_PITCH
    return parts


def _j_hook(x, top, r=2.2, drop=2.5):
    """J hook at the top of a rail at x: up, over backwards (-> +Z side), and down."""
    c = (x, top, RAIL / 2 + r)
    parts = arc((0, 0, 0), r, -90, 90, plane="yz", w=RAIL)
    for p in parts:
        p.apply_translation((x, top, RAIL / 2 + r))
    tip0 = (x, top, RAIL / 2 + 2 * r)
    parts.append(bar((x, top, RAIL / 2), (x, top - 0.01, RAIL / 2), RAIL)) if False else None
    parts = [p for p in parts if p is not None]
    parts.append(bar((x, top - drop, RAIL / 2 + 2 * r), (x, top + 0.3, RAIL / 2 + 2 * r), RAIL))
    return parts


def ladder_a():
    """A: twin J-hooks, one on each rail (like a stack ladder)."""
    parts = _ladder_body()
    for x in (-LAD_W / 2, LAD_W / 2):
        parts += _j_hook(x, LAD_LEN)
    return union(parts)


def ladder_b():
    """B: single centre hook on a top yoke; hangs from one point and can swing."""
    parts = _ladder_body()
    parts.append(bar((-LAD_W / 2, LAD_LEN, RAIL / 2), (LAD_W / 2, LAD_LEN, RAIL / 2), RAIL))
    parts.append(bar((-LAD_W / 2, LAD_LEN, RAIL / 2), (0, LAD_LEN + 3.0, RAIL / 2), RAIL))
    parts.append(bar((LAD_W / 2, LAD_LEN, RAIL / 2), (0, LAD_LEN + 3.0, RAIL / 2), RAIL))
    parts += _j_hook(0, LAD_LEN + 3.0, r=2.6, drop=3.0)
    return union(parts)


def ladder_c():
    """C: tapered ladder, twin hooks, and stand-off bumpers that hold it off the steel."""
    parts = _ladder_body(taper=0.6)
    top_w = LAD_W - 1.2
    for x in (-top_w / 2, top_w / 2):
        parts += _j_hook(x, LAD_LEN)
    for y in (LAD_LEN * 0.35, LAD_LEN * 0.75):       # bumpers stick out behind (+Z)
        t = y / LAD_LEN
        for x in (-LAD_W / 2 + 0.6 * t, LAD_W / 2 - 0.6 * t):
            parts.append(bar((x, y, RAIL / 2), (x, y, RAIL / 2 + 2.0), RAIL))
            parts.append(bar((x, y - 1.0, RAIL / 2 + 2.0), (x, y + 1.0, RAIL / 2 + 2.0), RAIL))
    return union(parts)


# ---------------------------------------------------------------- platforms ("diving boards")
# Model axes: X along the board (tower end at X = 0, line end at X = length), Y across, Z up.
# Printed deck-down, flat on the bed.
BRD_LEN, BRD_W, DECK = 5.0 * S, 0.6 * S, 1.4   # 5 m x 0.6 m -> 50 x 6 mm


def _tower_clamp(parts):
    """Saddle at the tower end that sits on a steel member."""
    parts.append(trimesh.creation.box((3.0, BRD_W + 1.0, 3.0)).apply_translation((1.5, 0, 1.5)))


def _line_hook(parts, x_end, z_base):
    """Open hook at the line end that drops over the conductor."""
    for y in (-BRD_W / 2 + 0.6, BRD_W / 2 - 0.6):
        parts.append(bar((x_end - 0.6, y, z_base), (x_end - 0.6, y, z_base + 3.5), RAIL))
        for p in arc((0, 0, 0), 1.8, 0, 180, plane="xz", w=RAIL):
            parts.append(p.apply_translation((x_end + 1.2, y, z_base + 3.5)))


def board_a():
    """A: solid deck with anti-slip ribs, tower saddle and line hook."""
    parts = [trimesh.creation.box((BRD_LEN, BRD_W, DECK)).apply_translation((BRD_LEN / 2, 0, DECK / 2))]
    x = 3.0
    while x < BRD_LEN - 2:
        parts.append(trimesh.creation.box((0.6, BRD_W - 1.0, 0.5)).apply_translation((x, 0, DECK + 0.25)))
        x += 2.5
    _tower_clamp(parts)
    _line_hook(parts, BRD_LEN, DECK)
    return union(parts)


def board_b():
    """B: ladder-style platform, two rails and close rungs, lighter look."""
    parts = []
    for y in (-BRD_W / 2 + 0.7, BRD_W / 2 - 0.7):
        parts.append(bar((0, y, 0.7), (BRD_LEN, y, 0.7), 1.4))
    x = 2.0
    while x < BRD_LEN - 1:
        parts.append(bar((x, -BRD_W / 2 + 0.7, 0.5), (x, BRD_W / 2 - 0.7, 0.5), 1.0))
        x += 3.0
    _tower_clamp(parts)
    _line_hook(parts, BRD_LEN, 1.4)
    return union(parts)


def board_c():
    """C: solid deck with a hand-line on posts along one side, and a brace back to the tower."""
    parts = [trimesh.creation.box((BRD_LEN, BRD_W, DECK)).apply_translation((BRD_LEN / 2, 0, DECK / 2))]
    y = BRD_W / 2 - 0.6
    posts = np.linspace(4, BRD_LEN - 4, 5)
    for x in posts:
        parts.append(bar((x, y, DECK), (x, y, DECK + 9.0), RAIL))
    parts.append(bar((posts[0], y, DECK + 9.0), (posts[-1], y, DECK + 9.0), RAIL))
    _tower_clamp(parts)
    _line_hook(parts, BRD_LEN, DECK)
    return union(parts)


# ---------------------------------------------------------------- tower
TWR_H = 24.0 * S            # 24 m -> 240 mm (plus the base plate)
BASE, WAIST = 6.0 * S, 2.0 * S
WAIST_Z = 15.0 * S
ARMS_Z = (17.0 * S, 20.0 * S, 23.0 * S)
ARM_LEN = 5.2 * S
INS_LEN = 2.5 * S


BASE_PLATE = (72.0, 72.0, 2.5)   # display and bed-grip base under the legs (mm)


def tower():
    """Lattice tower on a base plate. Panels are at least as tall as they are wide, so every diagonal
    brace climbs at 45 degrees or steeper and prints without support; the cross-arms need tree supports."""
    leg, brace = 2.0, 1.2
    bp = BASE_PLATE[2]
    parts = [trimesh.creation.box(BASE_PLATE).apply_translation((0, 0, bp / 2))]

    def half(z):
        if z <= WAIST_Z:
            return BASE / 2 + (WAIST / 2 - BASE / 2) * z / WAIST_Z
        return WAIST / 2

    levels = [0.0, 55.0, 105.0, WAIST_Z, ARMS_Z[0], ARMS_Z[1], ARMS_Z[2]]
    corners = lambda z: [(sx * half(z), sy * half(z), z + bp) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for i in range(len(levels) - 1):
        a, b = corners(levels[i]), corners(levels[i + 1])
        for k in range(4):
            k2 = (k + 1) % 4
            parts.append(bar(a[k], b[k], leg))                          # legs
            parts.append(bar(a[k], b[k2], brace))                       # X bracing on each face
            parts.append(bar(a[k2], b[k], brace))
            parts.append(bar(b[k], b[k2], brace))                       # horizontals
    # earth-wire peak
    for c in corners(ARMS_Z[2]):
        parts.append(bar(c, (0, 0, TWR_H + bp), brace))
    # cross-arms: triangular, both sides, with insulator strings
    for z0 in ARMS_Z:
        z = z0 + bp
        w = WAIST / 2
        for sx in (-1, 1):
            tip = (sx * (w + ARM_LEN), 0, z)
            for sy in (-1, 1):
                parts.append(bar((sx * w, sy * w, z), tip, brace))                  # bottom chords
                parts.append(bar((sx * w, sy * w, z + 0.9 * S), tip, brace))        # top chords
                parts.append(bar((sx * w, sy * w, z), (sx * w, sy * w, z + 0.9 * S), brace))
            for f in (0.33, 0.66):                                                  # arm lacing
                x = sx * (w + ARM_LEN * f)
                parts.append(bar((x, -w * (1 - f), z), (x, w * (1 - f), z), brace))
            parts.append(rod(tip, (tip[0], 0, z - INS_LEN), 1.1))                   # insulator string
            for zz in np.linspace(z - INS_LEN + 2, z - 2, 6):                       # insulator sheds
                parts.append(trimesh.creation.cylinder(radius=2.0, height=0.8, sections=20)
                             .apply_translation((tip[0], 0, zz)))
    return union(parts)


# ---------------------------------------------------------------- scene
def scene():
    """Everything together at scale: ladder hung on the lower arm, platform from tower to the conductor."""
    parts = [tower()]
    z_arm = ARMS_Z[0] + BASE_PLATE[2]
    w = WAIST / 2
    # conductor (in use: a string or 2 mm wire) hanging under the right lower insulator, running front-back
    tip_x = w + ARM_LEN
    z_cond = z_arm - INS_LEN
    parts.append(rod((tip_x, -40, z_cond - 1.5), (tip_x, 40, z_cond - 1.5), 0.9))
    # platform: tower end against the leg, line-end hook wrapped over the conductor
    b = board_b()
    b.apply_translation((tip_x - 1.2 - BRD_LEN, -6.0, z_cond - 1.5 - 3.5 - DECK))
    parts.append(b)
    # ladder A hung by its hooks over the left lower arm's bottom chord
    lad = ladder_a()
    lad.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))   # stand it upright
    r = 2.2
    lad.apply_translation((-(w + ARM_LEN * 0.55), -w * 0.45 + RAIL / 2 + r,
                           z_arm + 0.6 - (LAD_LEN + r - RAIL / 2)))
    parts.append(lad)
    return trimesh.util.concatenate(parts)


PLATE = 256.0   # Bambu Lab A1 build plate, mm


def write_3mf(objects, path):
    """objects: list of (name, mesh, (x, y)) laid out on one plate; the layout is centred on the A1's
    256 x 256 mm plate so Bambu Studio opens it ready to print."""
    placed = []
    for name, mesh, (dx, dy) in objects:
        m = mesh.copy()
        m.apply_translation((dx, dy, -m.bounds[0][2]))
        placed.append((name, m))
    lo = np.min([m.bounds[0] for _, m in placed], axis=0)
    hi = np.max([m.bounds[1] for _, m in placed], axis=0)
    shift = (PLATE / 2 - (lo[0] + hi[0]) / 2, PLATE / 2 - (lo[1] + hi[1]) / 2, 0)
    res, items = [], []
    for i, (name, m) in enumerate(placed, start=1):
        m.apply_translation(shift)
        assert m.bounds[0][0] >= 0 and m.bounds[0][1] >= 0 and m.bounds[1][0] <= PLATE and m.bounds[1][1] <= PLATE
        v = "\n".join(f'<vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in m.vertices)
        t = "\n".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces)
        res.append(f'<object id="{i}" type="model" name="{name}">\n<mesh>\n<vertices>\n{v}\n</vertices>\n'
                   f'<triangles>\n{t}\n</triangles>\n</mesh>\n</object>')
        items.append(f'<item objectid="{i}"/>')
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">\n'
             '<metadata name="Title">Line-work training miniatures</metadata>\n'
             '<metadata name="Designer">Malcolm Syme</metadata>\n'
             '<metadata name="Copyright">(c) 2026 Malcolm Syme, CC BY-NC 4.0</metadata>\n'
             '<resources>\n' + "\n".join(res) + '\n</resources>\n<build>' + "".join(items) + '</build>\n</model>')
    types = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
             '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", types)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "print")
    os.makedirs(out, exist_ok=True)
    twr, lad, brd = tower(), ladder_a(), board_b()        # chosen versions: ladder A, platform B
    for n, m in (("tower", twr), ("hook-ladder", lad), ("platform", brd)):
        assert m.is_watertight, n
    write_3mf([("Tower", twr, (0, 0))], os.path.join(out, "tower.3mf"))
    write_3mf([("Hook ladder", lad, (0, 0))], os.path.join(out, "hook-ladder.3mf"))
    write_3mf([("Platform", brd, (-BRD_LEN / 2, 0))], os.path.join(out, "platform.3mf"))
    # one plate: tower in the middle, ladder and platform in front of it
    write_3mf([("Tower", twr, (0, 15)),
               ("Hook ladder", lad, (-60, -75)),
               ("Platform", brd, (-20, -85))], os.path.join(out, "line-work-set.3mf"))
    sc = scene()
    sc.apply_translation((0, 0, -sc.bounds[0][2]))
    sc.export(os.path.join(out, "line-work-scene.stl"))
    for n, m in (("tower", twr), ("hook ladder", lad), ("platform", brd)):
        e = m.extents
        print(f"{n:12s} {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm, {m.volume / 1000:.1f} cm3")
