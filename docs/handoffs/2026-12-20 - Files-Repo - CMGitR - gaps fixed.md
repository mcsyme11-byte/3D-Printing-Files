# Handoff, Dec 20, 2026: MS 3-D Files/Repo to CMGitR — gaps fixed

## Confirmed
- Dec 20, 2026: the developer gave the go-ahead to fix every gap against CMGitR in 3D-Printing-Files.

## Why
Follow-up to "2026-12-20 - Files-Repo - CMGitR - CMGitR adopted".

## What is needed
1. Nothing beyond the earlier handoff (mark Umber adopted in `modules/project-record/COLOURS.md`).
2. Optional, for `modules/checks/`: the three adaptations below, if they suit other repos.

## Already done
- Commit f58e1c4; the Project Record rebuild (98fd32b) and the Gallery run passed.
- The patch on the first line and `© 2026 Malcolm Syme · mcsyme11@gmail.com` as the last line of every repository
  document; credit comment in `brand/build_ms3d_patch.py`; `CHANGELOG.md` back in newest-first order.
- Commit check from `modules/checks/template` (Preflight b9fcc8f): `.githooks/pre-commit`, `dev/read-rules.sh`,
  `dev/setup-workspace.sh`. Hand-off file names now `<from> - <to> - <topic>`, with Received and Done lines.
- The design folders' READMEs and scripts are the Designs chat's; sent to it by handoff.

## Facts to rely on
- Adaptations worth sharing: (1) the pre-commit hook without `check_safety.py`, for repos with no app code;
  (2) the branding rule added to the existing `dev/check_wording.py` (with `--files`) instead of a second script;
  (3) hand-offs exempt from the first-name rule only, since they are kept word for word, while the e-mail, path and
  address rules still apply to them in a public repo.
- No `checks.yml` was added: `project-record.yml` already runs `dev/check_wording.py` first, after every push.

## Open questions
- None.

## Done when
- Nothing needs to be sent back.

Credit: Malcolm Syme · mcsyme11@gmail.com
