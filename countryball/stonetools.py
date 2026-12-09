"""Stone-tool props for chapter 1: anvil stones and hammerstones (pale quartzite river
cobbles), a shale blade core whose face shows a dark scar for each blade struck off it,
blades, chips and the debris round a knapping place, a wedge-shaped microblade core gripped
in two wooden jaws with an antler presser and the microblades it gives, a blade becoming a
tanged point (슴베찌르개), a slender spear shaft, the sinew that binds the point into it,
and the angular block of shale carried up from downstream.

Facts behind the look (scene 4 check): the anvils and hammerstones were mostly quartzite;
the worked stone is a hard, fine-grained shale, dark grey to black on fresh breaks with a
paler grey-brown weathered skin; it was brought in as angular blocks; microblades are
pencil-lead thin and fingertip long; a tanged point is about 6 cm, a fifth to a quarter of
a ball. How cores were held and points hafted is not known from Korea: shown as general
Upper Paleolithic practice.

Everything is drawn in the scene's base coordinates at a spot (x, y) on the ground, sized
by D (the width of a size-1 ball standing there) and, for things lying flat, foreshortened
by fl (height / width of a circle lying on the ground there), so that camview.View can
map it into any shot. Style as the balls: flat fills with a little shading, black outline.
"""

import math
import random

import cairocffi as cairo

from cbkit import OUTLINE, smoothstep, clamp01
from scenery import hexrgb, mix

INK = (0.07, 0.06, 0.06)
SHALE = hexrgb('#2f3237')          # a fresh break: dark charcoal
SHALE_LIT = hexrgb('#4d535b')
SHALE_EDGE = hexrgb('#9aa3ad')     # the satin sheen along ridges and edges
RIND = hexrgb('#655e50')           # the weathered skin of the block: grey-brown
RIND_LIT = hexrgb('#857d69')
ANVIL = hexrgb('#a99f8b')          # quartzite: pale buff-grey
ANVIL_LIT = hexrgb('#d8cfbb')
HAMMER = hexrgb('#b6ab97')
HAMMER_LIT = hexrgb('#e4dccb')
ANTLER = hexrgb('#cbb18a')
ANTLER_DARK = hexrgb('#8c7250')
WOOD = hexrgb('#b49b74')           # a young pine pole, its bark scraped off
WOOD_DARK = hexrgb('#7a6247')
JAW = hexrgb('#8e7151')
SINEW = hexrgb('#d8b97f')          # wet sinew, pale amber
HIDE = hexrgb('#9c7a55')
HIDE_IN = hexrgb('#cdb48c')


def ow(D):
    """Outline width for props at a spot where a ball is D wide."""
    return OUTLINE * D * 0.72


def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def rot(p, a):
    c, s = math.cos(a), math.sin(a)
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def outline_fill(ctx, D, fill, k=1.0):
    ctx.set_source(fill) if isinstance(fill, cairo.Pattern) else ctx.set_source_rgb(*fill)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D) * k)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def resample(corners, n, rnd=None, wob=0.0):
    """Points evenly along a closed polygon, with a little wobble."""
    per = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(corners, corners[1:] + corners[:1]))
    pts = []
    for i in range(len(corners)):
        a, b = corners[i], corners[(i + 1) % len(corners)]
        seg = math.hypot(b[0] - a[0], b[1] - a[1])
        m = max(2, int(round(n * seg / per)))
        for k in range(m):
            u = k / m
            w = rnd.uniform(-wob, wob) if rnd is not None and k else 0.0
            pts.append((a[0] + (b[0] - a[0]) * u + w, a[1] + (b[1] - a[1]) * u + w))
    return pts


# ============================================================ anvil and hammer

def anvil_shape(seed, D):
    """A rounded quartzite boulder with a flat top: half length, height above the snow,
    and some jitter for its outline."""
    rnd = random.Random(seed)
    L = D * rnd.uniform(0.36, 0.44)
    hgt = D * rnd.uniform(0.12, 0.15)
    return L, hgt, [rnd.uniform(-1, 1) for _ in range(12)]


def draw_anvil(ctx, x, y, D, fl, seed=0, lit=1.0, scale=1.0):
    """An anvil stone half sunk in the snow at ground point (x, y): a boulder whose flat top
    is seen at the ground's slant, a rounded side, a pale worn patch where work is done."""
    L, hgt, j = anvil_shape(seed, D)
    L, hgt = L * scale, hgt * scale
    top_ry = L * max(fl, 0.1) * 0.95
    ty = y - hgt

    def top_pt(a):
        r = 1 + 0.06 * math.sin(2 * a + j[0]) + 0.04 * math.sin(3 * a + j[1]) + 0.02 * math.sin(5 * a + j[2])
        return x + L * r * math.cos(a), ty + top_ry * r * math.sin(a)
    pts = [top_pt(math.pi * i / 30) for i in range(31)]          # the front rim, right to left
    for i in range(31):                                          # round and down into the snow
        a = math.pi * (1 - i / 30)
        bulge = 1.06 + 0.04 * math.sin(a * 2 + j[3])
        pts.append((x + L * bulge * math.cos(a), y + top_ry * 0.45 * math.sin(a) - 0.2 * hgt * math.sin(a) ** 6))
    poly(ctx, pts)
    g = cairo.LinearGradient(0, ty, 0, y + top_ry * 0.5)
    g.add_color_stop_rgb(0, *mix(ANVIL, INK, 0.1))
    g.add_color_stop_rgb(1, *mix(ANVIL, INK, 0.38))
    outline_fill(ctx, D, g)
    poly(ctx, [top_pt(2 * math.pi * i / 60) for i in range(60)])
    g = cairo.LinearGradient(x - L, ty - top_ry, x + L, ty + top_ry)
    g.add_color_stop_rgb(0, *mix(ANVIL, ANVIL_LIT, 0.35 * lit))
    g.add_color_stop_rgb(1, *mix(ANVIL, ANVIL_LIT, 0.8 * lit))
    outline_fill(ctx, D, g)
    # a paler worn patch in the middle of the top, and a few pits
    ctx.save()
    ctx.translate(x + 0.05 * L * j[4], ty)
    ctx.scale(L * 0.45, top_ry * 0.45)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *mix(ANVIL_LIT, (1, 1, 1), 0.35), 0.55 * lit)
    g.add_color_stop_rgba(1, *ANVIL_LIT, 0)
    ctx.set_source(g)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()
    rnd = random.Random(seed + 77)
    for _ in range(7):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.1, 0.5)
        ctx.save()
        ctx.translate(x + math.cos(a) * r * L, ty + math.sin(a) * r * top_ry)
        ctx.scale(1, max(0.4, fl * 1.4))
        ctx.arc(0, 0, 0.007 * D, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(*mix(ANVIL, INK, 0.3), 0.45)
        ctx.fill()
    return ty


def anvil_top(x, y, D, seed=0, scale=1.0):
    L, hgt, j = anvil_shape(seed, D)
    return y - hgt * scale


def anvil_half(D, seed=0, scale=1.0):
    return anvil_shape(seed, D)[0] * scale


def draw_hammer(ctx, x, y, D, a=0.0, scale=1.0):
    """A hammerstone: an egg-shaped quartzite cobble, its working end battered pale."""
    r = 0.12 * D * scale
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    ctx.save()
    ctx.scale(r * 1.22, r)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    g = cairo.LinearGradient(-r, -r, r, r)
    g.add_color_stop_rgb(0, *HAMMER_LIT)
    g.add_color_stop_rgb(1, *mix(HAMMER, INK, 0.25))
    outline_fill(ctx, D, g)
    ctx.save()                                       # the battered end (it points down: +y)
    ctx.translate(0, r * 0.64)
    ctx.scale(r * 0.55, r * 0.26)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(*mix(HAMMER_LIT, (1, 1, 1), 0.4), 0.9)
    ctx.fill()
    ctx.restore()


# ============================================================ the blade core

class BladeCore:
    """A shale core for blades seen from the front, in units of D about its middle: an
    angular lump in its weathered grey-brown skin, a flat dark platform along the top, and
    on the face towards us a long dark scar for each blade struck off. It has two faces,
    so that it can be turned round to look at: face 0 is towards us when squash > 0."""

    def __init__(self, seed, w=0.3, h=0.34, slots=5):
        rnd = random.Random(seed)
        self.w, self.h = w, h
        c = [(-0.5 * w, -0.42 * h), (0.47 * w, -0.52 * h), (0.55 * w, -0.08 * h), (0.36 * w, 0.33 * h),
             (0.04 * w, 0.5 * h), (-0.33 * w, 0.37 * h), (-0.54 * w, 0.02 * h)]
        c = [(px + rnd.uniform(-0.012, 0.012), py + rnd.uniform(-0.012, 0.012)) for px, py in c]
        self.pts = resample(c, 90, rnd, 0.002)
        sw = 0.85 * w / slots
        self.sw = sw
        self.slots = [-0.42 * w + (i + 0.5) * sw for i in range(slots)]
        self.old = (0, 2)                     # scars already on each face
        self.seed = seed

    def top_y(self, xc):
        near = [p[1] for p in self.pts if abs(p[0] - xc) < 0.03 and p[1] < 0]
        return min(near) if near else -self.h / 2

    def tf(self, x, y, D, a, squash):
        def f(p):
            q = rot((p[0] * squash, p[1]), a)
            return x + q[0] * D, y + q[1] * D
        return f

    def slot_x(self, slot, face):
        i = min(slot, len(self.slots) - 1)
        return self.slots[i] if face == 0 else self.slots[len(self.slots) - 1 - i]

    def strike_point(self, slot, face, x, y, D, a=0.0, squash=1.0):
        """Screen point on the platform's edge above scar `slot` of a face."""
        xc = self.slot_x(slot, face)
        return self.tf(x, y, D, a, squash)((xc, self.top_y(xc) + 0.004))

    def scar_mid(self, slot, face, x, y, D, a=0.0, squash=1.0):
        xc = self.slot_x(slot, face)
        return self.tf(x, y, D, a, squash)((xc, self.top_y(xc) + 0.12))

    def draw(self, ctx, x, y, D, a=0.0, squash=1.0, n=(0, 0), fresh=None, fresh_k=0.0):
        """n: scars made on each face during the scene (old ones are added); fresh: the
        slot of the newest scar on the face shown, lit by fresh_k just after the blow."""
        sq = squash if abs(squash) > 0.04 else math.copysign(0.04, squash or 1)
        face = 0 if sq > 0 else 1
        f = self.tf(x, y, D, a, sq)
        out = [f(p) for p in self.pts]
        ctx.save()
        poly(ctx, out)
        g = cairo.LinearGradient(*f((-0.2, -0.2)), *f((0.2, 0.22)))
        g.add_color_stop_rgb(0, *RIND_LIT)
        g.add_color_stop_rgb(0.5, *RIND)
        g.add_color_stop_rgb(1, *mix(RIND, INK, 0.35))
        ctx.set_source(g)
        ctx.fill_preserve()
        ctx.clip()
        rnd = random.Random(self.seed * 3 + face)
        for _ in range(26):                                # the skin's mottling
            p = f((rnd.uniform(-0.5, 0.5) * self.w, rnd.uniform(-0.5, 0.5) * self.h))
            ctx.arc(p[0], p[1], rnd.uniform(0.006, 0.014) * D, 0, 2 * math.pi)
            ctx.set_source_rgba(*(RIND_LIT if rnd.random() < 0.5 else mix(RIND, INK, 0.4)), 0.22)
            ctx.fill()
        count = min(len(self.slots), self.old[face] + n[face])
        sw = self.sw
        for i in range(count):
            xc = self.slot_x(i, face)
            top = self.top_y(xc) - 0.03
            bot = 0.18 * self.h + 0.06 * math.sin(i * 2.1 + self.seed)
            hw0, hw1 = sw * 0.62, sw * 0.4
            scar = [(xc - hw0, top), (xc + hw0, top), (xc + hw1, bot), (xc + hw1 * 0.3, bot + 0.03),
                    (xc - hw1, bot)]
            poly(ctx, [f(p) for p in scar])
            gg = cairo.LinearGradient(*f((xc, top)), *f((xc + 0.04, bot)))
            gg.add_color_stop_rgb(0, *SHALE_LIT)
            gg.add_color_stop_rgb(1, *SHALE)
            ctx.set_source(gg)
            ctx.fill()
            lit = 0.0
            if fresh is not None and i == count - 1:
                lit = fresh_k
            for q in (0.06, 0.1):                          # ripples round the point of the blow
                c0 = f((xc, top + 0.03))
                ctx.save()
                ctx.translate(*c0)
                ctx.rotate(a)
                ctx.scale(abs(sq), 1)
                ctx.arc(0, 0, q * D, 0.2 * math.pi, 0.8 * math.pi)
                ctx.restore()
                ctx.set_source_rgba(*SHALE_EDGE, 0.18 + 0.5 * lit)
                ctx.set_line_width(max(0.6, 0.005 * D))
                ctx.stroke()
            # the ridge it left with the scar before it: a pale line down the face
            ctx.move_to(*f((xc - hw0, top)))
            ctx.line_to(*f((xc - hw1, bot)))
            ctx.set_source_rgba(*SHALE_EDGE, 0.55 + 0.4 * lit)
            ctx.set_line_width(max(0.7, 0.007 * D))
            ctx.stroke()
        # the platform: a thin dark flat surface along the top
        topline = [p for p in self.pts if p[1] < -0.3 * self.h]
        topline.sort(key=lambda p: p[0])
        if len(topline) > 2:
            band = [f(p) for p in topline] + [f((p[0], p[1] + 0.028)) for p in topline[::-1]]
            poly(ctx, band)
            ctx.set_source_rgb(*mix(SHALE, SHALE_LIT, 0.4))
            ctx.fill()
            ctx.move_to(*f((topline[0][0], topline[0][1] + 0.028)))
            for p in topline[1:]:
                ctx.line_to(*f((p[0], p[1] + 0.028)))
            ctx.set_source_rgba(*SHALE_EDGE, 0.6)
            ctx.set_line_width(max(0.6, 0.006 * D))
            ctx.stroke()
        ctx.restore()
        poly(ctx, out)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(ow(D))
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()


# ============================================================ blades, chips, debris

def draw_blade(ctx, x, y, D, a, seed=0, L=0.22, fl=None, alpha=1.0):
    """A blade: a long parallel-sided sliver of shale, a little curved, a ridge down its
    back. fl: lying on the ground, foreshortened (else seen edge on as it flies)."""
    rnd = random.Random(seed)
    L = D * L * rnd.uniform(0.85, 1.1)
    wdt = D * rnd.uniform(0.032, 0.042)
    bend = D * rnd.uniform(0.005, 0.012)
    ctx.save()
    ctx.translate(x, y)
    if fl is not None:
        ctx.scale(1, min(1.0, fl * 1.7))
    ctx.rotate(a)
    h = wdt / 2
    ctx.move_to(-L / 2, -h * 0.5)
    ctx.curve_to(-L / 4, -h - bend, L / 4, -h - bend, L / 2, -h * 0.4)
    ctx.line_to(L / 2 + 0.006 * D, h * 0.2)
    ctx.curve_to(L / 4, h - bend, -L / 4, h - bend, -L / 2, h * 0.7)
    ctx.close_path()
    ctx.set_source_rgba(*mix(SHALE, SHALE_LIT, 0.3), alpha)
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha)
    ctx.set_line_width(ow(D) * 0.5)
    ctx.stroke()
    ctx.move_to(-L * 0.45, -h * 0.05)
    ctx.curve_to(-L / 4, -h * 0.35 - bend, L / 4, -h * 0.35 - bend, L * 0.45, -h * 0.1)
    ctx.set_source_rgba(*SHALE_EDGE, 0.75 * alpha)
    ctx.set_line_width(max(0.6, wdt * 0.16))
    ctx.stroke()
    ctx.restore()


def flake_pts(seed, size):
    rnd = random.Random(seed)
    n = rnd.randint(4, 6)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.3, 0.3)
        r = size * rnd.uniform(0.55, 1.0) * (1.3 if i == 0 else 1.0)
        pts.append((math.cos(a) * r, math.sin(a) * r * 0.62))
    return pts


def draw_flake(ctx, x, y, D, a, seed, size=0.03, fl=None, alpha=1.0, outline=True):
    """A flake or chip of shale: a thin angular piece with a pale edge. fl: lying on the
    ground, foreshortened (else seen as it flies)."""
    pts = [rot(p, a) for p in flake_pts(seed, size * D)]
    sy_ = min(1.0, fl * 1.7) if fl is not None else 1.0
    pts = [(x + px, y + py * sy_) for px, py in pts]
    poly(ctx, pts)
    ctx.set_source_rgba(*mix(SHALE, SHALE_LIT, 0.2), alpha)
    if not outline:
        ctx.fill()
        return
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha)
    ctx.set_line_width(ow(D) * 0.4)
    ctx.stroke()
    ctx.move_to(*pts[0])
    ctx.line_to(*pts[1])
    ctx.set_source_rgba(*SHALE_EDGE, 0.7 * alpha)
    ctx.set_line_width(max(0.6, ow(D) * 0.35))
    ctx.stroke()


def draw_puff(ctx, x, y, D, age, life=0.45, size=0.14, seed=0):
    """Rock dust from a blow: a few pale grey puffs that spread and fade."""
    if not (0 <= age < life):
        return
    u = age / life
    rnd = random.Random(seed)
    for _ in range(5):
        dx, dy = rnd.uniform(-1, 1), rnd.uniform(-0.8, 0.2)
        r = size * D * (0.35 + 0.8 * u) * rnd.uniform(0.6, 1.0)
        px, py = x + dx * size * D * (0.3 + 1.2 * u), y + dy * size * D * (0.3 + u)
        g = cairo.RadialGradient(px, py, 0, px, py, r)
        a = 0.38 * (1 - u) ** 1.5
        g.add_color_stop_rgba(0, 0.84, 0.83, 0.8, a)
        g.add_color_stop_rgba(1, 0.84, 0.83, 0.8, 0)
        ctx.set_source(g)
        ctx.arc(px, py, r, 0, 2 * math.pi)
        ctx.fill()


def debris(seed, n, spread, D, fl, front=0.35, blades=0.05, spalls=0.0):
    """A knapping scatter round a spot: [(dx, dy, angle, seed, size, kind)] with kind 0 a
    chip, 1 a flake, 2 a blade, 3 a spall; dense in the middle, thinning out over two or
    three ball widths, pushed a little towards the front; most of it tiny chips."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        r = spread * D * rnd.random() ** 1.6
        a = rnd.uniform(0, 2 * math.pi)
        dx, dy = math.cos(a) * r, math.sin(a) * r
        dy = (dy + front * spread * D * 0.25 * rnd.random()) * fl
        u = rnd.random()
        if u < blades:
            kind, size = 2, 0.0
        elif u < blades + spalls:
            kind, size = 3, 0.0
        elif u < 0.72:
            kind, size = 0, rnd.uniform(0.006, 0.014)
        else:
            kind, size = 1, rnd.uniform(0.016, 0.034)
        out.append((dx, dy, rnd.uniform(0, 6.3), seed * 101 + i, size, kind))
    return out


def draw_debris(ctx, x, y, D, fl, items, alpha=1.0, glint=0.0, t=0.0):
    for dx, dy, a, s, size, kind in sorted(items, key=lambda e: e[1]):
        px, py = x + dx, y + dy
        if kind == 0:
            draw_flake(ctx, px, py, D, a, s, size, fl=fl, alpha=alpha * 0.9, outline=False)
        elif kind == 1:
            draw_flake(ctx, px, py, D, a, s, size, fl=fl, alpha=alpha)
        elif kind == 2:
            draw_blade(ctx, px, py, D, a, seed=s, L=0.2, fl=fl, alpha=alpha)
        else:
            draw_spall(ctx, px, py, D, a, seed=s, fl=fl, alpha=alpha)
        if glint > 0 and kind:                       # a low sun on a fresh face, now and then
            tw = 0.5 + 0.5 * math.sin(t * 1.9 + s * 1.7)
            if tw > 0.86:
                k = (tw - 0.86) / 0.14 * glint
                g = cairo.RadialGradient(px, py - 0.004 * D, 0, px, py - 0.004 * D, 0.03 * D)
                g.add_color_stop_rgba(0, 1.0, 0.9, 0.78, 0.55 * k)
                g.add_color_stop_rgba(1, 1.0, 0.85, 0.7, 0)
                ctx.set_source(g)
                ctx.arc(px, py - 0.004 * D, 0.03 * D, 0, 2 * math.pi)
                ctx.fill()


# ============================================================ microblades

def wedge_pts(D):
    """A wedge-shaped microblade core in side view, relative to the front of its platform:
    the flat platform along the top, the narrow fluted front (left) where the microblades
    come off, and the keel bellying round underneath like a boat's hull to the back."""
    L, Hh = 0.24 * D, 0.15 * D
    pts = [(0, 0), (L * 0.97, -0.004 * D), (L + 0.004 * D, 0.01 * D)]
    for i in range(1, 16):                                   # the keel, from the back to the front
        u = 1 - i / 16
        pts.append((0.02 * D + (L - 0.02 * D) * u, 0.012 * D + (Hh - 0.012 * D) * (1 - u ** 1.8)))
    pts.append((0.01 * D, Hh * 0.92))
    pts.append((-0.003 * D, Hh * 0.45))
    return pts


def draw_wedge_core(ctx, x, y, D, n_off=0, press=0.0):
    """The core at (x, y) = front of its platform; its front shows a straight flute for
    each microblade taken off; press 0..1 shakes it a little under the presser."""
    jig = 0.003 * D * press * math.sin(press * 40)
    pts = [(x + px + jig, y + py) for px, py in wedge_pts(D)]
    ctx.save()
    poly(ctx, pts)
    g = cairo.LinearGradient(x, y, x + 0.23 * D, y + 0.17 * D)
    g.add_color_stop_rgb(0, *SHALE_LIT)
    g.add_color_stop_rgb(0.55, *SHALE)
    g.add_color_stop_rgb(1, *mix(SHALE, INK, 0.3))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.clip()
    # flake scars from shaping it on both faces
    for cx_, cy_, r in ((0.13, 0.07, 0.05), (0.18, 0.11, 0.045), (0.09, 0.12, 0.04), (0.2, 0.05, 0.04)):
        ctx.arc(x + jig + cx_ * D, y + cy_ * D, r * D, 0, 2 * math.pi)
        ctx.set_source_rgba(*SHALE_EDGE, 0.16)
        ctx.set_line_width(max(0.6, 0.004 * D))
        ctx.stroke()
    # the fluted front: narrow straight grooves running down from the platform
    for k in range(n_off + 2):
        xx = x + jig + 0.004 * D + k * 0.0085 * D
        if xx > x + 0.07 * D:
            break
        ctx.move_to(xx, y + 0.002 * D)
        ctx.line_to(xx - 0.002 * D, y + 0.115 * D)
        ctx.set_source_rgba(*SHALE_EDGE, 0.7 if k < n_off else 0.3)
        ctx.set_line_width(max(0.6, 0.0035 * D))
        ctx.stroke()
    # the platform: flat, from the long spall taken off its top
    ctx.move_to(x, y + 0.008 * D)
    ctx.line_to(x + 0.22 * D, y + 0.003 * D)
    ctx.set_source_rgba(*SHALE_EDGE, 0.55)
    ctx.set_line_width(max(0.6, 0.004 * D))
    ctx.stroke()
    ctx.restore()
    poly(ctx, pts)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D) * 0.8)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def draw_jaws(ctx, x, y, D, back=True):
    """Two plain wooden jaws gripping the core's keel from both sides, tied together at
    both ends (the far one, or the near one with its cord), for a core whose platform
    front is at (x, y)."""
    xa, xb = x + 0.055 * D, x + 0.33 * D
    ctx.save()
    if back:
        poly(ctx, [(xa + 0.015 * D, y + 0.07 * D), (xb + 0.01 * D, y + 0.045 * D),
                   (xb + 0.01 * D, y + 0.1 * D), (xa + 0.015 * D, y + 0.135 * D)])
        outline_fill(ctx, D, mix(JAW, INK, 0.3), 0.8)
    else:
        top = lambda xx: y + 0.088 * D - (xx - xa) / (xb - xa) * 0.028 * D
        hh = 0.062 * D
        poly(ctx, [(xa, top(xa)), (xb, top(xb)), (xb + 0.004 * D, top(xb) + hh), (xa - 0.003 * D, top(xa) + hh + 0.004 * D)])
        g = cairo.LinearGradient(0, top(xa), 0, top(xa) + hh)
        g.add_color_stop_rgb(0, *mix(JAW, (1, 1, 1), 0.18))
        g.add_color_stop_rgb(1, *mix(JAW, INK, 0.25))
        outline_fill(ctx, D, g, 0.8)
        for lx in (xa + 0.025 * D, xb - 0.035 * D):           # cord round both jaws
            for k in range(3):
                xx = lx + k * 0.008 * D
                ctx.move_to(xx, top(xx) - 0.007 * D)
                ctx.line_to(xx + 0.005 * D, top(xx) + hh + 0.006 * D)
                ctx.set_source_rgb(*INK)
                ctx.set_line_width(0.011 * D)
                ctx.stroke_preserve()
                ctx.set_source_rgb(*mix(SINEW, HIDE, 0.4))
                ctx.set_line_width(0.0055 * D)
                ctx.stroke()
    ctx.restore()


def draw_presser(ctx, tip, D, a, scale=1.0):
    """An antler tine used as a presser: tip at `tip`, its butt up and away along a."""
    L = 0.36 * D * scale
    ctx.save()
    ctx.translate(*tip)
    ctx.rotate(a)
    ctx.move_to(0, -0.009 * D)
    ctx.curve_to(L * 0.3, -0.022 * D, L * 0.7, -0.05 * D, L, -0.04 * D)
    ctx.line_to(L, 0.028 * D)
    ctx.curve_to(L * 0.7, 0.016 * D, L * 0.3, 0.016 * D, 0, 0.009 * D)
    ctx.close_path()
    g = cairo.LinearGradient(0, 0, L, 0)
    g.add_color_stop_rgb(0, *mix(ANTLER, (1, 1, 1), 0.3))
    g.add_color_stop_rgb(1, *ANTLER_DARK)
    outline_fill(ctx, D, g, 0.8)
    for k in range(3):                                # the rough burr near the butt
        xx = L * (0.78 + 0.07 * k)
        ctx.move_to(xx, -0.04 * D)
        ctx.line_to(xx - 0.008 * D, 0.02 * D)
        ctx.set_source_rgba(*INK, 0.35)
        ctx.set_line_width(max(0.6, 0.005 * D))
        ctx.stroke()
    ctx.restore()


def draw_microblade(ctx, x, y, D, a, seed=0, fl=None):
    """A microblade: a tiny straight parallel-sided sliver (pencil-lead thin, fingertip
    long), its ridge pale along its back."""
    rnd = random.Random(seed)
    L = D * rnd.uniform(0.1, 0.125)
    wdt = D * rnd.uniform(0.012, 0.015)
    ctx.save()
    ctx.translate(x, y)
    if fl is not None:
        ctx.scale(1, min(1.0, fl * 1.7))
    ctx.rotate(a)
    h = wdt / 2
    ctx.move_to(-L / 2, -h * 0.4)
    ctx.line_to(L / 2, -h)
    ctx.line_to(L / 2, h)
    ctx.line_to(-L / 2, h * 0.5)
    ctx.close_path()
    ctx.set_source_rgb(*mix(SHALE, SHALE_LIT, 0.4))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D) * 0.32)
    ctx.stroke()
    ctx.move_to(-L * 0.45, -h * 0.05)
    ctx.line_to(L * 0.48, -h * 0.25)
    ctx.set_source_rgba(*SHALE_EDGE, 0.9)
    ctx.set_line_width(max(0.5, wdt * 0.22))
    ctx.stroke()
    ctx.restore()


def draw_spall(ctx, x, y, D, a, seed=0, fl=None, alpha=1.0):
    """A platform spall: the long thin sliver taken off the top of a wedge core."""
    rnd = random.Random(seed)
    L = D * rnd.uniform(0.17, 0.22)
    wdt = D * rnd.uniform(0.02, 0.026)
    ctx.save()
    ctx.translate(x, y)
    if fl is not None:
        ctx.scale(1, min(1.0, fl * 1.7))
    ctx.rotate(a)
    ctx.move_to(-L / 2, 0)
    ctx.curve_to(-L / 4, -wdt * 0.7, L / 4, -wdt * 0.6, L / 2, -wdt * 0.1)
    ctx.curve_to(L / 4, wdt * 0.5, -L / 4, wdt * 0.5, -L / 2, 0)
    ctx.close_path()
    ctx.set_source_rgba(*mix(SHALE, SHALE_LIT, 0.3), alpha)
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha)
    ctx.set_line_width(ow(D) * 0.4)
    ctx.stroke()
    ctx.restore()


def draw_hide_pad(ctx, x, y, D, fl, w=0.34, seed=11):
    """A folded piece of hide laid on the snow (or a stone) to work on."""
    rx, ry = w * D, w * D * max(fl, 0.1) * 0.85
    rnd = random.Random(seed)
    pts = []
    for i in range(36):
        a = 2 * math.pi * i / 36
        sq = 1 / max(abs(math.cos(a)), abs(math.sin(a))) ** 0.35      # a rounded square
        r = sq * (1 + 0.05 * math.sin(3 * a + 0.7) + rnd.uniform(-0.025, 0.025))
        pts.append((x + math.cos(a) * rx * r * 0.82, y + math.sin(a) * ry * r * 0.82))
    poly(ctx, pts)
    outline_fill(ctx, D, HIDE, 0.8)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(0.84, 0.72)
    ctx.translate(-x, -y)
    poly(ctx, pts)
    ctx.restore()
    ctx.set_source_rgb(*HIDE_IN)
    ctx.fill()
    ctx.move_to(x - rx * 0.7, y - ry * 0.12)                 # the fold
    ctx.curve_to(x - rx * 0.2, y - ry * 0.2, x + rx * 0.3, y - ry * 0.05, x + rx * 0.72, y - ry * 0.15)
    ctx.set_source_rgba(*mix(HIDE, INK, 0.3), 0.6)
    ctx.set_line_width(max(0.6, 0.006 * D))
    ctx.stroke()


# ============================================================ tanged point and spear

PT_L = 0.27                    # base to tip, in D (a fifth to a quarter of a ball and a bit)
PT_BACK = 0.09                 # from the base to the point's origin


def point_outline(D, tang=1.0, n=48):
    """A blade becoming a tanged point, tip along +x, its base PT_BACK D to the left of the
    origin. tang 0: the plain blade; 1: its base narrowed into a stem by retouch."""
    L = PT_L * D
    Wd = 0.04 * D
    top, bot = [], []
    for i in range(n + 1):
        u = i / n                                    # 0 base .. 1 tip
        if u < 0.4:                                  # the blade's base end, rounded off
            hw = Wd * (0.72 + 0.28 * math.sin(math.pi / 2 * u / 0.4))
        else:                                        # tapering straight-ish to a sharp tip
            hw = Wd * ((1 - u) / 0.6) ** 0.85
        pinch = tang * (1 - smoothstep((u - 0.24) / 0.12))
        hw *= 1 - 0.6 * pinch
        x = -PT_BACK * D + u * L
        top.append((x, -hw * (0.92 if u > 0.3 else 1.0)))    # one edge left straight
        bot.append((x, hw))
    return top + bot[::-1]


def draw_point(ctx, x, y, D, a, tang=1.0, glint=0.0):
    """The point with its origin at (x, y), tip along angle a."""
    pts = [rot(p, a) for p in point_outline(D, tang)]
    pts = [(x + px, y + py) for px, py in pts]
    ctx.save()
    poly(ctx, pts)
    g = cairo.LinearGradient(x, y - 0.05 * D, x, y + 0.05 * D)
    g.add_color_stop_rgb(0, *SHALE_LIT)
    g.add_color_stop_rgb(1, *mix(SHALE, INK, 0.2))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.clip()
    # the ridge down its back, and retouch nicks along both edges of the tang
    p0, p1 = rot((-PT_BACK * D, 0.002 * D), a), rot(((PT_L - PT_BACK) * D, -0.002 * D), a)
    ctx.move_to(x + p0[0], y + p0[1])
    ctx.line_to(x + p1[0], y + p1[1])
    ctx.set_source_rgba(*SHALE_EDGE, 0.6)
    ctx.set_line_width(max(0.6, 0.005 * D))
    ctx.stroke()
    if tang > 0.05:
        for k in range(5):
            for sgn in (-1, 1):
                q = rot((-PT_BACK * D + (k + 0.5) * 0.013 * D, sgn * 0.024 * D), a)
                ctx.arc(x + q[0], y + q[1], 0.008 * D, 0, 2 * math.pi)
                ctx.set_source_rgba(*SHALE_EDGE, 0.45 * tang)
                ctx.set_line_width(max(0.5, 0.0035 * D))
                ctx.stroke()
    ctx.restore()
    poly(ctx, pts)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D) * 0.7)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    if glint > 0:
        q = rot(((PT_L - PT_BACK - 0.04) * D, -0.006 * D), a)
        gx, gy = x + q[0], y + q[1]
        g = cairo.RadialGradient(gx, gy, 0, gx, gy, 0.08 * D)
        g.add_color_stop_rgba(0, 1, 0.97, 0.9, 0.9 * glint)
        g.add_color_stop_rgba(1, 1, 0.9, 0.8, 0)
        ctx.set_source(g)
        ctx.arc(gx, gy, 0.08 * D, 0, 2 * math.pi)
        ctx.fill()
        r = 0.045 * D * glint
        ctx.move_to(gx - r, gy)
        ctx.line_to(gx + r, gy)
        ctx.move_to(gx, gy - r)
        ctx.line_to(gx, gy + r)
        ctx.set_source_rgba(1, 1, 1, 0.8 * glint)
        ctx.set_line_width(max(0.6, 0.005 * D))
        ctx.stroke()


def tang_base(x, y, D, a):
    """Where the tang's end is, for a point drawn at (x, y) along a."""
    q = rot((-PT_BACK * D, 0), a)
    return x + q[0], y + q[1]


SHAFT_W = 0.036


def draw_shaft(ctx, p0, p1, D, split=0.0):
    """A slender spear shaft from p0 (its butt) to p1 (the end that takes the point);
    split: how far open the slit in that end is (0 shut .. 1 open)."""
    w = SHAFT_W * D
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    a = math.atan2(dy, dx)
    ctx.save()
    ctx.translate(*p0)
    ctx.rotate(a)
    ctx.move_to(0, -w * 0.46)
    ctx.line_to(L, -w / 2)
    ctx.line_to(L, w / 2)
    ctx.line_to(0, w * 0.54)
    ctx.close_path()
    g = cairo.LinearGradient(0, -w / 2, 0, w / 2)
    g.add_color_stop_rgb(0, *mix(WOOD, (1, 1, 1), 0.22))
    g.add_color_stop_rgb(1, *WOOD_DARK)
    outline_fill(ctx, D, g, 0.75)
    if split > 0:                                      # the slit: a dark wedge in the end
        sl = 0.08 * D
        ctx.move_to(L - sl, 0)
        ctx.line_to(L, -w * 0.3 * split)
        ctx.line_to(L, w * 0.3 * split)
        ctx.close_path()
        ctx.set_source_rgb(*mix(WOOD_DARK, INK, 0.5))
        ctx.fill()
    rnd = random.Random(int(L) % 97)
    for k in range(int(L / (0.22 * D))):               # knots where twigs were trimmed
        xx = (k + rnd.uniform(0.2, 0.8)) * 0.22 * D
        ctx.save()
        ctx.translate(xx, rnd.uniform(-0.25, 0.25) * w)
        ctx.scale(1.6, 1)
        ctx.arc(0, 0, 0.0055 * D, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(*WOOD_DARK, 0.7)
        ctx.fill()
    ctx.restore()


def draw_binding(ctx, p, D, a, k, turns=9):
    """Sinew wound round the joint of point and shaft: turns appear one after another
    from the shaft end towards the point; k 0..1."""
    n = k * turns
    w = SHAFT_W * D * 1.15
    ctx.save()
    ctx.translate(*p)
    ctx.rotate(a)
    for i in range(int(math.ceil(n))):
        part = min(1.0, n - i)
        xx = -0.075 * D + i * 0.0145 * D
        y0, y1 = -w / 2 - 0.003 * D, -w / 2 + (w + 0.006 * D) * part
        ctx.move_to(xx, y0)
        ctx.line_to(xx + 0.012 * D * part, y1)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(0.016 * D)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*SINEW)
        ctx.set_line_width(0.009 * D)
        ctx.stroke()
    ctx.restore()


def draw_thread(ctx, p, q, D):
    """The strand running from the binding to the hank while it is wound."""
    ctx.move_to(*p)
    ctx.curve_to(p[0], p[1] + 0.05 * D, q[0], q[1] - 0.05 * D, q[0], q[1])
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(0.011 * D)
    ctx.stroke_preserve()
    ctx.set_source_rgb(*SINEW)
    ctx.set_line_width(0.005 * D)
    ctx.stroke()


def draw_coil(ctx, x, y, D, left=1.0):
    """A small hank of sinew, shrinking as it is used up (left 0..1)."""
    if left <= 0.02:
        return
    q = left ** 0.6
    r = 0.045 * D * q
    lw = 0.4 + 0.6 * q
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.75)
    for k in range(3 if q > 0.5 else 2):
        ctx.arc(0, 0, r * (1 - 0.22 * k), 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(0.016 * D * lw)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*SINEW)
        ctx.set_line_width(0.008 * D * lw)
        ctx.stroke()
    ctx.restore()


def draw_spear(ctx, butt, D, a, length=1.45, tang=1.0, bind=1.0, glint=0.0):
    """A hafted spear: shaft from `butt` along angle a, the point set in its end and bound."""
    L = length * D
    end = (butt[0] + math.cos(a) * L, butt[1] + math.sin(a) * L)
    draw_shaft(ctx, butt, end, D, split=0.0)
    q = rot(((PT_BACK - 0.05) * D, 0), a)
    draw_point(ctx, end[0] + q[0], end[1] + q[1], D, a, tang=tang, glint=glint)
    draw_binding(ctx, end, D, a, bind)
    return end


# ============================================================ the block of shale

class ShaleBlock:
    """An angular block of shale as it was carried in: a chunk with flat broken faces,
    its weathered grey-brown skin on top and fresh dark breaks on its sides. (x, y) is the
    middle of its bottom."""

    def __init__(self, seed, w=0.55, h=0.34):
        rnd = random.Random(seed)
        self.w, self.h = w, h
        j = lambda: rnd.uniform(-0.03, 0.03)
        self.out = [(-0.5 * w + j(), 0.0), (-0.52 * w + j(), -0.55 * h + j()), (-0.3 * w + j(), -0.95 * h + j()),
                    (0.22 * w + j(), -1.0 * h + j()), (0.5 * w + j(), -0.7 * h + j()), (0.48 * w + j(), 0.0)]
        o = self.out
        self.top = [o[1], o[2], o[3], o[4], (0.18 * w, -0.62 * h), (-0.3 * w, -0.5 * h)]
        self.fresh = [(0.18 * w, -0.62 * h), o[4], o[5], (0.05 * w, 0.0), (0.0, -0.35 * h)]

    def draw(self, ctx, x, y, D, a=0.0):
        def f(p):
            q = rot(p, a)
            return x + q[0] * D, y + q[1] * D
        poly(ctx, [f(p) for p in self.out])
        g = cairo.LinearGradient(*f((-0.3, -0.3)), *f((0.3, 0.0)))
        g.add_color_stop_rgb(0, *RIND)
        g.add_color_stop_rgb(1, *mix(RIND, INK, 0.35))
        outline_fill(ctx, D, g)
        poly(ctx, [f(p) for p in self.top])
        ctx.set_source_rgb(*RIND_LIT)
        ctx.fill()
        poly(ctx, [f(p) for p in self.fresh])
        g = cairo.LinearGradient(*f((0.1, -0.5)), *f((0.3, 0.0)))
        g.add_color_stop_rgb(0, *SHALE_LIT)
        g.add_color_stop_rgb(1, *SHALE)
        ctx.set_source(g)
        ctx.fill()
        for p, q in ((self.fresh[0], self.fresh[4]), (self.fresh[4], self.fresh[3])):
            ctx.move_to(*f(p))
            ctx.line_to(*f(q))
            ctx.set_source_rgba(*SHALE_EDGE, 0.6)
            ctx.set_line_width(max(0.6, 0.007 * D))
            ctx.stroke()
        poly(ctx, [f(p) for p in self.out])
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(ow(D))
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
