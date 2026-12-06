"""Stone-tool props for chapter 1: anvil stones, hammerstones, shale cores that lose a
flake at each blow, flakes, a wedge-shaped microblade core in its holder with an antler
presser and the microblades it gives, a blade becoming a tanged point, a spear shaft and
the binding that holds the point in it.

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
SHALE = hexrgb('#4b5058')          # the dark grey shale of the 수양개 workshop
SHALE_LIT = hexrgb('#7d848e')
SHALE_EDGE = hexrgb('#a9b0b8')
SHALE_SCAR = hexrgb('#5c626b')
ANVIL = hexrgb('#8c8478')
ANVIL_LIT = hexrgb('#c2b6a2')
HAMMER = hexrgb('#b3a184')
HAMMER_LIT = hexrgb('#ddcfb4')
ANTLER = hexrgb('#cbb18a')
ANTLER_DARK = hexrgb('#8c7250')
WOOD = hexrgb('#9a7a57')
WOOD_DARK = hexrgb('#6a5038')
SINEW = hexrgb('#e3d4b2')
HIDE = hexrgb('#9c7a55')
HIDE_IN = hexrgb('#d6c09a')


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


def outline_fill(ctx, D, fill):
    ctx.set_source(fill) if isinstance(fill, cairo.Pattern) else ctx.set_source_rgb(*fill)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D))
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


# ============================================================ anvil and hammer

def anvil_shape(seed, D):
    """A flat river slab: its outline seen from the side, as (top edge, side) point lists
    relative to the middle of its top, before foreshortening."""
    rnd = random.Random(seed)
    L = D * rnd.uniform(0.5, 0.62)                   # half length
    hgt = D * rnd.uniform(0.13, 0.17)                # how far it stands out of the snow
    return L, hgt, [rnd.uniform(-1, 1) for _ in range(12)]


def draw_anvil(ctx, x, y, D, fl, seed=0, lit=1.0):
    """An anvil stone half sunk in the snow at ground point (x, y): a flat river slab whose
    top is seen at the ground's slant, a rounded side, pale pecking on top."""
    L, hgt, j = anvil_shape(seed, D)
    top_ry = L * max(fl, 0.1) * 0.95
    ty = y - hgt                                     # the middle of its top face

    def top_pt(a):
        r = 1 + 0.05 * math.sin(2 * a + j[0]) + 0.035 * math.sin(3 * a + j[1]) + 0.02 * math.sin(5 * a + j[2])
        return x + L * r * math.cos(a), ty + top_ry * r * math.sin(a)
    # the side: the front half of the top's rim, then round and down into the snow
    pts = [top_pt(math.pi * i / 30) for i in range(31)]          # front rim, right to left
    for i in range(31):
        a = math.pi * (1 - i / 30)
        bulge = 1.04 + 0.03 * math.sin(a * 2 + j[3])
        pts.append((x + L * bulge * math.cos(a), y + top_ry * 0.5 * math.sin(a) - 0.25 * hgt * math.sin(a) ** 6))
    poly(ctx, pts)
    g = cairo.LinearGradient(0, ty, 0, y + top_ry * 0.5)
    g.add_color_stop_rgb(0, *mix(ANVIL, INK, 0.12))
    g.add_color_stop_rgb(1, *mix(ANVIL, INK, 0.42))
    outline_fill(ctx, D, g)
    # top face
    poly(ctx, [top_pt(2 * math.pi * i / 60) for i in range(60)])
    g = cairo.LinearGradient(x - L, ty - top_ry, x + L, ty + top_ry)
    g.add_color_stop_rgb(0, *mix(ANVIL, ANVIL_LIT, 0.3 * lit))
    g.add_color_stop_rgb(1, *mix(ANVIL, ANVIL_LIT, 0.85 * lit))
    outline_fill(ctx, D, g)
    # pecking: pale pits worn in the middle of the top
    rnd = random.Random(seed + 77)
    for _ in range(30):
        a, r = rnd.uniform(0, 2 * math.pi), (rnd.random() ** 0.7) * 0.42
        ctx.save()
        ctx.translate(x + math.cos(a) * r * L, ty + math.sin(a) * r * top_ry)
        ctx.scale(1, max(0.35, fl * 1.5))
        ctx.arc(0, 0, 0.009 * D, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(*mix(ANVIL_LIT, (1, 1, 1), 0.4), 0.7)
        ctx.fill()
    return ty                                        # the y of its working surface


def anvil_top(x, y, D, seed=0):
    L, hgt, j = anvil_shape(seed, D)
    return y - hgt


def draw_hammer(ctx, x, y, D, a=0.0, scale=1.0):
    """A hammerstone: an egg-shaped quartzite cobble, its working end pecked pale."""
    r = 0.13 * D * scale
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    ctx.save()
    ctx.scale(r * 1.25, r)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    g = cairo.LinearGradient(-r, -r, r, r)
    g.add_color_stop_rgb(0, *HAMMER_LIT)
    g.add_color_stop_rgb(1, *mix(HAMMER, INK, 0.25))
    outline_fill(ctx, D, g)
    ctx.save()                                       # the battered end (it points down: +y)
    ctx.translate(0, r * 0.62)
    ctx.scale(r * 0.6, r * 0.3)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(*mix(HAMMER_LIT, (1, 1, 1), 0.35), 0.85)
    ctx.fill()
    ctx.restore()


# ============================================================ cores and flakes

class Core:
    """A shale core seen from the side: a blocky slab whose outline loses a scallop at each
    flake taken off it. Points are relative to its middle, in units of D."""

    def __init__(self, seed, w=0.36, h=0.22, n=160):
        rnd = random.Random(seed)
        corners = [(-w / 2, -h / 2 + rnd.uniform(-0.02, 0.03)), (w / 2 - rnd.uniform(0, 0.04), -h / 2),
                   (w / 2 + rnd.uniform(0, 0.02), h / 2 - rnd.uniform(0.02, 0.05)),
                   (w / 2 - 0.05, h / 2), (-w / 2 + rnd.uniform(0.02, 0.06), h / 2 + rnd.uniform(-0.01, 0.01))]
        pts = []
        for i in range(len(corners)):                 # resample the outline evenly
            a, b = corners[i], corners[(i + 1) % len(corners)]
            seg = math.hypot(b[0] - a[0], b[1] - a[1])
            m = max(2, int(n * seg / (2 * (w + h))))
            for k in range(m):
                u = k / m
                pts.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
        self.base = pts
        self.bites = []                              # (cx, cy, r): scallops taken off
        self.rnd = rnd

    def bite_at(self, ang, depth=0.06, r=0.085):
        """The scallop a blow takes off at the outline point in direction ang."""
        best = max(self.base, key=lambda p: p[0] * math.cos(ang) + p[1] * math.sin(ang))
        c = (best[0] + math.cos(ang) * (r - depth), best[1] + math.sin(ang) * (r - depth))
        return c[0], c[1], r

    def outline(self, n_bites):
        pts = list(self.base)
        for cx, cy, r in self.bites[:n_bites]:
            out = []
            for px, py in pts:
                dx, dy = px - cx, py - cy
                d = math.hypot(dx, dy)
                if d < r:
                    out.append((cx + dx / max(d, 1e-6) * r, cy + dy / max(d, 1e-6) * r))
                else:
                    out.append((px, py))
            pts = out
        return pts

    def draw(self, ctx, x, y, D, a=0.0, n_bites=0, fresh=None, fresh_k=1.0):
        """Draw it with its middle at (x, y), turned by a; fresh: index of the newest scar,
        drawn lighter (just struck) by fresh_k."""
        pts = [rot(p, a) for p in self.outline(n_bites)]
        pts = [(x + px * D, y + py * D) for px, py in pts]
        ctx.save()
        poly(ctx, pts)
        g = cairo.LinearGradient(x - 0.2 * D, y - 0.15 * D, x + 0.2 * D, y + 0.15 * D)
        g.add_color_stop_rgb(0, *SHALE_LIT)
        g.add_color_stop_rgb(0.45, *SHALE)
        g.add_color_stop_rgb(1, *mix(SHALE, INK, 0.35))
        ctx.set_source(g)
        ctx.fill_preserve()
        ctx.clip_preserve()
        # bedding: shale splits in thin layers, a few faint lines along its length
        ctx.new_path()
        for k in range(4):
            yy = -0.07 + 0.045 * k
            p0, p1 = rot((-0.3, yy), a), rot((0.3, yy + 0.01), a)
            ctx.move_to(x + p0[0] * D, y + p0[1] * D)
            ctx.line_to(x + p1[0] * D, y + p1[1] * D)
        ctx.set_source_rgba(*SHALE_EDGE, 0.16)
        ctx.set_line_width(max(0.6, 0.006 * D))
        ctx.stroke()
        # scars: each a scallop with ripples round the point of the blow
        for i, (cx, cy, r) in enumerate(self.bites[:n_bites]):
            c = rot((cx, cy), a)
            X, Y = x + c[0] * D, y + c[1] * D
            light = 0.35 + (0.55 * fresh_k if i == fresh else 0.0)
            ctx.arc(X, Y, r * 1.45 * D, 0, 2 * math.pi)
            ctx.set_source_rgba(*SHALE_SCAR, 0.9)
            ctx.fill()
            for q in (1.12, 1.3):
                ctx.arc(X, Y, r * q * D, 0, 2 * math.pi)
                ctx.set_source_rgba(*SHALE_EDGE, light * (1.4 - q))
                ctx.set_line_width(max(0.6, 0.008 * D))
                ctx.stroke()
        ctx.restore()
        poly(ctx, pts)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(ow(D))
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
        # a glint along the top edge
        top = [p for p in pts if p[1] < y - 0.05 * D]
        if len(top) > 3:
            ctx.move_to(*top[1])
            for p in top[2:-1]:
                ctx.line_to(*p)
            ctx.set_source_rgba(*SHALE_EDGE, 0.5)
            ctx.set_line_width(max(0.7, 0.01 * D))
            ctx.stroke()

    def point_on(self, ang, x, y, D, a=0.0):
        """Screen point of the outline's extreme in direction ang (before turning)."""
        best = max(self.base, key=lambda p: p[0] * math.cos(ang) + p[1] * math.sin(ang))
        c = rot(best, a)
        return x + c[0] * D, y + c[1] * D


def flake_pts(seed, size):
    rnd = random.Random(seed)
    n = rnd.randint(4, 6)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.3, 0.3)
        r = size * rnd.uniform(0.55, 1.0) * (1.25 if i == 0 else 1.0)
        pts.append((math.cos(a) * r, math.sin(a) * r * 0.62))
    return pts


def draw_flake(ctx, x, y, D, a, seed, size=0.05, fl=None, alpha=1.0):
    """A flake of shale: a thin angular chip with a pale edge. fl: lying on the ground,
    foreshortened (else seen as it flies)."""
    pts = [rot(p, a) for p in flake_pts(seed, size * D)]
    sy_ = fl * 1.6 if fl is not None else 1.0
    pts = [(x + px, y + py * min(1.0, sy_)) for px, py in pts]
    ctx.save()
    poly(ctx, pts)
    ctx.set_source_rgba(*mix(SHALE, INK, 0.1), alpha)
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha)
    ctx.set_line_width(ow(D) * 0.45)
    ctx.stroke()
    ctx.move_to(*pts[0])
    ctx.line_to(*pts[1])
    ctx.set_source_rgba(*SHALE_EDGE, 0.75 * alpha)
    ctx.set_line_width(max(0.6, ow(D) * 0.4))
    ctx.stroke()
    ctx.restore()


def draw_puff(ctx, x, y, D, age, life=0.45, size=0.16, seed=0):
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
        a = 0.42 * (1 - u) ** 1.5
        g.add_color_stop_rgba(0, 0.86, 0.85, 0.83, a)
        g.add_color_stop_rgba(1, 0.86, 0.85, 0.83, 0)
        ctx.set_source(g)
        ctx.arc(px, py, r, 0, 2 * math.pi)
        ctx.fill()


def debris(seed, n, spread, D, fl, flat_x=1.0):
    """A scatter of knapping debris round a spot: [(dx, dy, angle, seed, size)], denser
    near the middle, foreshortened on the ground."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        r = spread * D * rnd.random() ** 0.6
        a = rnd.uniform(0, 2 * math.pi)
        out.append((math.cos(a) * r * flat_x, math.sin(a) * r * fl, rnd.uniform(0, 6.3), seed * 101 + i,
                    rnd.uniform(0.018, 0.05)))
    return out


def draw_debris(ctx, x, y, D, fl, items, alpha=1.0, glint=0.0, t=0.0):
    for dx, dy, a, s, size in sorted(items, key=lambda e: e[1]):
        draw_flake(ctx, x + dx, y + dy, D, a, s, size, fl=fl, alpha=alpha)
        if glint > 0:                                 # a low sun catching an edge now and then
            tw = 0.5 + 0.5 * math.sin(t * 2.3 + s * 1.7)
            if tw > 0.82:
                k = (tw - 0.82) / 0.18 * glint
                px, py = x + dx, y + dy - 0.005 * D
                g = cairo.RadialGradient(px, py, 0, px, py, 0.05 * D)
                g.add_color_stop_rgba(0, 1.0, 0.9, 0.75, 0.9 * k)
                g.add_color_stop_rgba(1, 1.0, 0.8, 0.6, 0)
                ctx.set_source(g)
                ctx.arc(px, py, 0.05 * D, 0, 2 * math.pi)
                ctx.fill()


# ============================================================ microblades

def micro_core_pts(D):
    """A wedge-shaped microblade core in side view (its fluted front faces left): a flat
    platform on top, a keel curving down to the back. Relative to the platform's front."""
    L, Hh = 0.26 * D, 0.2 * D
    pts = [(0, 0), (L * 0.95, -0.006 * D), (L, 0.01 * D)]
    for i in range(1, 13):                           # the keel, from the back round to the front
        a = math.pi * i / 12
        pts.append((L * 0.5 + L * 0.5 * math.cos(a), Hh * math.sin(a) ** 0.85))
    pts.append((-0.004 * D, Hh * 0.55))
    return pts


def draw_micro_core(ctx, x, y, D, n_off=0, press=0.0):
    """The core at (x, y) = front of its platform; its front face shows a flute for each
    microblade taken off; press 0..1 shakes it a little under the presser."""
    pts = micro_core_pts(D)
    jig = 0.004 * D * press
    pts = [(x + px + jig, y + py) for px, py in pts]
    ctx.save()
    poly(ctx, pts)
    g = cairo.LinearGradient(x, y, x + 0.26 * D, y + 0.2 * D)
    g.add_color_stop_rgb(0, *SHALE_LIT)
    g.add_color_stop_rgb(0.5, *SHALE)
    g.add_color_stop_rgb(1, *mix(SHALE, INK, 0.3))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.clip_preserve()
    ctx.new_path()
    # the fluted face: narrow parallel scars down the front
    for k in range(n_off + 3):
        xx = x + jig + 0.006 * D + k * 0.011 * D
        if xx > x + 0.09 * D:
            break
        ctx.move_to(xx, y + 0.003 * D)
        ctx.curve_to(xx + 0.002 * D, y + 0.06 * D, xx - 0.003 * D, y + 0.1 * D, xx - 0.006 * D, y + 0.13 * D)
        ctx.set_source_rgba(*SHALE_EDGE, 0.55 if k < n_off + 2 else 0.25)
        ctx.set_line_width(max(0.6, 0.004 * D))
        ctx.stroke()
    # lateral scars from shaping the wedge
    for cx_, cy_, r in ((0.15, 0.07, 0.05), (0.2, 0.12, 0.045), (0.1, 0.14, 0.04)):
        ctx.arc(x + jig + cx_ * D, y + cy_ * D, r * D, 0, 2 * math.pi)
        ctx.set_source_rgba(*SHALE_EDGE, 0.13)
        ctx.set_line_width(max(0.6, 0.005 * D))
        ctx.stroke()
    ctx.restore()
    poly(ctx, pts)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D) * 0.8)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def draw_holder(ctx, x, y, D, back=True):
    """A split wooden block that grips the core (the front half, or the back one)."""
    hx, hy = x + 0.085 * D, y + 0.105 * D
    wv, hh = 0.27 * D, 0.1 * D
    ctx.save()
    if back:
        ctx.rectangle(hx - 0.02 * D, hy - hh * 0.2, wv, hh)
        outline_fill(ctx, D, mix(WOOD_DARK, INK, 0.1))
    else:
        ctx.move_to(hx - 0.04 * D, hy)
        ctx.line_to(hx + wv - 0.04 * D, hy - 0.01 * D)
        ctx.line_to(hx + wv - 0.03 * D, hy + hh)
        ctx.line_to(hx - 0.05 * D, hy + hh + 0.01 * D)
        ctx.close_path()
        g = cairo.LinearGradient(0, hy, 0, hy + hh)
        g.add_color_stop_rgb(0, *mix(WOOD, (1, 1, 1), 0.15))
        g.add_color_stop_rgb(1, *WOOD_DARK)
        outline_fill(ctx, D, g)
        for k in range(2):                            # a lashing round it
            lx = hx + (0.06 + 0.16 * k) * D
            ctx.move_to(lx, hy - 0.012 * D)
            ctx.line_to(lx + 0.02 * D, hy + hh + 0.01 * D)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(0.026 * D)
            ctx.stroke_preserve()
            ctx.set_source_rgb(*SINEW)
            ctx.set_line_width(0.014 * D)
            ctx.stroke()
    ctx.restore()


def draw_presser(ctx, tip, D, a, scale=1.0):
    """An antler tine used as a presser: tip at `tip`, its butt up and away along angle a."""
    L = 0.62 * D * scale
    ctx.save()
    ctx.translate(*tip)
    ctx.rotate(a)
    # along +x from the tip: a slightly curved, tapering tine
    ctx.move_to(0, -0.012 * D)
    ctx.curve_to(L * 0.3, -0.03 * D, L * 0.7, -0.07 * D, L, -0.05 * D)
    ctx.line_to(L, 0.035 * D)
    ctx.curve_to(L * 0.7, 0.02 * D, L * 0.3, 0.02 * D, 0, 0.012 * D)
    ctx.close_path()
    g = cairo.LinearGradient(0, 0, L, 0)
    g.add_color_stop_rgb(0, *mix(ANTLER, (1, 1, 1), 0.3))
    g.add_color_stop_rgb(1, *ANTLER_DARK)
    outline_fill(ctx, D, g)
    for k in range(4):                                # the rough burr texture near the butt
        xx = L * (0.72 + 0.07 * k)
        ctx.move_to(xx, -0.05 * D)
        ctx.line_to(xx - 0.01 * D, 0.025 * D)
        ctx.set_source_rgba(*INK, 0.35)
        ctx.set_line_width(max(0.6, 0.006 * D))
        ctx.stroke()
    ctx.restore()


def draw_microblade(ctx, x, y, D, a, seed=0, fl=None):
    """A microblade: a long thin parallel-sided sliver, a little curved, its far end
    snapped square and its near end tapering where it came off the core."""
    rnd = random.Random(seed)
    L = D * rnd.uniform(0.12, 0.15)
    wdt = D * rnd.uniform(0.014, 0.018)
    bend = D * rnd.uniform(0.004, 0.009)
    ctx.save()
    ctx.translate(x, y)
    if fl is not None:
        ctx.scale(1, min(1.0, fl * 1.6))
    ctx.rotate(a)
    h = wdt / 2
    ctx.move_to(-L / 2, -h * 0.3)
    ctx.curve_to(-L / 4, -h - bend, L / 4, -h - bend, L / 2, -h)
    ctx.line_to(L / 2, h)
    ctx.curve_to(L / 4, h - bend, -L / 4, h - bend, -L / 2, h * 0.4)
    ctx.close_path()
    ctx.set_source_rgb(*mix(SHALE, SHALE_LIT, 0.25))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D) * 0.42)
    ctx.stroke()
    ctx.move_to(-L * 0.42, -h * 0.35)
    ctx.curve_to(-L / 4, -h * 0.2 - bend, L / 4, -h * 0.2 - bend, L * 0.47, -h * 0.25)
    ctx.set_source_rgba(*SHALE_EDGE, 0.85)
    ctx.set_line_width(max(0.6, wdt * 0.22))
    ctx.stroke()
    ctx.restore()


def draw_hide_pad(ctx, x, y, D, fl, w=0.42):
    """A small piece of hide laid on the snow to catch the microblades."""
    rx, ry = w * D, w * D * max(fl, 0.1) * 0.9
    rnd = random.Random(11)
    pts = []
    for i in range(36):
        a = 2 * math.pi * i / 36
        r = 1 + 0.06 * math.sin(3 * a + 0.7) + rnd.uniform(-0.03, 0.03)
        pts.append((x + math.cos(a) * rx * r, y + math.sin(a) * ry * r))
    poly(ctx, pts)
    outline_fill(ctx, D, HIDE)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(0.86, 0.78)
    ctx.translate(-x, -y)
    poly(ctx, pts)
    ctx.restore()
    ctx.set_source_rgb(*HIDE_IN)
    ctx.fill()


# ============================================================ tanged point and spear

def point_outline(D, tang=1.0, n=48):
    """A blade becoming a tanged point (슴베찌르개), tip along +x, its base 0.2 D to the
    left of the origin. tang 0: the plain blade; 1: the base narrowed into a stem by
    retouch on both edges."""
    L = 0.5 * D
    Wd = 0.072 * D
    top, bot = [], []
    for i in range(n + 1):
        u = i / n                                    # 0 base .. 1 tip
        hw = Wd * math.sin(math.pi * (0.1 + 0.9 * u)) ** 0.62
        pinch = tang * (1 - smoothstep((u - 0.17) / 0.17))
        hw *= 1 - 0.52 * pinch
        x = -0.2 * D + u * L
        top.append((x, -hw))
        bot.append((x, hw * 0.86))
    return top + bot[::-1]


def draw_point(ctx, x, y, D, a, tang=1.0, glint=0.0):
    """The point with its base at (x, y), tip along angle a."""
    pts = [rot(p, a) for p in point_outline(D, tang)]
    pts = [(x + px, y + py) for px, py in pts]
    ctx.save()
    poly(ctx, pts)
    g = cairo.LinearGradient(x, y - 0.08 * D, x, y + 0.08 * D)
    g.add_color_stop_rgb(0, *SHALE_LIT)
    g.add_color_stop_rgb(1, *mix(SHALE, INK, 0.25))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.clip_preserve()
    ctx.new_path()
    # the ridge down its middle, and retouch nicks along the tang
    p0, p1 = rot((-0.18 * D, 0), a), rot((0.3 * D, -0.004 * D), a)
    ctx.move_to(x + p0[0], y + p0[1])
    ctx.line_to(x + p1[0], y + p1[1])
    ctx.set_source_rgba(*SHALE_EDGE, 0.55)
    ctx.set_line_width(max(0.6, 0.008 * D))
    ctx.stroke()
    if tang > 0.05:
        for k in range(5):
            for sgn in (-1, 1):
                q = rot((-0.18 * D + k * 0.022 * D, sgn * 0.024 * D), a)
                ctx.arc(x + q[0], y + q[1], 0.012 * D, 0, 2 * math.pi)
                ctx.set_source_rgba(*SHALE_EDGE, 0.3 * tang)
                ctx.fill()
    ctx.restore()
    poly(ctx, pts)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(ow(D) * 0.8)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    if glint > 0:
        q = rot((0.24 * D, -0.012 * D), a)
        gx, gy = x + q[0], y + q[1]
        g = cairo.RadialGradient(gx, gy, 0, gx, gy, 0.09 * D)
        g.add_color_stop_rgba(0, 1, 0.97, 0.9, glint)
        g.add_color_stop_rgba(1, 1, 0.9, 0.8, 0)
        ctx.set_source(g)
        ctx.arc(gx, gy, 0.09 * D, 0, 2 * math.pi)
        ctx.fill()
        ctx.move_to(gx - 0.05 * D * glint, gy)
        ctx.line_to(gx + 0.05 * D * glint, gy)
        ctx.move_to(gx, gy - 0.05 * D * glint)
        ctx.line_to(gx, gy + 0.05 * D * glint)
        ctx.set_source_rgba(1, 1, 1, 0.8 * glint)
        ctx.set_line_width(max(0.6, 0.006 * D))
        ctx.stroke()


def tang_base(x, y, D, a):
    """Where the tang's end is, for a point drawn at (x, y) along a."""
    q = rot((-0.2 * D, 0), a)
    return x + q[0], y + q[1]


def draw_shaft(ctx, p0, p1, D, split=0.0):
    """A spear shaft from p0 (its butt) to p1 (the end that takes the point); split: how
    far open the slot in that end is (0 shut .. 1 open)."""
    w = 0.055 * D
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    a = math.atan2(dy, dx)
    ctx.save()
    ctx.translate(*p0)
    ctx.rotate(a)
    ctx.move_to(0, -w / 2)
    ctx.line_to(L, -w / 2)
    ctx.line_to(L, w / 2)
    ctx.line_to(0, w / 2)
    ctx.close_path()
    g = cairo.LinearGradient(0, -w / 2, 0, w / 2)
    g.add_color_stop_rgb(0, *mix(WOOD, (1, 1, 1), 0.2))
    g.add_color_stop_rgb(1, *WOOD_DARK)
    outline_fill(ctx, D, g)
    if split > 0:                                      # the slot: a dark wedge cut into the end
        sl = 0.12 * D
        ctx.move_to(L - sl, 0)
        ctx.line_to(L, -w * 0.28 * split)
        ctx.line_to(L, w * 0.28 * split)
        ctx.close_path()
        ctx.set_source_rgb(*mix(WOOD_DARK, INK, 0.5))
        ctx.fill()
    for k in range(int(L / (0.3 * D))):               # grain
        xx = (k + 0.5) * 0.3 * D
        ctx.move_to(xx, -w * 0.2)
        ctx.line_to(xx + 0.12 * D, -w * 0.15)
        ctx.set_source_rgba(*WOOD_DARK, 0.4)
        ctx.set_line_width(max(0.6, 0.006 * D))
        ctx.stroke()
    ctx.restore()


def draw_binding(ctx, p, D, a, k, turns=7):
    """Sinew wound round the joint of point and shaft: turns appear one after another
    from the shaft end towards the point; k 0..1."""
    n = k * turns
    w = 0.065 * D
    ctx.save()
    ctx.translate(*p)
    ctx.rotate(a)
    for i in range(int(math.ceil(n))):
        part = min(1.0, n - i)
        xx = -0.1 * D + i * 0.028 * D
        y0, y1 = -w / 2 - 0.004 * D, -w / 2 + (w + 0.008 * D) * part
        ctx.move_to(xx, y0)
        ctx.line_to(xx + 0.022 * D * part, y1)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(0.024 * D)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*SINEW)
        ctx.set_line_width(0.013 * D)
        ctx.stroke()
    ctx.restore()


def draw_coil(ctx, x, y, D, left=1.0):
    """A small hank of sinew thread, shrinking as it is used (left 0..1)."""
    r = 0.06 * D * (0.5 + 0.5 * left)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.75)
    for k in range(3):
        ctx.arc(0, 0, r * (1 - 0.22 * k), 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(0.022 * D)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*SINEW)
        ctx.set_line_width(0.012 * D)
        ctx.stroke()
    ctx.restore()


def draw_spear(ctx, butt, D, a, length=2.4, tang=1.0, bind=1.0, glint=0.0):
    """A hafted spear: shaft from `butt` along angle a, the point set in its end and bound."""
    L = length * D
    end = (butt[0] + math.cos(a) * L, butt[1] + math.sin(a) * L)
    draw_shaft(ctx, butt, end, D, split=0.0)
    q = rot((0.16 * D, 0), a)
    draw_point(ctx, end[0] + q[0], end[1] + q[1], D, a, tang=tang, glint=glint)
    draw_binding(ctx, end, D, a, bind)
    return end
