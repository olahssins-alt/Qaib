"""Render an HTML design to a 4500x5500 transparent PNG with headless Chromium.
Usage: python scripts/html/render.py design.html out.png
The page is laid out at 900x1100 CSS px and captured at 5x, so it prints at 4500x5500.
Chromium gives us real web fonts, CSS text effects, SVG filters, masks and blend modes.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
    pg = b.new_page(viewport={"width": 900, "height": 1100}, device_scale_factor=5)
    pg.goto(src.as_uri()); pg.wait_for_timeout(400)
    pg.screenshot(path=str(out), omit_background=True)
    b.close()
print(out)

# Shrink the file: 256-colour palette with alpha (the grain hides any banding). 20 MB -> ~1.5 MB.
from PIL import Image
im = Image.open(out)
im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(out, optimize=True)
