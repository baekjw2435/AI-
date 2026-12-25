"""pth.py 이름 [간격] : 증명 나무에서 어디까지 갔는지(지는 쪽 수 몇 번째/몇 개) 시간별로"""
import sys
n=sys.argv[1]; k=int(sys.argv[2]) if len(sys.argv)>2 else 4
L=[l for l in open(f'lp/{n}.err') if '초 증명상자' in l and ' 깊이 ' in l]
def f(l):
    q=l.split(' 깊이 ')[1].split(' : ',1)[1].split(); return ' '.join(x.split(':')[1] for x in q if not x.endswith('/-1') and not x.endswith(':0/1'))
for l in L[::-k][:12][::-1]: print(l.split()[0], l.split()[2],f(l)[:120])
