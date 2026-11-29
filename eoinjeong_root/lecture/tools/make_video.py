#!/usr/bin/env python3
"""강의 HTML + TTS 음성 → 음성과 슬라이드가 맞는 MP4와 자막(.srt).

    python3 make_video.py 강의.html timeline.json 출력폴더 [--workers 3] [--fps 30] [--seconds N]

- timeline.json 은 tts_align.py 결과(줄마다 말소리 시작·끝).
- 슬라이드 i는 앞 줄 말소리가 끝난 뒤 쉼의 가운데에서 바뀝니다. 말이 애니메이션보다 먼저 끝나면
  애니메이션이 끝날 때까지(+0.4초) 그 슬라이드에 머물고, 그만큼 음성 뒤에 무음을 넣습니다.
- --seconds N: 앞 N초만 만들어 보는 시험용.
- --opening 오프닝.mp4: 맨 앞에 오프닝을 붙입니다(add_opening.py). 자막도 그만큼 뒤로 밉니다.
"""
import argparse, json, math, os, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RENDER = os.path.join(HERE, 'render_slides.js')
SR = 48000
LEAD, TAIL, HOLD = 0.6, 2.5, 0.4


def decode(audio):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', audio, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16)


def plan(tl, settle_ms):
    sp, total = tl['speech'], tl['duration']
    n = len(sp)
    cut = [0.0] + [(sp[i - 1][1] + sp[i][0]) / 2 for i in range(1, n)] + [min(total, sp[-1][1] + 0.6)]
    slides = []
    t = 0.0
    for i in range(n):
        a0, a1 = cut[i], cut[i + 1]
        lead = LEAD if i == 0 else 0.0
        natural = lead + (a1 - a0)
        dur = max(natural, settle_ms[i] / 1000 + HOLD)
        if i == n - 1:
            dur += TAIL
        slides.append({'start': t, 'dur': dur, 'clip': [a0, a1], 'lead': lead, 'pad': dur - natural,
                       'voice': [t + lead + (sp[i][0] - a0), t + lead + (sp[i][1] - a0)]})
        t += dur
    return slides, t


def build_audio(tl, slides, out_wav):
    pcm = decode(tl['audio'])
    parts = []
    for s in slides:
        if s['lead']:
            parts.append(np.zeros(int(round(s['lead'] * SR)), np.int16))
        a0, a1 = (int(round(x * SR)) for x in s['clip'])
        parts.append(pcm[a0:a1])
        # 슬라이드 길이와 샘플 수를 정확히 맞춥니다(누적 반올림 오차 방지).
        want = int(round((s['start'] + s['dur']) * SR)) - sum(len(p) for p in parts)
        if want > 0:
            parts.append(np.zeros(want, np.int16))
        elif want < 0:
            parts[-1] = parts[-1][:len(parts[-1]) + want]
    y = np.concatenate(parts)
    with wave.open(out_wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
    return len(y) / SR


def srt_time(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def write_srt(tl, slides, path):
    with open(path, 'w', encoding='utf-8') as f:
        for k, (line, s) in enumerate(zip(tl['lines'], slides), 1):
            f.write(f"{k}\n{srt_time(s['voice'][0])} --> {srt_time(s['voice'][1] + 0.3)}\n{line}\n\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('html'); ap.add_argument('timeline'); ap.add_argument('out')
    ap.add_argument('--workers', type=int, default=3); ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--seconds', type=float, default=None); ap.add_argument('--crf', type=int, default=18)
    ap.add_argument('--name', default='lecture')
    ap.add_argument('--opening', default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    tl = json.load(open(a.timeline, encoding='utf-8'))
    if not os.path.isabs(tl['audio']):  # 상대 경로는 timeline.json 이 있는 폴더 기준
        tl['audio'] = os.path.join(os.path.dirname(os.path.abspath(a.timeline)), tl['audio'])
    settle_f = os.path.join(a.out, 'settle.json')
    subprocess.run(['node', RENDER, 'settle', a.html, settle_f], check=True)
    settle_ms = json.load(open(settle_f))
    assert len(settle_ms) == len(tl['lines']), (len(settle_ms), len(tl['lines']))
    slides, total = plan(tl, settle_ms)
    if a.seconds:
        total = min(total, a.seconds)
    nframes = int(math.ceil(total * a.fps))
    total = nframes / a.fps
    sched = {'fps': a.fps, 'crf': a.crf, 'total_ms': total * 1000, 'starts_ms': [s['start'] * 1000 for s in slides]}
    sched_f = os.path.join(a.out, 'schedule.json')
    json.dump(sched, open(sched_f, 'w'))
    json.dump(slides, open(os.path.join(a.out, 'slides_plan.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    wav = os.path.join(a.out, 'audio.wav')
    alen = build_audio(tl, slides, wav)
    write_srt(tl, slides, os.path.join(a.out, a.name + '.srt'))
    print(f'슬라이드 {len(slides)}장, 영상 {total:.1f}초 ({nframes}프레임), 음성 {alen:.1f}초, 늘린 슬라이드 {sum(1 for s in slides if s["pad"] > 0.05)}장', flush=True)

    W = max(1, min(a.workers, nframes // (a.fps * 5) or 1))
    bounds = [round(nframes * k / W) for k in range(W + 1)]
    segs, procs = [], []
    for k in range(W):
        seg = os.path.join(a.out, f'part{k}.mp4'); segs.append(seg)
        procs.append(subprocess.Popen(['node', RENDER, 'frames', a.html, sched_f, str(bounds[k]), str(bounds[k + 1]), seg]))
    for p in procs:
        if p.wait() != 0:
            sys.exit('render failed')
    lst = os.path.join(a.out, 'parts.txt')
    open(lst, 'w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
    video = os.path.join(a.out, 'video_only.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', video], check=True)
    final = os.path.join(a.out, a.name + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-t', f'{total:.3f}', '-movflags', '+faststart', final], check=True)
    for s in segs:
        os.remove(s)
    srt = os.path.join(a.out, a.name + '.srt')
    if a.opening:
        sys.path.insert(0, HERE)
        from add_opening import add_opening
        bare, bare_srt = os.path.join(a.out, a.name + '_오프닝없음.mp4'), os.path.join(a.out, a.name + '_오프닝없음.srt')
        os.replace(final, bare); os.replace(srt, bare_srt)
        total += add_opening(a.opening, bare, final, srt=bare_srt, srt_out=srt)
    print(json.dumps({'mp4': final, 'srt': srt, 'seconds': total}, ensure_ascii=False))


if __name__ == '__main__':
    main()
