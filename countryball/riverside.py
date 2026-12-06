"""The river terrace (set E) for chapter 1: a camp on a terrace of the Namhan River.

Seen from the terrace, looking across the river: in front the flat terrace with thin snow
and dry grass, its brink, the gravel bank below it, the river with ice along both banks,
and on the far side a limestone cliff of the kind that lines the river at Danyang, with
pines on its ledges and a wooded top. To the right the cliff falls away to a gap with far
ridges and the low sun.

Every layer is built once on a canvas larger than the frame, so the camera can pull back
(a dolly out, with parallax: each layer has a distance, and nearer layers shrink faster).
Light is that of a cold late afternoon; scenes grade it per frame towards dusk or night.

Screen coordinates are 1920 x 1080 at the start of a shot; canvas = screen + (OX, OY).
"""

import math
import random

import numpy as np
import cairocffi as cairo

from scenery import surface, mix, hexrgb, draw_sprite, periodic_noise, blur_surface, fog_over
from steppe import (DAWN, mixa, smooth, rgba_surface, ridge, mountains, make_sprites, draw_tree,
                    snow_foot)

W, H = 1920, 1080
OX, OY = 280, 160                 # canvas origin offset: room to pull back
CW, CH = W + 2 * OX, H + 2 * OY
ANCHOR = (960.0, 620.0)           # the screen point the camera pulls back towards

FAR_BAR = 610                     # far gravel bar, below the cliff's talus
WATER_Y = 634                     # far edge of the main channel
CHANNEL_NEAR = 690                # near edge of the main channel (its border ice)
THREAD = (727, 742)               # a side thread, mostly frozen, across part of the bed
NEAR_WATER = 744                  # the near gravel bank starts here
BRINK = 812                       # the terrace's edge
SUN0 = (1650.0, 470.0)            # the sun at the start of a shot
YH = 525.0                        # horizon of the terrace's ground plane: things on it scale with y - YH

DIST = {'ridges': 14.0, 'cliff': 4.2, 'river': 2.7, 'gravel': 1.7, 'terrace': 1.0, 'fg': 0.7}

LATE = {
    'sky_top': hexrgb('#4f5f82'),
    'sky_mid': hexrgb('#8d93ad'),
    'sky_low': hexrgb('#e2c3b0'),
    'sky_warm': hexrgb('#f6c391'),
    'sun': hexrgb('#fff1d8'),
    'sun_glow': hexrgb('#f7b77e'),
    'lime': hexrgb('#cdc6b6'),           # limestone in light
    'lime_warm': hexrgb('#efd3ab'),      # grazing sun on it
    'lime_shade': hexrgb('#7c7d8a'),
    'lime_deep': hexrgb('#4d5061'),
    'streak': hexrgb('#59585a'),
    'rust': hexrgb('#b48a63'),
    'scree': hexrgb('#8f8b86'),
    'water_far': hexrgb('#3d4c5e'),
    'water': hexrgb('#61748a'),
    'water_lit': hexrgb('#c9b8a8'),
    'ice': hexrgb('#dbe4ec'),
    'ice_shade': hexrgb('#9fb0c4'),
    'ice_edge': hexrgb('#4d5d72'),
    'gravel': hexrgb('#8d877f'),
    'gravel_dark': hexrgb('#5b5856'),
    'gravel_lit': hexrgb('#c4b6a1'),
    'mud': hexrgb('#6a5a48'),
}


def canvas():
    return surface(CW, CH)


def sx(x):
    return x + OX


def sy(y):
    return y + OY


# ============================================================ the cliff across the river

def cliff_top(rnd):
    """The cliff's skyline in screen coordinates: high and blocky on the left, a wooded
    knoll, then stepping down to the river gap on the right."""
    base = ridge(rnd, 0, 1, (210, 80, 29), (1.0, 0.35, 0.15))
    steps = []                                   # (x, rise): small cliffs in the skyline
    x = -OX
    while x < W + OX:
        x += rnd.uniform(60, 190)
        steps.append((x, rnd.uniform(-34, 34), rnd.uniform(3, 9)))

    def y(x):
        shape = (285 - 50 * math.exp(-((x - 620) / 240) ** 2) + 46 * math.exp(-((x - 1010) / 140) ** 2)
                 + 250 * float(smooth(np.float32((x - 1060) / 540))) + 60 * float(smooth(np.float32((x - 1560) / 320))))
        blocks = sum(r * float(smooth(np.float32((x - xs) / ws))) for xs, r, ws in steps)
        blocks -= sum(r for _, r, _ in steps) * 0.5
        return shape + 14 * base(x) + 0.55 * (blocks - 0)
    return y


def cast_shadow(h, slope):
    """Shadow from a light low on the right: a point is shaded if the relief to its right
    rises above the line falling towards it at `slope` (height per px)."""
    w = h.shape[1]
    xs = np.arange(w, dtype=np.float32)[None, :]
    v = h - slope * xs                           # relief seen along the light
    m = np.maximum.accumulate(v[:, ::-1], axis=1)[:, ::-1]
    m = np.concatenate([m[:, 1:], np.full((h.shape[0], 1), -1e9, np.float32)], axis=1)
    return np.clip((m - v) / 3.0, 0, 1)          # soft edge over a few units


def forest_edge(xs, base, rnd, n, hw=(3.0, 7.0), tip=(8.0, 22.0)):
    """A skyline of conifer tips standing on the line `base` (screen y over xs)."""
    edge = base.copy()
    for _ in range(n):
        x0 = rnd.uniform(xs[0], xs[-1])
        w, t = rnd.uniform(*hw), rnd.uniform(*tip)
        i0 = max(int(x0 - w - xs[0]), 0)
        i1 = min(int(x0 + w - xs[0]) + 2, len(xs))
        seg = xs[i0:i1]
        edge[i0:i1] = np.minimum(edge[i0:i1], base[i0:i1] - t * np.clip(1 - np.abs(seg - x0) / w, 0, 1))
    return edge


def shrub(ctx, x, y, r, rnd, dark, lit, bare=False):
    """A low bush rooted at (x, y): a mound of small blobs (evergreen) or a fan of twigs
    (bare), its right side catching the low sun."""
    if bare:
        ctx.set_line_width(max(0.6, r * 0.09))
        for _ in range(int(7 + r)):
            a = rnd.uniform(-1.1, 1.1)
            ln = r * rnd.uniform(0.9, 1.6)
            ctx.move_to(x + a * r * 0.15, y)
            ctx.curve_to(x + a * r * 0.4, y - ln * 0.4, x + a * r * 0.9, y - ln * 0.7,
                         x + a * r * 1.1, y - ln * (1 - 0.3 * abs(a)))
            ctx.set_source_rgba(*mix(dark, lit, 0.5 + 0.4 * max(a, 0)), 0.85)
            ctx.stroke()
        return
    n = int(5 + r * 0.9)
    for i in range(n):
        a = rnd.uniform(-1, 1)
        h = (1 - a * a) ** 0.7
        bx = x + a * r * 1.25
        by = y - h * r * rnd.uniform(0.35, 0.85)
        br = r * rnd.uniform(0.28, 0.5)
        ctx.arc(bx, by, br, 0, 2 * math.pi)
        ctx.set_source_rgb(*mix(dark, lit, rnd.uniform(0.0, 0.3) + 0.15 * (i / n)))
        ctx.fill()
        if a > 0.25 and rnd.random() < 0.6:                   # lit rim towards the sun
            ctx.arc(bx + br * 0.25, by - br * 0.1, br * 0.75, -1.2, 0.6)
            ctx.set_source_rgba(*lit, 0.55)
            ctx.set_line_width(max(0.8, br * 0.35))
            ctx.stroke()


def build_cliff(sp, seed=41):
    """The limestone cliff with the wooded hill behind it, its talus and its trees, on a
    canvas. Returns (surface, top(x)).

    The sun is low, beyond the cliff and to the right, so the face is in its own shade:
    the form shows by sky light (buttresses pale, gullies and overhangs dark) and by a warm
    rim of sun on every surface turned to the right and along the skyline."""
    from icemap import blur
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    top = cliff_top(rnd)
    xs = np.arange(CW, dtype=np.float32) - OX
    ytop = np.array([top(x) for x in xs], np.float32)
    ybase = FAR_BAR - 14 + 6 * np.sin(xs / 140) + 4 * np.sin(xs / 51 + 1)

    # the hill behind: a forested slope rising beyond the cliff top, dark against the light
    fade = 1 - smooth(np.float32((xs - 1150) / 420))
    lift = (62 + 30 * periodic_noise(1, CW, rng, 160, 1)[0] + 18 * periodic_noise(1, CW, rng, 50, 1)[0]) * fade + 6
    crest = ytop - lift + 7 * np.abs(periodic_noise(1, CW, rng, 9, 1)[0])
    hill = forest_edge(xs, crest, rnd, int(CW / 2.5), hw=(1.8, 4.0), tip=(3, 10))
    hill = forest_edge(xs, hill, rnd, int(CW / 60), hw=(3, 6), tip=(10, 18))
    y0 = int(min(hill.min(), ytop.min())) - 4
    y1 = FAR_BAR + 8
    hh = y1 - y0
    yy = (np.arange(y0, y1, dtype=np.float32) + 0.5)[:, None]
    X = xs[None, :] + 0 * yy

    # ---- the face as a height field (px towards us)
    # buttresses and gullies running down the face
    n = periodic_noise(hh, CW, rng, 30, 120) + 0.5 * periodic_noise(hh, CW, rng, 11, 40)
    macro = 22 * np.tanh(1.5 * n)
    # columns between vertical joints, rounded, with ragged joints
    bounds = [0.0]
    while bounds[-1] < CW + 200:
        bounds.append(bounds[-1] + rnd.uniform(30, 150))
    bounds = np.array(bounds, np.float32)
    nb = len(bounds)
    camp = np.array([rnd.uniform(2, 12) for _ in range(nb)], np.float32)
    wander = (10 * periodic_noise(hh, 8, rng, 4, 90)[:, :1]).astype(np.float32)
    xc = X + OX + 2.5 * periodic_noise(hh, CW, rng, 1.2, 5) + wander
    ci = np.clip(np.searchsorted(bounds, xc) - 1, 0, nb - 2)
    u = (xc - bounds[ci]) / (bounds[ci + 1] - bounds[ci])
    colh = camp[ci] * np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1)) ** 0.5

    def hashf(k, salt):
        return np.modf(np.abs(np.sin(k * 12.9898 + salt * 78.233)) * 43758.5453)[0].astype(np.float32)
    # beds, gently tilted; only some stand out as ledges
    bb = [0.0]
    while bb[-1] < hh + 900:
        bb.append(bb[-1] + rnd.uniform(10, 46))
    bb = np.array(bb, np.float32)
    yb = yy - y0 + 0.035 * (X + OX) + 3 * periodic_noise(hh, CW, rng, 40, 3)
    bi = np.clip(np.searchsorted(bb, yb) - 1, 0, len(bb) - 1)
    bif = bi.astype(np.float32)
    bed = (hashf(bif, 3.0) > 0.62) * (3 + 6 * hashf(bif, 7.0)) * smooth((periodic_noise(hh, CW, rng, 60, 30) + 0.6) / 0.8)
    block = hashf((ci * 977 + bi).astype(np.float32), 1.0)

    # a vegetated bench across the face where it steps back
    frac = 0.44 + 0.07 * periodic_noise(1, CW, rng, 150, 1)[0]
    tier = ytop + (ybase - ytop) * frac
    has = smooth((periodic_noise(1, CW, rng, 80, 1)[0] + 0.15) / 0.5) * (1 - smooth(np.float32((xs - 1250) / 200)))
    bw = 10 + 16 * has
    dt = yy - tier[None, :]
    bench = smooth((dt + 2) / 7) * smooth((bw[None, :] - dt) / 7) * has[None, :]

    fine = periodic_noise(hh, CW, rng, 2.0, 1.6)
    mid = periodic_noise(hh, CW, rng, 9, 6)
    h = macro + colh * (0.6 + 0.4 * block) + 4 * block + bed + 0.7 * mid + 0.25 * fine - 9 * bench
    h = blur(h, 0.7)

    # ---- light
    gx = np.gradient(h, axis=1)
    shadow = cast_shadow(h, 0.22)
    rim = np.clip((-gx - 0.55) * 1.2, 0, 1) * (1 - shadow)         # turned to the sun, unshaded
    hb = blur(h, 12)
    occ = np.clip((hb - h) / 11, 0, 1)                                # gullies, recesses
    prom = np.clip((h - hb) / 11, 0, 1)                               # buttress noses
    ledge = np.clip((h - np.roll(h, 3, axis=0)) / 4, 0, 1)            # tops of jutting beds
    under = np.clip((np.roll(h, 3, axis=0) - h) / 4, 0, 1)            # beneath them
    ledge[:3] = 0
    under[:3] = 0

    d_top = yy - ytop[None, :]
    face = (d_top > -0.5)
    rgb = np.empty((hh, CW, 3), np.float32)
    rgb[:] = LATE['lime_shade']
    tone = periodic_noise(hh, CW, rng, 90, 60)
    rgb = mixa(rgb, hexrgb('#6c7488'), smooth(tone / 1.5 + 0.5)[..., None] * 0.5)      # bluer greys
    rgb = mixa(rgb, hexrgb('#9a8f80'), smooth(-tone / 1.5 - 0.1)[..., None] * 0.45)    # ochre stains
    amb = np.clip(0.42 + 0.7 * prom + 0.35 * ledge - 0.5 * under + 0.05 * fine + 0.12 * block, 0, 1)
    rgb = mixa(rgb, LATE['lime'], (amb * 0.52)[..., None])
    rgb = mixa(rgb, LATE['lime_deep'], np.clip(occ * 1.6 + 0.5 * under, 0, 0.88)[..., None])
    # dark water streaks hanging below the ledges, lichen
    streak = smooth((periodic_noise(hh, CW, rng, 2.6, 55) - 0.45) / 0.8) * (0.35 + 0.65 * smooth((n + 0.3) / 1.2))
    rgb = mixa(rgb, hexrgb('#3c3f47'), (streak * 0.55)[..., None])
    lichen = smooth((periodic_noise(hh, CW, rng, 2.5, 2.0) - 1.0) / 0.6)
    rgb = mixa(rgb, hexrgb('#4a5148'), (lichen * 0.18)[..., None])
    # snow on the ledges, cool in the shade, warm where the sun reaches
    sn = blur(ledge, 0.6) * smooth((periodic_noise(hh, CW, rng, 18, 3) + 0.4) / 0.6)
    snowc = mixa(np.broadcast_to(np.array(DAWN['snow_shade'], np.float32), (hh, CW, 3)).copy(), DAWN['snow'], 0.5)
    snowc = mixa(snowc, DAWN['snow_lit'], np.clip(rim * 1.5, 0, 1)[..., None])
    rgb = mixa(rgb, snowc, np.clip(sn * 1.4, 0, 0.9)[..., None])
    # the sun's rim on the right-facing sides and along the skyline
    rgb = mixa(rgb, LATE['lime_warm'], np.clip(rim * 0.8, 0, 0.5)[..., None])
    sky_rim = np.exp(-np.clip(d_top, 0, None) / 3.5) * 0.8
    rgb = mixa(rgb, LATE['lime_warm'], sky_rim[..., None])
    # the bench: scrub and snow
    scrub = mixa(np.broadcast_to(np.array(DAWN['grass_dark'], np.float32), (hh, CW, 3)).copy(), DAWN['needle'],
                 smooth(periodic_noise(hh, CW, rng, 3, 2) + 0.5)[..., None] * 0.7)
    scrub = mixa(scrub, DAWN['snow_shade'], smooth((periodic_noise(hh, CW, rng, 8, 2) - 0.1) / 0.5)[..., None] * 0.7)
    scrub = mixa(scrub, LATE['lime_shade'], 0.4)
    rgb = mixa(rgb, scrub, np.clip(bench * 0.8 * smooth((periodic_noise(hh, CW, rng, 14, 4) + 0.9) / 0.8), 0, 0.75)[..., None])
    jd = np.minimum(u, 1 - u) * (bounds[ci + 1] - bounds[ci])           # px to the nearest joint
    rust = np.exp(-jd / 5) * smooth((periodic_noise(hh, CW, rng, 6, 30) - 0.2) / 0.8)
    rgb = mixa(rgb, LATE['rust'], (rust * 0.45)[..., None])
    # between the cliffs a steep slope of soil and scree with snow, broken by rock ledges
    xa = xs[None, :]
    xj = xa + 22 * periodic_noise(hh, 8, rng, 4, 14)[:, :1] + 6 * periodic_noise(hh, CW, rng, 3, 3)
    cl = (smooth((xj - 540) / -50 + 0.5) + smooth((xj - 790) / 50) * (1 - smooth((xj - 1330) / 110))).clip(0, 1)
    outcrop = smooth((block - 0.7) / 0.15) * smooth((bed - 2) / 3) + smooth((n - 1.1) / 0.4)
    rock = np.clip(cl + outcrop * (1 - cl), 0, 1)
    soil = np.empty_like(rgb)
    soil[:] = hexrgb('#5f5649')
    soil = mixa(soil, hexrgb('#7d7062'), smooth(periodic_noise(hh, CW, rng, 1.5, 9) * 0.5 + 0.5)[..., None] * 0.7)
    dn = periodic_noise(hh, CW, rng, 2.5, 16) + 0.4 * periodic_noise(hh, CW, rng, 12, 5)
    soil = mixa(soil, hexrgb('#98a1b4'), smooth((dn + 0.1) / 0.9)[..., None] * 0.75)
    soil = mixa(soil, hexrgb('#cfd5df'), smooth((dn - 1.0) / 0.6)[..., None] * 0.5)
    soil = mixa(soil, LATE['lime_deep'], 0.25)
    rgb = mixa(soil, rgb, rock[..., None])
    # the foot of the face is darker
    rgb = mixa(rgb, LATE['lime_deep'], (smooth((yy - ybase[None, :] + 70) / 110) * 0.45)[..., None])

    # the hill: dark, hazy forest, brighter towards its sunlit crest
    hd = yy - hill[None, :]
    forest = np.empty((hh, CW, 3), np.float32)
    forest[:] = mix(mix(LATE['lime_deep'], DAWN['needle'], 0.5), LATE['sky_mid'], 0.38)
    forest = mixa(forest, LATE['sky_mid'], np.clip(0.2 + 0.08 * periodic_noise(hh, CW, rng, 5, 4) + 0.12 * periodic_noise(hh, CW, rng, 40, 20), 0, 1)[..., None])
    forest = mixa(forest, LATE['sky_low'], (np.exp(-np.clip(hd, 0, None) / 10) * 0.35)[..., None])
    forest = mixa(forest, LATE['sun_glow'], (np.exp(-np.clip(hd, 0, None) / 2.2) * 0.55)[..., None])
    rgb = np.where(face[..., None], rgb, forest)

    # talus: a scree apron at the foot down to the far bank
    talus_top = ybase - 6 - 16 * np.abs(np.sin(xs / 230 + 0.7))
    tal = smooth((yy - talus_top[None, :]) / 10)
    sc = np.empty_like(rgb)
    sc[:] = LATE['scree']
    sc = mixa(sc, LATE['lime_deep'], np.clip(0.5 + 0.5 * periodic_noise(hh, CW, rng, 3, 1.6), 0, 1)[..., None] * 0.6)
    sc = mixa(sc, DAWN['snow_shade'], smooth((periodic_noise(hh, CW, rng, 16, 3) - 0.3) / 0.5)[..., None] * 0.7)
    rgb = mixa(rgb, sc, tal[..., None])

    alpha = (np.clip(yy - hill[None, :] + 0.5, 0, 1) * (yy < ybase[None, :] + 34)).astype(np.float32)
    alpha = np.maximum(alpha, ((yy >= talus_top[None, :]) & (yy < FAR_BAR + 6)).astype(np.float32))
    s = rgba_surface(np.clip(rgb, 0, 1), alpha, full_h=CH, y0=sy(y0))

    ctx = cairo.Context(s)
    dark, lit = mix(DAWN['needle'], LATE['lime_deep'], 0.25), mix(DAWN['grass'], LATE['sun_glow'], 0.4)
    bare_d, bare_l = mix(DAWN['grass_dark'], LATE['lime_deep'], 0.4), mix(DAWN['grass_lit'], LATE['sun_glow'], 0.3)
    sun_gap = (1520, 1800)
    # trees on the cliff top, in clumps, few and low over the gap where the sun is
    items = []
    x = -OX
    while x < W + OX:
        x += rnd.expovariate(1 / 26)
        right = x > 1250
        if right and rnd.random() < 0.55:
            continue
        if sun_gap[0] < x < sun_gap[1] and rnd.random() < 0.85:
            continue
        for _ in range(rnd.choice((1, 1, 2, 3))):
            xx = x + rnd.gauss(0, 10)
            kind = rnd.choices(('pine', 'spruce', 'birch', 'larch'), (0.66, 0.2, 0.12, 0.02))[0]
            hgt = rnd.uniform(28, 62) * (0.7 if right else 1.0)
            items.append((top(xx) + rnd.uniform(3, 12), xx, hgt, kind, rnd.randrange(12)))
    # trees on the slopes between the cliff sections: spruce in the gully, pines higher up
    for xi in range(0, CW, 3):
        x = float(xs[xi])
        if not (575 < x < 780 or x > 1350):
            continue
        if rnd.random() < (0.75 if x < 800 else 0.16):
            yt = rnd.uniform(top(x) + 15, ybase[xi] - 10)
            kind = rnd.choices(('spruce', 'pine', 'birch'), (0.5, 0.38, 0.12))[0]
            items.append((yt, x, rnd.uniform(18, 40) * (0.75 if x > 1350 else 1.0), kind, rnd.randrange(12)))
    # pines along the bench
    for xi in range(0, CW, 4):
        if has[xi] > 0.5 and rnd.random() < 0.09:
            xx = xs[xi]
            items.append((tier[xi] + rnd.uniform(4, bw[xi] - 2), xx, rnd.uniform(22, 44),
                          rnd.choices(('pine', 'spruce', 'birch'), (0.6, 0.25, 0.15))[0], rnd.randrange(12)))
    for by, x, hgt, kind, k in sorted(items):
        draw_tree(ctx, sp, kind, k, sx(x), sy(by), hgt)
    # bushes on the bench and in the gullies' ledges, the odd pine leaning out of a crack
    for xi in range(0, CW, 3):
        if has[xi] > 0.4 and rnd.random() < 0.12:
            shrub(ctx, sx(xs[xi]), sy(tier[xi] + rnd.uniform(3, bw[xi])), rnd.uniform(3, 7), rnd,
                  dark if rnd.random() < 0.5 else bare_d, lit if rnd.random() < 0.5 else bare_l, bare=rnd.random() < 0.45)
    for _ in range(40):
        x = rnd.uniform(-OX, 1300)
        yt = rnd.uniform(top(x) + 30, FAR_BAR - 60)
        for j in range(rnd.randint(1, 4)):
            b = rnd.random() < 0.5
            shrub(ctx, sx(x + j * rnd.uniform(6, 12)), sy(yt + j * 0.5), rnd.uniform(2.5, 5.5), rnd,
                  bare_d if b else dark, bare_l if b else lit, bare=b)
        if rnd.random() < 0.3:
            draw_tree(ctx, sp, 'pine', rnd.randrange(12), sx(x + 8), sy(yt + 2), rnd.uniform(18, 34))
    talus = []
    for _ in range(140):                                       # bushes on the scree
        x = rnd.uniform(-OX, W + OX)
        talus.append((FAR_BAR - rnd.uniform(0, 22), x))
    for yb, x in sorted(talus):
        b = rnd.random() < 0.55
        shrub(ctx, sx(x), sy(yb), rnd.uniform(3.5, 9), rnd, bare_d if b else dark, bare_l if b else lit, bare=b)
    # a cave mouth at the foot of the left cliff, the kind people sheltered in when it was cold
    cx_, cy_ = sx(250.0), sy(float(ybase[int(250 + OX)]) - 2)
    pts = [(-22, 0), (-24, -9), (-19, -17), (-15, -26), (-8, -29), (-3, -35), (4, -33), (9, -27),
           (15, -24), (18, -14), (21, -6), (20, 0)]
    ctx.save()
    ctx.translate(cx_, cy_)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    g = cairo.LinearGradient(0, -35, 0, 0)
    g.add_color_stop_rgb(0, *hexrgb('#24262d'))
    g.add_color_stop_rgb(1, *hexrgb('#383a41'))
    ctx.set_source(g)
    ctx.fill()
    ctx.move_to(9, -27)                                        # the lit lip on the sun side
    for p in ((15, -24), (18, -14), (21, -6), (20, 0)):
        ctx.line_to(*p)
    ctx.set_source_rgba(*LATE['lime_warm'], 0.45)
    ctx.set_line_width(1.6)
    ctx.stroke()
    ctx.restore()
    for dx in (-26, -14, 18, 27):
        shrub(ctx, cx_ + dx, cy_ + 3, rnd.uniform(4, 7), rnd, bare_d, bare_l, bare=True)
    fog_over(ctx, mix(LATE['sky_mid'], LATE['sky_low'], 0.5), 0.1)
    return s, top


# ============================================================ far ridges

def build_ridges():
    s = canvas()
    ctx = cairo.Context(s)
    m = mountains(CW, seed=12, base=560, amp=44, haze=0.62, snowline=0.7)
    ctx.set_source_surface(m, 0, OY)
    ctx.paint()
    m2 = mountains(CW, seed=13, base=590, amp=26, haze=0.45, snowline=0.4)
    ctx.set_source_surface(m2, 0, OY)
    ctx.paint()
    fog_over(ctx, LATE['sky_low'], 0.25)
    return s


# ============================================================ the river

def broken_edge(rnd, rng, base, jitter, bays, bay_depth):
    """A piecewise-straight ice edge over the canvas columns: base + slow drift + jittered
    vertices, with some bays (positive = towards larger y)."""
    vx, vy = [0.0], [0.0]
    while vx[-1] < CW:
        vx.append(vx[-1] + rnd.uniform(18, 70))
        vy.append(rnd.uniform(-jitter, jitter))
    for _ in range(bays):
        c, w, dpt = rnd.uniform(0, CW), rnd.uniform(30, 110), rnd.uniform(*bay_depth)
        for i, x in enumerate(vx):
            if abs(x - c) < w:
                vy[i] += dpt * (1 - (abs(x - c) / w) ** 2) * rnd.uniform(0.6, 1.0)
    edge = np.interp(np.arange(CW, dtype=np.float32), vx, vy).astype(np.float32)
    return base + 2.5 * periodic_noise(1, CW, rng, 90, 1)[0] + edge


def gravel_rgb(rng, yy, w, snow=0.5, seed_tone=0.0):
    """Gravel and sand of the river bed, flecked with cobbles, with patchy thin snow."""
    hh = yy.shape[0]
    rgb = np.empty((hh, w, 3), np.float32)
    rgb[:] = mix(LATE['gravel'], hexrgb('#a39e94'), 0.4 + seed_tone)
    rgb = mixa(rgb, LATE['gravel_dark'], np.clip(0.35 + 0.4 * periodic_noise(hh, w, rng, 2.2, 1.2), 0, 1)[..., None] * 0.6)
    rgb = mixa(rgb, LATE['gravel_lit'], np.clip(periodic_noise(hh, w, rng, 1.2, 0.8) - 0.8, 0, 1)[..., None] * 0.7)
    sn = smooth((periodic_noise(hh, w, rng, 34, 3) - 0.6 + snow) / 0.5)
    snowc = mixa(np.broadcast_to(np.array(DAWN['snow'], np.float32), (hh, w, 3)).copy(), DAWN['snow_shade'],
                 np.clip(0.35 + 0.3 * periodic_noise(hh, w, rng, 6, 1.5), 0, 1)[..., None])
    return mixa(rgb, snowc, (sn * 0.9)[..., None])


def cobbles(ctx, rnd, y0, y1, n, size, x0=0, x1=None, jag=None):
    """Rounded cobbles strewn between rows y0..y1 (screen y), sized by perspective."""
    x1 = CW if x1 is None else x1
    for _ in range(n):
        x = rnd.uniform(x0, x1)
        y = rnd.uniform(y0, y1)
        if jag is not None and y < jag[int(x) % CW]:
            continue
        r = size * (y - YH) / (BRINK - YH) * rnd.uniform(0.5, 1.4)
        col = rnd.choice((LATE['gravel'], LATE['gravel_lit'], LATE['gravel_dark'], LATE['rust'],
                          mix(LATE['gravel'], LATE['lime'], 0.6), hexrgb('#7a746c')))
        ctx.save()
        ctx.translate(x, sy(y))
        ctx.scale(r * 1.3, r * 0.72)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.restore()
        g = cairo.LinearGradient(x - r, 0, x + r, 0)
        g.add_color_stop_rgb(0, *mix(col, (0.15, 0.15, 0.2), 0.45))
        g.add_color_stop_rgb(1, *mix(col, LATE['lime_warm'], 0.25))
        ctx.set_source(g)
        ctx.fill()


def build_river(cliff, seed=7):
    """The winter river bed between the cliff's talus and our gravel bank: a far gravel bar,
    the main channel (a dark ribbon mirroring the cliff, ice along both edges, a riffle),
    a mid bar, and a side thread mostly frozen over. Returns a dict of the static image,
    the warm path under the sun (a layer of its own) and what the shimmer needs."""
    from icemap import blur
    rng = np.random.default_rng(seed)
    rnd = random.Random(seed)
    y0, y1 = FAR_BAR - 6, NEAR_WATER + 8
    hh = y1 - y0
    yy = (np.arange(y0, y1, dtype=np.float32) + 0.5)[:, None]
    xs = np.arange(CW, dtype=np.float32)[None, :]
    xsc = xs - OX                                                         # screen x

    # ---- gravel everywhere first
    bar_top = FAR_BAR - 2 + 3 * periodic_noise(1, CW, rng, 40, 1)[0][None, :]
    rgb = gravel_rgb(rng, yy, CW, snow=0.55)
    alpha = np.clip(yy - bar_top + 0.5, 0, 1)
    # the bed is wet and darker along the channels
    # ---- the main channel
    far_edge = broken_edge(rnd, rng, WATER_Y + 3.0, 1.0, 8, (1, 2.5))[None, :]
    near_edge = broken_edge(rnd, rng, CHANNEL_NEAR - 9.0, 1.6, 14, (2, 6))[None, :]
    bank_far = WATER_Y + 2 * periodic_noise(1, CW, rng, 60, 1)[0][None, :]
    bank_near = CHANNEL_NEAR + 2.5 * periodic_noise(1, CW, rng, 80, 1)[0][None, :]
    chan = smooth((yy - bank_far) / 1.0) * smooth((bank_near - yy) / 1.0)
    u = np.clip((yy - WATER_Y) / (CHANNEL_NEAR - WATER_Y), 0, 1)
    # reflection: the bar's own rows, then the cliff above them
    cliff.flush()
    ca = np.frombuffer(cliff.get_data(), np.uint8).reshape(CH, cliff.get_stride() // 4, 4)[:, :CW]
    srow = (WATER_Y - 1 - (yy - WATER_Y) * 1.9).astype(int)[:, 0]
    wob = (2.5 * periodic_noise(hh, CW, rng, 30, 1.2)).astype(int)
    cols = np.clip(xs.astype(int) + wob, 0, CW - 1)
    px = ca[np.clip(sy(srow), 0, CH - 1)[:, None], cols].astype(np.float32) / 255
    ra = px[..., 3]
    refl = px[..., [2, 1, 0]] / np.maximum(ra, 1e-3)[..., None]
    bar_rows = np.clip(srow - y0, 0, hh - 1)
    from_bar = ((srow >= FAR_BAR) & (srow < WATER_Y))[:, None]
    refl = np.where(from_bar[..., None], rgb[bar_rows[:, None], cols], refl)
    ra = np.where(from_bar, 1.0, ra)
    for c in range(3):
        refl[..., c] = blur(refl[..., c], 1.0)
    water = np.empty((hh, CW, 3), np.float32)
    water[:] = mix(LATE['sky_low'], LATE['water'], 0.5)
    water = mixa(water, hexrgb('#3f4d66'), smooth(u * 1.1)[..., None])
    refl = refl * 0.72 + np.array(hexrgb('#2e3b4c'), np.float32) * 0.28
    water = mixa(water, refl, (ra * 0.92)[..., None])
    water = water * (1 + 0.05 * periodic_noise(hh, CW, rng, 50, 2.0))[..., None]
    wl = smooth((periodic_noise(hh, CW, rng, 140, 0.6) - 1.0) / 0.6) * (0.4 + 0.6 * u)
    water = mixa(water, mix(LATE['sky_mid'], LATE['sky_low'], 0.4), (wl * 0.3)[..., None])
    # a riffle: broken white water where the channel runs fast over a bar
    riffle = (smooth((xsc - 1060) / 120) * (1 - smooth((xsc - 1420) / 140))) * smooth(1 - np.abs(u - 0.45) / 0.4)
    rif = riffle * smooth((periodic_noise(hh, CW, rng, 9, 0.7) - 0.3) / 0.7)
    water = mixa(water, mix(LATE['ice'], LATE['sky_low'], 0.3), (rif * 0.75)[..., None])
    # wet, dark gravel along the banks
    wet = np.exp(-np.abs(yy - bank_far) / 3) + np.exp(-np.abs(yy - bank_near) / 3)
    rgb = mixa(rgb, LATE['mud'], (np.clip(wet, 0, 1) * 0.45)[..., None])
    rgb = mixa(rgb, water, chan[..., None])

    # ---- the side thread, frozen over but for a few dark holes
    tm = (smooth((xsc + 100) / 200) * (1 - smooth((xsc - 760) / 160)) + smooth((xsc - 1250) / 160)) \
        * (0.7 + 0.3 * smooth(periodic_noise(1, CW, rng, 40, 1)[0][None, :] + 0.5))
    tc = (THREAD[0] + THREAD[1]) / 2 + 2.5 * periodic_noise(1, CW, rng, 120, 1)[0][None, :]
    thw = (THREAD[1] - THREAD[0]) / 2 * np.clip(tm, 0, 1)
    thread = smooth((thw - np.abs(yy - tc)) / 1.2)
    tice = np.empty((hh, CW, 3), np.float32)
    tice[:] = mix(LATE['ice'], LATE['ice_shade'], 0.45)
    tice = mixa(tice, DAWN['snow'], smooth((periodic_noise(hh, CW, rng, 16, 2) - 0.1) / 0.6)[..., None] * 0.7)
    holes = smooth((periodic_noise(1, CW, rng, 25, 1)[0][None, :] - 1.2) / 0.3) * smooth((thw - np.abs(yy - tc) - 2.5) / 1.5)
    tice = mixa(tice, hexrgb('#34425a'), holes[..., None])
    rgb = mixa(rgb, LATE['mud'], (np.exp(-np.abs(np.abs(yy - tc) - thw) / 1.5) * (tm > 0.05) * 0.5)[..., None])
    rgb = mixa(rgb, tice, thread[..., None])

    # ---- border ice on the main channel
    ice_far = smooth((far_edge - yy) / 0.8) * chan
    ice_near = smooth((yy - near_edge) / 0.8) * chan
    icecol = np.empty((hh, CW, 3), np.float32)
    icecol[:] = mix(LATE['ice'], LATE['ice_shade'], 0.35)
    icecol = mixa(icecol, LATE['ice_shade'], np.clip(0.3 + 0.35 * periodic_noise(hh, CW, rng, 30, 2), 0, 1)[..., None])
    icecol = mixa(icecol, DAWN['snow'], smooth((periodic_noise(hh, CW, rng, 24, 2.5) - 0.2) / 0.6)[..., None] * 0.7)
    rgb = mixa(rgb, LATE['ice_edge'], (np.exp(-np.abs(yy - near_edge + 1.2) / 1.0) * 0.75 * chan)[..., None])
    ice = np.maximum(ice_far, ice_near)
    rgb = mixa(rgb, icecol, ice[..., None])
    rgb = mixa(rgb, mix(LATE['ice'], LATE['sun'], 0.5), (np.exp(-np.abs(yy - near_edge - 0.8) / 0.7) * 0.6 * chan)[..., None])
    s = rgba_surface(np.clip(rgb, 0, 1), alpha.astype(np.float32), full_h=CH, y0=sy(y0))

    ctx = cairo.Context(s)
    # cobbles on the bars, not in the water
    cobbles(ctx, rnd, FAR_BAR + 1, WATER_Y - 2, int(CW * 0.5), 2.2, jag=bar_top[0])
    cobbles(ctx, rnd, CHANNEL_NEAR + 3, THREAD[0] - 2, int(CW * 0.5), 3.4)
    cobbles(ctx, rnd, THREAD[1] + 1, NEAR_WATER + 6, int(CW * 0.2), 3.8)
    # a few floes loose along the near ice
    for _ in range(26):
        x = rnd.uniform(0, CW)
        e = float(near_edge[0, int(x)])
        y = e - rnd.uniform(2, 14)
        if riffle[0, int(x)] > 0.2:
            continue
        a = rnd.uniform(4, 14)
        b = a * rnd.uniform(0.15, 0.22)
        pts = []
        for i in range(7):
            th = 2 * math.pi * i / 7 + rnd.uniform(-0.3, 0.3)
            rr = rnd.uniform(0.7, 1.0)
            pts.append((x + a * rr * math.cos(th), sy(y) + b * rr * math.sin(th)))
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        path = ctx.copy_path()
        ctx.save()
        ctx.translate(0, 1.2)
        ctx.append_path(path)
        ctx.restore()
        ctx.set_source_rgba(*LATE['ice_edge'], 0.55)
        ctx.fill()
        ctx.append_path(path)
        ctx.set_source_rgb(*mix(LATE['ice'], LATE['ice_shade'], rnd.uniform(0.3, 0.6)))
        ctx.fill()
    # driftwood and bare willow on the bars
    rw = random.Random(seed + 1)
    for x, y, ln, a in ((260, 706, 70, -0.06), (1180, 714, 95, 0.05), (1820, 622, 50, 0.1), (-120, 625, 40, -0.1)):
        driftwood(ctx, sx(x), sy(y), ln, a, 5 * (y - YH) / 200, rw)
    bare_d, bare_l = mix(DAWN['grass_dark'], LATE['lime_deep'], 0.4), mix(DAWN['grass_lit'], LATE['sun_glow'], 0.3)
    for _ in range(30):
        x = rnd.uniform(-OX, W + OX)
        y = rnd.choice((rnd.uniform(FAR_BAR + 4, WATER_Y - 4), rnd.uniform(CHANNEL_NEAR + 6, THREAD[0] - 2)))
        shrub(ctx, sx(x), sy(y), rnd.uniform(3, 8) * (y - YH) / 150, rnd, bare_d, bare_l, bare=True)

    # the warm path under the sun: a layer of its own, to fade as the sun goes down
    gx = np.exp(-((xsc - SUN0[0]) / (50 + 90 * u)) ** 2)
    path = gx * (0.55 + 0.45 * smooth((periodic_noise(hh, CW, rng, 25, 0.8) + 0.4) / 0.9)) * (1 - 0.3 * u)
    path = path * chan * (1 - ice) * (1 - 0.6 * ra)
    pcol = np.empty((hh, CW, 3), np.float32)
    pcol[:] = LATE['sky_warm']
    pcol = mixa(pcol, LATE['sun'], (gx * (1 - u) * 0.6)[..., None])
    glow = rgba_surface(pcol, np.clip(path * 0.8, 0, 1).astype(np.float32), full_h=CH, y0=sy(y0))
    open_ = (chan * (1 - ice)).astype(np.float32)
    return dict(surf=s, glow=glow, y0=y0, y1=y1, open=open_, riffle=riffle.astype(np.float32),
                glint=periodic_noise(hh, 1024, rng, 22, 0.8).astype(np.float32),
                foam=periodic_noise(hh, 1024, rng, 5, 0.6).astype(np.float32))


def river_shimmer(R, t, sun_x, warm=1.0, current=26.0):
    """Moving glints, and foam on the riffle, as an ARGB surface (canvas width, river rows)."""
    hh = R['y1'] - R['y0']
    xs = (np.arange(CW) + current * t) % R['glint'].shape[1]
    n = R['glint'][:, xs.astype(int)]
    xf = (np.arange(CW) + 3.2 * current * t) % R['foam'].shape[1]
    f = R['foam'][:, xf.astype(int)]
    near_sun = np.exp(-((np.arange(CW) - sx(sun_x)) / 160) ** 2)[None, :]
    a = smooth((n - 1.3) / 0.45) * R['open'] * (0.12 + 0.88 * near_sun) * 0.75 * warm
    foam = smooth((f - 0.7) / 0.5) * R['riffle'] * R['open'] * 0.8
    col = mixa(np.broadcast_to(np.array(LATE['water_lit'], np.float32), (hh, CW, 3)).copy(), LATE['sun'],
               near_sun[..., None])
    col = mixa(col, LATE['ice'], (foam / np.maximum(a + foam, 1e-3))[..., None])
    return rgba_surface(col, np.clip(a + foam, 0, 1).astype(np.float32))


# ============================================================ the gravel bank

def driftwood(ctx, x, y, ln, a, th, rnd):
    """A bleached log lying on the gravel: tapered, rounded ends, lit from above, a few bark
    cracks, a broken branch stub and a soft shadow under it (canvas coordinates)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    sh = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    sh.add_color_stop_rgba(0, 0.12, 0.11, 0.12, 0.35)
    sh.add_color_stop_rgba(1, 0.12, 0.11, 0.12, 0)
    ctx.save()
    ctx.translate(0, th * 0.55)
    ctx.scale(ln * 0.58, th * 0.9)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.set_source(sh)
    ctx.fill()
    ctx.restore()
    r0, r1 = th / 2, th * 0.36                             # thicker at the root end
    ctx.move_to(-ln / 2, -r0)
    ctx.curve_to(-ln / 6, -r0 * 1.04, ln / 6, -r1 * 1.1, ln / 2, -r1)
    ctx.curve_to(ln / 2 + r1 * 0.8, -r1 * 0.5, ln / 2 + r1 * 0.8, r1 * 0.5, ln / 2, r1)
    ctx.curve_to(ln / 6, r1 * 1.1, -ln / 6, r0 * 1.04, -ln / 2, r0)
    ctx.curve_to(-ln / 2 - r0 * 0.9, r0 * 0.5, -ln / 2 - r0 * 0.9, -r0 * 0.5, -ln / 2, -r0)
    ctx.close_path()
    g = cairo.LinearGradient(0, -r0, 0, r0)
    g.add_color_stop_rgb(0, *mix(LATE['gravel_lit'], (0.95, 0.9, 0.82), 0.35))
    g.add_color_stop_rgb(0.45, *mix(LATE['gravel_lit'], DAWN['grass_dark'], 0.35))
    g.add_color_stop_rgb(1, *mix(LATE['gravel_lit'], DAWN['grass_dark'], 0.75))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgba(0.16, 0.13, 0.12, 0.55)
    ctx.set_line_width(max(0.6, th * 0.08))
    ctx.stroke()
    ctx.set_line_width(max(0.5, th * 0.06))
    for _ in range(max(2, int(ln / 30))):                   # cracks along the grain
        u = rnd.uniform(-0.42, 0.38) * ln
        v = rnd.uniform(-0.25, 0.2) * th
        ctx.move_to(u, v)
        ctx.line_to(u + rnd.uniform(0.12, 0.25) * ln, v + rnd.uniform(-0.06, 0.06) * th)
        ctx.set_source_rgba(0.2, 0.16, 0.13, 0.45)
        ctx.stroke()
    u = rnd.uniform(-0.1, 0.25) * ln                       # a broken branch stub
    ctx.move_to(u, -r0 * 0.7)
    ctx.line_to(u + th * 0.5, -r0 * 0.7 - th * 0.75)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(th * 0.28)
    ctx.set_source_rgb(*mix(LATE['gravel_lit'], DAWN['grass_dark'], 0.55))
    ctx.stroke()
    ctx.restore()


def build_gravel(sp, seed=9):
    """Our side of the river bed: the gravel bank below the terrace's brink."""
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    y0, y1 = NEAR_WATER - 6, BRINK + 30
    hh = y1 - y0
    yy = (np.arange(y0, y1, dtype=np.float32) + 0.5)[:, None]
    top = NEAR_WATER - 2 + 3 * periodic_noise(1, CW, rng, 30, 1)[0][None, :]
    alpha = np.clip(yy - top + 0.5, 0, 1)
    rgb = gravel_rgb(rng, yy, CW, snow=0.45, seed_tone=-0.1)
    s = rgba_surface(np.clip(rgb, 0, 1), alpha.astype(np.float32), full_h=CH, y0=sy(y0))
    ctx = cairo.Context(s)
    cobbles(ctx, rnd, NEAR_WATER + 2, BRINK + 24, int(CW * 0.6), 4.6)
    rw = random.Random(seed + 1)
    for x, y, ln, a in ((380, 772, 120, -0.08), (1310, 786, 160, 0.05), (2050, 768, 90, 0.1)):
        driftwood(ctx, sx(x), sy(y), ln, a, 11.0, rw)
    return s


# ============================================================ the terrace

def brink_line(rng_seed=5):
    rnd = random.Random(rng_seed)
    r = ridge(rnd, BRINK, 5, (260, 90, 33))
    return r


def ground_uv(x, y, f=900.0):
    """Ground-plane coordinates (across, depth) of screen points on the terrace's plane."""
    z = 1000.0 / np.maximum(y - YH, 1.0)
    return (x - 960.0) * z / f, z


def ground_noise(rng, gx, gz, sx_, sz_, texels=100.0, size=(512, 2048)):
    """Smooth noise laid on the ground (sigma in texels; `texels` per ground unit),
    sampled at ground coordinates."""
    from scipy.ndimage import map_coordinates
    tex = periodic_noise(size[0], size[1], rng, sx_, sz_).astype(np.float32)
    gx, gz = np.broadcast_arrays(gx, gz)
    return map_coordinates(tex, [gz * texels, gx * texels + size[1] / 2], order=1, mode='grid-wrap').astype(np.float32)


def build_terrace(sp, seed=21, keep_clear=()):
    """The terrace from its brink down past the bottom of the frame: thin snow over dry
    grass, more grass showing nearer; tufts and wormwood along the brink; stones."""
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    brink = brink_line()
    y0 = BRINK - 30
    hh = CH - sy(y0)
    yy = (np.arange(y0, y0 + hh, dtype=np.float32) + 0.5)[:, None]
    xs = np.arange(CW, dtype=np.float32) - OX
    by = np.array([brink(x) for x in xs], np.float32)[None, :]
    alpha = np.clip(yy - by + 0.5, 0, 1)
    depth = np.clip((yy - BRINK) / 420, 0, 1.3)                       # 0 at the brink, ~1 at the bottom
    # patches laid out on the ground and seen in perspective: far ones small and flattened
    gx, gz = ground_uv(xs[None, :] + 0 * yy, yy)
    t1 = ground_noise(rng, gx, gz, 13, 13)
    t2 = ground_noise(rng, gx, gz, 4.5, 4.5)
    t3 = ground_noise(rng, gx, gz, 1.6, 1.6)
    patch = t1 + 0.45 * t2
    bare = smooth((patch + 0.35 + 0.3 * depth) / 0.45)
    rgb = np.empty((hh, CW, 3), np.float32)
    rgb[:] = DAWN['snow']
    rgb = mixa(rgb, DAWN['snow_shade'], np.clip(0.22 + 0.15 * t3 + 0.12 * t2, 0, 1)[..., None])
    rgb = mixa(rgb, DAWN['snow_lit'], (smooth((xs[None, :] - 700) / 1500) * 0.5 * smooth(1 - depth))[..., None])
    tex = np.clip(0.5 + 0.35 * periodic_noise(hh, CW, rng, 1.2, 3.5), 0, 1)
    grass = mixa(np.broadcast_to(np.array(DAWN['grass_dark'], np.float32), (hh, CW, 3)).copy(),
                 DAWN['grass'], tex[..., None])
    grass = mixa(grass, DAWN['grass_lit'], np.clip(0.2 + 0.35 * t2, 0, 1)[..., None] * 0.5)
    grass = mixa(grass, DAWN['sage'], smooth((ground_noise(rng, gx, gz, 30, 30) - 0.3) / 0.7)[..., None] * 0.4)
    # snow lingering in the grass: a soft rim round each patch
    rgb = mixa(rgb, grass, bare[..., None])
    rim = np.exp(-((patch + 0.35 + 0.3 * depth - 0.05) / 0.12) ** 2) * 0.35
    rgb = mixa(rgb, DAWN['snow_shade'], rim[..., None])
    # the lip of the brink, lit by the low sun
    rgb = mixa(rgb, DAWN['snow_lit'], (np.exp(-np.clip(yy - by, 0, None) / 3) * 0.6)[..., None])
    s = rgba_surface(np.clip(rgb, 0, 1), alpha.astype(np.float32), full_h=CH, y0=sy(y0))
    ctx = cairo.Context(s)

    def clear(x, y):
        return any(abs(x - cx) < rx and abs(y - cy) < ry for cx, cy, rx, ry in keep_clear)

    items = []
    for _ in range(int(CW / 5)):                                # along the brink
        x = rnd.uniform(-OX, W + OX)
        y = brink(x) + rnd.uniform(0, 26) ** 1.1
        items.append((y, x))
    for _ in range(int(CW / 9)):                                # scattered over the terrace
        x = rnd.uniform(-OX, W + OX)
        y = rnd.uniform(BRINK + 20, H + OY)
        if clear(x, y):
            continue
        items.append((y, x))
    for y, x in sorted(items):
        kk = 0.55 * (y - YH) / (BRINK - YH)
        if rnd.random() < 0.6:
            spr = sp['tuft'][rnd.randrange(len(sp['tuft']))]
            ctx.save()
            ctx.translate(sx(x), sy(y))
            ctx.scale(kk * 0.55, kk * 0.55)
            ctx.set_source_surface(spr, -spr.get_width() * 0.4, -spr.get_height())
            ctx.paint()
            ctx.restore()
        else:
            spr = sp['sage'][rnd.randrange(len(sp['sage']))]
            ctx.save()
            ctx.translate(sx(x), sy(y))
            ctx.scale(kk * 0.5, kk * 0.5)
            ctx.set_source_surface(spr, -spr.get_width() / 2, -spr.get_height())
            ctx.paint()
            ctx.restore()
    for _ in range(40):                                         # stones, half buried
        x = rnd.uniform(-OX, W + OX)
        y = rnd.uniform(BRINK + 14, H + OY)
        if clear(x, y):
            continue
        r = rnd.uniform(6, 15) * (y - YH) / (BRINK - YH)
        ctx.save()
        ctx.translate(sx(x), sy(y))
        ctx.scale(r, r * 0.6)
        ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.close_path()
        g = cairo.LinearGradient(sx(x) - r, 0, sx(x) + r, 0)
        g.add_color_stop_rgb(0, *mix(DAWN['stone'], (0.1, 0.1, 0.15), 0.4))
        g.add_color_stop_rgb(1, *mix(DAWN['stone'], LATE['lime_warm'], 0.3))
        ctx.set_source(g)
        ctx.fill()
        snow_foot(ctx, sx(x) - r * 0.1, sy(y) - r * 0.35, r * 0.8, r * 0.32)
    return s, brink


def build_fg(sp, seed=33, skip=None):
    """Out-of-focus grass along the bottom, revealed as the camera pulls back. skip: a span
    of x (scene coordinates) kept clear, where it would only smudge the actors."""
    rnd = random.Random(seed)
    s = canvas()
    ctx = cairo.Context(s)
    for _ in range(int(CW / 90)):
        x = rnd.uniform(0, CW)
        spr = sp['tuft'][rnd.randrange(len(sp['tuft']))]
        k = rnd.uniform(0.9, 1.3)
        if skip and skip[0] < x - OX < skip[1]:
            continue
        ctx.save()
        ctx.translate(x, sy(rnd.uniform(1050, 1110)))
        ctx.scale(k, k)
        ctx.set_source_surface(spr, -spr.get_width() * 0.4, -spr.get_height())
        ctx.paint()
        ctx.restore()
    fog_over(ctx, mix(DAWN['grass_dark'], DAWN['snow_deep'], 0.5), 0.35)
    return blur_surface(s, 7)


# ============================================================ the sky

DUSK = {
    'sky_top': hexrgb('#283152'),
    'sky_mid': hexrgb('#655f84'),
    'sky_low': hexrgb('#dc9479'),
    'sky_warm': hexrgb('#ee8a5e'),
    'sun': hexrgb('#ffd6a2'),
    'sun_glow': hexrgb('#ec8457'),
    'cloud': hexrgb('#4b4766'),
    'cloud_lit': hexrgb('#f08f6c'),
}
LATE.update({'cloud': hexrgb('#6f7192'), 'cloud_lit': hexrgb('#f7c79c')})


def lerp_col(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


class Sky:
    """The sky behind the set (no parallax): a gradient, the low sun and its glow, and
    streaks of altocumulus lit from below near the sun. dusk: 0 late afternoon .. 1 dusk."""

    def __init__(self, seed=6, scale=4, y0=96, y1=640):
        rng = np.random.default_rng(seed)
        self.s, self.y0, self.y1 = scale, y0, y1
        gw, gh = W // scale + 2, (y1 - y0) // scale + 2
        n = (periodic_noise(gh, gw, rng, 46, 3.2) + 0.55 * periodic_noise(gh, gw, rng, 14, 1.8)
             + 0.3 * periodic_noise(gh, gw, rng, 4, 1.0))
        n = (n / n.std()).astype(np.float32)
        yy = np.linspace(0, 1, gh, dtype=np.float32)[:, None]               # 0 top .. 1 horizon
        self.xx = (np.arange(gw, dtype=np.float32) * scale)[None, :]
        self.yp = (y0 + np.arange(gh, dtype=np.float32) * scale)[:, None]
        dens = n - 0.55 + 1.1 * (0.45 - yy)
        self.a = (smooth(dens / 0.8) * (1 - smooth((yy - 0.62) / 0.3)) * 0.92).astype(np.float32)
        self.under = np.clip((n - np.roll(n, -2, axis=0)) * 0.7 + 0.25, 0, 1).astype(np.float32)
        self.thin = np.clip(1 - dens / 1.5, 0, 1).astype(np.float32)

    def sun_at(self, dusk):
        return SUN0[0] - 10 * dusk, SUN0[1] + 120 * dusk

    def draw(self, ctx, dusk):
        P = {k: lerp_col(LATE[k], DUSK[k], dusk) for k in DUSK}
        sx_, sy_ = self.sun_at(dusk)
        g = cairo.LinearGradient(0, self.y0, 0, self.y1)
        g.add_color_stop_rgb(0, *P['sky_top'])
        g.add_color_stop_rgb(0.5, *P['sky_mid'])
        g.add_color_stop_rgb(1, *P['sky_low'])
        ctx.set_source(g)
        ctx.paint()
        ctx.save()                                             # the broad warm glow along the horizon
        ctx.translate(sx_, sy_ + 40)
        ctx.scale(1.0, 0.34)
        gg = cairo.RadialGradient(0, 0, 0, 0, 0, 1300)
        gg.add_color_stop_rgba(0, *P['sky_warm'], 0.95)
        gg.add_color_stop_rgba(0.45, *P['sky_warm'], 0.35)
        gg.add_color_stop_rgba(1, *P['sky_warm'], 0)
        ctx.set_source(gg)
        ctx.paint()
        ctx.restore()
        gg = cairo.RadialGradient(sx_, sy_, 0, sx_, sy_, 260)
        gg.add_color_stop_rgba(0, *P['sun'], 0.9)
        gg.add_color_stop_rgba(0.08, *P['sun'], 0.75)
        gg.add_color_stop_rgba(0.3, *P['sun_glow'], 0.35)
        gg.add_color_stop_rgba(1, *P['sun_glow'], 0)
        ctx.set_source(gg)
        ctx.paint()
        ctx.arc(sx_, sy_, 15, 0, 2 * math.pi)                  # the disc
        ctx.set_source_rgb(*mix(P['sun'], (1, 1, 1), 0.4))
        ctx.fill()
        # clouds
        near = np.exp(-(((self.xx - sx_) / 620) ** 2 + ((self.yp - sy_) / 330) ** 2))
        lit = np.clip(self.under * (0.3 + 0.9 * near) + 0.25 * near * self.thin, 0, 1)
        col = mixa(np.broadcast_to(np.array(P['cloud'], np.float32), self.a.shape + (3,)).copy(),
                   P['cloud_lit'], lit[..., None])
        col = mixa(col, P['sun'], (near ** 3 * self.under * 0.6)[..., None])
        a = self.a * (1 - 0.5 * near ** 2)
        surf = rgba_surface(np.clip(col, 0, 1), a.astype(np.float32))
        ctx.save()
        ctx.translate(0, self.y0)
        ctx.scale(self.s, self.s)
        ctx.set_source_surface(surf, 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
        ctx.paint()
        ctx.restore()


# ============================================================ the camera

class Dolly:
    """Pull back by d (in terrace distances): layer at distance D scales by D / (D + d)
    about ANCHOR, which can also rise (screen px at the terrace)."""

    def __init__(self, d=0.0, rise=0.0):
        self.d, self.rise = d, rise

    def scale(self, D):
        return D / (D + self.d)

    def apply(self, ctx, D):
        """Transform so that canvas coordinates of a layer at distance D land on screen."""
        k = self.scale(D)
        ax, ay = ANCHOR
        ctx.translate(ax, ay + self.rise * k / 1.0)
        ctx.scale(k, k)
        ctx.translate(-sx(ax), -sy(ay))

    def to_screen(self, x, y, D):
        k = self.scale(D)
        ax, ay = ANCHOR
        return ax + (x - ax) * k, ay + self.rise * k + (y - ay) * k


def paint(ctx, surf, cam, D, alpha=1.0):
    ctx.save()
    cam.apply(ctx, D)
    ctx.set_source_surface(surf, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD if cam.d > 0 else cairo.FILTER_FAST)
    if alpha >= 1:
        ctx.paint()
    else:
        ctx.paint_with_alpha(alpha)
    ctx.restore()


def build_set(keep_clear=(), fg_skip=None):
    sp = make_sprites()
    S = {'sprites': sp}
    S['ridges'] = build_ridges()
    S['cliff'], S['cliff_top'] = build_cliff(sp)
    S['river'] = build_river(S['cliff'])
    S['gravel'] = build_gravel(sp)
    S['terrace'], S['brink'] = build_terrace(sp, keep_clear=keep_clear)
    S['fg'] = build_fg(sp, skip=fg_skip)
    return S
