"""Fetch the elevation and sea-floor grid for the ice-age map (chapter 1, scene 2).

Source: Terrain Tiles on AWS Open Data (Mapzen/Tilezen 'terrarium' PNG tiles), which merge
ETOPO1, GEBCO, SRTM and other public data sets, bathymetry included. Each pixel encodes
elevation = R * 256 + G + B / 256 - 32768 metres.

    python data/fetch_terrain.py [cache_dir]

Writes data/eastasia_z7.npz: 'elev' (int16 metres, Web Mercator grid at zoom 7) and the
tile origin, so pixel (row, col) is global zoom-7 pixel (y0 * 256 + row, x0 * 256 + col).
"""

import io
import math
import os
import sys
import time
import urllib.request

import numpy as np
from PIL import Image

ZOOM = 7
LON = (108.0, 146.0)
LAT = (23.0, 45.0)
URL = 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'


def tile_x(lon, z):
    return int((lon + 180) / 360 * 2 ** z)


def tile_y(lat, z):
    r = math.radians(lat)
    return int((1 - math.asinh(math.tan(r)) / math.pi) / 2 * 2 ** z)


def fetch(x, y, cache):
    path = os.path.join(cache, f'{ZOOM}_{x}_{y}.png')
    if not os.path.exists(path):
        for attempt in range(4):
            try:
                with urllib.request.urlopen(URL.format(z=ZOOM, x=x, y=y), timeout=60) as r:
                    data = r.read()
                break
            except OSError:
                time.sleep(2 ** attempt)
        else:
            raise RuntimeError(f'could not fetch tile {x},{y}')
        with open(path, 'wb') as f:
            f.write(data)
    a = np.asarray(Image.open(path).convert('RGB'), np.float64)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    cache = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'tiles')
    os.makedirs(cache, exist_ok=True)
    x0, x1 = tile_x(LON[0], ZOOM), tile_x(LON[1], ZOOM)
    y0, y1 = tile_y(LAT[1], ZOOM), tile_y(LAT[0], ZOOM)
    rows = []
    for y in range(y0, y1 + 1):
        rows.append(np.concatenate([fetch(x, y, cache) for x in range(x0, x1 + 1)], 1))
        print(f'row {y - y0 + 1}/{y1 - y0 + 1}', flush=True)
    elev = np.clip(np.round(np.concatenate(rows, 0)), -32768, 32767).astype(np.int16)
    out = os.path.join(here, 'eastasia_z7.npz')
    np.savez_compressed(out, elev=elev, zoom=ZOOM, x0=x0, y0=y0)
    print(out, elev.shape, elev.min(), elev.max())


if __name__ == '__main__':
    main()
