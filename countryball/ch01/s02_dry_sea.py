"""Chapter 1, scene 2: the dry sea (35 s).

A. On a ridge above the west coast, five balls seen from behind look out over a plain that
   runs flat to the edge of the sky: dry grass and thin snow, frozen rivers with reed beds
   and small frozen ponds along them, cloud shadows and wind going over the grass, bands of
   wild horses far off and a few deer nearer. Two of them turn to each other;
   the small one bounces where it stands and the one beside it turns to look; one looks
   off at the herd. Caption: 지금의 서해 / 그때는 바다가 아니었다.
B. The camera tilts up and rises into the cloud, and comes out above the ice-age map: the sea
   120 m lower, the Yellow Sea and the East China Sea shelf dry land with rivers running
   across it, Jeju joined to the mainland, the Korea Strait a narrow channel. Today's
   coastline is drawn over it in dots. Caption: 해수면이 지금보다 약 120m 낮았던 때 /
   마지막 빙하기의 절정. The camera glides to the strait (제주, 대마도, 규슈), then down towards
   the middle of the peninsula, into cloud.

    python ch01/s02_dry_sea.py [out.mp4] [--stills 4,12,22,28,33] [--every 3] [--jobs N]
"""

import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import cairocffi as cairo

from cbkit import Ball, draw_ball, lerp, smoothstep
from scenery import FilmLook, hexrgb, periodic_noise, surface, spruce_sprite
from steppe import DAWN, terrain, ridge, make_sprites, draw_tree, mixa, smooth, rgba_surface
from icemap import IceMap, MapCamera, draw_base, trace, blur, PAL as MAP
from captions import draw_text
from runner import run

W, H, FPS, BAR = 1920, 1080, 30, 108
DUR = 35.0
N_FRAMES = round(DUR * FPS)
SEA = -120.0

# ============================================================ part A: the plain from the ridge

HOR = 528                 # horizon on screen while the camera looks level
F = 1500.0                # focal length, px
CAM_H = 160.0             # camera above the plain, m
CLOUD_H = 1500.0          # cloud base above the plain, m
BRINK = 884               # the ridge's edge on screen
TILT = (15.0, 17.6)       # tilt up and rise into the cloud
CUT = 17.6                # into the map
TRUCK = 140               # px the ridge slides left over part A
SUN_BACK = 4.0            # sun low behind the camera: shadows fall this many m away per m of height

SKY = [(0, hexrgb('#ece5e1')), (2.5, hexrgb('#e2cdcb')), (7, hexrgb('#c4c5d3')), (16, hexrgb('#a3b6d1')),
       (35, hexrgb('#7d99c2')), (90, hexrgb('#5675a6'))]           # by elevation, degrees
PLAIN = dict(grass=hexrgb('#b29a6c'), grass_dark=hexrgb('#86734f'), grass_lit=hexrgb('#d6bf8e'),
             sage=hexrgb('#a3a38e'), snow=hexrgb('#eef0f4'), snow_lit=hexrgb('#f8f0e8'),
             ice=hexrgb('#d4e1ea'), ice_dark=hexrgb('#a9bccb'), bank=hexrgb('#6d5b43'),
             reed=hexrgb('#9a8257'),
             haze=hexrgb('#e4e0e0'), shadow=hexrgb('#68748f'))
CLOUD = dict(lit=hexrgb('#fdf6ee'), shade=hexrgb('#b5bccd'), core=hexrgb('#939db4'))
HORSE = hexrgb('#4b3b2d')
DEER = hexrgb('#6a5544')
CLOUD_TEX = 1024          # cloud texture size, texels
CLOUD_M = 14.0            # metres per texel

CAPTION_A = (8.4, 14.6)
CAPTION_B = (20.2, 27.2)

# ============================================================ part B: the map

# (time, lon, lat, scale): the camera's moves; each eases in and out
MAP_KEYS = [(CUT, 126.2, 35.6, 0.58), (23.8, 126.0, 35.3, 0.63), (25.2, 126.2, 35.2, 0.66),
            (28.8, 128.45, 34.3, 1.30), (30.2, 128.45, 34.45, 1.32), (35.0, 128.2, 36.3, 1.9)]
REVEAL = (20.8, 24.4)     # today's coastline spreads out from the middle of the Yellow Sea
REVEAL_FROM = (124.2, 35.2)
LABELS = [('제주', 126.0, 33.38, 'right'), ('대마도', 129.5, 34.47, 'left'), ('규슈', 130.75, 32.85, 'center')]
LABEL_T = (26.8, 31.4)
CLOUD_LAYERS = [dict(seed=11, alt=0.07, wind=(5.0, 1.5), extra=0.0), dict(seed=12, alt=0.15, wind=(8.0, 2.5), extra=0.5)]

A = {}


# ============================================================ helpers

def ease(t, a, b):
    return smoothstep((t - a) / (b - a))


def sinoise(X, Z, scale, seed, n=7, fx=None, fz=None):
    """Smooth noise in ground metres from a few sine waves at random angles. fx and fz
    (metres per screen pixel) damp waves too fine for a pixel, so far ground does not
    shimmer. Returns (value ~ unit std, the share of its variance kept)."""
    rng = np.random.default_rng(seed)
    out = np.zeros(np.broadcast(X, Z).shape, np.float32)
    kept = np.zeros_like(out)
    for _ in range(n):
        a = rng.uniform(0, np.pi)
        k = 2 * np.pi / (scale * rng.uniform(0.6, 1.6))
        cx, cz = k * math.cos(a), k * math.sin(a)
        damp = 1.0
        if fx is not None:
            damp = np.exp(-0.5 * ((cx * fx) ** 2 + (cz * fz) ** 2) / 1.2)
        out += damp * np.sin(cx * X + cz * Z + rng.uniform(0, 6.3))
        kept += damp ** 2
    return out / math.sqrt(n / 2), np.sqrt(kept / n)


def soft_mask(v, kept, thr, width, share):
    """A threshold that keeps its average where the detail has been damped away."""
    r = np.maximum(kept, 1e-3)
    return (1 - kept) * share + kept * smooth((v / r - thr) / width)


def bilinear(tex, u, v):
    n0, n1 = tex.shape
    u0 = np.floor(u)
    v0 = np.floor(v)
    fu = (u - u0).astype(np.float32)
    fv = (v - v0).astype(np.float32)
    i0 = v0.astype(np.int64) % n0
    j0 = u0.astype(np.int64) % n1
    i1 = (i0 + 1) % n0
    j1 = (j0 + 1) % n1
    a = tex[i0, j0] + (tex[i0, j1] - tex[i0, j0]) * fu
    b = tex[i1, j0] + (tex[i1, j1] - tex[i1, j0]) * fu
    return a + (b - a) * fv


def to_surface(rgb):
    h, w = rgb.shape[:2]
    return rgba_surface(np.clip(rgb, 0, 1), np.ones((h, w), np.float32))


# ============================================================ building part A

def build_plain():
    """The plain below the horizon with the camera level: an RGB image, rendered at twice
    the resolution and averaged down. Also keeps ground (X, Z) per pixel for the moving
    shadows and the wind on the grass."""
    ss = 2
    rows = (H - HOR) * ss
    ys = HOR + (np.arange(rows, dtype=np.float32) + 0.5) / ss
    xs = (np.arange(W * ss, dtype=np.float32) + 0.5) / ss
    Z = (F * CAM_H / (ys - HOR))[:, None]
    X = (xs[None, :] - W / 2) * Z / F
    fx = Z / F / ss + 0 * X
    fz = (Z ** 2 / (F * CAM_H) / ss) + 0 * X

    tone, _ = sinoise(X, Z, 900, 1, fx=fx, fz=fz)
    t2, _ = sinoise(X, Z, 260, 2, fx=fx, fz=fz)
    t3, _ = sinoise(X, Z, 70, 3, fx=fx, fz=fz)
    tone = tone + 0.5 * t2 + 0.3 * t3
    sg, sk = sinoise(X, Z, 520, 4, fx=fx, fz=fz)
    s2, sk2 = sinoise(X, Z, 160, 5, fx=fx, fz=fz)
    s3, sk3 = sinoise(X, Z, 45, 6, fx=fx, fz=fz)
    snowv = (sg + 0.6 * s2 + 0.35 * s3) / 1.25
    kept = (sk + 0.6 * sk2 + 0.35 * sk3) / 1.95
    snow = soft_mask(snowv, kept, 0.45, 0.35, 0.32)
    sage, sgk = sinoise(X, Z, 120, 7, fx=fx, fz=fz)

    rgb = np.empty(X.shape + (3,), np.float32)
    rgb[:] = PLAIN['grass']
    rgb = mixa(rgb, PLAIN['grass_dark'], np.clip(0.35 - 0.22 * tone, 0, 1)[..., None])
    rgb = mixa(rgb, PLAIN['grass_lit'], np.clip(0.2 + 0.2 * tone, 0, 1)[..., None])
    rgb = mixa(rgb, PLAIN['sage'], soft_mask(sage, sgk, 0.6, 0.5, 0.25)[..., None] * 0.6)
    rgb = mixa(rgb, PLAIN['snow_lit'], snow[..., None])

    # frozen rivers: one coming towards us, one across the middle distance, one far off
    def river_along(Xc, width):
        d = np.abs(X - Xc)
        return d, width
    z1 = np.clip(Z, 0, 2700)
    xc1 = -330 + 0.20 * (z1 - 700) + 120 * np.sin(z1 / 210 + 0.6) + 60 * np.sin(z1 / 77 + 2.0)
    slope = 0.2 + 120 / 210 * np.cos(z1 / 210 + 0.6) + 60 / 77 * np.cos(z1 / 77 + 2.0)
    d1 = np.abs(X - xc1) / np.sqrt(1 + slope ** 2)
    d1 = np.where(Z < 2650, d1, 1e9)
    zc2 = 2650 + 230 * np.sin(X / 640 + 0.3) + 110 * np.sin(X / 230 + 1.4)
    sl2 = 230 / 640 * np.cos(X / 640 + 0.3) + 110 / 230 * np.cos(X / 230 + 1.4)
    d2 = np.abs(Z - zc2) / np.sqrt(1 + sl2 ** 2)
    zc3 = 9500 + 900 * np.sin(X / 2100 + 2.1) + 300 * np.sin(X / 700)
    d3 = np.abs(Z - zc3)
    for d, wd in ((d1, 26.0), (d2, 80.0), (d3, 220.0)):
        foot = np.maximum(fx, fz * 0.5)                 # metres one pixel spans here
        soft = np.maximum(foot, 3.0)
        ice = smooth((wd / 2 - d) / soft + 0.5)
        bank = smooth((wd / 2 + 7 - d) / soft + 0.5) - ice
        rgb = mixa(rgb, PLAIN['bank'], (bank * 0.45)[..., None])
        icecol = mixa(np.broadcast_to(np.array(PLAIN['ice'], np.float32), rgb.shape).copy(), PLAIN['ice_dark'],
                      np.clip(0.3 + 0.25 * t3, 0, 1)[..., None])
        rgb = rgb + (icecol - rgb) * ice[..., None]

    # wet ground along the rivers: frozen reed and sedge beds, and small frozen ponds
    dmin = np.minimum(np.minimum(d1, d2 * 0.7), d3 * 0.35)
    reedv, rk = sinoise(X, Z, 150, 9, fx=fx, fz=fz)
    near = smooth((190 - dmin) / 110)
    reed = soft_mask(reedv, rk, -0.2, 0.45, 0.55) * near * (1 - 0.6 * snow)
    rgb = mixa(rgb, PLAIN['reed'], (reed * 0.5)[..., None])
    pv, pk = sinoise(X, Z, 50, 10, fx=fx, fz=fz)
    p2, pk2 = sinoise(X, Z, 18, 11, fx=fx, fz=fz)
    pv, pk = (pv + 0.35 * p2) / 1.06, (pk + 0.35 * pk2) / 1.35
    wet = smooth((280 - dmin) / 140) * smooth((dmin - 30) / 20)
    pond = soft_mask(pv, pk, 1.5, 0.1, 0.02) * wet
    rim = soft_mask(pv, pk, 1.3, 0.1, 0.035) * wet - pond
    rgb = mixa(rgb, PLAIN['bank'], (np.clip(rim, 0, 1) * 0.4)[..., None])
    icecol = mixa(np.broadcast_to(np.array(PLAIN['ice'], np.float32), rgb.shape).copy(), PLAIN['ice_dark'],
                  np.clip(0.45 + 0.3 * t3, 0, 1)[..., None])
    rgb = rgb + (icecol - rgb) * (pond * 0.9)[..., None]

    haze = (1 - np.exp(-Z / 15000)) + 0 * X
    rgb = mixa(rgb, PLAIN['haze'], np.minimum(0.92 * haze + 0.08 * smooth((Z - 40000) / 60000), 1)[..., None])

    def down(a):
        if a.ndim == 3:
            return a.reshape(H - HOR, ss, W, ss, a.shape[2]).mean((1, 3))
        return a.reshape(H - HOR, ss, W, ss).mean((1, 3))
    A['plain'] = down(rgb).astype(np.float32)
    A['plain_snow'] = down(snow).astype(np.float32)
    A['plain_haze'] = down(haze).astype(np.float32)
    yc = HOR + np.arange(H - HOR, dtype=np.float32) + 0.5
    Zc = (F * CAM_H / (yc - HOR))[:, None]
    A['plain_Z'] = (Zc + 0 * np.arange(W)[None, :]).astype(np.float32)
    A['plain_X'] = ((np.arange(W, dtype=np.float32)[None, :] + 0.5 - W / 2) * Zc / F).astype(np.float32)


def build_clouds():
    rng = np.random.default_rng(8)
    n = (periodic_noise(CLOUD_TEX, CLOUD_TEX, rng, 34, 26) + 0.5 * periodic_noise(CLOUD_TEX, CLOUD_TEX, rng, 11, 9)
         + 0.25 * periodic_noise(CLOUD_TEX, CLOUD_TEX, rng, 3.5, 3))
    n = (n / n.std()).astype(np.float32)
    A['cloud_tex'] = n
    A['cloud_tex_far'] = blur(n, 6.0) / blur(n, 6.0).std()


def build_sky_lut():
    el = np.linspace(-5, 90, 951)
    col = np.zeros((len(el), 3), np.float32)
    for c in range(3):
        col[:, c] = np.interp(el, [e for e, _ in SKY], [v[c] for _, v in SKY])
    A['sky_lut'] = col


def build_ridge(sp):
    rnd = random.Random(31)
    width = W + TRUCK + 200
    y = ridge(rnd, BRINK, 6, (320, 130, 45))
    s = terrain(width, y, seed=31, band=46, bare=0.55, patch=(170, 22), sage=0.5, streak=(1.0, 4.0))
    ctx = cairo.Context(s)
    # dry grass and wormwood along the brink, standing up against the plain
    items = []
    for x in range(0, width, 7):
        if rnd.random() < 0.72:
            yy = y(x) + rnd.uniform(1, 30) ** 1.2
            items.append((yy, x + rnd.uniform(-3, 3)))
    for yy, x in sorted(items):
        k = 0.32 + 0.6 * (yy - BRINK) / 90
        if rnd.random() < 0.62:
            spr = sp['tuft'][rnd.randrange(len(sp['tuft']))]
            ctx.save()
            ctx.translate(x, yy)
            ctx.scale(k * 0.8, k * 0.8)
            ctx.set_source_surface(spr, -spr.get_width() * 0.4, -spr.get_height())
            ctx.paint()
            ctx.restore()
        else:
            spr = sp['sage'][rnd.randrange(len(sp['sage']))]
            ctx.save()
            ctx.translate(x, yy)
            ctx.scale(k * 0.7, k * 0.7)
            ctx.set_source_surface(spr, -spr.get_width() / 2, -spr.get_height())
            ctx.paint()
            ctx.restore()
    for _ in range(14):                                        # stones in the turf
        x = rnd.uniform(0, width)
        yy = rnd.uniform(BRINK + 20, H - BAR + 20)
        r = rnd.uniform(10, 26) * (0.6 + (yy - BRINK) / 160)
        ctx.save()
        ctx.translate(x, yy)
        ctx.scale(r, r * 0.55)
        ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.close_path()
        g = cairo.LinearGradient(x - r, 0, x + r, 0)
        g.add_color_stop_rgb(0, *mix3(DAWN['stone'], (0.12, 0.12, 0.16), 0.35))
        g.add_color_stop_rgb(1, *mix3(DAWN['stone'], DAWN['grass_lit'], 0.35))
        ctx.set_source(g)
        ctx.fill()
    # a bare larch on the left and a spruce on the right frame the view; the cold is dry,
    # so the spruce carries only a dusting of snow
    draw_tree(ctx, sp, 'larch', 1, 150, 1010, 1000, flip=False)
    draw_tree(ctx, {'spruce': [spruce_sprite(3, snow=0.3)]}, 'spruce', 0, width - 170, 1060, 1180)
    A['ridge'] = s


def mix3(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def build_herd():
    """Wild horses in loose bands (each a stallion's family) drifting left, and a few deer
    nearer, by the reeds: deer are the commonest bones in Korean caves of the time."""
    rng = np.random.default_rng(14)
    X, Z, V = [], [], []
    for n, x, sx, z, sz, v in ((14, 470, 150, 1250, 90, 2.4), (9, -430, 110, 1900, 120, 1.9),
                               (11, 1450, 260, 3000, 250, 2.2)):
        X.append(x + rng.normal(0, sx, n))
        Z.append(z + rng.normal(0, sz, n))
        V.append(v * rng.uniform(0.85, 1.15, n))
    X, Z, V = np.concatenate(X), np.concatenate(Z), np.concatenate(V)
    n = len(X)
    horses = dict(X=X, Z=Z, v=V, ph=rng.uniform(0, 1, n), graze=rng.random(n) < 0.35,
                  gt=rng.uniform(0, 15, n), size=rng.uniform(0.9, 1.1, n))
    k = 7
    deer = dict(X=250 + rng.normal(0, 70, k), Z=900 + rng.normal(0, 35, k), size=rng.uniform(0.85, 1.05, k),
                stag=np.arange(k) < 2, face=np.where(rng.random(k) < 0.6, 1, -1),
                v=np.where(rng.random(k) < 0.3, rng.uniform(0.4, 0.7, k), 0.0), ph=rng.uniform(0, 1, k),
                up=[sorted(rng.uniform(0, 15, 2)) for _ in range(k)])
    return dict(horses=horses, deer=deer)


# ------------------------------------------------------------ the balls

BACK = 180.0               # yaw seen from behind


def build_balls():
    """Five balls seen from behind on the ridge, left to right. Head turns are keyframes
    (seconds from t0, yaw, eyes lifted by); talk is a few small bobs."""
    return [
        dict(x=372, g=946, w=176, turns=[(3.0, [(0, BACK, 0), (0.35, 95, 0.0), (2.3, 95, 0.0), (2.7, BACK, 0)])],
             talk=[(3.5, 1.0)], hop=[], blinks=[4.45], ph=0.1),
        dict(x=560, g=940, w=168, turns=[(3.25, [(0, BACK, 0), (0.35, 265, 0.0), (2.15, 265, 0.0), (2.55, BACK, 0)])],
             talk=[(4.55, 0.8)], hop=[], blinks=[5.0], ph=0.6),
        dict(x=713, g=935, w=118, turns=[(7.25, [(0, BACK, 0), (0.3, 95, 0.02), (1.6, 95, 0.02), (2.0, BACK, 0)])],
             talk=[], hop=[6.25], blinks=[8.2], ph=0.3),
        dict(x=866, g=942, w=172, turns=[(6.85, [(0, BACK, 0), (0.35, 265, 0.0), (2.0, 265, 0.0), (2.4, BACK, 0)])],
             talk=[(7.6, 0.6)], hop=[], blinks=[7.95], ph=0.8),
        dict(x=1050, g=949, w=178, turns=[(10.6, [(0, BACK, 0), (0.55, 100, 0.0), (2.4, 100, 0.0), (2.9, BACK, 0)])],
             talk=[], hop=[], blinks=[11.6], ph=0.45),
    ]


def pose(turns, t):
    for t0, keys in turns:
        u = t - t0
        if keys[0][0] <= u <= keys[-1][0]:
            for (u0, y0, l0), (u1, y1, l1) in zip(keys, keys[1:]):
                if u <= u1:
                    k = smoothstep((u - u0) / (u1 - u0))
                    return lerp(y0, y1, k), lerp(l0, l1, k)
    return BACK, 0.0


def squash(m, t):
    """(sx, sy): breathing, little bobs while talking, and a bounce on the spot (the ball
    stays on the ground: squash, stretch up, squash, twice)."""
    sy = 1 + 0.008 * math.sin(2 * math.pi * (t / 3.1 + m['ph']))
    for t0, dur in m['talk']:
        u = t - t0
        if 0 <= u <= dur:
            sy -= 0.03 * abs(math.sin(math.pi * u / 0.2)) * math.sin(math.pi * u / dur)
    for t0 in m['hop']:
        u = t - t0
        if 0 <= u <= 0.96:
            ph = (u % 0.48) / 0.48
            # squash down, spring up tall, land in a squash
            sy += (-0.13 * math.sin(math.pi * min(ph / 0.25, 1)) * (ph < 0.25)
                   + 0.13 * math.sin(math.pi * (ph - 0.25) / 0.4) * (0.25 <= ph < 0.65)
                   - 0.07 * math.sin(math.pi * (ph - 0.65) / 0.35) * (ph >= 0.65))
    sx = 1 / math.sqrt(max(sy, 0.5))
    return sx, sy


# ============================================================ building part B

def build_map():
    m = IceMap()
    m.seal_hollows(SEA)
    A['map'] = m
    A['map_base'] = m.base(SEA)
    box = (112, 26, 142, 43)
    A['today'] = m.coastline(0.0, min_len=40, box=box)
    A['lgm'] = m.coastline(SEA, min_len=30, sigma=1.0, box=box)
    A['rivers'] = m.rivers(SEA)
    # clouds over the map: seamless noise tiles (in map pixels / 2), repeated
    A['mc'] = []
    for L in CLOUD_LAYERS:
        rng = np.random.default_rng(L['seed'])
        g = 1024
        n = (periodic_noise(g, g, rng, 30, 26) + 0.45 * periodic_noise(g, g, rng, 10, 9)
             + 0.15 * periodic_noise(g, g, rng, 3.5, 3))
        n = (n / n.std()).astype(np.float32)
        sh = np.roll(n, (4, 4), axis=(0, 1))                  # light from the north-west
        A['mc'].append(dict(n=n, rim=np.clip((n - sh) * 0.8, -1, 1), **L))


def map_camera(t):
    keys = MAP_KEYS
    if t <= keys[0][0]:
        k0 = k1 = keys[0]
        f = 0
    else:
        for k0, k1 in zip(keys, keys[1:]):
            if t <= k1[0]:
                break
        f = smoothstep((t - k0[0]) / (k1[0] - k0[0]))
    m = A['map']
    x0, y0 = m.xy(k0[1], k0[2])
    x1, y1 = m.xy(k1[1], k1[2])
    s = math.exp(lerp(math.log(k0[3]), math.log(k1[3]), f))
    return MapCamera(W, H, lerp(x0, x1, f), lerp(y0, y1, f), s)


def map_cover(t):
    """How much of the map is under cloud: thick as we come down, broken, thick again."""
    c = lerp(1.0, 0.07, ease(t, CUT, CUT + 2.8))
    return lerp(c, 1.0, ease(t, 32.4, 35.0))


# ============================================================ drawing part A

def sky_and_clouds(t, theta, rise, cover):
    """Sky with the cloud deck for the whole frame, for a camera pitched up by theta
    (radians) and raised by rise (m). Returns RGB (H, W, 3) and the elevation (deg)."""
    yy = (np.arange(H, dtype=np.float32) + 0.5)[:, None]
    xx = (np.arange(W, dtype=np.float32) + 0.5)[None, :]
    cx = xx - W / 2
    cy = -(yy - HOR) + 0 * cx
    cz = F
    c, s = math.cos(theta), math.sin(theta)
    wy = cy * c + cz * s
    wz = -cy * s + cz * c
    wx = cx + 0 * cy
    horiz = np.sqrt(wx * wx + wz * wz)
    el = np.degrees(np.arctan2(wy, horiz))
    lut = A['sky_lut']
    rgb = lut[np.clip(((el + 5) * 10).astype(np.int32), 0, len(lut) - 1)]
    # warm glow low on the sky from the sun behind us, stronger to the left (south)
    rgb = mixa(rgb, hexrgb('#f0d9cf'), (np.exp(-np.clip(el, 0, None) / 6) * (0.25 - 0.1 * cx / W))[..., None])

    rel = CLOUD_H - (CAM_H + rise)
    up = wy > 1e-3
    tt = np.where(up, rel / np.maximum(wy, 1e-3), 0)
    X = tt * wx + 9.0 * t                          # drifting with the wind
    Zc = tt * wz
    dist = tt * np.sqrt(wx * wx + wy * wy + wz * wz)
    u, v = X / CLOUD_M, Zc / CLOUD_M
    foot = dist / F / CLOUD_M * (1 + np.abs(wz / np.maximum(wy, 1e-3)))   # texels per pixel, roughly
    near = bilinear(A['cloud_tex'], u, v)
    far = bilinear(A['cloud_tex_far'], u, v)
    k = smooth((foot - 2) / 10)
    n = near + (far - near) * k
    thr = lerp(-2.4, 1.15, 1 - cover)
    a = smooth((n - thr) / 0.95) * up
    fade = np.exp(-dist / 30000)
    a = a * fade
    col = mixa(np.broadcast_to(np.array(CLOUD['lit'], np.float32), rgb.shape).copy(), CLOUD['shade'],
               np.clip(smooth((n - thr - 0.4) / 1.2) * 0.55, 0, 1)[..., None])
    col = mixa(col, CLOUD['core'], np.clip(smooth((n - thr - 1.4) / 1.4) * 0.35, 0, 1)[..., None])
    col = mixa(col, rgb, (1 - np.exp(-dist / 16000))[..., None] * 0.8)
    rgb = rgb + (col - rgb) * a[..., None]
    return rgb, el


def plain_frame(t):
    """The plain with moving cloud shadows and wind on the grass."""
    rgb = A['plain'].copy()
    X, Z = A['plain_X'], A['plain_Z']
    hz = A['plain_haze']
    u = (X + 9.0 * t) / CLOUD_M
    v = (Z - SUN_BACK * CLOUD_H) / CLOUD_M
    n = bilinear(A['cloud_tex_far'], u, v)
    thr = lerp(-2.4, 1.15, 1 - A['cover0'])
    sh = smooth((n - thr) / 1.1) * (1 - hz) * 0.32
    rgb = mixa(rgb, PLAIN['shadow'], sh[..., None])
    # gusts going over the grass from the left
    near = Z < 5000
    gust = np.sin((X * 0.75 + Z * 0.66) / 48.0 - 2.4 * t + 1.8 * np.sin(X / 900 + Z / 700 + 0.4 * t))
    band = smooth((gust - 0.55) / 0.45) * (1 - A['plain_snow']) * (1 - smooth((Z - 1500) / 3500)) * near
    rgb = mixa(rgb, PLAIN['grass_lit'], (band * 0.22)[..., None])
    return rgb


def draw_horse(ctx, x, y, s, step, graze, col, alpha):
    """A horse, small and far off, walking left: body, neck and head; the legs fade into
    the grass."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    bob = 0.04 * math.sin(2 * math.pi * step)
    ctx.set_source_rgba(*col, alpha)
    ctx.save()                                          # body
    ctx.translate(0, -1.15 + bob)
    ctx.scale(1.05, 0.42)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.fill()
    if graze:                                           # neck down to the grass
        ctx.move_to(-0.75, -1.35 + bob)
        ctx.line_to(-1.45, -0.55)
        ctx.line_to(-1.65, -0.35)
        ctx.line_to(-1.35, -0.5)
        ctx.line_to(-0.65, -0.95 + bob)
    else:                                               # neck up, head forward
        ctx.move_to(-0.7, -1.45 + bob)
        ctx.line_to(-1.25, -2.15 + bob)
        ctx.line_to(-1.75, -1.95 + bob)
        ctx.line_to(-1.7, -1.8 + bob)
        ctx.line_to(-1.3, -1.85 + bob)
        ctx.line_to(-0.85, -0.95 + bob)
    ctx.close_path()
    ctx.fill()
    ctx.move_to(0.98, -1.25 + bob)                      # tail
    ctx.line_to(1.25, -0.75)
    ctx.set_line_width(0.16)
    ctx.stroke()
    g = cairo.LinearGradient(0, -1.0, 0, 0)             # legs, lost in the grass
    g.add_color_stop_rgba(0, *col, alpha)
    g.add_color_stop_rgba(1, *col, 0)
    ctx.set_source(g)
    ctx.set_line_width(0.16)
    for lx, ph in ((-0.7, 0), (-0.5, 0.5), (0.55, 0.5), (0.75, 0)):
        sw = 0.18 * math.sin(2 * math.pi * (step + ph))
        ctx.move_to(lx, -1.0)
        ctx.line_to(lx + sw, 0)
    ctx.stroke()
    ctx.restore()


def draw_deer(ctx, x, y, s, face, step, graze, stag, col):
    """A deer, small and far off: slimmer than a horse, long thin legs, the head held high
    with ears; a stag has antlers."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * face, s)
    ctx.set_source_rgb(*col)
    ctx.save()                                          # body
    ctx.translate(0, -1.22)
    ctx.scale(0.82, 0.3)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.fill()
    if graze:
        ctx.move_to(0.55, -1.32)
        ctx.line_to(1.05, -0.45)
        ctx.line_to(1.28, -0.3)
        ctx.line_to(1.2, -0.5)
        ctx.line_to(0.7, -1.05)
        hx, hy = 1.2, -0.42
    else:
        ctx.move_to(0.5, -1.38)
        ctx.line_to(0.88, -2.15)
        ctx.line_to(1.3, -2.02)
        ctx.line_to(1.25, -1.9)
        ctx.line_to(0.95, -1.92)
        ctx.line_to(0.72, -1.1)
        hx, hy = 0.92, -2.15
    ctx.close_path()
    ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(0.09)
    ctx.move_to(hx - 0.06, hy + 0.02)                   # ears
    ctx.line_to(hx - 0.26, hy - 0.12)
    ctx.stroke()
    if stag:                                            # antlers swept back, a tine or two
        ctx.set_line_width(0.07)
        for side in (0.0, 0.1):
            bx, by = hx + side, hy - 0.04
            ctx.move_to(bx, by)
            ctx.curve_to(bx - 0.05, by - 0.4, bx - 0.25, by - 0.65, bx - 0.45, by - 0.85)
            ctx.move_to(bx - 0.06, by - 0.3)
            ctx.line_to(bx + 0.12, by - 0.5)
            ctx.move_to(bx - 0.25, by - 0.62)
            ctx.line_to(bx - 0.12, by - 0.88)
        ctx.stroke()
    ctx.set_line_width(0.1)                             # legs, long and thin
    for lx, ph in ((0.55, 0), (0.42, 0.5), (-0.5, 0.5), (-0.62, 0)):
        sw = 0.14 * math.sin(2 * math.pi * (step + ph))
        ctx.move_to(lx, -1.1)
        ctx.line_to(lx + sw, 0)
    ctx.stroke()
    ctx.move_to(-0.78, -1.32)                           # short tail
    ctx.line_to(-0.9, -1.12)
    ctx.stroke()
    ctx.restore()


def draw_herd(ctx, t, dy):
    hd = A['herd']['horses']
    order = np.argsort(-hd['Z'])
    for i in order:
        Z = hd['Z'][i]
        grazing = hd['graze'][i] and not (hd['gt'][i] < t < hd['gt'][i] + 3)
        v = 0.0 if grazing else hd['v'][i]
        X = hd['X'][i] - v * t
        x = W / 2 + X * F / Z
        y = HOR + F * CAM_H / Z + dy
        s = F / Z * 5.4 * hd['size'][i]
        haze = 0.22 + 0.9 * (1 - math.exp(-Z / 15000))
        col = mix3(HORSE, PLAIN['haze'], haze)
        draw_horse(ctx, x, y, s, hd['ph'][i] + t * v / 2.6, grazing, col, 1.0)
    dr = A['herd']['deer']
    for i in np.argsort(-dr['Z']):
        Z = dr['Z'][i]
        v = dr['v'][i]
        X = dr['X'][i] + dr['face'][i] * v * t
        x = W / 2 + X * F / Z
        y = HOR + F * CAM_H / Z + dy
        s = F / Z * 5.0 * dr['size'][i]
        up = any(a < t < a + 2.2 for a in dr['up'][i])     # heads come up now and then
        graze = v == 0 and not up
        col = mix3(DEER, PLAIN['haze'], 0.2 + 0.9 * (1 - math.exp(-Z / 15000)))
        draw_deer(ctx, x, y, s, dr['face'][i], dr['ph'][i] + t * v / 1.4, graze, dr['stag'][i], col)


def balls_at(t, xshift, dy):
    out = []
    for m in A['balls']:
        yaw, lift = pose(m['turns'], t)
        b = Ball(x=m['x'] + xshift, ground=m['g'] + dy, width=m['w'], yaw=yaw, look_y=lift,
                 shadow=(0.33, 0.36, 0.5, 0.36), shadow_soft=True)
        b.sx, b.sy = squash(m, t)
        for tb in m['blinks']:
            if 0 <= t - tb < 0.2:
                b.eye_open = 1 - math.sin(math.pi * (t - tb) / 0.2)
        out.append(b)
    return out


def render_a(n, t, ctx, surf):
    k = ease(t, *TILT)
    theta = math.radians(52) * k ** 1.6
    rise = (CLOUD_H - CAM_H + 40) * k ** 2.2
    cover = lerp(A['cover0'], 1.0, smooth((k - 0.35) / 0.6))
    sky, el = sky_and_clouds(t, theta, rise, cover)
    dy = F * math.tan(theta)                           # the ground slides down as we tilt
    frame = sky
    yg = int(round(HOR + dy))
    if yg < H:
        pl = plain_frame(t)
        frame = sky.copy()
        rows = H - max(yg, 0)
        frame[max(yg, 0):] = pl[max(0, -yg):max(0, -yg) + rows]
    s = to_surface(frame)
    ctx.set_source_surface(s, 0, 0)
    ctx.paint()

    xshift = -TRUCK * ease(t, 0.0, TILT[0] + 0.5)
    ridge_dy = dy + rise * F / 14                       # the near ridge drops away fastest
    if HOR + dy < H:
        draw_herd(ctx, t, dy)
    if ridge_dy < H:                                  # the trees reach far above the brink
        ctx.set_source_surface(A['ridge'], xshift - 100, ridge_dy)
        ctx.paint()
        for b in balls_at(t, xshift, ridge_dy):
            draw_ball(ctx, b)

    t0, t1 = CAPTION_A
    a1 = ease(t, t0, t0 + 1.2) * (1 - ease(t, t1 - 1.0, t1))
    a2 = ease(t, t0 + 1.6, t0 + 2.8) * (1 - ease(t, t1 - 1.0, t1))
    draw_text(ctx, '지금의 서해', 150, 205, a1, font='caption', size=66, tracking=0.08)
    draw_text(ctx, '그때는 바다가 아니었다', 150, 205 + 66 * 1.45, a2, font='caption', size=40, tracking=0.12)
    white = smooth((k - 0.7) / 0.3)
    return white


# ============================================================ drawing part B

def draw_map_clouds(ctx, cam, t, cover):
    for L in A['mc']:
        thr = lerp(-2.6, 1.6, 1 - cover) + L['extra'] * (1 - cover)
        n = L['n']
        a = smooth((n - thr) / 0.9)
        if a.max() < 0.004:
            continue
        rgb = np.empty(n.shape + (3,), np.float32)
        rgb[:] = CLOUD['lit']
        rgb = mixa(rgb, CLOUD['shade'], np.clip(0.3 - L['rim'] * 0.9 + smooth((n - thr - 0.8) / 1.5) * 0.25, 0, 1)[..., None])
        cs = rgba_surface(rgb, a)
        wx, wy = L['wind']
        px, py = wx * (t - CUT), wy * (t - CUT)
        for surf, alt, off in ((rgba_surface(np.zeros_like(rgb), blur(a, 3.0) * 0.18), 0.0, (26, 34)),
                               (cs, L['alt'], (0, 0))):
            ctx.save()
            cam.apply(ctx, alt)
            ctx.translate(px + off[0], py + off[1])
            ctx.scale(2, 2)
            pat = cairo.SurfacePattern(surf)
            pat.set_extend(cairo.EXTEND_REPEAT)
            pat.set_filter(cairo.FILTER_BILINEAR)
            ctx.set_source(pat)
            ctx.paint()
            ctx.restore()


def render_b(n, t, ctx, surf):
    m = A['map']
    cam = map_camera(t)
    draw_base(ctx, cam, A['map_base'], m.ox, m.oy)
    zw = math.sqrt(cam.s / 0.62)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for pts, area in A['rivers']:                       # frozen rivers, across the dry shelf too
        trace(ctx, cam, [pts])
        ctx.set_source_rgba(*MAP['river'], min(1.0, 0.42 + 0.16 * math.log10(area / 2500)))
        ctx.set_line_width((0.35 + 0.42 * (math.log10(area) - math.log10(2500))) * zw)
        ctx.stroke()
    trace(ctx, cam, A['lgm'])                           # the shore of the time
    ctx.set_source_rgba(0.92, 0.96, 0.98, 0.5)
    ctx.set_line_width(1.0 * zw)
    ctx.stroke()

    # today's coastline, spreading out from the middle of the Yellow Sea
    r = ease(t, *REVEAL)
    fade = 1 - ease(t, 33.2, 34.6)
    if r > 0 and fade > 0:
        cxs, cys = cam.to_screen(*m.xy(*REVEAL_FROM))
        R = 60 + r * 2600 * cam.s
        ctx.save()
        ctx.push_group()
        trace(ctx, cam, A['today'])
        ctx.set_dash([0.1, 6.5 * min(zw, 1.6)])
        ctx.set_source_rgba(0.05, 0.07, 0.1, 0.4)
        ctx.set_line_width(4.4)
        ctx.stroke_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.92)
        ctx.set_line_width(2.7)
        ctx.stroke()
        ctx.set_dash([])
        ctx.pop_group_to_source()
        g = cairo.RadialGradient(cxs, cys, 0, cxs, cys, R)
        g.add_color_stop_rgba(0, 0, 0, 0, fade)
        g.add_color_stop_rgba(max(0.0, 1 - 160 / R), 0, 0, 0, fade)
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.mask(g)
        ctx.restore()

    # the narrow channel catching the light
    sa = ease(t, 27.6, 28.6) * (1 - ease(t, 30.4, 31.4))
    if sa > 0:
        from icemap import STRAIT
        P = [cam.to_screen(*m.xy(lon, lat)) for lon, lat in STRAIT]
        for j in range(3):
            q = ((t - 27.6) * 0.32 + j / 3) % 1.0
            seg = q * (len(P) - 1)
            i = min(int(seg), len(P) - 2)
            f = seg - i
            x = lerp(P[i][0], P[i + 1][0], f)
            y = lerp(P[i][1], P[i + 1][1], f)
            rr = 10 * zw
            g = cairo.RadialGradient(x, y, 0, x, y, rr)
            g.add_color_stop_rgba(0, 1, 0.98, 0.92, 0.75 * sa * math.sin(math.pi * q))
            g.add_color_stop_rgba(1, 1, 0.98, 0.92, 0)
            ctx.set_source(g)
            ctx.arc(x, y, rr, 0, 2 * math.pi)
            ctx.fill()

    cover = map_cover(t)
    draw_map_clouds(ctx, cam, t, cover)

    la = ease(t, LABEL_T[0], LABEL_T[0] + 1.0) * (1 - ease(t, LABEL_T[1] - 1.0, LABEL_T[1]))
    for text, lon, lat, anchor in LABELS:
        x, y = cam.to_screen(*m.xy(lon, lat))
        draw_text(ctx, text, x, y - 18, la, anchor=anchor, font='caption', size=32, tracking=0.15)

    ga = ease(t, REVEAL[1] - 1.2, REVEAL[1]) * fade
    if ga > 0:                                          # legend
        lx, ly = W - 150, H - BAR - 62
        ctx.set_dash([0.1, 6.5])
        ctx.move_to(lx - 330, ly + 20)
        ctx.line_to(lx - 262, ly + 20)
        ctx.set_source_rgba(0.05, 0.07, 0.1, 0.4 * ga)
        ctx.set_line_width(4.4)
        ctx.stroke_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.92 * ga)
        ctx.set_line_width(2.7)
        ctx.stroke()
        ctx.set_dash([])
        draw_text(ctx, '지금의 해안선', lx, ly, ga, anchor='right', font='caption', size=28, tracking=0.08)

    t0, t1 = CAPTION_B
    ca = ease(t, t0, t0 + 1.2) * (1 - ease(t, t1 - 1.0, t1))
    if ca > 0:                                          # a soft shade so it reads over snowy relief
        ctx.save()
        ctx.translate(560, 262)
        ctx.scale(590, 150)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        g.add_color_stop_rgba(0.0, 0.04, 0.05, 0.07, 0.34 * ca)
        g.add_color_stop_rgba(0.55, 0.04, 0.05, 0.07, 0.2 * ca)
        g.add_color_stop_rgba(1.0, 0.04, 0.05, 0.07, 0.0)
        ctx.set_source(g)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.fill()
        ctx.restore()
    draw_text(ctx, '해수면이 지금보다 약 120m 낮았던 때', 150, 205, ca, font='caption', size=54, tracking=0.06)
    cb = ease(t, t0 + 1.0, t0 + 2.2) * (1 - ease(t, t1 - 1.0, t1))
    draw_text(ctx, '마지막 빙하기의 절정', 152, 205 + 54 * 1.5, cb, font='caption', size=32, tracking=0.14)

    white = (1 - ease(t, CUT, CUT + 0.9)) + ease(t, 33.8, 35.0)
    return min(white, 1.0)


# ============================================================ frame

def build():
    sp = make_sprites()
    build_sky_lut()
    build_clouds()
    build_plain()
    build_ridge(sp)
    A['herd'] = build_herd()
    A['balls'] = build_balls()
    A['cover0'] = 0.22
    build_map()
    A['film'] = FilmLook(W, H, bar=BAR, grain=2.0, vignette=0.34, tint=(1.02, 1.0, 0.98))


def render_frame(n):
    t = n / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    if t < CUT:
        white = render_a(n, t, ctx, surf)
    else:
        white = render_b(n, t, ctx, surf)
    A['film'].apply(surf, n, fade_white=white, white=(246, 246, 244))
    surf.flush()
    return bytes(surf.get_data()), n


if __name__ == '__main__':
    run('ch01_s02', render_frame, N_FRAMES, FPS, W, H, build=build)
