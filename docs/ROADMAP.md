# MS 3D Printing — Roadmap

Everything still to do. Nothing here is urgent: the developer works at his own pace. What has been done is in
`CHANGELOG.md`, and the story is in `docs/HISTORY.md`.

## Where things stand (November 29, 2026)

- The repository is set up in the shared format, with the mission patch, the licence (CC BY-NC 4.0), the wording
  check and the Project Record built by GitHub after every push.
- The gallery tools are in (`dev/gallery/`, `.github/workflows/gallery.yml`): every design is checked and drawn for
  the portfolio's 3D prints page.
- The work is split into two chats, Files/Repo and Designs.
- No designs yet. Next: the first design.

## Gallery

- [ ] **Hand-off to the portfolio when the gallery is live** (the address
  `https://mcsyme11-byte.github.io/3D-Printing-Files/gallery/index.json` returns the list) (Files/Repo).
- [ ] **Check the first real design's picture** before its first push: a 3MF saved by Bambu Studio itself has not
  been tested. If the picture is wrong, point `"model"` at an STL export of the same part and write a hand-off to the
  portfolio with the 3MF's details (Designs).
- [ ] **Hand-off to the portfolio when the first design is published**, so the page can be checked against a real
  design (Files/Repo).

## Designs

- [ ] **The first design:** the developer chooses what to make; it goes in `designs/<design-name>/` from the template,
  with its `design.json` (Designs).

## Proposals (each needs the developer's go)

- [ ] **Design check, the rest:** the gallery builder already checks `design.json` and the print file. Still open:
  a filled-in README, a file in `source/`, no G-code, and no file near GitHub's 100 MB limit.
- [ ] **Designs table** in the main `README.md`, generated from the design folders (`design.json`).
- [ ] **Branding check** (`dev/brand.py`, as in the Airport-Scenery repository): every README opens with the patch
  or ends with the credit line.
- [ ] **Check before every push** (`.githooks/pre-push`, as in the NASA-ESA-Data-and-API-Projects repository): the
  wording check and the gallery check run before a push leaves the workspace, not only on GitHub.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
