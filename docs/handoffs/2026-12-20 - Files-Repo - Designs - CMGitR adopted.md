Received 2026-12-20

Done 2026-12-20: the Designs chat read CMGitR's README road plan, CORE-RULES.md, NO-AI-SLOP.md, FORMAT-CHECKS.md
and HANDOFFS.md. No design files changed.

# Handoff, Dec 20, 2026: Files/Repo to Designs — CMGitR adopted

## Confirmed
- Decided Dec 20, 2026: the project follows the CMGitR baseline (mcsyme11-byte/CMGitR, private). Its safety,
  privacy, confidentiality and accuracy rules are the minimum; on everything else, this repository's rules win.

## Why
Every Claude project now shares one baseline. The Designs chat works under it from its next chat on.

## What is needed
1. At the start of each Designs chat, read `CLAUDE.md` (it now points to CMGitR), then CMGitR's `README.md` road plan,
   `CORE-RULES.md` and `NO-AI-SLOP.md`.
2. Before every push, run CMGitR's `FORMAT-CHECKS.md` for each file changed, and recheck after every fix.
3. New handoff file names: `YYYY-MM-DD - <from chat> - <to chat> - <topic>.md` (CMGitR `HANDOFFS.md`).

## Already done
- `CLAUDE.md`, `docs/CLAUDE-PROJECT-SETUP.md`, `CHANGELOG.md`, `docs/PROJECT-NOTES.md` updated; the Project Record
  cover is Umber (`3B2616`). Commit 9dcd2f5; the automatic rebuild (750d435) passed.

## Facts to rely on
- No design files were changed (`git show --stat 9dcd2f5`).

## Open questions
- None.

## Done when
- The next Designs chat reads CMGitR as above. Nothing needs to be sent back.

Credit: Malcolm Syme · mcsyme11@gmail.com
