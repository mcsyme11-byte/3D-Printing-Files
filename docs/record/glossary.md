# Glossary

| Term | Meaning |
|---|---|
| **.3mf** | 3D Manufacturing Format: a print-ready file that keeps the model, plate layout and slicer settings together. Preferred for Bambu Studio. |
| **.stl** | A model as a mesh of triangles only, with no settings or units; widely supported. |
| **Bambu Studio** | Bambu Lab's slicer: turns a model into printer instructions and sends them to the A1. |
| **Bed adhesion** | How well the first layer sticks to the build plate; helped by a brim or a clean plate. |
| **Brim** | Extra rings of material around a part's first layer, to hold it to the plate. |
| **CadQuery** | A Python library for parametric CAD: a design written as code. |
| **Clearance** | The gap left between parts that fit together; 0.2–0.3 mm per side on the A1. |
| **FDM** | Fused deposition modelling: printing by laying down melted plastic in layers, as the A1 does. |
| **G-code** | The machine instructions a slicer makes for one printer; not kept in this repository. |
| **Infill** | The inside of a part, printed as a lighter pattern (for example 15 % gyroid). |
| **Layer height** | The thickness of each printed layer; 0.20 mm by default, 0.12 mm for fine detail. |
| **Nozzle** | Where the melted plastic leaves the print head; 0.4 mm on the A1 by default. |
| **OpenSCAD** | A free, script-based CAD program for parametric models (`.scad`). |
| **Overhang** | A part of a model that sticks out over empty space; up to about 45° prints without support. |
| **Parametric** | A design driven by named dimensions, so changing one number updates the model. |
| **Perimeter (wall)** | The outline loops of each layer; two 0.4 mm perimeters make a 0.8 mm wall. |
| **PLA** | Polylactic acid: the default filament, easy to print, stiff, not for heat. |
| **PETG** | A tougher, more heat-resistant filament than PLA, a little harder to print. |
| **Slicer** | Software that cuts a model into layers and makes the G-code. |
| **STEP** | A standard CAD exchange format (`.step`, `.stp`) that keeps exact geometry. |
| **Support** | Temporary material printed under overhangs, removed after printing. |

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
