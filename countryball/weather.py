"""Falling snow and other particles, precomputed for every frame of a shot.

Each flake falls in a straight line that wraps round its box (so the snow stays evenly
spread), pushed by a wind and fall speed that can change over the shot, with a small
divergence-free swirl added on top (see swirl). Flakes are drawn smeared along their
motion, as a camera shutter would.
"""

import math

import numpy as np

from scenery import flake_sprite

SHUTTER = 0.8                          # fraction of a frame each flake smears over


def swirl(x, y, t, amp, scales, small=0.3):
    """Eddies: the curl of a drifting stream function. Its slope stays well below 1, so
    neighbouring flakes curl together without piling up. scales = x and y size of the big
    eddies, then the small ones."""
    lx1, ly1, lx2, ly2 = scales
    a1 = x / lx1 + 1.5 * t
    b1 = y / ly1 - 2.1 * t
    a2 = x / lx2 - 2.6 * t + 1.3
    b2 = y / ly2 + 2.9 * t + 0.4
    dx = amp * (np.sin(a1) * np.cos(b1) + small * np.sin(a2) * np.cos(b2))
    dy = -amp * ((ly1 / lx1) * np.cos(a1) * np.sin(b1) + small * (ly2 / lx2) * np.cos(a2) * np.sin(b2))
    return dx, dy


def _wrap(a, lo, hi):
    return lo + np.mod(a - lo, hi - lo)


class Snowfall:
    """Screen-space snow in depth layers.

    layers: list of dicts with count, r (radius range px), alpha, depth (speed scale),
            par (how much the flakes slide with the camera), soft (out-of-focus flakes)
    wind(t), fall(t): px/s at depth 1; swirl_amp(t): px at depth 1
    cam_v(t): camera speed in ground-layer px/s (flakes slide by par * that)
    Each flake also has a 'keep' value in [0, 1): it is shown while keep < density(t),
    so a storm can thin out without flakes popping (they fade over a small band).
    """

    def __init__(self, w, h, bar, n_frames, fps, layers, wind, fall, swirl_amp, cam_v,
                 seed=21, scales=(260, 200, 110, 85), substeps=3):
        rng = np.random.default_rng(seed)
        self.w, self.h, self.bar, self.fps = w, h, bar, fps
        self.layers = []
        for spec in layers:
            n = spec['count']
            x0, x1, y0, y1 = -250, w + 250, bar - 120, h - bar + 120
            q0 = np.stack([rng.uniform(x0, x1, n), rng.uniform(y0, y1, n)], 1)
            pace = rng.uniform(0.6, 1.4, n)
            keep = rng.random(n)
            arr = np.zeros((n_frames + 1, n, 2), np.float32)
            wind_off = fall_off = cam_off = 0.0
            depth, par = spec['depth'], spec['par']
            for f in range(n_frames + 1):
                t = f / fps
                bx = _wrap(q0[:, 0] + wind_off * pace - cam_off, x0, x1)
                by = _wrap(q0[:, 1] + fall_off * pace, y0, y1)
                dx, dy = swirl(bx - 300 * depth * t, by, t, swirl_amp(t) * depth, scales, small=0.2)
                arr[f] = np.stack([bx + dx, by + dy], 1)
                for sub in range(substeps):
                    tt = t + sub / (substeps * fps)
                    wind_off += depth * wind(tt) / (substeps * fps)
                    fall_off += depth * fall(tt) / (substeps * fps)
                    cam_off += par * cam_v(tt) / (substeps * fps)
            self.layers.append(dict(arr=arr, r=rng.uniform(*spec['r'], n), alpha=spec['alpha'],
                                    keep=keep, soft=spec.get('soft', False)))
        self.flake = flake_sprite(64)
        self.flake_soft = flake_sprite(64, soft=True)

    def draw(self, ctx, f, layer, density=1.0, alpha=1.0):
        L = self.layers[layer]
        arr = L['arr']
        f = min(f, arr.shape[0] - 1)
        p, q = arr[f], arr[max(f - 1, 0)]
        vis = np.clip((density - L['keep']) / 0.06, 0, 1)
        spr = self.flake_soft if L['soft'] else self.flake
        w, h, bar = self.w, self.h, self.bar
        for i in np.nonzero(vis > 0.003)[0]:
            x, y = p[i]
            if x < -40 or x > w + 40 or y < bar - 40 or y > h - bar + 40:
                continue
            dx, dy = (x - q[i][0]) * SHUTTER, (y - q[i][1]) * SHUTTER
            if abs(dx) > 120 or abs(dy) > 120:             # wrapped round the box
                dx = dy = 0
            draw_flake(ctx, spr, x - dx / 2, y - dy / 2, L['r'][i], dx, dy, L['alpha'] * vis[i] * alpha)


def draw_flake(ctx, spr, x, y, r, dx, dy, alpha):
    """One flake, smeared along its motion."""
    ln = math.hypot(dx, dy)
    ctx.save()
    ctx.translate(x, y)
    if ln > 0.5:
        ctx.rotate(math.atan2(dy, dx))
    ctx.scale((r + ln / 2) / 32, r / 32)
    ctx.translate(-32, -32)
    ctx.set_source_surface(spr, 0, 0)
    ctx.paint_with_alpha(alpha)
    ctx.restore()
