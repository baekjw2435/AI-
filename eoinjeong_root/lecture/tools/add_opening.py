#!/usr/bin/env python3
"""강의 MP4 맨 앞에 오프닝을 붙입니다(오프닝 끝 → 강의 첫 화면으로 0.5초 겹쳐 넘어감). 자막(.srt)도 같은 만큼 뒤로 밉니다.

    python3 add_opening.py 오프닝.mp4 강의.mp4 결과.mp4 [--srt 강의.srt 결과.srt] [--fade 0.5]

- 오프닝은 소리가 없어서 무음을 넣습니다.
- 오프닝 부분만 새로 인코딩하고(강의와 같은 설정: H.264 crf 18, 30fps, AAC 48kHz 모노), 강의 부분은 다시 인코딩하지 않고 그대로 이어 붙입니다.
"""
import argparse, json, os, re, subprocess, tempfile


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries',
                        'stream=codec_type,codec_name,profile,level,width,height,pix_fmt,r_frame_rate,sample_rate,channels',
                        '-show_entries', 'format=duration', '-of', 'json', path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def shift_srt(src, dst, off):
    def fix(m):
        h, mi, s, ms = (int(x) for x in m.groups())
        t = ((h * 60 + mi) * 60 + s) * 1000 + ms + int(round(off * 1000))
        h, t = divmod(t, 3600000); mi, t = divmod(t, 60000); s, ms = divmod(t, 1000)
        return f'{h:02d}:{mi:02d}:{s:02d},{ms:03d}'
    txt = open(src, encoding='utf-8').read()
    open(dst, 'w', encoding='utf-8').write(re.sub(r'(\d\d):(\d\d):(\d\d),(\d\d\d)', fix, txt))


def add_opening(opening, lecture, out, fade=0.5, srt=None, srt_out=None):
    info = probe(lecture)
    v = next(s for s in info['streams'] if s['codec_type'] == 'video')
    a = next(s for s in info['streams'] if s['codec_type'] == 'audio')
    fps = v['r_frame_rate']; sr = a['sample_rate']; ch = a['channels']
    op_len = float(probe(opening)['format']['duration'])
    seg_len = op_len + fade
    with tempfile.TemporaryDirectory() as tmp:
        first = os.path.join(tmp, 'first.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', lecture, '-frames:v', '1', first], check=True)
        seg = os.path.join(tmp, 'opening.mp4')
        fc = (f'[0:v]fps={fps},format=yuv420p,tpad=stop_mode=clone:stop_duration={fade},settb=AVTB[a];'
              f'[1:v]fps={fps},format=yuv420p,settb=AVTB[b];'
              f'[a][b]xfade=transition=fade:duration={fade}:offset={op_len}[v]')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', opening, '-loop', '1', '-framerate', fps, '-t', str(fade), '-i', first,
                        '-f', 'lavfi', '-t', f'{seg_len:.3f}', '-i', f'anullsrc=r={sr}:cl={"mono" if ch == 1 else "stereo"}',
                        '-filter_complex', fc, '-map', '[v]', '-map', '2:a',
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', fps,
                        '-c:a', 'aac', '-b:a', '192k', '-ar', sr, '-ac', str(ch), '-t', f'{seg_len:.3f}', seg], check=True)
        sv = next(s for s in probe(seg)['streams'] if s['codec_type'] == 'video')
        for k in ('codec_name', 'profile', 'width', 'height', 'pix_fmt', 'r_frame_rate'):
            if sv.get(k) != v.get(k):
                raise SystemExit(f'오프닝과 강의 영상 형식이 다릅니다: {k} {sv.get(k)} != {v.get(k)}')
        lst = os.path.join(tmp, 'list.txt')
        open(lst, 'w').write(f"file '{seg}'\nfile '{os.path.abspath(lecture)}'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                        '-movflags', '+faststart', out], check=True)
        seg_real = float(probe(seg)['format']['duration'])
    if srt:
        shift_srt(srt, srt_out, seg_real)
    return seg_real


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('opening'); ap.add_argument('lecture'); ap.add_argument('out')
    ap.add_argument('--srt', nargs=2, metavar=('IN', 'OUT')); ap.add_argument('--fade', type=float, default=0.5)
    a = ap.parse_args()
    off = add_opening(a.opening, a.lecture, a.out, a.fade, *(a.srt or (None, None)))
    print(json.dumps({'mp4': a.out, 'opening_seconds': off, 'total_seconds': float(probe(a.out)['format']['duration'])}, ensure_ascii=False))


if __name__ == '__main__':
    main()
