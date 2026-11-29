# Hand-off: repository format, automatic functions and the mission patch (Nov 29, 2026)

From the portfolio chat (MS Projects Summery / Portfolio), for the MS3D chat and the repository
`mcsyme11-byte/3D-Printing-Files`. Suggested file name:
`docs/handoffs/2026-11-29 - Portfolio - repository format and mission patch.md`

## Confirmed answers

- The repository was read at commit a2357ac (Nov 29, 2026): `README.md`, `CLAUDE.md`, `.gitattributes`,
  `.gitignore` and `designs/_template/`. It has none of the shared structure yet.
- The mission patch is drawn and published: portfolio repository `mcsyme11-byte/mcsyme11-byte.github.io` (public),
  folder `brand/patches/`, commit d5c375b. Ring wording: "MS 3D PRINTING".
- The developer's other repositories share one format. The closest model is **Project-Alpha** (private; attach it
  through the developer's GitHub connection): one folder per build there, one folder per design here, and no
  website. **NASA-ESA-Data-and-API-Projects** is public and has the same Project Record builder, so it can be read
  without extra access.

## 1. The shared format

What every repository has, and where to copy it from (paths are in Project-Alpha unless noted):

    README.md                     opens with the patch, ends with the credit line
    CLAUDE.md                     the standing rules (shape below)
    CHANGELOG.md                  "# Change log", dated sections, newest first
    LICENSE.md                    see "Decisions for the developer"
    brand/                        README.md, patch/ (SVGs), export/ (PNGs), the drawing script
    dev/check_wording.py          the wording check
    docs/PROJECT-NOTES.md         Decisions, Conventions, Tools, Declined ideas
    docs/ROADMAP.md               where things stand, then every pending to-do as a checklist
    docs/HISTORY.md               milestones, dated headings, oldest first
    docs/CLAUDE-PROJECT-SETUP.md  the Claude project's name, description and instructions, word for word
    docs/handoffs/                YYYY-MM-DD - <chat> - <topic>.md
    docs/record/                  the Project Record builder (section 2)
    docs/<Project> - Project Record.pdf   built by GitHub, never by a chat
    .github/workflows/project-record.yml

**`CLAUDE.md`, in this order** (copy the shape from Project-Alpha's, keep this repository's own rules):

1. What the repository is, and that it is separate from the developer's other projects.
2. "Start every new chat here": read `docs/PROJECT-NOTES.md`, `docs/ROADMAP.md` and the latest file in
   `docs/handoffs/` (its confirmed answers at the top override older notes).
3. The Project Record paragraph (section 2).
4. Standing rules. Shared ones to carry over:
   - A question ("why…", "what do you think?") is answered only; nothing is built or changed until the developer
     says go.
   - After every finished and checked change: commit and push to `main` with a short plain-English message; update
     `docs/ROADMAP.md` (remove what is done), `CHANGELOG.md` and, for milestones, `docs/HISTORY.md`.
   - Public-ready by default: no personal details (addresses, PC or user names, personal paths, family details).
     Exception: "Malcolm Syme" and mcsyme11@gmail.com stay as the developer, copyright and contact credit.
   - Look: the shared "old money" look (navy, brass, cream, serif type). New visual work starts as a mock-up the
     developer approves.
   - Logo: the mission patch in `brand/`; use the PNGs in `brand/export/`, never redraw them.
   - Offer to do PC steps, and close folder windows afterwards.
   - Every pending to-do lives in `docs/ROADMAP.md`; the developer works at his own pace.
   - Explain with examples and clear, concise, correct notes.
   - The existing rules stay: Bambu Lab A1 limits, the fit, wall and overhang checks, no sliced G-code, one
     folder per design from `designs/_template/`.
5. Writing style: neutral, professional project documentation, not conversation. "The developer" for
   Malcolm Syme (name and e-mail stay in every credit line). Decisions as dated facts ("Decided Nov 29, 2026: …").
   Work described by what was done, not by who in a chat did it.
6. Folders: a short tree.

**Credit line.** The shared form is `© 2026 Malcolm Syme · mcsyme11@gmail.com` (year, middle dot). The repository
now uses `© Malcolm Syme — mcsyme11@gmail.com`; change it everywhere, including `designs/_template/README.md`.

**Colours** (public source: NASA-ESA-Data-and-API-Projects, `docs/DESIGN.md`): navy `#141B26`, deep `#0C1119`,
brass `#C0A062` (bright `#E2C88E`, dim `#7E6A45`), cream `#EDE6D3`, muted `#98A0AB`, green `#8FB996`. Serif type:
Georgia, with Gelasio as its twin where Georgia is missing.

## 2. Automatic functions

**Applies now: copy from Project-Alpha.**

| Function | Files | What it does |
|---|---|---|
| Project Record | `.github/workflows/project-record.yml`, `docs/record/` (`build.sh`, `build_record.js`, `export_extras.py`, `page_map.py`, `fonts.sh`, `front.md`, `glossary.md`, `README.md`) | After every push to `main`, GitHub builds the whole repository into one PDF and commits it as "Project Record rebuilt (automatic)" |
| Wording check | `dev/check_wording.py` (run as the first step of the same workflow) | Refuses a first name on its own, chat narration, assistant-style phrases, street addresses, user folders, and any e-mail except the developer's |
| Personal-details check | inside `docs/record/build.sh` | Stops the build if a user folder or another e-mail address would reach the PDF |

Rules that come with the Project Record (they go into `CLAUDE.md`):

- Never build or commit the PDF by hand. Only the PDF is kept, no `.docx`.
- Pull and rebase before every push, because the automatic commit lands on `main`.
- After pushing, check that the automatic commit arrived (`git fetch`, then `git log -1 origin/main`).
- Every Markdown document goes in. One not listed in `PARTS` (`docs/record/build_record.js`) lands in a "Newly
  added documents" Part, so each new design's README is added to `PARTS` in the same change.
- Keep "Where things stand" in `docs/record/front.md` current.

What to change when copying the builder (it names Project Alpha throughout):

- The PDF name, `docs/MS 3D Printing - Project Record.pdf`, in `build.sh`, the workflow (including
  `paths-ignore`), `build_record.js`, `docs/record/README.md` and `CLAUDE.md`.
- `PARTS` in `build_record.js`. Suggested: Introduction (`front.md`, `README.md`); Status and Roadmap; Project
  History; Change Log; Designs (each design's README); Repository Files; Decisions and Working Rules; Logo,
  Credits and Licence; Repository History; Glossary.
- The cover patch path (`brand/export/ms3d-patch-512.png`) and the file groups (`designs/`, `docs/`, `brand/`).
- File descriptions in `export_extras.py`; `front.md` and `glossary.md` rewritten for this repository.
- `.gitignore`: add `*.docx` and `~$*` (temporary record builds).
- `check_wording.py`: add `.scad` to the file types, and keep `docs/CLAUDE-PROJECT-SETUP.md` in its skip list.
- Run `sh docs/record/build.sh` once in the workspace as a test and read the PDF page by page; do not commit it.

**Optional: exists elsewhere, worth it only if needed.**

| Function | Where | When it is worth adding |
|---|---|---|
| Check before every push (`.githooks/pre-push`, `dev/setup.sh`) | NASA-ESA-Data-and-API-Projects | To run the wording check before a push leaves the workspace, not only on GitHub |
| Commit check (`.githooks/pre-commit`, `dev/read-rules.sh`, `dev/setup-workspace.sh`) | Flight-Deck-Suite, Airport-Scenery | Only when several chats change `CLAUDE.md`; not needed for one chat |
| Branding check (`dev/brand.py`) | Airport-Scenery | Checks that every document opens with the patch and ends with the credit line; useful here, with one README per design |

**Does not apply:** the data jobs and data health check, the page, style and document checks for websites, version
tags, the release process and packages, and the Windows build.

**Not built anywhere yet: proposals only, each needs the developer's go.**

- A design check: every folder in `designs/` has a filled-in README, a file in `source/` and in `print/`, no
  G-code, and no file near GitHub's 100 MB limit.
- A fit check: every `.stl` within 256 × 256 × 256 mm.
- A designs table in the main `README.md`, generated from the design folders.

## 3. The mission patch

Source: `mcsyme11-byte/mcsyme11-byte.github.io`, commit d5c375b. Copy under the same file names:

| From the portfolio | To this repository | Use |
|---|---|---|
| `brand/patches/ms3d-patch.svg` | `brand/patch/` | The patch as a vector, lettering as outlines (no font needed) |
| `brand/patches/ms3d-mark.svg` | `brand/patch/` | The mark: rim, inner ring, block and nozzle, no lettering |
| `brand/patches/ms3d-mark-small.svg` | `brand/patch/` | The small mark: a heavy rim and the block alone |
| `brand/patches/ms3d-patch-1024.png`, `-512`, `-256`, `-128` | `brand/export/` | The patch PNGs, transparent background |
| `brand/patches/ms3d-mark-128.png`, `-64` | `brand/export/` | The mark PNGs |
| `brand/patches/ms3d-mark-small-32.png`, `-24`, `-16` | `brand/export/` | The small mark PNGs |
| `dev/build_ms3d_patch.py` | `brand/build_ms3d_patch.py` | Draws the three SVGs; writes to `brand/patch/` by default |

- **Which version, by size:** the patch at 64 px and larger; the mark from about 32 to 63 px; the small mark from
  16 to 31 px. Use the PNG nearest above the size shown.
- **Where it goes:** the top of `README.md` (the 256 px file, shown at 160 px, centred, as Project-Alpha's README
  does) and the cover of the Project Record (the 512 px file).
- **`brand/README.md`:** model it on Project-Alpha's: the files, the size table, where the patch is used, and the
  note that the centre is original line art and the lettering is outlined from Gelasio (SIL Open Font License).
- **To change it:** run `python3 brand/build_ms3d_patch.py <Gelasio regular .woff or .ttf>` (npm package
  `@fontsource/gelasio`, the one `docs/record/fonts.sh` installs), then render the PNGs again from the SVGs with a
  transparent background. Never edit the files by hand. A change to how it looks starts as a mock-up.
- **After copying:** compare each file with the portfolio's copy; they must be identical.
- **Marks:** "MS 3D Printing" and the patch are the developer's marks and are not covered by any open licence
  chosen for the designs. Footer for the README: `© 2026 Malcolm Syme · mcsyme11@gmail.com`.

## 4. Order of work

1. Copy the patch into `brand/` and write `brand/README.md`.
2. Add the documents of section 1 and rewrite `CLAUDE.md` and `README.md` to the shared shape.
3. Add the wording check and the Project Record, test the build, then push and confirm the automatic commit.
4. Write a hand-off back to the portfolio chat (below).

## Decisions for the developer

- **Licence.** The repository is public and has no licence. Project-Alpha keeps all rights reserved; the NASA
  repository uses MIT with the name and patch excluded. Printable designs usually take a Creative Commons licence
  instead; the developer chooses.
- **Ring wording.** "MS 3D PRINTING" was chosen from the README's title. A different wording is a one-line change
  in the script (`NAME`), made before the patch is adopted.
- **Claude project setup.** `docs/CLAUDE-PROJECT-SETUP.md` needs the project's exact name and instructions.

## For the portfolio chat

Once the patch is in `brand/` here, this repository is its master copy. Send a short hand-off naming the commit,
and say when the first design is in. The portfolio then lists the project, marks the patch as official and
removes its own copy of the drawing script.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com