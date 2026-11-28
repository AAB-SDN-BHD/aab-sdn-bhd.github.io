"""Render index.html from tools/index.tpl.html and stamp a build id.

The build id goes into index.html (BUILD), version.json and the asset URLs,
so every visitor with an older copy is moved to the latest version.
"""
import json, os, re, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
build = time.strftime("%Y%m%d%H%M%S")
t = open(os.path.join(ROOT, "tools/index.tpl.html")).read()
for key, name in [("WA", "whatsapp"), ("IG", "instagram")]:
    svg = open(os.path.join(ROOT, f"tools/icons/{name}.svg")).read()
    t = t.replace(f"__{key}__", re.search(r' d="([^"]+)"', svg).group(1))
t = t.replace("__BUILD__", build)
for asset in ["photo.jpg", "qr.svg", "azizi-arshad-aab.vcf"]:
    t = re.sub(rf'(["\']){re.escape(asset)}(["\'])', rf"\g<1>{asset}?v={build}\g<2>", t)
assert "__" not in re.sub(r"[a-z]__[a-z]", "", t.replace("__BUILD__", "")), "unfilled placeholder"
open(os.path.join(ROOT, "index.html"), "w").write(t)
json.dump({"build": build}, open(os.path.join(ROOT, "version.json"), "w"))
print("build", build)
