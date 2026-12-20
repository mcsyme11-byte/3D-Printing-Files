<p align="center"><img src="../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# MS 3D Printing logo

MS 3D Printing's logo is its **mission patch**: a print head's nozzle over a layered block, inside a green inner ring
(green marks a current project), with "MS 3D PRINTING" and the start year, 2026, on a brass-rimmed navy ring, in the
shared navy-and-brass style of the developer's other projects. It was drawn for the developer's portfolio site
(mcsyme11-byte.github.io, commit d5c375b) and adopted here on November 29, 2026. **This folder is the master copy**:
when the patch changes, it changes here first, and the portfolio copies the new files.

The centre is original line art drawn for this project, not taken from an icon set. The lettering is converted to
outlines from Gelasio (SIL Open Font License), so the SVGs look the same on every device without a font.

## Files

| File | What it is |
|---|---|
| `patch/ms3d-patch.svg` | The patch as a vector, lettering as outlines |
| `patch/ms3d-mark.svg` | The mark: rim, inner ring, block and nozzle, no lettering |
| `patch/ms3d-mark-small.svg` | The small mark: a heavy rim and the block alone |
| `export/ms3d-patch-1024.png`, `-512`, `-256`, `-128` | **The patch PNGs to use**, transparent background |
| `export/ms3d-mark-128.png`, `-64` | **The mark PNGs to use** |
| `export/ms3d-mark-small-32.png`, `-24`, `-16` | **The small mark PNGs to use** |
| `build_ms3d_patch.py` | Draws the three SVGs (see "Changing the patch") |

## Which version, by size

| Shown at | Use |
|---|---|
| 64 px and larger | the patch |
| about 32–63 px | the mark |
| 16–31 px | the small mark |

Use the PNG nearest above the size shown, for example the 256 px file shown at 160 px.

## Where it is used

- The top of the main `README.md` (256 px file, shown at 160 px, centred).
- The cover of the Project Record (512 px file).

## Changing the patch

1. Run `python3 brand/build_ms3d_patch.py <Gelasio regular .woff or .ttf>`. The font comes from the npm package
   `@fontsource/gelasio`, the one `docs/record/fonts.sh` installs. The script writes to `brand/patch/`.
2. Render the PNGs again from the SVGs, with a transparent background, at the sizes listed above.
3. Never edit the files by hand. A change to how the patch looks starts as a mock-up the developer approves; the ring
   wording is `NAME` in the script.

## Credit

"MS 3D Printing" and its patch are marks of Malcolm Syme. They are not covered by the Creative Commons licence on the
designs (`LICENSE.md`).

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
