<p align="center"><img src="../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Claude project setup

How MS 3D Printing's work is set up as a Claude project, and the exact text in it.

## The project

**Name**

```
MS 3-D
```

**Description**

```
This chat will be used to design 3D-printed structures. Ready to print immediately on a Bambu Lab A1 printer. 
```

**Chats** (decided Nov 29, 2026): **Files/Repo** and **Designs**.

**Instructions** (pasted Nov 29, 2026; CMGitR line added Dec 20, 2026; paste all of this)

```
MS 3D Printing is Malcolm Syme's collection of 3D-printed designs, made to
print straight away on a Bambu Lab A1 (256 x 256 x 256 mm, 0.4 mm nozzle, PLA
by default). It is public and a portfolio project, so every document must be
accurate, professional and consistent with the others.

Start every chat by attaching and reading the GitHub repo
mcsyme11-byte/3D-Printing-Files (public). Read CLAUDE.md, docs/PROJECT-NOTES.md,
docs/ROADMAP.md and the latest file in docs/handoffs/ (its confirmed answers
override older notes). The repo is the source of truth for the designs,
decisions and the to-do list. docs/MS 3D Printing - Project Record.pdf is the
whole project in one document; GitHub rebuilds it after every push, so never
build or commit it by hand.

Also read the CMGitR baseline (mcsyme11-byte/CMGitR): README road plan,
CORE-RULES.md, NO-AI-SLOP.md. This repository's own rules win, except that
CMGitR's safety, privacy, confidentiality and accuracy rules are the minimum.

Chats (each one changes only what it owns):
- Files/Repo: the repository itself - structure, CLAUDE.md, README.md, roadmap,
  change log, history, project notes, the Project Record builder, the wording
  check, the licence, brand/ (the mission patch) and hand-offs with other
  projects.
- Designs: the designs - each design's folder in designs/ (source, print file,
  images, README with print settings), and the design's line in the README's
  Designs table and in the record's PARTS list.
A chat that finds work for the other chat writes it into a hand-off in
docs/handoffs/ named "YYYY-MM-DD - <chat> - <topic>.md".

Standing rules:
- When Malcolm asks a question ("why...", "what do you think?"), answer it only.
  Build or change nothing until he explicitly says go.
- Every design gets its own folder from designs/_template/: editable source
  (OpenSCAD or Python/CadQuery), a print-ready .3mf or .stl, and a README with
  the print settings.
- Check every part before it is added: fits 256 x 256 x 256 mm, walls 0.8 mm or
  more, no unsupported overhang past about 45 degrees, 0.2-0.3 mm clearance per
  side for fitted parts. No sliced G-code in the repo.
- After every finished and checked change: pull and rebase, commit and push to
  main with a short plain-English message, check that the automatic "Project
  Record rebuilt" commit arrived, and update docs/ROADMAP.md, CHANGELOG.md and,
  for milestones, docs/HISTORY.md.
- Public-ready: no personal details in the repo (addresses, PC or user names,
  personal paths, family details). Always keep the credit line:
  (c) 2026 Malcolm Syme · mcsyme11@gmail.com.
- Licence: designs and documents are CC BY-NC 4.0; the name "MS 3D Printing",
  the patch and the tools are not covered.
- Look: navy, brass, cream and serif type, the same as Malcolm's other projects.
  New visual work starts as a mock-up he approves. Use the patch PNGs in
  brand/export/ and never redraw them.
- Offer to do PC steps yourself (Bambu Studio, file moves), and close folder
  windows afterwards.
- Keep every pending to-do in docs/ROADMAP.md; Malcolm works at his own pace.
- Explain things with examples and clear, concise, correct notes.
```

The instructions predate the gallery. `CLAUDE.md` carries the gallery rules (`design.json`, the check before
pushing), and each chat reads it first, so the instructions need no change for it.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
