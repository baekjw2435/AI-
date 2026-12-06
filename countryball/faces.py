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
    'calm': ('차분', both(eye(open=0.7))),
    'serious': ('진지', both(eye(top=-0.42, top_tilt=0.14))),
    'focused': ('집중', both(eye(top=-0.2, top_tilt=0.22, bot=0.72, bot_bow=-0.08))),
    'determined': ('결의', both(eye(top=-0.4, top_tilt=0.38, bot=0.9))),
    'stare': ('멍', both(eye(mark='dot', size=0.62))),
    'think': ('생각', Face(eye(top=-0.05, top_tilt=0.1, bot=0.62, dy=-0.12),
                          eye(top=-0.45, top_tilt=-0.15, size=1.04, dy=-0.16))),
    'tired': ('피곤', both(eye(top=0.12, top_tilt=-0.2, top_bow=0.22, dy=0.1, lid=0.8))),
    'sleeping': ('잠', both(eye(mark='line', bend=0.1))),
    'slanted': ('실눈', both(eye(mark='line', tilt=0.32))),
    # good
    'happy': ('웃음', both(eye(smile=1.0))),
    'joyful': ('기쁨', both(eye(mark='arc'))),
    'content': ('흐뭇', both(eye(mark='cup'))),
    'relieved': ('안도', both(eye(mark='cup', dy=0.12, open=0.8), sweat=0.6)),
    'laugh': ('폭소', both(eye(mark='arc', dy=-0.08), drop=1.0)),
    'wink': ('윙크', Face(eye(mark='arc'), eye(smile=0.6))),
    'amazed': ('감탄', both(eye(size=1.18, open=1.06, dy=-0.16, square=0.15), sparkle=1.0)),
    'awe': ('경외', both(eye(size=1.1, open=1.1, dy=-0.2))),
    'proud': ('뿌듯', both(eye(smile=0.8, top=-0.34, top_tilt=0.05, dy=-0.18))),
    'shy': ('수줍음', both(eye(mark='cup', dy=0.06), blush=1.0)),
    # surprise and doubt
    'shocked': ('깜짝', both(eye(size=1.15, open=1.12, dy=-0.08, square=0.45, shade=1.0), strain=0.9)),
    'confused': ('갸웃', Face(eye(size=0.82, dy=0.08), eye(size=1.1, dy=-0.14))),
    'suspicious': ('의심', both(eye(top=-0.02, top_tilt=0.1, bot=0.42))),
    'goofy': ('어리둥절', Face(eye(mark='dot', size=0.55, dy=-0.35),
                               eye(mark='dot', size=0.55, dy=0.3))),
    'dazed': ('어질', both(eye(mark='spiral'))),
    # bad
    'annoyed': ('언짢음', both(eye(top=0.02, top_tilt=0.06, top_bow=-0.04, lid=1.0))),
    'disappointed': ('실망', both(eye(top=0.05, top_tilt=-0.3, bot=0.7, dy=0.08, lid=0.8))),
    'discomfort': ('불편', Face(eye(top=-0.08, top_tilt=-0.3, bot=0.5, bot_tilt=-0.12),
                               eye(top=-0.42, top_tilt=-0.35, bot=0.8), sweat=0.7)),
    'pain': ('아픔', Face(eye(mark='chev', bend=-0.3),
                         eye(top=-0.12, top_tilt=-0.35, bot=0.55, size=0.95))),
    'angry': ('화남', both(eye(top=-0.28, top_tilt=0.6))),
    'furious': ('격노', both(eye(top=-0.2, top_tilt=0.78, tint=1.0), vein=1.0)),
    'frustrated': ('답답', both(eye(mark='chev'), vein=1.0)),
    'sad': ('슬픔', both(eye(top=-0.3, top_tilt=-0.5, top_bow=0.08, dy=0.06))),
    'grief': ('비탄', both(eye(mark='line', bend=-0.12, tilt=-0.32, dy=0.12), drop=0.9)),
    'worried': ('걱정', both(eye(worry=1.0))),
    'anxious': ('불안', both(eye(worry=0.45, size=1.04), sweat=1.0)),
    'fear': ('공포', both(eye(worry=0.55, size=1.08, open=1.16, dy=-0.06, shade=0.8), gloom=1.0)),
    'tearful': ('글썽', both(eye(top=-0.22, top_tilt=-0.38, water=0.36))),
    'crying': ('울음', both(eye(worry=1.0, bot=-0.2, size=1.08), tears=1.0)),
    'pleading': ('애원', both(eye(size=1.16, worry=0.85, water=0.42))),
    'dead': ('기절', both(eye(mark='x'))),
}

EXPR = {k: v[1] for k, v in PRESETS.items()}
LABEL = {k: v[0] for k, v in PRESETS.items()}

_NUM = [f.name for f in fields(EyeShape) if f.name != 'mark']
_EXTRAS = [f.name for f in fields(Face) if f.name not in ('a', 'b')]


def face(name):
    return EXPR[name]


def _same_kind(a, b):
    return a.mark == b.mark


def _lerp_eye(a, b, u):
    kw = {n: getattr(a, n) + (getattr(b, n) - getattr(a, n)) * u for n in _NUM}
    kw['mark'] = a.mark
    return EyeShape(**kw)


def blend_eye(a, b, u):
    """a -> b by u in 0..1. Every number blends; when the kind of eye changes (white to
    closed arcs, to X, ...) the eye squeezes shut and reopens as the new kind, the switch
    falling where it is shut, so the change is continuous."""
    if u <= 0:
        return a
    if u >= 1:
        return b
    e = _lerp_eye(a, b, u)
    if _same_kind(a, b):
        return e
    o = a.open - (a.open + b.open) * u              # signed openness: + shows a, - shows b
    return replace(e, open=abs(o), mark=a.mark if o >= 0 else b.mark)


_LATE = ('tears', 'drop')                           # arrive once the eyes have changed


def blend(fa, fb, u):
    u = max(0.0, min(1.0, u))
    kw = {}
    for n in _EXTRAS:
        x, y = getattr(fa, n), getattr(fb, n)
        if n in _LATE:
            v = smoothstep((u - 0.4) / 0.6) if y > x else smoothstep(u / 0.6)
        else:
            v = u
        kw[n] = x + (y - x) * v
    return Face(blend_eye(fa.a, fb.a, u), blend_eye(fa.b, fb.b, u), **kw)


def kinds_differ(fa, fb):
    return not (_same_kind(fa.a, fb.a) and _same_kind(fa.b, fb.b))


def scaled(f, open_k=1.0):
    """A face whose white eyes are squeezed by open_k (marks are left as they are)."""
    def sq(e):
        return e if e.mark else replace(e, open=e.open * open_k)
    return replace(f, a=sq(f.a), b=sq(f.b))
