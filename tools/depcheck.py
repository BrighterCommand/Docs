#!/usr/bin/env python3
"""Check that the tools this repository's commands depend on are installed.

    python3 tools/depcheck.py                 # everything, grouped
    python3 tools/depcheck.py --for gates     # the nine gates in tools/README.md
    python3 tools/depcheck.py --for series    # every /series:* command
    python3 tools/depcheck.py --for clips     # one /series:* command
    python3 tools/depcheck.py --list          # the targets --for accepts

Each dependency prints OK with its version, or MISSING with what needs it and how
to install it. A dependency is *required* by some targets and *optional* for
others: bat makes clips colourful, and a clip still renders without it.

Exit codes follow tools/README.md: 1 when a dependency the selection requires is
missing, 0 when everything required is present (optional gaps are warnings), and
2 on bad arguments, because then nothing was checked.

AGENTS.md carries the same table for a reader; this file is the one that runs.
"""

import os
import re
import shutil
import subprocess
import sys

MIN_PYTHON = (3, 9)
DOTNET_MAJOR = 9  # the tools' and episodes' TargetFramework is net9.0
WHISPER_MODEL_DEFAULT = os.path.expanduser('~/.local/share/whisper/ggml-base.en.bin')
WHISPER_MODEL_URL = ('https://huggingface.co/ggerganov/whisper.cpp/resolve/main/'
                     'ggml-base.en.bin')

# The /series:* commands, and the gates as one target. A command missing from a
# dependency's `required` and `optional` does not need it.
TARGETS = {
    'gates': 'the nine gates in tools/README.md',
    'brief': '/series:brief',
    'code': '/series:code',
    'slides': '/series:slides',
    'clips': '/series:clips',
    'script': '/series:script',
    'script-ramble': '/series:script --from-ramble',
    'post': '/series:post',
    'check': '/series:check (tools/episodecheck.py)',
    'voice-corpus': 'regenerating series/voice/ transcripts (gitignored, Q14)',
}
SERIES = [t for t in TARGETS if t != 'gates']


def run(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return (out.stdout + out.stderr).strip()


def first_line(text):
    return text.splitlines()[0].strip() if text else ''


def binary(name, version_args=('--version',)):
    def probe():
        path = shutil.which(name)
        if not path:
            return None
        return first_line(run([path, *version_args])) or path
    return probe


def on_path(name):
    def probe():
        return shutil.which(name)
    return probe


def python_version():
    v = sys.version_info
    if (v.major, v.minor) < MIN_PYTHON:
        return None
    return f'Python {v.major}.{v.minor}.{v.micro} ({sys.executable})'


def python_module(module, attr='__version__'):
    def probe():
        try:
            mod = __import__(module)
        except ImportError:
            return None
        return f'{module} {getattr(mod, attr, "?")} (in {sys.executable})'
    return probe


def dotnet_sdk():
    path = shutil.which('dotnet')
    if not path:
        return None
    sdks = re.findall(r'^(\d+)\.\S+', run([path, '--list-sdks']) or '', re.M)
    usable = [s for s in sdks if int(s) >= DOTNET_MAJOR]
    return f'SDK major(s) {", ".join(sorted(set(usable), key=int))}' if usable else None


def dotnet_runtime():
    path = shutil.which('dotnet')
    if not path:
        return None
    found = re.findall(rf'^Microsoft\.NETCore\.App ({DOTNET_MAJOR}\.\S+)',
                       run([path, '--list-runtimes']) or '', re.M)
    return f'Microsoft.NETCore.App {found[-1]}' if found else None


def whisper_model():
    path = os.environ.get('WHISPER_MODEL', WHISPER_MODEL_DEFAULT)
    return path if os.path.isfile(path) else None


DEPENDENCIES = [
    {
        'name': f'python3 >= {MIN_PYTHON[0]}.{MIN_PYTHON[1]}',
        'probe': python_version,
        'required': ['gates', *SERIES],
        'optional': [],
        'install': 'brew install python, or pyenv; the tools use the standard library only',
    },
    {
        'name': f'.NET SDK >= {DOTNET_MAJOR}',
        'probe': dotnet_sdk,
        'required': ['gates', 'code', 'check'],
        'optional': [],
        'install': f'https://dotnet.microsoft.com/download/dotnet/{DOTNET_MAJOR}.0, '
                   'or: brew install --cask dotnet-sdk',
    },
    {
        'name': f'.NET runtime {DOTNET_MAJOR}.x',
        'probe': dotnet_runtime,
        'required': ['gates', 'code', 'check'],
        'optional': [],
        'install': 'needed to *run* net9.0 projects (optioncheck, episode code) on a newer SDK: '
                   'curl -sSL https://dot.net/v1/dotnet-install.sh | bash -s -- '
                   f'--runtime dotnet --channel {DOTNET_MAJOR}.0',
    },
    {
        'name': 'python-pptx',
        'probe': python_module('pptx'),
        'required': ['slides', 'check'],
        'optional': [],
        'install': 'python3 -m pip install python-pptx  (into the interpreter python3 resolves to)',
    },
    {
        'name': 'vhs',
        'probe': binary('vhs'),
        'required': ['clips'],
        'optional': [],
        'install': 'brew install vhs  (2.0 or later; earlier versions also need ttyd)',
    },
    {
        'name': 'ffmpeg',
        'probe': binary('ffmpeg', ('-version',)),
        'required': ['clips'],
        'optional': [],
        'install': 'brew install ffmpeg  (vhs renders through it)',
    },
    {
        'name': 'ffprobe',
        'probe': binary('ffprobe', ('-version',)),
        'required': ['clips'],
        'optional': ['check'],
        'install': 'brew install ffmpeg  (ships ffprobe; check needs it only when an MP4 exists)',
    },
    {
        'name': 'bat',
        'probe': binary('bat'),
        'required': [],
        'optional': ['clips'],
        'install': 'brew install bat  (syntax colour in clips; tapes fall back to cat)',
    },
    {
        'name': 'whisper-cli',
        'probe': on_path('whisper-cli'),
        'required': ['script-ramble'],
        'optional': [],
        'install': 'brew install whisper-cpp  (transcribes a ramble locally; nothing is uploaded)',
    },
    {
        'name': 'whisper model',
        'probe': whisper_model,
        'required': ['script-ramble'],
        'optional': [],
        'install': f'mkdir -p {os.path.dirname(WHISPER_MODEL_DEFAULT)} && curl -L -o '
                   f'{WHISPER_MODEL_DEFAULT} {WHISPER_MODEL_URL}  '
                   '(about 148 MB; Homebrew does not install one). Or set WHISPER_MODEL to a '
                   'model you have. Full steps, model choice and a test: '
                   'AGENTS.md, "Installing a Whisper Model"',
    },
    {
        'name': 'yt-dlp',
        'probe': binary('yt-dlp'),
        'required': ['voice-corpus'],
        'optional': [],
        'install': 'brew install yt-dlp',
    },
    {
        'name': 'gh',
        'probe': binary('gh'),
        'required': [],
        'optional': ['gates'],
        'install': 'brew install gh && gh auth login  (pull requests and issues)',
    },
]


def needs(dep, targets):
    req = [t for t in targets if t in dep['required']]
    opt = [t for t in targets if t in dep['optional']]
    return req, opt


def main(argv):
    if argv == ['--list']:
        for t, what in TARGETS.items():
            print(f'{t:14} {what}')
        return 0
    if argv and (argv[0] != '--for' or len(argv) != 2):
        print(__doc__.strip().split('\n\n')[1], file=sys.stderr)
        return 2
    if argv:
        want = argv[1]
        targets = SERIES if want == 'series' else [want]
        if any(t not in TARGETS for t in targets):
            print(f'unknown target {want!r}: nothing was checked. '
                  f'Try --list.', file=sys.stderr)
            return 2
    else:
        targets = list(TARGETS)

    missing_required = 0
    missing_optional = 0
    checked = 0
    for dep in DEPENDENCIES:
        req, opt = needs(dep, targets)
        if not req and not opt:
            continue
        checked += 1
        found = dep['probe']()
        if found:
            print(f'OK       {dep["name"]:24} {found}')
            continue
        if req:
            missing_required += 1
            label, who = 'MISSING ', 'required for ' + ', '.join(req)
        else:
            missing_optional += 1
            label, who = 'optional', 'optional for ' + ', '.join(opt)
        print(f'{label} {dep["name"]:24} {who}\n'
              f'         {"":24} install: {dep["install"]}')

    scope = 'everything' if not argv else argv[1]
    print(f'\n{checked} dependencies checked for {scope}: '
          f'{missing_required} required missing, {missing_optional} optional missing.')
    return 1 if missing_required else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
