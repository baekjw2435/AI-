"""focview.py : 기록에서 한 곳 모으기의 흐름(산 자리·바탕·잎·고른 수·물은 것)을 한 줄씩 짧게"""
import re,sys
for l in open(sys.argv[1] if len(sys.argv)>1 else 'lp/gr2.hlog',encoding='utf8'):
    if '모은 곳' in l or '고른 곳' in l: print(l[:200].rstrip())
    m=re.match(r'(\S+)\s+한 곳 모으기: (.*) 산 자리 (\d+) 바탕 (\d+) 잎 (\d+) 고른 수 (\d+) 빈손 (\d+) 잎 물은 것·푼 것·초 (.*) 값 (\S+) (\d+)초',l)
    if m: print(m[1],m[2][-24:],'산',m[3],'바탕',m[4],'잎',m[5],'고름',m[6],'빈손',m[7],m[8],'값',m[9],m[10]+'초')
