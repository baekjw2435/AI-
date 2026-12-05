"""On-screen text for the film.

Two kinds:
- captions (era, place, date): a clean Korean serif, white, with a soft shadow
- spoken lines: the hand-written white text of the example clip, no speech bubble

Text is set with PIL (FreeType) and handed to Cairo as an image surface.
Fonts: apt-get install fonts-noto-cjk fonts-nanum fonts-nanum-extra
"""

import functools

import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTS = {
    'caption': ('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc', 1),   # Noto Serif CJK KR
    'caption_bold': ('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc', 1),
    'line': ('/usr/share/fonts/truetype/nanum/NanumPen.ttf', 0),                  # 나눔손글씨 펜
}


@functools.lru_cache(maxsize=64)
def text_surface(text, font='caption', size=60, tracking=0.0, colour=(255, 255, 255),
                 shadow=0.55, shadow_blur=None, shadow_offset=(0, 3)):
    """Render one line of text to an ARGB32 Cairo surface with a soft drop shadow.
    tracking adds space between characters (in em). Returns (surface, pad) where pad is
    the margin round the text, so the text's own top-left is at (pad, pad)."""
    path, index = FONTS[font]
    f = ImageFont.truetype(path, size, index=index)
    gap = tracking * size
    widths = [f.getlength(ch) for ch in text]
    tw = int(sum(widths) + gap * max(len(text) - 1, 0)) + 2
    ascent, descent = f.getmetrics()
    th = ascent + descent
    blur = shadow_blur if shadow_blur is not None else max(2, size // 12)
    pad = blur * 3 + max(abs(shadow_offset[0]), abs(shadow_offset[1])) + 2

    mask = Image.new('L', (tw + 2 * pad, th + 2 * pad), 0)
    d = ImageDraw.Draw(mask)
    x = pad
    for ch, cw in zip(text, widths):
        d.text((x, pad), ch, font=f, fill=255)
        x += cw + gap

    a_text = np.asarray(mask, np.float32) / 255
    sh = Image.new('L', mask.size, 0)
    sh.paste(mask, shadow_offset)
    a_sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255 * shadow

    # text over shadow, premultiplied BGRA
    a = a_text + a_sh * (1 - a_text)
    rgb = np.array(colour[::-1], np.float32) / 255
    out = np.zeros(a.shape + (4,), np.float32)
    out[..., :3] = a_text[..., None] * rgb             # shadow is black: adds alpha only
    out[..., 3] = a
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
    buf = np.frombuffer(s.get_data(), np.uint8).reshape(a.shape[0], s.get_stride() // 4, 4)
    buf[:, :a.shape[1]] = np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8)
    s.mark_dirty()
    return s, pad


def draw_text(ctx, text, x, y, alpha=1.0, anchor='left', **style):
    """Draw text with its baseline-ish top-left (anchor 'left'), top-centre ('center') or
    top-right ('right') at (x, y)."""
    if alpha <= 0.003:
        return
    s, pad = text_surface(text, **style)
    w = s.get_width() - 2 * pad
    if anchor == 'center':
        x -= w / 2
    elif anchor == 'right':
        x -= w
    ctx.save()
    ctx.set_source_surface(s, x - pad, y - pad)
    ctx.paint_with_alpha(min(alpha, 1.0))
    ctx.restore()


def caption_block(ctx, lines, x, y, alpha, anchor='left'):
    """An era caption: a large first line and smaller lines under it.
    lines: list of (text, size). Each line fades in a beat after the one above."""
    yy = y
    for i, (text, size) in enumerate(lines):
        a = alpha if i == 0 else alpha ** 1.6
        draw_text(ctx, text, x, yy, a, anchor=anchor, font='caption', size=size,
                  tracking=0.08 if i == 0 else 0.12)
        yy += size * 1.45
