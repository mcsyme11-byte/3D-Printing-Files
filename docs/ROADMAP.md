# MS 3D Printing — Roadmap

Everything still to do. Nothing here is urgent: the developer works at his own pace. What has been done is in
`CHANGELOG.md`, and the story is in `docs/HISTORY.md`.

## Where things stand (November 29, 2026)

- The repository is set up in the shared format, with the mission patch, the licence (CC BY-NC 4.0), the wording
  check and the Project Record built by GitHub after every push.
- No designs yet. Next: the first design.

## Designs

- [ ] **The first design:** the developer chooses what to make; it goes in `designs/<design-name>/` from the template.
- [ ] **Tell the portfolio site when the first design is in**, so it lists the project (a hand-off in
  `docs/handoffs/`).

## Repository

- [ ] **Claude project instructions:** the MS 3-D project on claude.ai has a description but no instructions; the
  suggested text is in `docs/CLAUDE-PROJECT-SETUP.md`, for the developer to paste.

## Proposals (each needs the developer's go)

- [ ] **Design check:** every folder in `designs/` has a filled-in README, a file in `source/` and in `print/`, no
  G-code, and no file near GitHub's 100 MB limit; run by GitHub with the wording check.
- [ ] **Fit check:** every `.stl` within 256 × 256 × 256 mm.
- [ ] **Designs table** in the main `README.md`, generated from the design folders.
- [ ] **Branding check** (`dev/brand.py`, as in the Airport-Scenery repository): every README opens with the patch
  or ends with the credit line.
- [ ] **Check before every push** (`.githooks/pre-push`, as in the NASA-ESA-Data-and-API-Projects repository): the
  wording check runs before a push leaves the workspace, not only on GitHub.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
