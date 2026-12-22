from add1 import *
def rs(W,mode,to,s='면'):
    try: return subprocess.run(['./t1','3','100000000',mode],input=inp(W,s),capture_output=True,timeout=to).stdout.decode().strip().replace('\n',' ')
    except subprocess.TimeoutExpired: return 'timeout'
if __name__=='__main__':
    hard=set('눙에실겅 딩겅 딩겅딩겅 맹겅 뿔겅 청겅 칭겅 면긍 면대칭 면벚 면억 면쟁 면절정쟁 면접시험 면착 면혜 첩섭 첩시꽂 첩혈쌍웅'.split())
    print(len(hard), set(hard)<=set(X))
    B=[w for w in F if w not in hard]; print(len(B),'restricted1',rs(B,'1',9),flush=True)
    if 1:
        for grp in (['균핵'],['객창'],['면플란넬','면후란넬'],['첩운'],['춤알못']):
            print('without also',grp,rs([w for w in B if w not in grp],'1',9),flush=True)
