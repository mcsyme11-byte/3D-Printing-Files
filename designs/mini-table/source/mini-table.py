# MS 3D Printing · the mini table source · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""
Mini table v1: a miniature round pedestal table (MS 3D Printing)
Target printer: Bambu Lab A1, PLA or PETG.

Parametric source. Needs Python 3 with numpy and trimesh (pip install numpy trimesh).
Run from anywhere:  python3 mini-table.py
Writes ../print/mini-table.3mf, already flipped into print orientation (tabletop on the bed), and
../print/mini-table-upright.stl, the same part standing upright, which the gallery draws.

Dimensions below are set in inches, as drawn; the model is exported in millimetres.

(c) 2026 Malcolm Syme · mcsyme11@gmail.com · CC BY-NC 4.0
"""
import math
import os
import zipfile

import numpy as np
import trimesh

IN = 25.4  # mm per inch

# ---------------- parameters (inches) ----------------
TOTAL_HEIGHT   = 2.0
TOP_DIAMETER   = 3.5
TOP_THICKNESS  = 0.5
POST_DIAMETER  = 0.5
BASE_DIAMETER  = 1.5
BASE_THICKNESS = 0.25
FILLET_RADIUS_MM = 3.0      # curved joints where post meets top and base
SEGMENTS = 180              # smoothness of round parts
PRINT_UPSIDE_DOWN = True    # tabletop flat on the bed
# -----------------------------------------------------


def profile_mm():
    """(r, z) outline of the upright table, bottom centre -> top centre."""
    H = TOTAL_HEIGHT * IN
    rt, tt = TOP_DIAMETER / 2 * IN, TOP_THICKNESS * IN
    rp = POST_DIAMETER / 2 * IN
    rb, tb = BASE_DIAMETER / 2 * IN, BASE_THICKNESS * IN
    f = FILLET_RADIUS_MM
    z_top_under = H - tt

    pts = [(0.0, 0.0), (rb, 0.0), (rb, tb)]
    # lower fillet: from base top surface curving up into the post
    cx, cz = rp + f, tb + f
    for a in np.linspace(math.pi * 1.5, math.pi, 24):      # 270deg -> 180deg
        pts.append((cx + f * math.cos(a), cz + f * math.sin(a)))
    # upper fillet: from the post curving out onto the tabletop underside
    cx, cz = rp + f, z_top_under - f
    for a in np.linspace(math.pi, math.pi * 0.5, 24):      # 180deg -> 90deg
        pts.append((cx + f * math.cos(a), cz + f * math.sin(a)))
    pts += [(rt, z_top_under), (rt, H), (0.0, H)]

    # drop consecutive duplicates
    clean = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - clean[-1][0]) > 1e-9 or abs(p[1] - clean[-1][1]) > 1e-9:
            clean.append(p)
    return clean


def revolve(profile, n):
    verts, faces, ring_index = [], [], []
    for r, z in profile:
        if r < 1e-9:                       # point on the axis: single vertex
            ring_index.append([len(verts)] * n)
            verts.append((0.0, 0.0, z))
        else:
            start = len(verts)
            for k in range(n):
                t = 2 * math.pi * k / n
                verts.append((r * math.cos(t), r * math.sin(t), z))
            ring_index.append(list(range(start, start + n)))
    for i in range(len(profile) - 1):
        a, b = ring_index[i], ring_index[i + 1]
        for k in range(n):
            k2 = (k + 1) % n
            q = [a[k], a[k2], b[k2], b[k]]
            tri1, tri2 = (q[0], q[1], q[2]), (q[0], q[2], q[3])
            for tri in (tri1, tri2):
                if len(set(tri)) == 3:
                    faces.append(tri)
    mesh = trimesh.Trimesh(np.array(verts), np.array(faces), process=True)
    trimesh.repair.fix_normals(mesh)
    return mesh


def write_3mf(mesh, path, name="Mini Table"):
    v = "\n".join(f'<vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in mesh.vertices)
    t = "\n".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in mesh.faces)
    model = f'''<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">
<metadata name="Title">{name}</metadata>
<metadata name="Designer">Malcolm Syme</metadata>
<metadata name="Copyright">(c) 2026 Malcolm Syme, CC BY-NC 4.0</metadata>
<resources>
<object id="1" type="model" name="{name}">
<mesh>
<vertices>
{v}
</vertices>
<triangles>
{t}
</triangles>
</mesh>
</object>
</resources>
<build><item objectid="1"/></build>
</model>'''
    types = '''<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
</Types>'''
    rels = '''<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>'''
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", types)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "print")
    os.makedirs(out, exist_ok=True)
    mesh = revolve(profile_mm(), SEGMENTS)
    upright = mesh.copy()
    upright.apply_translation([0, 0, -upright.bounds[0][2]])
    upright.export(os.path.join(out, "mini-table-upright.stl"))
    if PRINT_UPSIDE_DOWN:
        mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0]))
    mesh.apply_translation([0, 0, -mesh.bounds[0][2]])   # sit on the bed (z = 0)

    write_3mf(mesh, os.path.join(out, "mini-table.3mf"))

    ext = mesh.extents
    print(f"watertight: {mesh.is_watertight}  volume: {mesh.volume/1000:.1f} cm^3")
    print(f"size (mm): {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f}")
    return mesh


if __name__ == "__main__":
    main()
