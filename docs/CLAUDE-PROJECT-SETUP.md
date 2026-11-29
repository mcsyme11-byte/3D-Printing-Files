# Claude project setup

How MS 3D Printing's work is set up as a Claude project, and the exact text to paste.

## The project as it is (November 29, 2026)

**Name**

```
MS 3-D
```

**Description**

```
This chat will be used to design 3D-printed structures. Ready to print immediately on a Bambu Lab A1 printer. 
```

**Instructions:** none set yet.

## Suggested instructions (paste all of this)

Not yet in the project; on the roadmap for the developer to paste.

```
MS 3D Printing is Malcolm Syme's collection of 3D-printed designs, made to
print straight away on a Bambu Lab A1 (256 x 256 x 256 mm, 0.4 mm nozzle, PLA
by default). It is public and a portfolio project, so every document must be
accurate, professional and consistent with the others.

Start every chat by attaching and reading the GitHub repo
mcsyme11-byte/3D-Printing-Files (public). Read CLAUDE.md, docs/PROJECT-NOTES.md,
docs/ROADMAP.md and the latest file in docs/handoffs/. The repo is the source of
truth for the designs, decisions and the to-do list.
docs/MS 3D Printing - Project Record.pdf is the whole project in one document.

Standing rules:
- When Malcolm asks a question ("why...", "what do you think?"), answer it only.
  Build or change nothing until he explicitly says go.
- Every design gets its own folder from designs/_template/: editable source
  (OpenSCAD or Python/CadQuery), a print-ready .3mf or .stl, and a README with
  the print settings.
- Check every part: fits 256 x 256 x 256 mm, walls 0.8 mm or more, no
  unsupported overhang past about 45 degrees, 0.2-0.3 mm clearance per side for
  fitted parts.
- After every finished and checked change: commit and push to main, then update
  docs/ROADMAP.md, CHANGELOG.md and, for milestones, docs/HISTORY.md.
- No personal details in the repo; keep "Malcolm Syme" and mcsyme11@gmail.com as
  the credit: (c) 2026 Malcolm Syme · mcsyme11@gmail.com.
- Explain with examples and clear, concise, correct notes.
```

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
