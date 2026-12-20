# AGENTS.md

Notes for coding agents, and people, setting this repository up on a new machine. `CLAUDE.md` is
the authority on documentation standards and the spec workflow, and `tools/README.md` on the gates
and their expected figures; this file covers only what has to be **installed** before either can
run.

## Check Your Machine First

```bash
python3 tools/depcheck.py                # everything
python3 tools/depcheck.py --for gates    # what the nine gates need
python3 tools/depcheck.py --for series   # what the /series:* commands need
python3 tools/depcheck.py --list         # every target --for accepts
```

It prints each dependency as `OK` with its version, or `MISSING` with what needs it and the command
that installs it. It exits **1** when something the selection *requires* is missing, **0** when only
optional tools are absent, and **2** on bad arguments, since then nothing was checked: the same
contract as the gates. Run it before a session on a new machine, and whenever a command fails with
*command not found*.

## Tool Dependencies

`tools/depcheck.py` is the list that runs; this table is the same list for a reader. Change both
together.

| Tool | Needed by | Required? | Install (macOS) |
|---|---|---|---|
| `python3` ≥ 3.9 | every gate and command | required | `brew install python` or pyenv. The tools use the standard library only |
| .NET SDK ≥ 9 | `optioncheck`, `blockcheck`, `/series:code`, `/series:check` | required | <https://dotnet.microsoft.com/download/dotnet/9.0>, or `brew install --cask dotnet-sdk` |
| .NET runtime 9.x | running `net9.0` projects (optioncheck, episode code) | required | `curl -sSL https://dot.net/v1/dotnet-install.sh \| bash -s -- --runtime dotnet --channel 9.0`. A newer SDK *builds* `net9.0` without it, but cannot *run* it |
| `python-pptx` | `/series:slides` (`tools/makedeck.py`), `/series:check` | required | `python3 -m pip install python-pptx`, into the interpreter `python3` resolves to |
| `vhs` ≥ 2.0 | `/series:clips` | required | `brew install vhs`. Versions before 2.0 also need `ttyd` |
| `ffmpeg`, `ffprobe` | `/series:clips`; `/series:check` when an MP4 exists | required for clips | `brew install ffmpeg` |
| `bat` | `/series:clips` | optional | `brew install bat`: syntax colour in clips; tapes fall back to `cat` |
| `whisper-cli` | `/series:script --from-ramble` | required for that route | `brew install whisper-cpp`: transcribes locally, nothing is uploaded |
| whisper model | `/series:script --from-ramble` | required for that route | Not installed by Homebrew — see [Installing a Whisper Model](#installing-a-whisper-model) |
| `yt-dlp` | regenerating `series/voice/` transcripts | optional | `brew install yt-dlp`. The transcripts are gitignored (spec 019, Q14), so a fresh clone has none |
| `gh` | pull requests and issues | optional | `brew install gh && gh auth login` |

## Installing a Whisper Model

`brew install whisper-cpp` installs the `whisper-cli` program but **no model and no script to fetch
one**, so the ramble route (`/series:script --from-ramble`) cannot run until you download a model
yourself. Nothing is uploaded at any point: the model runs on your machine, which is why the series
uses it rather than an unlisted video upload.

**1. Download the model** — `base.en`, English-only, about 148 MB:

```bash
mkdir -p ~/.local/share/whisper
curl -L -o ~/.local/share/whisper/ggml-base.en.bin \
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en.bin
```

**2. Confirm it is found** — this should now exit 0:

```bash
python3 tools/depcheck.py --for script-ramble
```

**3. Optionally, try it on a recording.** `whisper-cli` wants 16 kHz mono WAV, so convert first with
`ffmpeg`:

```bash
ffmpeg -i ramble.m4a -ar 16000 -ac 1 ramble.wav
whisper-cli -m ~/.local/share/whisper/ggml-base.en.bin -f ramble.wav -otxt   # writes ramble.wav.txt
```

**Choosing a different model.** If `base.en` mishears technical names — auto-captions turned
*Kafka* into "CFA" — use `small.en` instead: about 488 MB, slower, more accurate. Change the
filename in the URL, keep the file anywhere, and point the check at it:

```bash
echo 'export WHISPER_MODEL=~/.local/share/whisper/ggml-small.en.bin' >> ~/.zshenv
source ~/.zshenv
```

**Put it in `~/.zshenv`, not `~/.zshrc`.** zsh reads `~/.zshenv` for every shell, including the
non-interactive ones that scripts and coding agents run; `~/.zshrc` is read only by interactive
terminals, so a variable set there can be invisible to `depcheck` when an agent runs it. In bash,
the equivalent is `~/.bashrc` plus `~/.bash_profile`. With the model at the default path, no
variable is needed at all.

`tools/depcheck.py` looks at `$WHISPER_MODEL` first, then
`~/.local/share/whisper/ggml-base.en.bin`. Both URLs returned HTTP 200 on 2026-12-07
(`curl -sIL <url> | grep -i content-length`: 147,964,211 and 487,614,201 bytes).

## Network and Restore

Four gates reach the network or restore NuGet packages: `versioncheck`, `optioncheck`, `blockcheck`
and `urlmap.py --verify`. Offline, they report that nothing was checked, which is **not** a pass.
`blockcheck` also needs its reference projects built once:

```bash
dotnet build tools/blockcheck/refs/refs.csproj -c Release
dotnet build tools/blockcheck/refs-v4/refs-v4.csproj -c Release
dotnet build tools/blockcheck/blockcheck.csproj -c Release
```

## Run From the Repository Root

Every command and tool uses paths relative to the repository root. A shell left in a subdirectory
makes them fail with *can't open file … tools/…*. When in doubt, `cd "$(git rev-parse --show-toplevel)"`.
