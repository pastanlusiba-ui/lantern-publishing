"""Chapter heads: upscale to 2048 px, pure black on white; measure white detail thinner than 0.3 mm at 2.0 in."""
import numpy as np, sys
from PIL import Image, ImageFilter
from scipy import ndimage
A = "/home/user/work/rooftop/art"; O = "/home/user/work/rooftop/heads"
N = 2048; PX_MM = N / 50.8  # 2.0 in printed
r = int(round(0.3 * PX_MM / 2))  # radius for 0.3 mm opening
yy, xx = np.ogrid[-r:r + 1, -r:r + 1]; disk = xx * xx + yy * yy <= r * r
rows = []
for i in range(1, 14):
    im = Image.open(f"{A}/CH{i:02d}.png").convert("L")
    im = im.resize((N, N), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    a = np.asarray(im)
    t = 0.5 * (np.percentile(a, 2) + np.percentile(a, 98))  # midpoint between ink and paper
    white = a > t
    bw = Image.fromarray(np.where(white, 255, 0).astype(np.uint8)).convert("1")
    bw.save(f"{O}/CH{i:02d}-2048-bw.png", optimize=True)
    # Kindle: 1200 greyscale JPEG from the b/w art
    Image.fromarray(np.where(white, 255, 0).astype(np.uint8)).resize((1200, 1200), Image.LANCZOS).save(f"{O}/CH{i:02d}-1200.jpg", quality=88)
    opened = ndimage.binary_opening(white, structure=disk)
    # white detail thinner than 0.3 mm, only counting white inside the ink area (not page margin)
    ink_hull = ndimage.binary_closing(~white, structure=np.ones((61, 61)))
    thin = white & ~opened & ink_hull
    tot = (white & ink_hull).sum()
    rows.append((i, round(float(t)), round(100 * (~white).mean(), 1), round(100 * thin.sum() / max(tot, 1), 2)))
    print(rows[-1], flush=True)
print("radius px", r, "0.3 mm =", round(0.3 * PX_MM, 1), "px")
