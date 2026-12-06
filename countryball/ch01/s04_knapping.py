"""Chapter 1, scene 4: the knapping floor (40 s).

The next day on the same terrace of the upper Namhan River. The camp has become a
workshop: balls sit at flat anvil stones and knap the dark shale, flakes flying at every
blow. Shots:

  0.0- 8.6  medium: one ball strikes a shale core on its anvil with a hammerstone; each
            blow takes a flake off (a scar on the core, a chip on the snow); it lifts the
            core, turns it over, looks, and goes on.
  8.6-15.0  close: a wedge-shaped microblade core gripped in a wooden holder; an antler
            presser bears down on its edge, and a microblade snaps off and lands in a row
            on a scrap of hide.
 15.0-25.0  two balls: one trims the base of a long blade into a tang with light taps; the
            other brings a spear shaft, the tang goes into its slotted end and sinew is
            wound round it; the spear stands up beside its maker, who bounces once.
 25.0-34.4  wide: knapping at anvils all over the terrace, old knapping places left as
            scatters of debris; two balls bring a slab of shale along the gravel bank from
            downstream (right) and up onto the terrace.
 34.4-40.0  the same wide at dusk (a dissolve): fewer at work, debris glinting; caption.

Facts (plan/ch01_research.json and the scene 4 check): 수양개 Locality I, about 20,000
years ago, about 50 knapping places round anvil stones, shale brought from about 1.5 km
downstream, many microblade cores and tanged points. Tanged points were spear heads.
How microblades were pressed off and how points were hafted is general Upper Paleolithic
practice shown as an assumption, not something found at Suyanggae.

    python ch01/s04_knapping.py [out.mp4] [--stills 4,11,20,29,37] [--jobs N]
"""

import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import cairocffi as cairo

from cbkit import smoothstep, clamp01, SIDE_YAW
from scenery import FilmLook, mix, hexrgb, fog_over
import riverside as RS
from riverside import Dolly, DIST, OX, OY, YH, BRINK
from captions import draw_text
from runner import run
import camview as CV
import stonetools as T
from actors import Actor, bw, ease, yaw_towards, draw_actor_ball, carried_at
import ch01.s03_river_camp as S3

W, H, FPS, BAR = 1920, 1080, 30, 108
DUR = 40.0
N_FRAMES = round(DUR * FPS)

SHOT_T = {'k1': (0.0, 8.6), 'mb': (8.6, 15.0), 'sp': (15.0, 25.0), 'wide': (25.0, 40.0)}
DISSOLVE = (33.9, 34.9)          # the day wide dissolves into the same wide at dusk
CAPTION = (35.3, 39.3)
FADE_IN = (0.0, 1.0)
FADE_OUT = (39.0, 40.0)

HEARTH = S3.HEARTH
DUSK_TINT = S3.DUSK_TINT
GRADE = S3.GRADE

# ============================================================ the workshop's layout

# anvil spots (base x, ground line), each with its knapper
STATIONS = {
    'W1': dict(anvil=(1085, 1012), seed=1, ball='K1', kind='hard', side=1),
    'W2': dict(anvil=(700, 1020), seed=2, ball='K2', kind='press', side=1),
    'W3': dict(anvil=(1478, 1046), seed=3, ball='K3', kind='spear', side=1),
    'W5': dict(anvil=(205, 996), seed=5, ball='K5', kind='hard', side=1),
    'W6': dict(anvil=(1702, 964), seed=6, ball='K6', kind='hard', side=1),
    'W7': dict(anvil=(612, 870), seed=7, ball='K7', kind='hard', side=1),
    'W8': dict(anvil=(1150, 872), seed=8, ball='K8', kind='hard', side=1),
}
# old knapping places: debris on the snow, some with their anvil left behind
OLD = [(330, 1055, True), (860, 1062, False), (1300, 962, True), (1880, 1052, False),
       (2110, 990, True), (-90, 960, False), (790, 900, False), (1020, 862, True),
       (1960, 1090, False), (40, 1080, True), (1600, 1088, False), (470, 1000, False)]
SLAB_SPOT = (1628, 992)


def knapper_spot(st):
    ax, ag = st['anvil']
    D = bw(ag)
    return ax + st['side'] * 0.62 * D, ag - 8


# ============================================================ projection

class PJ:
    """The projection things are drawn for: None is the painted wide (base coordinates),
    else a camview.View."""
    view = None


def flat(x, g):
    return PJ.view.flat(x, g) if PJ.view is not None else (g - YH) / 900.0


# ============================================================ stations: blows and flakes

def strike_times(seed, t0, t1, period, pauses=True):
    rnd = random.Random(seed)
    out, t = [], t0 + rnd.uniform(0, period)
    n = 0
    while t < t1:
        out.append(t)
        n += 1
        t += period * rnd.uniform(0.85, 1.2)
        if pauses and n % rnd.randint(5, 7) == 0:
            t += rnd.uniform(1.2, 2.4)
    return out


K1_STRIKES = [1.55, 2.65, 3.75, 6.15, 7.25, 8.35]
K1_TURN = (4.45, 5.55)           # lifts the core, turns it over, sets it down


class Station:
    def __init__(self, key, anvil, seed, ball, kind, side):
        self.key, self.anvil, self.seed, self.ball, self.kind, self.side = key, anvil, seed, ball, kind, side
        ax, ag = anvil
        self.D = bw(ag)
        self.ty = T.anvil_top(ax, ag, self.D, seed)
        self.core = T.Core(seed * 7 + 1)
        rnd = random.Random(seed * 13)
        if key == 'W1':
            st = K1_STRIKES + strike_times(seed, 9.0, 40.0, 1.15)
        elif kind == 'hard':
            st = strike_times(seed, 0.0, 40.0, rnd.uniform(0.95, 1.35))
        else:
            st = []
        self.strikes = st
        # each blow takes its scallop at an angle on the far side from the knapper,
        # in the core's own frame (it may have been turned over since)
        self.bites_world = [(-math.pi + 0.55 + rnd.uniform(-0.3, 0.35)) if side > 0 else (-0.55 + rnd.uniform(-0.35, 0.3))
                            for _ in st]
        for i, tb in enumerate(st):
            a = self.core_angle(tb)
            self.core.bites.append(self.core.bite_at(self.bites_world[i] - a,
                                                     depth=rnd.uniform(0.045, 0.07), r=rnd.uniform(0.07, 0.1)))
        self.debris = T.debris(seed * 5 + 3, 46 if key in ('W1', 'W2', 'W3') else 30, 0.75, self.D, 1.0)

    def core_angle(self, t):
        if self.key == 'W1':
            return math.pi * ease(t, K1_TURN[0] + 0.25, K1_TURN[1] - 0.3)
        return 0.0

    def core_pos(self, t):
        ax, ag = self.anvil
        D = self.D
        x, y = ax - self.side * 0.04 * D, self.ty - 0.105 * D
        if self.key == 'W1':
            lift = ease(t, K1_TURN[0], K1_TURN[0] + 0.3) * (1 - ease(t, K1_TURN[1] - 0.3, K1_TURN[1]))
            y -= lift * 0.2 * D
            x += lift * self.side * 0.05 * D
        # jolt at each blow
        k = self.last_strike(t)
        if k is not None:
            age = t - self.strikes[k]
            y += 0.012 * D * math.exp(-age * 30) * math.sin(age * 90)
        return x, y

    def last_strike(self, t):
        k = None
        for i, tb in enumerate(self.strikes):
            if tb <= t:
                k = i
            else:
                break
        return k

    def n_bites(self, t):
        k = self.last_strike(t)
        return 0 if k is None else min(k + 1, 9)

    def impact(self, i):
        """Where blow i lands (on the core's outline) and the core then."""
        tb = self.strikes[i]
        cx, cy = self.core_pos(tb - 1e-3)
        a = self.core_angle(tb)
        bx, by, r = self.core.bites[i]
        # the point of the outline nearest the scallop's centre
        ang = math.atan2(by, bx)
        px, py = self.core.point_on(self.bites_world[i] - a, cx, cy, self.D, a)
        return px, py

    def hammer(self, t):
        """(x, y, angle) of the hammerstone."""
        D, s = self.D, self.side
        cx, cy = self.core_pos(t)
        rest = (cx + s * 0.34 * D, cy - 0.16 * D + 0.015 * D * math.sin(t * 2.1 + self.seed))
        up = (cx + s * 0.3 * D, cy - 0.62 * D)
        k = None
        for i, tb in enumerate(self.strikes):
            if tb - 0.62 <= t <= tb + 0.42:
                k = i
                break
        if k is None:
            return rest[0], rest[1], 0.25 * s
        tb = self.strikes[k]
        ix, iy = self.impact(k)
        hit = (ix + s * 0.07 * D, iy - 0.115 * D)
        if t < tb - 0.14:
            u = smoothstep((t - tb + 0.62) / 0.48)
            x = rest[0] + (up[0] - rest[0]) * u
            y = rest[1] + (up[1] - rest[1]) * u - math.sin(math.pi * u) * 0.05 * D
            return x, y, 0.25 * s - 0.55 * s * u
        if t < tb:
            u = ((t - tb + 0.14) / 0.14) ** 2
            return up[0] + (hit[0] - up[0]) * u, up[1] + (hit[1] - up[1]) * u, -0.3 * s + 0.3 * s * u
        u = smoothstep((t - tb) / 0.42)
        bounce = math.sin(math.pi * min(1.0, (t - tb) / 0.18)) * 0.06 * D
        return hit[0] + (rest[0] - hit[0]) * u, hit[1] + (rest[1] - hit[1]) * u - bounce, 0.25 * s * u

    def lean(self, t):
        """How far the knapper leans into the blow, 0..1."""
        k = 0.0
        for tb in self.strikes:
            d = t - tb
            if -0.2 < d < 0.45:
                k = max(k, smoothstep((d + 0.2) / 0.2) if d < 0 else 1 - smoothstep(d / 0.45))
        return k

    def flakes(self, t, landed_only=False):
        """Flakes from each blow: [(x, y, angle, seed, size, landed)]."""
        out = []
        D, s = self.D, self.side
        ax, ag = self.anvil
        for i, tb in enumerate(self.strikes):
            if tb > t:
                break
            age = t - tb
            if self.key != 'W1' and age > 0.8:
                continue
            ix, iy = self.impact(i)
            rnd = random.Random(self.seed * 1000 + i)
            for j in range(3):
                size = 0.055 if j == 0 else rnd.uniform(0.02, 0.03)
                vx = -s * rnd.uniform(0.9, 1.6) * D * (1.0 if j == 0 else 1.4)
                vy = -rnd.uniform(0.7, 1.2) * D
                g = 7.5 * D
                land_y = ag + rnd.uniform(-0.02, 0.1) * D
                # time to fall from iy to land_y
                a_, b_, c_ = 0.5 * g, vy, iy - land_y
                tl = (-b_ + math.sqrt(max(b_ * b_ - 4 * a_ * c_, 0))) / (2 * a_)
                spin = rnd.uniform(8, 16) * (1 if j % 2 else -1)
                if age < tl:
                    if landed_only:
                        continue
                    out.append((ix + vx * age, iy + vy * age + 0.5 * g * age * age, spin * age, i * 7 + j, size, False))
                else:
                    if self.key != 'W1':
                        continue
                    out.append((ix + vx * tl, land_y, spin * tl, i * 7 + j, size, True))
        return out


# microblades (W2): presses, the row on the hide
MB_PRESSES = [9.75, 11.35, 12.95]
MB_ROW0 = 4                       # microblades already in the row when the shot starts


def mb_presses():
    return MB_PRESSES + [t for t in strike_times(22, 16.0, 40.0, 2.4, pauses=False)]


def mb_geom(st):
    ax, ag = st.anvil
    D = st.D
    x0, y0 = ax - 0.14 * D, st.ty - 0.205 * D           # the front of the core's platform
    pad = (ax - 0.86 * D, ag + 0.1 * D)
    return D, x0, y0, pad


def presser_at(st, t):
    """(tip x, tip y, angle, press 0..1) for the antler presser."""
    D, x0, y0, pad = mb_geom(st)
    edge = (x0 + 0.006 * D, y0 - 0.003 * D)
    away = (edge[0] + 0.07 * D, edge[1] - 0.1 * D)
    a0 = -0.82
    for tp in mb_presses():
        if tp - 0.75 <= t <= tp + 0.45:
            if t < tp - 0.45:
                u = smoothstep((t - tp + 0.75) / 0.3)
                return away[0] + (edge[0] - away[0]) * u, away[1] + (edge[1] - away[1]) * u, a0, 0.0
            if t < tp:
                u = (t - tp + 0.45) / 0.45
                tremble = math.sin(t * 70) * 0.002 * D * u
                return edge[0] + tremble, edge[1] + 0.008 * D * u, a0 + 0.03 * u, u
            u = smoothstep((t - tp) / 0.45)
            kick = math.sin(math.pi * min(1.0, (t - tp) / 0.12)) * 0.02 * D
            return (edge[0] + (away[0] - edge[0]) * u, edge[1] + (away[1] - edge[1]) * u - kick, a0, 0.0)
    return away[0], away[1] + 0.006 * D * math.sin(t * 1.7), a0, 0.0


def mb_row_slot(st, i):
    D, x0, y0, pad = mb_geom(st)
    return pad[0] - 0.2 * D + i * 0.055 * D, pad[1] + 0.004 * D * (i % 2)


def microblades(st, t):
    """[(x, y, angle, seed, lying)] for the row and any in flight."""
    D, x0, y0, pad = mb_geom(st)
    out = [(*mb_row_slot(st, i), math.pi / 2 + 0.12 + 0.05 * math.sin(i * 2.3), 50 + i, True) for i in range(MB_ROW0)]
    for j, tp in enumerate(MB_PRESSES):
        if t < tp:
            break
        sx_, sy_ = x0 - 0.008 * D, y0 + 0.07 * D
        ex, ey = mb_row_slot(st, MB_ROW0 + j)
        k = clamp01((t - tp) / 0.55)
        u = smoothstep(k)
        x = sx_ + (ex - sx_) * u
        y = sy_ + (ey - sy_) * u - math.sin(math.pi * k) * 0.22 * D
        a = math.pi / 2 + (math.pi / 2 + 0.12 + 0.05 * math.sin((MB_ROW0 + j) * 2.3) - math.pi / 2) * u + math.sin(math.pi * k) * 2.6
        out.append((x, y, a, 60 + j, k >= 1))
    return out


def mb_flutes(t):
    return 4 + sum(1 for tp in MB_PRESSES if tp <= t)


# the spear (W3)
TAPS = [15.75, 16.25, 16.75, 17.25, 17.75, 18.25, 18.75]
SHAFT_T = (19.05, 20.35)          # the shaft swings down and its slot comes to the tang
SEAT_T = (20.35, 20.6)            # the tang slides home
BIND_T = (20.7, 22.45)
RISE_T = (22.55, 23.55)           # the finished spear stands up beside its maker
GLINT_T = 23.6
SHAFT_L = 2.15


def tang_k(t):
    n = sum(1 for tp in TAPS if tp <= t)
    k = n / len(TAPS)
    for tp in TAPS:
        if tp <= t < tp + 0.12:
            k -= (1 - (t - tp) / 0.12) / len(TAPS)
    return clamp01(k)


def spear_geom(st):
    ax, ag = st.anvil
    D = st.D
    origin = (ax - 0.02 * D, st.ty - 0.34 * D)            # the point's origin while it is worked
    return D, origin


def spear_state(st, t):
    """(point origin, point angle, shaft butt, shaft angle, split, bind, glint) or None
    where the shaft is still by its bringer."""
    D, origin = spear_geom(st)
    base = T.tang_base(origin[0], origin[1], D, 0.0)
    seat = ease(t, *SEAT_T) * 0.05 * D
    po = (origin[0] - seat, origin[1])
    end_target = (base[0] + 0.045 * D - seat, base[1])     # the shaft's slotted end, meeting the tang
    butt_target = (end_target[0] - SHAFT_L * D, end_target[1])
    k4 = A['acts']['K4']
    b4 = k4.ball(min(t, SHAFT_T[0]))
    stand_butt = (b4.x - 0.95 * b4.width, b4.ground - 0.05 * D)    # standing on its left
    if t < SHAFT_T[0]:
        bob = 0.02 * D * math.sin(t * 2.0)
        return po, 0.0, (stand_butt[0], stand_butt[1] + bob), -math.pi / 2 + 0.1, 0.0, 0.0, 0.0
    u = smoothstep((t - SHAFT_T[0]) / (SHAFT_T[1] - SHAFT_T[0]))
    if t < RISE_T[0]:
        ang = (-math.pi / 2 + 0.1) * (1 - u)
        # the shaft's far end travels from above the bringer to the tang
        stand_end = (stand_butt[0] + math.cos(-math.pi / 2 + 0.1) * SHAFT_L * D,
                     stand_butt[1] + math.sin(-math.pi / 2 + 0.1) * SHAFT_L * D)
        ex = stand_end[0] + (end_target[0] - stand_end[0]) * u
        ey = stand_end[1] + (end_target[1] - stand_end[1]) * u - math.sin(math.pi * u) * 0.25 * D
        butt = (ex - math.cos(ang) * SHAFT_L * D, ey - math.sin(ang) * SHAFT_L * D)
        bind = clamp01((t - BIND_T[0]) / (BIND_T[1] - BIND_T[0]))
        return po, 0.0, butt, ang, 1.0 - ease(t, *SEAT_T) * 0.4, bind, 0.0
    # rising: the whole spear turns up about its middle and floats to its maker's side
    r = smoothstep((t - RISE_T[0]) / (RISE_T[1] - RISE_T[0]))
    k3 = A['acts']['K3'].ball(t)
    mid0 = ((butt_target[0] + po[0] + 0.3 * D) / 2, butt_target[1])
    L = SHAFT_L * D + 0.5 * D
    mid1 = (k3.x + 0.95 * k3.width, k3.ground - L / 2 - 0.04 * D)
    ang = -math.pi / 2 * r + 0.08 * r
    mx = mid0[0] + (mid1[0] - mid0[0]) * r
    my = mid0[1] + (mid1[1] - mid0[1]) * r - math.sin(math.pi * r) * 0.2 * D
    if t > RISE_T[1]:
        my += 0.015 * D * math.sin((t - RISE_T[1]) * 2.2)
    butt = (mx - math.cos(ang) * L / 2, my - math.sin(ang) * L / 2)
    glint = math.sin(math.pi * clamp01((t - GLINT_T) / 0.5))
    return None, ang, butt, ang, 0.6, 1.0, glint


# the slab of shale brought from downstream
SLAB_T = [25.0, 33.0]             # the carriers walk; they set it down at SLAB_T[1] (set in build)
SLAB = T.Core(901, w=0.95, h=0.16)


# ============================================================ actors

A = {}


def build_actors():
    acts = {}

    def add(name, size, x, g, yaw, seed, eyes=0.62):
        a = Actor(name, size, x, g, yaw=yaw, seed=seed, dur=DUR)
        a.eyes(0.0, DUR + 1, open=eyes)
        acts[name] = a
        return a

    sizes = {'K1': 1.03, 'K2': 0.97, 'K3': 1.0, 'K5': 0.95, 'K6': 1.05, 'K7': 0.98, 'K8': 1.02}
    for i, (key, st) in enumerate(STATIONS.items()):
        x, g = knapper_spot(st)
        name = st['ball']
        add(name, sizes[name], x, g, -40 if st['side'] > 0 else 40, 30 + i)
    # K1: looks at the core while it turns
    k1 = acts['K1']
    k1.look(K1_TURN[0] + 0.1, 0.06)
    k1.look(K1_TURN[1] - 0.1, 0.0)
    k1.eyes(K1_TURN[0], K1_TURN[1] + 0.2, open=1.55)        # opens up from the squint to look
    k1.eyes(8.55, 8.6, open=1.0)
    # K2 looks down at its work
    acts['K2'].look(0.0, -0.05)
    # K3 trims, then bounces with its spear
    k3 = acts['K3']
    k3.look(0.0, -0.02)
    k3.eyes(23.7, 26.5, smile=1.0, open=1.6)
    k3.walk(23.75, k3.x0, k3.g0, hop=0.16, dur=0.36)
    # K4 brought the shaft; watches the trimming, then the binding, wide-eyed at the end
    st3 = STATIONS['W3']
    k4 = add('K4', 0.96, st3['anvil'][0] - 0.66 * bw(st3['anvil'][1]), st3['anvil'][1] - 6, 40, 41, eyes=1.0)
    k4.look(0.0, -0.03)
    k4.eyes(23.65, 24.5, open=1.3)
    k4.eyes(24.4, 27.0, smile=0.9)
    # the scraper at its hide, as yesterday
    sc = add('scraper', 0.99, 2010, 960, -62, 99)
    sc.look(0.0, -0.09)
    # the child: watches the spear being made from behind, then hops off to the slab
    ch = add('child', 0.6, 1630, 1002, -70, 77, eyes=1.0)
    ch.look(0.0, 0.0)
    ch.eyes(23.7, 25.0, open=1.25)
    ch.walk(26.6, 1700, 1010, hop=0.25)
    ch.face(27.5, 70)
    ch.walk(31.4, 1660, 1018, hop=0.25)
    ch.face_point(33.6, *SLAB_SPOT)
    # a ball tending the fire
    fr = add('fire', 0.97, 1010, 952, -60, 55, eyes=0.8)
    fr.face_point(0.1, *HEARTH)
    fr.sit(0.0)
    # the slab carriers, from downstream along the gravel bank and up onto the terrace
    c1 = add('C1', 1.02, 2010, 779, -SIDE_YAW, 61, eyes=0.9)
    c2 = add('C2', 0.98, 2118, 783, -SIDE_YAW, 62, eyes=0.9)
    for c, dx in ((c1, 0.0), (c2, 108.0)):
        c.walk(SLAB_T[0] + dx * 0.0005, 1748 + dx * 0.95, 788)
        c.walk(c.t, 1716 + dx * 0.9, 834)
        c.walk(c.t, 1655 + dx * 0.8, 982 + dx * 0.04)
    SLAB_T[1] = max(c1.t, c2.t) + 0.25
    c1.face_point(SLAB_T[1] + 0.05, *SLAB_SPOT)
    c2.face_point(SLAB_T[1] + 0.05, *SLAB_SPOT)
    k6 = acts['K6']
    k6.face_point(SLAB_T[1] - 0.6, *SLAB_SPOT)
    k6.eyes(SLAB_T[1] - 0.5, DUR + 1, open=1.25)
    for a in acts.values():
        a.bake()
    return acts


def build_dusk_actors():
    """The same people later on, at dusk: fewer at the anvils, more round the fire."""
    acts = {}

    def add(name, size, x, g, yaw, seed, eyes=1.0):
        a = Actor(name, size, x, g, yaw=yaw, seed=seed, dur=DUR)
        a.eyes(0.0, DUR + 1, open=eyes)
        acts[name] = a
        return a
    for key in ('W1', 'W6', 'W7'):
        st = STATIONS[key]
        x, g = knapper_spot(st)
        add(st['ball'], 1.0, x, g, -40, 130 + len(acts), eyes=0.62)
    ring = [(-150, 'K3', 1.0), (-100, 'K2', 0.97), (-35, 'K5', 0.95), (35, 'K4', 0.96), (95, 'K8', 1.02),
            (150, 'fire', 0.97)]
    for th, name, size in ring:
        r = math.radians(th)
        x = HEARTH[0] + 300 * math.sin(r)
        g = HEARTH[1] + 46 * math.cos(r) - 6
        a = add(name, size, x, g, yaw_towards(HEARTH[0] - x, HEARTH[1] - g), 140 + len(acts), eyes=1.0)
        a.sit(0.0)
    ch = add('child', 0.6, HEARTH[0] - 130, HEARTH[1] + 70, 20, 150)
    ch.sit(0.0)
    add('C1', 1.02, 1560, 985, 30, 151, eyes=1.0).face_point(0.0, *SLAB_SPOT)
    add('scraper', 0.99, 2010, 960, -62, 99, eyes=0.62)
    for a in acts.values():
        a.bake()
    return acts


# ============================================================ drawing things (base coordinates)

def draw_station(ctx, st, t, dusk_mode=False):
    ax, ag = st.anvil
    D = st.D
    fl = flat(ax, ag)
    T.draw_debris(ctx, ax - st.side * 0.15 * D, ag + 0.02 * D, D, fl,
                  [(dx, dy * fl, a, s, z) for dx, dy, a, s, z in st.debris], glint=A.get('glint', 0.0), t=t)
    if st.kind == 'hard':
        for x, y, a, s, z, landed in st.flakes(t, landed_only=True):
            T.draw_flake(ctx, x, y, D, a, s, z, fl=fl)
    T.draw_anvil(ctx, ax, ag, D, fl, seed=st.seed)
    if st.kind == 'hard':
        cx, cy = st.core_pos(t)
        k = st.last_strike(t)
        fresh_k = 0.0 if k is None else math.exp(-(t - st.strikes[k]) * 2.5)
        st.core.draw(ctx, cx, cy, D, a=st.core_angle(t), n_bites=st.n_bites(t), fresh=k, fresh_k=fresh_k)
        if not dusk_mode or st.key in ('W1', 'W6', 'W7'):
            hx, hy, ha = st.hammer(t)
            T.draw_hammer(ctx, hx, hy, D, a=ha)
        for x, y, a, s, z, landed in st.flakes(t):
            if not landed:
                T.draw_flake(ctx, x, y, D, a, s, z)
        if k is not None:
            ix, iy = st.impact(k)
            T.draw_puff(ctx, ix - st.side * 0.05 * D, iy, D, t - st.strikes[k], seed=k)
    elif st.kind == 'press':
        Dm, x0, y0, pad = mb_geom(st)
        T.draw_hide_pad(ctx, pad[0], pad[1], D, fl)
        mbs = microblades(st, t)
        for x, y, a, s, lying in mbs:
            if lying:
                T.draw_microblade(ctx, x, y, D, a, seed=s, fl=fl)
        T.draw_holder(ctx, x0, y0, D, back=True)
        tx, ty_, pa, press = presser_at(st, t)
        T.draw_micro_core(ctx, x0, y0, D, n_off=mb_flutes(t), press=press)
        T.draw_holder(ctx, x0, y0, D, back=False)
        T.draw_presser(ctx, (tx, ty_), D, pa)
        for x, y, a, s, lying in mbs:
            if not lying:
                T.draw_microblade(ctx, x, y, D, a, seed=s)
    elif st.kind == 'spear':
        draw_spear_work(ctx, st, t, dusk_mode)


def draw_spear_work(ctx, st, t, dusk_mode=False):
    D, origin = spear_geom(st)
    if dusk_mode:
        return
    po, pa, butt, sa, split, bind, glint = spear_state(st, t)
    if po is not None:
        # the shaft first (behind the point), then the point, binding over the joint
        end = (butt[0] + math.cos(sa) * SHAFT_L * D, butt[1] + math.sin(sa) * SHAFT_L * D)
        T.draw_shaft(ctx, butt, end, D, split=split)
        T.draw_point(ctx, po[0], po[1], D, pa, tang=tang_k(t))
        if bind > 0:
            T.draw_binding(ctx, end, D, sa, bind)
            T.draw_coil(ctx, end[0] + 0.05 * D, end[1] + 0.26 * D, D, left=1 - bind)
        # trimming taps: a small hammerstone at the tang, chips flying
        tk = None
        for i, tp in enumerate(TAPS):
            if tp - 0.3 <= t <= tp + 0.2:
                tk = i
        base = T.tang_base(po[0], po[1], D, pa)
        if TAPS[0] - 0.6 <= t <= TAPS[-1] + 0.4:
            sgn = -1 if (tk or 0) % 2 == 0 else 1
            hit = (base[0] + 0.07 * D, base[1] + sgn * 0.06 * D)
            rest = (base[0] + 0.12 * D, base[1] + sgn * 0.2 * D)
            if tk is not None:
                tp = TAPS[tk]
                d = t - tp
                if d < 0:
                    u = smoothstep((d + 0.3) / 0.3) ** 2
                else:
                    u = 1 - smoothstep(d / 0.2)
            else:
                u = 0.0
            hx = rest[0] + (hit[0] - rest[0]) * u
            hy = rest[1] + (hit[1] - rest[1]) * u
            T.draw_hammer(ctx, hx, hy, D, a=-0.4 * sgn, scale=0.55)
            if tk is not None and t >= TAPS[tk]:
                age = t - TAPS[tk]
                rnd = random.Random(tk)
                for j in range(2):
                    vx, vy = rnd.uniform(-0.5, 0.3) * D, sgn * rnd.uniform(0.4, 0.8) * D
                    T.draw_flake(ctx, hit[0] - 0.04 * D + vx * age, hit[1] + vy * age + 3 * D * age * age * (1 if sgn > 0 else 0.4),
                                 D, age * 12 + j, 900 + tk * 3 + j, 0.022)
                T.draw_puff(ctx, hit[0] - 0.03 * D, hit[1], D, age, life=0.3, size=0.07, seed=tk)
    else:
        T.draw_spear(ctx, butt, D, sa, length=SHAFT_L, glint=glint)


def draw_standing_spear(ctx, t):
    """After the scene's day part: the spear stands by K3 (drawn with K3)."""
    st = A['st']['W3']
    po, pa, butt, sa, split, bind, glint = spear_state(st, t)
    T.draw_spear(ctx, butt, st.D, sa, length=SHAFT_L, glint=glint)


def draw_old(ctx, i, x, g, anvil, t):
    D = bw(g)
    fl = flat(x, g)
    items = A['old_debris'][i]
    T.draw_debris(ctx, x, g, D, fl, [(dx, dy * fl, a, s, z) for dx, dy, a, s, z in items],
                  glint=A.get('glint', 0.0), t=t)
    if anvil:
        T.draw_anvil(ctx, x + 0.25 * D, g - 0.02 * D, D, fl, seed=100 + i, lit=0.85)


def draw_slab(ctx, t):
    c1, c2 = A['acts']['C1'], A['acts']['C2']
    D = bw(SLAB_SPOT[1])
    if t < SLAB_T[1]:
        b1, b2 = c1.ball(t), c2.ball(t)
        x = (b1.x + b2.x) / 2
        y = min(b1.ground, b2.ground) - 0.85 * (b1.width + b2.width) / 2 + 0.03 * D * math.sin(t * 2.6)
        Dl = (b1.width + b2.width) / 2
        SLAB.draw(ctx, x, y, Dl, a=0.04 * math.sin(t * 1.3))
        return
    k = ease(t, SLAB_T[1], SLAB_T[1] + 0.6)
    b1, b2 = c1.ball(SLAB_T[1]), c2.ball(SLAB_T[1])
    x0 = (b1.x + b2.x) / 2
    y0 = min(b1.ground, b2.ground) - 0.85 * (b1.width + b2.width) / 2
    x1, y1 = SLAB_SPOT[0], SLAB_SPOT[1] - 0.08 * D
    SLAB.draw(ctx, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, D, a=0.0)
    if k >= 1:
        T.draw_puff(ctx, x1, SLAB_SPOT[1], D, t - SLAB_T[1] - 0.6, life=0.6, size=0.3, seed=3)


def slab_g(t):
    if t < SLAB_T[1]:
        return max(A['acts']['C1'].pos(t)[1], A['acts']['C2'].pos(t)[1]) + 1
    return SLAB_SPOT[1]


def draw_hearth(ctx, t, dusk):
    D = bw(HEARTH[1])
    for x, y, r, col, who in A['hstones']:
        S3.draw_stone(ctx, x, y - r * 0.3, r, col)
    for j, (q0, q1) in enumerate(S3.wood_laid()):
        S3.draw_pole(ctx, q0, q1, D * 0.75, mix(S3.WOOD, hexrgb('#2a211c'), 0.55 + 0.3 * (j % 2)))
    S3.fire_at = lambda tt: 0.42 + 0.45 * dusk
    S3.draw_fire(ctx, t + 40.0)


def draw_smoke(ctx, t, dusk):
    D = bw(HEARTH[1])
    rnd = random.Random(17)
    for j in range(40):
        tb = -8.0 + j * 0.42 + rnd.uniform(0, 0.2)
        age = (t - tb) % (40 * 0.42)
        if age > 8.0:
            continue
        u = age / 8.0
        x = HEARTH[0] - 0.05 * D - age * 0.18 * D * (1 + age * 0.15) + math.sin(age * 1.3 + j) * 0.12 * D
        y = HEARTH[1] - 0.55 * D - age * 0.6 * D
        r = (0.12 + 0.28 * age) * D
        a = 0.11 * (0.6 + 0.4 * dusk) * (1 - u) ** 1.3 * min(1, age / 0.4)
        col = mix(hexrgb('#c4c1c0'), hexrgb('#59607a'), u * 0.7)
        g = cairo.RadialGradient(x, y, 0, x, y, r)
        g.add_color_stop_rgba(0, *col, a)
        g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g)
        ctx.arc(x, y, r, 0, 2 * math.pi)
        ctx.fill()


def knapper_ball(name, a, t, dusk_mode=False):
    b = a.ball(t)
    st = A['by_ball'].get(name)
    if st is not None and (not dusk_mode or st.key in ('W1', 'W6', 'W7')):
        if st.kind == 'hard':
            k = st.lean(t)
            b.x -= st.side * 0.045 * b.width * k
            b.sx, b.sy = b.sx + 0.035 * k, b.sy - 0.05 * k
        elif st.kind == 'press':
            tx, ty_, pa, press = presser_at(st, t)
            b.sx, b.sy = b.sx + 0.02 * press, b.sy - 0.03 * press
    return b


class Item:
    def __init__(self, key, x, g, draw, nat=None):
        self.key, self.x, self.g, self.draw = key, x, g, draw
        self.nat = (g, 1.0) if nat is None else nat


def scene_items(t, acts, dusk_mode=False, dusk=0.0):
    out = []
    for key, S in A['shelters'].items():
        out.append(Item('S' + key, S.cx, S.g, lambda ctx, S=S: S.draw(ctx, [(1.0, None)] * len(S.poles), 1.0, 1.0, 1.0, t),
                        nat=(S.g, 0.0)))
    out.append(Item('hearth', HEARTH[0], HEARTH[1], lambda ctx: draw_hearth(ctx, t, dusk), nat=(HEARTH[1], 0.5)))
    for key, st in A['st'].items():
        out.append(Item(key, st.anvil[0], st.anvil[1], lambda ctx, st=st: draw_station(ctx, st, t, dusk_mode),
                        nat=(st.anvil[1], 2.0)))
    for i, (x, g, anvil) in enumerate(OLD):
        out.append(Item('O%d' % i, x, g, lambda ctx, i=i, x=x, g=g, an=anvil: draw_old(ctx, i, x, g, an, t),
                        nat=(g - 30, 0.0)))
    for name, a in acts.items():
        b0 = a.ball(t)
        if b0._g < BRINK - 4 or b0.x < -400 or b0.x > W + 500:
            continue

        def draw(ctx, name=name, a=a):
            b = knapper_ball(name, a, t, dusk_mode)
            if name == 'scraper':
                S3.draw_pegged_hide(ctx, t, b)
                b.x -= 0.05 * b.width * S3.scrape_lean(t)
            draw_actor_ball(ctx, b)
            if name == 'scraper':
                S3.draw_scraper_tool(ctx, t, a.ball(t))
            if name == 'K3' and t >= RISE_T[1] and not dusk_mode:
                draw_standing_spear(ctx, t)
        out.append(Item(name, b0.x, b0._g, draw))
    if not dusk_mode and t >= SLAB_T[0]:
        g = slab_g(t)
        if g >= BRINK - 4:
            out.append(Item('slab', SLAB_SPOT[0], g, lambda ctx: draw_slab(ctx, t), nat=(g, 3.0)))
    if dusk_mode:
        out.append(Item('slab', SLAB_SPOT[0], SLAB_SPOT[1], lambda ctx: draw_slab(ctx, 40.0), nat=(SLAB_SPOT[1], 3.0)))
    return out


def below_items(ctx, t, acts):
    """Balls down on the gravel bank (and the slab they carry), under the terrace."""
    bs = []
    for name, a in acts.items():
        b = a.ball(t)
        if b._g < BRINK - 4 and -400 < b.x < W + 500:
            bs.append((b._g, name, b))
    for g, name, b in sorted(bs, key=lambda e: (e[0], e[1])):
        draw_actor_ball(ctx, b)
    if SLAB_T[0] <= t < SLAB_T[1] and slab_g(t) < BRINK - 4:
        draw_slab(ctx, t)


# ============================================================ shots

VIEWS = {}


def make_views():
    v = {}
    k1 = A['acts']['K1']
    v['k1'] = CV.View.framing(k1.x0, k1.g0, 430, (1250, 880), ch=0.36, f=1350)
    st2 = A['st']['W2']
    v['mb'] = CV.View.framing(st2.anvil[0], st2.anvil[1], 980, (700, 930), ch=0.16, f=1700)
    st3 = A['st']['W3']
    v['sp'] = CV.View.framing(st3.anvil[0], st3.anvil[1], 300, (900, 905), ch=0.42, f=1250)
    return v


def focus_of(shot):
    v = VIEWS[shot]
    if shot == 'k1':
        return v.depth(*A['st']['W1'].anvil) + 0.03
    if shot == 'mb':
        return v.depth(*A['st']['W2'].anvil)
    return v.depth(*A['st']['W3'].anvil) - 0.03


def build():
    keep = [(HEARTH[0], HEARTH[1], 200, 40), (415, 898, 220, 30), (1470, 890, 220, 30),
            (1960, 900, 200, 30), (1850, 985, 130, 25)]
    for st in STATIONS.values():
        keep.append((st['anvil'][0], st['anvil'][1], 150, 28))
    for x, g, an in OLD:
        keep.append((x, g, 110, 22))
    A['set'] = RS.build_set(keep_clear=keep, fg_skip=(100, 2200))
    A['sky'] = RS.Sky()
    A['film'] = FilmLook(W, H, bar=BAR, grain=2.0, vignette=0.34)
    S3.A['hstones'] = S3.hearth_stones()
    A['hstones'] = S3.A['hstones']
    rnd = random.Random(31)
    A['shelters'] = {k: S3.Shelter(k, rnd) for k in S3.SHELTERS}
    A['st'] = {k: Station(k, **v) for k, v in STATIONS.items()}
    A['by_ball'] = {st.ball: st for st in A['st'].values()}
    A['old_debris'] = [T.debris(500 + i, 26, 0.7, bw(g), 1.0) for i, (x, g, an) in enumerate(OLD)]
    A['acts'] = build_actors()
    A['dusk_acts'] = build_dusk_actors()
    VIEWS.update(make_views())
    comp = CV.base_composite(A['set'], A['sky'], 0.04)
    gt = CV.GroundTex()
    A['bd'] = {}
    for shot, v in VIEWS.items():
        clear = []
        for st in A['st'].values():
            X, Z = CV.to_world(*st.anvil)
            clear.append((X, Z, 0.35))
        for a in A['acts'].values():
            X, Z = CV.to_world(a.x0, a.g0)
            clear.append((X, Z, 0.25))
        A['bd'][shot] = CV.Backdrop(v, comp, gt, focus=focus_of(shot), blur=13.0, clear=clear, seed={'k1': 5, 'mb': 6, 'sp': 7}[shot])


# ============================================================ rendering

def dusk_at(t):
    if t < DISSOLVE[0]:
        return 0.04 + 0.12 * ease(t, 25.0, DISSOLVE[0])
    return 0.62 + 0.3 * ease(t, DISSOLVE[0], DUR)


def shot_at(t):
    for k, (a, b) in SHOT_T.items():
        if a <= t < b:
            return k
    return 'wide'


def render_close(ctx, shot, t):
    v = VIEWS[shot]
    bd = A['bd'][shot]
    PJ.view = v
    A['glint'] = 0.0
    t0, t1 = SHOT_T[shot]
    zoom = 1.0 + 0.035 * ease(t, t0, t1)                     # a slow push in
    ctx.save()
    ctx.translate(960, 560)
    ctx.scale(zoom, zoom)
    ctx.translate(-960, -560)
    bd.paint(ctx)
    items = scene_items(t, A['acts'], dusk=dusk_at(t))
    items = [it for it in items if v.depth(it.x, it.g) > 0.12]
    items.sort(key=lambda it: (-v.depth(it.x, it.g) if True else 0, it.nat, it.key))
    # depth order is by distance from this camera; blur by distance from the focus
    for it in items:
        d = v.depth(it.x, it.g)
        sig = bd.sigma(d)

        def draw(c, it=it):
            c.save()
            v.apply_local(c, it.x, it.g)
            it.draw(c)
            c.restore()
        if sig > 0.6:
            CV.blur_layer(ctx, draw, sig)
        else:
            draw(ctx)
    # smoke from the hearth, over everything behind it (soft anyway)
    def smoke(c):
        c.save()
        v.apply_local(c, HEARTH[0], HEARTH[1])
        draw_smoke(c, t, 0.05)
        c.restore()
    CV.blur_layer(ctx, smoke, max(1.0, bd.sigma(v.depth(*HEARTH))))
    ctx.restore()
    PJ.view = None


def render_wide(ctx, t, acts, dusk, dusk_mode, cam):
    S = A['set']
    A['glint'] = 1.0 if dusk_mode else 0.25
    A['sky'].draw(ctx, dusk)
    sun = A['sky'].sun_at(dusk)
    S3.paint_graded(ctx, S['ridges'], cam, DIST['ridges'], GRADE['ridges'] * dusk)
    S3.paint_graded(ctx, S['cliff'], cam, DIST['cliff'], GRADE['cliff'] * dusk)
    ctx.save()
    ctx.push_group()
    RS.paint(ctx, S['river']['surf'], cam, DIST['river'])
    RS.paint(ctx, S['river']['glow'], cam, DIST['river'], alpha=1 - 0.5 * dusk)
    sh = RS.river_shimmer(S['river'], t, sun[0], warm=0.4 + 0.6 * (1 - dusk))
    ctx.save()
    cam.apply(ctx, DIST['river'])
    ctx.set_source_surface(sh, 0, RS.sy(S['river']['y0']))
    ctx.paint()
    ctx.restore()
    fog_over(ctx, DUSK_TINT, GRADE['river'] * dusk)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()
    S3.paint_graded(ctx, S['gravel'], cam, DIST['gravel'], GRADE['gravel'] * dusk)
    glow = (0.42 + 0.45 * dusk) * (0.25 + 0.75 * dusk)
    ctx.save()
    cam.apply(ctx, 1.0)
    ctx.translate(OX, OY)
    ctx.push_group()
    below_items(ctx, t, acts)
    fog_over(ctx, DUSK_TINT, GRADE['act'] * dusk)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()
    S3.paint_graded(ctx, S['terrace'], cam, DIST['terrace'], GRADE['terrace'] * dusk)
    ctx.save()
    cam.apply(ctx, 1.0)
    ctx.translate(OX, OY)
    if glow > 0:
        D = bw(HEARTH[1])
        ctx.save()
        ctx.translate(HEARTH[0], HEARTH[1])
        ctx.scale(1, 0.32)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 3.6 * D)
        g.add_color_stop_rgba(0, 1.0, 0.55, 0.22, 0.42 * glow)
        g.add_color_stop_rgba(0.4, 1.0, 0.5, 0.2, 0.16 * glow)
        g.add_color_stop_rgba(1, 1.0, 0.5, 0.2, 0)
        ctx.set_source(g)
        ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.arc(0, 0, 3.6 * D, 0, 2 * math.pi)
        ctx.fill()
        ctx.restore()
    ctx.push_group()
    items = scene_items(t, acts, dusk_mode, dusk)
    items.sort(key=lambda it: (it.nat, it.key))
    for it in items:
        it.draw(ctx)
    fog_over(ctx, DUSK_TINT, GRADE['act'] * dusk)
    if glow > 0:
        g = cairo.RadialGradient(HEARTH[0], HEARTH[1] - 40, 0, HEARTH[0], HEARTH[1] - 40, 520)
        g.add_color_stop_rgba(0, 1.0, 0.6, 0.28, 0.42 * glow)
        g.add_color_stop_rgba(0.5, 1.0, 0.55, 0.25, 0.14 * glow)
        g.add_color_stop_rgba(1, 1.0, 0.55, 0.25, 0)
        ctx.save()
        ctx.set_operator(cairo.OPERATOR_ATOP)
        ctx.set_source(g)
        ctx.paint()
        ctx.restore()
    ctx.pop_group_to_source()
    ctx.paint()
    draw_smoke(ctx, t, dusk)
    ctx.restore()
    S3.paint_graded(ctx, S['fg'], cam, DIST['fg'], GRADE['fg'] * dusk)


def caption(ctx, t):
    t0, t1 = CAPTION
    ca = ease(t, t0, t0 + 1.2) * (1 - ease(t, t1 - 1.0, t1))
    if ca <= 0:
        return
    S3.caption_shade(ctx, 600, 262, 640, 150, ca)
    draw_text(ctx, '강가에서 돌을 깨 도구를 만들었다', 150, 205, ca, font='caption', size=54, tracking=0.06)
    cb = ease(t, t0 + 1.0, t0 + 2.2) * (1 - ease(t, t1 - 1.0, t1))
    draw_text(ctx, '단양 수양개 · 약 2만 년 전 · 석기를 만들던 자리 50여 곳', 152, 205 + 54 * 1.5, cb,
              font='caption', size=32, tracking=0.12)


def render_frame(n):
    t = n / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    shot = shot_at(t)
    if shot != 'wide':
        render_close(ctx, shot, t)
    else:
        d_day = 0.27 - 0.06 * ease(t, 25.0, DISSOLVE[1])
        if t < DISSOLVE[1]:
            render_wide(ctx, t, A['acts'], dusk_at(min(t, DISSOLVE[0])), False, Dolly(d_day))
        if t >= DISSOLVE[0]:
            k = ease(t, *DISSOLVE)
            ctx.push_group()
            render_wide(ctx, t, A['dusk_acts'], dusk_at(max(t, DISSOLVE[1] - 0.001)), True,
                        Dolly(0.235 + 0.025 * ease(t, DISSOLVE[0], DUR)))
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(k)
        caption(ctx, t)
    black = max(1 - ease(t, *FADE_IN), ease(t, *FADE_OUT))
    A['film'].apply(surf, n, fade_black=black)
    surf.flush()
    return bytes(surf.get_data()), n


if __name__ == '__main__':
    run('ch01_s04', render_frame, N_FRAMES, FPS, W, H, build=build)
