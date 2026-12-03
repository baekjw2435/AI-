"""보호막 강의(2강부터)용 슬라이드 HTML 조립: 1강 엔진(lecture1/template.html) + 보호막 장면(lecture2/scenes2.js) + 강의별 장면.

    from engine2 import build
    build(slides, title='죄 보호막전', brand='2강 죄 보호막전', scene_files=[...], out=Path(...))
"""
import json
from pathlib import Path

LECTURE = Path(__file__).resolve().parent.parent
CSS = r'''
/* 2강: 보호막 */
.bshield { position: absolute; display: grid; place-items: center; filter: drop-shadow(0 12px 22px rgba(138,100,23,.32)); }
.bshield svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.bshield b { position: relative; font-family: var(--display); font-weight: 400; color: #fff; line-height: 1; margin-top: -8%; text-shadow: 0 3px 0 rgba(80,50,8,.35); }
.bshield.r { filter: drop-shadow(0 12px 22px rgba(164,38,50,.28)); }
.bshield.x { filter: drop-shadow(0 8px 16px rgba(18,21,28,.12)); }
.bshield.hl { filter: drop-shadow(0 0 16px rgba(230,196,106,1)) drop-shadow(0 0 30px rgba(230,196,106,.8)); }
.msh { display: inline-grid; place-items: center; position: relative; width: 1.15em; height: 1.36em; flex: none; vertical-align: middle; }
.msh svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.msh b { position: relative; font: 400 .62em/1 var(--display); color: #fff; margin-top: -.12em; text-shadow: 0 2px 0 rgba(80,50,8,.35); }
.lk { width: .9em; height: .9em; flex: none; }
.sd { position: relative; border-radius: 50%; display: grid; place-items: center; background: var(--card); font-family: var(--display); color: var(--ink); box-shadow: 0 14px 30px rgba(18,21,28,.12); flex: none; }
.sd::before { content: ""; position: absolute; inset: -8px; border-radius: 50%; border: 8px solid var(--ring, var(--gold)); }
.sd.w { --ring: var(--win); } .sd.l { --ring: var(--lose); } .sd.n { --ring: var(--gold); }
.sd > span { position: relative; line-height: 1; }
.sdcap { position: absolute; top: 100%; margin-top: 20px; left: 50%; translate: -50% 0; white-space: nowrap; font: 900 24px var(--body); color: var(--muted); }
.sdtag { position: absolute; bottom: 100%; margin-bottom: 18px; left: 50%; translate: -50% 0; white-space: nowrap; font: 900 24px var(--body); color: #fff; background: var(--gold); padding: 4px 14px; border-radius: 999px; }
.seqrow { align-items: center; justify-content: center; gap: 34px 16px; flex-wrap: nowrap; }
.arr { font: 900 44px var(--body); color: #a7afbd; line-height: 1; }
.mv { display: flex; flex-direction: column; align-items: center; gap: 10px; flex: none; }
.mwho { font: 900 22px var(--body); color: #fff; padding: 4px 14px; border-radius: 999px; }
.mchip { display: inline-flex; align-items: center; gap: 12px; padding: 10px 24px 10px 14px; border-radius: 999px; background: #fff; border: 4px solid; font-weight: 900; white-space: nowrap; box-shadow: 0 10px 24px rgba(18,21,28,.08); }
.mchip.win { background: var(--win-soft); box-shadow: 0 0 0 7px rgba(13,154,130,.16), 0 10px 24px rgba(18,21,28,.08); }
.mchip.lose { background: var(--lose-soft); }
.mchip.blocked { background: #eef1f5; color: #8d95a3; }
.mchip.blocked .mw { text-decoration: line-through; text-decoration-thickness: 3px; }
.mchip.ghost { border-style: dashed; opacity: .8; }
.mtag { font: 900 22px var(--body); color: #6b4d10; background: #fff7e2; border: 2px solid var(--gold); padding: 2px 12px; border-radius: 999px; }
.mnote { font: 900 24px var(--body); color: var(--muted); white-space: nowrap; }
.mnote.blocked, .mnote.lose { color: var(--lose); } .mnote.win { color: var(--win); } .mnote.ghost { color: var(--gold); }
.allgrid { gap: 12px; align-content: flex-start; }
.chip.mc { flex-direction: column; align-items: flex-start; gap: 2px; border-radius: 16px; padding: 6px 14px; line-height: 1.22; }
.chip.mc b { font-weight: 900; display: inline-flex; align-items: center; gap: 8px; }
.chip.mc i { font-style: normal; font-weight: 700; font-size: .72em; opacity: .9; }
.chip.lockchip { color: #8d95a3; background: #eef1f5; border-color: #c9ced8; }
.chip.lockchip b { text-decoration: line-through; text-decoration-thickness: 3px; }
.chip.lockchip i { color: var(--lose); opacity: 1; text-decoration: none; }
.chip.kc1 { border-color: var(--recv); color: var(--recv); background: #eaf0ff; }
.chip.kc2 { border-color: #7a4dd8; color: #5b34b0; background: #f1ebff; }
.chip.keychip { border-color: var(--recv); color: var(--recv); background: #eef3ff; padding: 18px 46px; box-shadow: 0 0 0 10px rgba(45,91,227,.12), 0 20px 40px rgba(45,91,227,.18); }
.scell { position: absolute; display: flex; flex-direction: column; align-items: center; gap: 12px; font-size: 58px; padding-top: 12px; border-radius: 18px; border: 3px solid transparent; }
.scell.ok { background: var(--win-soft); border-color: #9fdccf; }
.scell.no { background: #f1f3f6; border-color: var(--rule); }
.scell .sr { width: 40px; height: 40px; color: var(--win); display: grid; } .scell.no .sr { color: #9aa3b2; }
.scell .sr svg { width: 100%; height: 100%; }
.scell.dim { opacity: .3; } .scell.on { opacity: 1; background: #fff7e2; border-color: var(--gold-hi); }
.pdot { width: 22px; height: 22px; border-radius: 50%; }
.cline { position: absolute; display: flex; align-items: center; gap: 14px; font: 900 34px var(--body); color: var(--ink); white-space: nowrap; }
.cline .lk { width: 34px; height: 34px; } .cline.ok .lk { color: var(--win); } .cline.no { color: #8d95a3; } .cline.no .lk { color: var(--lose); }
.cline .msh { font-size: 42px; }
.marker { position: absolute; display: grid; place-items: center; }
.marker span { position: relative; background: var(--ink); color: #fff; font: 900 26px var(--body); padding: 8px 18px; border-radius: 12px; white-space: nowrap; }
.marker span::after { content: ""; position: absolute; left: 50%; top: 100%; translate: -50% 0; border: 12px solid transparent; border-top-color: var(--ink); }
.kbar { position: absolute; transform-origin: 0 50%; border-radius: 12px; background: #e3e7ee; transition: background .25s; }
.kbar.on { background: linear-gradient(90deg, #7fe0cd, var(--win)); }
.vmark { position: absolute; background: var(--gold); border-radius: 3px; box-shadow: 0 0 14px rgba(230,196,106,.9); }
.card.zone { border-color: var(--gold); background: #fffaf0; }
.card.gatebox { border-color: var(--gold); }
.tile.ghost { border-style: dashed; color: #9aa3b2; }
#sub { z-index: 60; background: rgba(255,255,255,.97); }
.comet { position: absolute; border-radius: 50%; background: radial-gradient(circle, #fff 0 25%, var(--gold-hi) 45%, rgba(230,196,106,0) 72%); box-shadow: 0 0 22px 8px rgba(230,196,106,.75); z-index: 25; pointer-events: none; }
'''


def build(slides, title, brand, scene_files, out, extra_css=''):
    tpl = (LECTURE / 'lecture1' / 'template.html').read_text(encoding='utf-8')
    scenes = '\n'.join(Path(f).read_text(encoding='utf-8') for f in scene_files)
    rep = [
        ('<title>즈 제시 루트</title>', f'<title>{title}</title>'),
        ('표준사전 어인정 루트 · 1편 즈 제시 루트', f'표준사전 어인정 루트 · {brand}'),
        ("const c = E('div', 'chip g', '~즈');", "const c = E('div', 'chip g', esc(s.chip || '~즈'));"),
        ("c.style.fontSize = '56px'; c.style.padding = '12px 34px'; place(c, 860, 360);", "c.style.fontSize = '56px'; c.style.padding = '12px 34px'; place(c, 860, 318);"),
        ("{ opacity: 1, transform: 'translateX(140px) scale(1)' }], { duration: 1600", "{ opacity: 1, transform: 'translateX(70px) scale(1)' }], { duration: 1600"),
        ("  disc('즈', 960, 760, 150, 'n', '', 1000);", "  disc(s.syl || '즈', 960, 760, 150, 'n', '', 1000);"),
        ('    </defs>\n    <g id="svgmain"></g>',
         '    <linearGradient id="gsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e3a3"/><stop offset=".5" stop-color="#d4a640"/><stop offset="1" stop-color="#9c6f19"/></linearGradient>'
         '<linearGradient id="gshr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6a3ab"/><stop offset=".5" stop-color="#d8414e"/><stop offset="1" stop-color="#a42632"/></linearGradient>'
         '<linearGradient id="gshx" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4e8ee"/><stop offset="1" stop-color="#aeb6c3"/></linearGradient>'
         '\n    </defs>\n    <g id="svgmain"></g>'),
        ('/* ── 진행 ── */', scenes + '\n/* ── 진행 ── */'),
        ("  subEl.textContent = s.type === 'chapter' ? '' : s.text;",
         "  subEl.textContent = s.type === 'chapter' ? '' : s.text;\n"
         "  { const n = [...(s.text || '')].length; subEl.style.fontSize = n > 76 ? '34px' : n > 52 ? '38px' : '42px'; }"),
        ('@media (prefers-reduced-motion: reduce)', CSS + extra_css + '@media (prefers-reduced-motion: reduce)'),
    ]
    html = tpl
    for a, b in rep:
        assert a in html, a[:60]
        html = html.replace(a, b, 1)
    html = html.replace('/*__SLIDES__*/[]', json.dumps(slides, ensure_ascii=False))
    Path(out).write_text(html, encoding='utf-8')
    return out
