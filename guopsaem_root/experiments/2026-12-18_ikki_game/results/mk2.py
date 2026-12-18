import json,sys
from pathlib import Path
G=Path('/home/user/AI-/.work/research/guopsaem_root')
sys.path.insert(0,str(G/'verifier_v3'))
from verify_v3 import ModelV3
# real game (user = odd moves). 형광면 (move 20) and 벽개면 (move 30) are pair words not in the list.
game="면대칭 칭칭 칭굉 굉굉 굉확 확확 확산면 면벚 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균형형 형애긍 긍휼 휼형 형형 형광면 면사포구름 늠쩍 쩍쩍 쩍하면 면역첩 첩첩 첩섭 섭섭 섭벽".split()
# index in game list: user's words are at even indices (0-based) because 대면 came first
which=sys.argv[1]  # 'late' or 'early'
D={'late':('words_d1.txt',2281),'early':(str(G/'words_2280.txt'),2280)}
dic,n=D[which]
M=ModelV3(Path(dic).read_bytes(),n)
GW={}
for w in M.words: GW.setdefault(M.word_group(w),[]).append(w)
k=game.index('형광면')
L=[]
for i in range(1,len(game),2):  # user decision before game[i]
    if which=='late' and i<=k: continue
    if which=='early' and i>k: continue
    if which=='late':
        pre=dict(initial_syllable='면',initial_used_words=game[:k-0][:k],history=game[k+1:i])
    else:
        pre=dict(initial_syllable='면',initial_used_words=[],history=game[:i])
    cur,cnt,u=M.position(pre)
    seen={}
    for w in M.words:
        if w in u: continue
        p=dict(pre); p['history']=pre['history']+[w]
        try: M.position(p)
        except Exception: continue
        g=M.word_group(w)
        if g in seen: continue
        seen[g]=1
        L.append(dict(name=f'm{i+1:02d}_{M.names[cur]}_{w}',played=(w==game[i] or game[i] in GW[g]),
                      group_words=sorted(x for x in GW[g] if x not in u),**p))
    print(i+1,M.names[cur],game[i],len(seen))
Path(f'list_{which}.json').write_text(json.dumps(L,ensure_ascii=False,indent=1),encoding='utf-8')
print(len(L))
