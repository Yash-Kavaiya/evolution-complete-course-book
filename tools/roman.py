import sys, re
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
for f in sys.argv[1:]:
    out = []
    for l in open(f):
        t = transliterate(l, sanscript.DEVANAGARI, sanscript.IAST)
        t = re.sub(r"[āĀ]", "a", t); t = re.sub(r"[īĪ]", "i", t); t = re.sub(r"[ūŪ]", "u", t)
        t = re.sub(r"[ṃṁṅñṇ]", "n", t); t = re.sub(r"[ṭ]", "t", t); t = re.sub(r"[ḍṛ]", "d", t); t = re.sub(r"[śṣ]", "sh", t); t = re.sub(r"ḥ", "h", t)
        t = t.replace("[saṃgīta]", "").replace("[sangita]", "")
        out.append(t)
    open(f.replace(".txt", ".rom.txt"), "w").write("".join(out))
