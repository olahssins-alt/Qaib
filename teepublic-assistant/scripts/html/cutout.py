"""Cut a flat-background illustration out: flood-fill the background from the image border (top/left/right only
with --open-bottom), crop to the content, upscale 3x for print, and optionally dissolve the bottom in halftone dots.
Usage: python scripts/html/cutout.py in.webp out.png [--open-bottom]
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]
open_bottom = "--open-bottom" in sys.argv
im = Image.open(src).convert("RGB")
w, h = im.size
a = np.asarray(im).astype(int)
bg = np.median(np.concatenate([a[0], a[:, 0], a[:, -1]]), axis=0)
near = (np.abs(a - bg).sum(axis=2) < 40).astype(np.uint8) * 255
lab, _ = ndimage.label(near > 0)  # connected regions that look like background
edge = [lab[0], lab[:, 0], lab[:, -1]] + ([] if open_bottom else [lab[-1]])
ids = np.setdiff1d(np.unique(np.concatenate(edge)), [0])
bgmask = np.isin(lab, ids)
# enclosed background pockets (e.g. between a tail and a body): very close to the background colour and not tiny
tight = (np.abs(a - bg).sum(axis=2) < 14) & ("--keep-pockets" not in sys.argv)
lab2, n2 = ndimage.label(tight & ~bgmask)
if n2:
    sizes = ndimage.sum(np.ones_like(lab2), lab2, range(1, n2 + 1))
    big = np.where(sizes > 1500)[0] + 1
    bgmask |= np.isin(lab2, big)
alpha = np.where(bgmask, 0, 255).astype(np.uint8)
alpha = np.asarray(Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8)))
if open_bottom:  # halftone fade over the bottom 22%
    start = int(h * 0.78)
    yy, xx = np.mgrid[0:h, 0:w]
    t = np.clip((yy - start) / (h - start), 0, 1)
    cell = 10
    cx, cy = (xx % cell) - cell / 2, (yy % cell) - cell / 2
    keep = (cx ** 2 + cy ** 2) <= ((1 - t) * cell * 0.75) ** 2
    alpha = np.where((yy >= start) & ~keep, 0, alpha).astype(np.uint8)
res = Image.fromarray(np.dstack([a.astype(np.uint8), alpha]), "RGBA")
res = res.crop(res.getchannel("A").getbbox())
res = res.resize((res.width * 3, res.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
res.save(out)
print(out, res.size)
