import re, sys, glob, os
WORDS = r"delve|delves|delving|tapestry|landscape|leverag\w*|robust|seamless\w*|game-changer|unlock\w*|empower\w*|elevat\w*|harness\w*|streamlin\w*|pivotal|crucial|cutting-edge|effortless\w*|supercharg\w*|showcas\w*|comprehensive|transformative|journey|daunting|realm"
PHRASES = [r"in today's", r"let's dive", r"dive into", r"it's worth noting", r"here's the thing", r"whether you're", r"in conclusion", r"in summary", r"by the end", r"ready to \w+", r"at its core", r"(isn't|is not) just (a|an)\b", r"\bmoreover\b", r"\bfurthermore\b", r"in this post,? we'll", r"brings? something to the table", r"stands? out"]
def scan(text):
    t = text.lower(); n = max(1, len(t.split()))
    hits = {}
    for m in re.finditer(r"\b(" + WORDS + r")\b", t): hits[m.group(1)] = hits.get(m.group(1), 0) + 1
    for p in PHRASES:
        c = len(re.findall(p, t))
        if c: hits[p] = c
    dashes = text.count('—') + text.count(' -- ')
    return n, hits, dashes
for path in sys.argv[1:]:
    n, hits, dashes = scan(open(path, encoding='utf-8').read())
    tot = sum(hits.values())
    top = sorted(hits.items(), key=lambda kv: -kv[1])[:8]
    print(f"{os.path.basename(path):45} words={n:6} hits={tot:4} per1k={1000*tot/n:6.1f} emdash/1k={1000*dashes/n:5.1f}  {top}")
