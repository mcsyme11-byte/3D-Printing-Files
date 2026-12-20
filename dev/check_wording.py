#!/usr/bin/env python3
# MS 3D Printing · the wording check · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# Checks the repository's documents against CLAUDE.md's writing rules: neutral, professional wording ("the
# developer", never a first name on its own), no chat narrating its own work, no assistant-style phrases, and no
# personal details (addresses, user folders, e-mail addresses other than the developer's). It also refuses a
# document without the patch on its first line and the credit line at its end (CMGitR repo-format). Run by GitHub
# with the Project Record after every push (.github/workflows/project-record.yml), by the commit check
# (.githooks/pre-commit) on the files being committed, and by hand:
#   python3 dev/check_wording.py                  (exit 1 lists every problem)
#   python3 dev/check_wording.py --files <files>  (only those files)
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
    if '--files' in sys.argv:
        out = sys.argv[sys.argv.index('--files') + 1:]
    else:
        out = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    for f in out:
        if f and f.endswith(TEXT) and f not in SKIP_FILES:
            yield f


# Documents that start with the patch and end with the credit line (CLAUDE.md, "Public-ready"; CMGitR repo-format).
# Left out: the Project Record's own parts, hand-offs (kept word for word), and the design folders, whose READMEs the
# Designs chat brings in line (hand-off of Dec 20, 2026); the template folder is checked.
PATCH = 'ms3d-patch-'
CREDIT = '© 2026 Malcolm Syme · mcsyme11@gmail.com'
BRAND_SKIP = {'docs/record/front.md', 'docs/record/glossary.md', 'docs/CLAUDE-PROJECT-SETUP.md'}


def branding(f, text):
    if not f.endswith('.md') or f in BRAND_SKIP or f.startswith('docs/handoffs/'):
        return []
    if f.startswith('designs/') and not f.startswith('designs/_template/'):
        return []
    out = []
    if PATCH not in text.split('\n', 1)[0]:
        out.append('%s:1  document without the patch on its first line (copy the first line of docs/ROADMAP.md, with the path fixed)' % f)
    if CREDIT not in '\n'.join(text.rstrip().split('\n')[-2:]):
        out.append('%s  document without the credit line at its end ("%s")' % (f, CREDIT))
    return out


def main():
    problems = []
    for f in files():
        try:
            text = open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read()
        except (OSError, IsADirectoryError):
            continue
        lines = text.split('\n')
        problems += branding(f, text)
        for n, line in enumerate(lines, 1):
            for name, rx, allowed in RULES:
                if allowed and f in allowed:
                    continue
                if name == 'first name' and f.startswith('docs/handoffs/'):
                    continue          # hand-offs from other chats are kept word for word (CMGitR HANDOFFS.md)
                if rx.search(line):
                    problems.append('%s:%d  %s  "%s"' % (f, n, name, line.strip()[:140]))
            for m in EMAIL.findall(line):
                if m not in EMAIL_OK and not m.endswith('@example.com'):
                    problems.append('%s:%d  e-mail address  "%s"' % (f, n, m))
    if problems:
        print('Wording check: %d problem%s (CLAUDE.md, "Writing style" and "Public-ready"):' % (len(problems), '' if len(problems) == 1 else 's'))
        print('\n'.join(problems))
        return 1
    print('Wording check: no problems.')
    return 0


sys.exit(main())
