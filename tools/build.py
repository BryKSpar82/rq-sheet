"""Build index.html from tools/index.src.html.

Embeds every characters/*.json file as demo data (used only when the page
is opened without a GitHub repo configured, e.g. straight from disk).
Run from anywhere:  python3 tools/build.py
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
samples = {f.stem: json.load(open(f, encoding="utf-8")) for f in sorted((root / "characters").glob("*.json"))}
src = (root / "tools" / "index.src.html").read_text(encoding="utf-8")
assert "__SAMPLES__" in src, "placeholder missing from index.src.html"
blob = json.dumps(samples, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
(root / "index.html").write_text(src.replace("__SAMPLES__", blob), encoding="utf-8")
print(f"built index.html ({len(samples)} demo characters)")
