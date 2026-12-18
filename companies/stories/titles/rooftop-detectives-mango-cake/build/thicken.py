"""Widen white lines thinner than 0.3 mm (at 2.0 in) so they survive cream-paper printing; drop white specks under 0.1 mm."""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
O = "/home/user/work/rooftop/heads"
def disk(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]; return x * x + y * y <= r * r
D6, D2 = disk(6), disk(2)
for i in range(1, 14):
    w = np.asarray(Image.open(f"{O}/CH{i:02d}-2048-bw.png").convert("L")) > 127
    lab, n = ndimage.label(w); sizes = ndimage.sum(w, lab, range(1, n + 1))
    specks = np.isin(lab, 1 + np.where(sizes < 16)[0])          # white dots under ~0.1 mm across
    w = w & ~specks
    thin = w & ~ndimage.binary_opening(w, structure=D6)
    w2 = w | ndimage.binary_dilation(thin, structure=D2)          # +2 px (0.05 mm) each side of thin lines
    hull = ndimage.binary_closing(~w2, structure=np.ones((61, 61)))
    thin2 = w2 & ~ndimage.binary_opening(w2, structure=D6) & hull
    print(i, "specks", int(specks.sum()), "thin white after %", round(100 * thin2.sum() / (w2 & hull).sum(), 1), "ink %", round(100 * (~w2).mean(), 1), flush=True)
    Image.fromarray(np.where(w2, 255, 0).astype(np.uint8)).convert("1").save(f"{O}/CH{i:02d}-print.png", optimize=True)
    Image.fromarray(np.where(w2, 255, 0).astype(np.uint8)).resize((1200, 1200), Image.LANCZOS).save(f"{O}/CH{i:02d}-1200.jpg", quality=88)
