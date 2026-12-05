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
    for ex, ey, ew, eh, side in _eyes(ball, w, h, top):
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
