#!/usr/bin/env python3
"""Generate Warraq store icons from the embedded 512px icon in index.html.
Usage: python3 scripts/generate-icons.py  (needs Pillow)
Outputs icons/icon-1024.png (App Store, no alpha), 512, 192, apple-touch 180.
Binary icons must be uploaded via the GitHub web UI or a local git push."""
import base64, io, pathlib, re
from PIL import Image
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text()
imgs = re.findall(r"data:image/png;base64,([A-Za-z0-9+/=]+)", html)
best = max((Image.open(io.BytesIO(base64.b64decode(i))) for i in imgs), key=lambda im: im.width)
out = root / "icons"; out.mkdir(exist_ok=True)
for size, name in [(1024, "icon-1024.png"), (512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon.png")]:
    icon = best.convert("RGB").resize((size, size), Image.LANCZOS)
    icon.save(out / name); print(name, size)
