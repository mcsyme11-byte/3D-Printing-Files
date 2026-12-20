<p align="center"><img src="../../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Project Record

**`docs/MS 3D Printing - Project Record.pdf`** is the whole of MS 3D Printing in one document: where it stands, the
roadmap, the history, the change log, every design, a map of every file, the decisions and working rules, the logo
and licence, the repository history and a glossary. Only the PDF is kept; the Word file the builder lays it out in
is temporary.

It is built from this repository, never edited by hand, and **rebuilt automatically on GitHub** after every push to
main: `.github/workflows/project-record.yml` runs the wording check and the build below, and commits the record
("Project Record rebuilt (automatic)"). Each edition matches the repository at the commit named on its cover and in
Document control. It can also be run by hand: GitHub › Actions › Project Record › Run workflow.

## Build

The automatic build runs exactly this. To build by hand (only if the automatic run failed), use a clone with full
history: a shallow clone cuts the Repository History chapter short.

```
sh docs/record/build.sh     # writes docs/MS 3D Printing - Project Record.pdf
```

Needs python3 (with pypdf and fontTools), node with the npm packages `docx` and `marked`, and LibreOffice
(`soffice`). The layout matches the developer's other Project Records, in the shared navy and brass.

| File | What it does |
|---|---|
| `build.sh` | Runs everything below, then checks the record for personal details (a user folder, or any e-mail address except the developer's) and stops if it finds one |
| `build_record.js` | Lays out the document: cover, Document control, Contents, and the Parts. `PARTS` at the top lists which repository document goes in which Part |
| `export_extras.py` | Builds the parts that aren't Markdown files: the git history, the working rules and the file map |
| `page_map.py` | Measures which page each Part and chapter starts on, for the page numbers in the Contents |
| `fonts.sh` | Build machine only: installs Gelasio, which matches Georgia's letter widths, so the page numbers come out right |
| `front.md` | About this record, the project at a glance, where things stand, and how the work is done (keep "Where things stand" current) |
| `glossary.md` | The glossary |

## What is left out

`docs/handoffs/` (working notes between chats) and `docs/CLAUDE-PROJECT-SETUP.md` (how the Claude project is set up).

## Adding a document

Add it to the right Part in `PARTS` (`build_record.js`) in the same change; a new design's README goes in the
Designs Part. A document not listed there still goes in, in a "Newly added documents" Part, until it is moved.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
