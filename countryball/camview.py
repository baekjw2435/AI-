"""Close and medium shots on the river terrace (set E).

The set is painted for one camera, the wide of chapter 1 scene 3: a pinhole at height H0
over the terrace's ground plane with focal length F0 and its horizon at YH. A point on the
ground at depth Z and across X (ground units, as in riverside.ground_uv) shows at

    x = 960 + F0 X / Z,   y = YH + F0 H0 / Z,   with F0 H0 = 1000,

so a ground line y in the painted frame ("base" coordinates, where scene scripts place
things) is at depth Z = 1000 / (y - YH). A ball of size 1 is BALL ground units wide.

A View is another pinhole over the same ground: moved to (cx, cz), at height ch, with
focal length f and its horizon at (hx, hy) on screen (a shifted lens, so verticals stay
vertical); it looks the same way as the painted camera, across the river at the cliff.
Backdrop renders the painted set into a view once: the ground below the far gravel bar
(gravel, river, terrace) re-projected as a plane, and the cliff, ridges and sky above it
as one flat card at the far bar's depth (the two meet without a seam). Near the camera,
where the painted terrace is far too coarse, the terrace is laid again at full resolution
in ground coordinates, from the same noise as the painted one. Then everything is blurred
with its distance from the focus, for a shallow depth of field.

Things on the terrace are still drawn in base coordinates: View.apply_local maps a small
neighbourhood of a ground point into the view (a translate and a uniform scale), and
View.flat gives the foreshortening of flat things lying on the ground there.
"""

import math
import random

import numpy as np
import cairocffi as cairo
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image, ImageFilter

import riverside as RS
from riverside import W, H, OX, OY, CW, CH, YH, BRINK, FAR_BAR, LATE
from scenery import mix, periodic_noise, surface
from steppe import DAWN, mixa, smooth, rgba_surface, snow_foot

F0 = 900.0
H0 = 1000.0 / F0
BALL = 0.2968 * 1000.0 / F0           # width of a size-1 ball in ground units
SEAM = FAR_BAR + 2                    # base y where the ground plane meets the cliff card
Z_SEAM = 1000.0 / (SEAM - YH)


def to_world(x, g):
    Z = 1000.0 / (g - YH)
    return (x - 960.0) * Z / F0, Z


def to_base(X, Z):
    return 960.0 + F0 * X / Z, YH + 1000.0 / Z


class View:
    """A camera over the terrace (see the module notes). The painted camera is View()."""

    def __init__(self, cx=0.0, cz=0.0, ch=H0, f=F0, hx=960.0, hy=YH):
        self.cx, self.cz, self.ch, self.f, self.hx, self.hy = cx, cz, ch, f, hx, hy

    @classmethod
    def framing(cls, x, g, width, at, ch=0.3, f=1500.0):
        """A view in which a size-1 ball standing at base (x, g) is `width` px wide with its
        foot at screen point `at`, seen from height ch (ground units)."""
        X, Z = to_world(x, g)
        dz = BALL * f / width
        cx = X - (at[0] - 960.0) * dz / f
        return cls(cx, Z - dz, ch, f, 960.0, at[1] - f * ch / dz)

    def lerp(self, o, u):
        return View(*(a + (b - a) * u for a, b in zip(self.params(), o.params())))

    def params(self):
        return self.cx, self.cz, self.ch, self.f, self.hx, self.hy

    def proj(self, X, Z, Y=0.0):
        """Screen point of a point Y above the ground at (X, Z), and px per ground unit there."""
        dz = Z - self.cz
        k = self.f / dz
        return self.hx + k * (X - self.cx), self.hy + k * (self.ch - Y), k

    def spot(self, x, g):
        """For base (x, g): its screen point, the scale from base px to view px there, and
        how flat a circle lying on the ground looks there (height / width)."""
        X, Z = to_world(x, g)
        px, py, k = self.proj(X, Z)
        return px, py, k * Z / F0, self.ch / (Z - self.cz)

    def depth(self, x, g):
        return to_world(x, g)[1] - self.cz

    def flat(self, x, g):
        return self.spot(x, g)[3]

    def apply_local(self, ctx, x, g):
        px, py, m, fl = self.spot(x, g)
        ctx.translate(px, py)
        ctx.scale(m, m)
        ctx.translate(-x, -g)
        return m

    def to_screen(self, x, g):
        px, py, m, fl = self.spot(x, g)
        return px, py


# ============================================================ painting the set into a view

def base_composite(S, sky, dusk=0.0, t=0.0):
    """The painted set as the painted camera sees it, on the whole canvas (CH x CW x 3,
    0..1 RGB; canvas pixel = base screen point + (OX, OY))."""
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, CW, CH)
    ctx = cairo.Context(surf)
    ctx.save()
    ctx.translate(OX, OY)
    sky.draw(ctx, dusk)
    ctx.restore()
    for key in ('ridges', 'cliff'):
        ctx.set_source_surface(S[key], 0, 0)
        ctx.paint()
    R = S['river']
    ctx.set_source_surface(R['surf'], 0, 0)
    ctx.paint()
    ctx.set_source_surface(R['glow'], 0, 0)
    ctx.paint_with_alpha(1 - 0.5 * dusk)
    sun = sky.sun_at(dusk)
    ctx.set_source_surface(RS.river_shimmer(R, t, sun[0]), 0, RS.sy(R['y0']))
    ctx.paint()
    for key in ('gravel', 'terrace'):
        ctx.set_source_surface(S[key], 0, 0)
        ctx.paint()
    surf.flush()
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(CH, surf.get_stride() // 4, 4)[:, :CW]
    return a[..., 2::-1].astype(np.float32) / 255.0


def _rays(view):
    """Per screen pixel: base coordinates seen there, distance from the camera, and for the
    ground its (X, Z)."""
    v, u = np.mgrid[0:H, 0:W].astype(np.float32) + 0.5
    vseam = view.hy + view.f * view.ch / (Z_SEAM - view.cz)
    ground = v > vseam
    Zg = view.cz + view.f * view.ch / np.maximum(v - view.hy, 1e-3)
    Zg = np.where(ground, Zg, Z_SEAM)
    Xg = view.cx + (u - view.hx) * (Zg - view.cz) / view.f
    s = view.f * Z_SEAM / (F0 * (Z_SEAM - view.cz))
    tx = view.hx - 960.0 * s - view.f * view.cx / (Z_SEAM - view.cz)
    ty = view.hy - YH * s + view.f * (view.ch - H0) / (Z_SEAM - view.cz)
    bx = np.where(ground, 960.0 + F0 * Xg / Zg, (u - tx) / s)
    by = np.where(ground, YH + 1000.0 / Zg, (v - ty) / s)
    dist = np.where(ground, Zg - view.cz, Z_SEAM * 1.6 - view.cz)
    return dict(ground=ground, X=Xg, Z=Zg, bx=bx, by=by, dist=dist)


def sample(img, bx, by):
    """Bilinear samples of a canvas-sized image at base coordinates."""
    cy, cx = by + OY - 0.5, bx + OX - 0.5
    return np.stack([map_coordinates(img[..., c], [cy, cx], order=1, mode='nearest')
                     for c in range(img.shape[2])], axis=-1)


class GroundTex:
    """The terrace's noise, made exactly as riverside.build_terrace makes it (same seed,
    same order), so it can be laid again at any resolution in ground coordinates."""

    def __init__(self, seed=21):
        rng = np.random.default_rng(seed)
        self.t1 = periodic_noise(512, 2048, rng, 13, 13).astype(np.float32)
        self.t2 = periodic_noise(512, 2048, rng, 4.5, 4.5).astype(np.float32)
        self.t3 = periodic_noise(512, 2048, rng, 1.6, 1.6).astype(np.float32)
        periodic_noise(CH - RS.sy(BRINK - 30), CW, rng, 1.2, 3.5)   # the painted grass grain
        self.t4 = periodic_noise(512, 2048, rng, 30, 30).astype(np.float32)

    @staticmethod
    def at(tex, X, Z, texels=100.0):
        return map_coordinates(tex, [Z * texels, X * texels + tex.shape[1] / 2], order=1,
                               mode='grid-wrap').astype(np.float32)


def terrace_colour(gt, X, Z, grain):
    """Colour of the terrace at ground points, as build_terrace paints it (grain: the fine
    grass texture, 0..1, any layout)."""
    xb, yb = to_base(X, Z)
    depth = np.clip((yb - BRINK) / 420, 0, 1.3)
    t1, t2, t3 = gt.at(gt.t1, X, Z), gt.at(gt.t2, X, Z), gt.at(gt.t3, X, Z)
    patch = t1 + 0.45 * t2
    bare = smooth((patch + 0.35 + 0.3 * depth) / 0.45)
    rgb = np.empty(X.shape + (3,), np.float32)
    rgb[:] = DAWN['snow']
    rgb = mixa(rgb, DAWN['snow_shade'], np.clip(0.22 + 0.15 * t3 + 0.12 * t2, 0, 1)[..., None])
    rgb = mixa(rgb, DAWN['snow_lit'], (smooth((xb - 700) / 1500) * 0.5 * smooth(1 - depth))[..., None])
    grass = mixa(np.broadcast_to(np.array(DAWN['grass_dark'], np.float32), rgb.shape).copy(),
                 DAWN['grass'], grain[..., None])
    grass = mixa(grass, DAWN['grass_lit'], np.clip(0.2 + 0.35 * t2, 0, 1)[..., None] * 0.5)
    grass = mixa(grass, DAWN['sage'], smooth((gt.at(gt.t4, X, Z) - 0.3) / 0.7)[..., None] * 0.4)
    rgb = mixa(rgb, grass, bare[..., None])
    rim = np.exp(-((patch + 0.35 + 0.3 * depth - 0.05) / 0.12) ** 2) * 0.35
    rgb = mixa(rgb, DAWN['snow_shade'], rim[..., None])
    return rgb, bare


def tuft_hi(seed, k=2.0, w=180, h=150):
    """steppe.tuft_sprite at k times the resolution."""
    rnd = random.Random(seed)
    s = surface(w * k, h * k)
    ctx = cairo.Context(s)
    ctx.scale(k, k)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = w * 0.4
    for _ in range(rnd.randint(18, 30)):
        x = cx + rnd.gauss(0, 10)
        ln = rnd.uniform(0.45, 0.95) * (h - 14)
        lean = rnd.uniform(0.1, 0.65)
        ctx.set_source_rgb(*mix(DAWN['grass_dark'], DAWN['grass_lit'], rnd.random() ** 0.8))
        ctx.set_line_width(rnd.uniform(1.6, 3.0))
        ctx.move_to(x, h - 6)
        ctx.curve_to(x + lean * ln * 0.1, h - 6 - ln * 0.5, x + lean * ln * 0.5, h - 6 - ln * 0.9,
                     x + lean * ln, h - 6 - ln * (1 - lean * 0.4))
        ctx.stroke()
    ctx.save()
    ctx.translate(cx + 6, h - 4)
    ctx.scale(34, 9)
    ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgb(*DAWN['snow'])
    ctx.fill()
    return s


_TUFTS = []


def tufts():
    if not _TUFTS:
        _TUFTS.extend(tuft_hi(300 + i) for i in range(6))
    return _TUFTS


_BRINK = {}


def brink_at(bx):
    """The terrace's brink line (base y) at base x, vectorised."""
    if not _BRINK:
        xs = np.arange(-OX - 400, W + OX + 400, 4.0)
        f = RS.brink_line()
        _BRINK['x'], _BRINK['y'] = xs, np.array([f(float(x)) for x in xs])
    return np.interp(bx, _BRINK['x'], _BRINK['y'])


def near_terrace(view, rays, gt, z_far, clear=(), seed=5, density=10.0):
    """The terrace laid again at full resolution, out to depth z_far: (rgb, weight, extras)
    where extras is an ARGB surface of tufts and pebbles drawn over it (in the view)."""
    rng = np.random.default_rng(seed)
    X, Z = rays['X'], rays['Z']
    # grass grain: streaky upright, a bit coarser where the ground is near
    g1 = periodic_noise(H, W, rng, 2.2, 7.0).astype(np.float32)
    g2 = periodic_noise(H, W, rng, 0.9, 2.6).astype(np.float32)
    grain = np.clip(0.5 + 0.25 * g1 + 0.18 * g2, 0, 1)
    rgb, bare = terrace_colour(gt, X, Z, grain)
    # snow crust: fine sparkle and grit, laid on the ground (so it shrinks with distance)
    sp = GroundTex.at(gt.t3, X * 7.3, Z * 7.3, texels=100.0)
    grit = GroundTex.at(gt.t2, X * 23.0 + 3.1, Z * 23.0, texels=100.0)
    snowy = (1 - bare)[..., None]
    rgb = mixa(rgb, DAWN['snow_shade'], (np.clip(grit - 1.1, 0, 1) * 0.5)[..., None] * snowy)
    rgb = mixa(rgb, DAWN['snow_lit'], (np.clip(sp - 1.3, 0, 1) * 0.6)[..., None] * snowy)
    terr = rays['ground'] & (rays['by'] > brink_at(rays['bx']) + 4)
    wgt = (terr * (1 - smooth((Z - z_far + 0.35) / 0.35))).astype(np.float32)
    # tufts, sage-less (wormwood is rare this near the camp) and pebbles, in ground coordinates
    s = surface(W, H)
    ctx = cairo.Context(s)
    rnd = random.Random(seed)
    zs = Z[rays['ground'] & (wgt > 0.01)]
    if zs.size:
        z0, z1 = max(float(zs.min()), view.cz + 0.05), min(float(zs.max()), z_far)
        items = []
        area = 0.0
        for _ in range(4000):
            zz = rnd.uniform(z0, z1)
            half = (W / 2 + 200) * (zz - view.cz) / view.f
            xx = view.cx + rnd.uniform(-half, half)
            area += 1
            if any((xx - cx_) ** 2 + ((zz - cz_) * 1.6) ** 2 < r_ ** 2 for cx_, cz_, r_ in clear):
                continue
            items.append((zz, xx, rnd.random(), rnd.randrange(6), rnd.uniform(0.75, 1.25)))
        # thin to the wanted density (per square ground unit)
        span = (z1 - z0) * ((W / 2 + 200) * ((z0 + z1) / 2 - view.cz) / view.f) * 2
        keep = int(density * span)
        rnd.shuffle(items)
        items = sorted(items[:keep], key=lambda e: -e[0])
        for zz, xx, kind, k, sc in items:
            px, py, kpx = view.proj(xx, zz)
            if not (-300 < px < W + 300 and py < H + 200):
                continue
            if kind < 0.72:
                spr = tufts()[k]
                hpx = 0.176 * kpx * sc
                f = hpx / spr.get_height()
                ctx.save()
                ctx.translate(px, py)
                ctx.scale(f, f)
                ctx.set_source_surface(spr, -spr.get_width() * 0.4, -spr.get_height())
                ctx.paint()
                ctx.restore()
            else:
                r = rnd.uniform(0.018, 0.05) * kpx * sc
                fl = view.ch / (zz - view.cz)
                ctx.save()
                ctx.translate(px, py)
                ctx.scale(r, r * max(0.35, fl * 2.2))
                ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
                ctx.restore()
                ctx.close_path()
                g = cairo.LinearGradient(px - r, 0, px + r, 0)
                g.add_color_stop_rgb(0, *mix(DAWN['stone'], (0.1, 0.1, 0.15), 0.4))
                g.add_color_stop_rgb(1, *mix(DAWN['stone'], LATE['lime_warm'], 0.3))
                ctx.set_source(g)
                ctx.fill()
                snow_foot(ctx, px - r * 0.1, py - r * 0.15, r * 0.85, r * 0.3)
    return rgb, wgt, s


def surface_rgba(s):
    s.flush()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)[:, :s.get_width()]
    a = a.astype(np.float32) / 255.0
    return a[..., 2::-1], a[..., 3]                      # premultiplied rgb, alpha


def depth_blur(rgb, sigma, levels=(0.0, 1.2, 2.5, 4.5, 7.5, 11.0, 16.0)):
    """Blur each pixel by its own sigma, by blending a stack of uniformly blurred copies."""
    stack = [rgb] + [gaussian_filter(rgb, (s, s, 0)) for s in levels[1:]]
    lv = np.array(levels, np.float32)
    sg = np.clip(sigma, 0, lv[-1])
    i = np.clip(np.searchsorted(lv, sg, side='right') - 1, 0, len(lv) - 2)
    u = ((sg - lv[i]) / (lv[i + 1] - lv[i]))[..., None]
    out = np.zeros_like(rgb)
    for j in range(len(lv) - 1):
        m = (i == j)[..., None]
        out += np.where(m, stack[j] * (1 - u) + stack[j + 1] * u, 0)
    return out


def coc(dist, focus, k):
    """Blur radius (px) for things at a distance, with the lens focused at `focus`."""
    return k * np.abs(1.0 - focus / np.maximum(dist, 1e-3))


class Backdrop:
    """The set seen from a view, with the near terrace redone and depth of field: built
    once, then painted as a still image."""

    def __init__(self, view, comp, gt, focus, blur=14.0, z_far=None, clear=(), seed=5,
                 extra=None):
        rays = _rays(view)
        rgb = sample(comp, rays['bx'], rays['by'])
        if z_far is None:
            z_far = view.cz + focus + 0.6
        nrgb, wgt, tufts_s = near_terrace(view, rays, gt, z_far, clear=clear, seed=seed)
        rgb = mixa(rgb, nrgb, wgt[..., None])
        dist = rays['dist']
        sig = coc(dist, focus, blur)
        # flat things lying on the near ground (tufts, pebbles, and whatever `extra` draws)
        # take the blur of the ground under their foot: draw them, then blur all together
        trgb, ta = surface_rgba(tufts_s)
        rgb = rgb * (1 - ta[..., None]) + trgb
        if extra is not None:
            es = surface(W, H)
            ectx = cairo.Context(es)
            extra(ectx, view)
            ergb, ea = surface_rgba(es)
            rgb = rgb * (1 - ea[..., None]) + ergb
        rgb = depth_blur(rgb, sig)
        self.view, self.focus, self.blur = view, focus, blur
        a = np.empty((H, W, 4), np.uint8)
        a[..., 2::-1] = np.clip(rgb * 255 + 0.5, 0, 255).astype(np.uint8)
        a[..., 3] = 255
        self.surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        self.surf.get_data()[:] = a.tobytes()
        self.surf.mark_dirty()

    def sigma(self, dist):
        return float(coc(np.array(dist), self.focus, self.blur))

    def paint(self, ctx, zoom=1.0, about=(960.0, 540.0)):
        ctx.save()
        if zoom != 1.0:
            ctx.translate(*about)
            ctx.scale(zoom, zoom)
            ctx.translate(-about[0], -about[1])
        ctx.set_source_surface(self.surf, 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_GOOD)
        ctx.paint()
        ctx.restore()


# ============================================================ blurred layers, per frame

def blur_layer(ctx, draw, sigma, pad=None):
    """Draw something (draw(ctx) in the current user space) blurred by sigma screen px."""
    if sigma < 0.5:
        draw(ctx)
        return
    rec = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
    rc = cairo.Context(rec)
    rc.set_matrix(ctx.get_matrix())
    draw(rc)
    x, y, w, h = rec.ink_extents()
    if w <= 0 or h <= 0:
        return
    pad = int(math.ceil(3 * sigma)) + 2 if pad is None else pad
    x0, y0 = int(math.floor(x)) - pad, int(math.floor(y)) - pad
    x1, y1 = int(math.ceil(x + w)) + pad, int(math.ceil(y + h)) + pad
    x0, y0, x1, y1 = max(x0, -50), max(y0, -50), min(x1, W + 50), min(y1, H + 50)
    if x1 <= x0 or y1 <= y0:
        return
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, x1 - x0, y1 - y0)
    tc = cairo.Context(tmp)
    tc.set_source_surface(rec, -x0, -y0)
    tc.paint()
    tmp.flush()
    ww, hh = x1 - x0, y1 - y0
    arr = np.frombuffer(tmp.get_data(), np.uint8).reshape(hh, tmp.get_stride() // 4, 4)[:, :ww]
    img = Image.fromarray(np.ascontiguousarray(arr), 'RGBA').filter(ImageFilter.GaussianBlur(sigma))
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, ww, hh)
    b = np.frombuffer(out.get_data(), np.uint8).reshape(hh, out.get_stride() // 4, 4)
    b[:, :ww] = np.asarray(img)
    out.mark_dirty()
    ctx.save()
    ctx.identity_matrix()
    ctx.set_source_surface(out, x0, y0)
    ctx.paint()
    ctx.restore()
