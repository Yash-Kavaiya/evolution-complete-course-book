"""prep.py : playlist.txt + subs -> chapters.json skeleton fields + transcripts/<vid>.txt (canonical: en auto-translation, else hi-orig)"""
import json, subprocess, shutil
from pathlib import Path
B = Path("/workspace/books/evolution")
cj = B/"chapters.json"; ch = json.loads(cj.read_text()) if cj.exists() else {}
subprocess.run(["python3", str(B/"tools/vtt2txt.py")], capture_output=True)
for line in (B/"playlist.txt").read_text().splitlines():
    i, vid, dur, chan, upl, title = line.split("|", 5); n = str(int(i))
    c = ch.setdefault(n, {}); c.update(video_id=vid, duration_s=int(dur), yt_title=title)
    c.setdefault("ts", [])
    T = B/"transcripts"; kinds = []
    if (T/f"{vid}.hi-orig.txt").exists(): kinds.append("Hindi auto-captions (original audio)")
    if (T/f"{vid}.en-orig.txt").exists() or (T/f"{vid}.en-US-orig.txt").exists(): kinds.append("English auto-captions of YouTube English (auto-dubbed) audio track")
    if (T/f"{vid}.en.txt").exists(): kinds.append("YouTube English auto-translation")
    c["caption"] = "; ".join(kinds) if kinds else "MISSING"
    src = next((T/f"{vid}.{l}.txt" for l in ("en-US-orig", "en-orig", "en", "hi-orig") if (T/f"{vid}.{l}.txt").exists()), None)
    if src: shutil.copy(src, T/f"{vid}.txt")
    print(n, vid, c["caption"])
cj.write_text(json.dumps(ch, indent=1, ensure_ascii=False))
