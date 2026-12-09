"""Balls with a script, shared by the chapter 1 scenes on the river terrace.

An Actor walks and hops between spots on the terrace (base coordinates: x across, g the
ground line, as in riverside), turns, talks (little bobs), changes its eyes, sits.
Everything is sampled on a time grid once the script is written (bake). Moved here from
chapter 1 scene 3, with the scene length as a parameter.
"""

import math
import random

import numpy as np
import cairocffi as cairo

from cbkit import Ball, draw_ball, smoothstep, walk_squash, SIDE_YAW, WALK_PERIOD, \
    WALK_SPEED_BALL_WIDTHS, WALK_RAMP, travel
from riverside import YH
import faces

DT = 1 / 120


def bw(g, size=1.0):
    """Ball width at ground line g on the terrace (things scale with g - YH)."""
    return 0.2968 * (g - YH) * size


def ease(t, a, b):
    return smoothstep((t - a) / (b - a))


def yaw_towards(dx, dg):
    """Facing for a direction on the ground (dx screen px, dg depth px; + = towards us)."""
    phi = math.degrees(math.atan2(dx, dg * 2.6))
    a = abs(phi)
    yaw = a * SIDE_YAW / 90 if a <= 90 else SIDE_YAW + (a - 90) * (180 - SIDE_YAW) / 90
    return math.copysign(yaw, phi)


class Actor:
    """A ball with a script: walks and hops between spots, turns, talks (bobs), and
    changes its eyes. Everything is sampled on a time grid once the script is written."""

    def __init__(self, name, size, x, g, yaw=SIDE_YAW, speed=1.0, seed=0, dur=60.0):
        self.name, self.size, self.speed = name, size, speed
        self.dur = dur
        self.x0, self.g0, self.yaw0 = x, g, yaw
        self.x, self.g, self.t = x, g, 0.0
        self.moves = []          # (t0, t1, x0, g0, x1, g1, hop)
        self.keys = []           # (t, yaw) faced from then on
        self.looks = [(0.0, 0.0)]
        self.bobs = []           # (t0, t1, amp)
        self.faces = []          # (t0, t1, dict)
        self.sits = []           # (t0, t1)
        self.exprs = []          # (t0, t1, name, k, ramp): named expressions (faces.py)
        rnd = random.Random(seed)
        self.phase = rnd.uniform(0, WALK_PERIOD)
        self.blinks, tb = [], rnd.uniform(0.6, 3.0)
        while tb < dur:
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

    def sit(self, t0, t1=1e9):
        self.sits.append((t0, t1))

    def expr(self, t0, t1, name, k=1.0, ramp=0.25):
        """Wear a named expression (faces.py) from t0 to t1, easing in and out over ramp
        seconds. Later-starting ones are laid over earlier ones, so a whole-scene base
        expression can be broken by short reactions. k scales how strongly it shows; it
        only weakens expressions of the same kind of eye as what is under it (a change to
        closed arcs, X and the like is always made in full). Once an actor has any, eyes()
        no longer shapes its eyes; blinks still do."""
        if name not in faces.EXPR:
            raise KeyError(f'no expression {name!r}')
        ramp = max(1e-3, min(ramp, (t1 - t0) / 2))
        self.exprs.append((t0, t1, name, k, ramp))

    def face_at(self, t):
        if not self.exprs:
            return None
        f = faces.EXPR['neutral']
        for t0, t1, name, k, ramp in sorted(self.exprs, key=lambda e: e[0]):
            env = ease(t, t0, t0 + ramp) * (1 - ease(t, t1 - ramp, t1))
            if env > 0:
                g = faces.EXPR[name]
                f = faces.blend(f, g, env if faces.kinds_differ(f, g) else k * env)
        return f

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
        if self.exprs:                   # no blink right by a change of kind of eye (that is a squeeze already)
            self.blinks = [tb for tb in self.blinks
                           if not faces.kinds_differ(self.face_at(tb - 0.45), self.face_at(tb + 0.5))]
        TT = self.TT = np.arange(0.0, self.dur + 1.0, DT)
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
        return float(np.interp(t, self.TT, self.side_grid))

    def ball(self, t):
        x, g = self.pos(t)
        w = bw(g, self.size)
        yaw = float(np.interp(t, self.TT, self.yaw_grid))
        yaw = (yaw + 180) % 360 - 180
        b = Ball(x=x, ground=g, width=w, yaw=yaw, look_y=float(np.interp(t, self.TT, self.look_grid)),
                 shadow=(0.24, 0.27, 0.40, 0.36), shadow_soft=True, face=self.face_at(t))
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
                if not self.exprs:
                    b.eye_open += (kw.get('open', 1.0) - 1.0) * k
        for tb in self.blinks:
            if 0 <= t - tb < 0.2:
                b.eye_open *= 1 - math.sin(math.pi * (t - tb) / 0.2)
        if self.exprs:
            b.fx_side = self.side_at(t)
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


def carried_at(actor, t, D, dy=0.42, side=-1.0):
    """Where a carried prop floats: beside the ball, behind it in its walk, bobbing."""
    b = actor.ball(t)
    s = actor.side_at(t)
    x = b.x + side * s * b.width * 0.78
    y = (b.ground - b.width * dy + math.sin(t * 2.4 + actor.phase * 9) * 0.03 * b.width
         - (1 - s * s) * 1.0 * b.width)                     # over the head when it changes sides
    return x, y
