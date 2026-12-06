"""Chapter 1, scene 3: staying by the river (30 s).

The line comes out of the white (scene 2 ends in white) onto a terrace of the upper
Namhan River, late on a cold afternoon. Across the braided winter river bed stand grey
limestone cliffs. The band gathers in a loose ring; the head ball talks and turns to the
two places where the shelters will go. Then the camp goes up the countryball way, props
floating beside the balls: poles fly from their bundles into cones, hides unfold over
them from the top down, cobbles weigh their edges and a guy line runs to an anchor
stone; two balls take cobbles from the gravel bank for the hearth; wood is laid; a hand
drill spins, smokes, and the fire takes. A child ball bounds down to the frozen side
channel, the ice cracks under it, its parent calls from the brink and it hurries back.
The camera pulls back at dusk, showing a third shelter and the whole camp under the
cliffs as the sun goes down. Captions: a place card at the start, and at the end
'강가의 높고 평평한 땅에 머물렀다 / 장대를 세우고 가죽이나 풀을 덮은 막집'.

Shelters follow the Namhan River reconstruction at 창내 (a cone for 3-4 people, cobbles
round the base, guy lines to anchor stones); none was found at Suyanggae itself, so the
captions describe the camp in general and the place is named on its own card.

    python ch01/s03_river_camp.py [out.mp4] [--stills 3,9,13,17,21,27] [--every 3] [--jobs N]
"""

import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import cairocffi as cairo

from cbkit import (Ball, draw_ball, lerp, smoothstep, walk_squash, SIDE_YAW, WALK_PERIOD,
                   WALK_SPEED_BALL_WIDTHS, WALK_RAMP, travel, clamp01, OUTLINE)
from scenery import FilmLook, mix, hexrgb, fog_over
import riverside as RS
from riverside import Dolly, DIST, OX, OY, YH, BRINK
from captions import draw_text
from runner import run

W, H, FPS, BAR = 1920, 1080, 30, 108
DUR = 30.0
N_FRAMES = round(DUR * FPS)
DT = 1 / 120
TT = np.arange(0.0, DUR + 1.0, DT)

HEARTH = (935.0, 930.0)
SHELTERS = {'L': (415.0, 898.0, 1.0), 'R': (1470.0, 890.0, 1.0), 'C': (1960.0, 900.0, 0.9)}
DUSK_TINT = hexrgb('#262d4a')
GRADE = {'ridges': 0.72, 'cliff': 0.66, 'river': 0.58, 'gravel': 0.54, 'terrace': 0.5, 'fg': 0.6, 'act': 0.3}
PULL = (23.4, 30.0)
PLACE = (1.2, 5.0)
CAPTION = (24.6, 29.0)
FADE_OUT = (28.9, 30.0)

POLE = hexrgb('#7a6a55')
POLE_DARK = hexrgb('#5e5140')
HIDES = (hexrgb('#9c7a55'), hexrgb('#86643f'), hexrgb('#b08a60'), hexrgb('#94714b'))
BRUSH = (hexrgb('#8d7b5a'), hexrgb('#6f6045'), hexrgb('#a08d68'))
STONES = (hexrgb('#7d848b'), hexrgb('#9a9fa3'), hexrgb('#6b7178'), hexrgb('#8a857c'))
INK = (0.07, 0.06, 0.06)


def bw(g, size=1.0):
    """Ball width at ground line g on the terrace (things scale with g - YH)."""
    return 0.2968 * (g - YH) * size


def ease(t, a, b):
    return smoothstep((t - a) / (b - a))


def dusk_at(t):
    return 0.04 + 0.48 * ease(t, 9.0, 23.0) + 0.42 * ease(t, 23.0, 30.0)


def pull_at(t):
    return 0.25 * ease(t, *PULL)


def fire_at(t):
    """0 .. 1: how big the fire is."""
    return 0.25 * ease(t, 16.1, 16.6) + 0.75 * ease(t, 16.5, 18.2)


def yaw_towards(dx, dg):
    """Facing for a direction on the ground (dx screen px, dg depth px; + = towards us)."""
    phi = math.degrees(math.atan2(dx, dg * 2.6))
    a = abs(phi)
    yaw = a * SIDE_YAW / 90 if a <= 90 else SIDE_YAW + (a - 90) * (180 - SIDE_YAW) / 90
    return math.copysign(yaw, phi)


# ============================================================ actors

class Actor:
    """A ball with a script: walks and hops between spots, turns, talks (bobs), and
    changes its eyes. Everything is sampled on a time grid once the script is written."""

    def __init__(self, name, size, x, g, yaw=SIDE_YAW, speed=1.0, seed=0):
        self.name, self.size, self.speed = name, size, speed
        self.x0, self.g0, self.yaw0 = x, g, yaw
        self.x, self.g, self.t = x, g, 0.0
        self.moves = []          # (t0, t1, x0, g0, x1, g1, hop)
        self.keys = []           # (t, yaw) faced from then on
        self.looks = [(0.0, 0.0)]
        self.bobs = []           # (t0, t1, amp)
        self.faces = []          # (t0, t1, dict)
        self.sits = []           # (t0, t1)
        rnd = random.Random(seed)
        self.phase = rnd.uniform(0, WALK_PERIOD)
        self.blinks, tb = [], rnd.uniform(0.6, 3.0)
        while tb < DUR:
            self.blinks.append(tb)
            tb += rnd.uniform(2.6, 5.2)

    def walk(self, t0, x, g, hop=0.0, speed=None, dur=None):
        t0 = max(t0, self.t)
        d = math.hypot(x - self.x, (g - self.g) * 2.6)
        v = WALK_SPEED_BALL_WIDTHS * bw((g + self.g) / 2, self.size) * (speed or self.speed)
        t1 = t0 + (dur if dur else max(d / v + WALK_RAMP, 0.3))
        self.moves.append((t0, t1, self.x, self.g, x, g, hop))
        self.x, self.g, self.t = x, g, t1
        return t1

    def face(self, t, yaw):
        self.keys.append((t, yaw))

    def face_point(self, t, px, pg):
        x, g = self.pos(t)
        self.keys.append((t, yaw_towards(px - x, pg - g)))

    def look(self, t, y):
        self.looks.append((t, y))

    def talk(self, t0, t1, amp=0.035):
        self.bobs.append((t0, t1, amp))

    def eyes(self, t0, t1, **kw):
        self.faces.append((t0, t1, kw))

    def sit(self, t0, t1=DUR + 1):
        self.sits.append((t0, t1))

    def pos(self, t):
        x, g = self.x0, self.g0
        for t0, t1, x0, g0, x1, g1, hop in self.moves:
            if t < t0:
                break
            if t <= t1:
                u = travel(t - t0, t1 - t0, 1.0)
                return x0 + (x1 - x0) * u, g0 + (g1 - g0) * u
            x, g = x1, g1
        return x, g

    def move_at(self, t):
        for m in self.moves:
            if m[0] <= t <= m[1]:
                return m
        return None

    def bake(self):
        """Sample facing and gaze on the time grid, easing the turns."""
        target = np.empty_like(TT)
        last, cur = self.yaw0, self.yaw0
        events = sorted([(m[0], 'm', m) for m in self.moves] + [(k[0], 'k', k) for k in self.keys],
                        key=lambda e: e[0])
        for i, t in enumerate(TT):
            m = self.move_at(t)
            if m is not None and (m[4] - m[2]) ** 2 + (m[5] - m[3]) ** 2 > 4:
                latest_key = max((k for k in self.keys if m[0] < k[0] <= t), default=None, key=lambda k: k[0])
                cur = latest_key[1] if latest_key else yaw_towards(m[4] - m[2], m[5] - m[3])
            else:
                ev = [e for e in events if e[0] <= t]
                if ev and ev[-1][1] == 'k':
                    cur = ev[-1][2][1]
                elif ev:
                    mm = ev[-1][2]
                    later = [k for k in self.keys if mm[1] <= k[0] <= t]
                    if later:
                        cur = max(later, key=lambda k: k[0])[1]
            target[i] = cur
        # unwrap towards the previous value, then ease both ways
        out = np.empty_like(target)
        prev = target[0]
        for i, v in enumerate(target):
            v = prev + ((v - prev + 180) % 360 - 180)
            out[i] = prev = v
        a = 1 - math.exp(-DT / 0.075)
        for rng in (range(1, len(out)), range(len(out) - 2, -1, -1)):
            for i in rng:
                j = i - 1 if rng.step == 1 else i + 1
                out[i] = out[j] + (out[i] - out[j]) * a if abs(out[i] - out[j]) > 1e-6 else out[i]
        self.yaw_grid = out
        lk = sorted(self.looks)
        tl = np.array([k[0] for k in lk])
        vl = np.array([k[1] for k in lk])
        idx = np.searchsorted(tl, TT, side='right') - 1
        lg = vl[np.clip(idx, 0, None)]
        for rng in (range(1, len(lg)), range(len(lg) - 2, -1, -1)):
            for i in rng:
                j = i - 1 if rng.step == 1 else i + 1
                lg[i] = lg[j] + (lg[i] - lg[j]) * a
        self.look_grid = lg
        # which side carried props float on: follows the facing, but only switches once
        # the ball has clearly turned, and then glides over its head (see carried_at)
        sn = np.sin(np.radians(self.yaw_grid))
        tgt = np.empty_like(sn)
        cur = 1.0 if sn[0] >= 0 else -1.0
        for i, v in enumerate(sn):
            if v > 0.35:
                cur = 1.0
            elif v < -0.35:
                cur = -1.0
            tgt[i] = cur
        s = np.empty_like(tgt)
        s[0] = tgt[0]
        step = DT * 2 / 0.42
        for i in range(1, len(s)):
            s[i] = s[i - 1] + max(-step, min(step, tgt[i] - s[i - 1]))
        a2 = 1 - math.exp(-DT / 0.06)
        for rng in (range(1, len(s)), range(len(s) - 2, -1, -1)):
            for i in rng:
                j = i - 1 if rng.step == 1 else i + 1
                s[i] = s[j] + (s[i] - s[j]) * a2
        self.side_grid = s

    def side_at(self, t):
        return float(np.interp(t, TT, self.side_grid))

    def ball(self, t):
        x, g = self.pos(t)
        w = bw(g, self.size)
        yaw = float(np.interp(t, TT, self.yaw_grid))
        yaw = (yaw + 180) % 360 - 180
        b = Ball(x=x, ground=g, width=w, yaw=yaw, look_y=float(np.interp(t, TT, self.look_grid)),
                 shadow=(0.24, 0.27, 0.40, 0.36), shadow_soft=True)
        lift = 0.0
        m = self.move_at(t)
        if m is not None:
            t0, t1 = m[0], m[1]
            ramp = min(1.0, (t - t0) / 0.12, (t1 - t) / 0.12)
            if m[6] > 0:                                     # hopping
                n = max(1, round((t1 - t0) / 0.3))
                ph = (t - t0) / (t1 - t0) * n
                f = ph % 1.0
                lift = m[6] * w * math.sin(math.pi * f) * ramp
                land = max(0.0, 1 - f / 0.18) + max(0.0, (f - 0.86) / 0.14)
                b.sx, b.sy = 1 + 0.08 * land, 1 - 0.12 * land
            else:
                sxx, syy = walk_squash((t - t0) * self.speed + self.phase)
                b.sx, b.sy = 1 + (sxx - 1) * ramp, 1 + (syy - 1) * ramp
        for t0, t1 in self.sits:                             # settled, a little lower
            k = ease(t, t0, t0 + 0.4) * (1 - ease(t, t1 - 0.3, t1))
            if k > 0:
                b.sx, b.sy = b.sx + 0.025 * k, b.sy - 0.04 * k
        for t0, t1, amp in self.bobs:                        # talking: little bounces
            if t0 <= t <= t1:
                env = min(1.0, (t - t0) / 0.15, (t1 - t) / 0.15)
                s = abs(math.sin(math.pi * 3.1 * (t - t0))) * amp * env
                b.sx, b.sy = b.sx + 0.6 * s, b.sy - s
        for t0, t1, kw in self.faces:
            k = ease(t, t0, t0 + 0.25) * (1 - ease(t, t1 - 0.25, t1))
            if k > 0:
                b.smile += kw.get('smile', 0.0) * k
                b.worry += kw.get('worry', 0.0) * k
                b.eye_open += (kw.get('open', 1.0) - 1.0) * k
        for tb in self.blinks:
            if 0 <= t - tb < 0.2:
                b.eye_open *= 1 - math.sin(math.pi * (t - tb) / 0.2)
        b.ground = g - lift
        b._lift = lift
        b._g = g
        return b


def draw_actor_ball(ctx, b):
    """A ball, with its shadow left on the ground while it hops."""
    lift = getattr(b, '_lift', 0.0)
    if lift > 0.5:
        k = max(0.35, 1 - lift / (b.width * 0.8))
        ctx.save()
        ctx.translate(b.x, b._g + 0.012 * b.width)
        ctx.scale(0.47 * b.width * k, 0.06 * b.width * k)
        ctx.arc(0, 0, 1.25, 0, 2 * math.pi)
        r, g_, bb, a = b.shadow
        grad = cairo.RadialGradient(0, 0, 0, 0, 0, 1.25)
        grad.add_color_stop_rgba(0, r, g_, bb, a)
        grad.add_color_stop_rgba(1, r, g_, bb, 0)
        ctx.set_source(grad)
        ctx.fill()
        ctx.restore()
        b.shadow = (0, 0, 0, 0)
    draw_ball(ctx, b)


# ============================================================ the script

A = {}


def fly_ease(k):
    """Props flying into place: a gentle start (no jump off the carrier), a quick middle,
    and a small settle past the mark at the end."""
    s = smoothstep(clamp01(k))
    return s + 1.6 * s ** 3 * (1 - s)


def ring(theta, rx=318.0, ry=44.0):
    th = math.radians(theta)
    return HEARTH[0] + rx * math.sin(th), HEARTH[1] + ry * math.cos(th)


def build_actors():
    acts = {}
    order = ['lead', 'poleR', 'hideR', 'fire', 'stone2', 'wood', 'stone1', 'poleL', 'hideL', 'parent', 'child']
    sizes = {'lead': 1.08, 'poleL': 1.0, 'hideL': 0.95, 'fire': 0.97, 'stone1': 1.03, 'wood': 0.94,
             'poleR': 1.02, 'hideR': 0.98, 'stone2': 0.96, 'parent': 1.0, 'child': 0.6}
    # the hearth's place (x 850-1020) is left clear: the wood carrier waits on its left, the
    # fire maker on its right
    gather = {'lead': (1310, 918), 'poleR': (1190, 892), 'hideR': (1180, 960), 'fire': (1075, 965),
              'stone2': (1040, 884), 'wood': (790, 962), 'stone1': (785, 892), 'poleL': (690, 904),
              'hideL': (575, 940), 'parent': (450, 950), 'child': (385, 962)}
    # they come in two loose files, one a little behind the other, so what one carries
    # trailing at its side lies below the face of the one behind, or behind that one
    # (each takes the file on the side of where it is going, so no one crosses another)
    file_g = {k: (950.0 if k in ('hideR', 'fire', 'wood', 'hideL') else 902.0) for k in order}
    file_g['child'] = 962.0                                  # at the parent's side
    gap = {'parent': 0.9, 'hideR': 1.75}                     # room for the roll behind it
    x = 1090.0
    for i, k in enumerate(order):
        a = Actor(k, sizes[k], x, file_g[k], speed=1.0, seed=11 + i)
        acts[k] = a
        x -= bw(925, 1.0) * gap.get(k, 1.22)
    # arriving: along the terrace, then each veers to its place in a loose ring
    for k in order:
        a = acts[k]
        gx_, gg = gather[k]
        if k == 'child':
            a.speed = 1.8
            a.walk(0.0, gx_ - 40, file_g[k], hop=0.12)
            a.walk(a.t, gx_, gg, hop=0.12)
        else:
            a.walk(0.0, gx_ - 45, file_g[k])
            a.walk(a.t, gx_, gg)
    lead = acts['lead']
    lead.face(lead.t + 0.15, -40)                            # turns to the band
    lead.talk(4.9, 6.2)
    sL, sR = SHELTERS['L'], SHELTERS['R']
    lead.face_point(6.35, sL[0], sL[1])                      # there ...
    lead.talk(6.45, 6.85, 0.025)
    lead.face_point(7.05, sR[0], sR[1])                      # ... and there
    lead.talk(7.15, 7.55, 0.025)
    lead.face(7.8, -35)
    for k, a in acts.items():                                # listening, faces to the head ball
        if k in ('lead', 'child'):
            continue
        a.face_point(max(a.t, 4.2) + 0.1, *gather['lead'])
        a.look(4.4, 0.02)
    acts['child'].face(acts['child'].t + 0.1, 45)
    acts['child'].look(acts['child'].t, 0.05)
    F = 1.7                                                  # brisk walking for the jobs

    # the shelters: carriers take their bundles to the places
    for k, (px, pg), t0 in (('poleL', (612, 874), 7.8), ('hideL', (190, 924), 7.9),
                            ('poleR', (1290, 876), 7.7), ('hideR', (1708, 922), 7.75)):
        a = acts[k]
        a.walk(t0, px, pg, speed=F)
        site = sL if k.endswith('L') else sR
        a.face_point(a.t + 0.05, site[0], site[1] - 40)
        a.look(a.t, 0.06)
    lead.walk(7.85, 1172, 925, speed=1.2)                   # out of the poles' way
    lead.face_point(lead.t + 0.05, *HEARTH)
    lead.look(lead.t, -0.03)
    # cobbles for the hearth from the gravel bank below the brink
    acts['stone1'].walk(7.5, 805, 836, speed=F)
    acts['stone2'].walk(7.6, 1065, 834, speed=F)
    for k in ('stone1', 'stone2'):
        acts[k].face(acts[k].t + 0.05, 172 if k == 'stone1' else -172)
        acts[k].look(acts[k].t, -0.04)
    acts['stone1'].face(9.05, 35)
    acts['stone2'].face(9.15, -28)
    for k in ('stone1', 'stone2'):
        acts[k].look(9.05, -0.02)
    # wood for the fire
    acts['wood'].face(10.5, yaw_towards(-170, 18))          # turns to the little one: its wood
    acts['wood'].face_point(12.3, *HEARTH)                   # swings round to the hearth side, and goes
    acts['fire'].face_point(9.3, *HEARTH)
    acts['fire'].look(9.3, -0.03)
    # the fire maker kneels at the hearth
    acts['fire'].walk(13.6, HEARTH[0] + 152, HEARTH[1] + 12, speed=1.0)
    acts['fire'].face_point(acts['fire'].t + 0.05, *HEARTH)
    acts['fire'].look(acts['fire'].t, -0.05)
    acts['fire'].eyes(14.7, 16.2, open=0.62)                 # concentrating
    acts['fire'].eyes(16.5, 18.8, smile=1.0)

    # then everyone settles round the fire
    spots = {'lead': 128, 'wood': -160, 'stone1': -175, 'stone2': 170}
    starts = {'lead': 13.9, 'wood': 13.3, 'stone1': 12.8, 'stone2': 11.9}
    for k, th in spots.items():
        a = acts[k]
        px, pg = ring(th)
        a.walk(starts[k], px, pg, speed=F if k != 'lead' else 1.2)
        a.face_point(a.t + 0.05, *HEARTH)
        a.look(a.t, -0.03)
        a.sit(a.t + 0.2)
    for k in ('stone1', 'stone2'):                           # watching the fire being made
        acts[k].face_point(14.9, *HEARTH)
    acts['fire'].sit(acts['fire'].t + 0.2)
    acts['poleL'].walk(12.95, 630, 918, speed=1.0)            # stays by its shelter, facing the fire
    acts['poleL'].face_point(acts['poleL'].t + 0.05, *HEARTH)
    acts['poleL'].sit(acts['poleL'].t + 0.2)
    acts['hideL'].face_point(14.3, *HEARTH)
    acts['hideL'].look(14.3, -0.02)
    acts['hideL'].sit(14.6)
    acts['poleR'].face_point(14.3, *HEARTH)                   # stays by its shelter, facing the fire
    acts['poleR'].look(14.3, -0.03)
    acts['poleR'].sit(14.5)
    acts['hideR'].walk(14.4, 1688, 936, speed=1.2)            # stays by its shelter, facing the fire
    acts['hideR'].face_point(acts['hideR'].t + 0.05, *HEARTH)
    acts['hideR'].sit(acts['hideR'].t + 0.2)
    for k in ('hideL', 'wood', 'poleR', 'stone2'):
        acts[k].eyes(16.6, 18.9, smile=0.85)
    acts['poleL'].talk(19.2, 20.2, 0.025)
    acts['wood'].face_point(19.0, 640, 900)
    acts['wood'].face_point(20.6, *HEARTH)

    # the parent and the child (they sit in front, left of the hearth)
    par, ch = acts['parent'], acts['child']
    ch.walk(9.2, 620, 980, hop=0.18, dur=1.5)
    ch.face(ch.t + 0.05, -40)                                # watching the shelters go up
    ch.look(ch.t, 0.06)
    ch.eyes(10.6, 14.0, smile=0.8)
    par.walk(9.9, 690, 970, speed=1.2)                       # beside the wood carrier
    par.face_point(par.t + 0.05, *HEARTH)
    par.walk(13.4, 790, 975, speed=1.0)                      # closer, once the wood is laid
    par.face_point(par.t + 0.05, *HEARTH)
    ch.walk(13.9, 690, 980, hop=0.2, dur=0.6)                # after it, at its side
    ch.face_point(14.4, *HEARTH)
    ch.look(14.4, 0)
    par.sit(par.t + 0.2, 18.5)
    # off to the ice while the others watch the fire take: up the open way between the
    # seated balls, then one big hop down the bank (high enough to clear its edge)
    CX = 727                                                 # the open way through the ring
    ICE = (716, 741)
    ch.walk(17.2, 716, 922, hop=0.22, dur=0.5)
    ch.walk(ch.t, CX - 2, 842, hop=0.22, dur=0.5)
    ch.walk(ch.t, ICE[0], ICE[1], hop=0.95, dur=0.42)
    ch.eyes(17.1, ch.t + 0.6, smile=1.2)
    ch.walk(ch.t + 0.1, ICE[0] + 13, ICE[1] - 2, hop=0.15, dur=0.3)   # a little stamp on the ice
    tc = ch.t + 0.05
    A['crack'] = (ICE[0] + 13.0, ICE[1] - 2.0, tc)
    ch.eyes(tc, tc + 1.6, open=1.25, worry=0.9)
    ch.face(tc + 0.05, 0)
    # the parent sees where it has gone, hurries after it and goes down to the water's edge
    # beside it, where it can be seen calling (side on, at the child's own depth)
    BANK = (652, 758)
    par.face_point(18.2, *ICE)
    par.eyes(18.3, 19.4, worry=0.5)
    par.walk(18.55, CX, 905, speed=1.9)
    par.walk(par.t, CX - 3, 842, speed=1.9)
    par.walk(par.t, BANK[0], BANK[1], hop=0.6, dur=0.42)
    par.face(par.t + 0.02, yaw_towards(ICE[0] + 13 - BANK[0], 14))   # side on, so its face shows
    par.talk(max(par.t + 0.05, tc + 0.2), max(par.t, tc + 0.2) + 0.9, 0.06)
    par.eyes(19.4, par.t + 1.3, worry=1.0)
    tcall = max(par.t, tc) + 0.4
    ch.face_point(tcall, *BANK)
    ch.walk(tcall + 0.3, BANK[0] + 45, BANK[1] + 6, hop=0.22, dur=0.42)   # to the parent, in front of it
    ch.face_point(ch.t + 0.02, *BANK)
    ch.eyes(ch.t - 0.3, ch.t + 1.2, worry=0.5, open=0.9)
    par.eyes(ch.t, ch.t + 1.6, smile=0.9)
    t_back = ch.t + 0.7
    ch.walk(t_back, CX - 3, 842, hop=0.95, dur=0.42)          # back up the bank, the child first
    ch.walk(ch.t, 716, 922, hop=0.2, dur=0.5)
    ch.walk(ch.t, 690, 980, hop=0.12, dur=0.6)
    par.walk(t_back + 0.45, CX - 3, 842, hop=0.6, dur=0.42)
    par.walk(par.t, CX, 905, speed=1.5)
    par.walk(par.t, 790, 975, speed=1.5)
    par.face_point(par.t + 0.05, *HEARTH)
    ch.face_point(ch.t + 0.05, *HEARTH)
    par.sit(par.t + 0.2)
    A['t_back'] = t_back

    # dusk: the head ball turns to watch the sun go down behind the cliffs
    lead.face(24.6, 168)
    lead.look(24.6, 0.08)
    acts['poleR'].talk(25.4, 26.6, 0.025)
    # a hide being scraped by the third shelter (seen as the camera pulls back)
    acts['scraper'] = Actor('scraper', 0.99, 2010, 960, yaw=-62, seed=99)
    acts['scraper'].look(0, -0.09)                           # down at the hide
    acts['scraper'].sit(0.0)
    acts['scraper'].face(26.9, -25)                          # a glance at the camp
    acts['scraper'].look(26.9, -0.02)
    acts['scraper'].face(27.9, -62)
    acts['scraper'].look(27.9, -0.09)
    for a in acts.values():
        a.bake()
    return acts


# ============================================================ props

def outline_w(D):
    return OUTLINE * D * 0.72


def draw_pole(ctx, p0, p1, D, col=None):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    w = 0.072 * D
    ctx.move_to(*p0)
    ctx.line_to(*p1)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(w + 2 * outline_w(D))
    ctx.stroke()
    ctx.move_to(*p0)
    ctx.line_to(*p1)
    g = cairo.LinearGradient(p0[0], p0[1], p1[0], p1[1])
    g.add_color_stop_rgb(0, *(mix(col, INK, 0.25) if col else POLE_DARK))
    g.add_color_stop_rgb(1, *(col or POLE))
    ctx.set_source(g)
    ctx.set_line_width(w)
    ctx.stroke()


def draw_stone(ctx, x, y, r, col, ry=0.62):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(r, r * ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    g = cairo.LinearGradient(x - r, y - r, x + r, y + r * 0.5)
    g.add_color_stop_rgb(0, *mix(col, (0.12, 0.13, 0.18), 0.35))
    g.add_color_stop_rgb(1, *mix(col, hexrgb('#f0d2ad'), 0.25))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(max(0.8, r * 0.12))
    ctx.stroke()


class Shelter:
    """A cone of poles with a hide cover, its edge weighed down by cobbles, a guy line to
    an anchor stone; the door faces the hearth."""

    def __init__(self, key, rnd):
        cx, g, size = SHELTERS[key]
        self.key, self.cx, self.g = key, cx, g
        D = self.D = bw(g)
        self.rx = 1.62 * D * size
        self.ry = self.rx * (g - YH) / 900
        self.hgt = 2.35 * D * size
        self.apex = (cx + rnd.uniform(-0.06, 0.06) * D, g - self.hgt)
        self.door = 38.0 if cx < HEARTH[0] else -38.0
        if key == 'C':
            self.door = -30.0          # towards the camp; its guy line runs off to the right
        n = 10
        off = rnd.uniform(0, 36)
        self.poles = []
        for i in range(n):
            th = off + 360 * i / n + rnd.uniform(-8, 8)
            b = self.base(th)
            ax, ay = self.apex[0] + rnd.uniform(-0.03, 0.03) * D, self.apex[1] + rnd.uniform(-0.02, 0.04) * D
            ext = rnd.uniform(0.25, 0.5) * D
            dx, dy = ax - b[0], ay - b[1]
            ln = math.hypot(dx, dy)
            tip = (ax + dx / ln * ext, ay + dy / ln * ext)
            self.poles.append((th, b, tip))
        self.seams = sorted(rnd.uniform(-75, 75) for _ in range(4))
        self.cols = [rnd.choice(HIDES) for _ in range(6)]
        self.brush = []
        for _ in range(int(70 * size)):
            th = rnd.uniform(-95, 95)
            self.brush.append((th, rnd.uniform(0.12, 0.3), rnd.uniform(-0.15, 0.15), rnd.choice(BRUSH)))
        self.ring = []
        th = -100.0
        while th < 100:
            if not (abs(th - self.door) < 16):
                self.ring.append((th + rnd.uniform(-5, 5), rnd.uniform(0.06, 0.12) * D, rnd.choice(STONES)))
            th += rnd.uniform(12, 24)
        self.anchor = (cx - self.rx * 1.7 * (1 if self.door > 0 else -1), g + self.ry * 0.2)   # windward, away from the door
        self.stitch = [rnd.uniform(0.2, 0.85) for _ in range(3)]

    def base(self, th):
        r = math.radians(th)
        return self.cx + self.rx * math.sin(r), self.g + self.ry * math.cos(r)

    def side(self, th, u):
        """A point on the cover: u = 0 at the apex .. 1 at the base, at angle th."""
        bx, by = self.base(th)
        ax, ay = self.apex
        bulge = math.sin(math.pi * u) * 0.04 * self.D * (1 if math.sin(math.radians(th)) >= 0 else -1)
        return ax + (bx - ax) * u + bulge, ay + (by - ay) * u

    def cover_path(self, ctx, th0=-90.0, th1=90.0, u0=0.0):
        steps = 12
        pts = [self.side(th0, u0 + (1 - u0) * i / steps) for i in range(steps + 1)]
        th = th0
        arc = []
        while th < th1:
            arc.append(self.base(th))
            th += 4
        arc.append(self.base(th1))
        back = [self.side(th1, u0 + (1 - u0) * (steps - i) / steps) for i in range(steps + 1)]
        ctx.move_to(*pts[0])
        for p in pts[1:] + arc + back:
            ctx.line_to(*p)
        ctx.close_path()

    def draw(self, ctx, poles_t, cover, ring_k, guy_k, t):
        """poles_t: list of (k 0..1 of the flight, from point) per pole; cover 0..1 unfolded."""
        D = self.D
        ol = outline_w(D)
        # poles behind, then in front; the cover goes over them from the top down
        order = sorted(range(len(self.poles)), key=lambda i: math.cos(math.radians(self.poles[i][0])))
        for i in order:
            th, b, tip = self.poles[i]
            k, src = poles_t[i]
            if k <= 0:
                continue
            p0, p1 = self.flight(b, tip, k, src)
            draw_pole(ctx, p0, p1, D)
        ax, ay = self.apex
        if cover > 0:
            front_y = ay + (self.g + self.ry - ay) * cover
            ctx.save()
            ctx.rectangle(self.cx - 3 * self.rx, ay - D, 6 * self.rx, front_y - ay + D)
            ctx.clip()
            self.cover_path(ctx)
            ctx.set_source_rgb(*self.cols[0])
            ctx.fill()
            edges = [-90.0] + self.seams + [90.0]
            for j in range(len(edges) - 1):                  # hide panels
                self.cover_path(ctx, edges[j], edges[j + 1])
                ctx.set_source_rgb(*self.cols[j + 1])
                ctx.fill()
            # brush and grass stuffed round the foot
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for th, ln, lean, col in self.brush:
                p0 = self.side(th, 1.0)
                p1 = self.side(th + lean * 30, 1.0 - ln)
                ctx.move_to(*p0)
                ctx.line_to(*p1)
                ctx.set_source_rgba(*col, 0.9)
                ctx.set_line_width(max(1.0, 0.035 * D))
                ctx.stroke()
            # stitched seams
            ctx.set_dash([0.07 * D, 0.06 * D])
            for th in self.seams:
                for i in range(8):
                    pa, pb = self.side(th, 0.05 + 0.1 * i), self.side(th, 0.1 + 0.1 * i)
                    ctx.move_to(*pa)
                    ctx.line_to(*pb)
                ctx.set_source_rgba(*hexrgb('#4a3a2c'), 0.85)
                ctx.set_line_width(max(1.0, 0.02 * D))
                ctx.stroke()
            ctx.set_dash([])
            # light: the sun low on the right behind, the left side in shade; soot at the top
            self.cover_path(ctx)
            g = cairo.LinearGradient(self.cx - self.rx, 0, self.cx + self.rx, 0)
            g.add_color_stop_rgba(0, 0.12, 0.1, 0.12, 0.42)
            g.add_color_stop_rgba(0.55, 0.12, 0.1, 0.12, 0.08)
            g.add_color_stop_rgba(0.9, 0.97, 0.78, 0.55, 0.12)
            g.add_color_stop_rgba(1, 0.97, 0.78, 0.55, 0.3)
            ctx.set_source(g)
            ctx.fill()
            self.cover_path(ctx)
            g = cairo.LinearGradient(0, ay, 0, ay + self.hgt * 0.32)
            g.add_color_stop_rgba(0, *hexrgb('#3c3026'), 0.8)
            g.add_color_stop_rgba(1, *hexrgb('#3c3026'), 0)
            ctx.set_source(g)
            ctx.fill()
            # the door, its flap thrown back
            d0, d1 = self.door - 15, self.door + 15
            top = self.side(self.door, 0.48)
            ctx.move_to(*self.side(d0, 1.0))
            ctx.line_to(*top)
            ctx.line_to(*self.side(d1, 1.0))
            ctx.close_path()
            ctx.set_source_rgb(*hexrgb('#231a13'))
            ctx.fill_preserve()
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(ol)
            ctx.stroke()
            fl = self.door + (22 if self.door > 0 else -22)
            ctx.move_to(*top)
            ctx.line_to(*self.side(d1 if self.door > 0 else d0, 1.0))
            ctx.line_to(*self.side(fl + (14 if self.door > 0 else -14), 0.86))
            ctx.close_path()
            ctx.set_source_rgb(*mix(self.cols[2], hexrgb('#c9a57a'), 0.3))
            ctx.fill_preserve()
            ctx.set_source_rgb(*INK)
            ctx.stroke()
            # outline
            self.cover_path(ctx)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(ol * 1.3)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()
            ctx.restore()
            if cover < 1:                                    # the roll, still unrolling down
                x, y, rx = self.roll_at(self.roll_u(cover))
                draw_hide_roll(ctx, x, y, rx, ROLL_RY * D, -0.15 * (1 - smoothstep(clamp01(cover * 3))),
                               D, alpha=clamp01((1 - cover) / 0.12))
            # the pole tips above the cover
            for th, b, tip in self.poles:
                ax, ay = self.apex
                draw_pole(ctx, (ax + (tip[0] - ax) * 0.05, ay + 0.05 * D), tip, D)
        # cobbles on the cover's edge
        for j, (th, r, col) in enumerate(self.ring):
            k = clamp01(ring_k * len(self.ring) - j)
            if k <= 0:
                continue
            bx, by = self.base(th)
            drop = (1 - smoothstep(k)) * 0.6 * D
            draw_stone(ctx, bx, by - r * 0.25 - drop, r, col)
        draw_stone(ctx, self.anchor[0], self.anchor[1], 0.22 * D, STONES[2])
        if guy_k > 0:
            ax, ay = self.apex
            s = 1 if self.anchor[0] > self.cx else -1
            p0 = self.side(90 * s, 0.22)
            p1 = (self.anchor[0], self.anchor[1] - 0.1 * D)
            pe = (p0[0] + (p1[0] - p0[0]) * guy_k, p0[1] + (p1[1] - p0[1]) * guy_k)
            mid = ((p0[0] + pe[0]) / 2, (p0[1] + pe[1]) / 2 + 0.12 * D * guy_k)
            ctx.move_to(*p0)
            ctx.curve_to(mid[0], mid[1], mid[0], mid[1], *pe)
            ctx.set_source_rgb(*hexrgb('#3a2e22'))
            ctx.set_line_width(max(1.0, 0.018 * D))
            ctx.stroke()

    def roll_u(self, cover):
        """How far down the cone (0 apex, 1 base) the roll is: it waits where it landed
        while the cover spreads from the top down to it, then goes down with the edge."""
        return max(ROLL_U0, cover)

    def roll_at(self, u):
        """The roll at the cover's unrolling edge: centre and half length."""
        ax, ay = self.apex
        y = ay + (self.g + self.ry - ay) * u
        x = self.cx + (ax - self.cx) * (1 - min(1.0, u))
        if y <= self.g:
            hw = self.rx * (y - ay) / (self.g - ay)
        else:                                                # round the front of the foot
            hw = self.rx * math.sqrt(max(0.0, 1 - ((y - self.g) / self.ry) ** 2))
        return x, y, max(ROLL_RX * self.D, hw * 1.04)

    def flight(self, b, tip, k, src):
        """Pole ends while flying from its bundle (src: (x, y, angle, length)) into place."""
        if k >= 1 or src is None:
            return b, tip
        sx_, sy_, ang, ln = src
        u = fly_ease(k)
        fx, fy = (b[0] + tip[0]) / 2, (b[1] + tip[1]) / 2
        fl = math.hypot(tip[0] - b[0], tip[1] - b[1])
        fa = math.atan2(tip[1] - b[1], tip[0] - b[0])
        mx = sx_ + (fx - sx_) * u
        my = sy_ + (fy - sy_) * u - math.sin(math.pi * smoothstep(k)) * 0.9 * self.D
        da = (fa - ang + math.pi) % (2 * math.pi) - math.pi
        a = ang + da * u
        L = ln + (fl - ln) * u
        return ((mx - math.cos(a) * L / 2, my - math.sin(a) * L / 2),
                (mx + math.cos(a) * L / 2, my + math.sin(a) * L / 2))


POLE_T0 = {'L': 10.0, 'R': 10.2}
POLE_GAP = 0.24
COVER_T = {'L': (12.75, 13.75), 'R': (12.95, 13.95)}
CARRY = {'L': ('poleL', 'hideL'), 'R': ('poleR', 'hideR')}


def carried_at(actor, t, D, dy=0.42, side=-1.0):
    """Where a carried prop floats: beside the ball, behind it in its walk, bobbing."""
    b = actor.ball(t)
    s = actor.side_at(t)
    x = b.x + side * s * b.width * 0.78
    y = (b.ground - b.width * dy + math.sin(t * 2.4 + actor.phase * 9) * 0.03 * b.width
         - (1 - s * s) * 1.0 * b.width)                     # over the head when it changes sides
    return x, y


def shelter_state(key, t):
    S = A['shelters'][key]
    if key == 'C':
        return [(1.0, None)] * len(S.poles), 1.0, 1.0, 1.0
    carrier = A['acts'][CARRY[key][0]]
    poles = []
    for i in range(len(S.poles)):
        t0 = POLE_T0[key] + i * POLE_GAP
        k = clamp01((t - t0) / 0.55)
        bx, by = carried_at(carrier, min(t, t0), S.D)
        # leaving from just where the bundle draws it (as the outermost of those still left)
        f = -(len(S.poles) - i - 1) / 10.0
        tilt = math.atan2((0.1 - 0.08 * f) * S.D, 2.0 * S.D)
        src = (bx, by + (f * 0.12 - 0.01) * S.D, math.pi + tilt, 2.0 * S.D)
        poles.append((max(k, 1e-3) if t >= t0 else 0.0, src))
    c0, c1 = COVER_T[key]
    cover = clamp01((t - c0) / (c1 - c0))
    cover = smoothstep(cover)
    ring_k = clamp01((t - c1 - 0.05) / 0.7)
    guy_k = smoothstep(clamp01((t - c1 - 0.5) / 0.5))
    return poles, cover, ring_k, guy_k


def draw_bundle(ctx, actor, t, key):
    """The bundle of poles still to fly (before and while they go up)."""
    S = A['shelters'][key]
    D = S.D
    left = [i for i in range(len(S.poles)) if t < POLE_T0[key] + i * POLE_GAP]
    if not left:
        return
    x, y = carried_at(actor, t, D)
    ln = 2.0 * D
    n = len(left)
    for j, i in enumerate(left):
        f = (j - (n - 1) / 2) / 5.0
        draw_pole(ctx, (x + ln / 2, y + f * 0.08 * D + 0.04 * D), (x - ln / 2, y + f * 0.16 * D - 0.06 * D), D * 0.55)
    ctx.move_to(x - 0.05 * D, y - 0.2 * D)                    # a thong round the middle
    ctx.line_to(x + 0.02 * D, y + 0.12 * D)
    ctx.set_source_rgb(*hexrgb('#3a2e22'))
    ctx.set_line_width(0.05 * D)
    ctx.stroke()


def draw_roll(ctx, actor, t, key):
    """The rolled hide, carried until it flies up to the top of the cone."""
    S = A['shelters'][key]
    c0 = COVER_T[key][0]
    if t >= c0:
        return
    D = S.D
    x, y = carried_at(actor, t, D, dy=0.4, side=-0.9)
    k = ease(t, c0 - 0.45, c0)
    lx, ly, lrx = S.roll_at(ROLL_U0)                         # where the cone takes it over
    x = x + (lx - x) * k
    y = y + (ly - y) * k - math.sin(math.pi * k) * 0.5 * D
    rx = 0.55 * D + (lrx - 0.55 * D) * k
    draw_hide_roll(ctx, x, y, rx, ROLL_RY * D, -0.15, D)


ROLL_U0 = 0.16                                               # the roll lands this far down the cone
ROLL_RX, ROLL_RY = 0.3, 0.17


def draw_hide_roll(ctx, x, y, rx, ry, rot, D, alpha=1.0):
    if alpha <= 0:
        return
    ctx.save()
    if alpha < 1:
        ctx.push_group()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.rectangle(-rx, -ry, 2 * rx, 2 * ry)
    ctx.set_source_rgb(*HIDES[1])
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(outline_w(D))
    ctx.stroke()
    for dx in (-rx * 0.4, rx * 0.3):
        ctx.move_to(dx, -ry)
        ctx.line_to(dx, ry)
        ctx.set_source_rgb(*hexrgb('#4a3a2c'))
        ctx.stroke()
    ctx.save()
    ctx.translate(rx, 0)
    ctx.scale(0.45, 1)
    ctx.arc(0, 0, ry, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgb(*HIDES[2])
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.stroke()
    if alpha < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)
    ctx.restore()


# ---- the hearth

STONE_T0 = 9.15
STONE_GAP = 0.27


def hearth_stones():
    rnd = random.Random(5)
    D = bw(HEARTH[1])
    out = []
    for i in range(9):
        th = math.radians(i * 40 + rnd.uniform(-8, 8))
        x = HEARTH[0] + 0.62 * D * math.sin(th)
        y = HEARTH[1] + 0.62 * D * 0.43 * math.cos(th)
        out.append((x, y, rnd.uniform(0.12, 0.16) * D, rnd.choice(STONES), 'stone1' if i % 2 == 0 else 'stone2'))
    return out


STONE_UP = 8.2          # when each carrier starts lifting its cobbles off the bank
STONE_UP_GAP = 0.15
STONE_REST = 0.68       # their size lying down on the bank (further away), as a fraction
WOOD_T = (12.2, 12.75)  # the wood bundle flies from its carrier to the hearth


def stone_slots(name):
    """The hearth stones a carrier brings: (index into A['hstones'], slot in its pile)."""
    mine = [i for i, s in enumerate(A['hstones']) if s[4] == name]
    return [(i, j) for j, i in enumerate(mine)]


PILE = ((-1.0, 0.0), (0.0, 0.0), (1.0, 0.0), (-0.5, 1.0), (0.5, 1.0))


def stone_pile_pos(a, j, t):
    """Where the j-th cobble floats in a carrier's little heap (three below, two on top)."""
    D = bw(HEARTH[1])
    bx, by = carried_at(a, t, D, dy=0.3, side=0.95)
    ox, oy = PILE[j]
    return bx + ox * 0.25 * D, by - oy * 0.16 * D


def stone_rest_pos(a, j):
    """Where it lay on the gravel bank below the brink before it was lifted: in a row on
    the side the pile will float, clear of the carrier."""
    D = bw(HEARTH[1])
    t_up = STONE_UP + j * STONE_UP_GAP
    b = a.ball(t_up)
    sgn = 1.0 if a.side_at(t_up) >= 0 else -1.0
    return b.x + sgn * (0.72 * b.width + 0.22 * D * j), BRINK - 18 - 5 * (j % 2)


def draw_resting_stones(ctx, t):
    """The cobbles still lying on the bank (drawn with the river bed, under the terrace)."""
    for name in ('stone1', 'stone2'):
        a = A['acts'][name]
        for i, j in stone_slots(name):
            if t >= STONE_UP + j * STONE_UP_GAP:
                continue
            x, y, r, col, _ = A['hstones'][i]
            rx, ry = stone_rest_pos(a, j)
            draw_stone(ctx, rx, ry, r * STONE_REST, col)


def draw_flying_stone(ctx, i, t):
    """A hearth cobble on its way from the pile to its place in the ring, and then lying there."""
    D = bw(HEARTH[1])
    x, y, r, col, who = A['hstones'][i]
    t0 = STONE_T0 + i * STONE_GAP
    k = clamp01((t - t0) / 0.5)
    a = A['acts'][who]
    j = [jj for ii, jj in stone_slots(who) if ii == i][0]
    sx_, sy_ = stone_pile_pos(a, j, t0)
    u = fly_ease(k)
    tx, ty = x, y - r * 0.3
    px = sx_ + (tx - sx_) * u
    py = sy_ + (ty - sy_) * u - math.sin(math.pi * smoothstep(k)) * 0.8 * D
    draw_stone(ctx, px, py, r, col)


def stone_sort_g(i, t):
    x, y, r, col, who = A['hstones'][i]
    t0 = STONE_T0 + i * STONE_GAP
    g0 = A['acts'][who].pos(t0)[1]
    return g0 + (y - g0) * smoothstep(clamp01((t - t0) / 0.5))


WOOD = hexrgb('#6b5038')


def wood_bundle(x, y, D):
    """The seven sticks of the carried bundle, as (start, end) pairs."""
    return [((x - 0.32 * D, y + (j - 3) * 0.05 * D + 0.02 * D * (j % 2)),
             (x + 0.32 * D, y + (j - 3) * 0.05 * D - 0.02 * D * (j % 2))) for j in range(7)]


def wood_laid():
    """The same seven sticks laid as a little cone in the middle of the ring."""
    D = bw(HEARTH[1])
    rnd = random.Random(8)
    out = []
    for j in range(7):
        ang = math.radians(rnd.uniform(-60, 60) + 180 * (j % 2))
        ln = rnd.uniform(0.35, 0.5) * D
        cx, cy = HEARTH[0] + rnd.uniform(-0.12, 0.12) * D, HEARTH[1] - 0.05 * D
        dx, dy = math.cos(ang) * ln / 2, -abs(math.sin(ang)) * ln * 0.35
        out.append(((cx - dx, cy + 0.06 * D), (cx + dx * 0.3, cy + dy - 0.12 * D)))
    return out


def draw_wood_tie(ctx, x, y, D, alpha=1.0):
    ctx.move_to(x, y - 0.18 * D)                             # a tie round the middle
    ctx.line_to(x, y + 0.14 * D)
    ctx.set_source_rgba(*hexrgb('#3a2e22'), alpha)
    ctx.set_line_width(0.05 * D)
    ctx.stroke()


def draw_wood(ctx, t):
    """The wood, flying from its carrier to the middle of the ring (each stick turning from
    the bundle into its place), then laid as a little cone that slowly chars."""
    if t < WOOD_T[0]:
        return
    D = bw(HEARTH[1])
    k = clamp01((t - WOOD_T[0]) / (WOOD_T[1] - WOOD_T[0]))
    burnt = ease(t, 17.0, 29.0)
    ax, ay = carried_at(A['acts']['wood'], WOOD_T[0], D, dy=0.36, side=-0.95)
    laid = wood_laid()
    u = fly_ease(k)
    lift = math.sin(math.pi * smoothstep(k)) * 1.05 * D
    for j, ((b0, b1), (q0, q1)) in enumerate(zip(wood_bundle(ax, ay, D), laid)):
        if k < 1:
            p0 = (b0[0] + (q0[0] - b0[0]) * u, b0[1] + (q0[1] - b0[1]) * u - lift)
            p1 = (b1[0] + (q1[0] - b1[0]) * u, b1[1] + (q1[1] - b1[1]) * u - lift)
        else:
            p0, p1 = q0, q1
        col = mix(WOOD, hexrgb('#2a211c'), burnt * (0.5 + 0.5 * (j % 2)))
        draw_pole(ctx, p0, p1, D * (0.8 - 0.05 * min(u, 1.0)), col)
    if k < 0.3:
        mx = ax + (HEARTH[0] - ax) * u
        draw_wood_tie(ctx, mx, ay + (HEARTH[1] - ay) * u - lift, D, 1 - k / 0.3)


def draw_wood_carried(ctx, t):
    if t >= WOOD_T[0]:
        return
    a = A['acts']['wood']
    D = bw(HEARTH[1])
    x, y = carried_at(a, t, D, dy=0.36, side=-0.95)
    for p0, p1 in wood_bundle(x, y, D):
        draw_pole(ctx, p0, p1, D * 0.8, WOOD)
    draw_wood_tie(ctx, x, y, D)


def draw_drill(ctx, t):
    """A hand drill spinning on a fireboard over the hearth: smoke, then an ember."""
    if not (14.55 < t < 16.75):
        return
    D = bw(HEARTH[1])
    k = ease(t, 14.55, 14.9) * (1 - ease(t, 16.4, 16.75))
    bx, by = HEARTH[0] - 0.08 * D, HEARTH[1] - 0.22 * D - (1 - k) * 0.4 * D
    ctx.save()
    ctx.push_group()
    ctx.rectangle(bx - 0.34 * D, by - 0.035 * D, 0.68 * D, 0.07 * D)  # the board
    ctx.set_source_rgb(*hexrgb('#8a6c4c'))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(outline_w(D))
    ctx.stroke()
    wob = math.sin(t * 40) * 0.012 * D
    x0 = bx + 0.1 * D
    ctx.rectangle(x0 - 0.03 * D + wob, by - 0.62 * D, 0.06 * D, 0.6 * D)   # the drill
    ctx.set_source_rgb(*hexrgb('#a2835e'))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.stroke()
    ph = (t * 9) % 1.0                                       # bands running round it: spinning
    for j in range(5):
        yy = by - 0.6 * D + (j + ph) * 0.12 * D
        ctx.move_to(x0 - 0.03 * D + wob, yy)
        ctx.line_to(x0 + 0.03 * D + wob, yy + 0.03 * D)
        ctx.set_source_rgba(*INK, 0.5)
        ctx.set_line_width(max(1, 0.012 * D))
        ctx.stroke()
    ember = ease(t, 15.9, 16.2)
    if ember > 0:
        g = cairo.RadialGradient(x0, by, 0, x0, by, 0.09 * D)
        g.add_color_stop_rgba(0, 1, 0.75, 0.3, ember)
        g.add_color_stop_rgba(1, 1, 0.35, 0.05, 0)
        ctx.set_source(g)
        ctx.arc(x0, by, 0.09 * D, 0, 2 * math.pi)
        ctx.fill()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(k)
    ctx.restore()


def draw_fire(ctx, t):
    f = fire_at(t)
    if f <= 0:
        return
    D = bw(HEARTH[1])
    x, y = HEARTH[0], HEARTH[1] - 0.06 * D
    rnd = random.Random(3)
    tongues = []
    for j in range(7):
        ph, fq = rnd.uniform(0, 6.3), rnd.uniform(5, 9)
        off = (j - 3) * 0.06 * D
        hgt = (0.32 + 0.45 * (1 - abs(j - 3) / 3.5)) * D * f
        hgt *= 0.75 + 0.25 * math.sin(t * fq + ph) + 0.1 * math.sin(t * 17 + ph * 2)
        sway = math.sin(t * 3.1 + ph) * 0.06 * D
        tongues.append((off, hgt, sway, 0.14 * D * (0.6 + 0.4 * f)))
    for layer, col, sc in ((0, (1.0, 0.45, 0.1), 1.0), (1, (1.0, 0.72, 0.25), 0.68), (2, (1.0, 0.93, 0.7), 0.38)):
        for off, hgt, sway, wdt in tongues:
            hh, ww = hgt * sc, wdt * (0.6 + 0.4 * sc)
            if hh < 1:
                continue
            bx = x + off * (0.6 + 0.4 * sc)
            ctx.move_to(bx - ww, y)
            ctx.curve_to(bx - ww, y - hh * 0.45, bx + sway - ww * 0.2, y - hh * 0.75, bx + sway * 1.4, y - hh)
            ctx.curve_to(bx + sway + ww * 0.2, y - hh * 0.75, bx + ww, y - hh * 0.45, bx + ww, y)
            ctx.close_path()
            ctx.set_source_rgba(*col, 0.92)
            ctx.fill()
    # sparks
    for j in range(10):
        life = 1.3
        tb = j * 0.37 + rnd.uniform(0, 0.3)
        age = ((t - tb) % 3.7)
        if age > life:
            continue
        u = age / life
        sx_ = x + rnd.uniform(-0.2, 0.2) * D + math.sin(age * 5 + j) * 0.08 * D - u * 0.25 * D
        sy_ = y - 0.4 * D * f - u * 1.4 * D
        ctx.arc(sx_, sy_, max(0.8, 0.012 * D), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.7, 0.3, f * (1 - u))
        ctx.fill()


def draw_smoke(ctx, t):
    """Smoke from the drill and then the fire, drifting off to the left."""
    D = bw(HEARTH[1])
    rnd = random.Random(17)
    for j in range(46):
        tb = 15.3 + j * 0.33 + rnd.uniform(0, 0.2)
        age = t - tb
        if age <= 0 or age > 7.0:
            continue
        drill = tb < 16.5
        strength = 0.4 if drill else 0.35 + 0.65 * fire_at(tb)
        u = age / 7.0
        x = HEARTH[0] - 0.05 * D - age * 0.2 * D * (1 + age * 0.15) + math.sin(age * 1.3 + j) * 0.12 * D
        y = HEARTH[1] - 0.55 * D - age * 0.62 * D
        r = (0.12 + 0.3 * age) * D * (0.6 if drill else 1.0)
        a = 0.16 * strength * (1 - u) ** 1.3 * min(1, age / 0.4)
        col = mix(hexrgb('#b9b6b6'), hexrgb('#59607a'), u * 0.7)
        g = cairo.RadialGradient(x, y, 0, x, y, r)
        g.add_color_stop_rgba(0, *col, a)
        g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g)
        ctx.arc(x, y, r, 0, 2 * math.pi)
        ctx.fill()


def draw_crack(ctx, t):
    if 'crack' not in A:
        return
    cx, cy, t0 = A['crack']
    k = ease(t, t0, t0 + 0.18)
    if k <= 0:
        return
    rnd = random.Random(4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    n = 9
    for j in range(n):
        ang = 2 * math.pi * (j + rnd.uniform(-0.3, 0.3)) / n
        ln = rnd.uniform(26, 52) * k
        x, y = cx, cy + 2
        ctx.move_to(x, y)
        for s in range(4):
            a2 = ang + (0.35 if s % 2 else -0.35) * rnd.uniform(0.5, 1.0)   # zigzag
            x += math.cos(a2) * ln / 4
            y += math.sin(a2) * ln / 4 * 0.45
            ctx.line_to(x, y)
        ctx.set_source_rgba(0.16, 0.2, 0.28, 0.9)
        ctx.set_line_width(2.2)
        ctx.stroke_preserve()
        ctx.set_source_rgba(0.95, 0.97, 1.0, 0.5)
        ctx.set_line_width(0.6)
        ctx.stroke()


SCRAPE_HZ = 1.15                                             # pull strokes a second


def scrape_phase(t):
    """0..1 through one stroke: a pull towards the ball (to 0.62), then lifted and back."""
    return (t * SCRAPE_HZ) % 1.0


def scrape_lean(t):
    """How far the ball leans into the pull: 0 .. 1."""
    p = scrape_phase(t)
    return smoothstep(p / 0.62) if p < 0.62 else 1 - smoothstep((p - 0.62) / 0.38)


def hide_spot(b):
    D = b.width
    return b.x - 1.22 * D, b.ground + 0.2 * D, D           # on its left, on the snow


def draw_pegged_hide(ctx, t, b):
    """A hide pegged out flesh side up: a skin's outline with its leg flaps, the hairy rim
    showing, a pale band where it has been scraped, a peg at each flap."""
    hx, hy, D = hide_spot(b)
    L, Wd = 0.6 * D, 0.5 * D                                 # half length, half width (before flattening)
    fy = (hy - YH) / 900                                     # flattened as the ground is there
    pts = []
    rnd = random.Random(7)
    flaps = (25, 155, 205, 335, 90, 270)                     # legs at the corners, neck and tail
    for i in range(48):
        a = 2 * math.pi * i / 48
        deg = math.degrees(a)
        r = 1.0 + 0.04 * math.sin(5 * a + 1.3) + rnd.uniform(-0.02, 0.02)
        for fd in flaps:
            dd = (deg - fd + 180) % 360 - 180
            r += 0.2 * math.exp(-(dd / 9.0) ** 2)
        pts.append((hx + math.cos(a) * L * r, hy + math.sin(a) * Wd * r * fy))
    def outline():
        ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path()
    # its shadow-softened edge on the snow
    ctx.save()
    outline()
    ctx.set_source_rgb(*hexrgb('#6e5236'))                   # the hair showing at the rim
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(outline_w(D))
    ctx.stroke()
    ctx.restore()
    # flesh side, inset from the rim
    ctx.save()
    ctx.translate(hx, hy)
    ctx.scale(0.86, 0.8)
    ctx.translate(-hx, -hy)
    outline()
    ctx.restore()
    ctx.set_source_rgb(*hexrgb('#d9c4a0'))
    ctx.fill()
    # the scraped band (paler), along the strokes
    ctx.save()
    ctx.translate(hx + 0.2 * D, hy)
    ctx.scale(0.34 * D, 0.14 * D)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(*hexrgb('#efe4cc'), 0.9)
    ctx.fill()
    # pegs at the flaps
    for fd in flaps[:4]:
        a = math.radians(fd)
        px_, py_ = hx + math.cos(a) * L * 1.12, hy + math.sin(a) * Wd * 1.12 * fy
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(px_, py_ + 0.01 * D)
        ctx.line_to(px_ + 0.015 * D, py_ - 0.13 * D)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(0.05 * D + 2 * outline_w(D))
        ctx.stroke_preserve()
        ctx.set_source_rgb(*POLE)
        ctx.set_line_width(0.05 * D)
        ctx.stroke()


def draw_scraper_tool(ctx, t, b):
    """A flint end-scraper drawn over the hide towards the ball, then lifted and taken back;
    curls of scraped fat left along the way."""
    hx, hy, D = hide_spot(b)
    p = scrape_phase(t)
    x0, x1 = hx - 0.12 * D, hx + 0.52 * D                     # the stroke, towards the ball
    if p < 0.62:
        u = smoothstep(p / 0.62)
        x, lift = x0 + (x1 - x0) * u, 0.0
    else:
        u = smoothstep((p - 0.62) / 0.38)
        x, lift = x1 + (x0 - x1) * u, math.sin(math.pi * u)
    y = hy - 0.07 * D - lift * 0.16 * D
    # scraped curls: a few flecks behind the tool on this pull
    if p < 0.62:
        rnd = random.Random(int(t * SCRAPE_HZ))
        for j in range(4):
            fx = x0 + (x - x0) * rnd.uniform(0.2, 0.95)
            ctx.arc(fx, hy - 0.01 * D + rnd.uniform(-0.04, 0.04) * D, 0.018 * D, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexrgb('#f6efdd'), 0.9)
            ctx.fill()
    # the scraper: a thick flake, its working end down
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.35 + 0.25 * lift)
    w2, h2 = 0.15 * D, 0.085 * D
    ctx.move_to(-w2, -h2 * 0.6)
    ctx.curve_to(-w2 * 0.3, -h2 * 1.3, w2 * 0.7, -h2 * 1.1, w2, -h2 * 0.1)
    ctx.curve_to(w2 * 1.05, h2 * 0.7, w2 * 0.5, h2 * 1.05, 0, h2)
    ctx.curve_to(-w2 * 0.6, h2 * 0.95, -w2 * 1.1, h2 * 0.3, -w2, -h2 * 0.6)
    ctx.close_path()
    g = cairo.LinearGradient(0, -h2, 0, h2)
    g.add_color_stop_rgb(0, *hexrgb('#c3c9cf'))
    g.add_color_stop_rgb(1, *hexrgb('#7f8892'))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(outline_w(D))
    ctx.stroke()
    ctx.move_to(-w2 * 0.4, -h2 * 0.5)                          # a flake scar
    ctx.curve_to(-w2 * 0.1, -h2 * 0.1, w2 * 0.3, -h2 * 0.2, w2 * 0.55, -h2 * 0.55)
    ctx.set_source_rgba(1, 1, 1, 0.45)
    ctx.set_line_width(max(1.0, 0.012 * D))
    ctx.stroke()
    ctx.restore()


# ============================================================ build and render

def build():
    A['set'] = RS.build_set(keep_clear=[(HEARTH[0], HEARTH[1], 200, 40), (415, 898, 220, 30), (1470, 890, 220, 30),
                                        (1960, 900, 200, 30), (1850, 985, 130, 25)],
                                fg_skip=(100, 2200))
    A['sky'] = RS.Sky()
    A['film'] = FilmLook(W, H, bar=BAR, grain=2.0, vignette=0.34)
    A['acts'] = build_actors()
    rnd = random.Random(31)
    A['shelters'] = {k: Shelter(k, rnd) for k in SHELTERS}
    A['hstones'] = hearth_stones()


def paint_graded(ctx, surf, cam, D, amount, alpha=1.0):
    if amount < 0.004:
        RS.paint(ctx, surf, cam, D, alpha)
        return
    ctx.save()
    ctx.push_group()
    RS.paint(ctx, surf, cam, D, alpha)
    fog_over(ctx, DUSK_TINT, amount)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()


class Item:
    """One thing on the terrace to draw in depth order: a ball with its props, a shelter,
    a hearth stone, the wood, the fire. nat is its sort key (ground line first)."""

    def __init__(self, key, nat, draw):
        self.key, self.nat, self.draw = key, nat, draw


def draw_actor(ctx, k, a, t):
    if k in ('poleL', 'poleR'):                              # carried behind the ball
        draw_bundle(ctx, a, t, k[-1])
    b = a.ball(t)
    if k == 'scraper':
        draw_pegged_hide(ctx, t, b)
        b.x -= 0.05 * b.width * scrape_lean(t)               # leaning into the pull
    draw_actor_ball(ctx, b)
    if k in ('hideL', 'hideR'):
        draw_roll(ctx, a, t, k[-1])
    if k == 'wood':
        draw_wood_carried(ctx, t)
    if k == 'scraper':
        draw_scraper_tool(ctx, t, a.ball(t))
    if k in ('stone1', 'stone2'):
        draw_carried_stones(ctx, a, t)


def draw_hearth_middle(ctx, t):
    draw_wood(ctx, t)
    draw_drill(ctx, t)
    draw_fire(ctx, t)


def scene_items(t):
    """Everything up on the terrace at time t."""
    acts = A['acts']
    out = []
    for k, a in acts.items():
        b = a.ball(t)
        if b._g < BRINK - 4 or b.x < -300 or b.x > W + 400:
            continue
        out.append(Item(k, (b._g, 1.0), lambda ctx, k=k, a=a: draw_actor(ctx, k, a, t)))
    for key, S in A['shelters'].items():
        poles, cover, ring_k, guy_k = shelter_state(key, t)
        # a pole in flight is drawn on its own, at a depth moving from its carrier's (just
        # behind the ball, like the bundle) to the shelter's; the shelter draws the rest
        landed = [(k if k >= 1 else 0.0, src) for k, src in poles]
        out.append(Item('S' + key, (S.g, 0.0),
                        lambda ctx, S=S, st=(landed, cover, ring_k, guy_k): S.draw(ctx, *st, t)))
        if key == 'C':
            continue
        gc = acts[CARRY[key][0]].pos(POLE_T0[key])[1]
        for i, (k, src) in enumerate(poles):
            if 0 < k < 1:
                g = gc + (S.g - gc) * smoothstep(clamp01((k - 0.55) / 0.45))
                out.append(Item('P%s%d' % (key, i), (g, 0.9),
                                lambda ctx, S=S, i=i, k=k, src=src:
                                draw_pole(ctx, *S.flight(S.poles[i][1], S.poles[i][2], k, src),
                                          S.D * (0.55 + 0.45 * smoothstep(k)))))
    for i, (x, y, r, col, who) in enumerate(A['hstones']):
        if t >= STONE_T0 + i * STONE_GAP:
            out.append(Item('F%d' % i, (stone_sort_g(i, t), 2.0),
                            lambda ctx, i=i: draw_flying_stone(ctx, i, t)))
    if WOOD_T[0] <= t < WOOD_T[1]:
        gw = acts['wood'].pos(WOOD_T[0])[1]
        k = smoothstep(clamp01((t - WOOD_T[0]) / (WOOD_T[1] - WOOD_T[0])))
        out.append(Item('WF', (gw + (HEARTH[1] - gw) * k, 2.0), lambda ctx: draw_wood(ctx, t)))
    elif t >= WOOD_T[1]:
        out.append(Item('HC', (HEARTH[1], 0.5), lambda ctx: draw_hearth_middle(ctx, t)))
    return out


SWAP_FRAMES = 6         # two things that swap depth while touching cross-fade over this many frames


def draw_items(ctx, t, below):
    """Balls, shelters, the hearth and its stones on the terrace, back to front (or, with
    below, the things down on the river bed: cobbles still lying on the gravel bank and the
    child out on the ice).

    Things are drawn in the order of their ground lines. When that order changes between
    two things that overlap on screen, one would pop in front of the other; so the order is
    taken from each of the last few frames (with everything where it is now) and the
    different orders are blended: a swap becomes a quick dissolve."""
    acts = A['acts']
    if below:
        draw_resting_stones(ctx, t)
        draw_crack(ctx, t)
        bs = []
        for k, a in acts.items():
            b = a.ball(t)
            if b._g < BRINK - 4 and -300 < b.x < W + 400:
                bs.append((b._g, k, b))
        for g, k, b in sorted(bs, key=lambda e: (e[0], e[1])):
            draw_actor_ball(ctx, b)
        return
    items = scene_items(t)
    byk = {it.key: it for it in items}
    now = {k: it.nat for k, it in byk.items()}
    orders = {}
    for j in range(SWAP_FRAMES):
        tj = t - j / FPS
        if tj < 0:
            break
        then = now if j == 0 else {it.key: it.nat for it in scene_items(tj)}
        order = tuple(sorted(byk, key=lambda k: (then.get(k, now[k]), k)))
        orders[order] = orders.get(order, 0) + 1
    if len(orders) == 1:
        for k in next(iter(orders)):
            byk[k].draw(ctx)
        return
    total = 0
    for order, wgt in sorted(orders.items(), key=lambda e: -e[1]):
        total += wgt
        ctx.push_group()
        for k in order:
            byk[k].draw(ctx)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(wgt / total)


def draw_carried_stones(ctx, a, t):
    """Cobbles lifted off the gravel bank, floating by the ball until they fly to the hearth."""
    D = bw(HEARTH[1])
    for i, j in stone_slots(a.name):
        x, y, r, col, who = A['hstones'][i]
        t_up = STONE_UP + j * STONE_UP_GAP
        t0 = STONE_T0 + i * STONE_GAP
        if t < t_up or t >= t0:
            continue
        k = ease(t, t_up, t_up + 0.55)
        rx, ry = stone_rest_pos(a, j)
        px, py = stone_pile_pos(a, j, t)
        draw_stone(ctx, rx + (px - rx) * k, ry + (py - ry) * k - math.sin(math.pi * k) * 0.25 * D,
                   r * (STONE_REST + (1 - STONE_REST) * k), col)


def draw_graded_items(ctx, t, below, dusk, glow):
    """draw_items in a group of its own, with the dusk grade and the firelight on it."""
    ctx.push_group()
    draw_items(ctx, t, below)
    fog_over(ctx, DUSK_TINT, GRADE['act'] * dusk)
    if glow > 0:                                             # firelight on the balls and hides near it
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


def caption_shade(ctx, cx, cy, rx, ry, a):
    """A soft dark pool behind a caption so it reads on the bright snow and sky."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0.0, 0.04, 0.05, 0.07, 0.34 * a)
    g.add_color_stop_rgba(0.55, 0.04, 0.05, 0.07, 0.2 * a)
    g.add_color_stop_rgba(1.0, 0.04, 0.05, 0.07, 0.0)
    ctx.set_source(g)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def render_frame(n):
    t = n / FPS
    dusk = dusk_at(t)
    S = A['set']
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    cam = Dolly(pull_at(t))

    A['sky'].draw(ctx, dusk)
    sun = A['sky'].sun_at(dusk)
    paint_graded(ctx, S['ridges'], cam, DIST['ridges'], GRADE['ridges'] * dusk)
    paint_graded(ctx, S['cliff'], cam, DIST['cliff'], GRADE['cliff'] * dusk)
    ctx.save()
    ctx.push_group()
    RS.paint(ctx, S['river']['surf'], cam, DIST['river'])
    sun_up = 1 - ease(t, 26.5, 29.5)
    RS.paint(ctx, S['river']['glow'], cam, DIST['river'], alpha=(1 - 0.5 * dusk) * sun_up)
    sh = RS.river_shimmer(S['river'], t, sun[0], warm=0.4 + 0.6 * sun_up)
    ctx.save()
    cam.apply(ctx, DIST['river'])
    ctx.set_source_surface(sh, 0, RS.sy(S['river']['y0']))
    ctx.paint()
    ctx.restore()
    fog_over(ctx, DUSK_TINT, GRADE['river'] * dusk)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()
    paint_graded(ctx, S['gravel'], cam, DIST['gravel'], GRADE['gravel'] * dusk)

    # the river bed's actors (the child on the ice), then the terrace over them
    f = fire_at(t)
    glow = f * (0.25 + 0.75 * dusk)
    ctx.save()
    cam.apply(ctx, 1.0)
    ctx.translate(OX, OY)
    draw_graded_items(ctx, t, True, dusk, glow)
    ctx.restore()
    paint_graded(ctx, S['terrace'], cam, DIST['terrace'], GRADE['terrace'] * dusk)

    ctx.save()
    cam.apply(ctx, 1.0)
    ctx.translate(OX, OY)
    if glow > 0:                                             # firelight on the snow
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
    draw_graded_items(ctx, t, False, dusk, glow)
    draw_smoke(ctx, t)
    ctx.restore()
    paint_graded(ctx, S['fg'], cam, DIST['fg'], GRADE['fg'] * dusk)

    # captions
    a = ease(t, PLACE[0], PLACE[0] + 0.7) * (1 - ease(t, PLACE[1] - 0.7, PLACE[1]))
    if a > 0:
        caption_shade(ctx, 530, 228, 540, 100, a * 0.85)
        draw_text(ctx, '남한강 상류 · 지금의 충북 단양 수양개', 150, 205, a, font='caption', size=40, tracking=0.1)
    t0, t1 = CAPTION
    ca = ease(t, t0, t0 + 1.2) * (1 - ease(t, t1 - 1.0, t1))
    if ca > 0:
        caption_shade(ctx, 560, 262, 600, 150, ca)
    draw_text(ctx, '강가의 높고 평평한 땅에 머물렀다', 150, 205, ca, font='caption', size=54, tracking=0.06)
    cb = ease(t, t0 + 1.0, t0 + 2.2) * (1 - ease(t, t1 - 1.0, t1))
    draw_text(ctx, '장대를 세우고 가죽이나 풀을 덮은 막집', 152, 205 + 54 * 1.5, cb, font='caption', size=32, tracking=0.14)

    white = 1 - ease(t, 0.0, 1.1)
    black = ease(t, *FADE_OUT)
    A['film'].apply(surf, n, fade_white=white, fade_black=black, white=(246, 246, 244))
    surf.flush()
    return bytes(surf.get_data()), n


if __name__ == '__main__':
    run('ch01_s03', render_frame, N_FRAMES, FPS, W, H, build=build)
