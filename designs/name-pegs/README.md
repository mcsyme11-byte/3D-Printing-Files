<p align="center"><img src="../../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Name pegs

Personalised cribbage pegs: a name in raised letters on a base of the same outline, with a tapered pin that fits a
standard 1/8 in (3.2 mm) cribbage hole. Each peg prints flat, in two colours, with no supports. Any name can be made
from the source; the example plate in `print/` uses the name "Alex".

## Size (example "Alex")

| Part | Size |
|---|---|
| Whole peg | 41.7 × 10.4 × 4.4 mm (length grows with the name: 5 letters are about 48–50 mm) |
| Letters | 7.5 mm cap height, Poppins Bold with softened corners; raised 1.2 mm |
| Base | 3.2 mm thick, a 1.2 mm border around the letters |
| Pin | 16 mm long, octagonal, tapering from 2.5 mm to 3.2 mm across the flats (2.0 mm chamfered tip) |

**Fit in a 1/8 in (3.175 mm) hole:** the pin's corners reach 3.18 mm at 10 mm from the tip, so it slides about
10 mm in and then wedges snug. The octagonal shape lies flat on the bed and prints without support; its lower faces
are at exactly 45°.

## Files

| File | Purpose |
|---|---|
| `source/name-pegs.py` | Editable source (Python with numpy, shapely, trimesh, mapbox-earcut and matplotlib); every size at the top |
| `print/alex-pegs.3mf` | Example plate: three "Alex" pegs, each in two parts (base on filament 1, letters on filament 2), centred on the A1 plate |
| `design.json` | The design's entry in the portfolio's gallery |

**Making pegs with other names:** `python3 name-pegs.py NAME [NAME ...] --copies 3` writes one plate per name
(`<name>-pegs.3mf`) to `print/`. The script uses Poppins Bold (SIL Open Font Licence, free from Google Fonts): put
`Poppins-Bold.ttf` next to the script, have it installed, or pass `--font` with another bold font. Names for a
particular order are not kept in this repository.

## Print settings (Bambu Lab A1 with AMS lite)

| Setting | Value |
|---|---|
| Filament | PLA for both colours: filament 1 the peg colour, filament 2 the letter colour |
| Nozzle | 0.4 mm |
| Layer height | 0.20 mm (the colour change falls exactly on the 3.2 mm layer) |
| Walls | 2 |
| Infill | 15% |
| Supports | None |
| Orientation | Flat, as saved in the `.3mf` |
| Est. time / material | About 20–22 min and 3.9–4.6 g per plate of three, including the colour-change purge (Bambu Studio estimate) |

**Colours:** each peg is one object with two parts. On opening, check in the object list that each peg's
"letters" part is on the letter colour's filament; if it is not, select the letters parts and set their filament.
Because every letter sits above 3.2 mm and everything below is base, the printer changes filament once per plate.

**Both colours must be PLA.** PLA letters do not bond to a PETG base: on a plate printed with an orange PETG base and
white PLA letters, the letters lifted off and tangled while the bases printed cleanly. Bambu Studio sliced that
combination without a warning. Plates printed with Bambu PLA Metal (blue) or a copper PLA base and Bambu PLA Aero
(white) letters printed cleanly.

## Checks

- Fits the build plate: about 42–50 mm per peg; a plate of three is up to about 50 × 54 mm.
- Thinnest feature: letter strokes at least 1.8 mm; base border 1.2 mm; every wall is at least 0.8 mm.
- Overhang: none past 45°; no supports.
- Fit: the pin wedges in a 1/8 in hole about 10 mm deep (measured on the model; not yet tried in a real board).
- Each part is a closed (watertight) mesh and each base is one solid piece, so it slices cleanly.

## Versions

- **v1** (Dec 18, 2026): first version; printed Dec 19, 2026 (three plates of three pegs).

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
