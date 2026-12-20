#!/usr/bin/env python3
# MS 3D Printing · Project Record · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# Collects the parts of the Project Record that aren't Markdown files: the repository's history (git), the working
# rules (CLAUDE.md), the declined ideas (docs/PROJECT-NOTES.md) and a map of every file in the repository.
#   python3 -I export_extras.py <repo root> <out.json>

import json
import os
import re
import subprocess
import sys


def git(root, *args):
    return subprocess.run(["git", "-C", root] + list(args), capture_output=True, text=True, check=True).stdout


# what each kind of file is, by path or extension
DESCRIBED = {
    "README.md": "The project in brief: the designs, the printer reference and how a design is added",
    "CLAUDE.md": "The standing rules for work on the repository",
    "CHANGELOG.md": "Every change to the documents and designs",
    "LICENSE.md": "Licence",
    "dev/check_wording.py": "The wording check: neutral, professional wording and no personal details",
    ".github/workflows/project-record.yml": "GitHub Actions: runs the wording check and rebuilds the Project Record after every push",
    ".gitignore": "Files Git leaves out (sliced G-code, temporary record builds, backups)",
    ".gitattributes": "Line endings, and 3D files marked as binary",
    "dev/read-rules.sh": "Shows CLAUDE.md and records which version was read, for the commit check",
    "dev/setup-workspace.sh": "Switches on the commit check in a new clone",
    ".githooks/pre-commit": "The commit check: CLAUDE.md read since its last change, and the wording check on the files committed",
    "dev/gallery/build_gallery.py": "The gallery builder: checks every design and writes the list the portfolio reads",
    "dev/gallery/render_design.py": "Draws a design's gallery picture from its .stl or .3mf",
    ".github/workflows/gallery.yml": "GitHub Actions: checks and draws every design, and publishes the gallery with GitHub Pages",
    "designs/_template/design.json": "Example design.json: the design's entry in the gallery",
}


def first_heading(path):
    try:
        for line in open(path, encoding="utf-8", errors="replace"):
            if line.startswith("# "):
                return line[2:].strip()
    except OSError:
        pass
    return ""


def size(path):
    n = os.path.getsize(path)
    return "%d KB" % max(1, round(n / 1024)) if n >= 1024 else "%d B" % n


def main():
    root, out = sys.argv[1], sys.argv[2]
    commit = git(root, "rev-parse", "--short", "HEAD").strip()
    date = git(root, "log", "-1", "--format=%cs").strip()
    log = [line.split("\t", 2) for line in git(root, "log", "--no-merges", "--format=%cs\t%h\t%s").splitlines()]

    claude = open(os.path.join(root, "CLAUDE.md"), encoding="utf-8").read()
    m = re.search(r"## Standing rules\n(.*?)\n## ", claude, re.S)
    rules = m.group(1).strip() if m else ""

    declined = []
    for line in open(os.path.join(root, "docs", "PROJECT-NOTES.md"), encoding="utf-8"):
        if line.startswith("- Declined ideas:"):
            rest = line.split(":", 1)[1].strip().rstrip(".")
            if rest and rest.lower() != "none yet":
                declined = [x.strip() for x in rest.split(";")]

    files = []
    for rel in git(root, "ls-files").splitlines():
        if rel.endswith("Project Record.pdf"):
            continue
        full = os.path.join(root, rel)
        if rel in DESCRIBED:
            what = DESCRIBED[rel]
        elif rel.endswith(".md"):
            what = first_heading(full)
        elif rel.startswith("brand/"):
            what = "The MS 3D Printing mission patch (see brand/README.md)"
        elif rel.endswith(".gitkeep"):
            what = "Keeps an empty folder in the repository"
        elif rel.startswith("designs/") and "/source/" in rel:
            what = "Editable source of a design"
        elif rel.startswith("designs/") and "/print/" in rel:
            what = "Print-ready file of a design"
        elif rel.startswith("designs/") and "/images/" in rel:
            what = "Render or photo of a design"
        elif rel.startswith("docs/record/"):
            what = "Project Record builder (see docs/record/README.md)"
        else:
            what = ""
        files.append([rel, size(full), what])

    json.dump({"commit": commit, "date": date, "count": len(log), "log": log, "rules": rules, "declined": declined,
               "files": files},
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
