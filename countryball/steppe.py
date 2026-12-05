"""Last-Glacial forest-steppe for chapter 1 (the Paleolithic).

Around 20,000 years ago Korea was cold and dry: an open mosaic of wormwood (Artemisia)
and grass steppe with clumps of spruce, pine, fir, larch and birch, and the snow lay
thin and wind-scoured (pollen records from Hanam and Jinju; see plan/ch01_research.json).
So this kit draws low rolling hills where dry grass shows through a thin snow cover,
groves rather than a closed forest, bare larches (they drop their needles in winter),
far snowy ranges, and a big sky.

Sprites are anchored at their bottom centre, like the ones in scenery.py, and lit from
the right (a low sun on that side); spruce and birch sprites from scenery.py are lit
from the left, so draw them flipped.
"""

import math
import random

import numpy as np
import cairocffi as cairo

from scenery import (surface, mix, hexrgb, draw_sprite, periodic_noise, blur_surface,
                     spruce_sprite, birch_sprite, _twig, fog_over)

H = 1080

DAWN = {
    # sky after the storm, sun low on the right
    'sky_top': hexrgb('#2b3449'),
    'sky_mid': hexrgb('#5b6884'),
    'sky_low': hexrgb('#a3abbd'),
    'sky_warm': hexrgb('#efc6a0'),
    'sun': hexrgb('#fff0d6'),
    'sun_glow': hexrgb('#f6c08e'),
    'cloud_dark': hexrgb('#3b4357'),
    'cloud_mid': hexrgb('#66708a'),
    'cloud_lit': hexrgb('#f3c59b'),
    # land
    'haze': hexrgb('#a4adc2'),
    'mount': hexrgb('#76809b'),
    'mount_shade': hexrgb('#5d6783'),
    'mount_snow': hexrgb('#cdd4e2'),
    'snow': hexrgb('#e2e6ee'),
    'snow_lit': hexrgb('#f6e8dc'),
    'snow_shade': hexrgb('#a2abc1'),
    'snow_deep': hexrgb('#7b87a1'),
    'grass': hexrgb('#9e865e'),
    'grass_dark': hexrgb('#5f4f3a'),
    'grass_lit': hexrgb('#cdae7c'),
    'sage': hexrgb('#8d907f'),           # wormwood: silver grey-green
    'needle': hexrgb('#1d2c27'),
    'needle_lit': hexrgb('#2f4537'),
    'needle_dark': hexrgb('#101a17'),
    'pine_bark': hexrgb('#7d5340'),
    'pine_bark_lit': hexrgb('#b0714b'),
    'larch': hexrgb('#5a4b43'),
    'stone': hexrgb('#5d5a5a'),
}

# the blizzard of the procession clip, for blending out of the storm
STORM = {
    'sky_top': hexrgb('#2c3747'),
    'sky_bot': hexrgb('#687685'),
    'fog': hexrgb('#768392'),
}


def mixa(a, b, t):
    """Array mix: a (..., 3), b colour, t (..., 1) or scalar."""
    return a + (np.asarray(b, np.float32) - a) * t


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def rgba_surface(rgb, alpha, full_h=None, y0=0):
    """rgb (h, w, 3) RGB floats 0..1 and alpha (h, w) -> premultiplied ARGB32 surface,
    optionally placed at row y0 of a taller surface."""
    h, w = alpha.shape
    s = surface(w, full_h or h)
    buf = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)
    pm = rgb * alpha[..., None]
    rows = slice(y0, y0 + h)
    buf[rows, :w, 0] = np.clip(pm[..., 2] * 255 + 0.5, 0, 255)
    buf[rows, :w, 1] = np.clip(pm[..., 1] * 255 + 0.5, 0, 255)
    buf[rows, :w, 2] = np.clip(pm[..., 0] * 255 + 0.5, 0, 255)
    buf[rows, :w, 3] = np.clip(alpha * 255 + 0.5, 0, 255)
    s.mark_dirty()
    return s


def ridge(rng, base, amp, scales=(520, 210, 80), weights=(1.0, 0.45, 0.18)):
    """A smooth crest line y(x)."""
    phases = [rng.uniform(0, 6.3) for _ in scales]

    def y(x):
        return base - amp * sum(w * math.sin(x / s + p) for w, s, p in zip(weights, scales, phases))
    return y


# ---------------------------------------------------------------- terrain

def terrain(width, crest, seed, *, band=70, sun=1.0, bare=0.45, patch=(240, 36), sage=0.35,
            haze=0.0, lit_k=2.5, streak=(1.2, 6.0)):
    """A hill layer as a full-height surface: snow over the slopes, lit warm where the
    ground faces the sun (crest falling to the right) and blue where it faces away;
    dry grass and wormwood showing through in patches, more on the wind-scoured crests.
    bare is roughly the share of ground that shows through."""
    rng = np.random.default_rng(seed)
    cy = np.array([crest(x) for x in range(width)], np.float32)
    y0 = max(0, int(math.floor(cy.min())) - 2)
    hh = H - y0
    ys = (np.arange(y0, H, dtype=np.float32) + 0.5)[:, None]
    d = ys - cy[None, :]
    alpha = np.clip(d + 0.5, 0, 1)
    slope = np.gradient(cy)
    lit = np.clip(0.5 + slope * lit_k, 0, 1)[None, :]
    top = np.exp(-np.clip(d, 0, None) / band)
    depth = np.clip(d / max(1.0, H - float(cy.min())), 0, 1)

    rgb = np.empty((hh, width, 3), np.float32)
    rgb[:] = DAWN['snow']
    rgb = mixa(rgb, DAWN['snow_lit'], (lit * top * sun * 0.95)[..., None])
    rgb = mixa(rgb, DAWN['snow_shade'], ((1 - lit) * top * 0.6 + depth * 0.18)[..., None])

    g = (periodic_noise(hh, width, rng, *patch) + 0.45 * periodic_noise(hh, width, rng, patch[0] * 0.3,
                                                                       patch[1] * 0.3))
    g = g + 1.2 * top                                       # crests blown bare
    inside = alpha > 0.5
    thr = np.quantile(g[inside], 1 - bare) if inside.any() else 0
    exposed = smooth((g - thr) / 0.45)

    tex = np.clip(0.5 + 0.32 * periodic_noise(hh, width, rng, *streak), 0, 1)
    grass = mixa(np.broadcast_to(np.array(DAWN['grass_dark'], np.float32), (hh, width, 3)).copy(),
                 DAWN['grass'], tex[..., None])
    sg = smooth((periodic_noise(hh, width, rng, patch[0] * 0.5, patch[1] * 0.6) - 0.2) / 0.8) * sage
    grass = mixa(grass, DAWN['sage'], sg[..., None])
    grass = mixa(grass, DAWN['grass_lit'], (lit * top * sun * 0.55)[..., None])
    grass = mixa(grass, DAWN['snow_deep'], ((1 - lit) * top * 0.25)[..., None])
    rgb = mixa(rgb, grass, exposed[..., None])
    if haze > 0:
        rgb = mixa(rgb, DAWN['haze'], haze)
    return rgba_surface(rgb, alpha, full_h=H, y0=y0)


def mountains(width, seed, base, amp, haze, snowline=0.55):
    """A far snowy range: jagged crest, snow down to snowline of each peak's height,
    shaded on the side away from the sun."""
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    y = ridge(rnd, base, amp, (330, 120, 45, 17), (1.0, 0.5, 0.22, 0.08))
    cy = np.array([y(x) for x in range(width)], np.float32)
    y0 = int(cy.min()) - 2
    hh = H - y0
    ys = (np.arange(y0, H, dtype=np.float32) + 0.5)[:, None]
    d = ys - cy[None, :]
    alpha = np.clip(d + 0.5, 0, 1)
    slope = np.gradient(cy)
    lit = np.clip(0.5 + slope * 1.6, 0, 1)[None, :]
    rgb = np.empty((hh, width, 3), np.float32)
    rgb[:] = DAWN['mount']
    rgb = mixa(rgb, DAWN['mount_shade'], ((1 - lit) * 0.8)[..., None])
    # snow: lower on the high peaks, broken into gullies
    peak = np.clip((base + amp * 0.2 - cy) / (amp * 1.6), 0, 1)[None, :]
    sl = (d < (peak * amp * 2.2 * snowline + 6 * periodic_noise(hh, width, rng, 3, 9)))
    snow = mixa(np.broadcast_to(np.array(DAWN['mount_snow'], np.float32), (hh, width, 3)).copy(),
                DAWN['snow_lit'], (lit * 0.7)[..., None])
    snow = mixa(snow, DAWN['snow_shade'], ((1 - lit) * 0.7)[..., None])
    rgb = np.where(sl[..., None] & (d > -1)[..., None], snow, rgb)
    rgb = mixa(rgb, DAWN['haze'], haze)
    return rgba_surface(rgb, alpha, full_h=H, y0=y0)


# ---------------------------------------------------------------- sprites

def pine_sprite(seed, w=560, h=900, snow=0.6):
    """A cold-climate pine: bare lower trunk, branches ending in rounded needle pads,
    a broad uneven crown, snow lying on the pads. Lit from the right."""
    rnd = random.Random(seed)
    s = surface(w, h)
    ctx = cairo.Context(s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = w / 2 + rnd.uniform(-20, 20)
    top = 40
    crown_bot = h * rnd.uniform(0.55, 0.66)
    lean = rnd.uniform(-30, 30)

    def tx(y):                                   # trunk centre, leaning a little up top
        return cx + lean * (1 - y / h) ** 1.4

    # trunk: grey-brown below, orange-brown where the bark thins up in the crown
    ys = np.linspace(top + 30, h, 30)
    ctx.move_to(tx(top + 30), top + 30)
    for y in ys:
        ctx.line_to(tx(y) + (4 + 13 * (y / h) ** 1.1), y)
    for y in ys[::-1]:
        ctx.line_to(tx(y) - (4 + 13 * (y / h) ** 1.1), y)
    ctx.close_path()
    g = cairo.LinearGradient(0, top, 0, h)
    g.add_color_stop_rgb(0, *DAWN['pine_bark_lit'])
    g.add_color_stop_rgb(0.55, *DAWN['pine_bark'])
    g.add_color_stop_rgb(1, *mix(DAWN['pine_bark'], (0.2, 0.17, 0.15), 0.5))
    ctx.set_source(g)
    ctx.fill_preserve()
    g = cairo.LinearGradient(cx - 18, 0, cx + 18, 0)          # shaded left, lit right
    g.add_color_stop_rgba(0, 0, 0, 0, 0.45)
    g.add_color_stop_rgba(0.6, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 1, 0.85, 0.7, 0.18)
    ctx.set_source(g)
    ctx.fill()

    # whorls, bottom first so upper pads overlap the lower ones
    n = rnd.randint(7, 9)
    whorls = []
    for i in range(n):
        u = i / (n - 1)                                        # 0 top .. 1 bottom
        y = top + 26 + (crown_bot - top - 26) * u + rnd.uniform(-12, 12)
        half = (w * 0.45) * (0.22 + 0.78 * math.sin(math.pi * min(1.0, 0.18 + 0.78 * u)))
        whorls.append((y, half, u))
    for y, half, u in reversed(whorls):
        pads = []
        for side in (-1, 1):
            if rnd.random() < 0.15 and u > 0.3:
                continue                                       # a gap in the crown
            px = tx(y) + side * half * rnd.uniform(0.5, 0.78)
            pads.append((px, y + rnd.uniform(-6, 8), half * rnd.uniform(0.42, 0.6), rnd.uniform(24, 36)))
            # the branch out to it
            ctx.set_source_rgb(*mix(DAWN['pine_bark'], (0.1, 0.1, 0.1), 0.4))
            ctx.set_line_width(5 + 5 * u)
            ctx.move_to(tx(y + 10), y + 10)
            ctx.curve_to(tx(y) + side * half * 0.3, y + 4, px - side * 20, y + 6, px, y + 4)
            ctx.stroke()
        if u < 0.35:
            pads.append((tx(y), y - 4, half * 0.5, rnd.uniform(26, 34)))
        for px, py, rx, ry in pads:
            _needle_pad(ctx, rnd, px, py, rx, ry, snow)
    return s


def _needle_pad(ctx, rnd, px, py, rx, ry, snow):
    """A flattened cloud of needles: a union of circles, dark below, lit top-right,
    with a band of snow along its top."""
    k = max(4, int(rx / 16))
    circles = []
    for j in range(k):
        f = (j + 0.5) / k
        x = px - rx + 2 * rx * f
        r = ry * (0.55 + 0.45 * math.sin(math.pi * f)) * rnd.uniform(0.85, 1.15)
        circles.append((x, py - r * 0.35 + rnd.uniform(-4, 4), r))

    def path(dy=0.0):
        for x, y, r in circles:
            ctx.new_sub_path()
            ctx.arc(x, y + dy, r, 0, 2 * math.pi)

    ctx.save()
    path()
    ctx.clip()
    ctx.set_source_rgb(*DAWN['snow'])                          # snow everywhere in the pad ...
    ctx.paint()
    path(ry * 0.42 * snow)                                     # ... then needles over all but the top band
    g = cairo.LinearGradient(0, py - ry, 0, py + ry * 0.8)
    g.add_color_stop_rgb(0, *DAWN['needle_lit'])
    g.add_color_stop_rgb(0.5, *DAWN['needle'])
    g.add_color_stop_rgb(1, *DAWN['needle_dark'])
    ctx.set_source(g)
    ctx.fill()
    g = cairo.LinearGradient(px - rx, 0, px + rx, 0)            # snow shaded on the left
    g.add_color_stop_rgba(0, *DAWN['snow_shade'], 0.55)
    g.add_color_stop_rgba(0.6, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, *DAWN['snow_lit'], 0.35)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()
    # needle fringe below
    ctx.set_source_rgb(*DAWN['needle_dark'])
    for x, y, r in circles:
        for _ in range(4):
            a = rnd.uniform(0.25, 0.75) * math.pi
            x0, y0 = x + r * math.cos(a), y + r * math.sin(a)
            ln = rnd.uniform(4, 10)
            ctx.set_line_width(rnd.uniform(1.6, 2.6))
            ctx.move_to(x0, y0)
            ctx.line_to(x0 + ln * math.cos(a), y0 + ln * math.sin(a))
            ctx.stroke()


def larch_sprite(seed, w=440, h=1000):
    """A larch in winter: needles shed, a straight trunk and a cone of fine bare twigs."""
    rnd = random.Random(seed)
    s = surface(w, h)
    ctx = cairo.Context(s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = w / 2
    top = 30
    col = DAWN['larch']
    # twig haze first, behind the branches
    ctx.set_source_rgba(*col, 0.28)
    for _ in range(160):
        y = rnd.uniform(top + 30, h * 0.8)
        u = (y - top) / (h * 0.8 - top)
        ln = (25 + 165 * u) * rnd.uniform(0.5, 1.0)
        side = rnd.choice((-1, 1))
        ctx.set_line_width(rnd.uniform(0.8, 1.5))
        ctx.move_to(cx, y)
        ctx.curve_to(cx + side * ln * 0.4, y - 6, cx + side * ln * 0.8, y + 2, cx + side * ln, y + rnd.uniform(-8, 16))
        ctx.stroke()
    # branches, slightly drooping, with snow on the thicker ones
    ctx.set_source_rgb(*col)
    for _ in range(rnd.randint(24, 32)):
        y = rnd.uniform(top + 40, h * 0.78)
        u = (y - top) / (h * 0.78 - top)
        ln = (20 + 170 * u) * rnd.uniform(0.7, 1.05)
        side = rnd.choice((-1, 1))
        ang = side * math.radians(rnd.uniform(70, 100))       # near horizontal
        _twig(ctx, rnd, cx, y, ang, ln, 3.2 + 1.6 * u, 2)
    # trunk
    ctx.move_to(cx - 1.5, top)
    ctx.line_to(cx + 1.5, top)
    ctx.line_to(cx + 12, h)
    ctx.line_to(cx - 12, h)
    ctx.close_path()
    g = cairo.LinearGradient(cx - 12, 0, cx + 12, 0)
    g.add_color_stop_rgb(0, *mix(col, (0, 0, 0), 0.35))
    g.add_color_stop_rgb(1, *mix(col, (0.85, 0.72, 0.6), 0.25))
    ctx.set_source(g)
    ctx.fill()
    return s


def tuft_sprite(seed, w=180, h=150):
    """A clump of dry steppe grass, blades bent by the wind (blowing to the right)."""
    rnd = random.Random(seed)
    s = surface(w, h)
    ctx = cairo.Context(s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = w * 0.4
    for _ in range(rnd.randint(18, 30)):
        x = cx + rnd.gauss(0, 10)
        ln = rnd.uniform(0.45, 0.95) * (h - 14)
        lean = rnd.uniform(0.1, 0.65)
        col = mix(DAWN['grass_dark'], DAWN['grass_lit'], rnd.random() ** 0.8)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(rnd.uniform(1.6, 3.0))
        ctx.move_to(x, h - 6)
        ctx.curve_to(x + lean * ln * 0.1, h - 6 - ln * 0.5, x + lean * ln * 0.5, h - 6 - ln * 0.9,
                     x + lean * ln, h - 6 - ln * (1 - lean * 0.4))
        ctx.stroke()
    # a little snow caught at its foot
    ctx.save()
    ctx.translate(cx + 6, h - 4)
    ctx.scale(34, 9)
    ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgb(*DAWN['snow'])
    ctx.fill()
    return s


def sage_sprite(seed, w=230, h=130):
    """A low wormwood (Artemisia) bush: a dome of fine branching stems with silvery
    seed heads, a dusting of snow on top."""
    rnd = random.Random(seed)
    s = surface(w, h)
    ctx = cairo.Context(s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx, base = w / 2, h - 6
    tips = []
    for _ in range(rnd.randint(26, 38)):
        a = rnd.uniform(-1.15, 1.15)
        ln = (h - 20) * rnd.uniform(0.55, 1.0) * (1 - 0.35 * abs(a))
        x1 = cx + math.sin(a) * ln * 1.5
        y1 = base - math.cos(a) * ln
        ctx.set_source_rgb(*mix(DAWN['grass_dark'], DAWN['sage'], rnd.uniform(0.2, 0.6)))
        ctx.set_line_width(rnd.uniform(1.2, 2.2))
        ctx.move_to(cx + rnd.uniform(-8, 8), base)
        ctx.curve_to(cx + (x1 - cx) * 0.2, base - ln * 0.5, x1, y1 + ln * 0.25, x1, y1)
        ctx.stroke()
        tips.append((x1, y1))
    for x, y in tips:
        for _ in range(5):
            ctx.arc(x + rnd.gauss(0, 4), y + rnd.gauss(0, 3), rnd.uniform(1.6, 3.2), 0, 2 * math.pi)
            ctx.set_source_rgb(*mix(DAWN['sage'], DAWN['snow_shade'], rnd.uniform(0, 0.5)))
            ctx.fill()
        if y < base - (h - 20) * 0.55 and rnd.random() < 0.7:  # snow on the top ones
            ctx.arc(x + 1, y - 2, rnd.uniform(2.5, 4.5), math.pi, 2 * math.pi)
            ctx.set_source_rgb(*DAWN['snow'])
            ctx.fill()
    return s


def make_sprites():
    return {
        'spruce': [spruce_sprite(i) for i in range(6)],
        'pine': [pine_sprite(100 + i) for i in range(4)],
        'larch': [larch_sprite(200 + i) for i in range(3)],
        'birch': [birch_sprite(10 + i) for i in range(3)],
        'tuft': [tuft_sprite(300 + i) for i in range(6)],
        'sage': [sage_sprite(400 + i) for i in range(4)],
    }


# how wide each kind is drawn relative to its sprite (spruces narrow, as in the cold north)
SQUEEZE = {'spruce': 0.78, 'pine': 1.0, 'larch': 0.9, 'birch': 1.0}
# Last-Glacial mix from the pollen: spruce and pine lead, then birch, larch
MIX = (('spruce', 0.36), ('pine', 0.30), ('birch', 0.20), ('larch', 0.14))


def pick(rnd, mix_=MIX):
    r = rnd.random()
    for k, p in mix_:
        r -= p
        if r <= 0:
            return k
    return mix_[-1][0]


def draw_tree(ctx, sprites, kind, k, x, base, height, flip=None):
    spr = sprites[kind][k % len(sprites[kind])]
    if flip is None:                       # face the lit side to the sun on the right
        flip = kind in ('spruce', 'birch')
    hh = height * (1.1 if kind == 'birch' else 1.0)
    draw_sprite(ctx, spr, x, base, hh, flip=flip, squeeze=SQUEEZE[kind])


def groves(rnd, width, crest, n, spread, height, depth=(0, 12), clump=(3, 10), lone=0.35, avoid=()):
    """Tree positions in clumps with some lone trees between: (base_y, x, h, kind, k)."""
    out = []
    for _ in range(n):
        gx = rnd.uniform(0, width)
        if any(a <= gx <= b for a, b in avoid):
            continue
        for _ in range(rnd.randint(*clump)):
            x = gx + rnd.gauss(0, spread)
            dd = rnd.uniform(*depth)
            out.append((crest(x) + dd, x, rnd.uniform(*height) * (1 + dd / 400), pick(rnd), rnd.randrange(12)))
    for _ in range(int(n * lone * 3)):
        x = rnd.uniform(0, width)
        if any(a <= x <= b for a, b in avoid):
            continue
        dd = rnd.uniform(*depth)
        out.append((crest(x) + dd, x, rnd.uniform(*height), pick(rnd), rnd.randrange(12)))
    out.sort()
    return out


def snow_foot(ctx, x, y, rx, ry):
    """Snow drifted against a trunk, fading into the ground."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, max(ry, 0.5))
    ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
    ctx.scale(1, 0.3)
    ctx.arc(0, 0, 1, 0, math.pi)
    ctx.restore()
    g = cairo.LinearGradient(0, y - ry, 0, y + ry * 0.3)
    g.add_color_stop_rgba(0, *DAWN['snow'], 1)
    g.add_color_stop_rgba(0.6, *DAWN['snow_shade'], 0.9)
    g.add_color_stop_rgba(1, *DAWN['snow_shade'], 0)
    ctx.set_source(g)
    ctx.fill()


# ---------------------------------------------------------------- sky

class CloudDeck:
    """A cloud layer from smooth noise, rendered at low resolution and scaled up.
    cover runs from 1 (overcast storm) down to 0 (broken cloud with clear gaps)."""

    def __init__(self, w, y0, y1, seed, scale=4):
        rng = np.random.default_rng(seed)
        self.scale, self.y0 = scale, y0
        self.gw = int(w / scale) + 2
        self.gh = int((y1 - y0) / scale) + 2
        self.period = self.gw * 3
        n = (periodic_noise(self.gh, self.period, rng, 30, 6) + 0.55 * periodic_noise(self.gh, self.period, rng, 10, 2.6)
             + 0.25 * periodic_noise(self.gh, self.period, rng, 3.5, 1.2))
        self.n = (n / n.std()).astype(np.float32)

    def render(self, drift, cover, sun, warmth, storm_mix, lift_right=0.0):
        """drift: px the deck has moved; sun: (x, y) screen; warmth 0..1; storm_mix 1 = storm colours."""
        s = self.scale
        off = int(drift / s) % self.period
        idx = (np.arange(self.gw) + off) % self.period
        n = self.n[:, idx]
        yy = np.linspace(0, 1, self.gh, dtype=np.float32)[:, None]          # 0 top .. 1 horizon
        xx = (np.arange(self.gw, dtype=np.float32) * s)[None, :]
        sx, sy = sun
        near_sun = np.exp(-(((xx - sx) / 700) ** 2 + ((yy * (self.gh * s) + self.y0 - sy) / 260) ** 2))
        thr = -2.6 + 2.95 * (1 - cover)                                     # overcast .. broken
        dens = n + 0.9 * (1 - yy) - 0.9 * near_sun * (1 - cover) - lift_right * (xx / (self.gw * s))
        a = smooth((dens - thr) / 1.1)
        # edges that face the sun catch its light
        shift = np.roll(n, (-2, -3), axis=(0, 1))
        rim = np.clip((n - shift) * 0.9 + 0.15, 0, 1)
        base = mixa(np.broadcast_to(np.array(DAWN['cloud_dark'], np.float32), n.shape + (3,)).copy(),
                    DAWN['cloud_mid'], np.clip(0.55 - 0.25 * n + 0.35 * yy, 0, 1)[..., None])
        lit = np.clip(rim * (0.35 + 0.9 * near_sun) + 0.35 * yy * near_sun, 0, 1) * warmth
        col = mixa(base, DAWN['cloud_lit'], lit[..., None])
        storm = mixa(np.broadcast_to(np.array(STORM['sky_top'], np.float32), n.shape + (3,)).copy(),
                     STORM['sky_bot'], (yy * 0.9)[..., None])
        col = mixa(col, storm, storm_mix)
        return rgba_surface(col, a)

    def draw(self, ctx, surf):
        ctx.save()
        ctx.translate(0, self.y0)
        ctx.scale(self.scale, self.scale)
        ctx.set_source_surface(surf, 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
        ctx.paint()
        ctx.restore()


def paint_layer(ctx, surf, x, tint=None, amount=0.0):
    """Paint a layer surface at x, tinted towards a colour (only where the layer is drawn)."""
    if tint is None or amount < 0.004:
        ctx.set_source_surface(surf, x, 0)
        ctx.paint()
        return
    ctx.save()
    ctx.push_group()
    ctx.set_source_surface(surf, x, 0)
    ctx.paint()
    fog_over(ctx, tint, min(amount, 1.0))
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()
