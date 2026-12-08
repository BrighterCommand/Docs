#!/usr/bin/env python3
"""Obligation 4, read in both directions, over `.claude/commands` files.

    python3 spec/019-tooling_friction/probe/permcheck.py [--raw] FILE...

For each command file it parses the frontmatter `allowed-tools` and the prose after it, and reports

  MISSING    a tool the prose names that no grant permits
  UNREACHED  a grant that nothing in the prose reaches

What the prose *names* is read mechanically:

  - shell commands: every inline code span, `!`-injection and fenced-block line is split on
    `|`, `||`, `&&`, `;`, `(`, `$(`, `<(`; a segment whose first word is a known binary is a command.
    A span that is exactly a repo tool's bare name (`pagelint`, `optioncheck`, ...) names the
    command that runs it.
  - Claude Code tools: the capitalised name (`Read`, `Agent`, `AskUserQuestion`, ...), case-sensitive.

A grant is *reached* when a named command matches it, when its tool is named, or — for `Read`,
`Write` and `Edit` only — when the prose uses the lowercase verb. Anything else is a judgement, and
the judgements are `RULINGS` below: each is pinned to a regex the prose must still match, so a
ruling whose evidence is edited away stops applying and the finding comes back. `--raw` ignores the
rulings and prints the mechanical findings alone.

Grant syntax: `Bash(P:*)` permits a command that is `P` or starts `P `, where `*` inside `P`
matches one word (`python3 tools/*.py`). `Bash(P:G)` with any other `G` is read as `P` with an
argument matching the glob `G` (`test:spec/*`), as spec 014's checker read it.

Exit 1 when anything is MISSING or UNREACHED after the rulings, else 0.
"""
import fnmatch
import os
import re
import sys

BINARIES = {
    'git', 'python3', 'python', 'dotnet', 'gh', 'ls', 'cat', 'echo', 'grep', 'wc', 'test', 'sed',
    'awk', 'find', 'head', 'tail', 'diff', 'sort', 'rm', 'mv', 'cp', 'mkdir', 'touch', 'xargs',
    'curl', 'bash', 'sh', 'npm',
}
REPO_TOOLS = {
    'pagelint': 'python3 tools/pagelint.py',
    'linkcheck': 'python3 tools/linkcheck.py',
    'symbolcheck': 'python3 tools/symbolcheck.py',
    'versioncheck': 'python3 tools/versioncheck.py',
    'blockcheck': 'python3 tools/blockcheck.py',
    'urlmap': 'python3 tools/urlmap.py',
    'optioncheck': 'dotnet run --project tools/optioncheck',
}
CLAUDE_TOOLS = {
    'Read', 'Write', 'Edit', 'MultiEdit', 'Glob', 'Grep', 'Agent', 'AskUserQuestion', 'Skill',
    'Bash', 'WebFetch', 'WebSearch', 'TodoWrite', 'NotebookEdit',
}
VERBS = {'Read': r'reads?', 'Write': r'writes?', 'Edit': r'edits?'}

# (file basename, 'grant' | 'named', grant or command, regex the prose must match, reason)
RULINGS = [
    ('tasks.md', 'grant', 'Bash(test:spec/*)', r'a `\.design-approved` file in the spec directory',
     'step 1 checks a file exists without naming a binary (spec 014 phase 6 precedent)'),
    ('tasks.md', 'grant', 'Bash(wc:*)', r'\*\*two methods\s+that agree\*\*',
     'obligation 1 asks for a second counting method, and `wc -l` is the obvious one '
     '(spec 014 phase 6: recorded, not removed)'),
    ('tasks.md', 'grant', 'Edit', r'Point the user at `/spec:review` when it is ready for approval',
     'a tasks.md revised after review is edited, not rewritten'),
    ('implement.md', 'grant', 'Bash(test:spec/*)', r'Verify tasks are approved \(a `\.tasks-approved` file',
     'step 1 checks a file exists without naming a binary (spec 014 phase 6 precedent)'),
    ('implement.md', 'grant', 'Grep', r'Read tasks\.md for the next incomplete task',
     'step 2 finds the next `- [ ]` line, and the prose\'s own searches are `grep`; Grep is the '
     'dedicated tool for both'),
    ('implement.md', 'grant', 'Glob', r'a `\.tasks-approved` file in the spec directory',
     'step 1 checks a file exists in a directory the prose names only by pattern; the weakest '
     'reach here, recorded rather than removed (spec 014 phase 6 precedent)'),
    ('ralph-implement.md', 'grant', 'Bash(test:*)', r'If `RALPH_STOP` exists at the repository root',
     'Step 0.1 and Step 1.1 check a file exists without naming a binary'),
    ('ralph-implement.md', 'grant', 'Bash(dotnet build:*)', r'rebuild the pins and `blockcheck`',
     'Step 4 rebuilds the pins and blockcheck, which tools/README.md row 9 does with `dotnet build`'),
    ('ralph-implement.md', 'grant', 'Grep', r'\*\*Select\*\* the next unchecked task',
     'Step 1.2 finds the next `- [ ]` line, and Step 5 counts them with `grep -c`; Grep is the '
     'dedicated tool'),
    ('ralph-implement.md', 'grant', 'Glob', r'Verify `spec/\{current-spec\}/\.tasks-approved` exists',
     'Step 0.1 checks a file exists at a path given as a pattern; the weakest reach here, recorded '
     'rather than removed (spec 014 phase 6 precedent)'),
    ('ralph-implement.md', 'named', 'git push', r'\*\*Never\*\* `git commit`, `git push`',
     'named only to forbid it to the sub-agent; no grant is wanted'),
]

SPAN = re.compile(r'(``?)(.+?)\1', re.S)
SEP = re.compile(r'\s*(?:\|\||&&|\||;|\$\(|<\(|\()\s*')


def parse(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        sys.exit(f'{path}: no frontmatter')
    grants = []
    for line in m.group(1).splitlines():
        if line.startswith('allowed-tools:'):
            grants = [g.strip() for g in re.findall(r'[A-Za-z]+(?:\([^)]*\))?', line[len('allowed-tools:'):])]
    offset = text[:m.end()].count('\n')
    return grants, text[m.end():], offset


def commands_in(chunk):
    out = []
    for seg in SEP.split(chunk.strip()):
        seg = seg.strip().lstrip('$ ').rstrip(')').strip()
        words = seg.split()
        if words and words[0] in BINARIES and len(words) > 1:
            out.append(seg)
    if chunk.strip() in REPO_TOOLS:
        out.append(REPO_TOOLS[chunk.strip()])
    return out


def named(body, offset):
    """[(line, kind, name)] — kind 'cmd' or 'tool'."""
    found = []
    lines = body.split('\n')
    in_fence = False
    for i, line in enumerate(lines, start=offset + 1):
        if re.match(r'\s{0,3}```', line):
            in_fence = not in_fence
            continue
        chunks = [line] if in_fence else []
        if not in_fence:
            chunks += [m.group(2) for m in SPAN.finditer(line)]
        for c in chunks:
            for cmd in commands_in(c):
                found.append((i, 'cmd', cmd))
        for t in CLAUDE_TOOLS:
            if re.search(rf'(?<![\w.-]){t}(?![\w-])', line):
                found.append((i, 'tool', t))
    return found


def split_grant(g):
    m = re.fullmatch(r'(\w+)\((.*)\)', g)
    if not m:
        return g, None, None
    tool, inner = m.groups()
    if inner.endswith(':*'):
        return tool, inner[:-2], None
    if ':' in inner:
        p, a = inner.split(':', 1)
        return tool, p, a
    return tool, inner, None


def permits(grant, cmd):
    tool, prefix, argglob = split_grant(grant)
    if tool != 'Bash' or prefix is None:
        return False
    pw, cw = prefix.split(), cmd.split()
    if len(cw) < len(pw) or not all(fnmatch.fnmatchcase(c, p) for c, p in zip(cw, pw)):
        return False
    if argglob is not None:
        return any(fnmatch.fnmatchcase(a, argglob) for a in cw[len(pw):])
    return True


def check(path, raw):
    base = os.path.basename(path)
    grants, body, offset = parse(path)
    names = named(body, offset)
    rulings = [] if raw else [r for r in RULINGS if r[0] == base]
    flat = body  # rulings match across line breaks

    def ruled(kind, what):
        for r in rulings:
            if r[1] == kind and r[2] == what:
                m = re.search(r[3], flat)
                if m:
                    return offset + 1 + flat[:m.start()].count('\n'), r[4]
        return None

    print(f'== {path}')
    print(f'   allowed-tools ({len(grants)}): {", ".join(grants)}')
    missing = unreached = 0

    print('   -- named -> grant')
    seen = set()
    for line, kind, name in names:
        if (kind, name) in seen:
            continue
        seen.add((kind, name))
        lines = sorted({l for l, k, n in names if (k, n) == (kind, name)})
        at = ','.join(map(str, lines))
        if kind == 'tool':
            ok = name in grants
            by = name if ok else None
        else:
            by = next((g for g in grants if permits(g, name)), None)
        if by:
            print(f'   ok        :{at:<12} {name!r:<60} <- {by}')
            continue
        r = ruled('named', name.split()[0] + ' ' + name.split()[1] if kind == 'cmd' else name)
        if r:
            print(f'   ruled     :{at:<12} {name!r:<60} <- ruling at :{r[0]}: {r[1]}')
        else:
            missing += 1
            print(f'   MISSING   :{at:<12} {name!r}')

    print('   -- grant -> prose')
    for g in grants:
        tool, prefix, _ = split_grant(g)
        hits = []
        if tool == 'Bash' and prefix is not None:
            hits = sorted({l for l, k, n in names if k == 'cmd' and permits(g, n)})
            how = 'command'
        else:
            hits = sorted({l for l, k, n in names if k == 'tool' and n == g})
            how = 'named'
            if not hits and g in VERBS:
                hits = sorted({offset + 1 + i for i, ln in enumerate(body.split('\n'))
                               if re.search(rf'\b{VERBS[g]}\b', ln)})
                how = 'verb'
        if hits:
            print(f'   ok        {g:<48} <- {how} at :{",".join(map(str, hits[:8]))}{"..." if len(hits) > 8 else ""}')
            continue
        r = ruled('grant', g)
        if r:
            print(f'   ruled     {g:<48} <- prose at :{r[0]}: {r[1]}')
        else:
            unreached += 1
            print(f'   UNREACHED {g}')
    print(f'   => {missing} missing, {unreached} unreached')
    return missing, unreached


def main(argv):
    raw = '--raw' in argv
    files = [a for a in argv if a != '--raw']
    if not files:
        print(__doc__)
        return 2
    tm = tu = 0
    for f in files:
        m, u = check(f, raw)
        tm += m
        tu += u
    print(f'TOTAL: {tm} missing, {tu} unreached across {len(files)} files')
    return 1 if tm or tu else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
