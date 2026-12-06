"""Named expressions for the balls, and blending between them.

Each preset is a cbkit.Face. Faces with the same kind of eyes blend smoothly (lids
slide, eyes grow); when the kind changes (round eyes to closed arcs, to X, to a
spiral...) the eye squeezes shut and opens again as the new kind, like a blink.

The set follows a common wheel of cartoon eye-expressions, drawn in this film's own
ball style (white eyes, black outline, no pupils except where the expression needs
one).
"""

from dataclasses import fields, replace

from cbkit import EyeShape, Face, smoothstep

_N = EyeShape()


def eye(**kw):
    return replace(_N, **kw)


def both(e, **extras):
    return Face(e, e, **extras)


# label (Korean) and Face for each named expression
PRESETS = {
    # calm
    'neutral': ('기본', both(eye())),
    'serious': ('진지', both(eye(top=-0.3, top_tilt=0.12))),
    'focused': ('집중', both(eye(top=-0.2, top_tilt=0.22, bot=0.72, bot_bow=-0.08))),
    'stare': ('멍', both(eye(mark='dot', size=0.62))),
    'think': ('생각', Face(eye(top=-0.05, top_tilt=0.1, bot=0.62, dy=-0.12),
                          eye(top=-0.45, top_tilt=-0.15, size=1.04, dy=-0.16))),
    'tired': ('피곤', both(eye(top=-0.02, top_tilt=-0.12, top_bow=0.16, dy=0.05))),
    'sleeping': ('잠', both(eye(mark='line', bend=0.1))),
    'slanted': ('실눈', both(eye(mark='line', tilt=0.32))),
    # good
    'happy': ('웃음', both(eye(smile=1.0))),
    'joyful': ('기쁨', both(eye(mark='arc'))),
    'content': ('흐뭇', both(eye(mark='cup'))),
    'laugh': ('폭소', Face(eye(mark='arc'), eye(mark='chev', bend=-0.1), drop=1.0)),
    'wink': ('윙크', Face(eye(mark='arc'), eye(smile=0.6))),
    'amazed': ('감탄', both(eye(size=1.14, dy=-0.05, overlay='star', ov=1.0))),
    'proud': ('뿌듯', both(eye(smile=0.75, top=-0.55, top_tilt=0.08), blush=0.6)),
    # surprise and doubt
    'shocked': ('깜짝', both(eye(size=1.22, open=1.08, dy=-0.08))),
    'confused': ('갸웃', Face(eye(top=-0.15, top_tilt=-0.12, size=0.9),
                             eye(size=1.1, dy=-0.1))),
    'suspicious': ('의심', both(eye(top=-0.02, top_tilt=0.1, bot=0.42))),
    'goofy': ('어리둥절', Face(eye(mark='dot', size=0.55, dy=-0.35),
                               eye(mark='dot', size=0.55, dy=0.3))),
    'dazed': ('어질', both(eye(mark='spiral'))),
    # bad
    'annoyed': ('언짢음', both(eye(top=0.0, bot=0.62, bot_bow=-0.06))),
    'disappointed': ('실망', both(eye(top=0.05, top_tilt=-0.3, bot=0.7, dy=0.08))),
    'discomfort': ('불편', Face(eye(top=0.0, top_tilt=0.2, bot=0.5),
                               eye(top=-0.38, top_tilt=-0.28))),
    'angry': ('화남', both(eye(top=-0.28, top_tilt=0.6))),
    'furious': ('격노', both(eye(top=-0.2, top_tilt=0.78, tint=1.0), vein=1.0)),
    'frustrated': ('답답', both(eye(mark='chev'), vein=1.0)),
    'sad': ('슬픔', both(eye(top=-0.3, top_tilt=-0.5, top_bow=0.08, dy=0.06))),
    'worried': ('걱정', both(eye(worry=1.0))),
    'anxious': ('불안', both(eye(worry=0.45, size=1.04), sweat=1.0)),
    'fear': ('공포', both(eye(worry=0.7, size=1.08), gloom=1.0)),
    'tearful': ('글썽', both(eye(top=-0.22, top_tilt=-0.38, bot=0.78), drop=1.0)),
    'crying': ('울음', both(eye(mark='line', bend=-0.28, tilt=-0.2), tears=1.0)),
    'pleading': ('애원', both(eye(size=1.18, worry=0.55, overlay='shine', ov=1.0))),
    'dead': ('기절', both(eye(mark='x'))),
}

EXPR = {k: v[1] for k, v in PRESETS.items()}
LABEL = {k: v[0] for k, v in PRESETS.items()}

_NUM = [f.name for f in fields(EyeShape) if f.name not in ('mark', 'overlay')]
_EXTRAS = [f.name for f in fields(Face) if f.name not in ('a', 'b')]


def face(name):
    return EXPR[name]


def _same_kind(a, b):
    return a.mark == b.mark


def _lerp_eye(a, b, u):
    kw = {n: getattr(a, n) + (getattr(b, n) - getattr(a, n)) * u for n in _NUM}
    # an overlay fades in or out on its own; the eye keeps whichever kind is showing
    kw['overlay'] = b.overlay if b.overlay and (u >= 0.5 or not a.overlay) else a.overlay
    kw['mark'] = a.mark
    return EyeShape(**kw)


def blend_eye(a, b, u):
    """a -> b by u in 0..1. Eyes of another kind close and reopen as the new kind."""
    if u <= 0:
        return a
    if u >= 1:
        return b
    if _same_kind(a, b):
        return _lerp_eye(a, b, u)
    if u < 0.5:                                     # squeeze a shut ...
        return replace(a, open=a.open * (1 - smoothstep(u / 0.5)))
    return replace(b, open=b.open * smoothstep((u - 0.5) / 0.5))   # ... and open b


def blend(fa, fb, u):
    u = max(0.0, min(1.0, u))
    kw = {n: getattr(fa, n) + (getattr(fb, n) - getattr(fa, n)) * u for n in _EXTRAS}
    return Face(blend_eye(fa.a, fb.a, u), blend_eye(fa.b, fb.b, u), **kw)


def scaled(f, open_k=1.0):
    """A face whose white eyes are squeezed by open_k (marks are left as they are)."""
    def sq(e):
        return e if e.mark else replace(e, open=e.open * open_k)
    return replace(f, a=sq(f.a), b=sq(f.b))
