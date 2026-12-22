from e3 import *
import re
F=load('full')
X=['객창','격쇄','견본쇄','견쇄','곽인쇄','균핵','눙에실겅','딩겅','딩겅딩겅','또꼬냥꽝','또꼬망꽝','륜전인쇄','맹겅','맹인인쇄','멩꽝','면긍','면대칭','면벚','면억','면쟁','면절정쟁','면접시험','면착','면플란넬','면혜','면후란넬','뿔겅','억쇄','엿쇄','첩섭','첩시꽂','첩운','첩혈쌍웅','청겅','청쇄','춤알못','칭겅','푼체꽝','학산꽝']
if __name__=='__main__':
    base=[w for w in F if w not in X]; print(len(base))
    def rs(W,mode,to):
        try: return subprocess.run(['./t1','3','100000000',mode],input=inp(W,'면'),capture_output=True,timeout=to).stdout.decode().strip().replace('\n',' ')
        except subprocess.TimeoutExpired: return 'timeout'
    print('base',rs(base,'1',9),'| free:',rs(base,'0',9),flush=True)
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for x in X[a:b]: print(x,rs(base+[x],'1',2.5),flush=True)
