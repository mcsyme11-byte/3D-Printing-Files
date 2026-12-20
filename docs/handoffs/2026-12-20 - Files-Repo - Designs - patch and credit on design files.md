Received 2026-12-20

Done 2026-12-20: patch line and credit line on the four design READMEs, credit comment on the four sources
(commit 224956f); handoff back to Files/Repo written.

# Handoff, Dec 20, 2026: Files/Repo to Designs — patch and credit on design files

## Confirmed
- Decided Dec 20, 2026 (the developer's go): every Markdown document starts with the patch and ends with the credit
  line, and every code file starts with a credit comment (CMGitR `modules/repo-format.md`; `CLAUDE.md`,
  "Public-ready").

## Why
The repository documents and tools now follow this. The design folders are the Designs chat's, so they are left to it.

## What is needed
1. In each design's `README.md` (`line-work-miniatures`, `mini-table`, `name-pegs`, `tree-funnel`):
   - first line, then a blank line:
     `<p align="center"><img src="../../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>`
   - last line (already there in all four): `© 2026 Malcolm Syme · mcsyme11@gmail.com`
2. In each `source/*.py`, a first line before the docstring:
   `# MS 3D Printing · <design name> source · © 2026 Malcolm Syme · mcsyme11@gmail.com`
3. New designs: copy `designs/_template/README.md`, which now has the patch line.
4. Run `sh dev/setup-workspace.sh` once per clone and `sh dev/read-rules.sh` after every `git pull` (the new commit
   check refuses a commit otherwise), then `python3 dev/check_wording.py`, and push.
5. Write a short handoff back to Files/Repo when done, so the design-folder exception in `dev/check_wording.py` can be
   removed (`docs/ROADMAP.md`, Repository).

## Already done
- The patch and credit line on every other document, the credit comment in `brand/build_ms3d_patch.py`, and the
  commit check (`.githooks/pre-commit`, `dev/read-rules.sh`, `dev/setup-workspace.sh`).

## Facts to rely on
- `python3 dev/check_wording.py` passes with the design folders left out of the branding rule (`branding()`).

## Open questions
- None.

## Done when
- The four READMEs open with the patch, the four scripts open with the credit comment, the checks pass, and a
  handoff back to Files/Repo says so.

Credit: Malcolm Syme · mcsyme11@gmail.com
