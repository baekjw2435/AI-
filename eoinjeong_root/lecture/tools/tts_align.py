#!/usr/bin/env python3
"""TTS 음성 파일 하나를 대본 줄(= 슬라이드)마다 어디서 시작하고 끝나는지 찾습니다.

    python3 tts_align.py 대본.txt 음성.mp3 timeline.json

- 대본.txt: 첫 줄은 제목(읽지 않음), 그 뒤 빈 줄이 아닌 줄 하나가 슬라이드 하나. 【 】는 떼고 읽은 것으로 봅니다.
- 방법: ffmpeg로 쉬는 구간(0.15초 이상)을 찾아 말소리 덩어리로 나누고, 대본을 쉼표·마침표 단위 마디로 나눈 뒤
  "마디 길이(음절 수로 짐작) ↔ 덩어리 길이", "마침표·줄 끝 ↔ 긴 쉼(0.8초 이상)"이 가장 잘 맞도록 동적 계획법으로 짝짓습니다.
  마디 하나가 덩어리 둘로 나뉘거나, 마디 둘이 한 덩어리로 붙는 경우도 벌점을 주고 허용합니다.
- 결과: 줄마다 말소리 시작·끝(초). 줄 경계가 짧은 쉼에 걸린 곳과 1:1로 맞지 않은 마디를 보고합니다(눈으로 확인용).
"""
import json, re, subprocess, sys


def numsyl(n):
    n = int(n)
    if n < 10:
        return 1
    if n < 100:
        t, u = divmod(n, 10)
        return (1 if t > 1 else 0) + 1 + (1 if u else 0)
    return 3


def syl(s):
    return len(re.findall(r'[가-힣x]', re.sub(r'\d+', lambda m: 'x' * numsyl(m.group()), s)))


def read_lines(path):
    rows = open(path, encoding='utf-8').read().split('\n')[1:]
    return [re.sub(r'[【】]', '', r.strip()) for r in rows if r.strip()]


def clauses(lines):
    out = []
    for li, l in enumerate(lines):
        parts = [p for p in re.split(r'(?<=[,.])\s+', l) if p]
        for k, p in enumerate(parts):
            if k == len(parts) - 1:
                t = 'line'
            elif p.endswith('.') and not re.match(r'^\d+[부장편강]\.$', p):
                t = 'period'
            else:
                t = 'comma'
            out.append((li, p, t))
    return out


def silences(audio):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', audio, '-af', 'silencedetect=noise=-40dB:d=0.15',
                        '-f', 'null', '-'], capture_output=True, text=True)
    P, st = [], None
    for ln in r.stderr.splitlines():
        m = re.search(r'silence_start: ([\d.]+)', ln)
        if m:
            st = float(m.group(1)); continue
        m = re.search(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)', ln)
        if m:
            P.append((st, float(m.group(1)), float(m.group(2))))
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', audio],
                             capture_output=True, text=True).stdout.strip())
    return P, d


def align(lines, P, total, A=0.161, B=0.17):
    C = clauses(lines)
    K, prev = [], 0.0
    for s, e, d in P:
        if s > prev + 0.02:
            K.append([prev, s, d])
        prev = e
    if prev < total - 0.05:
        K.append([prev, total, 0])
    K[-1][2] = 9.9
    exp = [A * syl(c[1]) + B for c in C]

    def dcost(e, a):
        return ((a - e) / max(e, 0.5)) ** 2 * 4

    def bcost(t, p):
        if p >= 9:
            return 0 if t == 'line' else 5
        longp = p > 0.8
        if t in ('line', 'period'):
            return 0 if longp else 4
        return 4 if longp else 0

    INF = float('inf'); n, m = len(C), len(K)
    f = [[INF] * (m + 1) for _ in range(n + 1)]
    bk = [[None] * (m + 1) for _ in range(n + 1)]
    f[0][0] = 0
    moves = [(1, 1, 0), (1, 2, 1.5), (2, 1, 1.5), (1, 3, 4), (3, 1, 4)]
    for i in range(n + 1):
        for j in range(m + 1):
            if f[i][j] == INF:
                continue
            for di, dj, pen in moves:
                ii, jj = i + di, j + dj
                if ii > n or jj > m:
                    continue
                c = pen + dcost(sum(exp[i:ii]), sum(K[q][1] - K[q][0] for q in range(j, jj))) + bcost(C[ii - 1][2], K[jj - 1][2])
                c += sum(4 for q in range(j, jj - 1) if K[q][2] > 0.8)
                c += sum(1.5 for q in range(i, ii - 1) if C[q][2] in ('line', 'period'))
                if f[i][j] + c < f[ii][jj]:
                    f[ii][jj] = f[i][j] + c; bk[ii][jj] = (i, j)
    i, j, pairs = n, m, []
    while (i, j) != (0, 0):
        pi, pj = bk[i][j]; pairs.append((pi, i, pj, j)); i, j = pi, pj
    pairs.reverse()
    start, end, odd = {}, {}, []
    for ci0, ci1, kj0, kj1 in pairs:
        l0, l1 = C[ci0][0], C[ci1 - 1][0]
        if l0 != l1:
            odd.append({'line': l0 + 1, 'kind': '두 줄이 한 덩어리', 'text': ' / '.join(c[1] for c in C[ci0:ci1])})
        start.setdefault(l0, K[kj0][0]); end[l1] = K[kj1 - 1][1]
        if (ci1 - ci0, kj1 - kj0) != (1, 1):
            odd.append({'line': l0 + 1, 'kind': f'마디 {ci1 - ci0} : 덩어리 {kj1 - kj0}', 'text': ' / '.join(c[1] for c in C[ci0:ci1])})
    speech = [[round(start[i], 3), round(end[i], 3)] for i in range(len(lines))]
    short = [{'after_line': i + 1, 'pause': round(speech[i + 1][0] - speech[i][1], 2)}
             for i in range(len(lines) - 1) if speech[i + 1][0] - speech[i][1] < 0.8]
    return speech, {'cost': round(f[n][m], 2), 'clauses': n, 'chunks': m, 'short_line_pauses': short, 'not_one_to_one': odd}


def main():
    script, audio, out = sys.argv[1:4]
    lines = read_lines(script)
    P, total = silences(audio)
    speech, rep = align(lines, P, total)
    json.dump({'audio': audio, 'duration': total, 'lines': lines, 'speech': speech, 'report': rep},
              open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"줄 {len(lines)}개, 음성 {total:.1f}초, 마디 {rep['clauses']} ↔ 덩어리 {rep['chunks']}, 비용 {rep['cost']}")
    print('줄 경계가 짧은 쉼(0.8초 미만)인 곳:', rep['short_line_pauses'])
    print('1:1이 아닌 마디:', len(rep['not_one_to_one']))


if __name__ == '__main__':
    main()
