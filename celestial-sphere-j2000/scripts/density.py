"""Build data/density.png from the World Bank Global Shipping Traffic Density raster.

Source: https://datacatalog.worldbank.org/search/dataset/0037580 (CC BY 4.0),
file shipdensity_global.tif (0.005 deg cells, int32 AIS position counts,
Jan 2015 to Feb 2021, IMF World Seaborne Trade Monitoring System).

Sums 50 x 50 source cells into 0.25 deg cells and stores log10(count) from
6.0 to 10.8 as levels 1-255 (0 = below 10^6 or no data) in an 8-bit PNG.

Usage: python3 density.py shipdensity_global.tif density.png
Needs numpy, rasterio and Pillow.
"""
import sys
import numpy as np
import rasterio
from PIL import Image

B, LO, HI, NODATA = 50, 6.0, 10.8, 2147483647

src, out = sys.argv[1], sys.argv[2]
with rasterio.open(src) as d:
    nx, ny = d.width // B, d.height // B
    acc = np.zeros((ny, nx), np.int64)
    for j in range(ny):
        a = d.read(1, window=((j * B, (j + 1) * B), (0, nx * B))).astype(np.int64)
        a[a == NODATA] = 0
        acc[j] = a.reshape(B, nx, B).sum(axis=(0, 2))

lg = np.zeros(acc.shape)
m = acc > 0
lg[m] = np.log10(acc[m])
lev = np.clip((lg - LO) / (HI - LO), 0, 1)
q = np.where(lg >= LO, 1 + np.round(lev * 254), 0).astype(np.uint8)
Image.fromarray(q, "L").save(out, optimize=True)
print(out, q.shape)
