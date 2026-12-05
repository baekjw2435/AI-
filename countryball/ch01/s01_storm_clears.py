"""Chapter 1, scene 1: the storm clears (20 s).

Follows the procession clip, which fades to black: the blizzard thins and lifts, and the
line walks out of the last trees into open forest-steppe at dawn. The snow there is thin
and wind-scoured, with dry grass and wormwood showing through. There are groves of spruce,
pine, bare larch and birch, low hills, and far snowy ranges under a big sky.
The head of the line stops just out of the wood and looks round: across the plain, then
back at the others coming out of the trees. The line stops behind it, one ball after
another, and walks on again the same way. The balls behind glance round as they come out.
Once a ball is out in the open, its worried eyes relax; as the sky clears, some look up,
and some look ahead at the sun.
Caption: 약 2만 년 전 · 마지막 빙하기.

    python ch01/s01_storm_clears.py [out.mp4] [--stills 1,6.5,13.5] [--every 3] [--jobs N] [--crf N]
"""

import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import cairocffi as cairo

from cbkit import (Ball, draw_ball, lerp, smoothstep, walk_squash, SIDE_YAW, WALK_PERIOD,
                   WALK_SPEED_BALL_WIDTHS)
from scenery import FilmLook, veil_sprite, draw_tiled, surface, mix, blur_surface, fog_over
from steppe import (DAWN, STORM, terrain, mountains, ridge, make_sprites, draw_tree, groves,
                    snow_foot, pick, CloudDeck, paint_layer)
from weather import Snowfall
from captions import caption_block
from runner import run

W, H, FPS, BAR = 1920, 1080, 30, 108
DUR = 20.0
N_FRAMES = round(DUR * FPS)

BALL_W = 96                       # a wide shot: the land is the subject
GROUND_Y = 868
MARCH_V = WALK_SPEED_BALL_WIDTHS * BALL_W
GAP = 1.5 * BALL_W
CAM_V = 32.0                      # slow pan to the right (ground-layer px/s)
CAM_END = CAM_V * DUR
EDGE_X = 400                      # where the forest ends, in ground coordinates (screen x at t = 0)
SUN = (1500, 600)
MARGIN = 200

PAR = {'mount': 0.03, 'hills_far': 0.10, 'hills_mid': 0.28, 'ground': 1.0, 'edge': 1.0, 'fg': 1.45}
STORM_HAZE = {'mount': 1.0, 'hills_far': 0.92, 'hills_mid': 0.72, 'ground': 0.40, 'edge': 0.28}
CAPTION = ((9.6, 16.6), [('약 2만 년 전', 66), ('마지막 빙하기', 40)])

# the head of the line stops just out of the wood to look round; each ball behind stops,
# and walks on again, STOP_WAVE after the one ahead of it (so the gaps close a little)
STOP = (4.4, 6.95)
STOP_RAMP = 0.15
STOP_WAVE = 0.12
TT = np.arange(0.0, DUR + 0.5, 1 / (FPS * 8))   # time grid for each ball's walk clock

# head turns: keyframes of (seconds from the start of the turn, yaw, eyes lifted by)
LOOK_ROUND = [(0.2, SIDE_YAW, 0.0), (0.55, 26, 0.035), (0.9, 26, 0.035), (1.3, -18, 0.02),
              (1.45, -18, 0.02), (1.8, -78, 0.0), (2.2, -78, 0.0), (2.5, SIDE_YAW, 0.0)]
WAIT_GLANCE = [(0.5, SIDE_YAW, 0.0), (0.85, 12, 0.02), (1.5, 12, 0.02), (1.85, SIDE_YAW, 0.0)]
GLANCES = {
    'front': [(0, SIDE_YAW, 0.0), (0.35, 14, 0.02), (1.0, 14, 0.02), (1.35, SIDE_YAW, 0.0)],
    'back': [(0, SIDE_YAW, 0.0), (0.35, -45, 0.0), (0.85, -45, 0.0), (1.2, SIDE_YAW, 0.0)],
    'scan': [(0, SIDE_YAW, 0.0), (0.4, 20, 0.03), (0.8, 20, 0.03), (1.25, -30, 0.01),
             (1.55, -30, 0.01), (1.95, SIDE_YAW, 0.0)],
    'up': [(0, SIDE_YAW, 0.0), (0.4, SIDE_YAW, 0.085), (1.8, SIDE_YAW, 0.085), (2.3, SIDE_YAW, 0.0)],
    'sun': [(0, SIDE_YAW, 0.0), (0.5, 80, 0.045), (2.0, 80, 0.045), (2.5, SIDE_YAW, 0.0)],
}


def clear(t):
    """0 in the storm, 1 once it has passed."""
    return smoothstep((t - 1.5) / 9.0)


def density(t):
    return lerp(1.0, 0.035, smoothstep((t - 0.8) / 8.5))


def cam(t):
    return CAM_V * t


def layer_x(name, t):
    return -cam(t) * PAR[name] - MARGIN


A = {}                            # assets, built once before the workers fork


# ============================================================ building the set

def build():
    sp = make_sprites()
    A['sprites'] = sp
    rnd = random.Random(11)

    def width(p):
        return int(W + CAM_END * p + 2 * MARGIN)

    A['mount'] = mountains(width(PAR['mount']), seed=5, base=602, amp=60, haze=0.5)

    # far hills: little clumps of trees on the skyline
    w = width(PAR['hills_far'])
    y = ridge(rnd, 648, 16, (380, 150, 60))
    s = terrain(w, y, seed=6, band=40, bare=0.35, patch=(150, 18), haze=0.42, sun=0.8)
    ctx = cairo.Context(s)
    for by, x, h, kind, k in groves(rnd, w, y, n=30, spread=36, height=(12, 30), depth=(0, 6), clump=(4, 14)):
        draw_tree(ctx, sp, kind, k, x, by + 2, h)
    fog_over(ctx, DAWN['haze'], 0.40)
    A['hills_far'] = s

    # mid hills: groves, and on the left the wood the line came out of
    w = width(PAR['hills_mid'])
    y = ridge(rnd, 716, 24, (460, 190, 70))
    s = terrain(w, y, seed=7, band=60, bare=0.42, patch=(220, 30), haze=0.16)
    ctx = cairo.Context(s)
    items = groves(rnd, w, y, n=13, spread=55, height=(46, 130), depth=(0, 28), clump=(4, 12),
                   avoid=((0, MARGIN + 560),))
    for _ in range(90):                                     # dense wood, thinning to the right
        x = MARGIN + 600 * rnd.random() ** 0.7 - 120
        dd = rnd.uniform(0, 34)
        kind = 'spruce' if rnd.random() < 0.7 else pick(rnd)
        items.append((y(x) + dd, x, rnd.uniform(90, 170) * (1 + dd / 300), kind, rnd.randrange(12)))
    for by, x, h, kind, k in sorted(items):
        draw_tree(ctx, sp, kind, k, x, by + 2, h)
        snow_foot(ctx, x, by + 3, h * 0.12, h * 0.025)
    fog_over(ctx, DAWN['haze'], 0.14)
    A['hills_mid'] = s

    build_ground(width(PAR['ground']), sp, rnd)
    build_edge(width(PAR['edge']), sp, rnd)
    build_fg(width(PAR['fg']), sp, rnd)
    build_trail(width(PAR['ground']))

    A['clouds'] = CloudDeck(W + 200, BAR - 20, 660, seed=3)
    A['veil'] = [veil_sprite(1, density=0.5), veil_sprite(2, density=0.42)]
    A['drift'] = veil_sprite(3, w=2048, h=256, density=0.55)
    A['snow'] = Snowfall(
        W, H, BAR, N_FRAMES, FPS,
        layers=[dict(count=2400, r=(1.2, 2.4), alpha=0.62, depth=0.55, par=0.30),
                dict(count=1200, r=(2.6, 4.8), alpha=0.92, depth=0.80, par=0.70),
                dict(count=200, r=(7.0, 15.0), alpha=0.78, depth=1.30, par=1.60, soft=True)],
        wind=lambda t: 560 * lerp(1.0, 0.25, clear(t)),
        fall=lambda t: 1000 * lerp(1.0, 0.5, clear(t)),
        swirl_amp=lambda t: 95 * lerp(1.0, 0.4, clear(t)),
        cam_v=lambda t: CAM_V)
    wind, acc = [], 0.0
    for f in range(N_FRAMES + 1):
        wind.append(acc)
        acc += lerp(1.0, 0.25, clear(f / FPS)) / FPS
    A['wind'] = wind
    A['glitter'] = build_glitter()
    A['film'] = FilmLook(W, H, bar=BAR, grain=2.2, vignette=0.38, tint=(1.02, 1.0, 0.98))
    A['balls'] = build_balls()


def gx(X):
    """Ground coordinate -> pixel in the ground-layer surfaces."""
    return X + MARGIN


def build_ground(width, sp, rnd):
    y = ridge(rnd, 808, 8, (300, 120, 40))
    s = terrain(width, y, seed=8, band=90, bare=0.40, patch=(260, 26), sage=0.45, streak=(1.0, 5.0))
    ctx = cairo.Context(s)
    items = []
    # the wood behind the path on the left
    for _ in range(26):
        X = rnd.uniform(-MARGIN, EDGE_X - 10)
        by = rnd.uniform(y(gx(X)) + 4, GROUND_Y - 22)
        kind = 'spruce' if rnd.random() < 0.7 else rnd.choice(('birch', 'pine'))
        items.append((by, gx(X), rnd.uniform(320, 560) * (by - 700) / 140, kind, rnd.randrange(12)))
    # a few trees standing alone on the open ground (landmarks during the pan)
    for X, by, h, kind, k in ((1180, 822, 430, 'pine', 1), (1730, 826, 380, 'birch', 0),
                              (1772, 818, 330, 'birch', 2), (2290, 816, 390, 'larch', 0),
                              (2420, 820, 300, 'spruce', 3)):
        items.append((by, gx(X), h, kind, k))
    for by, x, h, kind, k in sorted(items):
        draw_tree(ctx, sp, kind, k, x, by, h)
        snow_foot(ctx, x, by + 4, h * 0.13, h * 0.028)
    # dry grass and wormwood through the thin snow, bigger nearer the camera
    clumps = []
    for _ in range(int(width / 7)):
        x = rnd.uniform(0, width)
        yy = y(x) + (H - y(x)) * rnd.random() ** 1.4
        if abs(yy - GROUND_Y) < 18:
            continue                                         # leave the line's path clear
        clumps.append((yy, x))
    for yy, x in sorted(clumps):
        k = 0.35 + 1.0 * (yy - 800) / 200
        if rnd.random() < 0.6:
            spr = sp['tuft'][rnd.randrange(len(sp['tuft']))]
            ctx.save()
            ctx.translate(x, yy)
            ctx.scale(k * 0.55, k * 0.55)
            ctx.set_source_surface(spr, -spr.get_width() * 0.4, -spr.get_height())
            ctx.paint()
            ctx.restore()
        else:
            spr = sp['sage'][rnd.randrange(len(sp['sage']))]
            ctx.save()
            ctx.translate(x, yy)
            ctx.scale(k * 0.5, k * 0.5)
            ctx.set_source_surface(spr, -spr.get_width() / 2, -spr.get_height())
            ctx.paint()
            ctx.restore()
    # stones, half buried
    for _ in range(int(width / 120)):
        x = rnd.uniform(0, width)
        yy = rnd.uniform(840, H - BAR + 10)
        if abs(yy - GROUND_Y) < 36:
            continue
        r = rnd.uniform(10, 26) * (0.5 + (yy - 800) / 260)
        ctx.save()
        ctx.translate(x, yy)
        ctx.scale(r, r * 0.6)
        ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.close_path()
        g = cairo.LinearGradient(x - r, 0, x + r, 0)
        g.add_color_stop_rgb(0, *mix(DAWN['stone'], (0.1, 0.1, 0.15), 0.4))
        g.add_color_stop_rgb(1, *mix(DAWN['stone'], DAWN['grass_lit'], 0.3))
        ctx.set_source(g)
        ctx.fill()
        snow_foot(ctx, x - r * 0.1, yy - r * 0.35, r * 0.8, r * 0.32)
    A['ground'] = s


def build_edge(width, sp, rnd):
    """Big trees of the wood's edge standing in front of the path, so the line walks
    out from behind them."""
    s = surface(width, H)
    ctx = cairo.Context(s)
    items = []
    for X, by, h, kind, k in ((-150, 1010, 980, 'spruce', 0), (20, 990, 900, 'spruce', 4),
                              (140, 1030, 760, 'birch', 1), (235, 975, 880, 'spruce', 2),
                              (330, 1000, 720, 'spruce', 5), (-60, 965, 700, 'birch', 0)):
        items.append((by, gx(X), h, kind, k))
    for by, x, h, kind, k in sorted(items):
        draw_tree(ctx, sp, kind, k, x, by, h)
        snow_foot(ctx, x, by + 6, h * 0.16, h * 0.035)
    fog_over(ctx, DAWN['snow_deep'], 0.10)
    A['edge'] = s


def build_fg(width, sp, rnd):
    """Out-of-focus grass along the bottom edge."""
    s = surface(width, H)
    ctx = cairo.Context(s)
    for _ in range(int(width / 150)):                     # kept below the line's feet
        x = rnd.uniform(0, width)
        spr = sp['tuft'][rnd.randrange(len(sp['tuft']))]
        k = rnd.uniform(0.7, 0.95)
        ctx.save()
        ctx.translate(x, rnd.uniform(1030, 1060))
        ctx.scale(k, k)
        ctx.set_source_surface(spr, -spr.get_width() * 0.4, -spr.get_height())
        ctx.paint()
        ctx.restore()
    fog_over(ctx, mix(DAWN['grass_dark'], DAWN['snow_deep'], 0.5), 0.35)
    A['fg'] = blur_surface(s, 6)


def build_trail(width):
    """The trough the line tramples into the thin snow, revealed up to the head of the line."""
    s = surface(width, H)
    ctx = cairo.Context(s)
    xs = list(range(-10, width + 12, 6))

    def edge(x, base, a, f):
        return base + a * (math.sin(x / 57 + f) + 0.6 * math.sin(x / 23 + 2 * f) + 0.3 * math.sin(x / 9 + f))
    top = [edge(x, GROUND_Y - 8, 1.6, 0.4) for x in xs]
    bot = [edge(x, GROUND_Y + 8, 1.4, 1.9) for x in xs]
    ctx.move_to(xs[0], top[0])
    for x, yy in zip(xs, top):
        ctx.line_to(x, yy)
    for x, yy in zip(reversed(xs), reversed(bot)):
        ctx.line_to(x, yy)
    ctx.close_path()
    g = cairo.LinearGradient(0, GROUND_Y - 10, 0, GROUND_Y + 10)
    g.add_color_stop_rgba(0, *DAWN['snow_deep'], 0)
    g.add_color_stop_rgba(0.45, *DAWN['snow_deep'], 0.30)
    g.add_color_stop_rgba(0.75, *DAWN['grass_dark'], 0.18)
    g.add_color_stop_rgba(1, *DAWN['snow_deep'], 0)
    ctx.set_source(g)
    ctx.fill()
    for x, yy in zip(xs, bot):
        (ctx.move_to if x == xs[0] else ctx.line_to)(x, yy - 1.5)
    ctx.set_source_rgba(1, 0.96, 0.92, 0.22)
    ctx.set_line_width(2)
    ctx.stroke()
    A['trail'] = s


def _ease(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


def build_balls():
    rnd = random.Random(23)
    head0 = EDGE_X - 60 - MARCH_V * 2.2                     # the head steps out at t = 2.2 s
    dt = TT[1] - TT[0]
    out, x = [], head0
    for k in range(26):
        a, b = STOP[0] + k * STOP_WAVE, STOP[1] + k * STOP_WAVE
        halt = _ease((TT - a) / STOP_RAMP) * (1 - _ease((TT - b) / STOP_RAMP))
        clock = TT - np.concatenate([[0.0], np.cumsum((halt[1:] + halt[:-1]) / 2 * dt)])
        m = dict(x0=x, phase=rnd.uniform(0, WALK_PERIOD), size=rnd.uniform(0.93, 1.06),
                 look=rnd.uniform(-0.03, 0.015), halt=halt, clock=clock, stop=(a, b), turns=[])
        blinks, tb = [], rnd.uniform(0.5, 3.0)
        while tb < DUR:
            blinks.append(tb)
            tb += rnd.uniform(2.4, 4.8)
        if k == 0:                                           # looking round the plain
            turn(m, a, LOOK_ROUND)
            tb = a + 1.62                                     # a blink as the head swings back
            blinks = sorted([v for v in blinks if abs(v - tb) > 0.6] + [tb])
        elif k == 1:                                         # waiting behind it, a look out
            turn(m, a, WAIT_GLANCE)
        elif rnd.random() < 0.6:                             # a glance round on coming out
            kind = rnd.choices(('front', 'back', 'scan'), (0.4, 0.3, 0.3))[0]
            t0 = time_at(m, EDGE_X + rnd.uniform(90, 320))
            if t0 < DUR - 2.0:
                turn(m, t0, GLANCES[kind])
        if rnd.random() < 0.7:                               # the sky opening: once out in
            keys = GLANCES[rnd.choice(('up', 'sun'))]         # the open, up or to the sun
            lo = max(10.0, time_at(m, EDGE_X + 300))
            hi = 16.8 - keys[-1][0]
            for _ in range(4):
                if hi <= lo or turn(m, rnd.uniform(lo, hi), keys):
                    break
        m['blinks'] = blinks
        out.append(m)
        x -= GAP * rnd.uniform(0.9, 1.1)
    return out


def turn(m, t0, keys):
    """Add a head turn unless it would overlap one the ball already has."""
    t1 = t0 + keys[-1][0]
    if any(t0 < e1 + 0.4 and t1 > e0 - 0.4 for e0, e1, _ in m['turns']):
        return False
    m['turns'].append((t0, t1, keys))
    return True


def pos(m, t):
    """Ground x of a ball at time t."""
    return m['x0'] + MARCH_V * float(np.interp(t, TT, m['clock']))


def time_at(m, X):
    """When a ball reaches ground x X."""
    return float(np.interp((X - m['x0']) / MARCH_V, m['clock'], TT))


def head_pose(m, t):
    """(yaw, eye lift) of a ball at time t."""
    for t0, t1, keys in m['turns']:
        u = t - t0
        if keys[0][0] <= u <= keys[-1][0]:
            for (u0, y0, l0), (u1, y1, l1) in zip(keys, keys[1:]):
                if u <= u1:
                    k = smoothstep((u - u0) / (u1 - u0))
                    return lerp(y0, y1, k), lerp(l0, l1, k)
    return SIDE_YAW, 0.0


def build_glitter():
    """Ice crystals catching the low sun once the sky has cleared."""
    rng = np.random.default_rng(4)
    n = 260
    return dict(x=rng.uniform(600, 2100, n), y=rng.uniform(200, 940, n), ph=rng.uniform(0, 1, n),
                fq=rng.uniform(0.25, 0.7, n), r=rng.uniform(1.0, 2.6, n), star=rng.random(n) < 0.18)


# ============================================================ drawing

def draw_sky(ctx, t, c):
    top = mix(STORM['sky_top'], DAWN['sky_top'], c)
    mid = mix(mix(STORM['sky_top'], STORM['sky_bot'], 0.55), DAWN['sky_mid'], c)
    low = mix(STORM['sky_bot'], DAWN['sky_low'], c)
    g = cairo.LinearGradient(0, BAR, 0, 690)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(0.5, *mid)
    g.add_color_stop_rgb(1, *low)
    ctx.set_source(g)
    ctx.paint()
    if c <= 0.01:
        return
    sx, sy = SUN
    ctx.save()                                               # warm horizon round the sun
    ctx.translate(sx, sy)
    ctx.scale(1.0, 0.42)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1100)
    g.add_color_stop_rgba(0, *DAWN['sky_warm'], 0.9 * c)
    g.add_color_stop_rgba(0.45, *DAWN['sky_warm'], 0.35 * c)
    g.add_color_stop_rgba(1, *DAWN['sky_warm'], 0)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()
    g = cairo.RadialGradient(sx, sy, 0, sx, sy, 260)          # the sun itself, just above the hills
    g.add_color_stop_rgba(0, *DAWN['sun'], c)
    g.add_color_stop_rgba(0.1, *DAWN['sun'], c)
    g.add_color_stop_rgba(0.14, *DAWN['sun_glow'], 0.75 * c)
    g.add_color_stop_rgba(1, *DAWN['sun_glow'], 0)
    ctx.set_source(g)
    ctx.paint()


def draw_clouds(ctx, t, c):
    cover = lerp(1.0, 0.12, smoothstep((t - 1.0) / 8.5))
    deck = A['clouds']
    deck.draw(ctx, deck.render(-14 * t, cover, SUN, c, 1 - c, lift_right=0.9 * c))
    if c > 0.01:                                             # sunlight bleeding over the cloud edges
        sx, sy = SUN
        g = cairo.RadialGradient(sx, sy, 0, sx, sy, 520)
        g.add_color_stop_rgba(0, *DAWN['sun_glow'], 0.35 * c)
        g.add_color_stop_rgba(1, *DAWN['sun_glow'], 0)
        ctx.set_source(g)
        ctx.paint()


def balls_at(t):
    out = []
    for m in A['balls']:
        X = pos(m, t)
        x = X - cam(t)
        w = BALL_W * m['size']
        if x < -w or x > W + w:
            continue
        yaw, lift = head_pose(m, t)
        b = Ball(x=x, ground=GROUND_Y, width=w, yaw=yaw, look_y=m['look'] + lift,
                 shadow=(0.30, 0.34, 0.48, 0.38), shadow_soft=True)
        # the stride follows the ball's own walk clock and dies away while it stands
        moving = 1 - float(np.interp(t, TT, m['halt']))
        sx, sy = walk_squash(float(np.interp(t, TT, m['clock'])) + m['phase'])
        b.sx, b.sy = 1 + (sx - 1) * moving, 1 + (sy - 1) * moving
        u = t - (m['stop'][0] + STOP_RAMP)                   # a little settle on stopping
        if 0 < u < 0.3:
            e = 0.03 * math.sin(math.pi * u / 0.3)
            b.sx, b.sy = b.sx + e, b.sy - e
        # out of the wood and out of the storm, the worry goes
        b.worry = 1 - smoothstep((X - EDGE_X - 40) / 380) * smoothstep((t - 2.5) / 4.0)
        for tb in m['blinks']:
            if 0 <= t - tb < 0.2:
                b.eye_open = 1 - math.sin(math.pi * (t - tb) / 0.2)
        out.append(b)
    return out


def draw_veils(ctx, n, t, c):
    wind = A['wind'][min(n, len(A['wind']) - 1)]
    a = 0.42 * (1 - smoothstep((t - 0.5) / 7.0))
    v0, v1 = A['veil']
    if a > 0.004:
        draw_tiled(ctx, v0, wind * 900, BAR - 60, 820, a)
        draw_tiled(ctx, v1, wind * 1500 + 700, 300, 760, a * 0.8)
    # snow still blowing low along the ground (a dry, windy steppe)
    draw_tiled(ctx, A['drift'], wind * 1300 - cam(t), GROUND_Y - 150, 210, 0.16 + 0.34 * (1 - c), width_scale=1.4)


def draw_glitter(ctx, t, c):
    k = smoothstep((c - 0.6) / 0.4)
    if k <= 0:
        return
    G = A['glitter']
    x = G['x'] - cam(t) * 0.5 + 6 * t
    y = G['y'] + 9 * t
    tw = np.maximum(0, np.sin(2 * np.pi * (G['fq'] * t + G['ph']))) ** 10
    sx, sy = SUN
    near = np.exp(-(((x - sx) / 900) ** 2 + ((y - sy) / 500) ** 2))
    a = k * tw * (0.35 + 0.65 * near)
    for i in np.nonzero(a > 0.02)[0]:
        r = G['r'][i]
        g = cairo.RadialGradient(x[i], y[i], 0, x[i], y[i], r * 2.5)
        g.add_color_stop_rgba(0, 1, 0.97, 0.9, a[i])
        g.add_color_stop_rgba(1, 1, 0.97, 0.9, 0)
        ctx.set_source(g)
        ctx.arc(x[i], y[i], r * 2.5, 0, 2 * math.pi)
        ctx.fill()
        if G['star'][i]:
            ctx.set_source_rgba(1, 0.97, 0.9, 0.6 * a[i])
            ctx.set_line_width(0.8)
            for dx, dy in ((r * 5, 0), (0, r * 5)):
                ctx.move_to(x[i] - dx, y[i] - dy)
                ctx.line_to(x[i] + dx, y[i] + dy)
            ctx.stroke()


def render_frame(n):
    t = n / FPS
    c = clear(t)
    dens = density(t)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    haze = 1 - c

    draw_sky(ctx, t, c)
    draw_clouds(ctx, t, c)
    for name in ('mount', 'hills_far'):
        paint_layer(ctx, A[name], layer_x(name, t), STORM['fog'], STORM_HAZE[name] * haze)
    A['snow'].draw(ctx, n, 0, dens)
    paint_layer(ctx, A['hills_mid'], layer_x('hills_mid', t), STORM['fog'], STORM_HAZE['hills_mid'] * haze)
    paint_layer(ctx, A['ground'], layer_x('ground', t), STORM['fog'], STORM_HAZE['ground'] * haze)

    # the trampled trail, up to the head of the line
    head = pos(A['balls'][0], t)
    ctx.save()
    ctx.rectangle(0, 0, head - cam(t), H)
    ctx.clip()
    ctx.set_source_surface(A['trail'], layer_x('ground', t), 0)
    ctx.paint_with_alpha(1 - 0.5 * haze)
    ctx.restore()

    balls = balls_at(t)
    if balls:
        ctx.save()
        ctx.push_group()
        for b in balls:
            draw_ball(ctx, b)
        fog_over(ctx, STORM['fog'], 0.36 * haze)
        ctx.pop_group_to_source()
        ctx.paint()
        ctx.restore()

    A['snow'].draw(ctx, n, 1, dens)
    draw_veils(ctx, n, t, c)
    paint_layer(ctx, A['edge'], layer_x('edge', t), STORM['fog'], STORM_HAZE['edge'] * haze)
    ctx.set_source_surface(A['fg'], layer_x('fg', t), 0)
    ctx.paint()
    A['snow'].draw(ctx, n, 2, dens)
    draw_glitter(ctx, t, c)

    (t0, t1), lines = CAPTION
    a = smoothstep((t - t0) / 1.2) * (1 - smoothstep((t - (t1 - 1.2)) / 1.2))
    if a > 0:
        caption_block(ctx, lines, 150, 205, a)

    A['film'].apply(surf, n)
    surf.flush()
    return bytes(surf.get_data()), n


if __name__ == '__main__':
    run('ch01_s01', render_frame, N_FRAMES, FPS, W, H, build=build)
