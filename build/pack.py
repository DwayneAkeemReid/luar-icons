"""Makes the pack that Luar brings along and looks for online:   python3 build/pack.py VERSION [repository folder]
One compressed file for each set, and index.json with the version, the checksums and the category of each icon."""
import csv, gzip, hashlib, json, re, sys
from datetime import date
from pathlib import Path
VERSION = sys.argv[1]; TOP = Path(sys.argv[2] if len(sys.argv) > 2 else "."); OUT = TOP / "pack"; OUT.mkdir(exist_ok=True)
SETS = {"colour": "Full color", "glossy": "Glossy", "tinted-light": "Tinted, for light", "tinted-dark": "Tinted, for dark", "black-white": "Two-tone"}      # black and white are Bootstrap's shapes in one colour, which Luar draws in any colour by itself
if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION): sys.exit("The version looks like 1.0.0.")
kinds = {r["icon"]: r["category"] for r in csv.DictReader(open(TOP / "PROGRESS.csv", encoding="utf-8")) if r["status"] == "done"}; sets = {}
for name, title in SETS.items():
    icons, first, view = {}, {}, 0
    for f in sorted((TOP / name / "svg").glob("*.svg")):
        if f.stem not in kinds: continue
        m = re.fullmatch(r'<svg xmlns="http://www.w3.org/2000/svg" width="\d+" height="\d+" viewBox="0 0 (\d+) \1">(.*)</svg>\s*', f.read_text(encoding="utf-8"), re.S)
        if not m or view and int(m[1]) != view: sys.exit(f"{f} is not like the others")
        view = int(m[1]); icons[f.stem] = "=" + first[m[2]] if m[2] in first else m[2]; first.setdefault(m[2], f.stem)      # the same drawing under another name is kept once
    if set(icons) != set(kinds): sys.exit(f"{name} lacks {sorted(set(kinds) - set(icons))[:5]}")
    data = gzip.compress(json.dumps({"set": name, "view": view, "icons": icons}, separators=(",", ":")).encode(), 9, mtime=0); (OUT / f"{name}.json.gz").write_bytes(data)
    sets[name] = {"title": title, "file": f"{name}.json.gz", "size": len(data), "sha256": hashlib.sha256(data).hexdigest()}
index = {"version": VERSION, "date": date.today().isoformat(), "by": "Luar Icons by Reforged Studios Limited", "home": "https://github.com/DwayneAkeemReid/luar-icons", "licence": "CC BY 4.0", "sets": sets, "icons": kinds}
(OUT / "index.json").write_text(json.dumps(index, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8"); print(len(kinds), "icons,", sum(s["size"] for s in sets.values()), "bytes")
