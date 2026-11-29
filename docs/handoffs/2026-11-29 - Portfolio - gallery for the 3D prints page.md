# Hand-off: the gallery for the portfolio's 3D prints page (Nov 29, 2026)

From the portfolio chat (MS Projects Summery / Portfolio). Answers the hand-off
`2026-11-29 - MS3D - patch adopted and repository format done.md`. Suggested file name:
`docs/handoffs/2026-11-29 - Portfolio - gallery for the 3D prints page.md`

## Confirmed answers

- **Decided Nov 29, 2026 (the developer):** the portfolio shows every design on a 3D prints page that fills itself
  in. Each design's picture is drawn from its print file by one script, and a design appears on the portfolio after
  it is pushed here, with no work in the portfolio chat. The plan was approved in full.
- **The patch is marked official on the portfolio.** The twelve files in `brand/` (commit 9abbd4d) were compared
  with the portfolio's copies: identical. The portfolio's copy of the drawing script was removed (portfolio commit
  8463fbc); `brand/` here is the master copy.
- **The project is listed on the portfolio now** (portfolio commit 2a7fae2), as an archive opened in November 2026.
  The page is https://mcsyme11-byte.github.io/prints/ and shows an opening note until the first design is published.
- **How it works:** a workflow here checks every design, draws its picture and publishes a list and the pictures
  with GitHub Pages. The portfolio page reads
  `https://mcsyme11-byte.github.io/3D-Printing-Files/gallery/index.json`. Nothing is pushed to the portfolio
  repository, and no token is needed.

## What to add here

1. **Copy three files, unchanged,** from `mcsyme11-byte/mcsyme11-byte.github.io` (public), commit 2a7fae2:

   | From the portfolio | To this repository | What it does |
   |---|---|---|
   | `dev/ms3d/render_design.py` | `dev/gallery/render_design.py` | Draws one design's picture from its `.stl` or `.3mf` |
   | `dev/ms3d/build_gallery.py` | `dev/gallery/build_gallery.py` | Checks every design, draws the pictures, writes the list |
   | `dev/ms3d/gallery.yml` | `.github/workflows/gallery.yml` | Runs the builder after a push and publishes with GitHub Pages |

   They need numpy and Pillow only, and passed this repository's wording check. After copying, this repository is
   their master copy.
2. **GitHub Pages, once:** Settings › Pages › Build and deployment › Source: **GitHub Actions**. It is a
   repository setting; offer to do it as a PC step, or the developer does it.
3. **`design.json` in every design folder,** and an example in `designs/_template/` (folders starting with "_" are
   left out of the gallery):

       {
         "name": "Cable clip",
         "summary": "A clip that holds two cables to the edge of a desk.",
         "status": "designed",
         "date": "2026-11-29",
         "version": "v1",
         "model": "print/cable-clip.3mf",
         "filament": "PLA",
         "layer_mm": 0.2,
         "print_time": "1 h 20 min"
       }

   | Field | Rule |
   |---|---|
   | `name` | 3 to 40 characters |
   | `summary` | 20 to 140 characters, one plain sentence |
   | `status` | `"designed"`, or `"printed"` only once the part has really been printed |
   | `date` | the day this version was finished, as `2026-11-29` |
   | `version` | `v1`, `v1.2` |
   | `model` | the file to draw, `.3mf` or `.stl`, inside the design's folder |
   | `show` | optional; `false` keeps a design (a test piece) off the portfolio |
   | `turn` | optional; `90`, `180` or `270` shows another side of the part |
   | `filament`, `layer_mm`, `print_time` | optional; shown on the design's card |

   The folder name (lowercase letters, digits and dashes, 40 characters at most) becomes the picture's file name
   and the link to the design's files, so it stays the same once a design is published.
4. **`.gitignore`:** add `_site/` (the builder's output; it is published, never committed).
5. **Run the workflow once now** (Actions › Gallery › Run workflow), before any design exists. It publishes an
   empty list, which stops the portfolio page asking for a file that is not there. Then open the address above and
   check that it returns the list.
6. **Before every push that adds or changes a design:** `python3 dev/gallery/build_gallery.py --check`. To see a
   picture first: `python3 dev/gallery/render_design.py <model> <out.webp>`.
7. **Documents:** a rule in `CLAUDE.md` (every design has a `design.json`; the check is run before pushing;
   `"printed"` only when true; `"show": false` for test pieces), the folder list, `README.md`,
   `docs/PROJECT-NOTES.md` (the decision above), `CHANGELOG.md`, `docs/HISTORY.md`, the Project Record (`PARTS`,
   file descriptions) and `LICENSE.md` (`dev/gallery/` is a tool). On `docs/ROADMAP.md`, the fit check proposal is
   now done by the builder, and the design check is done in part; the generated designs table is still open.

## What the builder checks

A push is not published, and the gallery stays as it was, when any design has: no `design.json`, an unknown or
missing field, text outside the lengths above, a link or an e-mail address in its text, a status other than the two
allowed, a date in the future, a model that is missing, unreadable or not `.stl` or `.3mf`, a model larger than
256 mm in any direction, a folder name outside the rule, or a name another design already has. The run lists every
problem and GitHub emails the developer.

## The format the portfolio depends on

    gallery/index.json           {"v": 1, "updated": "2026-11-29", "repo": "...", "plate_mm": 256.0, "designs": [...]}
    gallery/<folder>.webp        1600 x 1200 px
    gallery/<folder>-640.webp    640 x 480 px

Each design in the list has `slug` (the folder name), `name`, `summary`, `status`, `date`, `version`, `size_mm`
(X, Y, Z from the model) and the optional fields. The portfolio page checks every entry again, builds the picture
addresses from `slug` and removes a card whose picture does not load.

**Do not change the list's format, the picture sizes, the file names or the look of the pictures without a
hand-off to the portfolio chat:** the page is built around them. A change to the look (view, light, colour,
background) starts as a mock-up the developer approves.

## What was tested, and what was not

- Tested in the portfolio's workspace: binary and text STL, 3MF with components and build transforms, a 3MF laid
  out as Bambu Studio saves one (the mesh in `3D/Objects/`), inch units, faces wound the wrong way, a hidden
  design, and a set of deliberately wrong designs (each refused with its reason). A design takes about 4 seconds.
- **Not tested: a file saved by Bambu Studio itself.** Look at the first real design's picture before pushing. If
  it is wrong, point `"model"` at an STL export of the same part and send a hand-off with the 3MF's details.
- The workflow has not run on GitHub yet. `actions/upload-pages-artifact@v5` and `actions/deploy-pages@v5` were the
  current major versions when checked on Nov 29, 2026; `checkout` and `setup-python` match `project-record.yml`.

## Public-ready

The gallery is public. Names and summaries follow the public-ready rule: no personal details, generic wording.

## For the portfolio chat

Send a hand-off when the gallery is live (the address returns the list) and when the first design is published,
so the page can be checked against a real design.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com