<p align="center"><img src="../../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Line-work training miniatures

A set of 1:100 miniatures for showing, in general terms, how a helicopter crew works on a high-voltage line: a
lattice transmission tower, a hook ladder that hangs from the tower's steel, and an insulated platform (a "diving
board") that bridges from the tower to the conductor. They are teaching props only: the shapes are general and are
not taken from any official equipment or procedure.

## Scale

Everything is at **1:100** (1 m real = 10 mm model), so the parts are in proportion to one another. Thin members
are thickened to at least 1 mm so they print on a 0.4 mm nozzle, which makes them a little heavier than true scale.

| Part | Real size | Model size |
|---|---|---|
| Tower | 24 m tall, 6 m base, 5.2 m cross-arms | 128 × 72 × 243.2 mm (on a 72 × 72 × 2.5 mm base plate) |
| Hook ladder (version A) | 4 m × 0.45 m | 42.9 × 6.0 × 5.8 mm |
| Platform (version B) | 5 m × 0.6 m | 53.7 × 7.0 × 7.4 mm |
| A person, for reference | 1.75 m | 17.5 mm |

## The parts

- **Tower:** four legs on a base plate, X-bracing on every face, three cross-arms on each side with an insulator
  string under each tip, and an earth-wire peak. Every panel is at least as tall as it is wide, so each diagonal brace
  climbs at 45° or steeper.
- **Hook ladder (version A):** two rails with rungs every 300 mm (3 mm), and a J-hook on each rail that drops over a
  tower member. The hooks fit over the 1.2 mm cross-arm chords.
- **Platform (version B):** an open ladder-style deck, with a saddle at the tower end that rests against a tower leg
  and an open hook at the line end that drops over the conductor.
- **The conductor** is not printed. Use string or craft wire up to 2 mm thick, tied under an insulator string; the
  platform's hook fits over it.

Ladder versions B (single centre hook) and C (tapered, with stand-offs) and platform versions A (solid deck) and C
(deck with a hand-line) were drawn as alternatives on Dec 6, 2026 and stay in the source; versions A and B were
chosen.

## Files

| File | Purpose |
|---|---|
| `source/line-work-miniatures.py` | Editable source (Python with numpy, trimesh and manifold3d); every part and the alternatives |
| `print/tower.3mf` | The tower, standing on its base plate |
| `print/hook-ladder.3mf` | Hook ladder A, flat on its face with the hooks up |
| `print/platform.3mf` | Platform B, deck down with the hook up |
| `print/line-work-set.3mf` | **All three on one plate, printed in one run** (recommended) |
| `print/line-work-scene.stl` | Everything assembled, with a conductor; the gallery draws this one (not for printing) |
| `design.json` | The design's entry in the portfolio's gallery |

To change a part, edit the numbers in `source/line-work-miniatures.py` and run `python3 line-work-miniatures.py`;
it rewrites every file in `print/`.

## Print settings (Bambu Lab A1)

| Setting | Value |
|---|---|
| Filament | PLA |
| Nozzle | 0.4 mm |
| Layer height | 0.16 mm (finer detail on the small parts; 0.20 mm also works for the tower) |
| Walls | 2 |
| Infill | 15% (only the base plate and the platform's saddle have any) |
| Supports | **Tree (auto)** for all three: under the tower's cross-arms and insulators, and under the hook tips of the ladder and platform |
| Brim | Not needed for the tower; the base plate holds it down |
| Orientation | As saved in each `.3mf` |
| Est. time / material | — |

**Why supports:** the cross-arms stick straight out from the tower and the insulator sheds are flat discs, so they
need tree supports; the horizontal braces between the legs print as bridges. On the ladder and platform, only the
free ends of the hooks hang in the air.

## Checks

- Fits the build plate: the tower is 128 × 72 × 243.2 mm, inside 256 × 256 × 256 mm; the set plate is
  128 × 140 mm.
- Thinnest feature: 1.0 mm (ladder rungs and platform rungs); every member is at least 0.8 mm.
- Overhang: diagonal braces climb at 45° or steeper; cross-arms, insulator sheds and hook tips need the supports
  noted above.
- Fit: the ladder's hooks have a 3.2 mm gap over 1.2 mm chords, and the platform's hook a 2.4 mm gap for wire up to
  2 mm, so both drop on loosely.
- Every printed part is a closed (watertight) mesh, so it slices cleanly.

## Versions

- **v1** (Dec 6, 2026): first version. Tower, hook ladder A and platform B, at 1:100. Every print file is laid out
  centred on the A1's 256 × 256 mm plate, so it opens in Bambu Studio ready to print.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
