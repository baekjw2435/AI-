"""The ice-age map: the Korean peninsula and its seas with the sea level lowered.

Elevation and sea floor come from data/eastasia_z7.npz (see data/fetch_terrain.py): a Web
Mercator grid at zoom 7. Map coordinates here are global zoom-7 pixels, so the map can be
drawn with any camera (centre and scale) and lines stay sharp at any zoom.

The look is a painted relief map with no borders: land in steppe ochre, olive forest-steppe
on the hills and a dusting of snow on the high mountains, shaded from the north-west; the
sea dark blue, deeper where it is deeper, with a pale line at the shore.

Reused by the obsidian map (scene 9), the end of the ice age (scene 11) and chapter 2.
"""

import heapq
import math
import os

import numpy as np
import cairocffi as cairo
import contourpy

from scenery import hexrgb, periodic_noise
from steppe import mixa, smooth, rgba_surface

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data', 'eastasia_z7.npz')
CACHE = os.path.join(HERE, 'data', 'cache')

# The Korea Strait at the glacial low stand: the data keep it open at -120 m, but only as a
# thread one grid cell wide along the trough west of Tsushima. Most studies have a narrow
# and very shallow channel there (about 10 m deep at the peak, Matsui, Tada & Oba 1998; its
# width is not known), so it is opened to a few kilometres along that trough, down to -135 m,
# so that it can be seen.
STRAIT = [(129.18, 34.755), (129.106, 34.552), (129.078, 34.371), (129.043, 34.235), (128.96, 34.098)]

PAL = {
    'low': hexrgb('#b89c69'),          # steppe, dry grass
    'low_lit': hexrgb('#d2b986'),
    'mid': hexrgb('#9b9370'),          # forest-steppe on the hills
    'high': hexrgb('#7c7d69'),
    'rock': hexrgb('#8b8378'),
    'snow': hexrgb('#eef1f5'),
    'shade': hexrgb('#4f4d5c'),
    'sea_shelf': hexrgb('#35607c'),
    'sea': hexrgb('#1f3a58'),
    'sea_deep': hexrgb('#132339'),
    'shore': hexrgb('#d8e6ea'),
    'river': hexrgb('#c4d4dc'),         # frozen in the long winter
    'steppe': hexrgb('#a8a07a'),        # grey-green steppe for variety
}


def blur(a, sigma):
    """Gaussian blur of a 2-D array (FFT, edges padded by reflection)."""
    if sigma <= 0:
        return a
    p = int(3 * sigma) + 1
    b = np.pad(a, p, mode='reflect')
    h, w = b.shape
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.rfftfreq(w)[None, :]
    spec = np.fft.rfft2(b) * np.exp(-2 * np.pi ** 2 * sigma ** 2 * (fx ** 2 + fy ** 2))
    return np.fft.irfft2(spec, s=(h, w))[p:-p, p:-p].astype(np.float32)


def despike(z):
    """Single cells far deeper than all round them are errors in the merged data: put them
    back to the level of their neighbours (only where the neighbours are land or shallow)."""
    from scipy import ndimage
    med = ndimage.median_filter(z, size=3, mode='nearest')
    bad = (z < -60.0) & (z < med - 100.0) & (med > -60.0)
    out = z.copy()
    out[bad] = med[bad]
    return out


class IceMap:
    def __init__(self, path=DATA, open_strait=True):
        d = np.load(path)
        self.zoom = int(d['zoom'])
        self.ox, self.oy = int(d['x0']) * 256, int(d['y0']) * 256
        self.raw = despike(d['elev'].astype(np.float32))
        self.h, self.w = self.raw.shape
        if open_strait:
            self.carve(STRAIT, floor=-135.0, radius=3.0)
        self.elev = blur(self.raw, 0.8)              # takes the edge off tile seams and steps
        self.sealed = None

    def seal_hollows(self, sea):
        """Make land of every hollow below `sea` that the open ocean does not reach: closed
        pits on the dry shelf (many were scoured by tides after the ice age) would otherwise
        show as little inland seas. Call once, before base(), coastline() and rivers()."""
        from scipy import ndimage
        for _ in range(4):
            wet = self.elev < sea
            lab, n = ndimage.label(wet, structure=np.ones((3, 3), bool))
            border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
            ocean = np.isin(lab, border[border > 0])
            closed = wet & ~ocean
            if not closed.any():
                break
            grow = ndimage.binary_dilation(closed, iterations=2) & ~ocean
            self.raw[grow] = np.maximum(self.raw[grow], sea + 4.0)
            self.elev = blur(self.raw, 0.8)
        self.sealed = sea

    def carve(self, pts, floor, radius):
        """Lower the sea floor to at most `floor` along a line of (lon, lat) points."""
        P = np.array([self.xy(lon, lat) for lon, lat in pts], np.float32)
        P[:, 0] -= self.ox
        P[:, 1] -= self.oy
        r0, c0 = (P.min(0) - radius - 3).astype(int)[::-1]
        r1, c1 = (P.max(0) + radius + 3).astype(int)[::-1]
        yy, xx = np.mgrid[r0:r1, c0:c1].astype(np.float32)
        d = np.full(yy.shape, 1e9, np.float32)
        for (ax, ay), (bx, by) in zip(P, P[1:]):
            vx, vy = bx - ax, by - ay
            t = np.clip(((xx - ax) * vx + (yy - ay) * vy) / (vx * vx + vy * vy), 0, 1)
            d = np.minimum(d, np.hypot(xx - ax - t * vx, yy - ay - t * vy))
        k = smooth((radius - d) / 1.5)
        z = self.raw[r0:r1, c0:c1]
        self.raw[r0:r1, c0:c1] = np.minimum(z, z + (floor - z) * k)

    # ------------------------------------------------------------ rivers

    def drainage(self, sea=-120.0, step=2):
        """Where water runs on the land of the time: a priority flood from the shore and the
        grid's edge (it also settles flats and pits), on a grid `step` times coarser.
        Returns (receiver index, accumulated area in km2, grid shape); cached on disk."""
        os.makedirs(CACHE, exist_ok=True)
        tag = 's' if self.sealed == sea else 'o'
        path = os.path.join(CACHE, f'drainage_z{self.zoom}_{int(sea)}_{step}_{tag}_v5.npz')
        if os.path.exists(path):
            d = np.load(path)
            return d['recv'], d['acc'], tuple(d['shape'])
        z = self.elev[::step, ::step]
        h, w = z.shape
        n = h * w
        # on the nearly flat shelf, steepest-descent paths run in long straight lines; a
        # few metres of smooth noise where the ground is flat lets them wander like rivers
        gy, gx = np.gradient(z)
        flat = smooth(1 - np.hypot(gx, gy) / 25.0)
        rng = np.random.default_rng(5)
        wobble = (periodic_noise(h, w, rng, 5, 5) + 0.5 * periodic_noise(h, w, rng, 2, 2)) * 4.0 * flat
        zf = (z + wobble).ravel().astype(np.float64).tolist()
        # inside filled hollows the flood would spread out in straight lines; a rough
        # random rise per cell makes it branch and wander instead
        rough = (0.02 * (0.5 + 0.5 * np.tanh(periodic_noise(h, w, rng, 1.5, 1.5)))).ravel().tolist()
        water = (z <= sea).ravel()
        done = bytearray(water.astype(np.uint8).tobytes())
        recv = [-1] * n
        heap = []
        nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        wet = water.reshape(h, w)
        edge = np.zeros((h, w), bool)
        edge[0, :] = edge[-1, :] = edge[:, 0] = edge[:, -1] = True
        near = np.zeros((h, w), bool)
        for dr, dc in nb:
            near |= np.roll(np.roll(wet, dr, 0), dc, 1)
        for i in np.flatnonzero(((near | edge) & ~wet).ravel()).tolist():
            done[i] = 1
            heap.append((zf[i], i))
        heapq.heapify(heap)
        order = []
        push, pop = heapq.heappush, heapq.heappop
        while heap:
            zc, i = pop(heap)
            order.append(i)
            r, c = divmod(i, w)
            for dr, dc in nb:
                rr, cc = r + dr, c + dc
                if 0 <= rr < h and 0 <= cc < w:
                    j = rr * w + cc
                    if not done[j]:
                        done[j] = 1
                        zj = zf[j]
                        if zj < zc + 1e-3:
                            zj = zc + 1e-3 + rough[j]
                        recv[j] = i
                        push(heap, (zj, j))
        lat = np.array([self.lonlat(0, self.oy + r * step)[1] for r in range(h)])
        cell = ((156543.0 / 2 ** self.zoom * step / 1000) * np.cos(np.radians(lat))) ** 2
        area = np.repeat(cell, w).tolist()
        acc = area[:]
        for i in reversed(order):
            r = recv[i]
            if r >= 0:
                acc[r] += acc[i]
        recv = np.array(recv, np.int32)
        acc = np.array(acc, np.float32)
        acc[water] = 0
        np.savez_compressed(path, recv=recv, acc=acc, shape=np.array([h, w]))
        return recv, acc, (h, w)

    def rivers(self, sea=-120.0, min_area=2500.0, step=2, max_height=1150.0):
        """The river network as smoothed polylines in global map pixels, with the area each
        drains (km2): list of (points, area), biggest last. Rivers on the high plateaus,
        which have no outlet in reality, are left out."""
        recv, acc, (h, w) = self.drainage(sea, step)
        z = self.elev[::step, ::step].ravel()
        big = (acc >= min_area) & (z < max_height)
        idx = np.flatnonzero(big)
        indeg = np.zeros(h * w, np.int32)
        down = recv[idx]
        ok = down >= 0
        np.add.at(indeg, down[ok], 1)
        isbig = big.tolist()
        rec = recv.tolist()
        deg = indeg.tolist()
        out = []
        for i in idx.tolist():
            if deg[i] == 1:
                continue                                  # inside a chain: started elsewhere
            chain = [i]
            j = rec[i]
            while j >= 0:
                chain.append(j)
                if not isbig[j] or deg[j] != 1:
                    break
                j = rec[j]
            if len(chain) < 3:
                continue
            ch = np.array(chain)
            pts = np.stack([(ch % w) * step + step / 2 + self.ox, (ch // w) * step + step / 2 + self.oy], 1).astype(np.float32)
            for _ in range(5):                            # soften the grid's stair steps
                if len(pts) > 3:
                    pts[1:-1] = 0.25 * pts[:-2] + 0.5 * pts[1:-1] + 0.25 * pts[2:]
            out.append((pts, float(acc[chain[-2]])))
        out.sort(key=lambda r: r[1])
        return out

    # ------------------------------------------------------------ coordinates

    def xy(self, lon, lat):
        """Longitude and latitude -> global map pixel."""
        n = 2 ** self.zoom * 256
        x = (lon + 180) / 360 * n
        y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
        return x, y

    def lonlat(self, x, y):
        n = 2 ** self.zoom * 256
        lon = x / n * 360 - 180
        lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
        return lon, lat

    def height(self, lon, lat):
        x, y = self.xy(lon, lat)
        return float(self.elev[int(y - self.oy), int(x - self.ox)])

    # ------------------------------------------------------------ the painted map

    def base(self, sea=-120.0, seed=3):
        """The map as an ARGB surface the size of the grid, with the sea at level `sea`."""
        e = self.elev
        h, w = e.shape
        rng = np.random.default_rng(seed)
        gy, gx = np.gradient(e)
        grad = np.hypot(gx, gy) + 1e-3
        lat = np.array([self.lonlat(0, self.oy + r)[1] for r in range(h)], np.float32)[:, None]
        mpp = 156543.0 / 2 ** self.zoom * np.cos(np.radians(lat))          # metres per pixel

        # relief shading, lit from the north-west (and a little from the north and west,
        # so ridges that run north-west still read), vertical scale exaggerated
        def shade(z, ex, alt=40):
            sy, sx = np.gradient(z * ex)
            sx, sy = sx / mpp, sy / mpp
            out = 0
            for az, wgt in ((315, 0.6), (270, 0.2), (360, 0.2)):
                a, b = math.radians(az), math.radians(alt)
                lx, ly, lz = math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b)
                n = np.sqrt(sx * sx + sy * sy + 1)
                out = out + wgt * (-sx * lx - sy * ly + lz) / n
            return np.clip(out, 0, 1)

        hs = shade(e, 14.0)
        flat = math.sin(math.radians(40))

        # land: height above the sea of the time decides the colour
        rel = np.clip(e - sea, 0, None)
        mott = periodic_noise(h, w, rng, 18, 18) * 0.5 + periodic_noise(h, w, rng, 5, 5) * 0.25
        broad = periodic_noise(h, w, rng, 70, 70)
        land = np.empty((h, w, 3), np.float32)
        land[:] = PAL['low']
        land = mixa(land, PAL['steppe'], smooth(0.45 + 0.35 * broad)[..., None] * 0.8)
        land = mixa(land, PAL['low_lit'], np.clip(0.3 + 0.16 * mott, 0, 1)[..., None] * smooth(1 - rel / 250)[..., None])
        land = mixa(land, PAL['mid'], smooth((rel - 120) / 500)[..., None])
        land = mixa(land, PAL['high'], smooth((rel - 600) / 700)[..., None] * 0.85)
        land = mixa(land, PAL['rock'], smooth((rel - 1700) / 600)[..., None] * 0.7)
        # snow: on the high mountains, lower in the north
        snowline = 1550 - (lat - 34) * 110 + 140 * mott
        relief = np.abs(e - blur(e, 6.0))
        snow = smooth((e - snowline) / 500) * (0.35 + 0.6 * smooth(relief / 120))
        land = mixa(land, PAL['snow'], snow[..., None])
        light = (hs - flat) * 1.9
        land = mixa(land, PAL['shade'], np.clip(-light, 0, 1)[..., None] * 0.8)
        land = mixa(land, PAL['snow'], np.clip(light, 0, 1)[..., None] * 0.35)
        land *= (1 + 0.035 * mott)[..., None]

        # sea: depth below the sea of the time, the floor faintly shaded
        depth = np.clip(sea - e, 0, None)
        water = np.empty((h, w, 3), np.float32)
        water[:] = PAL['sea_shelf']
        water = mixa(water, PAL['sea'], smooth(depth / 600)[..., None])
        water = mixa(water, PAL['sea_deep'], smooth((depth - 800) / 2500)[..., None])
        hs_sea = shade(e, 3.0)
        water *= (1 + 0.35 * (hs_sea - flat))[..., None]
        dist = (sea - e) / grad                                            # px from the shore
        water = mixa(water, PAL['shore'], (np.exp(-np.clip(dist, 0, None) / 1.2) * 0.55
                                           + np.exp(-np.clip(dist, 0, None) / 9) * 0.10)[..., None])

        a = np.clip((e - sea) / grad + 0.5, 0, 1)[..., None]               # anti-aliased coast
        rgb = water + (land - water) * a
        return rgba_surface(np.clip(rgb, 0, 1), np.ones((h, w), np.float32))

    def coastline(self, level=0.0, min_len=24.0, sigma=1.2, box=None):
        """Shore lines at a level as arrays of global map pixels, longest first.
        box = (lon0, lat0, lon1, lat1) keeps only lines that reach into that area."""
        z = blur(self.raw, sigma) if sigma else self.raw
        gen = contourpy.contour_generator(z=z, line_type=contourpy.LineType.Separate)
        out = []
        for ln in gen.lines(level):
            if len(ln) < 3:
                continue
            L = float(np.sum(np.hypot(*np.diff(ln, axis=0).T)))
            if L < min_len:
                continue
            p = np.empty_like(ln)
            p[:, 0] = ln[:, 0] + self.ox
            p[:, 1] = ln[:, 1] + self.oy
            if box:
                x0, y1 = self.xy(box[0], box[1])
                x1, y0 = self.xy(box[2], box[3])
                if not ((p[:, 0] > x0) & (p[:, 0] < x1) & (p[:, 1] > y0) & (p[:, 1] < y1)).any():
                    continue
            out.append(p.astype(np.float32))
        out.sort(key=len, reverse=True)
        return out


class MapCamera:
    """Looks straight down at the map from above (cx, cy) in map pixels; scale = screen
    pixels per map pixel at the ground. Things at a height above the ground (clouds) are
    nearer the camera and are drawn larger: alt is the share of the camera's height."""

    def __init__(self, w, h, cx, cy, scale):
        self.w, self.h, self.cx, self.cy, self.s = w, h, cx, cy, scale

    def k(self, alt=0.0):
        return self.s / max(1 - alt * self.s, 0.05)

    def to_screen(self, x, y, alt=0.0):
        k = self.k(alt)
        return self.w / 2 + (x - self.cx) * k, self.h / 2 + (y - self.cy) * k

    def apply(self, ctx, alt=0.0):
        """Set ctx so that drawing in map pixels lands on screen."""
        k = self.k(alt)
        ctx.translate(self.w / 2, self.h / 2)
        ctx.scale(k, k)
        ctx.translate(-self.cx, -self.cy)


def draw_base(ctx, cam, surf, ox, oy):
    ctx.save()
    cam.apply(ctx)
    ctx.set_source_surface(surf, ox, oy)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint()
    ctx.restore()


def trace(ctx, cam, lines, margin=40):
    """Add map polylines to the path in screen space (so line widths and dashes are in
    screen pixels), skipping lines wholly off screen."""
    k = cam.k()
    for p in lines:
        x = cam.w / 2 + (p[:, 0] - cam.cx) * k
        y = cam.h / 2 + (p[:, 1] - cam.cy) * k
        if x.max() < -margin or x.min() > cam.w + margin or y.max() < -margin or y.min() > cam.h + margin:
            continue
        step = max(1, int(0.6 / max(k, 1e-3)))                   # thin out dense points
        x, y = x[::step], y[::step]
        ctx.move_to(float(x[0]), float(y[0]))
        for xx, yy in zip(x[1:].tolist(), y[1:].tolist()):
            ctx.line_to(xx, yy)
