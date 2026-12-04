"""Cinematic test: a dark blizzard in a forest.

Shot 1  first person: the ball's low eye level, walking up a winding forest path
        while the storm swirls; the view bobs in time with its walk.
        A gust of snow whites the screen out.
Shot 2  side view in layers (far ridge, three forest rows, near trees, the path,
        blurred foreground) panning with the grey countryball as it walks in,
        stops, faces us and looks up into the snow. Fade to black.

    python countryball/snow_forest.py [out.mp4] [--png DIR] [--frames A:B] [--jobs N] [--crf N] [--grain X]
"""

import math
import multiprocessing as mp
import os
import random
import sys
import zlib

import numpy as np
import cairocffi as cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cbkit import (Ball, VideoWriter, draw_ball, lerp, smoothstep, travel,
                   walk_distance, walk_squash, triangle, SIDE_YAW, WALK_PERIOD)
from scenery import (PAL, FilmLook, birch_sprite, blur_surface, bush_sprite, draw_sprite,
                     draw_tiled, flake_sprite, fog_over, mix, spruce_sprite, surface,
                     veil_sprite)

W, H, FPS = 1920, 1080, 30
BAR = 108                              # letterbox bar height (about 2.2 : 1)
T_FP = 7.0                             # first-person shot
T_SIDE = 11.5                          # side-view shot
N_FRAMES = round((T_FP + T_SIDE) * FPS)
WHITE = (196, 206, 217)                # colour of the whiteout between the shots


def gust(t):
    """Wind strength over time: slow swells plus quicker gusts."""
    g = (1.0 + 0.38 * math.sin(2 * math.pi * t / 3.3) + 0.22 * math.sin(2 * math.pi * t / 1.9 + 1.1)
         + 0.12 * math.sin(2 * math.pi * t / 0.83 + 2.0))
    return max(0.35, g)


# ============================================================ shot 1: first person

FOCAL = 1066.0                         # about 84 degrees across
CX, CY = W / 2, H / 2
CAM_H = 0.7                            # low, near a countryball's eye height (metres)
PITCH = 0.10                           # looking slightly up at the trees
FP_SPEED = 0.75                        # metres per second
FP_BOB = 0.012                         # metres, in time with the walk
FOG_DIST = 14.0                        # blizzard: visibility falls off fast


def path_x(z):
    return 1.6 * math.sin(z / 11.0) + 0.55 * math.sin(z / 4.3 + 0.8)


def path_half(z):
    return 0.85 + 0.12 * math.sin(z * 1.7) + 0.08 * math.sin(z * 3.1 + 1.0)


def fog_at(z):
    return 1 - math.exp(-max(z, 0) / FOG_DIST)


class Cam:
    def __init__(self, t):
        self.z = FP_SPEED * t
        self.x = path_x(self.z)
        ahead = 3.0
        self.yaw = math.atan2(path_x(self.z + ahead) - self.x, ahead)
        self.h = CAM_H - FP_BOB * (1 - math.cos(2 * math.pi * triangle(t / WALK_PERIOD))) / 2
        self.cy, self.sy = math.cos(self.yaw), math.sin(self.yaw)
        self.cp, self.sp = math.cos(PITCH), math.sin(PITCH)
        self.horizon = CY + FOCAL * math.tan(PITCH)

    def project(self, X, Y, Z):
        """World point -> (screen x, screen y, depth) or None when behind the camera."""
        dx, dz = X - self.x, Z - self.z
        xr = dx * self.cy - dz * self.sy
        zr = dx * self.sy + dz * self.cy
        yr = Y - self.h
        zc = zr * self.cp + yr * self.sp
        if zc < 0.05:
            return None
        yc = yr * self.cp - zr * self.sp
        return CX + FOCAL * xr / zc, CY - FOCAL * yc / zc, zc


def build_fp_world():
    rnd = random.Random(11)
    trees, bushes, tufts, bumps = [], [], [], []
    z_end = FP_SPEED * T_FP + 32
    while len(trees) < 230:
        z = rnd.uniform(-1, z_end)
        side = rnd.choice((-1, 1))
        d = 3.2 + 14 * rnd.random() ** 1.4            # keep a clear corridor round the path
        x = path_x(z) + side * d
        if any((x - tx) ** 2 + (z - tz) ** 2 < 1.5 for tx, tz, *_ in trees):
            continue
        birch = rnd.random() < 0.18
        trees.append((x, z, rnd.uniform(8, 12) if birch else rnd.uniform(6, 13),
                      ('birch' if birch else 'spruce', rnd.randrange(4 if not birch else 2)),
                      rnd.random() < 0.5))
    for _ in range(60):
        z = rnd.uniform(0, z_end)
        side = rnd.choice((-1, 1))
        bushes.append((path_x(z) + side * (path_half(z) + rnd.uniform(0.3, 3.0)), z,
                       rnd.uniform(0.8, 1.6), rnd.randrange(2), rnd.random() < 0.5))
    for _ in range(140):
        z = rnd.uniform(0, z_end)
        side = rnd.choice((-1, 1))
        tufts.append((path_x(z) + side * (path_half(z) + rnd.uniform(0.05, 1.4)), z,
                      rnd.uniform(0.12, 0.32), rnd.randrange(1 << 30)))
    for _ in range(320):
        z = rnd.uniform(0, z_end)
        bumps.append((path_x(z) + rnd.uniform(-12, 12), z, rnd.uniform(0.4, 1.6),
                      rnd.uniform(0.08, 0.2)))
    return trees, bushes, tufts, bumps


# ============================================================ shot 2: side view

GROUND_Y = 838
BALL_W = 190
WALK_START = 0.6                       # side-shot time the ball starts walking
WALK_CYCLES = 23
WALK_DUR = WALK_CYCLES * WALK_PERIOD
WALK_DIST = walk_distance(WALK_CYCLES, BALL_W)
BALL_X0 = -140.0                       # screen x where the ball starts (off screen)
PAN_START, PAN_DUR = 0.3, WALK_DUR + 0.6


def pan_ease(ts):
    return smoothstep((ts - PAN_START) / PAN_DUR)


# pan length chosen so the ball stops exactly in the middle of the frame
CAM_END = (WALK_DIST + BALL_X0 - W / 2) / (1 - pan_ease(WALK_START))


def side_cam(ts):
    return CAM_END * pan_ease(ts)


# parallax factor, ground line, amplitude, tree count, tree heights, fog, mist, birch share
ROWS = [
    ('row_a', 0.13, 612, 26, 70, (70, 140), 0.74, 0.55, 0.10),
    ('row_b', 0.24, 662, 30, 58, (140, 260), 0.58, 0.45, 0.12),
    ('row_c', 0.40, 712, 26, 40, (260, 440), 0.42, 0.35, 0.22),
    ('row_d', 0.70, 782, 16, 15, (640, 960), 0.15, 0.15, 0.30),
]
RIDGE_P, GROUND_P, FG_P = 0.05, 1.0, 1.55


def ridge_line(rnd, width, base, amp, scales=(420, 170, 60)):
    phases = [rnd.uniform(0, 6.3) for _ in scales]
    weights = (1.0, 0.45, 0.18)
    def y(x):
        return base - amp * sum(w * math.sin(x / s + p) for w, s, p in zip(weights, scales, phases))
    return y


def build_far_ridge(width):
    s = surface(width, H)
    ctx = cairo.Context(s)
    rnd = random.Random(3)
    y = ridge_line(rnd, width, 560, 55, (520, 210, 70))
    ctx.move_to(0, H)
    for x in range(0, width + 8, 8):
        ctx.line_to(x, y(x) + rnd.uniform(-1.5, 1.5))
    ctx.line_to(width, H)
    ctx.close_path()
    ctx.set_source_rgb(*mix(PAL['fog'], PAL['sky_top'], 0.25))
    ctx.fill()
    # tiny trees along the crest
    ctx.set_source_rgb(*mix(PAL['fog'], PAL['sky_top'], 0.32))
    for x in range(0, width, 5):
        if rnd.random() < 0.7:
            h = rnd.uniform(6, 16)
            yy = y(x) + 3
            ctx.move_to(x - h * 0.22, yy)
            ctx.line_to(x, yy - h)
            ctx.line_to(x + h * 0.22, yy)
            ctx.close_path()
    ctx.fill()
    fog_over(ctx, PAL['fog'], 0.45)
    return s


def build_row(width, name, base, amp, n, hr, fog, mist, birch_share, sprites, seed):
    s = surface(width, H)
    ctx = cairo.Context(s)
    rnd = random.Random(seed)
    y = ridge_line(rnd, width, base, amp)
    items = []
    for _ in range(n):
        x = rnd.uniform(-40, width + 40)
        items.append((y(x) + rnd.uniform(-hr[0] * 0.12, 6), x, rnd.uniform(*hr), rnd.random() < birch_share,
                      rnd.randrange(4), rnd.random() < 0.5))
    items.sort()
    for by, x, h, is_birch, k, flip in items:
        spr = sprites['birch'][k % 2] if is_birch else sprites['spruce'][k]
        draw_sprite(ctx, spr, x, by, h * (1.1 if is_birch else 1.0), flip=flip)
        if name == 'row_d':                         # snow piled round the trunk
            _mound(ctx, x, by + 4, h * 0.16, h * 0.035)
    if name == 'row_d':
        for _ in range(6):
            x = rnd.uniform(0, width)
            draw_sprite(ctx, sprites['bush'][rnd.randrange(2)], x, y(x) + 14, rnd.uniform(70, 120))
    # snow-covered ground of this row, lit along its crest
    ctx.move_to(-10, H)
    for x in range(-10, width + 12, 6):
        ctx.line_to(x, y(x))
    ctx.line_to(width + 10, H)
    ctx.close_path()
    g = cairo.LinearGradient(0, base - amp, 0, base + 160)
    g.add_color_stop_rgb(0, *PAL['snow'])
    g.add_color_stop_rgb(0.35, *PAL['snow_mid'])
    g.add_color_stop_rgb(1, *PAL['snow_shade'])
    ctx.set_source(g)
    ctx.fill()
    fog_over(ctx, PAL['fog'], fog)
    if mist > 0:                                    # ground mist pooling in front of the row
        ctx.save()
        ctx.set_operator(cairo.OPERATOR_ATOP)
        g = cairo.LinearGradient(0, base - 220, 0, base + 30)
        g.add_color_stop_rgba(0, *PAL['fog'], 0)
        g.add_color_stop_rgba(1, *PAL['fog'], mist)
        ctx.set_source(g)
        ctx.paint()
        ctx.restore()
    return s


def _mound(ctx, x, y, rx, ry):
    for dy, col in ((ry * 0.35, PAL['snow_shade']), (0, PAL['snow'])):
        ctx.save()
        ctx.translate(x, y + dy)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.close_path()
        ctx.set_source_rgb(*col)
        ctx.fill()


def build_ground(width):
    """The snowfield the ball walks on: drifted crest, wind ripples, grass and stones."""
    s = surface(width, H)
    ctx = cairo.Context(s)
    rnd = random.Random(5)
    y = ridge_line(rnd, width, 800, 10, (300, 120, 40))
    ctx.move_to(-10, H)
    for x in range(-10, width + 12, 6):
        ctx.line_to(x, y(x))
    ctx.line_to(width + 10, H)
    ctx.close_path()
    g = cairo.LinearGradient(0, 785, 0, H - BAR)
    g.add_color_stop_rgb(0, *PAL['snow'])
    g.add_color_stop_rgb(0.25, *mix(PAL['snow'], PAL['snow_mid'], 0.4))
    g.add_color_stop_rgb(1, *PAL['snow_shade'])
    ctx.set_source(g)
    ctx.fill()
    # bright rim along the crest
    for x in range(-10, width + 12, 6):
        (ctx.move_to if x == -10 else ctx.line_to)(x, y(x) + 1)
    ctx.set_source_rgba(1, 1, 1, 0.35)
    ctx.set_line_width(2)
    ctx.stroke()
    # wind ripples (sastrugi)
    for _ in range(90):
        x = rnd.uniform(0, width)
        yy = rnd.uniform(850, H - BAR)
        ln = rnd.uniform(60, 220)
        ctx.move_to(x, yy)
        ctx.curve_to(x + ln * 0.3, yy - 4, x + ln * 0.7, yy + 3, x + ln, yy - 1)
        ctx.set_source_rgba(*PAL['snow_deep'], rnd.uniform(0.10, 0.22))
        ctx.set_line_width(rnd.uniform(1.5, 3))
        ctx.stroke()
        ctx.move_to(x, yy - 2.5)
        ctx.curve_to(x + ln * 0.3, yy - 6.5, x + ln * 0.7, yy + 0.5, x + ln, yy - 3.5)
        ctx.set_source_rgba(1, 1, 1, 0.12)
        ctx.set_line_width(1.5)
        ctx.stroke()
    # dry grass and twigs poking through
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(38):
        x = rnd.uniform(0, width)
        yy = 808 + (H - BAR - 808) * rnd.random() ** 0.8
        if abs(yy - GROUND_Y) < 18:                 # keep the ball's lane clear
            continue
        k = 0.6 + (yy - 800) / 260
        for j in range(rnd.randint(4, 9)):
            a = rnd.uniform(-0.5, 0.5)
            ln = rnd.uniform(10, 34) * k
            ctx.move_to(x + j * 2.5 * k, yy)
            ctx.curve_to(x + j * 2.5 * k + a * ln * 0.3, yy - ln * 0.5, x + j * 2.5 * k + a * ln, yy - ln * 0.8,
                         x + j * 2.5 * k + a * ln * 1.2, yy - ln)
            ctx.set_source_rgba(*mix(PAL['twig'], (0.45, 0.40, 0.33), rnd.random()), 0.9)
            ctx.set_line_width(rnd.uniform(1.2, 2.4) * k)
            ctx.stroke()
    # stones capped with snow
    for _ in range(10):
        x = rnd.uniform(0, width)
        yy = rnd.uniform(880, H - BAR + 10)
        r = rnd.uniform(14, 34) * (0.6 + (yy - 800) / 300)
        ctx.save()
        ctx.translate(x, yy)
        ctx.scale(r, r * 0.55)
        ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.close_path()
        ctx.set_source_rgb(*mix(PAL['twig'], PAL['snow_deep'], 0.45))
        ctx.fill()
        _mound(ctx, x, yy - r * 0.18, r * 0.95, r * 0.42)
    return s


def build_foreground(width):
    """Out-of-focus trunks and drifts that pass in front of everything."""
    s = surface(width, H)
    ctx = cairo.Context(s)
    rnd = random.Random(9)
    dark = mix(PAL['needle_dark'], PAL['sky_top'], 0.3)
    for sx_end in (110, 1820):                      # trunk positions on screen at the end of the pan
        x = sx_end + CAM_END * FG_P + 150
        w = rnd.uniform(90, 130)
        ctx.move_to(x - w / 2, -20)
        ctx.curve_to(x - w * 0.55, 400, x - w * 0.6, 800, x - w * 0.75, H)
        ctx.line_to(x + w * 0.75, H)
        ctx.curve_to(x + w * 0.6, 800, x + w * 0.55, 400, x + w / 2, -20)
        ctx.close_path()
        ctx.set_source_rgb(*dark)
        ctx.fill()
        # snow stuck to the windward side
        ctx.move_to(x - w / 2 + 6, -20)
        ctx.curve_to(x - w * 0.55 + 6, 400, x - w * 0.6 + 6, 800, x - w * 0.75 + 8, H)
        ctx.set_source_rgba(*PAL['snow_mid'], 0.55)
        ctx.set_line_width(10)
        ctx.stroke()
    for _ in range(9):
        x = rnd.uniform(0, width)
        r = rnd.uniform(150, 320)
        ctx.save()
        ctx.translate(x, H - BAR + rnd.uniform(20, 60))
        ctx.scale(r, r * 0.32)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgb(*PAL['snow_mid'])
        ctx.fill()
    return blur_surface(s, 9)


# ============================================================ blizzard particles

def build_particles():
    """Integrate every snowflake through the swirling wind once, frame by frame."""
    rng = np.random.default_rng(21)
    out = {}

    # first person: camera-relative 3D box, metres
    n = 5200
    box = np.array([[-9, 9], [-0.3, 7.0], [0.3, 16.3]])
    p = np.stack([rng.uniform(*box[i], n) for i in range(3)], 1)
    ph = rng.uniform(0, 6.3, n)
    size = rng.uniform(0.012, 0.026, n)
    fp = np.zeros((round(T_FP * FPS) + 1, n, 3), np.float32)
    for f in range(fp.shape[0]):
        t = f / FPS
        fp[f] = p
        for sub in range(3):
            tt = t + sub / (3 * FPS)
            g = gust(tt)
            v = np.stack([                           # a steady diagonal torrent, gusting
                2.9 * g + 0.25 * np.sin(1.3 * p[:, 1] + 1.1 * tt + ph),
                -4.2 - 0.8 * g + 0.2 * np.cos(0.9 * p[:, 0] - 1.2 * tt + ph),
                -FP_SPEED + 0.15 * np.sin(0.8 * p[:, 0] + 0.9 * tt),
            ], 1)
            p = p + v / (3 * FPS)
            for i in range(3):
                lo, hi = box[i]
                p[:, i] = lo + np.mod(p[:, i] - lo, hi - lo)
    out['fp'] = (fp, size, ph)

    # side view: three screen-space layers (far, mid, near)
    layers = []
    for count, r_lo, r_hi, depth, par, alpha in ((2400, 1.2, 2.4, 0.55, 0.30, 0.62),
                                                 (1200, 2.6, 4.8, 0.80, 0.70, 0.92),
                                                 (200, 7.0, 15.0, 1.30, 1.60, 0.78)):
        x0, x1, y0, y1 = -250, W + 250, BAR - 120, H - BAR + 120
        q = np.stack([rng.uniform(x0, x1, count), rng.uniform(y0, y1, count)], 1)
        phl = rng.uniform(0, 6.3, count)
        nf = round(T_SIDE * FPS) + 1
        arr = np.zeros((nf, count, 2), np.float32)
        for f in range(nf):
            ts = f / FPS
            arr[f] = q
            for sub in range(3):
                tt = ts + sub / (3 * FPS)
                g = gust(T_FP + tt)
                cam_v = (side_cam(tt + 0.01) - side_cam(tt - 0.01)) / 0.02
                vx = depth * (560 * g + 60 * np.sin(0.0045 * q[:, 1] + 1.7 * tt + phl)) - par * cam_v
                vy = depth * (920 + 160 * g + 50 * np.cos(0.004 * q[:, 0] - 1.3 * tt + phl))
                q = q + np.stack([vx, vy], 1) / (3 * FPS)
                q[:, 0] = x0 + np.mod(q[:, 0] - x0, x1 - x0)
                q[:, 1] = y0 + np.mod(q[:, 1] - y0, y1 - y0)
        layers.append((arr, rng.uniform(r_lo, r_hi, count), alpha, depth, par, phl))
    out['side'] = layers

    # wind travel, for sliding the blowing-snow sheets
    acc, wind = 0.0, []
    for f in range(N_FRAMES + 1):
        wind.append(acc)
        acc += gust(f / FPS) / FPS
    out['wind'] = np.array(wind)
    return out


# ============================================================ assets (built once per worker)

ASSETS = {}
PARTICLES = None
FP_WORLD = None


def init_assets():
    sprites = {
        'spruce': [spruce_sprite(i) for i in range(4)],
        'birch': [birch_sprite(10 + i) for i in range(2)],
        'bush': [bush_sprite(20 + i) for i in range(2)],
    }
    ASSETS['sprites'] = sprites
    ASSETS['flake'] = flake_sprite(64)
    ASSETS['flake_soft'] = flake_sprite(64, soft=True)
    ASSETS['veil'] = [veil_sprite(1, density=0.5), veil_sprite(2, density=0.42)]
    ASSETS['drift'] = veil_sprite(3, w=2048, h=256, density=0.55)
    margin = 300
    ASSETS['ridge'] = build_far_ridge(int(W + CAM_END * RIDGE_P + margin))
    for name, p, base, amp, n, hr, fog, mist, birch_share in ROWS:
        ASSETS[name] = build_row(int(W + CAM_END * p + margin), name, base, amp, n, hr, fog, mist,
                                 birch_share, sprites, seed=zlib.crc32(name.encode()) % 1000)
    ASSETS['ground'] = build_ground(int(W + CAM_END * GROUND_P + margin))
    ASSETS['fg'] = build_foreground(int(W + CAM_END * FG_P + margin))
    ASSETS['fp_wall'] = build_fp_wall(sprites)
    ASSETS['film'] = FilmLook(W, H, bar=BAR, grain=GRAIN[0])


def build_fp_wall(sprites):
    """Faint tree line far down the path, beyond the placed trees."""
    width = W + 1400
    s = surface(width, H)
    ctx = cairo.Context(s)
    rnd = random.Random(17)
    base = CY + FOCAL * math.tan(PITCH) + 6
    for _ in range(150):
        x = rnd.uniform(0, width)
        draw_sprite(ctx, sprites['spruce'][rnd.randrange(4)], x, base + rnd.uniform(-4, 8),
                    rnd.uniform(60, 190), flip=rnd.random() < 0.5)
    fog_over(ctx, PAL['fog'], 0.8)
    return s


# ============================================================ drawing

def sky(ctx, horizon):
    g = cairo.LinearGradient(0, BAR, 0, horizon + 40)
    g.add_color_stop_rgb(0, *PAL['sky_top'])
    g.add_color_stop_rgb(1, *PAL['sky_bot'])
    ctx.set_source(g)
    ctx.paint()
    # a paler patch where the hidden sun is
    g = cairo.RadialGradient(1350, 260, 0, 1350, 260, 900)
    g.add_color_stop_rgba(0, *PAL['fog'], 0.35)
    g.add_color_stop_rgba(1, *PAL['fog'], 0)
    ctx.set_source(g)
    ctx.paint()


def draw_fp(ctx, t, n):
    cam = Cam(t)
    hz = cam.horizon
    sky(ctx, hz)

    # distant tree line, sliding as the path turns
    wall = ASSETS['fp_wall']
    ctx.set_source_surface(wall, -(wall.get_width() - W) / 2 - FOCAL * cam.yaw, 0)
    ctx.paint()

    # ground
    ctx.rectangle(0, hz, W, H - hz)
    g = cairo.LinearGradient(0, hz, 0, H - BAR)
    g.add_color_stop_rgb(0, *PAL['fog'])
    g.add_color_stop_rgb(0.25, *mix(PAL['fog'], PAL['snow'], 0.6))
    g.add_color_stop_rgb(1, *PAL['snow'])
    ctx.set_source(g)
    ctx.fill()

    trees, bushes, tufts, bumps = FP_WORLD
    # drifts and hollows on the snow (world-anchored, so they slide by as we walk)
    for x, z, size, a in bumps:
        pr = cam.project(x, 0, z)
        if pr is None or pr[2] < 0.6:
            continue
        sx, sy, zc = pr
        rx = FOCAL * size / zc
        if sx < -rx or sx > W + rx:
            continue
        ry = rx * max(0.08, (sy - hz) / (FOCAL * 1.2))
        ctx.save()
        ctx.translate(sx, sy)
        ctx.scale(rx, max(ry, 1))
        grad = cairo.RadialGradient(0, -0.3, 0, 0, 0, 1)
        grad.add_color_stop_rgba(0, *PAL['snow_shade'], a)
        grad.add_color_stop_rgba(1, *PAL['snow_shade'], 0)
        ctx.set_source(grad)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.fill()
        ctx.restore()

    # the path, with packed snow and banks either side
    zs = [cam.z + 0.3 * (40 / 0.3) ** (i / 60) for i in range(61)]

    def strip(o_in, o_out, side):
        pts_in, pts_out = [], []
        for z in zs:
            c = path_x(z)
            hw = path_half(z)
            a = cam.project(c + side * (hw + o_in), 0, z)
            b = cam.project(c + side * (hw + o_out), 0, z)
            if a and b:
                pts_in.append(a[:2])
                pts_out.append(b[:2])
        if not pts_in:
            return
        ctx.move_to(*pts_in[0])
        for p in pts_in[1:]:
            ctx.line_to(*p)
        for p in reversed(pts_out):
            ctx.line_to(*p)
        ctx.close_path()

    # path surface
    left, right = [], []
    for z in zs:
        c, hw = path_x(z), path_half(z)
        a, b = cam.project(c - hw, 0, z), cam.project(c + hw, 0, z)
        if a and b:
            left.append(a[:2])
            right.append(b[:2])
    ctx.move_to(*left[0])
    for p in left[1:]:
        ctx.line_to(*p)
    for p in reversed(right):
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgba(*PAL['snow'], 0.55)         # fresh snow lies on the path too
    ctx.fill()
    for side in (-1, 1):
        strip(-0.22, 0.0, side)                     # soft dip where the path meets the bank
        ctx.set_source_rgba(*PAL['snow_shade'], 0.16)
        ctx.fill()
        strip(0.0, 0.25, side)                      # the bank's lit top
        ctx.set_source_rgba(1, 1, 1, 0.20)
        ctx.fill()

    # fog over the flat ground, exact per screen row
    g = cairo.LinearGradient(0, hz, 0, H - BAR)
    for i in range(13):
        f = i / 12
        y = hz + 1 + (H - BAR - hz) * f ** 2
        z = FOCAL * cam.h / max(y - hz, 0.5) / max(cam.cp, 1e-3)
        g.add_color_stop_rgba(min(1, (y - hz) / (H - BAR - hz)), *PAL['fog'], fog_at(z))
    ctx.rectangle(0, hz - 1, W, H - hz)
    ctx.set_source(g)
    ctx.fill()

    # upright things, far to near
    objs = []
    for x, z, h, (kind, k), flip in trees:
        pr = cam.project(x, 0, z)
        if pr and pr[2] > 1.8:
            objs.append((pr[2], 'tree', pr, h, kind, k, flip))
    for x, z, wd, k, flip in bushes:
        pr = cam.project(x, 0, z)
        if pr and pr[2] > 0.5:
            objs.append((pr[2], 'bush', pr, wd, 'bush', k, flip))
    for x, z, h, seed in tufts:
        pr = cam.project(x, 0, z)
        if pr and pr[2] > 0.5:
            objs.append((pr[2], 'tuft', pr, h, seed, 0, False))
    objs.sort(key=lambda o: -o[0])
    sp = ASSETS['sprites']
    for zc, kind, (sx, sy, _), size, a, k, flip in objs:
        fog = fog_at(zc)
        if fog > 0.985:
            continue
        hpx = FOCAL * size / zc
        if kind == 'tree':
            spr = sp['birch'][k] if a == 'birch' else sp['spruce'][k]
            squeeze = 1.0 if a == 'birch' else 0.72     # slender northern spruces
            wpx = hpx * squeeze * spr.get_width() / spr.get_height()
            if sx + wpx / 2 < 0 or sx - wpx / 2 > W:
                continue
            draw_sprite(ctx, spr, sx, sy, hpx, flip=flip, fog=PAL['fog'], fog_amount=fog, squeeze=squeeze)
            mw = FOCAL * 0.8 / zc
            _fp_mound(ctx, sx, sy + mw * 0.05, mw, mw * 0.35, fog)
        elif kind == 'bush':
            spr = sp['bush'][k]
            wpx = FOCAL * size / zc
            if sx + wpx < 0 or sx - wpx > W:
                continue
            draw_sprite(ctx, spr, sx, sy + wpx * 0.02, wpx * spr.get_height() / spr.get_width(),
                        flip=flip, fog=PAL['fog'], fog_amount=fog)
        else:
            if sx < -50 or sx > W + 50:
                continue
            rnd = random.Random(a)
            col = mix(mix(PAL['twig'], (0.45, 0.40, 0.33), rnd.random()), PAL['fog'], fog)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for j in range(rnd.randint(4, 8)):
                ang = rnd.uniform(-0.45, 0.45)
                ln = hpx * rnd.uniform(0.5, 1.0)
                bx = sx + (j - 3) * hpx * 0.06
                ctx.move_to(bx, sy)
                ctx.curve_to(bx + ang * ln * 0.3, sy - ln * 0.5, bx + ang * ln, sy - ln * 0.8,
                             bx + ang * ln * 1.2, sy - ln)
                ctx.set_source_rgba(*col, 0.9)
                ctx.set_line_width(max(0.8, hpx * 0.035))
                ctx.stroke()

    draw_veils(ctx, n, strength=1.0)
    draw_fp_flakes(ctx, t, n, cam)


def _fp_mound(ctx, x, y, rx, ry, fog):
    """Snow heaped round a trunk: a soft dome, lit on top, blue where it meets the ground."""
    ry = max(ry, 0.5)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
    ctx.restore()
    ctx.close_path()
    g = cairo.LinearGradient(0, y - ry, 0, y)
    g.add_color_stop_rgb(0, *mix(PAL['snow'], PAL['fog'], fog))
    g.add_color_stop_rgb(0.6, *mix(PAL['snow_mid'], PAL['fog'], fog))
    g.add_color_stop_rgb(1, *mix(PAL['snow_shade'], PAL['fog'], fog))
    ctx.set_source(g)
    ctx.fill()


def draw_veils(ctx, n, strength):
    t = n / FPS
    g = gust(t)
    wind = PARTICLES['wind'][min(n, len(PARTICLES['wind']) - 1)]
    a = strength * min(0.32, 0.05 + 0.13 * (g - 0.5))
    v0, v1 = ASSETS['veil']
    draw_tiled(ctx, v0, -wind * 900, BAR - 60, 820, a)
    draw_tiled(ctx, v1, -wind * 1500 + 700, 300, 760, a * 0.8)
    draw_tiled(ctx, ASSETS['drift'], -wind * 2100, H - BAR - 210, 240, min(0.7, a * 1.4), width_scale=1.4)


def _flake(ctx, x, y, r, dx, dy, alpha, soft):
    """One flake, smeared along its motion (half-frame shutter)."""
    ln = math.hypot(dx, dy)
    spr = ASSETS['flake_soft'] if soft else ASSETS['flake']
    ctx.save()
    ctx.translate(x, y)
    if ln > 0.5:
        ctx.rotate(math.atan2(dy, dx))
    ctx.scale((r + ln / 2) / 32, r / 32)
    ctx.translate(-32, -32)
    ctx.set_source_surface(spr, 0, 0)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


SHUTTER = 0.8                          # fraction of a frame each flake smears over


def draw_fp_flakes(ctx, t, n, cam):
    fp, size, ph = PARTICLES['fp']
    f = min(n, fp.shape[0] - 1)
    p, q = fp[f].astype(np.float64), fp[max(f - 1, 0)].astype(np.float64)

    def proj(a):
        yr = a[:, 1] - cam.h
        zc = a[:, 2] * cam.cp + yr * cam.sp
        yc = yr * cam.cp - a[:, 2] * cam.sp
        zc = np.maximum(zc, 1e-3)
        return CX + FOCAL * a[:, 0] / zc, CY - FOCAL * yc / zc, zc

    sx, sy, zc = proj(p)
    px, py, _ = proj(q)
    jumped = (np.abs(p - q) > 1.0).any(1)          # wrapped round the box this frame
    dx = np.where(jumped, 0, (sx - px) * SHUTTER)
    dy = np.where(jumped, 0, (sy - py) * SHUTTER)
    r = np.maximum(FOCAL * size / zc, 0.8)
    vis = ((p[:, 2] > 0.28) & (sx > -80) & (sx < W + 80) & (sy > BAR - 80) & (sy < H - BAR + 80))
    for i in np.nonzero(vis)[0][np.argsort(-zc[vis])]:
        soft = zc[i] < 0.9
        alpha = (0.55 if soft else 0.97) * math.exp(-zc[i] / 16)
        _flake(ctx, sx[i] - dx[i] / 2, sy[i] - dy[i] / 2, r[i], dx[i], dy[i], alpha, soft)


def draw_side(ctx, ts, n):
    cam = side_cam(ts)
    sky(ctx, 640)
    for name, p in [('ridge', RIDGE_P)] + [(r[0], r[1]) for r in ROWS]:
        ctx.set_source_surface(ASSETS[name], -cam * p - 150, 0)
        ctx.paint()
        if name == 'row_c':                         # snow blowing between the far and near trees
            draw_side_flakes(ctx, ts, n, layers=(0,))
    ctx.set_source_surface(ASSETS['ground'], -cam * GROUND_P - 150, 0)
    ctx.paint()

    ball = side_ball(ts)
    # the groove the ball ploughs through fresh snow
    x0 = BALL_X0 + side_cam(WALK_START) - cam
    x1 = ball.x
    if x1 > x0:
        ctx.rectangle(x0, GROUND_Y - 7, x1 - x0, 14)
        g = cairo.LinearGradient(0, GROUND_Y - 7, 0, GROUND_Y + 7)
        g.add_color_stop_rgba(0, *PAL['snow_deep'], 0.0)
        g.add_color_stop_rgba(0.45, *PAL['snow_deep'], 0.55)
        g.add_color_stop_rgba(0.8, 1, 1, 1, 0.35)
        g.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.set_source(g)
        ctx.fill()
    draw_ball(ctx, ball)

    draw_side_flakes(ctx, ts, n, layers=(1,))
    draw_veils(ctx, n, strength=0.8)
    ctx.set_source_surface(ASSETS['fg'], -cam * FG_P - 150, 0)
    ctx.paint()
    draw_side_flakes(ctx, ts, n, layers=(2,))


def side_ball(ts):
    cam = side_cam(ts)
    b = Ball(x=0, ground=GROUND_Y, width=BALL_W, yaw=SIDE_YAW,
             shadow=(0.20, 0.27, 0.40, 0.45), shadow_soft=True)
    tw = ts - WALK_START
    world_x0 = BALL_X0 + side_cam(WALK_START)
    if tw < 0:
        b.x = world_x0 - cam
        return b
    b.x = world_x0 + travel(tw, WALK_DUR, WALK_DIST) - cam
    if tw < WALK_DUR:
        b.sx, b.sy = walk_squash(tw)
        return b
    te = tw - WALK_DUR                              # after the walk
    b.yaw = lerp(SIDE_YAW, 0, smoothstep((te - 0.15) / 0.25))
    b.look_y = 0.07 * smoothstep((te - 0.7) / 0.35)
    blink = te - 1.6
    if 0 <= blink < 0.2:
        b.eye_open = 1 - math.sin(math.pi * blink / 0.2)
    return b


def draw_side_flakes(ctx, ts, n, layers):
    f = min(int(round(ts * FPS)), PARTICLES['side'][0][0].shape[0] - 1)
    for li in layers:
        arr, rad, alpha, depth, par, phl = PARTICLES['side'][li]
        p, q = arr[f], arr[max(f - 1, 0)]
        for i in range(p.shape[0]):
            x, y = p[i]
            if x < -40 or x > W + 40 or y < BAR - 40 or y > H - BAR + 40:
                continue
            dx, dy = (x - q[i][0]) * SHUTTER, (y - q[i][1]) * SHUTTER
            if abs(dx) > 120 or abs(dy) > 120:
                dx = dy = 0
            _flake(ctx, x - dx / 2, y - dy / 2, rad[i], dx, dy, alpha, li == 2)


# ============================================================ frames

def render_frame(n):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    t = n / FPS
    fade_black = fade_white = 0.0
    if t < T_FP:
        draw_fp(ctx, t, n)
        fade_black = 1 - smoothstep(t / 1.2)
        fade_white = smoothstep((t - (T_FP - 0.8)) / 0.8) * 0.97
    else:
        ts = t - T_FP
        draw_side(ctx, ts, n)
        fade_white = (1 - smoothstep(ts / 1.0)) * 0.97
        fade_black = smoothstep((ts - (T_SIDE - 1.0)) / 1.0)
    ASSETS['film'].apply(surf, n, fade_black=fade_black, fade_white=fade_white, white=WHITE)
    surf.flush()
    return bytes(surf.get_data()), n


GRAIN = [2.2]           # film grain strength; finer grain keeps the file small


def _worker_init():
    init_assets()


def main():
    global PARTICLES, FP_WORLD
    args = sys.argv[1:]

    def opt(name, default=None):
        if name in args:
            i = args.index(name)
            v = args[i + 1]
            del args[i:i + 2]
            return v
        return default

    png_dir = opt('--png')
    frames = opt('--frames')
    jobs = int(opt('--jobs', os.cpu_count() or 2))
    crf = int(opt('--crf', 22))
    grain = opt('--grain')
    out = args[0] if args else os.path.join(os.path.dirname(__file__), 'out', 'snow_forest.mp4')

    PARTICLES = build_particles()
    FP_WORLD = build_fp_world()
    if frames:
        a, b = (int(v) for v in frames.split(':'))
        todo = list(range(a, b))
    else:
        todo = list(range(N_FRAMES))
    if png_dir:
        os.makedirs(png_dir, exist_ok=True)
    if grain is not None:
        GRAIN[0] = float(grain)
    # a frame range alone only writes PNGs; give an output path to get a partial video too
    writer = VideoWriter(out, W, H, FPS, crf=crf) if (not frames or args) else None

    ctx_mp = mp.get_context('fork')
    with ctx_mp.Pool(jobs, initializer=_worker_init) as pool:
        for data, n in pool.imap(render_frame, todo, chunksize=2):
            if writer:
                writer.surface.get_data()[:] = data
                writer.surface.mark_dirty()
                writer.write()
            if png_dir:
                s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
                s.get_data()[:] = data
                s.mark_dirty()
                s.write_to_png(os.path.join(png_dir, f'f_{n:04d}.png'))
    if writer:
        writer.close()
        print(f'{out}: {len(todo)} frames, {len(todo) / FPS:.2f} s')


if __name__ == '__main__':
    main()
