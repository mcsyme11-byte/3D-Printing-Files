<p align="center"><img src="brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Instructions for Claude working in this repo

This repository is Malcolm Syme's **MS 3D Printing**: print-ready designs for a **Bambu Lab A1** (256 × 256 × 256 mm,
0.4 mm nozzle, PLA by default), one folder per design. It is public and a portfolio project: every document must be
accurate, professional and consistent with the others. It is separate from the developer's other projects (Project
Alpha, the Flight Deck Suite, Hot Mic and the portfolio site have their own repositories).

**Start every new chat here:** read `docs/PROJECT-NOTES.md` (decisions, conventions, tools), `docs/ROADMAP.md` (what's
next and every pending to-do) and the latest file in `docs/handoffs/`, if any (its confirmed answers at the top
override older notes). The work lives in a Claude project named **MS 3-D** (`docs/CLAUDE-PROJECT-SETUP.md`).
Also read the CMGitR baseline (mcsyme11-byte/CMGitR): README road plan, CORE-RULES.md, NO-AI-SLOP.md. This
repository's own rules win, except that CMGitR's safety, privacy, confidentiality and accuracy rules are the
minimum. **In every new clone,** run `sh dev/setup-workspace.sh` once (it switches on the commit check), and
`sh dev/read-rules.sh` after every `git pull`: the commit check refuses a commit while `CLAUDE.md` has changed since
it was last read, because the other chat may have added a rule.

**Gallery:** after every push that changes a design, GitHub checks every design and publishes a list and a picture of
each with GitHub Pages (`.github/workflows/gallery.yml`, `dev/gallery/`). The developer's portfolio reads
`https://mcsyme11-byte.github.io/3D-Printing-Files/gallery/index.json` and shows the designs on its 3D prints page,
so a pushed design is public a minute or two later. This repository is the master copy of `dev/gallery/`; the list's
format, the picture sizes, the file names and the look of the pictures change only with a hand-off to the portfolio
chat, and a change to the look starts as a mock-up the developer approves.

**Project Record:** `docs/MS 3D Printing - Project Record.pdf` is the whole project as one PDF, built from the
repository by `docs/record/` (see its README). **GitHub rebuilds it automatically**
(`.github/workflows/project-record.yml`) after every push to main and commits it as "Project Record rebuilt
(automatic)". So: never build or commit the PDF yourself; pull and rebase before every push, since the automatic
commit lands on main; after pushing, check that the automatic commit arrived (`git fetch`, then
`git log -1 origin/main`). **Everything goes in:** a Markdown document not yet listed in `PARTS`
(`docs/record/build_record.js`) lands in a "Newly added documents" Part; when you add a document (such as a new
design's README), add it to its proper Part in the same change. Keep "Where things stand" in `docs/record/front.md`
current. Only the PDF goes on GitHub, no `.docx`.

## Standing rules

- When the developer asks a question ("why…", "what do you think?"), answer it only. Build or change nothing until he
  explicitly says go.
- **One folder per design:** copy `designs/_template/` to `designs/<design-name>/` (lowercase, hyphens). Keep
  `source/`, `print/` and `images/` separate. Ship a print-ready `.3mf` (or `.stl`) and the editable source (OpenSCAD
  or Python/CadQuery preferred), and fill in the design's README, including the print-settings table.
- **Every design has a `design.json`** (fields and limits in `dev/gallery/build_gallery.py`; the example is in
  `designs/_template/`). `"status": "printed"` only once the part has really been printed; `"show": false` for test
  pieces, which never go on the portfolio. The folder name becomes the picture's name and link, so it does not change
  once a design is published. **Before every push that adds or changes a design,** run
  `python3 dev/gallery/build_gallery.py --check`, and look at the picture
  (`python3 dev/gallery/render_design.py <model> <out.webp>`) before the design's first push.
- **Printer limits, checked for every part:** it fits 256 × 256 × 256 mm; walls are at least 0.8 mm; no unsupported
  overhang past about 45° unless supports are noted; fitted parts have 0.2–0.3 mm clearance per side. A part that
  misses one is not ready to print.
- **No sliced G-code** in the repository (it is in `.gitignore`); slice from the `.3mf`.
- **After every change that's finished and checked,** commit and push it to `main` with a short plain-English commit
  message, and update `docs/ROADMAP.md` (remove what's done), `CHANGELOG.md` and, for milestones,
  `docs/HISTORY.md`. A new design also goes in the main `README.md`'s Designs table and in the Designs Part of
  `PARTS`.
- **Public-ready by default:** no personal details in documents, code or design files (no home addresses, PC or user
  names, personal paths, or family details); use generic wording. **Exception: always keep "Malcolm Syme" and
  mcsyme11@gmail.com as the developer, copyright and contact credit**, in the form
  `© 2026 Malcolm Syme · mcsyme11@gmail.com`. **Every Markdown document** starts with the patch (copy the first line
  of `docs/ROADMAP.md`, with the path fixed) and ends with that credit line; **every code file** starts with a credit
  comment, `# MS 3D Printing · <what the file is> · © 2026 Malcolm Syme · mcsyme11@gmail.com` (after a `#!` line,
  if any). Hand-offs keep their own form. `dev/check_wording.py` checks the documents.
- **Licence (decided Nov 29, 2026):** designs and documents are CC BY-NC 4.0; the name, the patch and the tools are
  not covered (`LICENSE.md`).
- **Look:** the "old money" look shared with the developer's other projects (navy, brass, cream, serif type). New
  visual work (renders, pages, logo changes) starts as a mock-up the developer approves.
- **Logo (since Nov 29, 2026):** the MS 3D Printing mission patch in `brand/`, with the rules in `brand/README.md`.
  This repo is the master copy; the portfolio site copies its files from here. Use the PNGs in `brand/export/`, never
  redraw them.
- Offer to do PC steps yourself (Bambu Studio, file moves), and close folder windows afterwards.
- Keep every pending to-do in `docs/ROADMAP.md`; the developer works at his own pace.
- Explain things with examples and clear, concise, correct notes. When teaching a method, give a clear set of rules
  saying which formula or step to use in which situation.
- **Units:** millimetres for dimensions, grams for filament, hours and minutes for print time.

## Chats

The work is split into two chats in the MS 3-D project (decided Nov 29, 2026; the text is in
`docs/CLAUDE-PROJECT-SETUP.md`). A chat changes only what it owns and writes work for the other into a hand-off
(`docs/handoffs/`, `YYYY-MM-DD - <from chat> - <to chat> - <topic>.md`, with hyphens for slashes; CMGitR
`HANDOFFS.md`). A hand-off received is marked `Received YYYY-MM-DD` at the top, and `Done YYYY-MM-DD: <what>` when
finished. Roadmap, change log and history are shared.

| Chat | Owns |
|---|---|
| **Files/Repo** | The repository itself: structure, `CLAUDE.md`, `README.md`, roadmap, change log, history, project notes, the Project Record builder, the wording check, the gallery tools, the licence, `brand/` and hand-offs with other projects |
| **Designs** | Each design's folder in `designs/` (source, print file, images, README, `design.json`), and the design's line in the README's Designs table and in the record's `PARTS` |

## Writing style

Documents, commit messages and comments are neutral, professional project documentation, not conversation: "the
developer" for Malcolm Syme (his full name and email stay in every credit line), "you" for whoever prints from the
documents. Record decisions as dated facts ("Decided Nov 29, 2026: …"), and describe work by what was done, not by
who in a chat did it. `python3 dev/check_wording.py` checks this, and GitHub runs it with the Project Record after
every push.

## Folders

```
designs/            one folder per design (source/, print/, images/, README.md, design.json); _template/ to copy
docs/               ROADMAP, HISTORY, PROJECT-NOTES, CLAUDE-PROJECT-SETUP, handoffs/, record/, the Project Record PDF
brand/              the mission patch (master copy): patch/, export/, build_ms3d_patch.py
dev/                check_wording.py, read-rules.sh, setup-workspace.sh; gallery/ (build_gallery.py, render_design.py)
.githooks/          pre-commit (the commit check)
.github/workflows/  project-record.yml, gallery.yml
```

## Credit wording (decided Dec 8, 2026)

The developer is credited with the idea, design, direction and testing of the work. AI assistance is stated once, plainly, where the project is credited (README, About page, Project Record): "the code is written with Claude, an AI coding assistant". Never "built with Claude" or "prepared with Claude", and no repeated AI credits elsewhere.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
