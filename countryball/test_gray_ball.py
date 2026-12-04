"""Test clip: a grey countryball on white walks left, then right, back to the
centre, faces the camera, smiles (happy squint) and then closes its eyes (^ ^).

    python countryball/test_gray_ball.py [output.mp4] [--png DIR]
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cbkit import (Ball, VideoWriter, draw_ball, ease_out_back, lerp, smoothstep,
                   travel, walk_distance, walk_squash, SIDE_YAW, WALK_PERIOD)

FPS = 30
W, H = 1920, 1080
BALL_W = 300
GROUND = 760
CENTRE = W / 2


def build_timeline():
    """List of (start, end, kind, params) segments."""
    segs, t = [], 0.0

    def add(duration, kind, **p):
        nonlocal t
        segs.append((t, t + duration, kind, p))
        t += duration

    add(0.6, 'hold')
    add(0.2, 'turn', to=-SIDE_YAW)
    # 4 squash cycles out, 8 across (twice as far, so it ends mirrored), 4 back
    left = walk_distance(4, BALL_W)
    add(4 * WALK_PERIOD, 'walk', dx=-left)
    add(0.12, 'hold')
    add(0.27, 'turn', to=SIDE_YAW)
    add(8 * WALK_PERIOD, 'walk', dx=2 * left)
    add(0.12, 'hold')
    add(0.27, 'turn', to=-SIDE_YAW)
    add(4 * WALK_PERIOD, 'walk', dx=-left)
    add(0.1, 'hold')
    add(0.22, 'turn', to=0)
    add(0.35, 'hold')
    add(0.6, 'smile')        # open eyes -> happy squint (first example)
    add(0.5, 'hold')
    add(0.9, 'laugh')        # squint -> closed ^ ^ (second example)
    add(1.4, 'hold')
    return segs, t


def state_at(t, segs):
    ball = Ball(x=CENTRE, ground=GROUND, width=BALL_W)
    for start, end, kind, p in segs:
        if t < start:
            break
        local = min(t, end) - start
        done = t >= end
        if kind == 'turn':
            from_yaw = ball.yaw
            ball.yaw = lerp(from_yaw, p['to'], smoothstep(local / (end - start)))
        elif kind == 'walk':
            x0 = ball.x
            ball.x = x0 + travel(local, end - start, p['dx'])
            if not done:
                ball.sx, ball.sy = walk_squash(local)
        elif kind == 'smile':
            # cheeks rise with a little overshoot, plus a small bounce
            ball.smile = ease_out_back(local / 0.18, 1.4)
            _bounce(ball, local, end - start, 0.04)
        elif kind == 'laugh':
            squeeze = 0.08                       # squint thins out ...
            if local < squeeze:
                ball.smile = lerp(1, 2.0, smoothstep(local / squeeze))
            else:                                # ... then the eyes pop shut as ^ ^
                ball.closed = lerp(0.85, 1, ease_out_back((local - squeeze) / 0.2, 3.0))
            _bounce(ball, local, end - start, 0.08)
    return ball


def _bounce(ball, tl, duration, amp):
    """Happy bounce, bottom pinned: quick squash, springy stretch, settles to rest."""
    if tl < 0.1:
        f = -smoothstep(tl / 0.1)
    else:
        tau = tl - 0.1
        f = -math.cos(2 * math.pi * tau / 0.32) * math.exp(-4 * tau)
    f *= 1 - smoothstep((tl - (duration - 0.25)) / 0.25)    # exactly at rest by the end
    ball.sy, ball.sx = 1 + amp * f, 1 - 0.75 * amp * f


def main():
    args = sys.argv[1:]
    png_dir = None
    if '--png' in args:
        i = args.index('--png')
        png_dir = args[i + 1]
        del args[i:i + 2]
        os.makedirs(png_dir, exist_ok=True)
    out = args[0] if args else os.path.join(os.path.dirname(__file__), 'out', 'test_gray_ball.mp4')
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)

    segs, total = build_timeline()
    frames = round(total * FPS)
    vw = VideoWriter(out, W, H, FPS)
    for n in range(frames):
        ctx = vw.context()
        ctx.set_source_rgb(1, 1, 1)
        ctx.paint()
        draw_ball(ctx, state_at(n / FPS, segs))
        vw.write()
        if png_dir:
            vw.surface.write_to_png(os.path.join(png_dir, f'f_{n:04d}.png'))
    vw.close()
    print(f'{out}: {frames} frames, {total:.2f} s')


if __name__ == '__main__':
    main()
