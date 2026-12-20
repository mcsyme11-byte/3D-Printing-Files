# MS 3D Printing · the tree funnel source · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""
Tree funnel v2: a funnel for watering a Christmas tree stand (MS 3D Printing)
Target printer: Bambu Lab A1, PLA or PETG.

Parametric source. Needs Python 3 with numpy, trimesh and manifold3d
(pip install numpy trimesh manifold3d). Run:  python3 tree-funnel.py
Writes ../print/tree-funnel.3mf, flipped into print orientation (rim and tab on the bed, spout up), and
../print/tree-funnel-upright.stl, the same part as it is used, which the gallery draws.

(c) 2026 Malcolm Syme · mcsyme11@gmail.com · CC BY-NC 4.0
"""
import math
import os
import zipfile

import numpy as np
import trimesh

# ---------------- parameters (mm) ----------------
HEIGHT        = 140.0   # total height, spout tip to rim
SPOUT_LEN     = 100.0
SPOUT_OD      = 14.0
MOUTH_OD      = 60.0   # outside of the cone at the top, before the rim
WALL          = 1.6     # measured square to the wall
RIM_WIDTH     = 3.0     # flat lip around the mouth
RIM_THICK     = 2.0
RIBS          = 3       # air ridges on the spout
RIB_SIZE      = 1.2     # how far each ridge stands out, and its width
TAB_LEN       = 12.0    # hanging tab beyond the rim
TAB_WIDTH     = 16.0
TAB_HOLE      = 7.0
SEGMENTS      = 160
# -------------------------------------------------


def revolve_ring(poly, n):
    """Revolve a closed (r, z) polygon (all r > 0) about the Z axis."""
    m = len(poly)
    verts = []
    for r, z in poly:
        for k in range(n):
            t = 2 * math.pi * k / n
            verts.append((r * math.cos(t), r * math.sin(t), z))
    faces = []
    for i in range(m):
        a, b = i * n, ((i + 1) % m) * n
        for k in range(n):
            k2 = (k + 1) % n
            faces += [(a + k, a + k2, b + k2), (a + k, b + k2, b + k)]
    mesh = trimesh.Trimesh(np.array(verts), np.array(faces), process=True)
    trimesh.repair.fix_normals(mesh)
    return mesh


def build():
    ro, ri = SPOUT_OD / 2, SPOUT_OD / 2 - WALL
    z_cone0, z_rim = SPOUT_LEN, HEIGHT - RIM_THICK
    r_top = MOUTH_OD / 2
    slope = (r_top - ro) / (z_rim - z_cone0)              # dr/dz of the cone
    off = WALL * math.sqrt(1 + slope ** 2)                 # horizontal wall offset on the cone
    outer = lambda z: ro + slope * (z - z_cone0)
    z_join = z_cone0 + (ri + off - ro) / slope             # inner spout meets inner cone
    poly = [(ri, 0.0), (ro, 0.0), (ro, z_cone0), (r_top, z_rim),
            (r_top + RIM_WIDTH, z_rim), (r_top + RIM_WIDTH, HEIGHT),
            (outer(HEIGHT) - off, HEIGHT), (ri, z_join)]
    body = revolve_ring(poly, SEGMENTS)

    parts = [body]
    for k in range(RIBS):                                  # air ridges along the spout
        rib = trimesh.creation.box((RIB_SIZE + 0.6, RIB_SIZE, SPOUT_LEN - 4))
        rib.apply_translation((ro + RIB_SIZE / 2 - 0.3, 0, SPOUT_LEN / 2))
        rib.apply_transform(trimesh.transformations.rotation_matrix(2 * math.pi * k / RIBS, (0, 0, 1)))
        parts.append(rib)
    # hanging tab, flush with the rim
    x0 = r_top + RIM_WIDTH - 2
    tab = trimesh.creation.box((TAB_LEN + 2, TAB_WIDTH, RIM_THICK))
    tab.apply_translation((x0 + (TAB_LEN + 2) / 2, 0, HEIGHT - RIM_THICK / 2))
    end = trimesh.creation.cylinder(radius=TAB_WIDTH / 2, height=RIM_THICK, sections=64)
    end.apply_translation((x0 + TAB_LEN + 2, 0, HEIGHT - RIM_THICK / 2))
    parts += [tab, end]
    solid = trimesh.boolean.union(parts, engine="manifold")
    hole = trimesh.creation.cylinder(radius=TAB_HOLE / 2, height=RIM_THICK * 3, sections=48)
    hole.apply_translation((x0 + TAB_LEN + 2, 0, HEIGHT - RIM_THICK / 2))
    return trimesh.boolean.difference([solid, hole], engine="manifold")


def write_3mf(mesh, path, name="Tree Funnel"):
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



if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "print")
    os.makedirs(out, exist_ok=True)
    m = build()
    m.export(os.path.join(out, "tree-funnel-upright.stl"))
    p = m.copy()
    p.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0]))
    p.apply_translation([0, 0, -p.bounds[0][2]])
    write_3mf(p, os.path.join(out, "tree-funnel.3mf"))
    print("watertight:", m.is_watertight, " size mm:", m.extents.round(1), " volume cm3:", round(m.volume / 1000, 1))
