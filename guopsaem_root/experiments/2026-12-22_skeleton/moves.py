from f4 import *
if __name__=='__main__':
    secs=int(sys.argv[1]); A='dict.txt'
    J=[(A,'면',[w],secs,[]) for w in '면접시험 면벚 면혜 면긍 면겅 면억 면착 면회객 면대칭 면역첩 면쟁 면사포구름'.split()]
    with mp.Pool(2) as p:
        for r in p.imap(job,J): print(*r,flush=True)
