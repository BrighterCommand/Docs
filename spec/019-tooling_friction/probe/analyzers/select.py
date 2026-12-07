"""Which analyzer assemblies a pin's packages offer a compiler of a given version.

Reads refs/obj/project.assets.json, and for each package that ships `analyzers/` picks the highest
`roslynX.Y/cs` folder not above the compiler (4.11, blockcheck.csproj), else `dotnet/cs`: what MSBuild
does when it removes the `roslyn4.x` assemblies from a compiler that cannot load them. One package
is then dropped by name, because its own targets remove its analyzer unless
`EnableConfigurationBindingGenerator` is true (Microsoft.Extensions.Configuration.Binder.targets).
Run from the repo root; writes analyzers.txt.
"""
import json, os, re
OPT_IN = ('Microsoft.Extensions.Configuration.Binder',)
a = json.load(open('tools/blockcheck/refs/obj/project.assets.json'))
root = list(a['packageFolders'])[0]
out = []
for lib, v in a['libraries'].items():
    if v.get('type') != 'package' or lib.split('/')[0] in OPT_IN:
        continue
    fs = [f for f in v.get('files', []) if f.startswith('analyzers/') and f.endswith('.dll')
          and '.resources.' not in f and '/cs' in os.path.dirname(f)]
    dirs = {}
    for f in fs:
        m = re.search(r'roslyn(\d+)\.(\d+)', f)
        dirs.setdefault((os.path.dirname(f), (int(m[1]), int(m[2])) if m else (0, 0)), []).append(f)
    ok = [(ver, d) for (d, ver) in dirs if ver <= (4, 11)]
    if ok:
        ver, d = max(ok)
        out += [os.path.join(root, lib, f) for f in dirs[(d, ver)]]
open('analyzers.txt', 'w').write('\n'.join(out) + '\n')
