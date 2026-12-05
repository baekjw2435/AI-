"""Snowy forest scenery: procedural sprites, layers, snowfall and a film look.

Backgrounds are meant to be richer than the flat countryballs in front of them:
layered vector shapes with gradients, fog by distance, falling snow with motion
blur, letterbox bars, vignette and grain.
"""

import math
import random

import numpy as np
import cairocffi as cairo


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


# Dark blizzard at dusk: low light, cold blue-grey haze, snow still the brightest thing.
PAL = {
    'sky_top': hexrgb('#2c3747'),
    'sky_bot': hexrgb('#687685'),
    'fog': hexrgb('#768392'),
    'snow': hexrgb('#d2dae3'),
    'snow_mid': hexrgb('#b2bdca'),
    'snow_shade': hexrgb('#8896a7'),
    'snow_deep': hexrgb('#627186'),
    'needle': hexrgb('#1b2b28'),
    'needle_lit': hexrgb('#283f39'),
    'needle_dark': hexrgb('#0e1816'),
    'bark': hexrgb('#2a2421'),
    'birch': hexrgb('#c6c7c5'),
    'birch_shade': hexrgb('#8a8e93'),
    'birch_mark': hexrgb('#1c1a19'),
    'twig': hexrgb('#2e2723'),
}


def mix(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def surface(w, h):
    return cairo.ImageSurface(cairo.FORMAT_ARGB32, int(math.ceil(w)), int(math.ceil(h)))


def fog_over(ctx, colour, amount):
    """Tint everything already drawn on this surface towards a fog colour."""
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ATOP)
    ctx.set_source_rgba(*colour, amount)
    ctx.paint()
    ctx.restore()


def blur_surface(surf, radius):
    """Gaussian blur of an ARGB surface (premultiplied, so edges fade correctly)."""
    from PIL import Image, ImageFilter
    w, h = surf.get_width(), surf.get_height()
    surf.flush()
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)[:, :w]
    img = Image.fromarray(np.ascontiguousarray(a), 'RGBA').filter(ImageFilter.GaussianBlur(radius))
    out = surface(w, h)
    b = np.frombuffer(out.get_data(), np.uint8).reshape(h, out.get_stride() // 4, 4)
    b[:, :w] = np.asarray(img)
    out.mark_dirty()
    return out


# ---------------------------------------------------------------- sprites
# Every sprite's anchor is its bottom centre: (width / 2, height).

def spruce_sprite(seed, w=600, h=1300, scale=1.0, snow=1.0):
    """Spruce weighed down with snow: drooping tiers, needle fringe, snow on each tier.
    scale renders the same tree at a higher resolution, for trees close to the camera.
    snow below 1 leaves a thinner layer on each tier (0.3: a dusting, for a dry cold)."""
    rnd = random.Random(seed)
    s = surface(round(w * scale), round(h * scale))
    ctx = cairo.Context(s)
    ctx.scale(scale, scale)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = w / 2
    top, base = 34, h - 70
    lean = rnd.uniform(-14, 14)

    # trunk
    ctx.move_to(cx - 15, h)
    ctx.line_to(cx - 7, base - 260)
    ctx.line_to(cx + 7, base - 260)
    ctx.line_to(cx + 15, h)
    ctx.close_path()
    ctx.set_source_rgb(*PAL['bark'])
    ctx.fill()

    n = rnd.randint(10, 13)
    tiers = []
    for i in range(n):
        u = (i + 1) / n
        yb = top + (base - top) * u ** 0.9
        th = (base - top) / n * 2.1
        yt = max(top - 6, yb - th)
        wb = (w / 2 - 28) * (0.09 + 0.91 * u ** 1.05) * rnd.uniform(0.86, 1.04)
        xo = lean * (1 - u)
        tiers.append((yt, yb, wb, cx + xo + rnd.uniform(-6, 6)))

    for yt, yb, wb, tx in reversed(tiers):          # bottom tier first, upper tiers overlap
        _spruce_tier(ctx, rnd, tx, yt, yb, wb, snow)

    # snow cap on the tip
    yt, yb, wb, tx = tiers[0]
    c = 0.4 + 0.6 * snow
    ctx.move_to(tx - 13 * c, yt + 30 * c)
    ctx.curve_to(tx - 9 * c, yt + 8 * c, tx - 3 * c, yt - 6 * c, tx, yt - 10 * c)
    ctx.curve_to(tx + 4 * c, yt - 6 * c, tx + 10 * c, yt + 8 * c, tx + 14 * c, yt + 28 * c)
    ctx.curve_to(tx + 5 * c, yt + 34 * c, tx - 5 * c, yt + 36 * c, tx - 13 * c, yt + 30 * c)
    ctx.set_source_rgb(*PAL['snow'])
    ctx.fill()
    return s


def _spruce_tier(ctx, rnd, cx, yt, yb, wb, snow=1.0):
    th = yb - yt
    tips = max(3, int(wb / 38))
    droop_out = th * 0.16

    # tip positions along the bottom edge, right to left
    pts = []
    for k in range(tips + 1):
        f = k / tips
        x = cx + wb - 2 * wb * f
        edge = abs(1 - 2 * f)                        # 1 at the outer tips, 0 in the middle
        y = yb + droop_out * edge ** 1.5 + rnd.uniform(-4, 6)
        pts.append((x + rnd.uniform(-5, 5), y))

    notches = [th * rnd.uniform(0.10, 0.18) for _ in pts[1:]]

    def outline():                                   # same shape every call
        ctx.move_to(cx, yt)
        ctx.curve_to(cx + wb * 0.22, yt + th * 0.30, cx + wb * 0.70, yb - th * 0.22, pts[0][0], pts[0][1])
        for ((x0, y0), (x1, y1)), notch in zip(zip(pts, pts[1:]), notches):
            ctx.curve_to(x0 - (x0 - x1) * 0.25, y0 - notch, x1 + (x0 - x1) * 0.25, y1 - notch, x1, y1)
        ctx.curve_to(cx - wb * 0.70, yb - th * 0.22, cx - wb * 0.22, yt + th * 0.30, cx, yt)
        ctx.close_path()

    # needles: darker towards the bottom of the tier
    outline()
    g = cairo.LinearGradient(0, yt, 0, yb + droop_out)
    g.add_color_stop_rgb(0, *PAL['needle_lit'])
    g.add_color_stop_rgb(0.55, *PAL['needle'])
    g.add_color_stop_rgb(1, *PAL['needle_dark'])
    ctx.set_source(g)
    ctx.fill_preserve()
    g = cairo.LinearGradient(cx - wb, 0, cx + wb, 0)       # roundness: lit left, shaded right
    g.add_color_stop_rgba(0, 1, 1, 1, 0.05)
    g.add_color_stop_rgba(0.45, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.32)
    ctx.set_source(g)
    ctx.fill()

    # needle fringe hanging from the bottom edge
    ctx.set_source_rgb(*PAL['needle_dark'])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for j in range(7):
            f = rnd.random()
            x = x0 + (x1 - x0) * f
            y = y0 + (y1 - y0) * f - th * 0.12 * math.sin(math.pi * f) + 2
            ln = rnd.uniform(5, 13)
            ang = math.pi / 2 + rnd.uniform(-0.5, 0.5) + (0.35 if x > cx else -0.35)
            ctx.set_line_width(rnd.uniform(1.8, 3.2))
            ctx.move_to(x, y)
            ctx.line_to(x + ln * math.cos(ang), y + ln * math.sin(ang))
            ctx.stroke()

    # snow resting on the tier: bright top, clumpy lower edge with a blue underside
    sy = yt + th * rnd.uniform(0.50, 0.62) * (0.3 + 0.7 * snow)
    sw = wb * (0.93 if snow >= 1 else 0.6 + 0.33 * snow)
    bumps = max(3, int(sw / 34))

    def snow_shape(dy):
        ctx.move_to(cx, yt + 3 + dy)
        ctx.curve_to(cx + sw * 0.2, yt + th * 0.24 + dy, cx + sw * 0.66, sy - th * 0.18 + dy,
                     cx + sw, sy + th * 0.06 + dy)
        for k in range(bumps):
            x0 = cx + sw - 2 * sw * k / bumps
            x1 = cx + sw - 2 * sw * (k + 1) / bumps
            bulge = th * rnd.uniform(0.05, 0.12) * (0.4 + 0.6 * snow)
            ctx.curve_to(x0 - (x0 - x1) * 0.2, sy + bulge + dy, x1 + (x0 - x1) * 0.2, sy + bulge + dy,
                         x1, sy + rnd.uniform(-3, 3) + dy)
        ctx.curve_to(cx - sw * 0.66, sy - th * 0.18 + dy, cx - sw * 0.2, yt + th * 0.24 + dy, cx, yt + 3 + dy)
        ctx.close_path()

    ctx.save()
    outline()                                        # snow stays within the needles
    ctx.clip()
    state = rnd.getstate()
    snow_shape(5)
    ctx.set_source_rgb(*PAL['snow_shade'])
    ctx.fill()
    rnd.setstate(state)                              # same bumps, drawn again a little higher
    snow_shape(0)
    g = cairo.LinearGradient(0, yt, 0, sy + th * 0.1)
    g.add_color_stop_rgb(0, *PAL['snow'])
    g.add_color_stop_rgb(0.7, *PAL['snow'])
    g.add_color_stop_rgb(1, *PAL['snow_mid'])
    ctx.set_source(g)
    ctx.fill_preserve()
    g = cairo.LinearGradient(cx - sw, 0, cx + sw, 0)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.10)
    g.add_color_stop_rgba(0.5, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, *PAL['snow_deep'], 0.45)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()


def birch_sprite(seed, w=360, h=1600):
    """Bare birch: white trunk with dark marks, thin branches with snow on top."""
    rnd = random.Random(seed)
    s = surface(w, h)
    ctx = cairo.Context(s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = w / 2
    top = 70
    lean = rnd.uniform(-25, 25)

    def trunk_x(y):
        return cx + lean * (1 - y / h) ** 1.5

    def trunk_w(y):
        return 9 + 26 * (y / h) ** 1.2

    # branches behind and in front of the trunk
    branches = []
    for i in range(rnd.randint(12, 17)):
        y = rnd.uniform(top + 40, h * 0.62)
        side = rnd.choice((-1, 1))
        ang = math.radians(rnd.uniform(28, 62)) * side
        ln = rnd.uniform(70, 200) * (1 - (y / h) * 0.4)
        branches.append((y, ang, ln))
    ctx.set_source_rgb(*PAL['twig'])
    for y, ang, ln in branches:
        _twig(ctx, rnd, trunk_x(y), y, ang, ln, 4.0, 3)

    # trunk
    ys = np.linspace(top, h, 40)
    ctx.move_to(trunk_x(top), top - 10)
    for y in ys:
        ctx.line_to(trunk_x(y) + trunk_w(y) / 2, y)
    for y in ys[::-1]:
        ctx.line_to(trunk_x(y) - trunk_w(y) / 2, y)
    ctx.close_path()
    g = cairo.LinearGradient(cx - 20, 0, cx + 20, 0)
    g.add_color_stop_rgb(0, *PAL['birch'])
    g.add_color_stop_rgb(0.55, *PAL['birch'])
    g.add_color_stop_rgb(1, *PAL['birch_shade'])
    ctx.set_source(g)
    ctx.fill()

    # dark marks (lenticels), denser and bigger near the bottom
    ctx.set_source_rgb(*PAL['birch_mark'])
    for i in range(70):
        y = top + (h - top) * rnd.random() ** 0.7
        tw = trunk_w(y)
        x = trunk_x(y) + rnd.uniform(-0.5, 0.5) * tw
        ln = rnd.uniform(0.15, 0.55) * tw
        ctx.set_line_width(rnd.uniform(1.5, 3.5) * (0.6 + y / h))
        ctx.move_to(x - ln / 2, y)
        ctx.line_to(x + ln / 2, y + rnd.uniform(-1.5, 1.5))
        ctx.stroke()
    for i in range(5):
        y = h - rnd.uniform(20, 260)
        tw = trunk_w(y)
        ctx.save()
        ctx.translate(trunk_x(y) + rnd.uniform(-0.25, 0.25) * tw, y)
        ctx.scale(tw * rnd.uniform(0.2, 0.4), rnd.uniform(5, 12))
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.restore()
        ctx.fill()

    # fine twig crown at the top
    ctx.set_source_rgba(*PAL['twig'], 0.8)
    for i in range(10):
        _twig(ctx, rnd, trunk_x(top + 30), top + rnd.uniform(0, 60),
              math.radians(rnd.uniform(-45, 45)), rnd.uniform(40, 90), 1.6, 2)
    return s


def _twig(ctx, rnd, x, y, ang, ln, width, depth):
    x1 = x + ln * math.sin(ang)
    y1 = y - ln * math.cos(ang)
    mx = (x + x1) / 2 + rnd.uniform(-8, 8)
    my = (y + y1) / 2 + rnd.uniform(-6, 6)
    ctx.set_line_width(width)
    ctx.move_to(x, y)
    ctx.curve_to(mx, my, mx, my, x1, y1)
    src = ctx.get_source()
    ctx.stroke()
    if width > 2:                                   # snow lying along the upper side
        ctx.set_source_rgb(*PAL['snow'])
        ctx.set_line_width(width * 0.7)
        ctx.move_to(x + (x1 - x) * 0.15, y + (y1 - y) * 0.15 - width * 0.6)
        ctx.curve_to(mx, my - width * 0.6, mx, my - width * 0.6, x + (x1 - x) * 0.8, y + (y1 - y) * 0.8 - width * 0.5)
        ctx.stroke()
        ctx.set_source(src)
    if depth > 0:
        for k in range(rnd.randint(1, 3)):
            f = rnd.uniform(0.35, 0.85)
            _twig(ctx, rnd, x + (x1 - x) * f, y + (y1 - y) * f, ang + rnd.uniform(-0.7, 0.7),
                  ln * rnd.uniform(0.3, 0.55), width * 0.55, depth - 1)


def bush_sprite(seed, w=520, h=280):
    """Low shrub buried in snow, a few dark twigs poking out."""
    rnd = random.Random(seed)
    s = surface(w, h)
    ctx = cairo.Context(s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = w / 2
    ctx.set_source_rgb(*PAL['twig'])
    for i in range(14):
        x = cx + rnd.uniform(-0.38, 0.38) * w
        _twig(ctx, rnd, x, h * 0.55, math.radians(rnd.uniform(-35, 35)), rnd.uniform(40, 120), 2.6, 1)
    lumps = [(cx + rnd.uniform(-0.32, 0.32) * w, h * rnd.uniform(0.55, 0.72),
              rnd.uniform(0.13, 0.22) * w) for _ in range(7)]
    for x, y, r in sorted(lumps, key=lambda l: l[1]):
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 0.62)
        ctx.arc(0, 0, r, 0, 2 * math.pi)
        g = cairo.RadialGradient(-r * 0.3, -r * 0.45, r * 0.1, 0, 0, r)   # lit from above
        g.add_color_stop_rgb(0, *mix(PAL['snow'], (1, 1, 1), 0.3))
        g.add_color_stop_rgb(0.8, *PAL['snow'])
        g.add_color_stop_rgb(1, *PAL['snow'])       # no dark rim: lumps merge into one drift
        ctx.set_source(g)
        ctx.fill()
        ctx.restore()
    # lump bottoms soften into the ground snow (ATOP: only where something is drawn,
    # so no rectangle edge shows on ground of another colour)
    ctx.set_operator(cairo.OPERATOR_ATOP)
    g = cairo.LinearGradient(0, h * 0.45, 0, h)    # shade the drift's lower half, then
    g.add_color_stop_rgba(0, *PAL['snow_mid'], 0)    # let its foot melt into the ground snow
    g.add_color_stop_rgba(0.75, *PAL['snow_mid'], 0.5)
    g.add_color_stop_rgba(1, *PAL['snow'], 0.85)
    ctx.set_source(g)
    ctx.paint()
    return s


def flake_sprite(size=64, soft=False):
    """Round snowflake; soft ones are for out-of-focus flakes close to the camera."""
    s = surface(size, size)
    ctx = cairo.Context(s)
    r = size / 2
    g = cairo.RadialGradient(r, r, 0, r, r, r)
    if soft:
        g.add_color_stop_rgba(0, 1, 1, 1, 0.8)
        g.add_color_stop_rgba(0.5, 1, 1, 1, 0.5)
        g.add_color_stop_rgba(1, 1, 1, 1, 0)
    else:                                   # thick flake: solid core, short soft edge
        g.add_color_stop_rgba(0, 1, 1, 1, 1)
        g.add_color_stop_rgba(0.62, 1, 1, 1, 0.97)
        g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g)
    ctx.paint()
    return s


def draw_sprite(ctx, sprite, x, base_y, height, flip=False, fog=None, fog_amount=0.0, alpha=1.0,
                squeeze=1.0):
    """Draw a sprite with its bottom centre at (x, base_y), scaled to a pixel height
    (squeeze < 1 makes it narrower)."""
    sw, sh = sprite.get_width(), sprite.get_height()
    k = height / sh
    ctx.save()
    ctx.translate(x, base_y)
    ctx.scale((-k if flip else k) * squeeze, k)
    ctx.translate(-sw / 2, -sh)
    ctx.set_source_surface(sprite, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    if alpha >= 1:
        ctx.paint()
    else:
        ctx.paint_with_alpha(alpha)
    if fog is not None and fog_amount > 0.004:
        ctx.set_source_rgba(*fog, fog_amount * alpha)
        ctx.mask_surface(sprite, 0, 0)
    ctx.restore()


def periodic_noise(h, w, rng, sigma_x, sigma_y):
    """Gaussian-smoothed noise that wraps in both directions (filtered with an FFT)."""
    spec = np.fft.rfft2(rng.standard_normal((h, w)))
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.rfftfreq(w)[None, :]
    spec *= np.exp(-2 * np.pi ** 2 * ((fx * sigma_x) ** 2 + (fy * sigma_y) ** 2))
    out = np.fft.irfft2(spec, s=(h, w))
    return out / (out.std() + 1e-9)


def veil_sprite(seed, w=2048, h=1024, density=0.5):
    """White wind-streaked haze, seamless left to right, for sheets of blowing snow."""
    rng = np.random.default_rng(seed)
    acc = (periodic_noise(h, w, rng, 150, 45) + 0.5 * periodic_noise(h, w, rng, 50, 14)
           + 0.25 * periodic_noise(h, w, rng, 16, 5))
    acc /= acc.std()
    alpha = np.clip((acc + 1.6 - 3.2 * (1 - density)) / 2.6, 0, 1) ** 1.6
    # fade out towards the top and bottom edges so a sheet has no hard border
    yy = np.linspace(0, 1, h)[:, None]
    alpha *= np.clip(np.sin(np.pi * yy) * 1.6, 0, 1)
    s = surface(w, h)
    a = np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride() // 4, 4)[:, :w]
    a8 = (alpha * 255).astype(np.uint8)
    for c in range(4):
        a[..., c] = a8                                   # premultiplied white
    s.mark_dirty()
    return s


def draw_tiled(ctx, sprite, x_off, y, height, alpha, width_scale=1.0):
    """Repeat a seamless sprite across the frame, shifted by x_off pixels."""
    sw, sh = sprite.get_width(), sprite.get_height()
    k = height / sh
    tw = sw * k * width_scale
    x0 = (x_off % tw) - tw
    ctx.save()
    ctx.translate(0, y)
    while x0 < ctx.get_target().get_width():
        ctx.save()
        ctx.translate(x0, 0)
        ctx.scale(k * width_scale, k)
        ctx.set_source_surface(sprite, 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_GOOD)
        ctx.paint_with_alpha(alpha)
        ctx.restore()
        x0 += tw
    ctx.restore()


# ---------------------------------------------------------------- film look

class FilmLook:
    """Cool grade, vignette, letterbox bars and animated grain on a finished RGB24 frame."""

    def __init__(self, w, h, bar=108, grain=3.2, vignette=0.42, seed=7, tint=(1.03, 0.99, 0.95)):
        self.w, self.h, self.bar = w, h, bar
        self.tint = np.array(tint, np.float32)          # cairo stores B, G, R
        rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
        self.vig = (1 - vignette * np.clip((d - 0.35) / 0.65, 0, 1) ** 1.6)[..., None]
        self.grain = [rng.normal(0, grain, (h, w)).astype(np.float32)[..., None] for _ in range(6)]

    def apply(self, surf, n, fade_black=0.0, fade_white=0.0, white=(255, 255, 255)):
        surf.flush()
        stride = surf.get_stride()
        a = np.frombuffer(surf.get_data(), np.uint8).reshape(self.h, stride // 4, 4)[:, :self.w]
        rgb = a[..., :3].astype(np.float32) * self.tint
        if fade_white > 0:
            rgb += (np.array(white[::-1], np.float32) - rgb) * fade_white
        rgb *= self.vig
        rgb += self.grain[n % len(self.grain)]
        if fade_black > 0:
            rgb *= 1 - fade_black
        rgb[:self.bar] = 0
        rgb[self.h - self.bar:] = 0
        a[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
        surf.mark_dirty()
