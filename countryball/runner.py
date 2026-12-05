"""Shared command line for rendering one scene of the film.

    python scene.py [out.mp4] [--png DIR] [--frames A:B] [--every N]
                    [--stills T1,T2,...] [--jobs N] [--crf N]

--stills writes PNG stills at the given times (seconds) into DIR (default out/stills/<scene>)
and no video. --every N renders every Nth frame only, for a quick low-frame-rate preview.
Assets are built once in the parent process; the forked workers share them.
"""

import multiprocessing as mp
import os
import sys

import cairocffi as cairo

from cbkit import VideoWriter


def run(name, render_frame, n_frames, fps, w, h, build=None, default_out=None, argv=None):
    args = list(sys.argv[1:] if argv is None else argv)

    def opt(key, default=None):
        if key in args:
            i = args.index(key)
            v = args[i + 1]
            del args[i:i + 2]
            return v
        return default

    png_dir = opt('--png')
    frames = opt('--frames')
    every = int(opt('--every', 1))
    stills = opt('--stills')
    jobs = int(opt('--jobs', os.cpu_count() or 2))
    crf = int(opt('--crf', 22))
    here = os.path.dirname(os.path.abspath(__file__))
    out = args[0] if args else (default_out or os.path.join(here, 'out', f'{name}.mp4'))

    if build:
        build()

    if stills:
        todo = [min(n_frames - 1, round(float(s) * fps)) for s in stills.split(',')]
        png_dir = png_dir or os.path.join(here, 'out', 'stills', name)
        writer = None
    else:
        if frames:
            a, b = (int(v) for v in frames.split(':'))
            todo = list(range(a, b, every))
        else:
            todo = list(range(0, n_frames, every))
        writer = VideoWriter(out, w, h, fps // every if every > 1 else fps, crf=crf, keyint=len(todo)) \
            if (not frames or args) else None
    if png_dir:
        os.makedirs(png_dir, exist_ok=True)

    pool = mp.get_context('fork').Pool(jobs)
    try:
        for data, n in pool.imap(render_frame, todo, chunksize=2):
            if writer:
                writer.surface.get_data()[:] = data
                writer.surface.mark_dirty()
                writer.write()
            if png_dir:
                s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
                s.get_data()[:] = data
                s.mark_dirty()
                label = f'{n / fps:05.2f}s' if stills else f'{n:04d}'
                s.write_to_png(os.path.join(png_dir, f'{name}_{label}.png'))
    finally:
        pool.close()
        pool.join()
    if writer:
        writer.close()
        print(f'{out}: {len(todo)} frames, {len(todo) / (fps / every):.2f} s')
    elif png_dir:
        print(f'{png_dir}: {len(todo)} stills')
