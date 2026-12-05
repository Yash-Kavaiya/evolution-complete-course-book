"""assemble.py [0-27] [name] : book/chapters/NN_slug/chapter.tex -> book/<name>.tex -> pdf (copied to project root)."""
import json, os, re, shutil, subprocess, sys
from pathlib import Path
B = Path("/workspace/books/evolution"); BOOK = B/"book"
NAME = "Evolution-The-Complete-Course"
PARTS = [(1, "How Evolution Works"), (5, "Origins and Design"), (7, "Evolution Under Debate"), (9, "Evidence from Genes and the Lab"),
         (11, "Answering the Critics"), (13, "Deep Evidence and the Future")]
PL = "https://www.youtube.com/playlist?list=PLPMjy9AxmUA4R-Qg5gTuGZhXUcS4y9Dh_"
def chapters_arg(a):
    if "-" in a: x, y = a.split("-"); return list(range(int(x), int(y) + 1))
    return [int(v) for v in a.split(",")]
def fmt(t): return f"{t//3600}:{t%3600//60:02d}:{t%60:02d}" if t >= 3600 else f"{t//60}:{t%60:02d}"
def sources_table(nums):
    ch = json.loads((B/"chapters.json").read_text()); rows = []
    for n in nums:
        c = ch[str(n)]
        rows.append(f"{n} & \\href{{https://youtu.be/{c['video_id']}}}{{\\texttt{{{c['video_id'].replace('_','\\_')}}}}} & {fmt(c['duration_s'])} & {c.get('caption','')} \\\\")
    return "\n".join(rows)
def build(nums, name):
    front = (B/"tools/front.tex").read_text().replace("%%SOURCES%%", sources_table(nums)).replace("%%PL%%", PL)
    blocks, pi = [], 0
    for n in nums:
        cd = next((BOOK/"chapters").glob(f"{n:02d}_*"), None)
        if not cd or not (cd/"chapter.tex").exists(): continue
        while pi < len(PARTS) and n >= PARTS[pi][0]:
            nxt = PARTS[pi+1][0] if pi+1 < len(PARTS) else 99
            if n < nxt: blocks.append(f"\\part{{{PARTS[pi][1]}}}")
            pi += 1
        if n == 0: blocks.append("\\setcounter{chapter}{-1}")
        blocks.append(f"\\input{{{(cd/'chapter.tex').relative_to(BOOK).as_posix()}}}")
    pre = (B/"tools/preamble.tex").read_text()
    doc = pre + "\n\\begin{document}\n\\frontmatter\n" + front + "\n\\mainmatter\n" + "\n\\clearpage\n".join(blocks) + "\n\\clearpage\n\\backmatter\n\\input{glossary.tex}\n\\end{document}\n"
    (BOOK/f"{name}.tex").write_text(doc, encoding="utf-8")
    shutil.copy(B/"cover.png", BOOK/"cover.png"); shutil.copy(B/"src/glossary.tex", BOOK/"glossary.tex")
    env = dict(os.environ); env["PATH"] = "/home/box/.TinyTeX/bin/x86_64-linux:/home/box/bin:" + env["PATH"]
    for i in range(3):
        p = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{name}.tex"], cwd=BOOK, env=env, capture_output=True, text=True, errors="replace", timeout=1800)
        if p.returncode:
            (B/"logs/compile_fail.txt").write_text(p.stdout[-6000:]); print("COMPILE FAILED (see logs/compile_fail.txt)"); print(p.stdout[-1500:]); return False
    shutil.copy(BOOK/f"{name}.pdf", B/f"{name}.pdf")
    m = re.search(r"\((\d+) pages", p.stdout); print("ok", B/f"{name}.pdf", m.group(1) if m else "?", "pages"); return True
if __name__ == "__main__":
    nums = chapters_arg(sys.argv[1] if len(sys.argv) > 1 else "1-14")
    sys.exit(0 if build(nums, sys.argv[2] if len(sys.argv) > 2 else NAME) else 1)
