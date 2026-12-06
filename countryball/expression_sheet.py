"""Draw every named expression (faces.PRESETS) on a grey ball, with its name.

    python expression_sheet.py OUT.png [--yaw 0] [--cols 6] [--names a,b,c]
    python expression_sheet.py OUT.png --transitions     # a strip of blends between some pairs
"""

import argparse

import cairocffi as cairo

from cbkit import Ball, draw_ball
from faces import EXPR, LABEL, blend

FONT = 'NanumGothic'
GREY = (0.59, 0.59, 0.59)


def label(ctx, x, y, text, size):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    xb, yb, tw, th, _, _ = ctx.text_extents(text)
    ctx.move_to(x - tw / 2 - xb, y)
    ctx.set_source_rgb(0.12, 0.12, 0.14)
    ctx.show_text(text)


def sheet(path, names, yaw, cols, cell=320, ball=190):
    rows = (len(names) + cols - 1) // cols
    W, H = cols * cell, rows * (cell + 20) + 20
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(S)
    ctx.set_source_rgb(0.86, 0.88, 0.9)
    ctx.paint()
    for i, n in enumerate(names):
        cx = (i % cols) * cell + cell / 2
        top = (i // cols) * (cell + 20) + 20
        g = top + cell - 70
        draw_ball(ctx, Ball(x=cx, ground=g, width=ball, yaw=yaw, color=GREY, face=EXPR[n]))
        label(ctx, cx, g + 40, f'{LABEL[n]}  {n}', 22 if cell >= 260 else 15)
    S.write_to_png(path)


PAIRS = [('neutral', 'angry'), ('neutral', 'joyful'), ('happy', 'shocked'), ('serious', 'sleeping'),
         ('neutral', 'amazed'), ('worried', 'crying'), ('suspicious', 'dead'), ('neutral', 'anxious')]


def transitions(path, steps=7, cell=210, ball=140):
    W, H = steps * cell + 220, len(PAIRS) * (cell - 20) + 20
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(S)
    ctx.set_source_rgb(0.86, 0.88, 0.9)
    ctx.paint()
    for r, (a, b) in enumerate(PAIRS):
        y = r * (cell - 20) + cell - 40
        label(ctx, 110, y - 60, f'{LABEL[a]} → {LABEL[b]}', 22)
        for i in range(steps):
            u = i / (steps - 1)
            draw_ball(ctx, Ball(x=220 + i * cell + cell / 2, ground=y, width=ball, yaw=-15,
                                color=GREY, face=blend(EXPR[a], EXPR[b], u)))
    S.write_to_png(path)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--yaw', type=float, default=0.0)
    ap.add_argument('--cols', type=int, default=6)
    ap.add_argument('--names', default='')
    ap.add_argument('--transitions', action='store_true')
    ap.add_argument('--ball', type=int, default=190)
    ap.add_argument('--cell', type=int, default=320)
    a = ap.parse_args()
    if a.transitions:
        transitions(a.out)
    else:
        sheet(a.out, a.names.split(',') if a.names else list(EXPR), a.yaw, a.cols, a.cell, a.ball)
