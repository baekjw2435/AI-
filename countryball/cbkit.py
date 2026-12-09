"""Countryball drawing and animation helpers (Cairo + ffmpeg).

Style rules taken from the reference clip:
- flat fill, thick black outline, flat dark ellipse shadow on the ground
- white eyes with a black outline and no pupils; mood is shown only by eye shape
- no mouth, no limbs
- walking = squash and stretch with the bottom pinned to the ground (no hop)

All sizes are relative to the ball's rest width, so a ball can be drawn at any size.
"""

import math
import subprocess
from dataclasses import dataclass

import cairocffi as cairo


# ---------------------------------------------------------------- easing / timing

def clamp01(t):
    return 0.0 if t < 0 else 1.0 if t > 1 else t


def lerp(a, b, t):
    return a + (b - a) * t


def smoothstep(t):
    t = clamp01(t)
    return t * t * (3 - 2 * t)


def ease_in(t):
    t = clamp01(t)
    return t * t


def ease_out_back(t, overshoot=1.70158):
    t = clamp01(t) - 1
    return 1 + t * t * ((overshoot + 1) * t + overshoot)


def triangle(phase):
    """0 at phase 0, 1 at phase 0.5, back to 0 at phase 1 (repeats every 1)."""
    f = phase % 1.0
    return 1 - abs(2 * f - 1)


# Walk measured from the reference clip (steady part, camera still): one squash
# per ~0.32 s, height -9.5 % and width +5.5 % at full squash, bottom stays on the
# ground, near-linear tween.
WALK_PERIOD = 1 / 3
WALK_SQUASH_H = 0.095
WALK_SQUASH_W = 0.055
WALK_SPEED_BALL_WIDTHS = 1.2      # per second
SIDE_YAW = 53                     # degrees; how far the face turns when walking sideways


def walk_squash(t_walk):
    """(sx, sy) for a ball that has been walking for t_walk seconds."""
    s = triangle(t_walk / WALK_PERIOD)
    return 1 + WALK_SQUASH_W * s, 1 - WALK_SQUASH_H * s


WALK_RAMP = 0.1                   # seconds to speed up / slow down at each end of a walk


def walk_distance(cycles, ball_width, ramp=WALK_RAMP):
    """Distance for a walk of whole squash cycles that cruises at the measured speed."""
    return WALK_SPEED_BALL_WIDTHS * ball_width * (cycles * WALK_PERIOD - ramp)


def travel(t, duration, distance, ramp=WALK_RAMP):
    """Distance covered after t seconds: constant speed with short ramps at both ends."""
    t = min(max(t, 0.0), duration)
    ramp = min(ramp, duration / 2)
    v = distance / (duration - ramp)
    if t < ramp:
        return 0.5 * v * t * t / ramp
    if t > duration - ramp:
        r = duration - t
        return distance - 0.5 * v * r * r / ramp
    return 0.5 * v * ramp + v * (t - ramp)


# ---------------------------------------------------------------- the ball

@dataclass
class Ball:
    x: float                      # centre x of the ball's bottom
    ground: float                 # y of the ground line
    width: float = 300            # rest width in px
    aspect: float = 0.98          # rest height / width
    color: tuple = (0.59, 0.59, 0.59)
    sx: float = 1.0               # squash/stretch, applied from the bottom centre
    sy: float = 1.0
    yaw: float = 0.0              # face direction in degrees; + = facing right
    eye_open: float = 1.0         # 1 = open, 0 = shut (vertical squeeze of open eyes)
    smile: float = 0.0            # cheeks push the eyes up: 0 none, 1 happy squint,
                                  # about 2 leaves only a thin white band
    closed: float = 0.0           # >0 draws closed ^ ^ arcs at this scale instead
    look_y: float = 0.0           # eyes moved up by this fraction of the ball's height
    worry: float = 0.0            # 0 round eyes, 1 worried "puppy" eyes (lids slope up inwards)
    shadow: tuple = (0, 0, 0, 0.16)   # ground shadow colour (r, g, b, alpha)
    shadow_soft: bool = False     # soft-edged shadow (e.g. on snow) instead of a flat one
    face: object = None           # a Face (see below): when set, it shapes the eyes instead of
                                  # smile / closed / worry; eye_open still squeezes (blinks)
    fx_side: float = None         # side of the head for sweat / anger marks (-1..1, smooth);
                                  # None: from the sign of yaw


# ---------------------------------------------------------------- expressions
#
# An expression is a Face: two EyeShapes (the eye on our left, then the one on our
# right) and a few extras (tears, sweat, an anger mark...). An eye is the round
# white eye, optionally pushed up by the cheek (smile) or given worried lids, then
# cut by straight-or-bowed lids from above and below. Or it is drawn as a mark
# instead of the white: closed arcs, a line, > <, X, a spiral, a dot.
#
# Eye units: u across the eye, + towards the face centre, v down, both in half-sizes
# of the round eye (so the round eye spans -1..1 both ways).

@dataclass
class EyeShape:
    open: float = 1.0      # vertical squeeze, as Ball.eye_open (marks flatten to a line at 0)
    size: float = 1.0      # whole eye scale
    dy: float = 0.0        # shift down, in eye half-heights (- = up)
    smile: float = 0.0     # cheek pushing up from below, as Ball.smile
    worry: float = 0.0     # worried lids, as Ball.worry
    top: float = -1.5      # top lid: v where it crosses the middle (-1 or less = no lid)
    top_tilt: float = 0.0  # + = inner end lower (frown), - = inner end higher (sad)
    top_bow: float = 0.0   # + = sags in the middle, - = arches up
    bot: float = 1.5       # bottom lid: v where it crosses the middle (1 or more = no lid)
    bot_tilt: float = 0.0  # + = inner end lower
    bot_bow: float = 0.0   # + = sags in the middle, - = arches up (cheeky squint)
    tint: float = 0.0      # 0 white, 1 red (rage)
    mark: str = ''         # instead of the white: arc (closed, bowed up), cup (closed, bowed
                           # down), line, chev (> <, pointing in), x, spiral, dot
    bend: float = 0.0      # for line: + = sags in the middle; for chev: how far it opens
    tilt: float = 0.0      # for line: + = inner end lower
    square: float = 0.0    # 0 round, 1 rounded-square (eyes stretched wide open)
    shade: float = 0.0     # grey shadow inside the top of the eye (strain)
    water: float = 0.0     # tears welling up inside the eye: fraction of its height
    lid: float = 0.0       # weight of the upper lid's line (heavy, drooping lids)


@dataclass
class Face:
    a: EyeShape            # the eye on our left as we look at the ball
    b: EyeShape            # the eye on our right
    tears: float = 0.0     # streams running down from the eyes
    drop: float = 0.0      # a tear standing at the outer corner of each eye
    sweat: float = 0.0     # a sweat drop on the side of the head
    vein: float = 0.0      # an anger mark on the upper head
    gloom: float = 0.0     # dark vertical lines over the brow (dread)
    blush: float = 0.0     # pink under the eyes
    strain: float = 0.0    # short tension lines at the outer lower corner of each eye
    sparkle: float = 0.0   # little sparkles about the head (awe)


OUTLINE = 0.022        # body outline width / ball width
EYE_OUTLINE = 0.65     # eye outline width / body outline width
ARC_LINE = 0.75        # closed ^ ^ arc width / body outline width
EYE_W, EYE_H = 0.28, 0.29
EYE_Y = 0.41           # eye centre, fraction of height from the top
EYE_SPREAD = 24        # degrees between the face centre and each eye
EYE_RADIUS = 0.42      # how far round the ball the eyes sit (fraction of width)


def _body_path(ctx, cx, bottom, w, h, n_top=2.18, n_bottom=2.35, steps=240):
    """Slightly squarish ball (superellipse halves), bottom a touch flatter than the top.

    Exponents fitted to the reference ball's row-width profile."""
    a, b = w / 2, h / 2
    cy = bottom - b
    for i in range(steps):
        t = 2 * math.pi * i / steps
        c, s = math.cos(t), math.sin(t)
        n = n_bottom if s > 0 else n_top
        x = cx + a * math.copysign(abs(c) ** (2 / n), c)
        y = cy + b * math.copysign(abs(s) ** (2 / n), s)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.close_path()


def _eyes(ball, w, h, top):
    """Visible eyes as (centre x, centre y, width, height, side), far eye first.
    side is -1 for the ball's left-hand eye (as we look at it) and +1 for the other."""
    eyes = []
    for side in (-1, 1):
        ang = math.radians(ball.yaw + side * EYE_SPREAD)
        cos_a = math.cos(ang)
        if cos_a <= 0.02:
            continue
        ex = ball.x + EYE_RADIUS * w * math.sin(ang)
        ey = top + (EYE_Y - ball.look_y) * h
        ew = EYE_W * w * cos_a ** 0.7
        eh = EYE_H * ball.width * ball.sy     # eyes keep their height when the body widens
        eyes.append((cos_a, ex, ey, ew, eh, side))
    eyes.sort()                                   # most turned-away eye drawn first
    return [e[1:] for e in eyes]


def draw_ball(ctx, ball):
    w = ball.width * ball.sx
    h = ball.width * ball.aspect * ball.sy
    bottom = ball.ground
    top = bottom - h
    line = OUTLINE * ball.width
    eye_line = line * EYE_OUTLINE

    # shadow
    ctx.save()
    ctx.translate(ball.x, bottom + 0.012 * ball.width)
    ctx.scale(0.47 * w, 0.06 * ball.width)
    ctx.arc(0, 0, 1.25 if ball.shadow_soft else 1, 0, 2 * math.pi)
    if ball.shadow_soft:
        r, g, b, a = ball.shadow
        grad = cairo.RadialGradient(0, 0, 0, 0, 0, 1.25)
        grad.add_color_stop_rgba(0, r, g, b, a)
        grad.add_color_stop_rgba(0.6, r, g, b, a * 0.8)
        grad.add_color_stop_rgba(1, r, g, b, 0)
        ctx.set_source(grad)
    else:
        ctx.set_source_rgba(*ball.shadow)
    ctx.fill()
    ctx.restore()

    # body
    _body_path(ctx, ball.x, bottom, w, h)
    ctx.set_source_rgb(*ball.color)
    ctx.fill_preserve()

    # face, clipped to the body
    ctx.save()
    ctx.clip()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    eyes = _eyes(ball, w, h, top)
    if ball.face is not None:
        _face_under(ctx, ball, eyes, w, h, top, line)
        for ex, ey, ew, eh, side in eyes:
            es = ball.face.a if side < 0 else ball.face.b
            _shaped_eye(ctx, ball, es, ex, ey, ew, eh, side, line)
        _face_over_eyes(ctx, ball, eyes, w, h, top, line)
        eyes = []
    for ex, ey, ew, eh, side in eyes:
        if ball.closed > 0:
            _closed_eye(ctx, ex, ey, ew, eh, ball.closed, line * ARC_LINE)
        elif ball.eye_open > 0.03:
            if ball.worry > 0:
                shaped = _worried_eye_path(ctx, ex, ey, ew / 2, eh / 2 * ball.eye_open, -side, ball.worry)
            else:
                shaped = _eye_path(ctx, ex, ey, ew / 2, eh / 2 * ball.eye_open, ball.smile)
            if shaped:
                ctx.set_source_rgb(1, 1, 1)
                ctx.fill_preserve()
                ctx.set_source_rgb(0, 0, 0)
                ctx.set_line_width(eye_line)
                ctx.stroke()
        else:                                     # fully shut: a short line
            ctx.move_to(ex - ew * 0.45, ey)
            ctx.line_to(ex + ew * 0.45, ey)
            ctx.set_source_rgb(0, 0, 0)
            ctx.set_line_width(eye_line * 1.4)
            ctx.stroke()
    ctx.restore()

    # outline last so it sits over the eye edges
    _body_path(ctx, ball.x, bottom, w, h)
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(line)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    if ball.face is not None:
        ctx.save()
        _face_outside(ctx, ball, w, h, top, line)
        ctx.restore()


def _ellipse_arc(ctx, cx, cy, rx, ry, a0, a1, negative=False):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(rx, ry)
    (ctx.arc_negative if negative else ctx.arc)(0, 0, 1, a0, a1)
    ctx.restore()


# Happy squint (first example): the lower lid is pushed up by a wide, flat "cheek"
# ellipse. Fitted to the example at smile = 1: the eye keeps its top and width,
# its bottom corners sit 0.4 half-heights below the centre, and the bottom edge is
# a shallow arch peaking 0.12 half-heights below the centre.
CHEEK_RX = 1.15        # cheek half-width / eye half-width
CHEEK_RY = 0.705       # cheek half-height / eye half-height
CHEEK_Y = 0.825        # cheek centre below the eye centre at smile = 1 (eye half-heights)
CHEEK_TRAVEL = 1.0     # extra distance below that where the cheek starts (smile = 0)


def _eye_path(ctx, ex, ey, rx, ry, smile):
    """Path for an open eye, cut from below by the cheek. False if nothing is left."""
    if ry < 0.5:
        return False
    k = CHEEK_Y + (1 - smile) * CHEEK_TRAVEL     # cheek centre below the eye centre (in ry)
    cy, crx, cry = ey + k * ry, CHEEK_RX * rx, CHEEK_RY * ry

    def in_cheek(theta):          # hidden by the cheek: inside it, or anywhere below its centre
        x, y = rx * math.cos(theta), ey + ry * math.sin(theta)
        return y > cy or (x / crx) ** 2 + ((y - cy) / cry) ** 2 < 1

    if smile <= 0 or not in_cheek(math.pi / 2):  # cheek below the eye: plain ellipse
        _ellipse_arc(ctx, ex, ey, rx, ry, 0, 2 * math.pi)
        ctx.close_path()
        return True
    if in_cheek(-math.pi / 2):                  # cheek covers the whole eye
        return False
    lo, hi = -math.pi / 2, math.pi / 2          # right-hand corner, by bisection
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if in_cheek(mid) else (mid, hi)
    tc = lo
    corner_y = ey + ry * math.sin(tc)
    phi = math.asin(max(-1.0, min(1.0, (corner_y - cy) / cry)))   # same corner on the cheek
    _ellipse_arc(ctx, ex, ey, rx, ry, math.pi - tc, 2 * math.pi + tc)
    _ellipse_arc(ctx, ex, cy, crx, cry, phi, -math.pi - phi, negative=True)
    ctx.close_path()
    return True


# Worried eyes (the Carthage ball in the user's example still): each eye keeps its
# round bottom, but its top is a lid that rises from a low outer corner, sagging a
# little, to a sharp peak above the inner side. Given for an eye whose inner side
# is +x, in eye half-widths/half-heights (y down), as four cubic segments:
# inner side -> bottom -> outer corner -> lid -> peak -> inner side.
_WORRY_SEGS = [
    ((1.00, -0.10), (1.00, 0.45), (0.55, 0.90), (-0.05, 0.90)),
    ((-0.05, 0.90), (-0.62, 0.90), (-1.08, 0.30), (-1.10, -0.36)),
    ((-1.10, -0.36), (-0.55, -0.56), (0.02, -0.86), (0.42, -1.25)),
    ((0.42, -1.25), (0.74, -1.00), (1.03, -0.58), (1.00, -0.10)),
]
_WORRY_ANGLES = [0, 90, 200, 290, 360]           # where each anchor sits on the round eye


def _circle_segs():
    segs = []
    for a0, a1 in zip(_WORRY_ANGLES, _WORRY_ANGLES[1:]):
        a0, a1 = math.radians(a0), math.radians(a1)
        k = 4 / 3 * math.tan((a1 - a0) / 4)
        p0 = (math.cos(a0), math.sin(a0))
        p3 = (math.cos(a1), math.sin(a1))
        segs.append((p0, (p0[0] - k * p0[1], p0[1] + k * p0[0]),
                     (p3[0] + k * p3[1], p3[1] - k * p3[0]), p3))
    return segs


_ROUND_SEGS = _circle_segs()


def _worried_eye_path(ctx, ex, ey, rx, ry, inner, worry):
    """Path for a worried eye; inner = +1 when the face centre is to the right of the eye."""
    if ry < 0.5:
        return False
    def pt(a, b):
        u, v = lerp(a[0], b[0], worry), lerp(a[1], b[1], worry)
        return ex + inner * u * rx, ey + v * ry
    for i, (rs, ws) in enumerate(zip(_ROUND_SEGS, _WORRY_SEGS)):
        p0, c1, c2, p3 = (pt(a, b) for a, b in zip(rs, ws))
        if i == 0:
            ctx.move_to(*p0)
        ctx.curve_to(*c1, *c2, *p3)
    ctx.close_path()
    return True


def _closed_eye(ctx, ex, ey, ew, eh, scale, width):
    """Closed happy eye (second example): a black ^ arc, top level with the open
    eye's top, legs ending a little below the eye centre."""
    rx, ry = ew / 2 * scale, eh / 2 * scale
    _ellipse_arc(ctx, ex, ey + 0.27 * ry, rx, 1.27 * ry, math.pi, 2 * math.pi)
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


# ---------------------------------------------------------------- expression drawing

MARK_LINE = 0.8       # line / > < / X eyes: stroke width / body outline width
EYE_RED = (0.88, 0.17, 0.15)
TEAR = (0.60, 0.83, 0.98)
SWEAT = (0.74, 0.89, 1.0)
VEIN = (0.86, 0.12, 0.12)
GLOOM = (0.10, 0.10, 0.14)
BLUSH = (0.96, 0.56, 0.60)


def _flat_points(ctx):
    pts = [p for kind, p in ctx.copy_path_flat() if kind in (cairo.PATH_MOVE_TO, cairo.PATH_LINE_TO)]
    ctx.new_path()
    return [tuple(p) for p in pts]


def _cross(p, q, inside):
    """Where the edge p (inside) -> q (outside) leaves the region (bisection)."""
    lo, hi = 0.0, 1.0
    for _ in range(22):
        mid = (lo + hi) / 2
        m = (p[0] + (q[0] - p[0]) * mid, p[1] + (q[1] - p[1]) * mid)
        lo, hi = (mid, hi) if inside(m) >= 0 else (lo, mid)
    return (p[0] + (q[0] - p[0]) * lo, p[1] + (q[1] - p[1]) * lo)


def _clip_poly(poly, inside, along):
    """The part of a closed polygon where inside(p) >= 0. Where the outline leaves the
    region and comes back, the cut follows along(exit, entry), the lid's own points."""
    if not poly:
        return []
    vals = [inside(p) for p in poly]
    if min(vals) >= 0:
        return poly
    if max(vals) < 0:
        return []
    n = len(poly)
    start = next(i for i, v in enumerate(vals) if v >= 0)
    out, exit_pt = [poly[start]], None
    for k in range(n):
        i, j = (start + k) % n, (start + k + 1) % n
        p, q = poly[i], poly[j]
        if vals[i] >= 0 and vals[j] >= 0:
            out.append(q)
        elif vals[i] >= 0:
            exit_pt = _cross(p, q, inside)
            out.append(exit_pt)
        elif vals[j] >= 0:
            entry = _cross(q, p, inside)
            out.extend(along(exit_pt, entry))
            out.append(entry)
            out.append(q)
    return out[:-1]                 # the last point added is the start again


def _lid_v(es, u, which):
    if which == 'top':
        return es.top + es.top_tilt * u + es.top_bow * (1 - u * u)
    return es.bot + es.bot_tilt * u + es.bot_bow * (1 - u * u)


def _bezier(p0, c1, c2, p3, t):
    m = 1 - t
    return tuple(m ** 3 * a + 3 * m * m * t * b + 3 * m * t * t * c + t ** 3 * d
                 for a, b, c, d in zip(p0, c1, c2, p3))


def _base_points(ex, ey, rx, ry, inner, worry, square, n=24):
    """The eye's outline before any lids: round, or worried, plus the rounded-square's
    offset from the circle, so that all three mix smoothly."""
    pts = []
    ns = 2 + 1.6 * square
    for (rs, ws), a0, a1 in zip(zip(_ROUND_SEGS, _WORRY_SEGS), _WORRY_ANGLES, _WORRY_ANGLES[1:]):
        seg = [(lerp(a[0], b[0], worry), lerp(a[1], b[1], worry)) for a, b in zip(rs, ws)]
        for i in range(n):
            t = i / n
            u, v = _bezier(*seg, t)
            th = math.radians(a0 + (a1 - a0) * t)
            c, s = math.cos(th), math.sin(th)
            du = math.copysign(abs(c) ** (2 / ns), c) - c
            dv = math.copysign(abs(s) ** (2 / ns), s) - s
            pts.append((ex + inner * (u + du) * rx, ey + (v + dv) * ry))
    return pts


def _along(f):
    """Points of a lid y = f(x) between where the outline leaves it and comes back."""
    def pts(p, q):
        return [(x, f(x)) for x in (p[0] + (q[0] - p[0]) * i / 14 for i in range(1, 14))]
    return pts


def _shaped_eye(ctx, ball, es, ex, ey, ew, eh, side, line):
    """One eye of a Face."""
    inner = -side                                   # +1: the face centre is to our right
    rx = ew / 2 * es.size
    ry_full = eh / 2 * es.size
    ey = ey + es.dy * ry_full
    eye_line = line * EYE_OUTLINE
    if es.mark:
        _eye_mark(ctx, es, ex, ey, rx, ry_full, inner, line)
        return
    k = es.open * ball.eye_open
    ry = ry_full * k
    if k <= 0.03 or ry < 0.5:
        _shut_line(ctx, ex, ey, 2 * rx, eye_line)
        return
    poly = _base_points(ex, ey, rx, ry, inner, max(0.0, es.worry), max(0.0, es.square))

    def top(x):
        return ey + ry * _lid_v(es, inner * (x - ex) / rx, 'top')

    def bot(x):
        return ey + ry * _lid_v(es, inner * (x - ex) / rx, 'bot')
    poly = _clip_poly(poly, lambda p: p[1] - top(p[0]), _along(top))
    poly = _clip_poly(poly, lambda p: bot(p[0]) - p[1], _along(bot))
    if es.smile > 0:                                # the cheek: one more lid, from below
        cy = ey + (CHEEK_Y + (1 - es.smile) * CHEEK_TRAVEL) * ry
        crx, cry = CHEEK_RX * rx, CHEEK_RY * ry

        def cheek(x):
            d = (x - ex) / crx
            return cy - cry * math.sqrt(max(0.0, 1 - d * d))
        poly = _clip_poly(poly, lambda p: cheek(p[0]) - p[1], _along(cheek))
    if len(poly) < 3:                               # the lids have met: a shut line along them
        _shut_line(ctx, ex, ey + ry * (es.top + es.bot) / 2, 2 * rx, eye_line)
        return
    ctx.new_path()
    ctx.move_to(*poly[0])
    for p in poly[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    path = ctx.copy_path()
    t = max(0.0, min(1.0, es.tint))
    ctx.set_source_rgb(*(lerp(1.0, c, t) for c in EYE_RED))
    ctx.fill()
    if es.shade > 0 or es.water > 0:
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        _eye_inside(ctx, es, ex, ey, rx, ry, eye_line)
        ctx.restore()
    ctx.append_path(path)
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(eye_line)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    if es.lid > 0:                                  # a heavy upper lid, drawn inside the eye
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        for i in range(23):
            x = ex + rx * (-1.15 + 2.3 * i / 22)
            ctx.line_to(x, top(x))
        ctx.set_line_width(eye_line * (1 + 2.2 * min(1.0, es.lid)))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.restore()


def _shut_line(ctx, ex, ey, ew, eye_line):
    ctx.move_to(ex - ew * 0.45, ey)
    ctx.line_to(ex + ew * 0.45, ey)
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(eye_line * 1.4)
    ctx.stroke()


def _eye_inside(ctx, es, ex, ey, rx, ry, eye_line):
    """Inside the white (clipped to it): a shadow under the top, tears welling up."""
    if es.shade > 0:
        g = cairo.LinearGradient(0, ey - ry, 0, ey - 0.35 * ry)
        g.add_color_stop_rgba(0, 0.66, 0.66, 0.76, 0.85 * min(1.0, es.shade))
        g.add_color_stop_rgba(1, 0.66, 0.66, 0.76, 0.0)
        ctx.rectangle(ex - 2 * rx, ey - 2 * ry, 4 * rx, 1.7 * ry)
        ctx.set_source(g)
        ctx.fill()
    if es.water > 0:
        level = ey + ry * (1 - 2 * min(1.0, es.water))
        n = 24
        pts = [(ex - 1.2 * rx + 2.4 * rx * i / n,
                level + 0.07 * ry * math.sin(i / n * 3 * math.pi + 0.6)) for i in range(n + 1)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.line_to(ex + 1.2 * rx, ey + 1.2 * ry)
        ctx.line_to(ex - 1.2 * rx, ey + 1.2 * ry)
        ctx.close_path()
        ctx.set_source_rgba(*TEAR, 0.95)
        ctx.fill()
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgb(0.30, 0.55, 0.85)
        ctx.set_line_width(eye_line * 0.6)
        ctx.stroke()
        for gx, gy, gr in ((-0.35, 0.3, 0.13), (0.25, 0.42, 0.08)):   # glints on the water
            y = level + (ey + ry - level) * gy
            ctx.arc(ex + gx * rx, y, gr * min(rx, ry), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.95)
            ctx.fill()


def _eye_mark(ctx, es, ex, ey, rx, ry, inner, line):
    """Eyes drawn as marks instead of the white. es.open flattens them to a line; nearly
    flat, they fade into the same shut line that white eyes close to."""
    k = max(0.0, es.open)
    f = min(1.0, k / 0.25)
    if f < 1:
        ctx.push_group()
        _shut_line(ctx, ex, ey, 2 * rx, line * EYE_OUTLINE)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - f)
        if f <= 0:
            return
        ctx.push_group()
        _mark_strokes(ctx, es, ex, ey, rx, ry, inner, line, k)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(f)
        return
    _mark_strokes(ctx, es, ex, ey, rx, ry, inner, line, k)


def _mark_strokes(ctx, es, ex, ey, rx, ry, inner, line, k):
    def P(u, v):
        return ex + inner * u * rx, ey + v * ry * k
    ctx.new_path()
    width = line * (ARC_LINE if es.mark in ('arc', 'cup') else MARK_LINE)
    m = es.mark
    if m == 'arc':                                   # closed, bowed up (as Ball.closed)
        for i in range(25):
            th = math.pi + math.pi * i / 24
            ctx.line_to(*P(math.cos(th), 0.27 + 1.27 * math.sin(th)))
    elif m == 'cup':                                 # closed, bowed down: content
        for i in range(25):
            th = math.pi * i / 24
            ctx.line_to(*P(0.92 * math.cos(th), -0.2 + 0.85 * math.sin(th)))
    elif m == 'line':
        for i in range(13):
            u = -0.85 + 1.7 * i / 12
            v = es.tilt * u + es.bend * (1 - u * u)
            ctx.line_to(*P(u, v))
    elif m == 'chev':                                # > < pointing in towards the face centre
        o = 0.6 * (1 + es.bend)
        ctx.move_to(*P(-0.62, -o))
        ctx.line_to(*P(0.62, 0.0))
        ctx.line_to(*P(-0.62, o))
    elif m == 'x':
        ctx.move_to(*P(-0.62, -0.62))
        ctx.line_to(*P(0.62, 0.62))
        ctx.move_to(*P(-0.62, 0.62))
        ctx.line_to(*P(0.62, -0.62))
    elif m == 'spiral':
        turns, n = 2.4, 90
        for i in range(n + 1):
            f = i / n
            th = f * turns * 2 * math.pi
            r = 0.9 * f
            ctx.line_to(*P(r * math.cos(th), r * math.sin(th)))
        width = line * 0.7
    elif m == 'dot':
        ctx.save()
        ctx.translate(ex, ey)
        ctx.scale(0.42 * rx, max(0.42 * rx * k, 0.5))
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgb(0, 0, 0)
        ctx.fill()
        return
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def _face_centre(ball, w):
    return ball.x + EYE_RADIUS * w * math.sin(math.radians(ball.yaw))


def _face_under(ctx, ball, eyes, w, h, top, line):
    """Extras under the eyes, inside the body: gloom over the brow, blush."""
    f = ball.face
    vis = max(0.0, math.cos(math.radians(ball.yaw)))
    fade = smoothstep(vis / 0.35)                   # fades as the face turns away
    if f.gloom > 0 and fade > 0:
        fc = _face_centre(ball, w)
        y1 = top + (EYE_Y - ball.look_y) * h - 0.16 * ball.width
        g = cairo.LinearGradient(0, top, 0, y1)
        g.add_color_stop_rgba(0, *GLOOM, 0.38 * f.gloom * fade)
        g.add_color_stop_rgba(1, *GLOOM, 0.0)
        ctx.rectangle(ball.x - w, top - 2, 2 * w, y1 - top + 2)
        ctx.set_source(g)
        ctx.fill()
        ctx.set_line_width(line * 0.6)
        for i in range(7):
            x = fc + (i - 3) * 0.075 * w * vis
            ctx.move_to(x, top)
            ctx.line_to(x, y1 - (0.02 + 0.03 * ((i * 5) % 3)) * ball.width)
        ctx.set_source_rgba(*GLOOM, 0.75 * f.gloom * fade)
        ctx.stroke()
    if f.blush > 0:
        for ex, ey, ew, eh, side in eyes:
            ctx.save()
            ctx.translate(ex, ey + eh * 0.66)
            ctx.scale(ew * 0.42, eh * 0.14)
            ctx.arc(0, 0, 1, 0, 2 * math.pi)
            ctx.restore()
            ctx.set_source_rgba(*BLUSH, 0.8 * min(1.0, f.blush))
            ctx.fill()


def _drop_path(ctx, x, y, r, up=True):
    """A drop with its point up (or down), its round end centred at (x, y)."""
    s = -1 if up else 1
    ctx.move_to(x, y + s * 2.1 * r)
    ctx.curve_to(x + 0.35 * r, y + s * 1.35 * r, x + r, y + s * 0.75 * r, x + r, y)
    ctx.arc(x, y, r, 0, math.pi) if up else ctx.arc_negative(x, y, r, 0, -math.pi)
    ctx.curve_to(x - r, y + s * 0.75 * r, x - 0.35 * r, y + s * 1.35 * r, x, y + s * 2.1 * r)
    ctx.close_path()


def _faded(ctx, alpha, draw):
    """Draw with draw() at the given opacity (whole, not stroke by stroke)."""
    if alpha >= 1:
        draw()
        return
    ctx.push_group()
    draw()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(max(0.0, alpha))


def _face_over_eyes(ctx, ball, eyes, w, h, top, line):
    """Extras over the eyes, inside the body: tears, a tear at the corner, tension lines."""
    f = ball.face
    eye_line = line * EYE_OUTLINE
    thin = max(eye_line * 0.7, line * 0.55)          # outlines of extras: still a line when small
    bottom = top + h
    if f.tears > 0:                                  # streams from the outer corners
        k = min(1.0, f.tears)

        def tears():
            for ex, ey, ew, eh, side in eyes:
                es = f.a if side < 0 else f.b
                x0 = ex + side * 0.72 * ew / 2 * es.size        # the outer corner, at the eye's bottom
                y0 = ey + (es.dy + min(0.3, es.bot + 0.02)) * eh / 2 * es.size
                L = 0.8 * (bottom - y0) * k
                n = 16
                left, right = [], []
                for i in range(n + 1):
                    u = i / n
                    wd = ew * (0.3 + 0.2 * u) * k
                    xc = x0 + side * 0.06 * ew * u + math.sin(u * 5 + side) * 0.012 * ew
                    left.append((xc - wd / 2, y0 + L * u))
                    right.append((xc + wd / 2, y0 + L * u))
                ctx.move_to(*left[0])
                for p in left[1:]:
                    ctx.line_to(*p)
                xe, ye = (left[-1][0] + right[-1][0]) / 2, left[-1][1]
                ctx.arc_negative(xe, ye, (right[-1][0] - left[-1][0]) / 2, math.pi, 0)
                for p in reversed(right[:-1]):
                    ctx.line_to(*p)
                ctx.close_path()
                g = cairo.LinearGradient(0, y0, 0, y0 + max(L, 1))
                g.add_color_stop_rgba(0, *TEAR, 0.95)
                g.add_color_stop_rgba(1, *TEAR, 0.6)
                ctx.set_source(g)
                ctx.fill_preserve()
                ctx.set_source_rgba(0.30, 0.55, 0.85, 0.85)
                ctx.set_line_width(thin * 0.8)
                ctx.stroke()
                # the tears pooling at the corner: one lumpy cloud (the outline is stroked
                # under the fill, so the bubbles merge)
                puff = [(0.1, -0.02, 0.13), (-0.08, 0.0, 0.12), (0.0, 0.06, 0.12), (0.17, 0.05, 0.09)]
                for width, colour in ((eye_line * 1.6, (0, 0, 0)), (0, (0.84, 0.94, 1.0))):
                    for dx, dy, r in puff:
                        ctx.new_sub_path()
                        ctx.arc(x0 + side * dx * ew, y0 + dy * ew, r * ew * k, 0, 2 * math.pi)
                    ctx.set_source_rgb(*colour)
                    if width:
                        ctx.set_line_width(width)
                        ctx.stroke()
                    else:
                        ctx.fill()
                ctx.arc(x0 + side * 0.06 * ew, y0 - 0.04 * ew, 0.04 * ew * k, 0, 2 * math.pi)
                ctx.set_source_rgb(1, 1, 1)
                ctx.fill()
        _faded(ctx, k / 0.25, tears)
    if f.drop > 0:
        k = min(1.0, f.drop)

        def drops():
            for ex, ey, ew, eh, side in eyes:
                es = f.a if side < 0 else f.b
                r = eh * 0.14 * k
                x = ex + side * ew * 0.42 * es.size
                y = ey + es.dy * eh / 2 + eh * 0.3 * es.size
                _drop_path(ctx, x, y, r)
                ctx.set_source_rgb(*TEAR)
                ctx.fill_preserve()
                ctx.set_source_rgb(0, 0, 0)
                ctx.set_line_width(thin)
                ctx.stroke()
        _faded(ctx, k / 0.3, drops)
    if f.strain > 0:                             # a short line hugging each eye's outer lower corner
        for ex, ey, ew, eh, side in eyes:
            es = f.a if side < 0 else f.b
            rx, ry = ew / 2 * es.size, eh / 2 * es.size * max(es.open, 0.2)
            cy = ey + es.dy * eh / 2 * es.size
            span = 0.27 * min(1.0, f.strain)
            for i in range(13):
                ph = math.pi * (0.28 - span / 2 + span * i / 12)
                ctx.line_to(ex + side * 1.3 * rx * math.cos(ph), cy + 1.22 * ry * math.sin(ph))
            ctx.set_source_rgb(0, 0, 0)
            ctx.set_line_width(eye_line * 1.15)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()


def _face_outside(ctx, ball, w, h, top, line):
    """Extras that sit over the outline: sparkles, a sweat drop, an anger mark."""
    f = ball.face
    # which side of the head: follows the turn smoothly when the actor gives it
    s = ball.fx_side if ball.fx_side is not None else (1 if ball.yaw >= 0 else -1)
    thin = line * 0.55
    if f.sparkle > 0:                            # little four-point sparkles about the head
        k = min(1.0, f.sparkle)

        def sparkles():
            for dx, dy, r in ((-0.6, 0.12, 0.075), (0.62, 0.02, 0.06), (0.42, -0.14, 0.04)):
                R = r * ball.width * (0.6 + 0.4 * k)
                cx, cy = ball.x + dx * w, top + dy * h
                for i in range(8):
                    a = -math.pi / 2 + i * math.pi / 4
                    rr = R if i % 2 == 0 else 0.3 * R
                    (ctx.move_to if i == 0 else ctx.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
                ctx.close_path()
                ctx.set_source_rgb(1.0, 0.96, 0.78)
                ctx.fill_preserve()
                ctx.set_source_rgb(0, 0, 0)
                ctx.set_line_width(thin)
                ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                ctx.stroke()
        _faded(ctx, k, sparkles)
    if f.sweat > 0:                              # high on the side the face is turned from
        k = min(1.0, f.sweat)

        def sweat():
            r = 0.065 * ball.width * (0.7 + 0.3 * k)
            x = ball.x - s * 0.37 * w
            y = top + 0.2 * h - (1 - s * s) * 0.25 * h          # over the head while it turns
            _drop_path(ctx, x, y, r)
            ctx.set_source_rgb(*SWEAT)
            ctx.fill_preserve()
            ctx.set_source_rgb(0, 0, 0)
            ctx.set_line_width(thin)
            ctx.stroke()
            ctx.arc(x - 0.35 * r, y - 0.2 * r, 0.22 * r, 0, 2 * math.pi)
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()
        _faded(ctx, min(1.0, 3.0 * k), sweat)            # the amount sets its size; opaque once there
    if f.vein > 0:                               # an anger mark, red over a black edge
        k = min(1.0, f.vein)

        def vein():
            r = 0.042 * ball.width * (0.7 + 0.3 * k)
            cx = _face_centre(ball, w) + s * 0.24 * w
            cx = max(ball.x - 0.29 * w, min(ball.x + 0.29 * w, cx))
            cy = top + 0.15 * h
            for width, colour in ((line * 1.7, (0, 0, 0)), (line * 0.95, VEIN)):
                for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    px, py = cx + dx * 1.05 * r, cy + dy * 1.05 * r
                    a = math.atan2(-dy, -dx)
                    ctx.new_sub_path()
                    ctx.arc(px, py, 0.8 * r, a - 0.75, a + 0.75)
                ctx.set_source_rgb(*colour)
                ctx.set_line_width(width)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.stroke()
        _faded(ctx, min(1.0, 3.0 * k), vein)


# ---------------------------------------------------------------- video output

class VideoWriter:
    """Draw each frame with Cairo and stream it straight into ffmpeg (H.264 MP4)."""

    def __init__(self, path, width=1920, height=1080, fps=30, crf=16, keyint=None):
        """keyint: frames between key frames. At moderate quality x264 drops the film grain
        from the frames between key frames and refreshes it at each one, so the still parts
        of the picture shimmer every keyint frames; a scene rendered with keyint = its
        length has one key frame, at its cut."""
        self.width, self.height, self.fps = width, height, fps
        self.surface = cairo.ImageSurface(cairo.FORMAT_RGB24, width, height)
        gop = ['-x264-params', f'keyint={keyint}:min-keyint={keyint}:scenecut=0'] if keyint else []
        self.proc = subprocess.Popen(
            ['ffmpeg', '-y', '-v', 'error',
             '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{width}x{height}', '-r', str(fps),
             '-i', '-',
             '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf)] + gop +
            ['-pix_fmt', 'yuv420p', '-movflags', '+faststart', path],
            stdin=subprocess.PIPE)

    def context(self):
        ctx = cairo.Context(self.surface)
        ctx.set_antialias(cairo.ANTIALIAS_BEST)
        return ctx

    def write(self):
        self.surface.flush()
        self.proc.stdin.write(bytes(self.surface.get_data()))

    def close(self):
        self.proc.stdin.close()
        if self.proc.wait() != 0:
            raise RuntimeError('ffmpeg failed')
