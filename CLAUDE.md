# Instructions for Claude

This repo archives 3D-printable designs for a **Bambu Lab A1** (256 × 256 × 256 mm, 0.4 mm nozzle, PLA by default).

- Each design lives in `designs/<design-name>/` — copy `designs/_template/` to start. Keep `source/`, `print/` and `images/` separate.
- Ship a print-ready `.3mf` (or `.stl`) plus the editable source (OpenSCAD or Python/CadQuery preferred), and fill in the design's README print-settings table.
- Check every part fits the build plate, has walls ≥ 0.8 mm, and avoids unsupported overhangs past ~45° unless supports are noted.
- Don't commit sliced G-code; it's in `.gitignore`.
- Don't put personal info (real PC/user names, file paths, addresses) in files. The only exception is the credit line: © Malcolm Syme — mcsyme11@gmail.com.
- Commit and push each new or updated design to `main` with a short message like `Add cable-clip v1`.
