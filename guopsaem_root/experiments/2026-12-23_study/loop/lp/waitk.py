"""waitk.py : 길게 풀기(kpn19) 대신 자리만 지킨다(nightk11.sh 의 본 계산기 돌보기는 그대로 쓰려고). KPN=waitk 로 켠다.
본 계산기가 꺼져 있으면 곧바로 끝내서, nightk11.sh 가 기다리지 않고 다시 켜게 한다"""
import os,subprocess,time
e=time.time()+float(os.environ.get("PT","420"))
while time.time()<e and subprocess.run(['pgrep','-f','^python3 lp/[h]ub6.py gr2'],stdout=subprocess.DEVNULL).returncode==0: time.sleep(3)
