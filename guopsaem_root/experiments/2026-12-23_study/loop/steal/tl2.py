import sys; sys.dont_write_bytecode=True; sys.argv=['x']
sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/b'); from tl import *
ownl={}
for w in D:
    if w[-1] in SRC[w]: ownl.setdefault(w[-1],[]).append(w)
print('제자리 단어(받은 글자=준 글자):',{k:v for k,v in ownl.items() if k in '둑몽춤꾼못꽝팡락낙슨뻑슴면현홍궤춘멸격객향쇄학톤'})
ex=sorted({w[-1] for w in out['몽'] if w!='몽중설몽'}); print('몽 나감',len(out['몽']),ex)
def go(nm,roots,X,U,unc,seed):
    lab,live,why=rob(roots,U,unc,seed); d=T(X,U); print('##',nm,'산 글자',len(live)); g=collections.defaultdict(list)
    for t in d: g[lab.get(t) or ('산' if t in live else '닿지 않음')].append(t)
    for k in g: print('  ',k,':',' '.join(f"{t}[{','.join(d[t])}]"+(f'({why.get(t)})' if k=='W' else '') for t in g[k]))
    return lab,live
for nm,unc in [('앞서 쓰인 단어 없음',set()),('산 글자 단어 불확실',UNC)]:
    print('####',nm)
    for sd in [{},{'둑':'L','꽝':'W'},{'둑':'W','꽝':'L'}]:
        go(f'몽중설몽 훔치기 세계1, 씨앗 몽=W {sd}',ex,{'몽'},mn,unc,{**sd,'몽':'W'})
        # 주된 길 뒤 락
    for sd in [{'둑':'L','꽝':'W'},{'둑':'W','꽝':'L'}]:
        go(f'팡팡 훔치기, 몽=W도 씨앗 {sd}',['현'],{'팡'},pa+['팡청현'],unc,{**sd,'몽':'W','팡':'W'})
