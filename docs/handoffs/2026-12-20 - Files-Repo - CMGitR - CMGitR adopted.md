# Handoff, Dec 20, 2026: MS 3-D Files/Repo to CMGitR — CMGitR adopted

## Confirmed
- Done Dec 20, 2026: MS 3D Printing (mcsyme11-byte/3D-Printing-Files, public) follows CMGitR, by
  `modules/adopt-cmgitr.md` steps 1 to 8.

## Why
Return handoff for "2026-12-20 - CMGitR - MS3D Files-Repo - start using CMGitR".

## What is needed
1. Mark Umber (`3B2616`) as adopted for MS 3D Printing in `modules/project-record/COLOURS.md`.

## Already done
- **CLAUDE.md** and **docs/CLAUDE-PROJECT-SETUP.md:** the CMGitR line added to "Start every new chat here" and to the
  Claude project instructions. Commit 9dcd2f5.
- **Project Record colour:** `const COVER = '3B2616'` in `docs/record/build_record.js`, used in the two cover-band
  fills only; `node --check` passed. The automatic rebuild (commit 750d435) passed; page 1 shows the Umber band, the
  patch and "built from repository commit 9dcd2f5"; Contents page numbers are filled in; no "Newly added documents".
- **PROJECTS.md:** the MS 3D Printing line was checked against the repo (name, repo and visibility, Claude project
  "MS 3-D", summary, colour). All correct, so it was not edited.
- **Recorded:** `CHANGELOG.md` (Dec 20, 2026) and `docs/PROJECT-NOTES.md` › Decisions.
- **Checks:** wording ✓, gallery check (4 designs) ✓, diff only the intended 5 files ✓, Project Record run ✓.
- **Designs chat:** told by handoff (`docs/handoffs/2026-12-20 - Files-Repo - Designs - CMGitR adopted.md`).

## Facts to rely on
- The repo names the private CMGitR repo in plain text (CLAUDE.md, the setup page, PROJECT-NOTES, CHANGELOG, and so the
  public Project Record), with no link and no CMGitR content, as the adoption step's line prescribes. Worth checking
  against `CORE-RULES.md` section 2 ("never link to them from a public page or repo").
- Worth sharing: this repo's GitHub-Pages gallery (`dev/gallery/`, `.github/workflows/gallery.yml`) publishes a
  checked JSON list and pictures that the portfolio reads, with no token and no push to the portfolio repo.

## Open questions
- None.

## Done when
- Umber is marked adopted in `COLOURS.md`. Nothing more is needed here.

Credit: Malcolm Syme · mcsyme11@gmail.com
