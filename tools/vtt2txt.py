"""vtt2txt.py : subs/<id>.<lang>.vtt -> transcripts/<id>.<lang>.txt ('sec text' lines, ~15 s groups, rolling dupes removed)"""
import re, sys, glob
from pathlib import Path
B = Path("/workspace/books/evolution")
def ts(s):
    h, m, r = s.split(":"); return int(h)*3600 + int(m)*60 + float(r)
def conv(f):
    txt = Path(f).read_text(errors="replace")
    cues = re.findall(r"(\d+:\d+:\d+\.\d+) --> [^\n]*\n(.*?)(?:\n\n|\Z)", txt, re.S)
    words, last = [], ""
    for t, body in cues:
        lines = [re.sub(r"<[^>]+>", "", l).strip() for l in body.split("\n")]
        lines = [l for l in lines if l]
        for l in lines:
            if l == last: continue
            if last and l.startswith(last): l2 = l[len(last):].strip()
            else: l2 = l
            # skip a line already emitted (rolling captions repeat the previous line first)
            if any(l == w for _, w in words[-3:]): continue
            words.append((int(ts(t)), l)); last = l
    out, cur, st = [], [], None
    for t, w in words:
        if st is None: st = t
        cur.append(w)
        if t - st >= 15: out.append((st, " ".join(cur))); cur, st = [], None
    if cur: out.append((st, " ".join(cur)))
    o = B/"transcripts"/(Path(f).stem + ".txt")
    o.write_text("\n".join(f"{t} {re.sub(r'  +',' ',s)}" for t, s in out) + "\n")
    print(o.name, len(out), "lines", sum(len(s.split()) for _, s in out), "words")
for f in (sys.argv[1:] or sorted(glob.glob(str(B/"subs/*.vtt")))): conv(f)
