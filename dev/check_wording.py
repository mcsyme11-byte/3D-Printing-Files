#!/usr/bin/env python3
# MS 3D Printing · the wording check · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# Checks the repository's documents against CLAUDE.md's writing rules: neutral, professional wording ("the
# developer", never a first name on its own), no chat narrating its own work, no assistant-style phrases, and no
# personal details (addresses, user folders, e-mail addresses other than the developer's). Run by GitHub with the
# Project Record after every push (.github/workflows/project-record.yml) and by hand:
#   python3 dev/check_wording.py        (exit 1 lists every problem)
# Left out on purpose: docs/CLAUDE-PROJECT-SETUP.md (the claude.ai project's instructions, kept word for word).
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = ('.md', '.txt', '.py', '.js', '.yml', '.sh', '.json', '.scad')
SKIP_FILES = {'dev/check_wording.py',            # it names the patterns it looks for
              'docs/CLAUDE-PROJECT-SETUP.md'}    # pasted into the Claude project word for word

EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
EMAIL_OK = {'mcsyme11@gmail.com', 'noreply@anthropic.com', '41898282+github-actions[bot]@users.noreply.github.com'}

RULES = [
    ('first name', re.compile(r'\bMalcolm\b(?!\s+Syme)'), None),
    ('chat narration', re.compile(r'\bClaude\s+(copies|copied|runs|ran|will|wrote|writes|did|does|checks|checked|built|builds|made|makes|fixed|added|asks|asked|reads|says|said|thinks|tried)\b'), {'CLAUDE.md'}),
    ('assistant tone', re.compile(r"(?i)\b(I'll|we'll|let's|happy to|great question|hope this helps)\b"), None),
    ('street address', re.compile(r'\b\d{2,5}\s+[A-Z][a-z]+\s+(Way|Street|St|Road|Rd|Drive|Dr|Avenue|Ave|Crescent|Cres)\b'), None),
    ('user folder', re.compile(r'(?i)(C:\\Users\\[A-Za-z0-9]|/Users/[A-Za-z0-9])'), None),
]


def files():
    out = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    for f in out:
        if f and f.endswith(TEXT) and f not in SKIP_FILES:
            yield f


def main():
    problems = []
    for f in files():
        try:
            lines = open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read().split('\n')
        except (OSError, IsADirectoryError):
            continue
        for n, line in enumerate(lines, 1):
            for name, rx, allowed in RULES:
                if allowed and f in allowed:
                    continue
                if rx.search(line):
                    problems.append('%s:%d  %s  "%s"' % (f, n, name, line.strip()[:140]))
            for m in EMAIL.findall(line):
                if m not in EMAIL_OK and not m.endswith('@example.com'):
                    problems.append('%s:%d  e-mail address  "%s"' % (f, n, m))
    if problems:
        print('Wording check: %d problem%s (CLAUDE.md, "Writing style"):' % (len(problems), '' if len(problems) == 1 else 's'))
        print('\n'.join(problems))
        return 1
    print('Wording check: no problems.')
    return 0


sys.exit(main())
