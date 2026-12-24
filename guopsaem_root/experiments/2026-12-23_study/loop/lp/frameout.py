"""frameout.py x 1 - 0 - 바탕 : 풀이기 틀(산 묶음, 글자 번호)을 lp/바탕.frame.json 으로"""
import sys,json
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
json.dump(dict(G=[list(g) for g in G[:NL]],SL=SL),open(sys.argv[6].replace('.txt','')+'.frame.json','w'),ensure_ascii=False); print('묶음',NL,'글자',len(SL))
