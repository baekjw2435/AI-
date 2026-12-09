"""Chapter 1, scene 4: the knapping floor (40 s).

The next day on the same terrace of the upper Namhan River. The camp has become a
workshop: balls sit at anvil stones and work the dark shale. Shots:

  0.0- 8.6  medium: a ball rubs the edge of a shale core with a hammerstone, then strikes
            it: at each blow a long blade comes off the face, leaving a dark scar in the
            core's grey-brown skin, and drops onto the anvil; it lifts the core, turns it
            round to look at it, and goes on.
  8.6-15.0  close: a wedge-shaped microblade core gripped in two wooden jaws on a hide; an
            antler presser bears down slowly on its edge and a microblade snaps off,
            landing in a row on the hide.
 15.0-25.0  two balls: one trims the base of a blade into a tang with light taps; the other
            brings a spear shaft, the tang goes into its slit end, sinew is wound over it,
            a tug; the spear stands up between them and its point catches the light.
 25.0-34.4  wide: knapping at a few anvils among the old knapping places (debris on the
            snow), a child practising by the fire; two balls bring a block of shale up the
            bank from downstream (right).
 34.4-40.0  the same wide at dusk (a dissolve): fewer at work, most round the fire; caption.

Facts (plan/ch01_research.json and the scene 4 check): 수양개 Locality I, about 20,000
years ago; 49-50 knapping places, each round an anvil stone; mostly shale, carried in as
angular blocks from about 1.5 km downstream; many microblade cores and tanged points from
the same layer; anvils and hammerstones mostly quartzite. The places were most likely used
again and again rather than all at once, so only a few are at work. How cores were held,
how microblades were pressed off and how points were hafted is general Upper Paleolithic
practice shown as a reconstruction, not something found at Suyanggae. No sparks fly from
stone on stone.

    python ch01/s04_knapping.py [out.mp4] [--stills 3,11,21,29,37] [--jobs N]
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
from actors import Actor, bw, ease, yaw_towards, draw_actor_ball
import ch01.s03_river_camp as S3

W, H, FPS, BAR = 1920, 1080, 30, 108
DUR = 40.0
N_FRAMES = round(DUR * FPS)

SHOT_T = {'k1': (0.0, 8.6), 'mb': (8.6, 15.0), 'sp': (15.0, 22.45), 'sp2': (22.45, 25.0), 'wide': (25.0, 40.0)}
DISSOLVE = (33.9, 34.9)          # the day wide dissolves into the same wide at dusk
CAPTION = (35.3, 39.3)
FADE_IN = (0.0, 1.0)
FADE_OUT = (39.0, 40.0)

HEARTH = S3.HEARTH
DUSK_TINT = S3.DUSK_TINT
GRADE = S3.GRADE

# ============================================================ the workshop's layout

# anvil spots (base x, ground line), each with its knapper (on the anvil's `side`); the
# three worked close up are about 0.75 ground units or more apart, so that none stands in
# another's shot
STATIONS = {
    'W1': dict(anvil=(690, 995), seed=1, ball='K1', kind='blade', side=1),
    'W2': dict(anvil=(150, 1000), seed=2, ball='K2', kind='press', side=1),
    'W3': dict(anvil=(1290, 1010), seed=3, ball='K3', kind='spear', side=-1),
    'W5': dict(anvil=(-60, 925), seed=5, ball='K5', kind='blade', side=1),
    'Wc': dict(anvil=(1050, 905), seed=9, ball='child', kind='child', side=1),
}
SPOT_K = {'blade': 0.78, 'press': 1.3, 'spear': 0.62, 'child': 0.75 * 0.6}
# old knapping places: debris on the snow, a few with their anvil left behind
OLD = [(-170, 1062, False), (400, 1070, False), (980, 1065, False), (1120, 990, False),
       (1980, 1040, True), (180, 905, True), (2060, 1078, False), (1560, 1058, False)]
SLAB_SPOT = (1742, 980)


def knapper_spot(st):
    ax, ag = st['anvil']
    return ax + st['side'] * SPOT_K[st['kind']] * bw(ag), ag - 8


# ============================================================ projection

class PJ:
    """The projection things are drawn for: None is the painted wide (base coordinates),
    else a camview.View."""
    view = None


def flat(x, g):
    return PJ.view.flat(x, g) if PJ.view is not None else (g - YH) / 900.0


# ============================================================ stations: blows, blades, chips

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


K1_RUBS = [(1.05, 1.85), (6.45, 6.95)]   # the hammer rubs the platform's edge to strengthen it
K1_STRIKES = [2.3, 3.4, 4.5, 7.3, 8.35]
K1_TURN = (5.0, 6.25)                    # lifts the core, turns it round, sets it down
N_KEEP = 8                               # W1's first blades stay where they fell


class Station:
    def __init__(self, key, anvil, seed, ball, kind, side):
        self.key, self.anvil, self.seed, self.ball, self.kind, self.side = key, anvil, seed, ball, kind, side
        ax, ag = anvil
        self.sc = 0.6 if kind == 'child' else (0.85 if kind == 'press' else 1.0)
        self.Dg = bw(ag)                              # a ball's width here
        self.D = self.Dg * (0.6 if kind == 'child' else 1.0)   # the props' scale
        self.ty = T.anvil_top(ax, ag, self.Dg, seed, self.sc)
        self.L = T.anvil_half(self.Dg, seed, self.sc)
        rnd = random.Random(seed * 13)
        self.strikes, self.rubs = [], []
        self.duds = set()                             # blows that glance off: chips, no blade
        if kind in ('blade', 'child'):
            self.core = T.BladeCore(seed * 7 + 1, w=0.36 if key == 'W1' else 0.3, h=0.4 if key == 'W1' else 0.34)
            if key == 'W1':
                self.strikes = K1_STRIKES + strike_times(seed, 9.0, 40.0, 1.25)
                self.rubs = K1_RUBS
            elif kind == 'child':
                self.strikes = strike_times(seed, 0.5, 40.0, 1.9)
                self.duds = {i for i, tb in enumerate(self.strikes) if abs(tb - CHILD_MISS) < 0.3}
            else:
                self.strikes = strike_times(seed, 0.0, 40.0, rnd.uniform(1.0, 1.35))
            mid = (K1_TURN[0] + K1_TURN[1]) / 2
            self.face_of = [1 if key == 'W1' and tb > mid else 0 for tb in self.strikes]
            self.scar_of, cnt = [], [0, 0]
            for i, f in enumerate(self.face_of):
                self.scar_of.append(min(self.core.old[f] + cnt[f], len(self.core.slots) - 1))
                cnt[f] += i not in self.duds
        n = {'W1': 170, 'Wc': 45}.get(key, 120)
        self.debris = T.debris(seed * 5 + 3, n, 1.15 if kind != 'child' else 0.7, self.Dg, 1.0,
                               blades=0.02 if kind == 'press' else 0.05, spalls=0.06 if kind == 'press' else 0.0)

    # ---- the core
    def turn_u(self, t):
        if self.key != 'W1':
            return 0.0
        return ease(t, K1_TURN[0] + 0.3, K1_TURN[1] - 0.35)

    def core_squash(self, t):
        # never thinner than a third: a real core has thickness, and a line reads as nothing
        c = math.cos(math.pi * self.turn_u(t))
        return math.copysign(0.32 + 0.68 * abs(c), c)

    def core_angle(self, t):
        return 0.06 * self.side * (1 - 2 * self.turn_u(t))

    def core_pos(self, t):
        ax, ag = self.anvil
        D = self.D
        x, y = ax - self.side * 0.08 * D, self.ty - 0.05 * D - self.core.h / 2 * D
        if self.key == 'W1':
            lift = ease(t, K1_TURN[0], K1_TURN[0] + 0.3) * (1 - ease(t, K1_TURN[1] - 0.3, K1_TURN[1]))
            y -= lift * 0.12 * D
            x -= lift * self.side * 0.04 * D
        k = self.last_strike(t)
        if k is not None:                                    # a jolt at each blow
            age = t - self.strikes[k]
            y += 0.01 * D * math.exp(-age * 30) * math.sin(age * 90)
        return x, y

    def last_strike(self, t):
        k = None
        for i, tb in enumerate(self.strikes):
            if tb <= t:
                k = i
            else:
                break
        return k

    def n_scars(self, t):
        cnt = [0, 0]
        for i, (tb, f) in enumerate(zip(self.strikes, self.face_of)):
            if tb <= t and i not in self.duds:
                cnt[f] += 1
        return tuple(cnt)

    def next_slot(self, t):
        """The scar the next blow will make (for the rub before it)."""
        for i, tb in enumerate(self.strikes):
            if tb > t:
                return i
        return len(self.strikes) - 1

    def impact(self, i):
        tb = self.strikes[i]
        cx, cy = self.core_pos(tb - 1e-3)
        return self.core.strike_point(self.scar_of[i], self.face_of[i], cx, cy, self.D,
                                      self.core_angle(tb), self.core_squash(tb))

    # ---- the hammer
    def hammer(self, t):
        """(x, y, angle) of the hammerstone."""
        D, s = self.D, self.side
        cx, cy = self.core_pos(t)
        rest = (cx + s * 0.26 * D, cy + 0.1 * D + 0.012 * D * math.sin(t * 2.1 + self.seed))
        a_rest = 0.35 * s
        if self.key == 'W1':                                 # set down on the anvil while it turns the core
            k = ease(t, K1_TURN[0] - 0.3, K1_TURN[0]) * (1 - ease(t, K1_TURN[1], K1_TURN[1] + 0.3))
            ax, ag = self.anvil
            down = (ax + s * 0.05 * D, self.ty - 0.07 * D)
            rest = (rest[0] + (down[0] - rest[0]) * k, rest[1] + (down[1] - rest[1]) * k)
            a_rest += (1.3 * s - a_rest) * k
        for r0, r1 in self.rubs:                             # rubbing the edge; a blow starts from here
            if r0 - 0.35 <= t <= r1 + 0.35:
                i = self.next_slot(t)
                px, py = self.impact(i) if i is not None else (cx, cy)
                at = (px + s * 0.03 * D, py - 0.1 * D)
                u = clamp01((t - r0) / (r1 - r0))
                rub = (at[0] + 0.045 * D * math.sin(2 * math.pi * 3 * u), at[1])
                k = ease(t, r0 - 0.35, r0) * (1 - ease(t, r1, r1 + 0.35))
                rest = (rest[0] + (rub[0] - rest[0]) * k, rest[1] + (rub[1] - rest[1]) * k)
                a_rest += (0.6 * s - a_rest) * k
                break
        for i, tb in enumerate(self.strikes):
            if not (tb - 0.62 <= t <= tb + 0.5):
                continue
            px, py = self.impact(i)
            up = (px + s * 0.06 * D, py - 0.4 * D)
            hit = (px + s * 0.015 * D, py - 0.1 * D)
            if t < tb - 0.13:
                u = smoothstep((t - tb + 0.62) / 0.49)
                x = rest[0] + (up[0] - rest[0]) * u
                y = rest[1] + (up[1] - rest[1]) * u - math.sin(math.pi * u) * 0.05 * D
                return x, y, a_rest + (-0.25 * s - a_rest) * u
            if t < tb:
                u = ((t - tb + 0.13) / 0.13) ** 2
                return up[0] + (hit[0] - up[0]) * u, up[1] + (hit[1] - up[1]) * u, -0.25 * s + 0.3 * s * u
            follow = (hit[0] - s * 0.03 * D, hit[1] + 0.02 * D)
            if t < tb + 0.08:
                u = (t - tb) / 0.08
                return hit[0] + (follow[0] - hit[0]) * u, hit[1] + (follow[1] - hit[1]) * u, 0.05 * s
            u = smoothstep((t - tb - 0.08) / 0.42)
            bounce = math.sin(math.pi * u) * 0.05 * D
            return (follow[0] + (rest[0] - follow[0]) * u, follow[1] + (rest[1] - follow[1]) * u - bounce,
                    0.05 * s + (a_rest - 0.05 * s) * u)
        return rest[0], rest[1], a_rest

    def lean(self, t):
        """How far the knapper leans into the blow, 0..1."""
        k = 0.0
        for tb in self.strikes:
            d = t - tb
            if -0.2 < d < 0.45:
                k = max(k, smoothstep((d + 0.2) / 0.2) if d < 0 else 1 - smoothstep(d / 0.45))
        return k

    # ---- what comes off
    def pieces(self, t):
        """Blades and chips from the blows: [(kind, x, y, angle, seed, size, landed)]."""
        out = []
        D, s = self.D, self.side
        ax, ag = self.anvil
        top_ry = self.L * 0.95 * 0.3
        for i, tb in enumerate(self.strikes):
            if tb > t:
                break
            age = t - tb
            keep = self.key == 'W1' and i < N_KEEP
            if age > 1.2 and not keep:
                continue
            cx, cy = self.core_pos(tb)
            bx, by = self.core.scar_mid(self.scar_of[i], self.face_of[i], cx, cy, D,
                                        self.core_angle(tb), self.core_squash(tb))
            rnd = random.Random(self.seed * 1000 + i)
            # the blade: pops off the face, turns over and drops onto the anvil
            vx, vy, g = -s * rnd.uniform(0.25, 0.5) * D, -rnd.uniform(0.15, 0.35) * D, 6.5 * D
            lx = bx + vx * 0.45
            on_anvil = abs(lx - ax) < 0.8 * self.L
            land = self.ty + rnd.uniform(-0.2, 0.45) * top_ry if on_anvil else ag + rnd.uniform(0.0, 0.12) * D
            a_, b_, c_ = 0.5 * g, vy, by - land
            tl = (-b_ + math.sqrt(max(b_ * b_ - 4 * a_ * c_, 0))) / (2 * a_)
            a_land = rnd.uniform(-0.35, 0.35)
            if i in self.duds:
                pass
            elif age < tl:
                u = age / tl
                out.append(('blade', bx + vx * age, by + vy * age + 0.5 * g * age * age,
                            math.pi / 2 + (a_land - math.pi / 2) * u * u - s * 0.6 * math.sin(math.pi * u),
                            i, 0.0, False))
            elif keep or age < 1.2:
                out.append(('blade', bx + vx * tl, land, a_land, i, 0.0, True))
            for j in range(2):                               # chips, faster and farther
                vx2, vy2 = -s * rnd.uniform(0.6, 1.3) * D, -rnd.uniform(0.4, 0.9) * D
                land2 = ag + rnd.uniform(-0.02, 0.15) * D
                c2 = by - 0.06 * D - land2
                tl2 = (-vy2 + math.sqrt(max(vy2 * vy2 - 2 * g * c2, 0))) / g
                if age < tl2:
                    out.append(('chip', bx + vx2 * age, by - 0.06 * D + vy2 * age + 0.5 * g * age * age,
                                age * 14 * (1 if j else -1), i * 7 + j, rnd.uniform(0.014, 0.022), False))
        return out


# microblades (W2): presses and the row on the hide
MB_PRESSES = [9.75, 11.3, 12.85, 14.3]
MB_ROW0 = 3                       # microblades already lying on the hide when the shot starts


def mb_presses():
    return MB_PRESSES + strike_times(22, 16.0, 40.0, 2.4, pauses=False)


def mb_geom(st):
    ax, ag = st.anvil
    D = st.Dg
    pad = (ax + 0.86 * D, ag + 0.02 * D)
    x0, y0 = pad[0] - 0.1 * D, pad[1] - 0.17 * D          # the front of the core's platform
    return D, x0, y0, pad


def presser_at(st, t):
    """(tip x, tip y, angle, press 0..1) for the antler presser: it comes to the edge,
    bears down slowly (trembling), and jumps when the microblade lets go."""
    D, x0, y0, pad = mb_geom(st)
    edge = (x0 + 0.004 * D, y0 - 0.002 * D)
    away = (edge[0] - 0.1 * D, edge[1] - 0.08 * D)       # resting off to the left, clear of the face
    a0 = -2.3
    for tp in mb_presses():
        if tp - 0.95 <= t <= tp + 0.5:
            if t < tp - 0.62:
                u = smoothstep((t - tp + 0.95) / 0.33)
                return away[0] + (edge[0] - away[0]) * u, away[1] + (edge[1] - away[1]) * u, a0, 0.0
            if t < tp:
                u = (t - tp + 0.62) / 0.62
                tremble = math.sin(t * 75) * 0.0018 * D * u
                return edge[0] + tremble, edge[1] + 0.006 * D * u, a0 + 0.03 * u, u
            k = (t - tp) / 0.5
            kick = math.sin(math.pi * min(1.0, k * 4.0)) * 0.025 * D
            u = smoothstep(clamp01((k - 0.2) / 0.8))
            return (edge[0] - kick * 0.3 + (away[0] - edge[0]) * u, edge[1] + kick + (away[1] - edge[1]) * u, a0, 0.0)
    return away[0], away[1] + 0.005 * D * math.sin(t * 1.7), a0, 0.0


def mb_row_slot(st, i):
    D, x0, y0, pad = mb_geom(st)
    return pad[0] - 0.22 * D + i * 0.03 * D, pad[1] + 0.012 * D * ((i * 7) % 3 - 1)


def mb_lie(i):
    return 0.45 + 0.07 * math.sin(i * 2.3)


def microblades(st, t):
    """[(x, y, angle, seed, lying)] for the row on the hide and any in flight."""
    D, x0, y0, pad = mb_geom(st)
    out = [(*mb_row_slot(st, i), mb_lie(i), 50 + i, True) for i in range(MB_ROW0)]
    for j, tp in enumerate(MB_PRESSES):
        if t < tp:
            break
        sx_, sy_ = x0 - 0.006 * D, y0 + 0.055 * D
        ex, ey = mb_row_slot(st, MB_ROW0 + j)
        k = clamp01((t - tp) / 0.5)
        u = smoothstep(k)
        x = sx_ + (ex - sx_) * u
        y = sy_ + (ey - sy_) * u - math.sin(math.pi * k) * 0.12 * D
        a = math.pi / 2 + (mb_lie(MB_ROW0 + j) - math.pi / 2) * u + math.sin(math.pi * k) * 2.2
        out.append((x, y, a, 60 + j, k >= 1))
    return out


def mb_flutes(t):
    return 4 + sum(1 for tp in mb_presses() if tp <= t)


# the spear (W3): the point's tip is towards K3 (left), its tang towards the shaft (right)
TAPS = [15.6, 16.05, 16.5, 16.95, 17.4, 17.85, 18.3]
LOOK_T = (18.55, 19.25)           # K3 lifts the finished point and looks at it
SEAT_T = (19.3, 20.0)             # the shaft's slit end slides over the tang
BIND_T = (20.15, 21.75)
TUG_T = (21.85, 22.4)
RISE_T = (22.45, 23.45)           # the spear stands up between them, from the sp2 cut
RISE_CUT = 0.45                   # the sp2 cut lands this far into the rise (cut on action)
GLINT_T = 23.55
SHAFT_L = 1.45
K4_START = (1730, 905)
K4_WALK_T = 16.05                 # arrives just after the trimming hammer is laid down


def tang_k(t):
    n = sum(1 for tp in TAPS if tp <= t)
    k = n / len(TAPS)
    for tp in TAPS:
        if tp <= t < tp + 0.12:
            k -= (1 - (t - tp) / 0.12) / len(TAPS)
    return clamp01(k)


def point_rest(st):
    ax, ag = st.anvil
    D = st.D
    return (ax - 0.06 * D, st.ty - 0.045 * D)


def shaft_carried(t):
    """While K4 brings it: (butt, end) of the shaft, floating level across its front."""
    b = A['acts']['K4'].ball(t)
    D = b.width
    y = b.ground - 0.3 * D + 0.012 * D * math.sin(t * 2.4)
    return (b.x + 0.72 * D, y), (b.x + 0.72 * D - SHAFT_L * D, y)


def k4_to_station(st, q, t):
    """A point K4 draws (in its own local projection) in the station's local projection,
    and the scale between the two; in the painted wide both are base coordinates."""
    if PJ.view is None:
        return q, 1.0
    b = A['acts']['K4'].ball(t)
    pk, qk, mk, _ = PJ.view.spot(b.x, b._g)
    ax, ag = st.anvil
    pa_, qa_, ma, _ = PJ.view.spot(ax, ag)
    sx = pk + mk * (q[0] - b.x)
    sy = qk + mk * (q[1] - b._g)
    return (ax + (sx - pa_) / ma, ag + (sy - qa_) / ma), mk / ma


def spear_state(st, t):
    """(point origin, point angle, shaft butt, shaft angle, split, bind, glint) where the
    spear is still being made, the point alone before the shaft comes; or from RISE_T[0]
    (None, ..) for the finished spear (butt, angle)."""
    D = st.D
    po = point_rest(st)
    pa = math.pi
    if t < SEAT_T[0]:
        lift = ease(t, LOOK_T[0], LOOK_T[0] + 0.25) * (1 - ease(t, LOOK_T[1] - 0.25, LOOK_T[1]))
        wig = math.sin(math.pi * clamp01((t - LOOK_T[0] - 0.2) / 0.5)) * 0.18 * lift
        po = (po[0] + 0.02 * D * lift, po[1] - 0.08 * D * lift)
        return po, pa + wig, None, None, 1.0, 0.0, 0.0, D
    end_target = (po[0] + (T.PT_BACK - 0.05) * D, po[1])      # the shaft's end, over the tang
    if t < RISE_T[0]:
        butt0, end0 = shaft_carried(SEAT_T[0])
        D4 = A['acts']['K4'].ball(SEAT_T[0]).width
        end0, m = k4_to_station(st, end0, SEAT_T[0])
        u = smoothstep((t - SEAT_T[0]) / (SEAT_T[1] - SEAT_T[0]))
        ex = end0[0] + (end_target[0] - end0[0]) * u
        ey = end0[1] + (end_target[1] - end0[1]) * u
        D = D4 * m + (D - D4 * m) * u                          # its size there eases to the station's
        tug = 0.0
        if TUG_T[0] <= t <= TUG_T[1]:
            tug = 0.02 * D * math.sin(2 * math.pi * 2 * (t - TUG_T[0]) / (TUG_T[1] - TUG_T[0])) ** 2
        ex += tug
        po2 = (po[0] + tug * (1.0 if t >= SEAT_T[1] else 0.0), po[1])
        bind = clamp01((t - BIND_T[0]) / (BIND_T[1] - BIND_T[0]))
        split = 1.0 - 0.6 * ease(t, BIND_T[0], BIND_T[1])
        return po2, pa, (ex + SHAFT_L * D, ey), math.pi, split, bind, 0.0, D
    # the finished spear turns upright about its middle and floats to stand on the anvil
    r = smoothstep(RISE_CUT + (1 - RISE_CUT) * clamp01((t - RISE_T[0]) / (RISE_T[1] - RISE_T[0])))
    L = SHAFT_L * D
    total = L + (T.PT_L - T.PT_BACK + 0.05) * D
    butt0 = (end_target[0] + L, end_target[1])
    mid0 = (butt0[0] - total / 2, butt0[1])
    ax, ag = st.anvil
    mid1 = (ax + 0.04 * D, st.ty - 0.03 * D - total / 2)
    ang = math.pi + math.pi / 2 * r
    mx = mid0[0] + (mid1[0] - mid0[0]) * r
    my = mid0[1] + (mid1[1] - mid0[1]) * r - math.sin(math.pi * r) * 0.1 * D
    if t > RISE_T[1]:
        my += 0.012 * D * math.sin((t - RISE_T[1]) * 2.0)
    butt = (mx - math.cos(ang) * total / 2, my - math.sin(ang) * total / 2)
    glint = math.sin(math.pi * clamp01((t - GLINT_T) / 0.55))
    return None, ang, butt, ang, 0.0, 1.0, glint, D


CHILD_MISS = 26.26                # the child's blow glances off; the fire tender jumps

# the block of shale brought from downstream
SLAB_T = [25.0, 33.0]             # the carriers walk; they set it down at SLAB_T[1] (set in build)
SLAB = T.ShaleBlock(4)
SLAB_LIFT = 0.13                  # carried this far (ball widths) above the ground


# ============================================================ actors

A = {}


# ---- acting: who wears which face when (faces.py). (actor, t0, t1, expression, k, ramp);
# a whole-scene base first, then short reactions laid over it. k < 1 holds back an
# expression of the same kind of eye as the one under it.

def day_acting(sl):
    """sl: when the carriers set the block down (SLAB_T[1])."""
    return [
        # K1: the close shot (0-8.6) - reads the edge, turns the core, checks the new face
        ('K1', -1.0, 41.0, 'serious', 1.0, 0.25),
        ('K1', 0.9, 5.0, 'focused', 0.8, 0.3),
        ('K1', 4.75, 6.15, 'think', 1.0, 0.3),
        ('K1', 5.95, 7.55, 'suspicious', 1.0, 0.25),
        ('K1', 7.38, 8.95, 'happy', 0.75, 0.22),
        ('K1', 24.5, 35.0, 'focused', 0.8, 0.3),
        ('K1', 29.36, 30.5, 'happy', 0.75, 0.22),
        # K2: the microblade close shot (8.6-15): a good one, a stubborn one, then it comes
        ('K2', -1.0, 41.0, 'serious', 1.0, 0.25),
        ('K2', 8.2, 15.6, 'focused', 0.8, 0.25),
        ('K2', 11.36, 12.4, 'happy', 0.75, 0.2),
        ('K2', 13.4, 14.42, 'discomfort', 0.8, 0.2),
        ('K2', 14.32, 15.6, 'content', 1.0, 0.18),
        ('K2', 27.66, 28.8, 'content', 1.0, 0.2),
        # K3: the tanged point (15-25): trims, looks it over, binds it, the spear stands
        ('K3', -1.0, 41.0, 'serious', 1.0, 0.25),
        ('K3', 14.6, 18.6, 'focused', 0.8, 0.25),
        ('K3', 18.42, 19.5, 'suspicious', 1.0, 0.22),
        ('K3', 19.35, 20.35, 'happy', 0.7, 0.2),
        ('K3', 21.7, 22.75, 'worried', 0.75, 0.25),
        ('K3', 23.5, 24.55, 'joyful', 1.0, 0.2),
        ('K3', 24.4, 28.0, 'proud', 1.0, 0.3),
        ('K3', 27.7, 41.0, 'tired', 1.0, 0.3),
        ('K3', sl - 0.75, 35.0, 'think', 1.0, 0.3),
        # K4 brings the shaft and holds it while K3 binds
        ('K4', -1.0, 41.0, 'neutral', 1.0, 0.25),
        ('K4', 19.1, 21.9, 'focused', 0.8, 0.25),
        ('K4', 21.66, 22.58, 'discomfort', 0.85, 0.18),
        ('K4', 23.42, 24.5, 'amazed', 0.9, 0.22),
        ('K4', 24.3, 28.0, 'happy', 1.0, 0.3),
        ('K4', sl - 1.07, 35.0, 'happy', 0.8, 0.3),
        # K5, the scraper: at work in the wide shot
        ('K5', -1.0, 41.0, 'serious', 1.0, 0.25),
        ('K5', -1.0, 41.0, 'focused', 0.8, 0.25),
        ('K5', 26.6, 29.6, 'tired', 1.0, 0.35),
        ('scraper', -1.0, 41.0, 'serious', 1.0, 0.25),
        ('scraper', 26.8, 29.8, 'tired', 1.0, 0.3),
        # the child misses, sulks, then gets a good one
        ('child', -1.0, 41.0, 'focused', 1.0, 0.25),
        ('child', CHILD_MISS + 0.06, 27.5, 'frustrated', 1.0, 0.15),
        ('child', 28.52, 29.75, 'joyful', 1.0, 0.18),
        ('child', 29.65, 31.4, 'proud', 1.0, 0.3),
        # the fire tender dozes; the child's miss wakes it
        ('fire', -1.0, 41.0, 'tired', 1.0, 0.25),
        ('fire', 12.0, CHILD_MISS + 0.29, 'sleeping', 1.0, 0.4),
        ('fire', CHILD_MISS + 0.02, 27.45, 'shocked', 1.0, 0.12),
        ('fire', 27.3, 28.45, 'annoyed', 1.0, 0.25),
        ('fire', 28.55, 30.6, 'happy', 0.85, 0.3),
        ('fire', 31.6, 41.0, 'sleeping', 1.0, 0.5),
        # the carriers: a heavy load, a wobble on the bank, then it is down
        ('C1', -1.0, 41.0, 'tired', 1.0, 0.25),
        ('C1', 28.3, 29.95, 'worried', 0.9, 0.25),
        ('C1', sl + 0.05, 35.0, 'content', 1.0, 0.2),
        ('C2', -1.0, 41.0, 'annoyed', 1.0, 0.25),
        ('C2', 28.35, 29.95, 'discomfort', 0.9, 0.25),
        ('C2', 29.8, sl + 0.43, 'tired', 1.0, 0.3),
        ('C2', sl + 0.18, 35.0, 'proud', 1.0, 0.25),
    ]


DUSK_ACTING = [
    ('K1', -1.0, 41.0, 'tired', 1.0, 0.25),
    ('K5', -1.0, 41.0, 'suspicious', 1.0, 0.25),
    ('K3', -1.0, 41.0, 'content', 1.0, 0.25),
    ('K4', -1.0, 41.0, 'happy', 0.85, 0.25),
    ('fire', -1.0, 41.0, 'happy', 0.6, 0.25),
    ('fire', 36.5, 37.75, 'joyful', 1.0, 0.2),
    ('K2', -1.0, 41.0, 'neutral', 1.0, 0.25),
    ('K2', 36.35, 37.8, 'laugh', 1.0, 0.2),
    ('C2', -1.0, 41.0, 'happy', 1.0, 0.25),
    ('child', -1.0, 41.0, 'tired', 1.0, 0.25),
    ('child', 36.4, 37.9, 'happy', 1.0, 0.25),
    ('child', 38.3, 41.0, 'sleeping', 1.0, 0.5),
    ('C1', -1.0, 41.0, 'think', 1.0, 0.25),
    ('scraper', -1.0, 41.0, 'tired', 1.0, 0.25),
]


def build_actors():
    acts = {}

    def add(name, size, x, g, yaw, seed):
        a = Actor(name, size, x, g, yaw=yaw, seed=seed, dur=DUR)
        acts[name] = a
        return a

    sizes = {'K1': 1.03, 'K2': 0.97, 'K3': 1.0, 'K5': 0.95, 'child': 0.6}
    for i, (key, st) in enumerate(STATIONS.items()):
        x, g = knapper_spot(st)
        name = st['ball']
        add(name, sizes[name], x, g, -30 if st['side'] > 0 else 35, 30 + i)
    # K1: squints at the edge, opens its eyes to look while it turns the core
    k1 = acts['K1']
    k1.look(0.0, -0.04)
    k1.look(K1_TURN[0] + 0.1, 0.05)
    k1.look(K1_TURN[1] - 0.1, -0.04)
    # K2 looks down at its work
    k2 = acts['K2']
    k2.look(0.0, -0.07)
    # K3 trims, looks at the point, then bounces when the spear stands
    k3 = acts['K3']
    k3.look(0.0, -0.03)
    k3.walk(23.7, k3.x0, k3.g0, hop=0.16, dur=0.36)
    # K4 brings the shaft from beside the far shelter
    st3 = STATIONS['W3']
    ax, ag = st3['anvil']
    k4 = add('K4', 0.96, K4_START[0], K4_START[1], -SIDE_YAW, 41)
    k4.walk(K4_WALK_T, ax + 0.7 * bw(ag), ag - 6)
    k4.face(k4.t + 0.05, -40)
    k4.look(k4.t, -0.03)
    # the scraper at its hide, as yesterday
    sc = add('scraper', 0.99, 2010, 960, -62, 99)
    sc.look(0.0, -0.09)
    # the child practises on a scrap by the fire; it stops now and then to look
    ch = acts['child']
    ch.look(0.0, -0.02)
    # a ball tending the fire
    fr = add('fire', 0.97, 870, 897, 60, 55)
    fr.blinks = [b for b in fr.blinks if not CHILD_MISS - 0.1 < b < CHILD_MISS + 1.25]
    fr.face_point(0.1, *HEARTH)
    fr.sit(0.0)
    # the carriers: along the gravel bank from downstream, up between the shelters,
    # forward to set the block down
    c1 = add('C1', 1.02, 1990, 781, -SIDE_YAW, 61)
    c2 = add('C2', 0.98, 2110, 784, -SIDE_YAW, 62)
    for c, path in ((c1, [(1680, 790), (1672, 838), (SLAB_SPOT[0] - 70, SLAB_SPOT[1] - 6)]),
                    (c2, [(1800, 793), (1792, 841), (SLAB_SPOT[0] + 72, SLAB_SPOT[1] - 2)])):
        c.walk(SLAB_T[0], *path[0])
        c.walk(c.t, *path[1])
        c.walk(c.t, *path[2])
    t_arr = max(c1.t, c2.t)
    for c in (c1, c2):                     # the first to arrive waits for the other
        c.moves[-1] = (c.moves[-1][0] + (t_arr - c.t), t_arr) + c.moves[-1][2:]
        c.t = t_arr
    SLAB_T[1] = t_arr + 0.2
    c1.face_point(SLAB_T[1] + 0.05, *SLAB_SPOT)
    c2.face_point(SLAB_T[1] + 0.05, *SLAB_SPOT)
    k3.face_point(SLAB_T[1] - 0.8, *SLAB_SPOT)
    k4.face_point(SLAB_T[1] - 1.2, *SLAB_SPOT)
    for name, t0, t1, e, k, ramp in day_acting(SLAB_T[1]):
        acts[name].expr(t0, t1, e, k, ramp)
    for a in acts.values():
        a.bake()
    return acts


def build_dusk_actors():
    """The same people later on, at dusk: two still at their anvils, most round the fire."""
    acts = {}

    def add(name, size, x, g, yaw, seed):
        a = Actor(name, size, x, g, yaw=yaw, seed=seed, dur=DUR)
        acts[name] = a
        return a
    for key, name, size in (('W1', 'K1', 1.03), ('W5', 'K5', 0.95)):
        x, g = knapper_spot(STATIONS[key])
        add(name, size, x, g, -30, 130 + len(acts))
    x, g = knapper_spot(STATIONS['W3'])
    add('K3', 1.0, x, g, 40, 133).sit(0.0)
    ax, ag = STATIONS['W3']['anvil']
    add('K4', 0.96, ax + 0.7 * bw(ag), ag - 6, -30, 134).sit(0.0)
    ring = [(838, 893, 'fire', 0.97), (1032, 888, 'K2', 0.97), (1005, 968, 'child', 0.6),
            (1108, 935, 'C2', 0.98)]
    for x, g, name, size in ring:
        yaw = -55 if name == 'child' else yaw_towards(HEARTH[0] - x, HEARTH[1] - g)   # its face to us
        a = add(name, size, x, g, yaw, 140 + len(acts))
        a.sit(0.0)
    add('C1', 1.02, SLAB_SPOT[0] - 80, SLAB_SPOT[1] - 4, 40, 151).face_point(0.0, *SLAB_SPOT)
    add('scraper', 0.99, 2010, 960, -62, 99)
    acts['C2'].talk(35.4, 36.3)                      # a story round the fire
    acts['K2'].talk(36.4, 37.5, amp=0.03)
    for name, t0, t1, e, k, ramp in DUSK_ACTING:
        acts[name].expr(t0, t1, e, k, ramp)
    for a in acts.values():
        a.bake()
    return acts


# ============================================================ drawing things (base coordinates)

def draw_station_debris(ctx, st, t):
    ax, ag = st.anvil
    fl = flat(ax, ag)
    T.draw_debris(ctx, ax - st.side * 0.1 * st.Dg, ag + 0.03 * st.Dg, st.Dg, fl,
                  [(dx, dy * fl, a, s, z, k) for dx, dy, a, s, z, k in st.debris],
                  glint=A.get('glint', 0.0), t=t)


def draw_station(ctx, st, t, dusk_mode=False):
    ax, ag = st.anvil
    D = st.D
    fl = flat(ax, ag)
    alive = not dusk_mode or st.key in ('W1', 'W5')
    T.draw_anvil(ctx, ax, ag, st.Dg, fl, seed=st.seed, scale=st.sc)
    if st.kind in ('blade', 'child'):
        pcs = st.pieces(t) if alive else []
        for kind, x, y, a, s, z, landed in pcs:
            if landed:
                T.draw_blade(ctx, x, y, D, a, seed=s, fl=fl)
        cx, cy = st.core_pos(t)
        k = st.last_strike(t)
        fresh_k = 0.0 if k is None or k in st.duds else math.exp(-(t - st.strikes[k]) * 2.5)
        st.core.draw(ctx, cx, cy, D, a=st.core_angle(t), squash=st.core_squash(t), n=st.n_scars(t),
                     fresh=k, fresh_k=fresh_k)
        if alive:
            hx, hy, ha = st.hammer(t)
            T.draw_hammer(ctx, hx, hy, D, a=ha)
        else:
            T.draw_hammer(ctx, cx + st.side * 0.3 * D, st.ty - 0.03 * D, D, a=1.3)
        for kind, x, y, a, s, z, landed in pcs:
            if not landed:
                if kind == 'blade':
                    T.draw_blade(ctx, x, y, D, a, seed=s)
                else:
                    T.draw_flake(ctx, x, y, D, a, s, z)
        if alive and k is not None:
            ix, iy = st.impact(k)
            T.draw_puff(ctx, ix, iy - 0.02 * D, D, t - st.strikes[k], seed=k)
        for r0, r1 in st.rubs:
            if r0 <= t <= r1:
                ix, iy = st.impact(st.next_slot(t))
                T.draw_puff(ctx, ix, iy - 0.02 * D, D, (t - r0) % 0.3, life=0.3, size=0.06, seed=int(t * 10))
    elif st.kind == 'press':
        Dg, x0, y0, pad = mb_geom(st)
        T.draw_hide_pad(ctx, pad[0], pad[1], Dg, fl)
        T.draw_spall(ctx, pad[0] + 0.1 * Dg, pad[1] + 0.02 * Dg * fl * 3, Dg, 0.15, seed=3, fl=fl)
        mbs = microblades(st, t)
        for x, y, a, s, lying in mbs:
            if lying:
                T.draw_microblade(ctx, x, y, Dg, a, seed=s, fl=fl)
        T.draw_jaws(ctx, x0, y0, Dg, back=True)
        tx, ty_, pa, press = presser_at(st, t)
        T.draw_wedge_core(ctx, x0, y0, Dg, n_off=mb_flutes(t), press=press)
        T.draw_jaws(ctx, x0, y0, Dg, back=False)
        if alive and not dusk_mode:
            T.draw_presser(ctx, (tx, ty_), Dg, pa, scale=0.7)
        else:
            T.draw_presser(ctx, (pad[0] + 0.2 * Dg, pad[1] - 0.01 * Dg), Dg, -0.1)
        for x, y, a, s, lying in mbs:
            if not lying:
                T.draw_microblade(ctx, x, y, Dg, a, seed=s)
    elif st.kind == 'spear':
        draw_spear_work(ctx, st, t, fl, part='pad' if spear_behind(t) else 'all')


SPEAR_BEHIND = (SHOT_T['sp2'][0], SHOT_T['sp2'][1])   # the rising spear is drawn behind K3 and K4


def spear_behind(t):
    return SPEAR_BEHIND[0] <= t < SPEAR_BEHIND[1]


def coil_spot(st):
    """Where the hank of sinew lies: on the hide, in front of the binding."""
    return st.anvil[0] + 0.06 * st.D, st.ty + 0.035 * st.D


def draw_spear_work(ctx, st, t, fl, part='all'):
    """part: 'all', 'pad' (the hide, hank and hammer only) or 'spear' (point and shaft only)."""
    D = st.D
    ax, ag = st.anvil
    po, pa, butt, sa, split, bind, glint, Ds = spear_state(st, t)
    if part != 'spear':
        T.draw_hide_pad(ctx, ax - 0.02 * D, st.ty + 0.01 * D, D, fl, w=0.26, seed=5)
        if t < BIND_T[1]:                                 # the hank of sinew, used up by the binding
            cx_, cy_ = coil_spot(st)
            T.draw_coil(ctx, cx_, cy_ + 0.01 * D * math.sin(t * 3), D, left=1 - bind)
    if part == 'pad':
        draw_trim_hammer(ctx, st, t)
        return
    if po is None:
        T.draw_spear(ctx, butt, D, sa, length=SHAFT_L, glint=glint)
        if part == 'all':
            draw_trim_hammer(ctx, st, t)
        return
    if butt is not None:
        end = (butt[0] + math.cos(sa) * SHAFT_L * Ds, butt[1] + math.sin(sa) * SHAFT_L * Ds)
        T.draw_shaft(ctx, butt, end, Ds, split=split)
    T.draw_point(ctx, po[0], po[1], D, pa, tang=tang_k(t))
    if butt is not None and bind > 0:
        T.draw_binding(ctx, end, D, sa, bind)
        if bind < 1:
            cx_, cy_ = coil_spot(st)
            coil = (cx_, cy_ + 0.01 * D * math.sin(t * 3))
            k = bind * 9 % 1.0
            p = (end[0] + 0.075 * D - bind * 0.13 * D, end[1] + (0.02 if k < 0.5 else -0.02) * D)
            r = 1 - smoothstep((bind - 0.8) / 0.2)       # the last of the strand is drawn in
            T.draw_thread(ctx, p, (p[0] + (coil[0] - p[0]) * r, p[1] + (coil[1] - p[1]) * r), D)
    if part == 'all':
        draw_trim_hammer(ctx, st, t)
        draw_tap_chips(ctx, st, t, po, pa)


def tap_index(t):
    tk = None
    for i, tp in enumerate(TAPS):
        if tp - 0.3 <= t <= tp + 0.15:
            tk = i
    return tk


def draw_trim_hammer(ctx, st, t):
    """The small hammerstone that trims the tang: it nibbles one edge, then the other,
    passing round the tang's tip, and is laid on the hide when the tang is done."""
    if not (TAPS[0] - 0.6 <= t < SHOT_T['sp2'][1]):
        return
    D = st.D
    po, pa = spear_state(st, min(t, LOOK_T[0]))[:2]
    tb = T.tang_base(po[0], po[1], D, pa)
    tk = tap_index(t)
    i = tk if tk is not None else (0 if t < TAPS[0] else len(TAPS) - 1)
    sgn = -1 if i % 2 == 0 else 1
    sf = float(sgn)
    u = 0.0
    if tk is not None:
        d = t - TAPS[tk]
        u = smoothstep((d + 0.3) / 0.3) ** 2 if d < 0 else 1 - smoothstep(d / 0.15)
        if d > 0 and tk + 1 < len(TAPS):                 # going round to the other edge
            sf = sgn + (-2 * sgn) * smoothstep(d / 0.15)
    hit = (tb[0] - 0.05 * D, tb[1] + sgn * 0.045 * D)
    rest = (tb[0] + 0.11 * D + 0.06 * D * (1 - sf * sf), tb[1] + sf * 0.16 * D)
    hx = rest[0] + (hit[0] - rest[0]) * u
    hy = rest[1] + (hit[1] - rest[1]) * u
    a = (-0.5 if sf < 0 else 2.6) if tk is None else -0.5 + 3.1 * (sf + 1) / 2
    k_in = ease(t, TAPS[0] - 0.6, TAPS[0] - 0.3)
    hy += (1 - k_in) * 0.3 * D
    k_out = ease(t, TAPS[-1] + 0.15, TAPS[-1] + 0.5)        # laid down on the hide, out of the way
    lie = (tb[0] + 0.2 * D, tb[1] + 0.12 * D)
    hx += (lie[0] - hx) * k_out
    hy += (lie[1] - hy) * k_out - math.sin(math.pi * k_out) * 0.04 * D
    a += (1.3 - a) * k_out
    T.draw_hammer(ctx, hx, hy, D, a=a, scale=0.5)


def draw_tap_chips(ctx, st, t, po, pa):
    D = st.D
    tb = T.tang_base(po[0], po[1], D, pa)
    tk = tap_index(t)
    if tk is not None:
        sgn = -1 if tk % 2 == 0 else 1
        hit = (tb[0] - 0.05 * D, tb[1] + sgn * 0.045 * D)
        if t >= TAPS[tk]:
            age = t - TAPS[tk]
            rnd = random.Random(tk)
            for j in range(3):
                vx, vy = rnd.uniform(-0.4, 0.3) * D, sgn * rnd.uniform(0.3, 0.6) * D
                T.draw_flake(ctx, hit[0] + vx * age, hit[1] + vy * age + 3 * D * age * age,
                             D, age * 12 + j, 900 + tk * 3 + j, 0.01)
            T.draw_puff(ctx, hit[0], hit[1], D, age, life=0.3, size=0.05, seed=tk)


def draw_old(ctx, i, x, g, anvil, t):
    D = bw(g)
    fl = flat(x, g)
    items = A['old_debris'][i]
    T.draw_debris(ctx, x, g, D, fl, [(dx, dy * fl, a, s, z, k) for dx, dy, a, s, z, k in items],
                  alpha=0.8, glint=A.get('glint', 0.0) * 0.6, t=t)
    if anvil:
        T.draw_anvil(ctx, x + 0.2 * D, g - 0.02 * D, D, fl, seed=100 + i, lit=0.62,
                      scale=0.78 if g > 1000 else 1.0)


def draw_slab(ctx, t):
    c1, c2 = A['acts']['C1'], A['acts']['C2']
    D = bw(SLAB_SPOT[1])
    if t < SLAB_T[1]:
        b1, b2 = c1.ball(t), c2.ball(t)
        Dl = (b1.width + b2.width) / 2
        x = (b1.x + b2.x) / 2
        y = (b1.ground + b2.ground) / 2 - SLAB_LIFT * Dl + 0.02 * Dl * math.sin(t * 2.6)
        SLAB.draw(ctx, x, y, Dl, a=0.04 * math.sin(t * 1.3))
        return
    k = ease(t, SLAB_T[1], SLAB_T[1] + 0.6)
    b1, b2 = c1.ball(SLAB_T[1]), c2.ball(SLAB_T[1])
    Dl = (b1.width + b2.width) / 2
    x0, y0 = (b1.x + b2.x) / 2, (b1.ground + b2.ground) / 2 - SLAB_LIFT * Dl
    x1, y1 = SLAB_SPOT[0], SLAB_SPOT[1] + 0.01 * D
    SLAB.draw(ctx, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, Dl + (D - Dl) * k)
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
    if st is not None and (not dusk_mode or st.key in ('W1', 'W5')):
        if st.kind in ('blade', 'child'):
            k = st.lean(t)
            b.x -= st.side * 0.04 * b.width * k
            b.sx, b.sy = b.sx + 0.035 * k, b.sy - 0.05 * k
        elif st.kind == 'press':
            tx, ty_, pa, press = presser_at(st, t)
            for tp in mb_presses():
                r = (t - tp) / 0.3
                if 0 <= r < 1:
                    press = math.cos(1.5 * math.pi * r) * (1 - r) ** 2
            b.sx, b.sy = b.sx + 0.03 * press, b.sy - 0.045 * press
            b.x -= 0.02 * b.width * press
        elif st.kind == 'spear' and not dusk_mode:
            k = 0.0
            for tp in TAPS:
                d = t - tp
                if -0.25 < d < 0.3:
                    k = max(k, 1 - abs(d) / 0.3)
            b.sx, b.sy = b.sx + 0.02 * k, b.sy - 0.03 * k
    return b


class Item:
    """Something drawn at base (x, g); zg is where it sorts by depth (things lying flat on
    the ground under the balls sort behind them)."""

    def __init__(self, key, x, g, draw, nat=None, zg=None):
        self.key, self.x, self.g, self.draw = key, x, g, draw
        self.nat = (g, 1.0) if nat is None else nat
        self.zg = g if zg is None else zg


def scene_items(t, acts, dusk_mode=False, dusk=0.0):
    out = []
    for key, S in A['shelters'].items():
        out.append(Item('S' + key, S.cx, S.g, lambda ctx, S=S: S.draw(ctx, [(1.0, None)] * len(S.poles), 1.0, 1.0, 1.0, t),
                        nat=(S.g, 0.0)))
    out.append(Item('hearth', HEARTH[0], HEARTH[1], lambda ctx: draw_hearth(ctx, t, dusk), nat=(HEARTH[1], 0.5)))
    for key, st in A['st'].items():
        out.append(Item(key, st.anvil[0], st.anvil[1], lambda ctx, st=st: draw_station(ctx, st, t, dusk_mode),
                        nat=(st.anvil[1], 2.0)))
        out.append(Item('d' + key, st.anvil[0], st.anvil[1], lambda ctx, st=st: draw_station_debris(ctx, st, t),
                        nat=(st.anvil[1] - 40, 0.0), zg=st.anvil[1] - 40))
    if not dusk_mode and spear_behind(t):
        st = A['st']['W3']
        gb = min(acts['K3'].pos(t)[1], acts['K4'].pos(t)[1]) - 3
        out.append(Item('spear', st.anvil[0], st.anvil[1],
                        lambda ctx, st=st: draw_spear_work(ctx, st, t, flat(*st.anvil), part='spear'),
                        nat=(gb, 1.0), zg=gb))
    for i, (x, g, anvil) in enumerate(OLD):
        out.append(Item('O%d' % i, x, g, lambda ctx, i=i, x=x, g=g, an=anvil: draw_old(ctx, i, x, g, an, t),
                        nat=(g - 30, 0.0), zg=g - 30))
    for name, a in acts.items():
        b0 = a.ball(t)
        if b0._g < BRINK - BANK_BAND[0] or b0.x < -400 or b0.x > W + 500:
            continue

        def draw(ctx, name=name, a=a):
            b = knapper_ball(name, a, t, dusk_mode)
            if name == 'scraper':
                S3.draw_pegged_hide(ctx, t, b)
                b.x -= 0.05 * b.width * S3.scrape_lean(t)
            draw_actor_ball(ctx, b)
            if name == 'scraper':
                S3.draw_scraper_tool(ctx, t, a.ball(t))
            if name == 'K4' and not dusk_mode and t < SEAT_T[0]:
                butt, end = shaft_carried(t)
                T.draw_shaft(ctx, butt, end, b.width, split=1.0)
        nat = None
        if name in ('C1', 'C2') and not dusk_mode:
            nat = (max(b0._g, CARRY_FRONT), 1.0)             # beside the shelters, never behind them
        out.append(Item(name, b0.x, b0._g, on_bank(draw, bank_k(b0._g)), nat=nat))
    if not dusk_mode and t >= SLAB_T[0]:
        g = slab_g(t)
        if g >= BRINK - BANK_BAND[0]:
            out.append(Item('slab', SLAB_SPOT[0], g, on_bank(lambda ctx: draw_slab(ctx, t), bank_k(g)),
                            nat=(max(g, CARRY_FRONT), 3.0)))
    if dusk_mode:
        out.append(Item('slab', SLAB_SPOT[0], SLAB_SPOT[1], lambda ctx: draw_slab(ctx, 40.0), nat=(SLAB_SPOT[1], 3.0)))
    return out


BANK_BAND = (12, 6)               # balls between BRINK-12 and BRINK+6 fade from under the terrace's edge to over it
CARRY_FRONT = 912                 # the carriers sort in front of the shelters R and C


def bank_k(g):
    """0 below the terrace's edge (drawn under its grass), 1 on the terrace."""
    return smoothstep((g - (BRINK - BANK_BAND[0])) / (BANK_BAND[0] + BANK_BAND[1]))


def on_bank(draw, k):
    if k >= 1:
        return draw

    def faded(ctx):
        ctx.push_group()
        draw(ctx)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(k)
    return faded


def below_items(ctx, t, acts):
    """Balls down on the gravel bank (and the block they carry), under the terrace; those
    climbing onto it are drawn here too and again, fading in, over the terrace."""
    bs = []
    for name, a in acts.items():
        b = a.ball(t)
        if b._g < BRINK + BANK_BAND[1] and -400 < b.x < W + 500:
            bs.append((b._g, name, b))
    for g, name, b in sorted(bs, key=lambda e: (e[0], e[1])):
        draw_actor_ball(ctx, b)
    if SLAB_T[0] <= t < SLAB_T[1] and slab_g(t) < BRINK + BANK_BAND[1]:
        draw_slab(ctx, t)


# ============================================================ shots

VIEWS = {}


def make_views():
    v = {}
    k1 = A['acts']['K1']
    v['k1'] = CV.View.framing(k1.x0, k1.g0, 520, (1190, 905), ch=0.27, f=1350)
    k2 = A['acts']['K2']
    v['mb'] = CV.View.framing(k2.x0, k2.g0, 820, (1250, 870), ch=0.12, f=1700)
    st3 = STATIONS['W3']
    v['sp'] = CV.View.framing(st3['anvil'][0], st3['anvil'][1], 520, (900, 935), ch=0.28, f=1300)
    v['sp2'] = CV.View.framing(st3['anvil'][0], st3['anvil'][1], 380, (930, 925), ch=0.3, f=1250)
    return v


def focus_of(shot):
    v = VIEWS[shot]
    if shot == 'k1':
        return v.depth(*A['st']['W1'].anvil) + 0.02
    if shot == 'mb':
        D, x0, y0, pad = mb_geom(A['st']['W2'])
        return v.depth(pad[0], pad[1])
    return v.depth(*A['st']['W3'].anvil) - 0.02


def build():
    keep = [(HEARTH[0], HEARTH[1], 200, 40), (415, 898, 220, 30), (1470, 890, 220, 30),
            (1960, 900, 200, 30), (1850, 985, 130, 25), (SLAB_SPOT[0], SLAB_SPOT[1], 150, 25)]
    for st in STATIONS.values():
        keep.append((st['anvil'][0], st['anvil'][1], 170, 30))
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
    A['old_debris'] = [T.debris(500 + i, 90, 1.0, bw(g), 1.0, blades=0.04) for i, (x, g, an) in enumerate(OLD)]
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
            clear.append((X, Z, 0.4))
        for a in A['acts'].values():
            X, Z = CV.to_world(a.x0, a.g0)
            clear.append((X, Z, 0.25))
        for x, g, an in OLD:
            X, Z = CV.to_world(x, g)
            clear.append((X, Z, 0.25))
        A['bd'][shot] = CV.Backdrop(v, comp, gt, focus=focus_of(shot), blur=13.0, clear=clear,
                                    seed={'k1': 5, 'mb': 6, 'sp': 7, 'sp2': 7}[shot])


# ============================================================ rendering

def dusk_at(t):
    if t <= DISSOLVE[0]:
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
    # far to near from this camera; each blurred by its distance from the focus
    items.sort(key=lambda it: (-v.depth(it.x, it.zg), it.nat, it.key))
    for it in items:
        sig = bd.sigma(v.depth(it.x, it.g))

        def draw(c, it=it):
            c.save()
            v.apply_local(c, it.x, it.g)
            it.draw(c)
            c.restore()
        if sig > 0.6:
            CV.blur_layer(ctx, draw, sig)
        else:
            draw(ctx)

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
    A['glint'] = 0.8 if dusk_mode else 0.2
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
            d_dusk = d_day if t < DISSOLVE[1] else 0.21 + 0.05 * ease(t, DISSOLVE[1], DUR)
            render_wide(ctx, t, A['dusk_acts'], dusk_at(max(t, DISSOLVE[1] - 0.001)), True, Dolly(d_dusk))
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(k)
        caption(ctx, t)
    black = max(1 - ease(t, *FADE_IN), ease(t, *FADE_OUT))
    A['film'].apply(surf, n, fade_black=black)
    surf.flush()
    return bytes(surf.get_data()), n


if __name__ == '__main__':
    run('ch01_s04', render_frame, N_FRAMES, FPS, W, H, build=build)
